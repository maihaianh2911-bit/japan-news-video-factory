"""Open the issue of one video, its title starting with the exact name of its channel.

Owner, 30/11/2026 (looking at GitHub's "Created by me" list of issues): "Làm cách nào để tất cả video mai làm đều đc đẩy
lên phần created by me, và phần tên kênh chính xác (cẩn thận nhầm)". So **every video has one issue, opened with this
tool**, before its story is pushed:

    python tools/video_issue.py <channel number> "<Japanese title>" "<the idea in Vietnamese>" [--note "<text>"]

It prints the issue's number (write it as the story's "issue") and its address. The title is
    [<number>. <channel name>] <Japanese title> — <the idea in Vietnamese>
with the channel's name exactly as in the list of the 14 channels (`docs/KENH-NHAT.md` of japan-video-factory; the list of 4/12/2026: 4
topics, one format a channel); the issue carries the channel's own label (same words, made the first time) and the
busy label of this repo (channels 2 and 12 also `remix`, `k10`, `remix-plan`, which the steps of AGENT_REMIX.md read). The tool refuses a channel this repo does
not make (it names the repo that does), a number that is not a channel, and a GitHub account that is not the owner's:
the issues must stand in the owner's "Created by me".

    python tools/video_issue.py --list        the 14 channels, their repo and their label
    python tools/video_issue.py --labels      make the labels of this repo's channels (the tool also makes one when needed)
    python tools/video_issue.py --check <issue> <channel>[,<channel>]   says whether the issue is one of that channel
    python tools/video_issue.py --story stories/<name>.json     the channel of a story, from its issue's title, and
                                                                whether its seal or frame and its table of DA-LAM.md
                                                                say the same (it stops on a mismatch)
    python tools/video_issue.py --deliver stories/<name>.json <folder>   the same check, then the finished video and its
                                                                caption from the renders branch, saved as
                                                                kenh<N>-<name>.mp4 and kenh<N>-<name>-caption.txt

The channel number of a video comes from one place, the title of its issue (owner, 04/12/2026: "cái này mà nhầm là đăng
nhầm kênh đấy"): --story is run before the push that sets "stage": "render", and the video is sent to the owner only as
the file --deliver names, its message starting with "Kênh <N> · <name>".

The workflows start their own opening steps only for the old titles (`[Tin Nhật]`, `[K…`); in a chat that does not
matter: the chat does every step, the workflow still moves the step labels by the story's "issue".
"""
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote

NEWS, REMIX = "maihaianh2911-bit/japan-news-video-factory", "maihaianh2911-bit/japan-remix-video-factory"
# number: (name, repo, colour of its label, what it makes) — the list of 4/12/2026: 4 topics, one format a channel
# (docs/KENH-NHAT.md; CLAUDE.md, "The 14 channels after 4/12/2026"). Channels 6 and 8–14 changed their format that day,
# and 10–14 their name: the issues opened before keep their old titles and labels.
CHANNELS = {
    1: ("Hoàng gia Nhật", NEWS, "b60205", "Hoàng gia Nhật: các Thiên hoàng đời trước, Shōwa và thời chiến trước hết"),
    7: ("Hoàng gia 2", NEWS, "0e8a16", "Hoàng gia Nhật: gia đình Reiwa (Masako, Aiko) bị chê trách và câu trả lời thật"),
    13: ("Hoàng gia 3", NEWS, "d11f1f", "Hoàng gia Nhật: người đã rời hoàng gia, N năm sau giờ ra sao"),
    14: ("Hoàng gia 4", NEWS, "4b0082", "Hoàng gia Nhật: 皇室の…3選, luật lệ và chuyện ít người biết"),
    3: ("Người nổi tiếng A", NEWS, "e99695", "Ngôi sao: sao mất N năm, gia đình còn sống giờ ra sao"),
    4: ("Người nổi tiếng B", NEWS, "f9d0c4", "Ngôi sao: một khoảnh khắc cảm động của danh hài, ông lớn truyền hình"),
    10: ("Người nổi tiếng C", NEWS, "0052cc", "Ngôi sao: sao, vận động viên còn sống, N năm sau biến cố giờ ra sao"),
    11: ("Người nổi tiếng D", NEWS, "5319e7", "Ngôi sao: …な芸能人3人, 3 nghệ sĩ chung một điểm"),
    5: ("Lịch sử A", NEWS, "8b4513", "Lịch sử: trận đánh 'làm thế nào', chỉ tên lớn, khung jidai"),
    6: ("Lịch sử B", NEWS, "c5a572", "Lịch sử: chuyện thật thời chiến và sau chiến tranh của lính, dân thường"),
    8: ("Lịch sử C", NEWS, "3a3a3a", "Lịch sử: số phận bi thảm của một người, không máu me"),
    9: ("Lịch sử D", NEWS, "fbca04", "Lịch sử: 日本に実在した…3選, điều có thật ít người biết, khung showa"),
    2: ("Hoàng gia Anh", REMIX, "1d76db", "Hoàng gia Anh (k10): Elizabeth II và thế hệ của bà"),
    12: ("Hoàng gia Anh 2", REMIX, "006b75", "Hoàng gia Anh (k10): Diana và hai con, tới William, Catherine và các cháu"),
}
# The seal (kicker) of a story and the channels it is the seal of (CLAUDE.md of japan-news-video-factory, the table of
# "The rules of each kind of video"); the list frame showa (no seal) is channels 9, 11 and 14's; a k10 story is
# channel 2's or 12's. A story whose issue is of another channel was opened under the wrong number.
SEALS = {"皇室の物語": {1}, "皇室の話題": {1}, "皇室秘話": {7}, "皇室を離れて": {13}, "夫婦の物語": {3}, "家族の物語": {3},
         "昭和のスター": {3}, "人物伝": {4}, "あの人の今": {10}, "戦国の物語": {5}, "江戸の物語": {5}, "戦争の記憶": {6},
         "悲運の人": {8}}
