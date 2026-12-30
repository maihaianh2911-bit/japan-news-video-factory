"""Unit tests for the 16:9 (1920x1080) Long-Form History Documentary Engine (`news/rekishi.py`).

Tests:
1. `nihonshi` & `sekaishi` distinct themes, default speakers, and schema validation (`rekishi_problems`).
2. Furigana (`ふりがな` / `ルビ`) tokenization (`parse_ruby_tokens`, `slice_ruby_tokens`) & widescreen chunking (`rekishi_caption_chunks`).
3. Full `1920x1080` frame rendering across Opening Paradox Hook, `1.7s` Chapter Card, Portrait-safe Archival Ken Burns,
   3D Shaded Topographic Relief Map, and Furigana-topped Mincho subtitle bar.
4. `9:16` (`1080x1920`) TikTok Portrait Cover PNG & `16:9` (`1920x1080`) YouTube Thumbnail PNG generation.
5. Soft documentary acoustic chime synthesis (`voice._chapter_chime_pcm`) & `chapter_leads` interval alignment.
"""
from __future__ import annotations

from datetime import date
from io import BytesIO
import json
from pathlib import Path
import sys
import tempfile
import wave

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from news import custom, rekishi, render, voice  # noqa: E402
from news.sources import Release  # noqa: E402
from news.story import Beat  # noqa: E402
from news.visuals import Photo  # noqa: E402


def test_ruby_and_chunking():
    plain = "幕末の京都を震え上がらせた最強の剣客集団・新選組は、なぜたった6年で散ったのか。"
    markup = "幕末[ばくまつ]の京都[きょうと]を震[ふる]え上[あ]がらせた最強[さいきょう]の剣客集団[けんかくしゅうだん]・新選組[しんせんぐみ]は、なぜたった6年[ろくねん]で散[ち]ったのか。"
    toks = rekishi.parse_ruby_tokens(plain, markup)
    assert "".join(b for b, _ in toks) == plain
    ruby_map = {b: r for b, r in toks if r}
    assert ruby_map["新選組"] == "しんせんぐみ"
    assert ruby_map["最強"] == "さいきょう"
    assert "6年" not in ruby_map  # Arabic-digit tokens keep clean native kerning without wide kana ruby
    assert ruby_map["散"] == "ち"

    chunks = rekishi.rekishi_caption_chunks(plain)
    assert len(chunks) == 1
    rows = chunks[0].splitlines()
    assert 1 <= len(rows) <= 2
    assert "".join(rows) == plain
    pos = 0
    for r_str in rows:
        sub = rekishi.slice_ruby_tokens(toks, pos, pos + len(r_str))
        assert "".join(b for b, _ in sub) == r_str
        pos += len(r_str)


def test_themes_and_schema():
    d_nihon = {"style": "rekishi", "rekishi": {"theme": "nihonshi"}}
    d_sekai = {"style": "rekishi", "rekishi": {"theme": "sekaishi"}}
    assert rekishi.get_theme(d_nihon)["bg_hex"] == "#0B0A0A"
    assert rekishi.get_theme(d_nihon)["accent_hex"] == "#D63826"
    assert rekishi.get_theme(d_nihon)["default_speaker"] == "aivis:阿井田 茂/Calm"
    assert rekishi.get_theme(d_sekai)["bg_hex"] == "#07101D"
    assert rekishi.get_theme(d_sekai)["accent_hex"] == "#DF9B38"
    assert rekishi.get_theme(d_sekai)["default_speaker"] == "aivis:Shinjou Tomoharu/ノーマル"

    bad = {
        "style": "rekishi",
        "rekishi": {"theme": "mars"},
        "scenes": [{"lines": [{"text": "新選組は散った。", "ruby": "新選組[しんせんぐみ]は滅[ほろ]びた。"}]}],
    }
    probs = rekishi.rekishi_problems(bad)
    assert len(probs) == 2


