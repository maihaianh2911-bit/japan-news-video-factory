"""Synthesize short Japanese lines and time captions against the generated WAV."""
from dataclasses import dataclass
from io import BytesIO
import json
import os
import subprocess
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import wave

from .render import caption_chunks, reading_weight

VOICEVOX = os.environ.get("VOICEVOX_URL", "http://127.0.0.1:50021")
AIVIS = os.environ.get("AIVIS_URL", "http://127.0.0.1:10101")
_ACTIVE_BASE_URL = None


@dataclass(frozen=True)
class Caption:
    start: float
    end: float
    text: str
    # (share of the text, share of the time) points: how far the voice has read at which moment of the caption,
    # from the real lengths of the sounds (spoken_times); empty when unknown (the renderer then estimates)
    marks: tuple = ()


PAUSES = "、，。．！？!?…"            # where the voice pauses
SMALL_KANA = "ゃゅょぁぃぅぇぉゎャュョァィゥェォヮ"   # said together with the kana before: no sound of their own
LEAD = 0.1                           # a caption comes this much before its first sound, when the voice pauses there


def sounds_of(char):
    """How many sounds (morae) a character is: exactly known for kana, None for kanji, digits and letters."""
    if char in SMALL_KANA:
        return 0.0
    if "\u3041" <= char <= "\u3096" or "\u30a1" <= char <= "\u30fa" or char == "ー":
        return 1.0
    return None


def spoken_times(text, query, duration):
    """When the voice says every character of `text`: a list of (begin, end) in seconds from the start of the
    line's sound, from the real lengths VOICEVOX gave for every sound (audio_query: accent_phrases[].moras[]
    .consonant_length / vowel_length, pause_mora), stretched to the real `duration`. The pauses and the sounds are
    exact; which sounds belong to which character is exact for kana, and kanji share the remaining sounds of their
    stretch between two pauses by their usual weight. A mark or a bracket takes no time (it comes with the
    character before it). None when the text and the reading cannot be laid side by side (another number of
    pauses, no sounds): the caller then estimates."""
    phrases = query.get("accent_phrases") or []
    groups, pauses = [[]], []
    for number, phrase in enumerate(phrases):
        groups[-1] += [(mora.get("consonant_length") or 0.0) + (mora.get("vowel_length") or 0.0)
                       for mora in phrase.get("moras") or []]
        pause = phrase.get("pause_mora")
        if pause and number < len(phrases) - 1:
            pauses.append((pause.get("vowel_length") or 0.0) * (query.get("pauseLengthScale") or 1.0))
            groups.append([])
    # the text in stretches of spoken characters, cut where a pause mark stands between two of them
    stretches, waiting = [[]], False
    for index, char in enumerate(text):
        if char in PAUSES:
            waiting = bool(stretches[-1])
        elif reading_weight(char) > 0 or sounds_of(char) is not None:
            if waiting:
                stretches.append([])
            waiting = False
            stretches[-1].append(index)
    if len(stretches) != len(groups) or not all(stretches) or not all(groups) or duration <= 0:
        return None
    said = {}   # character index -> (begin, end), before stretching
    clock = query.get("prePhonemeLength") or 0.0
    for stretch, lengths, pause in zip(stretches, groups, [*pauses, 0.0]):
        known = [sounds_of(text[index]) for index in stretch]
        guessed = [reading_weight(text[index]) if sounds is None else 0.0 for index, sounds in zip(stretch, known)]
        rest = len(lengths) - sum(sounds or 0.0 for sounds in known)
        if sum(guessed) > 0 and rest > 0:      # kana take their own sounds, the kanji share the others
            counts = [weight * rest / sum(guessed) if sounds is None else sounds
                      for sounds, weight in zip(known, guessed)]
        elif not sum(guessed) and abs(rest) < 0.5:   # kana only, and as many sounds as kana
            counts = known
        else:                                  # the counts do not fit: every character by its usual weight
            weights = [reading_weight(text[index]) for index in stretch]
            counts = [weight * len(lengths) / (sum(weights) or 1.0) for weight in weights]
        edges = [0.0]
        for length in lengths:
            edges.append(edges[-1] + length)

        def moment(sounds):   # seconds into this stretch after that many sounds
            whole = min(int(sounds), len(lengths) - 1)
            return edges[whole] + (edges[whole + 1] - edges[whole]) * min(1.0, sounds - whole)

        done = 0.0
        for index, count in zip(stretch, counts):
            said[index] = (clock + moment(done), clock + moment(done + count))
            done += count
        clock += edges[-1] + pause
    total = clock + (query.get("postPhonemeLength") or 0.0)
    scale = duration / total if total > 0 else 1.0
    times, last = [], said[stretches[0][0]][0] * scale
    for index in range(len(text)):
        if index in said:
            times.append((said[index][0] * scale, said[index][1] * scale))
            last = times[-1][1]
        else:
            times.append((last, last))
    return times


