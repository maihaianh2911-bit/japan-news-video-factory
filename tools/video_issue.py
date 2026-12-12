"""Open the issue of one video, its title starting with the exact name of its channel.

Owner, 30/11/2026 (looking at GitHub's "Created by me" list of issues): "Làm cách nào để tất cả video mai làm đều đc đẩy
lên phần created by me, và phần tên kênh chính xác (cẩn thận nhầm)". So **every video has one issue, opened with this
tool**, before its story is pushed:

    python tools/video_issue.py <channel number> "<Japanese title>" "<the idea in Vietnamese>" [--note "<text>"]

It prints the issue's number (write it as the story's "issue") and its address. The title is
    [<number>. <channel name>] <Japanese title> — <the idea in Vietnamese>
with the channel's name exactly as in the table of the 14 channels of 8/12/2026 (CHANNELS below; CLAUDE.md, "The 14
channels since 8/12/2026"; docs/KENH-NHAT.md of japan-video-factory); the issue carries the channel's own label (the
same words, made the first time) and the busy label of this repo. The tool refuses a channel this repo does not make
(it names the repo that does), a number that is not a channel, and a GitHub account that is not the owner's: the issues
must stand in the owner's "Created by me". Since 8/12/2026 the script side (the assistant that writes the scripts)
opens the issues with this tool; Claude builds the video of an issue that already has its story and caption on main.

    python tools/video_issue.py --list        the 14 channels: the repo of each (news or remix), its frame and its material
                                              (★ the six accounts production focuses on since 9/12/2026: FOCUS)
    python tools/video_issue.py --labels      make the labels of this repo's channels (the tool also makes one when needed)
    python tools/video_issue.py --check <issue> <channel>[,<channel>]   says whether the issue is one of that channel
    python tools/video_issue.py --story stories/<name>.json     the channel of a story, from its issue's title, and
                                                                whether its seal, its frame and its table of DA-LAM.md
                                                                say the same (it stops on a mismatch, exit code 3);
                                                                channel 8: doodle/stories/<name>/story.json
    python tools/video_issue.py --deliver stories/<name>.json <folder>   the same check, then the finished video and its
                                                                caption from the renders branch, saved as
                                                                kenh<N>-<name>.mp4 and kenh<N>-<name>-caption.txt

The channel number of a video comes from one place, the title of its issue (owner, 04/12/2026: "cái này mà nhầm là đăng
nhầm kênh đấy"): --story is run before the push that sets "stage": "render", and the video is sent to the owner only as
the file --deliver names, its message starting with "Kênh <N> · <name>". The workflow runs --story too before it
searches or renders a story whose issue carries a channel number, and does not make it on a mismatch.

What the check reads since 8/12/2026 (owner: "gỡ bỏ các khóa SEALS, REQUIRED_FRAMES và từ khóa ALIKE cũ của ngày 4–5/12
trên các kênh đã đổi nội dung … để khi bên kịch bản mở phiếu mới không bị máy chặn lỗi WRONG CHANNEL"):
  - the seal of channel 1 (unchanged): a channel-1 story carries 皇室の物語, 皇室の話題 or 皇室秘話, and those seals are
    channel 1's alone;
  - the frames that belong to one kind: showa is channel 9's, bbs channel 7's, 2ch channel 12's, ikimono channel 13's
    (since 12/12/2026; xpost from 9/12/2026, still taken for its issues; 2ch was 12's and 13's until then), kiroku channel 6's, uchu channel 4's, meiga channel 14's
    (since 12/12/2026; fushi from 9/12/2026, still taken for its issues; countdown, its kind of 8/12/2026, stopped) (a story in one of them under another channel's issue
    was opened under the wrong number);
  - the table of DA-LAM.md that lists the story (each heading says "kênh <N>"), and a new story is not listed in a
    table of a stopped kind (its heading says ĐÃ DỪNG);
  - the repo: a channel's issue and story stand in the repo that makes it.
The pairs that make the same kind on two accounts (2 and 11, 3 and 4, 5 and 10) cannot be told apart by
their content, and are not: the number in the issue's title decides. An issue whose title carries an older name of its
channel ("[1. Hoàng gia Nhật trước Reiwa]", "[7. Hậu trường Hoàng gia Nhật]", "[14. Người hùng giữa lằn sinh tử]", "[8. Tâm lý hoạt hình 2D]") is a video of the kind that channel
made then: only its table of DA-LAM.md is compared, so the old videos still pass.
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
# number: (name, repo, colour of its label, what it makes) — the table the owner locked in on 8/12/2026 (CLAUDE.md,
# "The 14 channels since 8/12/2026"). Channel 1 was "Hoàng gia Nhật trước Reiwa" until 11/12/2026, when the owner made it
# 昭和の物語 ("gộp cả hai, làm 昭和の物語 đi"). The issues opened before keep their old titles and labels.
CHANNELS = {
    1: ("昭和の物語", NEWS, "b60205", "Chuyện Shōwa (từ 11/12/2026): vợ chồng, gia đình của sao Shōwa và chuyện thật của người Nhật nổi tiếng thời Minh Trị–Shōwa; thỉnh thoảng hoàng gia (皇室の物語, 皇室秘話)"),
    2: ("Review phim A", NEWS, "1d76db", "Review phim tình cảm, phim truyền hình — cắt từ video chủ kênh gửi"),
    3: ("Sao Nhật A", NEWS, "e99695", "Sao Nhật: cắt video YouTube (kênh đã ra khỏi beta) — từ video chủ kênh gửi"),
    4: ("Sao Nhật B", NEWS, "f9d0c4", "Khoa học vũ trụ: hành tinh, bão, con số so với Trái Đất — khung uchu (chốt 9/12/2026), ảnh NASA/ESA và ảnh thật máy tìm, hoạt hình Claude vẽ bằng code"),
    5: ("Review hoạt hình A", NEWS, "8b4513", "Review hoạt hình — cắt từ video chủ kênh gửi"),
    6: ("Thế chiến 2", NEWS, "c5a572", "Tài liệu lịch sử trầm tĩnh, nhiều số liệu, 90–100 giây — khung kiroku, ảnh tư liệu thật (từ 9/12/2026)"),
    7: ("Truyện bảng tin", NEWS, "0e8a16", "Truyện bảng tin: từng bài viết hiện lần lượt — tự dựng, khung bbs"),
    8: ("Chuyện người nổi tiếng thế giới", REMIX, "3a3a3a", "Chuyện thật của một người nổi tiếng thế giới, kể ở ngôi thứ ba, trên ảnh thật của người đó — khung PersonFrame (từ 9/12/2026)"),
    9: ("Chuyện thật ít người biết 3選", NEWS, "fbca04", "Chuyện thật ít người biết ở Nhật …3選 — tự dựng, khung showa, ảnh thật"),
    10: ("Review hoạt hình B", NEWS, "0052cc", "Review hoạt hình (so với kênh 5) — cắt từ video chủ kênh gửi"),
    11: ("Review phim B", NEWS, "5319e7", "Review phim hình sự, chuyện thật — cắt từ video chủ kênh gửi"),
    12: ("Truyện 2ch gia đình A", NEWS, "006b75", "Truyện 2ch gia đình (kênh ở lại beta) — tự dựng, khung 2ch"),
    13: ("Truyện 2ch gia đình B", NEWS, "d11f1f", "Từ 12/12/2026: sinh vật kỳ lạ (生き物の不思議) — ảnh và video thật trong khung ngang giữa màn hình, khung ikimono"),
    14: ("Tình huống 60 giây", NEWS, "4b0082", "Từ 12/12/2026: bí mật của danh hoạ (名画の秘密) — kể một câu chuyện từ bức tranh thật, máy quay lướt trên tranh, khung meiga"),
}
# The six accounts production focuses on (owner, 9/12/2026, sending their TikTok pages: "bọn mình sx tập trung làm 6
# kênh này"; CLAUDE.md, "9/12/2026: production focuses on six accounts"): marked ★ by --list, nothing else.
FOCUS = {4, 6, 8, 12, 13, 14}
# number: (the frame a story of the channel carries as "style", what its pictures are made of) — for --list and for
# the script side; only FRAMES below is checked
MAKES = {
    1: ("magazine (hoặc story · album · band)", "ảnh thật máy tìm; video chủ kênh gửi nếu có"),
    2: ("band (hoặc full)", "đoạn cắt ≤ 5 giây từ video chủ kênh gửi"),
    3: ("band · magazine (hoặc full)", "đoạn cắt ≤ 5 giây từ video chủ kênh gửi"),
    4: ("uchu", "ảnh NASA/ESA và ảnh thật máy tìm, hành tinh đặt trên nền sao, ảnh so sánh Claude ghép; mỗi ảnh tối đa 5 giây"),
    5: ("band (hoặc full)", "đoạn cắt ≤ 5 giây từ video chủ kênh gửi"),
    6: ("kiroku", "ảnh tư liệu thật máy tìm (ảnh, tranh khắc gỗ, bản đồ), mỗi ảnh tối đa 5 giây, khớp với ý câu đọc; 90–100 giây"),
    7: ("bbs", "không cần ảnh: các bài viết vẽ bằng máy"),
    8: ("PersonFrame của doodle/ (doodle/stories/<tên>/story.json)", "ảnh thật của người đó máy tìm: nửa người hoặc cả người, mặt ở nửa trên màn hình; mỗi câu một ảnh đúng điều câu nói"),
    9: ("showa", "ảnh thật máy tìm"),
    10: ("band (hoặc full)", "đoạn cắt ≤ 5 giây từ video chủ kênh gửi"),
    11: ("band (hoặc full)", "đoạn cắt ≤ 5 giây từ video chủ kênh gửi"),
    12: ("2ch", "thẻ thoại vẽ bằng máy; tranh minh hoạ nếu có (stories/media/<tên>/)"),
    13: ("ikimono", "ảnh và video thật của con vật (Claude tìm: Commons, NOAA, thủy cung), so sánh kích thước Claude vẽ bằng code; không ảnh AI; mỗi ảnh tối đa 5 giây"),
    14: ("meiga", "tranh thật đã hết bản quyền (Claude tìm: Commons, bảo tàng), máy quay lướt trên tranh vẽ bằng code (tools/meiga_zoom.py), ảnh thật của hoạ sĩ trong khung gỗ (tools/meiga_card.py); không ảnh AI; mỗi đoạn tối đa 5 giây"),
}

# The seals (kicker) that belong to one channel. Channel 1's story carries one of its seals: 昭和の物語 since
# 11/12/2026, or one of the three imperial seals of before for an imperial story. The seals of the star kinds are channels 3 and 4's together (the two make
# the same kind) and are not required. The seals of the kinds that stopped on 8/12/2026 (令和の皇室, 球界秘話, 戦国の物語,
# 英国王室の物語 …) are no longer read.
SEALS = {"昭和の物語": {1}, "皇室の物語": {1}, "皇室の話題": {1}, "皇室秘話": {1},
         "夫婦の物語": {3, 4}, "家族の物語": {3, 4}, "昭和のスター": {3, 4}, "あの人の今": {3, 4}, "人物伝": {3, 4}}
SEALED_CHANNELS = {1}   # the channels whose story must carry one of their seals
# The frames made for one kind (news/render.py). The frames of the kinds that stopped (sengoku, shinen, dagashi,
# omotenashi, mochi on 8/12/2026; countdown, channel 14's until 9/12/2026) stay in the engine and belong to no channel.
# Channel 13 (owner, 9/12/2026, sending the sample 「亡くなった同級生を41人目の卒業生にした話」: "chọn 1 trong 2 kênh 4 và
# 13"; Claude chose 13): xpost from that day, the account keeps its name; 2ch is channel 12's alone. Channel 14 (owner,
# 9/12/2026: "chốt kênh này vào kênh 14", "đẩy lên nhánh main thay cho luật cũ"): fushi from that day, the account
# keeps its name.
# Channel 13 again on 12/12/2026 (owner: "đổi nội dung cho kênh này ( k dùng ảnh AI nữa )", then of the trial "chốt kênh
# 13"): the strange creatures, ikimono; xpost stays 13's for the issues opened before.
# Channel 14 again on 12/12/2026 (owner, choosing 名画の秘密 among the topics that need no AI picture: "ok chọn cái 4";
# of the trial 「晩鐘」: "ổn r, đẩy lên đi"): the secrets of famous paintings, meiga; fushi stays 14's for its issues.
FRAMES = {"showa": {9}, "bbs": {7}, "2ch": {12}, "xpost": {13}, "ikimono": {13}, "fushi": {14}, "meiga": {14},
          "kiroku": {6}, "uchu": {4}}
SPLIT = "2026-12-04"    # the seal of channel 1 is asked for since that day
BUSY = {NEWS: "jnews-busy", REMIX: "remix-busy"}
EXTRA = {NEWS: ["jnews"], REMIX: ["remix"]}   # the kind label of each repo's issues
FOOTER = "\n\n---\n_Generated by [Claude Code](https://claude.ai/code)_"
TITLE = re.compile(r"^\[(\d{1,2})\. ([^\]]*)\]")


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
    """The channel number that starts an issue title, "[<n>. <name>] …" (the name may be an older one of the channel:
    the number is the account), or None."""
    found = TITLE.match((title or "").strip())
    return int(found[1]) if found and int(found[1]) in CHANNELS else None


def named_now(title, number):
    """Whether the title carries the channel's name of today (else it is an issue of the kind the channel made before)."""
    return (title or "").strip().startswith(f"[{label_of(number)}]")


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