def test_rendering_and_covers():
    tall_portrait = Photo(Image.new("RGB", (1200, 1800), (88, 76, 68)), "", "Hijikata", "田本研造", "Public domain", "")
    wide_relief = Photo(Image.new("RGB", (2560, 1440), (26, 48, 66)), "", "Relief", "GSI DEM", "Public domain", "")
    beats = [
        Beat("導入", "最強の剣客集団は、\nなぜたった6年で散ったのか", ("最強の剣客集団・新選組は、なぜたった6年で散ったのか。",), era="1863–1869"),
        Beat("第一章", "京都を染めた剣", ("近藤勇と土方歳三は浪士を束ねた。",), era="1863年 京都"),
        Beat("立体地図", "鳥羽・伏見の戦い", ("鳥羽・伏見で最新大砲が待ち受けていた。",), era="1868年1月"),
    ]
    rel = Release(
        url="",
        title="新選組",
        published=date(2026, 12, 30),
        publisher="Test",
        paragraphs=(),
        style="rekishi",
        kicker="幕末ドキュメント",
        masthead="新選組",
        keywords=("新選組", "たった6年"),
        extra={
            "rekishi": {"theme": "nihonshi", "topic": "新選組", "years": "1863–1869"},
            "scene_rekishis": [
                {"kind": "hook", "hook_layout": "left_stage"},
                {"kind": "archive", "chapter": "第一章", "chapter_title": "京都を染めた浅葱色の剣", "chapter_seconds": 1.7, "stamp": "1863年 京都"},
                {
                    "kind": "map",
                    "stamp": "1868年1月 鳥羽・伏見",
                    "stamp_flag": ["MAKOTO", "KINKI"],
                    "map": {
                        "title": "京都〜鳥羽・伏見",
                        "box": [135.53, 34.85, 135.93, 35.05],
                        "routes": [{"path": [[135.75, 35.01], [135.75, 34.94]], "color": "#D63826"}],
                        "callouts": [
                            {"at": [135.769, 35.011], "flag": "MAKOTO", "title": "池田屋", "sub": "新選組白兵戦"},
                            {"at": [135.75, 34.94], "flag": "KINKI", "title": "鳥羽・伏見", "sub": "薩長軍砲兵陣地"},
                        ],
                    },
                },
            ],
            "line_rubies": [
                ("最強[さいきょう]の剣客集団[けんかくしゅうだん]・新選組[しんせんぐみ]は、なぜたった6年[ろくねん]で散[ち]ったのか。",),
                ("近藤勇[こんどういさみ]と土方歳三[ひじかたとしぞう]は浪士[ろうし]を束[たば]ねた。",),
                ("鳥羽[とば]・伏見[ふしみ]で最新大砲[さいしんたいほう]が待[ま]ち受[う]けていた。",),
            ],
        },
    )
    photos = {0: [tall_portrait], 1: [tall_portrait], 2: [wide_relief]}
    assert rekishi.chapter_leads_of(rel) == (0.0, 1.7, 0.0)

    with tempfile.TemporaryDirectory(prefix="rekishi-test-") as td:
        out = Path(td)
        render.use_style("rekishi")
        render.stills(beats, rel, photos, out)
        stills = sorted(out.glob("scene-*.jpg"))
        assert len(stills) == 4  # hook + chapter card + archive + 3D map
        for sf in stills:
            with Image.open(sf) as im:
                assert im.size == (1920, 1080), f"{sf.name}: {im.size}"
                assert float(np.asarray(im.convert("L"), dtype=np.float32).std()) > 8.0

        c9 = rekishi.generate_rekishi_cover_9x16(rel, beats, photos, rekishi.THEMES["nihonshi"])
        c16 = rekishi.generate_rekishi_cover_16x9(rel, beats, photos, rekishi.THEMES["sekaishi"])
        assert c9.size == (1080, 1920)
        assert c16.size == (1920, 1080)
        ff_cmd = rekishi._rekishi_ffmpeg_cmd(out / "v.wav", rel, 20.0, out / "video.mp4")
        assert "1920x1080" in ff_cmd and str(out / "video.mp4") == ff_cmd[-1]


def test_chapter_chime_narration():
    pcm = voice._chapter_chime_pcm(1.7, 24000)
    assert len(pcm) == 2 * round(1.7 * 24000)

    beats = [Beat("一", "", ("テストです。",)), Beat("二", "", ("次の章です。",))]

    def fake_req(path, *, params=None, data=None):
        if path == "/speakers":
            return json.dumps([{"name": voice.SPEAKER, "styles": [{"name": voice.STYLE, "id": 13}]}]).encode()
        if path == "/audio_query":
            return json.dumps({
                "accent_phrases": [{"moras": [{"text": "テ", "consonant": "t", "consonant_length": 0.1, "vowel": "e", "vowel_length": 0.2, "pitch": 5.0}], "accent": 1, "pause_mora": None}],
                "speedScale": 1.0, "prePhonemeLength": 0.05, "postPhonemeLength": 0.05, "pauseLengthScale": 0.72,
            }).encode()
        buf = BytesIO()
        with wave.open(buf, "wb") as w:
            w.setparams((1, 2, 24000, 0, "NONE", "not compressed"))
            w.writeframes(b"\x00\x00" * 24000)  # 1.0s
        return buf.getvalue()

    orig_req = voice.request
    try:
        voice.request = fake_req
        with tempfile.TemporaryDirectory(prefix="rekishi-voice-") as td:
            intervals, caps = voice.narration(beats, Path(td) / "v.wav", 1.1, 0.3, 0.35, exact=True, chapter_leads=(0.0, 1.7))
    finally:
        voice.request = orig_req

    assert abs(intervals[0][1] - 1.65) < 0.02
    # Scene 2 starts at 1.65s (1.0s + 0.3s line_pause + 0.35s scene_pause), plays 1.70s chapter chime -> caption[1] at 3.35s!
    assert abs(intervals[1][0] - 1.65) < 0.02
    assert abs(caps[1].start - 3.35) < 0.02


def main():
    test_ruby_and_chunking()
    test_themes_and_schema()
    test_rendering_and_covers()
    test_chapter_chime_narration()
    print("rekishi_test: all 4 test groups (ruby, themes, 1920x1080 stills + 9:16 cover, 1.7s chapter chime) passed.")


if __name__ == "__main__":
    main()