def line_captions(chunks, position, duration, times, exact):
    """The captions of one spoken line. Without `times`, or when not `exact`, each caption gets its share of the
    line by its number of characters (as always); `exact`: it starts when the voice reaches it (a little before,
    when the voice pauses there). With `times` every caption also carries its marks."""
    texts = [chunk.replace("\n", "") for chunk in chunks]
    length = sum(map(len, texts))
    offsets = [sum(map(len, texts[:number])) for number in range(len(texts) + 1)]
    if times and exact and len(times) >= length:
        cuts = [position]
        for offset in offsets[1:-1]:
            begins = next((begin for begin, end in times[offset:] if end > begin), times[offset][0])
            cuts.append(position + max(times[offset - 1][1], begins - LEAD))
        cuts.append(position + duration)
        if any(cuts[i + 1] <= cuts[i] + 0.04 for i in range(len(cuts) - 1)):
            cuts = None
    else:
        cuts = None
    if cuts is None:
        cuts = [position]
        for text in texts:
            cuts.append(cuts[-1] + duration * len(text) / max(1, length))
    captions = []
    for number, chunk in enumerate(chunks):
        start, end = cuts[number], cuts[number + 1]
        marks = []
        if times and end > start:
            first, size = offsets[number], len(texts[number])
            for count in range(size):
                for share, moment in zip((count, count + 1), times[first + count]):
                    mark = (round(share / size, 4), round((position + moment - start) / (end - start), 4))
                    if not marks or mark != marks[-1]:
                        marks.append(mark)
        captions.append(Caption(start, end, chunk, tuple(marks)))
    return captions


def request(path, *, params=None, data=None):
    base = _ACTIVE_BASE_URL or os.environ.get("VOICEVOX_URL") or VOICEVOX
    url = base + path + (f"?{urlencode(params)}" if params else "")
    headers = {"Content-Type": "application/json"} if data else {}
    with urlopen(Request(url, data=data, headers=headers), timeout=90) as response:
        return response.read()


SPEAKER, STYLE = "青山龍星", "ノーマル"   # default Short narrator; "aivis:<name>/<style>" selects AivisSpeech 1.3.1
KOSHITSU_BARITONE_B_CANDIDATES = (("麒ヶ島宗麟", "ノーマル"), ("剣崎雌雄", "ノーマル"), ("玄野武宏", "ノーマル"))

