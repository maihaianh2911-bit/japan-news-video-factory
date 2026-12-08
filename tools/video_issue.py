"""Open the issue of one video, its title starting with the exact name of its channel.

Owner, 30/11/2026 (looking at GitHub's "Created by me" list of issues): "Làm cách nào để tất cả video mai làm đều đc đẩy
lên phần created by me, và phần tên kênh chính xác (cẩn thận nhầm)". So **every video has one issue, opened with this
tool**, before its story is pushed:

    python tools/video_issue.py <channel number> "<Japanese title>" "<the idea in Vietnamese>" [--note "<text>"]

It prints the issue's number (write it as the story's "issue") and its address. The title is
    [<number>. <channel name>] <Japanese title> — <the idea in Vietnamese>
with the channel's name exactly as in the list of the 14 channels (`docs/KENH-NHAT.md` of japan-video-factory; names updated on 5/12/2026); the issue carries the channel's own label (same words, made the first time) and the
busy label of this repo (channels 2 and 12 also `remix`, `k10`, `remix-plan`, which the steps of AGENT_REMIX.md read). The tool refuses a channel this repo does
not make (it names the repo that does), a number that is not a channel, and a GitHub account that is not the owner's:
the issues must stand in the owner's "Created by me".

    python tools/video_issue.py --list        the 14 channels, their repo and their label
    python tools/video_issue.py --labels      make the labels of this repo's channels (the tool also makes one when needed)
    python tools/video_issue.py --check <issue> <channel>[,<channel>]   says whether the issue is one of that channel
    python tools/video_issue.py --story stories/<name>.json     the channel of a story, from its issue's title, and
                                                                whether its seal or frame, its table of DA-LAM.md
                                                                and the people its first line names say the same
                                                                (it stops on a mismatch, exit code 3)
    python tools/video_issue.py --deliver stories/<name>.json <folder>   the same check, then the finished video and its
                                                                caption from the renders branch, saved as
                                                                kenh<N>-<name>.mp4 and kenh<N>-<name>-caption.txt
    python tools/video_issue.py --confirm stories/<name>.json "<the owner's words>"   only when --story stopped on
                                                                what the first line names and the owner, asked in the
                                                                chat, said which channel the video is: recorded on the
                                                                issue (a label and a comment), --story then passes

The channel number of a video comes from one place, the title of its issue (owner, 04/12/2026: "cái này mà nhầm là đăng
nhầm kênh đấy"): --story is run before the push that sets "stage": "render", and the video is sent to the owner only as
the file --deliver names, its message starting with "Kênh <N> · <name>". The workflow runs --story too before it
renders a story whose issue carries a channel number, and does not render on a mismatch (owner, 04/12/2026, told that
channels 2 and 12 could only be told apart by their table: "ko thể sửa đc à").

The workflows start their own opening steps only for the old titles (`[Tin Nhật]`, `[K…`); in a chat that does not
matter: the chat does every step, the workflow still moves the step labels by the story's "issue".
"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.parse import quote

NEWS, REMIX = "maihaianh2911-bit/japan-news-video-factory", "maihaianh2911-bit/japan-remix-video-factory"
# number: (name, repo, colour of its label, what it makes) — the list of 4/12/2026: 4 topics, one format a channel
# (docs/KENH-NHAT.md; CLAUDE.md, "The 14 channels after 4/12/2026"). Channels 6 and 8–14 changed their format that day,
# and 10–14 their name: the issues opened before keep their old titles and labels.
CHANNELS = {
    1: ("Hoàng gia Nhật trước Reiwa", NEWS, "b60205", "Hoàng gia Nhật: không ép một loại — tranh cãi, hậu trường (皇室秘話) và loại cũ đã có view (皇室の物語)"),
    7: ("Hậu trường Hoàng gia Nhật", NEWS, "0e8a16", "Hoàng gia Nhật: hậu trường cung đình, đối lập và màn giải vây (皇室秘話)"),
    13: ("Gia đình Thiên hoàng Reiwa", NEWS, "d11f1f", "Hoàng gia Nhật: gia đình Thiên hoàng Reiwa — 神対応 và tình cảm ấm áp"),
    14: ("Người hùng giữa lằn sinh tử", NEWS, "4b0082", "Quyết định sinh tử & người hùng đời thực (もちもちラボ: 1 người cứu sống tập thể, khung trắng mochi)"),
    3: ("Chuyện đời sao Nhật", NEWS, "e99695", "Ngôi sao giải trí: gia đình sao đã mất & sao còn sống vượt biến cố (家族の物語 / あの人の今)"),
    4: ("Khoảnh khắc đẹp của sao Nhật", NEWS, "f9d0c4", "Ngôi sao: khoảnh khắc cảm động / 神対応 từ radar YouTube 2 tuần gần nhất (人物伝)"),
    10: ("Bóng chày và thể thao Nhật", NEWS, "0052cc", "Bóng chày & thể thao Nhật: 1 trận / 1 khoảnh khắc từ radar YouTube 2 tuần (球界秘話 / 伝説の瞬間)"),
    11: ("Lòng tốt của người Nhật", NEWS, "5319e7", "Người thường Nhật tử tế qua mắt khách nước ngoài (知られざる日本の輝き, khung omotenashi)"),
    5: ("Đấu trí thời Sengoku", NEWS, "8b4513", "Lịch sử: giai thoại đấu trí / đối đáp chúa công & võ tướng, khung sengoku tràn viền"),
    6: ("Ký ức Shōwa", NEWS, "c5a572", "Ký ức đời thường thời Shōwa (今ならありえない昭和の〇〇4選, tranh AI hoài niệm khung dagashi)"),
    8: ("Bí ẩn khoa học và khảo cổ", NEWS, "3a3a3a", "Hồ sơ khoa học · kỹ thuật · khảo cổ & bí ẩn chưa giải mã (深淵のアーカイブ: …3選 & 1 chủ đề sâu, khung shinen)"),
    9: ("Nhật Bản bị lãng quên", NEWS, "fbca04", "Lịch sử: sự thật ẩn giấu / làng biến mất / cấm địa có thật ở Nhật …3選, khung showa"),
    2: ("Nét đẹp Hoàng gia Anh", REMIX, "1d76db", "Hoàng gia Anh (k10): 神対応, hóm hỉnh kiểu Anh & tình cảm gia đình ấm áp (英国王室の物語)"),
    12: ("Bí mật Hoàng gia Anh", REMIX, "006b75", "Hoàng gia Anh (k10): sóng gió cung đình, đối đầu スカッと & bí mật hậu trường (英国王室秘話)"),
}
# Issue titles already in use before the channel rename on 5 December.
PREVIOUS_NAMES = {
    1: "Hoàng gia Nhật",
    2: "Hoàng gia Anh",
    3: "Người nổi tiếng A",
    4: "Người nổi tiếng B",
    5: "Lịch sử A",
    6: "Lịch sử B",
    7: "Hoàng gia 2",
    8: "Lịch sử C",
    9: "Lịch sử D",
    10: "Người nổi tiếng C",
    11: "Người nổi tiếng D",
    12: "Hoàng gia Anh 2",
    13: "Hoàng gia 3",
    14: "Hoàng gia 4",
}

# The seal (kicker) of a story and the channels it is the seal of (CLAUDE.md of japan-news-video-factory, the table of
# "The rules of each kind of video"); the list frame showa (no seal) is channels 9, 11 and 14's; a k10 story is
# channel 2's or 12's. A story whose issue is of another channel was opened under the wrong number.
# 皇室秘話 is channel 1's too since 8/12/2026: the owner posts the palace-controversy videos on account 1 and no longer
# holds channel 1 to one kind ("ko ép nữa, chỉ cần hay là đc"; CLAUDE.md, "8/12/2026: only channel 1 matters").
SEALS = {"皇室の物語": {1}, "皇室の話題": {1}, "皇室秘話": {1, 7}, "令和の皇室": {13}, "皇室の絆": {13}, "皇室を離れて": {13},
         "夫婦の物語": {3}, "家族の物語": {3}, "昭和のスター": {3}, "あの人の今": {3}, "人物伝": {4},
         "球界秘話": {10}, "伝説の瞬間": {10}, "戦国の物語": {5},
         "江戸の物語": {5}, "明治の物語": {5}, "幕末の物語": {5}, "平安の物語": {5}, "鎌倉の物語": {5}, "日本の歴史": {5}}
SEALED_CHANNELS = {n for group in SEALS.values() for n in group}
FRAMES = {"showa": {9}, "sengoku": {5}, "shinen": {8}, "dagashi": {6}, "omotenashi": {11}, "mochi": {14}}
REQUIRED_FRAMES = {6: "dagashi", 8: "shinen", 11: "omotenashi", 14: "mochi"}
ENGINES = {"k10": {2, 12}}
# Channels that share one look (2 and 12: the same engine channel, frame, voice and music; 9, 11 and 14: the list
# frame showa) are told apart by what the first line of the story names: the hook names the main person, and a list
# opens on its title read aloud (the channels' rules in CLAUDE.md). For the stories dated from SPLIT, the day the
# formats were split: a first line that names only another channel's people or words, or a first line and a title that
# name nothing of the issue's own channel, means the issue was opened under the wrong number. A first line that names
# both sides is left to the eye (the main person decides): the tool says so and counts the whole script.
SPLIT = "2026-12-04"
ALIKE = (
    ("channel", "k10", {
        2: ("エリザベス", "女王", "フィリップ", "マーガレット", "ジョージ6世", "ジョージ六世", "皇太后"),
        12: ("ダイアナ", "ウィリアム", "キャサリン", "ケイト", "ハリー", "ヘンリー王子", "ジョージ王子", "シャーロット",
             "ルイ王子", "メーガン")}),
    ("style", "showa", {
        9: (),
        11: ("芸能人", "芸能界", "俳優", "女優", "歌手", "タレント", "芸人", "アイドル", "スター", "司会者", "アナウンサー"),
        14: ("皇室", "天皇", "皇族", "皇后", "陛下", "宮中", "宮内庁", "皇居", "上皇", "皇太子", "秋篠宮",
             "愛子さま", "雅子さま", "美智子さま", "紀子さま", "佳子さま", "悠仁さま", "内親王", "親王", "宮家", "御所")}),
)
BUSY = {NEWS: "jnews-busy", REMIX: "remix-busy"}
SURE = "Chủ kênh đã xác nhận kênh"   # the label --confirm puts on an issue: the owner said which channel it is
EXTRA = {**{n: ["jnews"] for n, (_, repo, _, _) in CHANNELS.items() if repo == NEWS},
         **{n: ["remix", "k10", "remix-plan"] for n in (2, 12)}}
FOOTER = "\n\n---\n_Generated by [Claude Code](https://claude.ai/code)_"


def gh(*args, data=None):
    for attempt in range(1 if data is not None else 3):   # a read is tried again: the workflow checks before a render
        if attempt:
            time.sleep(4 * attempt)
        run = subprocess.run(["gh", "api", *args], input=json.dumps(data) if data is not None else None,
                             capture_output=True, text=True)
        if run.returncode == 0:
            break
    return run.returncode, run.stdout


def this_repo():
    url = subprocess.run(["git", "-C", str(Path(__file__).resolve().parent.parent), "remote", "get-url", "origin"],
                         capture_output=True, text=True, check=True).stdout.strip()
    return "/".join(url.removesuffix(".git").rstrip("/").split("/")[-2:])


def label_of(number):
    return f"{number}. {CHANNELS[number][0]}"


def title_of(number, japanese, vietnamese):
    return f"[{label_of(number)}] {japanese.strip()} — {vietnamese.strip()}"


def channel_of(title):
    """The channel number whose exact prefix "[<n>. <name>]" starts an issue title, or None."""
    title = (title or "").strip()
    for number in CHANNELS:
        if title.startswith(f"[{label_of(number)}]"):
            return number
    return next((n for n, name in PREVIOUS_NAMES.items() if title.startswith(f"[{n}. {name}]")), None)


def check_issue(repo, issue, allowed):
    """Stops with a message unless issue <issue> of <repo> has the title of one of the channels <allowed>."""
    code, out = gh(f"repos/{repo}/issues/{issue}")
    if code != 0:
        sys.exit(f"could not read issue {issue} of {repo}: {out}")
    title = json.loads(out)["title"]
    found = channel_of(title)
    if found not in allowed:
        names = " or ".join(f"[{label_of(n)}]" for n in allowed)
        sys.exit(f"issue {issue} is not a video of {names}: its title is {title!r}")
    return found, title


def table_info(name):
    """(channel, stopped) of the table of DA-LAM.md that lists the story <name>, or (None, False)."""
    path = Path(__file__).resolve().parent.parent / "DA-LAM.md"
    heading = ""
    for line in (path.read_text(encoding="utf-8").splitlines() if path.exists() else []):
        if line.startswith("#"):
            heading = line
        elif f"`{name}`" in line:
            found = re.search(r"[Kk]ênh (\d+)", heading)
            return (int(found[1]) if found else None), ("ĐÃ DỪNG" in heading.upper())
    return None, False


def table_channel(name):
    """The channel of the table of DA-LAM.md that lists the story <name> (its heading says "kênh <N>"), or None."""
    return table_info(name)[0]


def spoken(line):
    return str(line.get("text", "")) if isinstance(line, dict) else str(line)


def alike(story, name, number):
    """What the first line of a story says of its channel, for the channels that share one look (ALIKE):
    (problems, notes), a problem a pair (English, Vietnamese)."""
    dated = re.search(r"\d{4}-\d{2}-\d{2}", name)
    if dated and dated[0] < SPLIT:   # made before the formats were split: its channel made every such story then
        return [], []
    group = next((words for key, value, words in ALIKE if story.get(key) == value and number in words), None)
    if not group:
        return [], []
    scenes = [scene for scene in story.get("scenes") or [] if isinstance(scene, dict)]
    lines = [spoken(line) for scene in scenes for line in scene.get("lines") or []]
    title = str(story.get("title") or "")
    found, where = {}, ""
    for where, text in (("first line", lines[0] if lines else ""), ("title", title)):
        found = {channel: [word for word in words if word in text] for channel, words in group.items()}
        if any(found.values()):
            break
    sides = [channel for channel in sorted(found) if found[channel]]
    own = "、".join(group[number][:5])
    if not sides:
        if not group[number]:
            return [], []
        return [(f"neither its first line nor its title names anyone or anything of channel {number} ({own}…)",
                 f"câu mở đầu và tên video không nhắc ai, điều gì của kênh {number} ({own}…)")], []
    if number not in sides:
        other = sides[0]
        named = "、".join(found[other])
        return [(f"its {where} names {named} (channel {other}, {CHANNELS[other][0]}) and nothing of channel {number}"
                 + (f" ({own}…)" if own else ""),
                 f"câu mở đầu chỉ nhắc {named}, là nội dung của kênh {other} ({CHANNELS[other][0]}), không nhắc gì "
                 f"của kênh {number}")], []
    if len(sides) > 1:
        whole = title + "".join(lines)
        count = {channel: sum(whole.count(word) for word in group[channel]) for channel in sides}
        both = " and ".join(f"{'、'.join(found[channel])} (channel {channel})" for channel in sides)
        counts = ", ".join(f"channel {channel} ×{count[channel]}" for channel in sides)
        other = max((channel for channel in sides if channel != number), key=lambda channel: count[channel])
        if count[other] >= 4 and count[other] >= 2 * count[number]:
            return [(f"its {where} names {both}, and the whole script names channel {other}'s side far more often "
                     f"({counts}): the main person looks like channel {other}'s ({CHANNELS[other][0]})",
                     f"câu mở đầu nhắc cả hai bên, nhưng cả kịch bản nhắc người của kênh {other} "
                     f"({CHANNELS[other][0]}) nhiều hơn hẳn ({count[other]} lần so với {count[number]} lần)")], []
        return [], [f"LOOK: its {where} names {both}; the main person of the story decides the channel. In the whole "
                    f"script: {counts}. Say in the delivery message, in one line, why it is channel {number}."]
    return [], []


def seal_problems(story, name, number):
    """Hard seal checks for non-list NEWS channels on stories made from SPLIT onwards."""
    dated = re.search(r"\d{4}-\d{2}-\d{2}", name)
    if (dated and dated[0] < SPLIT) or number not in SEALED_CHANNELS or story.get("trial"):
        return []
    seal = (story.get("kicker") or "").strip() if isinstance(story.get("kicker"), str) else ""
    allowed = sorted(k for k, group in SEALS.items() if number in group)
    if not seal:
        return [(f'it has no seal ("kicker"), whereas channel {number} ({CHANNELS[number][0]}) uses {" / ".join(allowed)}',
                 f'kịch bản thiếu con dấu ("kicker"), trong khi kênh {number} ({CHANNELS[number][0]}) dùng {" / ".join(allowed)}')]
    if seal not in SEALS:
        return [(f'its seal {seal!r} is not one of channel {number}\'s seals ({" / ".join(allowed)})',
                 f'con dấu {seal!r} không thuộc bộ dấu của kênh {number} ({" / ".join(allowed)})')]
    return []


def frame_problems(story, name, number):
    """Hard frame check for channels locked to one dedicated style from SPLIT onwards."""
    dated = re.search(r"\d{4}-\d{2}-\d{2}", name)
    if (dated and dated[0] < SPLIT) or number not in REQUIRED_FRAMES or story.get("trial"):
        return []
    expected = REQUIRED_FRAMES[number]
    frame = (story.get("style") or "").strip() if isinstance(story.get("style"), str) else ""
    if frame != expected:
        return [(f'its style is {frame or "news"!r}, whereas channel {number} ({CHANNELS[number][0]}) uses {expected!r}',
                 f'khung hình đang để {frame or "news"!r}, trong khi kênh {number} ({CHANNELS[number][0]}) dùng khung {expected!r}')]
    return []


def look(path):
    """A story against its issue: a dict with the issue, its channel (number, name, title), the mismatches of its
    seal, frame, engine channel and table ("hard") and of the people its first line names ("named"), each a pair
    (English, Vietnamese), the notes, and whether the owner confirmed the channel on the issue (the label SURE)."""
    path = Path(path)
    try:
        story = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        sys.exit(f"could not read {path}: {error}")
    issue = story.get("issue")
    if not isinstance(issue, int):
        sys.exit(f'{path.name} has no "issue": open it with python tools/video_issue.py <channel> … and write its number')
    code, out = gh(f"repos/{this_repo()}/issues/{issue}")
    if code != 0:
        sys.exit(f"could not read issue {issue}: {out}")
    data = json.loads(out)
    title = data["title"]
    number, old_name = channel_of(title), ""
    if number is None:   # an issue opened before 4/12/2026 keeps the old name of its channel: the number is the account
        found = re.match(r"\[(\d{1,2})\. ([^\]]*)\]", title.strip())
        if not found or int(found[1]) not in CHANNELS:
            sys.exit(f"issue {issue} has no channel in its title ({title!r}): a video's issue is opened with "
                     "python tools/video_issue.py <channel> …, its title starting with [<N>. <channel name>]")
        number, old_name = int(found[1]), found[2]
    hard = []
    seal, frame, engine = story.get("kicker"), story.get("style"), story.get("channel")
    for what, viet, value, table in (("seal", "con dấu", seal, SEALS), ("frame", "khung hình", frame, FRAMES),
                                     ("engine channel", "máy dựng", engine, ENGINES)):
        if isinstance(value, str) and value in table and number not in table[value]:
            channels = ", ".join(f"{n}. {CHANNELS[n][0]}" for n in sorted(table[value]))
            hard.append((f"its {what} {value} is that of {channels}", f"{viet} {value} là của kênh {channels}"))
    hard.extend(seal_problems(story, path.stem, number))
    hard.extend(frame_problems(story, path.stem, number))
    listed, stopped = table_info(path.stem)
    if listed is not None and listed != number:
        hard.append((f"DA-LAM.md lists it in the table of channel {listed}",
                     f"bảng video đã làm (DA-LAM.md) ghi nó ở kênh {listed}"))
    dated = re.search(r"\d{4}-\d{2}-\d{2}", path.stem)
    if stopped and (not dated or dated[0] >= SPLIT) and story.get("style") != "kami":
        hard.append((f"DA-LAM.md lists it under a stopped format's table instead of the active table of channel {number}",
                     f"DA-LAM.md đang ghi video mới vào bảng dạng cũ đã dừng thay vì bảng mới của kênh {number}"))
    named, notes = alike(story, path.stem, number)
    if listed is None and story.get("stage") == "render" and not story.get("trial"):
        notes.append(f"note: {path.stem} is in no table of DA-LAM.md yet: add its line to the table of channel {number}")
    return {"story": path.stem, "issue": issue, "number": number, "title": title, "hard": hard, "named": named,
            "notes": notes, "sure": SURE in {label.get("name") for label in data.get("labels") or []},
            "name": CHANNELS[number][0] + (f" (phiếu mở trước 4/12/2026 ghi tên cũ: {old_name})" if old_name else "")}


def story_channel(path):
    """The channel of a story from its issue's title, after checking its seal, frame, table and the people its first
    line names: (number, name, title); stops with a message (exit code 3) when they do not agree. What the first line
    names is passed when the owner confirmed the channel (--confirm): the main person is the owner's to say."""
    seen = look(path)
    issue, number, title = seen["issue"], seen["number"], seen["title"]
    problems = seen["hard"] + ([] if seen["sure"] else seen["named"])
    if problems:
        if env_path := os.environ.get("GITHUB_ENV"):   # on GitHub the issue's failure comment gives this reason
            with Path(env_path).open("a", encoding="utf-8") as output:
                output.write(f"WHY=phiếu {issue} mở ở kênh {number} ({CHANNELS[number][0]}) nhưng "
                             + "; ".join(viet for _, viet in problems) + ". Máy chưa dựng để khỏi đăng nhầm kênh: nếu "
                             "phiếu sai kênh thì mở phiếu mới đúng kênh và ghi số phiếu vào kịch bản, nếu kịch bản sai "
                             "thì sửa kịch bản\n")
        print(f"WRONG CHANNEL? issue {issue} is channel {number} ({CHANNELS[number][0]}), but "
              + "; ".join(english for english, _ in problems) + f".\nIssue: {title}\nIf the issue is wrong, open a new "
              "one under the right channel and write its number in the story; if the story is wrong, fix it."
              + ("\nIf the story is right all the same (its main person is this channel's), ask the owner which "
                 "channel it is, in the chat, then: python tools/video_issue.py --confirm "
                 f"stories/{seen['story']}.json \"<the owner's words>\"" if seen["named"] and not seen["hard"] else ""),
              file=sys.stderr)
        sys.exit(3)
    if seen["sure"] and seen["named"]:
        print(f"note: the owner confirmed channel {number} on the issue (label {SURE!r}); the check had said: "
              + "; ".join(english for english, _ in seen["named"]))
    for note in seen["notes"]:
        print(note)
    return number, seen["name"], title