def story_name(path):
    """The name of a story from its file: stories/<name>.json, or doodle/stories/<name>/story.json (channel 8)."""
    path = Path(path)
    return path.parent.name if path.name == "story.json" else path.stem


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


def seal_problems(story, name, number):
    """A story of a sealed channel (channel 1) made from SPLIT onwards carries one of the channel's seals."""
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


def kind_problems(story, name, number, repo):
    """What a story says of its channel, against the channel <number> of its issue (an issue that carries the
    channel's name of today): its repo, its seal, its frame, the stopped British-royal engine. Pairs (English,
    Vietnamese). No network."""
    hard = []
    home = CHANNELS[number][1]
    if repo and repo.lower() != home.lower():
        hard.append((f"channel {number} ({CHANNELS[number][0]}) is made in {home}, not in {repo}",
                     f"kênh {number} ({CHANNELS[number][0]}) dựng ở repo {home.split('/')[1]}, không phải ở repo này"))
    for what, viet, value, table in (("seal", "con dấu", story.get("kicker"), SEALS),
                                     ("frame", "khung hình", story.get("style"), FRAMES)):
        if isinstance(value, str) and value in table and number not in table[value]:
            channels = ", ".join(f"{n}. {CHANNELS[n][0]}" for n in sorted(table[value]))
            hard.append((f"its {what} {value} is that of {channels}", f"{viet} {value} là của kênh {channels}"))
    if story.get("channel") == "k10":
        hard.append(("it is a story of the British-royal engine (k10), a kind that stopped on 8/12/2026",
                     "đây là kịch bản của máy dựng Hoàng gia Anh (k10), dạng đã dừng ngày 8/12/2026"))
    hard.extend(seal_problems(story, name, number))
    return hard