# Selective rare/historical proper-noun reading overrides for 16:9 `rekishi` documentaries on AivisSpeech
# (Style-Bert-VITS2): keeps 95%+ of each sentence in natural Kanji+Kana so DeBERTa generates authentic human
# documentary prosody while preventing pyopenjtalk from misreading rare historical compounds (e.g. 徴兵軍 -> ちょうへいぐん).
REKISHI_AIVIS_RARE_READINGS: tuple[tuple[str, str], ...] = tuple(
    sorted(
        {
            "睡虎地秦簡": "すいこちしんかん",
            "焚書坑儒": "ふんしょこうじゅ",
            "指鹿為馬": "しろくいば",
            "破釜沈船": "はふちんせん",
            "二世皇帝": "にせいこうてい",
            "始皇帝陵": "しこうていりょう",
            "秩禄処分": "ちつろくしょぶん",
            "大久保利通": "おおくぼとしみち",
            "篠原国幹": "しのはらくにもと",
            "西郷隆盛": "さいごうたかもり",
            "桐野利秋": "きりのとしあき",
            "村田新八": "むらたしんぱち",
            "別府晋介": "べっぷしんすけ",
            "乃木希典": "のぎまれすけ",
            "山縣有朋": "やまがたありとも",
            "川路利良": "かわじとしよし",
            "土方歳三": "ひじかたとしぞう",
            "武者返し": "むしゃがえし",
            "熊本鎮台": "くまもとちんだい",
            "東京鎮台": "とうきょうちんだい",
            "鳥羽・伏見": "とば・ふしみ",
            "戊辰戦争": "ぼしんせんそう",
            "西南戦争": "せいなんせんそう",
            "徴兵軍": "ちょうへいぐん",
            "徴兵令": "ちょうへいれい",
            "廃刀令": "はいとうれい",
            "田原坂": "たばるざか",
            "谷干城": "たにたてき",
            "抜刀隊": "ばっとうたい",
            "私学校": "しがっこう",
            "近衛兵": "このえへい",
            "神風連": "しんぷうれん",
            "可愛岳": "えのだけ",
            "新選組": "しんせんぐみ",
            "近藤勇": "こんどういさみ",
            "五稜郭": "ごりょうかく",
            "大沢郷": "だいたくごう",
            "阿房宮": "あぼうきゅう",
            "兵馬俑": "へいばよう",
            "秦直道": "しんちょくどう",
            "函谷関": "かんこくかん",
            "法三章": "ほうさんしょう",
            "旧六国": "きゅうりっこく",
            "家禄": "かろく",
            "下野": "げや",
            "城山": "しろやま",
            "陳勝": "ちんしょう",
            "呉広": "ごこう",
            "漁陽": "ぎょよう",
            "焚書": "ふんしょ",
            "霊渠": "れいきょ",
            "鉅鹿": "きょろく",
            "咸陽": "かんよう",
            "関中": "かんちゅう",
            "武関": "ぶかん",
            "趙高": "ちょうこう",
            "李斯": "りし",
            "胡亥": "こがい",
            "扶蘇": "ふそ",
            "蒙恬": "もうてん",
            "章邯": "しょうかん",
            "子嬰": "しえい",
            "項羽": "こうう",
            "劉邦": "りゅうほう",
            "蕭何": "しょうか",
            "匈奴": "きょうど",
            "南越": "なんえつ",
            "傀儡": "かいらい",
            "宦官": "かんがん",
            "組紐": "くみひも",
        }.items(),
        key=lambda kv: len(kv[0]),
        reverse=True,
    )
)


def _rekishi_aivis_spoken(line: str, fallback_say: str = "") -> str:
    text = (line or "").strip()
    if not text:
        return fallback_say
    for kanji, reading in REKISHI_AIVIS_RARE_READINGS:
        if kanji in text:
            text = text.replace(kanji, reading)
    return text


def resolve_koshitsu_role_voice(role: str, speakers_cache=None) -> tuple[str, str]:
    r = (role or "").strip()
    rl = r.lower()
    if not r or r.upper() == "A" or rl in ("husband", "male", "narrator", "夫", "男"):
        return SPEAKER, STYLE
    if rl in ("wife", "female", "woman", "妻", "女"):
        if speakers_cache:
            avail = {sp.get("name") for sp in speakers_cache if isinstance(sp, dict)}
            for cname, cstyle in (("No.7", "アナウンス"), ("四国めたん", "ノーマル"), ("冥鳴ひまり", "ノーマル")):
                if cname in avail:
                    return cname, cstyle
            return SPEAKER, STYLE
        return "No.7", "アナウンス"
    if r.upper() in ("B", "2", "ELDER", "RIVAL"):
        if speakers_cache:
            avail = {sp.get("name") for sp in speakers_cache if isinstance(sp, dict)}
            for cand_name, cand_style in KOSHITSU_BARITONE_B_CANDIDATES:
                if cand_name in avail:
                    return cand_name, cand_style
            return SPEAKER, STYLE
        return KOSHITSU_BARITONE_B_CANDIDATES[0]
    if "/" in r:
        sp, _, st = r.partition("/")
        return sp.strip() or SPEAKER, st.strip() or STYLE
    return r, STYLE


def is_aivis_choice(choice: str = "") -> bool:
    return isinstance(choice, str) and choice.strip().lower().startswith("aivis")