FRAMES = {"showa": {9, 11, 14}}
ENGINES = {"k10": {2, 12}}
BUSY = {NEWS: "jnews-busy", REMIX: "remix-busy"}
EXTRA = {n: ["remix", "k10", "remix-plan"] for n in (2, 12)}   # labels AGENT_REMIX.md reads (the k10 steps)
FOOTER = "\n\n---\n_Generated by [Claude Code](https://claude.ai/code)_"


def gh(*args, data=None):
    run = subprocess.run(["gh", "api", *args], input=json.dumps(data) if data is not None else None,
                         capture_output=True, text=True)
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
    return next((n for n in CHANNELS if (title or "").strip().startswith(f"[{label_of(n)}]")), None)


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


def table_channel(name):
    """The channel of the table of DA-LAM.md that lists the story <name> (its heading says "kênh <N>"), or None."""
    path = Path(__file__).resolve().parent.parent / "DA-LAM.md"
    heading = ""
    for line in (path.read_text(encoding="utf-8").splitlines() if path.exists() else []):
        if line.startswith("#"):
            heading = line
        elif f"`{name}`" in line:
            found = re.search(r"[Kk]ênh (\d+)", heading)
            return int(found[1]) if found else None
    return None


def story_channel(path):
    """The channel of a story from its issue's title, after checking its seal, frame and table: (number, name,
    title); stops with a message when they do not agree."""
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
    title = json.loads(out)["title"]
    number, old_name = channel_of(title), ""
    if number is None:   # an issue opened before 4/12/2026 keeps the old name of its channel: the number is the account
        found = re.match(r"\[(\d{1,2})\. ([^\]]*)\]", title.strip())
        if not found or int(found[1]) not in CHANNELS:
            sys.exit(f"issue {issue} has no channel in its title ({title!r}): a video's issue is opened with "
                     "python tools/video_issue.py <channel> …, its title starting with [<N>. <channel name>]")
        number, old_name = int(found[1]), found[2]
    problems = []
    seal, frame, engine = story.get("kicker"), story.get("style"), story.get("channel")
    for what, value, table in (("seal", seal, SEALS), ("frame", frame, FRAMES), ("engine channel", engine, ENGINES)):
        if value in table and number not in table[value]:
            channels = ", ".join(f"{n}. {CHANNELS[n][0]}" for n in sorted(table[value]))
            problems.append(f"its {what} {value} is that of {channels}")
    listed = table_channel(path.stem)
    if listed is not None and listed != number:
        problems.append(f"DA-LAM.md lists it in the table of channel {listed}")
    if problems:
        sys.exit(f"WRONG CHANNEL? issue {issue} is channel {number} ({CHANNELS[number][0]}), but "
                 + "; ".join(problems) + f".\nIssue: {title}\nIf the issue is wrong, open a new one under the right "
                 "channel and write its number in the story; if the story is wrong, fix it.")
    name = CHANNELS[number][0] + (f" (phiếu mở trước 4/12/2026 ghi tên cũ: {old_name})" if old_name else "")
    return number, name, title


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