def look(path):
    """A story against its issue: a dict with the issue, its channel (number, name, title), the mismatches ("hard",
    each a pair English, Vietnamese) and the notes."""
    path = Path(path)
    name = story_name(path)
    try:
        story = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        sys.exit(f"could not read {path}: {error}")
    issue = story.get("issue")
    if not isinstance(issue, int):
        sys.exit(f'{path} has no "issue": open it with python tools/video_issue.py <channel> … and write its number')
    repo = this_repo()
    code, out = gh(f"repos/{repo}/issues/{issue}")
    if code != 0:
        sys.exit(f"could not read issue {issue}: {out}")
    data = json.loads(out)
    title = data["title"]
    number = channel_of(title)
    if number is None:
        sys.exit(f"issue {issue} has no channel in its title ({title!r}): a video's issue is opened with "
                 "python tools/video_issue.py <channel> …, its title starting with [<N>. <channel name>]")
    now = named_now(title, number)
    old_name = "" if now else TITLE.match(title.strip())[2]
    hard = kind_problems(story, name, number, repo) if now else []
    listed, stopped = table_info(name)
    if listed is not None and listed != number:
        hard.append((f"DA-LAM.md lists it in the table of channel {listed}",
                     f"bảng video đã làm (DA-LAM.md) ghi nó ở kênh {listed}"))
    dated = re.search(r"\d{4}-\d{2}-\d{2}", name)
    if now and stopped and (not dated or dated[0] >= SPLIT) and story.get("style") != "kami":
        hard.append((f"DA-LAM.md lists it under a stopped kind's table instead of the table of channel {number} of today",
                     f"DA-LAM.md đang ghi video mới vào bảng dạng cũ đã dừng thay vì bảng mới của kênh {number}"))
    notes = []
    if listed is None and story.get("stage") == "render" and not story.get("trial"):
        notes.append(f"note: {name} is in no table of DA-LAM.md yet: add its line to the table of channel {number}")
    return {"story": name, "issue": issue, "number": number, "title": title, "hard": hard, "notes": notes,
            "name": CHANNELS[number][0] + (f" (phiếu mở khi kênh còn tên cũ: {old_name})" if old_name else "")}