def parse_aivis_voice(choice: str = "") -> tuple[str, str]:
    """Parse 'aivis', 'aivis:まお', or 'aivis:まお/おちつき' -> (speaker_name, style_name)."""
    raw = (choice or "").strip()
    after = raw.partition(":")[2].strip() if ":" in raw else ""
    if not after:
        return "まお", "おちつき"
    if "/" in after:
        sp, _, st = after.partition("/")
        return sp.strip() or "まお", st.strip() or "ノーマル"
    return after, "ノーマル"


ROLE_FEMALE_LEAD = ("イッチ", "スレ主", "投稿者", "主", "嫁", "妹", "妻", "娘", "私")
ROLE_FEMALE_SHARP = ("義母", "姑", "トメ", "兄嫁", "義姉", "義妹", "姉", "母", "ママ友")
ROLE_MALE_REL = ("兄", "長男", "夫", "旦那", "義父", "弟", "父", "上司", "社長")
ROLE_CROWD = ("スレ民", "名無し", "名無しさん", "住民", "コメント")


def role_voice(who: str = "") -> tuple[str, str]:
    """Distinct Japanese VOICEVOX voices per speaker role on Channel 12 ('2ch')."""
    w = (who or "").strip()
    if not w:
        return SPEAKER, STYLE
    if any(k in w for k in ROLE_FEMALE_SHARP):
        return "四国めたん", "ツンツン"
    if any(k in w for k in ROLE_MALE_REL):
        return "玄野武宏", "ノーマル"
    if any(k in w for k in ROLE_CROWD):
        return "剣崎雌雄", "ノーマル"
    if any(k in w for k in ROLE_FEMALE_LEAD):
        return "No.7", "アナウンス"
    return "冥鳴ひまり", "ノーマル"


def voice_name(choice=""):
    """(name, style) of the voice: 青山龍星/ノーマル by default, or AivisSpeech speaker when `aivis:...` is chosen."""
    if is_aivis_choice(choice):
        return parse_aivis_voice(choice)
    return SPEAKER, STYLE


def voice_credit(choice="", others=(), beats=(), multi_voice=False):
    """The credit VOICEVOX / AivisSpeech asks for, on screen and in credits.txt."""
    if is_aivis_choice(choice):
        return f"AivisSpeech:{parse_aivis_voice(choice)[0]}"
    names = []
    aivis_names = []
    for one in (choice, *others):
        if is_aivis_choice(one):
            an = parse_aivis_voice(one)[0]
            if an not in aivis_names:
                aivis_names.append(an)
            continue
        name = voice_name(one)[0]
        if name not in names:
            names.append(name)
    if beats:
        for beat in beats:
            for r_tok in getattr(beat, "voice_roles", ()) or ():
                if not r_tok:
                    continue
                if is_aivis_choice(r_tok):
                    an = parse_aivis_voice(r_tok)[0]
                    if an not in aivis_names:
                        aivis_names.append(an)
                else:
                    rname = resolve_koshitsu_role_voice(r_tok)[0]
                    if rname not in names:
                        names.append(rname)
    if multi_voice and beats:
        for beat in beats:
            for idx in range(len(beat.lines)):
                info = beat.posts[idx] if getattr(beat, "posts", ()) and idx < len(beat.posts) else None
                rname = role_voice(info[0] if info else "")[0]
                if rname not in names:
                    names.append(rname)
    parts = [f"VOICEVOX:{name}" for name in names] + [f"AivisSpeech:{name}" for name in aivis_names]
    return "、".join(parts)


def speaker_id_for(name: str, wanted: str, speakers_cache=None) -> int:
    speakers = speakers_cache if speakers_cache is not None else json.loads(request("/speakers"))
    found = next((style["id"] for speaker in speakers if speaker["name"] == name
                  for style in speaker["styles"] if style["name"] == wanted), None)
    if found is None:
        found = next((speaker["styles"][0]["id"] for speaker in speakers if speaker["name"] == name and speaker.get("styles")), None)
    if found is None:
        available = ", ".join(f"{speaker['name']}/{style['name']}" for speaker in speakers for style in speaker["styles"])
        raise RuntimeError(f"VOICEVOX voice {name}/{wanted} not found in this engine. Available: {available}")
    return found