def confirm(path, words):
    """The owner said in the chat which channel the story is: recorded on its issue (the label SURE and a comment with
    the owner's words), after which --story passes what the first line names. Never without the owner's word."""
    seen = look(path)
    if not words.strip():
        sys.exit("give the owner's words from the chat")
    if seen["hard"]:
        sys.exit("the owner's word does not settle this: " + "; ".join(english for english, _ in seen["hard"])
                 + ". Fix the story or open the issue under the right channel.")
    if not seen["named"]:
        sys.exit(f"nothing to confirm: the check passes (kênh {seen['number']} · {seen['name']})")
    repo, issue, number = this_repo(), seen["issue"], seen["number"]
    owner_check(repo)
    code, _ = gh(f"repos/{repo}/labels/{quote(SURE, safe='')}")
    if code != 0:
        code, out = gh(f"repos/{repo}/labels", "--input", "-", data={
            "name": SURE, "color": "0e8a16",
            "description": "Chủ kênh đã nói video này đúng kênh, dù câu mở đầu nhắc người của kênh khác"})
        if code != 0:
            sys.exit(f"could not make the label {SURE!r}: {out}")
    code, out = gh(f"repos/{repo}/issues/{issue}/labels", "--input", "-", data={"labels": [SURE]})
    if code != 0:
        sys.exit(f"could not put the label on issue {issue}: {out}")
    gh(f"repos/{repo}/issues/{issue}/comments", "--input", "-", data={"body": (
        f"🤖 Chủ kênh xác nhận video này là của kênh {number} · {CHANNELS[number][0]}: “{words.strip()}”\n\n"
        "Máy đã hỏi lại vì " + "; ".join(viet for _, viet in seen["named"]) + "." + FOOTER)})
    print(f"confirmed: kênh {number} · {seen['name']} — issue {issue}")