def story_channel(path):
    """The channel of a story from its issue's title, after checking its repo, seal, frame and table: (number, name,
    title); stops with a message (exit code 3) when they do not agree."""
    seen = look(path)
    issue, number, title = seen["issue"], seen["number"], seen["title"]
    problems = seen["hard"]
    if problems:
        if env_path := os.environ.get("GITHUB_ENV"):   # on GitHub the issue's failure comment gives this reason
            with Path(env_path).open("a", encoding="utf-8") as output:
                output.write(f"WHY=phiếu {issue} mở ở kênh {number} ({CHANNELS[number][0]}) nhưng "
                             + "; ".join(viet for _, viet in problems) + ". Máy chưa dựng để khỏi đăng nhầm kênh: nếu "
                             "phiếu sai kênh thì mở phiếu mới đúng kênh và ghi số phiếu vào kịch bản, nếu kịch bản sai "
                             "thì sửa kịch bản\n")
        print(f"WRONG CHANNEL? issue {issue} is channel {number} ({CHANNELS[number][0]}), but "
              + "; ".join(english for english, _ in problems) + f".\nIssue: {title}\nIf the issue is wrong, open a new "
              "one under the right channel and write its number in the story; if the story is wrong, fix it.",
              file=sys.stderr)
        sys.exit(3)
    for note in seen["notes"]:
        print(note)
    return number, seen["name"], title