def speaker_id(choice=""):
    """The engine's id of the one voice (`voice_name`: `choice` is not read)."""
    name, wanted = voice_name(choice)
    return speaker_id_for(name, wanted)


SOURCE_LOUDNESS = -17   # LUFS: a line of the source's own sound stands as loud as the voice (about -16 before the mix)


def source_sound(path, rate):
    """The sound of a file of the repository (a clip the owner's source video gave: its hook, a line of its
    dialogue), mono 16-bit at the voice's rate and brought to the voice's loudness, as raw frames. The ghost-story
    channel (owner, 30/11/2026: "lấy giọng của họ luôn đc ko"): the line is heard in the source's own voice."""
    file = Path(__file__).resolve().parent.parent / path
    if not file.is_file():
        raise FileNotFoundError(f"sound of a line not found: {path}")
    return subprocess.run(["ffmpeg", "-v", "error", "-i", str(file), "-vn",
                           "-af", f"loudnorm=I={SOURCE_LOUDNESS}:TP=-1.5:LRA=11,aresample={rate}",
                           "-ac", "1", "-ar", str(rate), "-f", "s16le", "-"],
                          check=True, capture_output=True).stdout


def fallback_spoken_times(text, query, duration):
    """Mora-and-pause-aware character timestamps when quotes/say cause `spoken_times` stretch counts to differ."""
    from .render import reading_weight
    phrases = query.get("accent_phrases") or []
    mora_spans = []
    clock = query.get("prePhonemeLength") or 0.0
    pause_scale = query.get("pauseLengthScale") or 1.0
    for idx, phr in enumerate(phrases):
        for m in phr.get("moras") or ():
            ml = (m.get("consonant_length") or 0.0) + (m.get("vowel_length") or 0.0)
            mora_spans.append((clock, clock + ml))
            clock += ml
        pm = phr.get("pause_mora")
        if pm and idx < len(phrases) - 1:
            clock += (pm.get("vowel_length") or 0.0) * pause_scale
    total = clock + (query.get("postPhonemeLength") or 0.0)
    if not mora_spans or total <= 0 or duration <= 0:
        return None
    scale = duration / total
    mora_spans = [(a * scale, b * scale) for a, b in mora_spans]
    weights = [max(0.0, reading_weight(ch)) for ch in text]
    w_sum = sum(weights)
    if w_sum <= 0:
        return None
    n_m = len(mora_spans)

    def time_at_mora(pos: float, is_end: bool) -> float:
        pos = max(0.0, min(float(n_m), pos))
        if pos >= n_m:
            return mora_spans[-1][1]
        idx = int(pos)
        frac = pos - idx
        if frac <= 1e-6 and idx > 0 and is_end:
            return mora_spans[idx - 1][1]
        a, b = mora_spans[idx]
        return a + (b - a) * frac

    times = []
    acc = 0.0
    last_t = mora_spans[0][0]
    for w in weights:
        if w <= 0:
            times.append((last_t, last_t))
        else:
            m0 = (acc / w_sum) * n_m
            acc += w
            m1 = (acc / w_sum) * n_m
            t0 = max(last_t, time_at_mora(m0, False))
            t1 = max(t0, time_at_mora(m1, True))
            times.append((t0, t1))
            last_t = t1
    return times


def _chapter_chime_pcm(seconds: float, rate: int) -> bytes:
    """Soft, refined documentary harmonic chime (-30 dBFS crystal/temple overtone, 0% bass thud) for 1.7s Chapter Cards."""
    import array
    import math

    frames = max(0, round(rate * seconds))
    if frames <= 0:
        return b""
    buf = array.array("h", [0] * frames)
    attack = max(1, round(rate * 0.038))
    tail_fade = max(1, round(rate * 0.16))
    for i in range(frames):
        t = i / rate
        env = math.exp(-2.45 * t)
        if i < attack:
            env *= 0.5 * (1.0 - math.cos(math.pi * i / attack))
        if i > frames - tail_fade:
            env *= max(0.0, (frames - i) / tail_fade)
        # Warm C5 (528 Hz) + G5 (792 Hz) + soft C6 (1056 Hz) documentary bell harmonic
        sig = (
            0.62 * math.sin(2.0 * math.pi * 528.0 * t)
            + 0.26 * math.sin(2.0 * math.pi * 792.0 * t) * math.exp(-1.2 * t)
            + 0.12 * math.sin(2.0 * math.pi * 1056.0 * t) * math.exp(-2.8 * t)
        )
        val = int(round(32767.0 * 0.032 * env * sig))
        buf[i] = max(-32767, min(32767, val))
    return buf.tobytes()