def deliver(path, folder):
    """The finished video and its caption from the renders branch, named by the story's channel."""
    number, name, title = story_channel(path)
    story = Path(path).stem
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    saved = []
    for file, target in (("video.mp4", f"kenh{number}-{story}.mp4"), ("caption.txt", f"kenh{number}-{story}-caption.txt")):
        run = subprocess.run(["gh", "api", f"repos/{this_repo()}/contents/{story}/{file}?ref=renders",
                              "-H", "Accept: application/vnd.github.raw"], capture_output=True)
        if run.returncode != 0 or not run.stdout:
            sys.exit(f"could not take {story}/{file} from the renders branch: {run.stderr.decode(errors='replace')}")
        (folder / target).write_bytes(run.stdout)
        saved.append(folder / target)
    print(f"Kênh {number} · {name}\n{title}")
    for file in saved:
        print(f"saved {file} ({file.stat().st_size // 1024} KB)")


def owner_check(repo):
    code, out = gh("user")
    login = json.loads(out).get("login", "") if code == 0 else ""
    if login.lower() != repo.split("/")[0].lower():
        sys.exit(f"GitHub is used as {login or 'nobody'!r}, not the owner {repo.split('/')[0]!r}: the issue would not "
                 "stand in the owner's \"Created by me\". Open it with the owner's account.")