def deliver(path, folder):
    """The finished video and its caption from the renders branch, named by the story's channel."""
    number, name, title = story_channel(path)
    story = story_name(path)
    # a drawn video (channel 8, doodle/stories/<name>/story.json) is published as ve-<name>/ on the renders branch
    published = f"ve-{story}" if Path(path).name == "story.json" else story
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    saved = []
    for file, target in (("video.mp4", f"kenh{number}-{story}.mp4"), ("caption.txt", f"kenh{number}-{story}-caption.txt")):
        run = subprocess.run(["gh", "api", f"repos/{this_repo()}/contents/{published}/{file}?ref=renders",
                              "-H", "Accept: application/vnd.github.raw"], capture_output=True)
        if run.returncode != 0 or not run.stdout:
            sys.exit(f"could not take {published}/{file} from the renders branch: {run.stderr.decode(errors='replace')}")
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
    if argv[:1] == ["--list"]:
        print("★ = 6 kênh tập trung sản xuất (chủ kênh, 9/12/2026): " + ", ".join(map(str, sorted(FOCUS))) + "\n")
        for number, (name, repo, _, about) in sorted(CHANNELS.items()):
            frame, material = MAKES[number]
            where = "repo news " if repo == NEWS else "repo remix"
            print(f"{'★' if number in FOCUS else ' '}{number:2d}. {name}\n      {where} ({repo.split('/')[1]}) · khung: {frame}\n      {about}\n"
                  f"      hình: {material}")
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
                         "labels": [label_of(number), BUSY[repo], *EXTRA.get(repo, [])]})
    if code != 0:
        sys.exit(f"could not open the issue: {out}")
    issue = json.loads(out)
    print(f"issue {issue['number']}: {issue['title']}\n{issue['html_url']}")


if __name__ == "__main__":
    main(sys.argv[1:])