def narration(beats, destination: Path, speed, line_pause=0.0, scene_pause=0.0, exact=False, speaker_choice="",
              warm=False, multi_voice=False, punchlines=(), chapter_leads=()):
    """The voice of every line, one after the other, with `line_pause` seconds of silence after each line (a quote
    also gets one before it and a longer one after it) and `scene_pause` more at the end of each scene.
    `exact` ("fx": text): a caption starts when the voice reaches it, not at its share of the characters.
    `warm` ("neon" style): slightly deeper, calmer late-night baritone warmth (`pitchScale=-0.015`).
    `multi_voice` ("2ch" style): distinct male/female VOICEVOX voices per character `who`."""
    global _ACTIVE_BASE_URL
    prev_base = _ACTIVE_BASE_URL
    use_aivis = is_aivis_choice(speaker_choice)
    if use_aivis:
        aivis_base = os.environ.get("AIVIS_URL") or AIVIS
        try:
            with urlopen(Request(aivis_base + "/version"), timeout=2.5):
                _ACTIVE_BASE_URL = aivis_base
        except Exception as exc:
            if os.environ.get("ALLOW_AIVIS_FALLBACK") == "1":
                print(f"warning: AivisSpeech unavailable at {aivis_base}; falling back to VOICEVOX", flush=True)
                use_aivis = False
                _ACTIVE_BASE_URL = os.environ.get("VOICEVOX_URL") or VOICEVOX
            else:
                raise RuntimeError(
                    f"AivisSpeech requested ({speaker_choice!r}) but unavailable at {aivis_base} "
                    f"(silent male VOICEVOX fallback is disabled)"
                ) from exc
    ids = {}
    aivis_ids = {}
    speakers_list = None
    aivis_speakers_list = None
    default_vv_base = os.environ.get("VOICEVOX_URL") or VOICEVOX
    aivis_base_url = os.environ.get("AIVIS_URL") or AIVIS

    def line_voice_target(beat, index: int) -> tuple[int, bool, str]:
        """Return `(speaker_id, is_aivis_line, base_url)` allowing mixed 2-character dialogue (e.g. K13 husband+wife)."""
        global _ACTIVE_BASE_URL
        nonlocal speakers_list, aivis_speakers_list
        v_roles = getattr(beat, "voice_roles", ()) or ()
        role_tok = v_roles[index].strip() if index < len(v_roles) and isinstance(v_roles[index], str) else ""
        if role_tok and is_aivis_choice(role_tok) and not multi_voice:
            prev_u = _ACTIVE_BASE_URL
            try:
                with urlopen(Request(aivis_base_url + "/version"), timeout=2.0):
                    _ACTIVE_BASE_URL = aivis_base_url
                if aivis_speakers_list is None:
                    aivis_speakers_list = json.loads(request("/speakers"))
                sp_n, st_n = parse_aivis_voice(role_tok)
                akey = (sp_n, st_n)
                if akey not in aivis_ids:
                    aivis_ids[akey] = speaker_id_for(sp_n, st_n, aivis_speakers_list)
                return aivis_ids[akey], True, aivis_base_url
            except Exception as exc:
                _ACTIVE_BASE_URL = prev_u
                if os.environ.get("ALLOW_AIVIS_FALLBACK") == "1":
                    role_tok = "wife"
                else:
                    raise RuntimeError(
                        f"AivisSpeech per-line voice_role ({role_tok!r}) unavailable at {aivis_base_url}"
                    ) from exc
            finally:
                _ACTIVE_BASE_URL = prev_u
        if role_tok and not use_aivis and not multi_voice:
            _ACTIVE_BASE_URL = default_vv_base
            if speakers_list is None:
                speakers_list = json.loads(request("/speakers"))
            v_key = resolve_koshitsu_role_voice(role_tok, speakers_list)
            if v_key not in ids:
                ids[v_key] = speaker_id_for(v_key[0], v_key[1], speakers_list)
            return ids[v_key], False, default_vv_base
        if not multi_voice:
            active_u = aivis_base_url if use_aivis else default_vv_base
            _ACTIVE_BASE_URL = active_u
            if "default" not in ids:
                if use_aivis:
                    sp_n, st_n = parse_aivis_voice(speaker_choice)
                    speakers_list = json.loads(request("/speakers"))
                    ids["default"] = speaker_id_for(sp_n, st_n, speakers_list)
                else:
                    ids["default"] = speaker_id()
            return ids["default"], use_aivis, active_u
        _ACTIVE_BASE_URL = default_vv_base
        info = beat.posts[index] if getattr(beat, "posts", ()) and index < len(beat.posts) else None
        v_key = role_voice(info[0] if info else "")
        if v_key not in ids:
            if speakers_list is None:
                speakers_list = json.loads(request("/speakers"))
            ids[v_key] = speaker_id_for(v_key[0], v_key[1], speakers_list)
        return ids[v_key], False, default_vv_base

    is_rekishi_doc = len(chapter_leads) > 0
    captions = []
    intervals = []
    position = 0.0
    rate = 24000
    try:
      with wave.open(str(destination), "wb") as output:
        output.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        def silence(seconds):
            nonlocal position
            frames = round(rate * seconds)
            if frames > 0:
                output.writeframesraw(b"\x00\x00" * frames)
                position += frames / rate

        for b_idx, beat in enumerate(beats):
            start = position
            chap_sec = float(chapter_leads[b_idx]) if b_idx < len(chapter_leads) and chapter_leads[b_idx] else 0.0
            if chap_sec > 0.0:
                chime_raw = _chapter_chime_pcm(chap_sec, rate)
                if chime_raw:
                    output.writeframesraw(chime_raw)
                    position += (len(chime_raw) // 2) / rate
            b_punch = punchlines[b_idx] if b_idx < len(punchlines) else ()
            for index, line in enumerate(beat.lines):
                speaker, line_is_aivis, line_base_url = line_voice_target(beat, index)
                _ACTIVE_BASE_URL = line_base_url
                eff_lp_pre = line_pause if is_rekishi_doc else min(line_pause, 0.10 if line_is_aivis else 0.14)
                if index in beat.quotes and index:
                    silence(eff_lp_pre)
                chunks = caption_chunks(line)
                sound = beat.sounds[index] if index < len(beat.sounds) else ""
                if sound:   # the ghost-story channel: the source's own sound (a line of its dialogue, the hook)
                    frames = source_sound(sound, rate)
                    duration = len(frames) / 2 / rate
                    output.writeframesraw(frames)
                    times = None
                else:
                    if line_is_aivis and (is_rekishi_doc or warm):
                        raw_say = beat.say[index] if beat.say and index < len(beat.say) else ""
                        spoken = _rekishi_aivis_spoken(line, raw_say)
                    else:
                        spoken = beat.say[index] if beat.say else line
                    is_punch_line = index < len(b_punch) and bool(b_punch[index])
                    query = json.loads(request("/audio_query", params={"text": spoken, "speaker": speaker},
                                               data=b""))
                    if is_rekishi_doc:
                        # NHK documentary ma (間): full human comma breathing (0.96) & pure native Style-Bert-VITS2
                        # neural waveform (pitchScale=0.0, intonationScale=1.0 avoids PyWorld vocoder artifacts).
                        q_spd = max(1.00, speed * 0.98) if index in beat.quotes else speed
                        query.update(speedScale=q_spd, pitchScale=0.0, intonationScale=1.0,
                                     prePhonemeLength=0.08, postPhonemeLength=0.14,
                                     pauseLengthScale=0.96, outputSamplingRate=rate, outputStereo=False)
                    elif line_is_aivis:
                        # Short-form AivisSpeech (`kotoba` まお/おちつき or K13 wife dialogue): pure Style-Bert-VITS2 neural prosody
                        v_roles_ln = getattr(beat, "voice_roles", ()) or ()
                        r_tok_ln = v_roles_ln[index] if index < len(v_roles_ln) else ""
                        sp_aivis, _ = parse_aivis_voice(r_tok_ln if is_aivis_choice(r_tok_ln) else speaker_choice)
                        base_spd = min(1.26, speed * 1.08) if sp_aivis == "まお" else speed
                        q_spd = max(1.06, base_spd * 0.97) if index in beat.quotes else base_spd
                        query.update(speedScale=q_spd, pitchScale=0.0, intonationScale=1.0,
                                     prePhonemeLength=0.03, postPhonemeLength=0.06,
                                     pauseLengthScale=0.68, outputSamplingRate=rate, outputStereo=False)
                    elif warm:
                        query.update(speedScale=speed, pitchScale=-0.015, intonationScale=1.08,
                                     prePhonemeLength=0.035, postPhonemeLength=0.065,
                                     pauseLengthScale=0.68, outputSamplingRate=rate, outputStereo=False)
                    elif is_punch_line:
                        # Comedic ma (間): distinct pre-beat + expressive intonation without turning into rushed 1.31x chatter
                        p_spd = min(1.22, speed * 1.03) if speed <= 1.20 else min(1.34, speed * 1.04)
                        query.update(speedScale=p_spd, intonationScale=1.18,
                                     prePhonemeLength=0.10, postPhonemeLength=0.14,
                                     pauseLengthScale=0.70, outputSamplingRate=rate, outputStereo=False)
                    elif index in beat.quotes:
                        query.update(speedScale=max(1.04, speed * 0.96), intonationScale=1.10,
                                     prePhonemeLength=0.05, postPhonemeLength=0.09,
                                     pauseLengthScale=0.72, outputSamplingRate=rate, outputStereo=False)
                    else:
                        query.update(speedScale=speed, prePhonemeLength=0.035, postPhonemeLength=0.065,
                                     pauseLengthScale=0.66, outputSamplingRate=rate, outputStereo=False)
                    wav = request("/synthesis", params={"speaker": speaker}, data=json.dumps(query).encode())
                    with wave.open(BytesIO(wav)) as segment:
                        ch_n, sw_n, sr_n = segment.getnchannels(), segment.getsampwidth(), segment.getframerate()
                        raw_pcm = segment.readframes(segment.getnframes())
                    if (ch_n, sw_n, sr_n) != (1, 2, rate):
                        raw_pcm = subprocess.run(
                            ["ffmpeg", "-v", "error", "-f", "wav", "-i", "pipe:0",
                             "-ac", "1", "-ar", str(rate), "-f", "s16le", "-"],
                            input=wav, check=True, capture_output=True,
                        ).stdout
                    duration = (len(raw_pcm) // 2) / rate
                    output.writeframesraw(raw_pcm)
                    plain_text = "".join(chunk.replace("\n", "") for chunk in chunks)
                    try:   # the real moment of every character; any surprise in the answer: the estimate, as before
                        times = spoken_times(plain_text, query, duration)
                    except (AttributeError, KeyError, TypeError, ValueError):
                        times = None
                    if times is None and (warm or exact):
                        try:
                            times = fallback_spoken_times(plain_text, query, duration)
                        except (AttributeError, KeyError, TypeError, ValueError):
                            times = None
                captions += line_captions(chunks, position, duration, times, exact)
                position += duration
                is_last = (b_idx == len(beats) - 1 and index == len(beat.lines) - 1)
                is_punch = index < len(b_punch) and bool(b_punch[index])
                eff_lp = line_pause if is_rekishi_doc else min(line_pause, 0.10 if use_aivis else 0.14)
                if is_punch and not is_last:
                    silence(max(0.22, eff_lp * 2.2))
                elif not is_last:
                    silence(eff_lp * (1.35 if index in beat.quotes else 1.0))
            if b_idx < len(beats) - 1 or not b_punch or not b_punch[-1]:
                eff_sp = scene_pause if is_rekishi_doc else min(scene_pause, 0.18 if use_aivis else 0.24)
                silence(eff_sp)
            intervals.append((start, position))
    finally:
        _ACTIVE_BASE_URL = prev_base
    return intervals, captions