def ensure_label(repo, number):
    name, _, colour, about = CHANNELS[number]
    code, _ = gh(f"repos/{repo}/labels/{quote(label_of(number), safe='')}")
    if code != 0:
        code, out = gh(f"repos/{repo}/labels", "--input", "-",
                       data={"name": label_of(number), "color": colour, "description": f"Kênh {number}: {about}"[:100]})
        if code != 0:
            sys.exit(f"could not make the label {label_of(number)!r}: {out}")


def main(argv):
    if argv[:1] == ["--labels"]:
        here = this_repo()
        for number, (_, repo, _, _) in CHANNELS.items():
            if repo.lower() == here.lower():
                ensure_label(repo, number)
                print(f"label ok: {label_of(number)}")
        return
    if argv[:1] == ["--check"] and len(argv) == 3:
        found, title = check_issue(this_repo(), argv[1], [int(n) for n in argv[2].split(",")])
        print(f"ok: kênh {found} — {title}")
        return
    if argv[:1] == ["--story"] and len(argv) == 2:
        number, name, title = story_channel(argv[1])
        print(f"ok: kênh {number} · {name} — {title}")
        return
    if argv[:1] == ["--deliver"] and len(argv) == 3:
        deliver(argv[1], argv[2])
        return
    if argv[:1] == ["--confirm"] and len(argv) == 3:
        confirm(argv[1], argv[2])
        return
    if argv[:1] == ["--list"]:
        for number, (name, repo, _, about) in sorted(CHANNELS.items()):
            print(f"{number:2d}. {name:22s} {repo.split('/')[1]:28s} {about}")
        return
    note = ""
    if "--note" in argv:
        at = argv.index("--note")
        note, argv = argv[at + 1], argv[:at] + argv[at + 2:]
    if len(argv) != 3 or not argv[0].isdigit():
        sys.exit(__doc__)
    number, japanese, vietnamese = int(argv[0]), argv[1], argv[2]
    if number not in CHANNELS:
        sys.exit(f"there is no channel {number}: the channels are 1–14 (python tools/video_issue.py --list)")
    if not japanese.strip() or not vietnamese.strip():
        sys.exit("give the Japanese title and the idea in Vietnamese")
    name, repo, _, _ = CHANNELS[number]
    here = this_repo()
    if here.lower() != repo.lower():
        sys.exit(f"channel {number} ({name}) is made in {repo}, not in {here}: open its issue there")
    owner_check(repo)
    ensure_label(repo, number)
    body = (f"🤖 Kênh {number} · {name}: {japanese.strip()} — {vietnamese.strip()}."
            + (f"\n\n{note.strip()}" if note.strip() else "") + FOOTER)
    code, out = gh(f"repos/{repo}/issues", "--input", "-",
                   data={"title": title_of(number, japanese, vietnamese), "body": body,
                         "labels": [label_of(number), BUSY[repo], *EXTRA.get(number, [])]})
    if code != 0:
        sys.exit(f"could not open the issue: {out}")
    issue = json.loads(out)
    print(f"issue {issue['number']}: {issue['title']}\n{issue['html_url']}")


if __name__ == "__main__":
    main(sys.argv[1:])
