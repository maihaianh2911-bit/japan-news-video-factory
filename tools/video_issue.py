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
    1: ("Hoàng thất & Chính trị gia Nhật", NEWS, "b60205", "Hoàng thất & Các Thủ tướng – Chính trị gia Nhật Bản từ thời có máy ảnh đến nay (1860s–2020s: 0% Chiến Quốc, 0% AI; Mở 0.0s cận mặt nhân vật nhận ra ngay + thẻ định danh đỏ era + câu dẫn dựng xung đột quyền lực nghẹt thở -> tung quote nguyên văn làm đòn knock-out ở Cảnh 2/3); dấu 皇室の物語 / 皇室秘話 / 令和の皇室 / 皇室の話題 / 昭和の秘話 / 近代史秘話 / 政治家の決断 / 日本政治秘話"),
    2: ("Khoa học Vũ trụ & Trái Đất", NEWS, "1d76db", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP] Chỉ giữ mã kênh lịch sử để đối soát phiếu cũ trước 29/12/2026"),
    3: ("Cơ thể người & Não bộ", NEWS, "0f766e", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP] Chỉ giữ mã kênh lịch sử để đối soát phiếu cũ trước 29/12/2026"),
    4: ("Động vật & Sinh vật Biển sâu", NEWS, "0f5132", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP] Chỉ giữ mã kênh lịch sử để đối soát phiếu cũ trước 29/12/2026"),
    5: ("Kinh tế & Thuế Nhật thực chiến", NEWS, "b8860b", "Kinh tế, Thuế, BHXH & Toán dòng tiền Yên thật Nhật Bản (vỏ bìa trắng Heavy Mincho + hộp xám highlight + tranh biếm họa màu nước @makotosan1.3, >=3 con số Yên/% thật, 0% đạo lý lò AI; news/fushi.py); khung fushi"),
    6: ("Hoài niệm Shōwa & Bong Bóng", NEWS, "c5a572", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP] Chỉ giữ mã kênh lịch sử để đối soát phiếu cũ trước 29/12/2026"),
    7: ("Mẹo Ô tô & Đời sống", NEWS, "0e8a16", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP] Chỉ giữ mã kênh lịch sử để đối soát phiếu cũ trước 29/12/2026"),
    8: ("Giai thoại Edo – Chiến Quốc", NEWS, "3a3a3a", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP] Chỉ giữ mã kênh lịch sử để đối soát phiếu cũ trước 29/12/2026"),
    9: ("Thực phẩm & Sức khỏe", NEWS, "fbca04", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP] Chỉ giữ mã kênh lịch sử để đối soát phiếu cũ trước 29/12/2026"),
    10: ("Bí ẩn Lịch sử & Đất cấm Nhật Bản", NEWS, "0052cc", "Bí ẩn Lịch sử Cấm kỵ, Cổ vật (オーパーツ) & Đất cấm Nhật Bản (chuẩn @yofukashi_misuteri, Subject-First Hook nổ tên chủ thể ngay 0.0–1.8s) — điện ảnh tối 9:16 zoom +30% warpAffine + sương đêm/tàn lửa + 中央大見出し đỏ huyết #E11D24 kèm Furigana ルビ (news/misuteri.py); khung misuteri"),
    11: ("Bí ẩn Bản đồ Thế giới", NEWS, "0b4f8a", "Bí ẩn Bản đồ Thế giới, Ảo giác Mercator & Địa chính trị Quốc tế (chuẩn @nekosukizugi World Map) — bản đồ vệ tinh thế giới tối + 250 quốc kỳ offline (world_flags.zip) trên map_labels & glass_cards + kéo quốc gia tỷ lệ cầu thật geodesic km² (0% ảnh vuông Wikipedia; news/chiri.py scope=world); khung chiri"),
    12: ("Triết lý Sách mở & Chữa lành", NEWS, "006b75", "Tâm lý thực chiến & Chữa lành qua Trang sách mở chữ dọc 縦書き (chuẩn @shinrinomado, giọng aivis:まお/おちつき) — Scene 1 mở trang sách zoom +24.5% giữ tới hết câu tiêu đề + >=18 góc máy anime màu nước sáng tràn 9:16 (+22..26% motion, chuyển cảnh 暗転; news/kotoba.py); khung kotoba"),
    13: ("Tâm lý Gia đình & Vợ chồng", NEWS, "d11f1f", "Tâm lý Gia đình, Vợ chồng lâu năm & Cha mẹ – Con cái trưởng thành Nhật Bản (実家・親子・熟年夫婦) — nhiếp ảnh tả thực 35mm gia đình Nhật 9:16 mượt warpAffine + Thẻ Washi Đỉnh Cảnh 1 + Pill Washi Đáy Cảnh Kết (news/kotoba.py); khung otona"),
    14: ("Bí ẩn Bản đồ Nhật Bản", NEWS, "4b0082", "Bản đồ vệ tinh tối 47 tỉnh thành Nhật Bản chuẩn @nekosukizugi — polygon nổi khối 3D kéo tỉnh đè so kích thước thật ở 1.5s + glass_cards & cross_section + tự ẩn tiêu đề trên sau Cảnh 1 (0% ảnh vuông Wikipedia; news/chiri.py scope=japan); khung chiri"),
    15: ("Bước ngoặt Lịch sử Nhật Bản (Long 16:9)", NEWS, "8b1e1e", "Phim tài liệu Lịch sử Nhật Bản 16:9 (1920x1080, 7.5–8.5 phút, 8分でわかる日本史, VOICEVOX:青山龍星 ~360 chữ/phút) — Sumi-Black + Vermilion + Gold, 1 cú trượt +30% liền mạch/ảnh, sa bàn 3D GSI DEM gắn cờ JP/MAKOTO/KINKI, phụ đề Furigana ルビ + bìa dọc 9:16 cận mặt (news/rekishi.py theme=nihonshi); khung rekishi"),
    16: ("Đại chiến & Đế chế Thế giới (Long 16:9)", NEWS, "1e3a5f", "Phim tài liệu Chiến tranh hiện đại & Đế chế Thế giới sụp đổ 16:9 (1920x1080, 7.5–8.5 phút, 8分でわかる世界史, aivis:まお/おちつき ~355 chữ/phút) — Mở 0.0s bằng 1 câu hỏi nghịch lý trực diện, Midnight-Navy + Amber-Bronze, ảnh NARA + sa bàn 3D toàn cầu gắn 250 quốc kỳ ISO + bìa dọc 9:16 cận mặt (news/rekishi.py theme=sekaishi); khung rekishi"),
}
# Cinema v5.0 (29/12/2026): 9 active self-built content channels (7 Short + 2 Long 16:9); 7 old trivia channels retired (5 accounts converted to Reup pipeline).
RETIRED = {2, 3, 4, 6, 7, 8, 9}
FOCUS = {1, 5, 10, 11, 12, 13, 14, 15, 16}
MAKES = {
    1: ("magazine", "khung tuần san nền trắng magazine cx=540 (0.0s cận mặt nhân vật nhận ra ngay + thẻ định danh đỏ era + câu dẫn dựng xung đột quyền lực -> tung quote knock-out ở Cảnh 2/3, 0% AI, 0% Chiến Quốc) + VOICEVOX:青山龍星 1.16x"),
    2: ("kagaku", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP]"),
    3: ("jintai", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP]"),
    4: ("yasei", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP]"),
    5: ("fushi", "Bìa trắng Heavy Mincho + hộp xám highlight + tranh biếm họa màu nước @makotosan1.3 zoom C1 mượt + toán tiền Yên/thuế thật Nhật Bản (news/fushi.py)"),
    6: ("showa_cinema", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP]"),
    7: ("okane", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP]"),
    8: ("edo", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP]"),
    9: ("shoku", "[ĐÃ DỪNG 29/12/2026 — CHUYỂN SANG REUP]"),
    10: ("misuteri", "điện ảnh tối 9:16 @yofukashi_misuteri zoom +30% warpAffine + sương đêm/tàn lửa + 中央大見出し đỏ huyết #E11D24 kèm Furigana ルビ + Subject-First Hook (news/misuteri.py)"),
    11: ("chiri", "bản đồ vệ tinh thế giới tối @nekosukizugi (scope=world) + 250 quốc kỳ offline (world_flags.zip) + kéo quốc gia tỷ lệ cầu thật geodesic km² + glass_cards (news/chiri.py)"),
    12: ("kotoba", "Scene 1 trang sách mở chữ dọc 縦書き zoom +24.5% giữ hết câu tiêu đề + >=18 góc máy anime màu nước sáng tràn 9:16 (+22..26% motion, 暗転) + aivis:まお/おちつき 1.15x (news/kotoba.py)"),
    13: ("otona", "nhiếp ảnh 35mm tả thực gia đình/vợ chồng/cha mẹ Nhật 9:16 warpAffine mượt + Thẻ Washi Đỉnh Cảnh 1 + Pill Washi Đáy Cảnh Kết (news/kotoba.py)"),
    14: ("chiri", "bản đồ vệ tinh tối 47 tỉnh Nhật @nekosukizugi (scope=japan) + polygon 3D kéo tỉnh đè ở 1.5s + glass_cards & cross_section + tự tắt tiêu đề trên sau Cảnh 1 (news/chiri.py)"),
    15: ("rekishi", "phim tài liệu lịch sử Nhật Bản 16:9 (1920x1080, 7.5–8.5 phút, theme=nihonshi) + 1 cú trượt +30%/ảnh + sa bàn 3D GSI DEM gắn cờ JP/MAKOTO/KINKI + Furigana ルビ + bìa dọc 9:16 (news/rekishi.py)"),
    16: ("rekishi", "phim tài liệu đại chiến & đế chế thế giới 16:9 (1920x1080, 7.5–8.5 phút, theme=sekaishi) + mở 0.0s câu hỏi nghịch lý + ảnh NARA + sa bàn 3D toàn cầu gắn 250 quốc kỳ ISO + bìa dọc 9:16 (news/rekishi.py)"),
}

# Channel 1 is pure Imperial & Shōwa Emperor decisions; Channel 3 is Human Body & Brain (jintai); Channel 4 is Wildlife (yasei).
SEALS = {"皇室の物語": {1}, "皇室の話題": {1}, "皇室秘話": {1}, "令和の皇室": {1}, "昭和の秘話": {1}, "近代史秘話": {1}, "政治家の決断": {1}, "日本政治秘話": {1},
         "宇宙と地球の科学": {2}, "もしもの科学検証": {2}, "宇宙の未解明ミステリー": {2}, "NASA観測ファイル": {2}, "禁断の科学実験": {2},
         "人体の衝撃科学": {3}, "脳と睡眠の謎": {3}, "体の不思議チェック": {3}, "体内ミクロ科学": {3}, "睡眠と男女の科学": {3},
         "野生と深海の謎": {4}, "生き物の衝撃科学": {4}, "深海モンスター図鑑": {4}, "昭和の物語": {4},
         "社会の裏ルール": {5}, "裏マネー学": {5}, "昔ばなし裏録": {5},
         "昭和レトロ": {6}, "昭和の常識": {6}, "昭和の学校": {6}, "バブル時代": {6},
         "江戸秘録": {8}, "江戸の暮らし": {8}, "江戸の裏知識": {8}, "江戸の食と物価": {8},
         "食と健康の裏知識": {9}, "神社の作法": {10}, "日本の禁忌": {10}, "神社の裏知識": {10}, "冠婚葬祭の作法": {10}, "聖域と禁足地": {10},
         "歴史ミステリー": {10}, "封印された歴史": {10}, "古代のオーパーツ": {10},
         "旅と乗り物の裏知識": {11}, "世界の衝撃雑学": {11}, "ホテルと空港の謎": {11}, "鉄道と新幹線の謎": {11},
         "世界の地図ミステリー": {11}, "地政学ミステリー": {11},
         "2chスカッと": {12}, "家族の修羅場": {12}, "遺産相続スカッと": {12},
         "夫婦の物語": {3, 4}, "家族の物語": {3, 4}, "昭和のスター": {3, 4}, "あの人の今": {3, 4}, "人物伝": {3, 4}}
SEALED_CHANNELS = {1}   # channel 1 requires an Imperial seal; channels 2..14 each have dedicated FRAMES
FRAMES = {"koshitsu": {1}, "kagaku": {2}, "jintai": {3}, "yasei": {4}, "fushi": {5, 14}, "ura": {5}, "mukashi": {5}, "kiroku": {6}, "showa_cinema": {6},
          "okane": {7}, "bbs": {7}, "edo": {8}, "shoku": {9}, "showa": {9}, "jinja": {10}, "misuteri": {10}, "tabi": {11},
          "2ch": {12}, "kotoba": {12}, "neon": {13}, "otona": {13}, "chiri": {11, 14}, "rekishi": {15, 16}}
SPLIT = "2026-12-04"    # the seal of channel 1 is asked for since that day
K1_MAGAZINE_FROM = "2026-12-16"   # channel 1 locks strictly to the "magazine" frame from 16/12/2026
K1_KOSHITSU_FROM = "2026-12-28"
CINEMA_V3_FROM = "2026-12-23"
CINEMA_V5_FROM = "2026-12-31"
BUSY = {NEWS: "jnews-busy", REMIX: "remix-busy"}
EXTRA = {NEWS: ["jnews"], REMIX: ["remix"]}   # the kind label of each repo's issues
FOOTER = ""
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
    if seal not in allowed:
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
    dated = re.search(r"\d{4}-\d{2}-\d{2}", name)
    story_date = story.get("date") if isinstance(story.get("date"), str) else (dated[0] if dated else "")
    v3 = story_date >= CINEMA_V3_FROM
    v5 = story_date >= CINEMA_V5_FROM
    if v5 and not story.get("trial") and number in RETIRED:
        hard.append((
            f"channel {number} ({CHANNELS[number][0]}) was retired on 29/12/2026 (Cinema v5.0) and converted to Reup; active self-built channels are {sorted(FOCUS)}",
            f"kênh {number} ({CHANNELS[number][0]}) đã dừng tự xây từ 29/12/2026 (chuyển sang Reup); chỉ mở phiếu cho các kênh tự xây {sorted(FOCUS)}",
        ))
    allowed_k1 = ("magazine",) if v5 else (("magazine", "koshitsu") if story_date >= K1_KOSHITSU_FROM else (("magazine", "story", "koshitsu") if v3 else ("magazine", "koshitsu")))
    if number == 1 and story_date >= K1_MAGAZINE_FROM and not story.get("trial") and story.get("style") not in allowed_k1:
        hard.append((f'channel 1 requires "style" in {allowed_k1!r} (got {story.get("style")!r})',
                     f'kênh 1 bắt buộc dùng khung {allowed_k1!r} (hiện là {story.get("style")!r})'))
    if number == 2 and story_date >= K1_MAGAZINE_FROM and not story.get("trial") and story.get("style") != "kagaku":
        hard.append((f'channel 2 requires "style": "kagaku" (got {story.get("style")!r})',
                     f'kênh 2 bắt buộc dùng khung "style": "kagaku" (hiện là {story.get("style")!r})'))
    if number == 3 and story_date >= K1_MAGAZINE_FROM and not story.get("trial"):
        if story.get("style") != "jintai":
            hard.append((f'channel 3 requires "style": "jintai" (got {story.get("style")!r})',
                         f'kênh 3 bắt buộc dùng khung "style": "jintai" (hiện là {story.get("style")!r})'))
        if (story.get("kicker") or "").strip() not in ("人体の衝撃科学", "脳と睡眠の謎", "体の不思議チェック", "体内ミクロ科学", "睡眠と男女の科学"):
            hard.append((f'channel 3 requires "kicker" in 人体の衝撃科学 / 脳と睡眠の謎 / 体の不思議チェック / 体内ミクロ科学 / 睡眠と男女の科学 (got {story.get("kicker")!r})',
                         f'kênh 3 bắt buộc gắn con dấu 人体の衝撃科学 / 脳と睡眠の謎 / 体の不思議チェック / 体内ミクロ科学 / 睡眠と男女の科学 (hiện là {story.get("kicker")!r})'))
    if number == 4 and story_date >= K1_MAGAZINE_FROM and not story.get("trial"):
        if story.get("style") != "yasei":
            hard.append((f'channel 4 requires "style": "yasei" (got {story.get("style")!r})',
                         f'kênh 4 bắt buộc dùng khung "style": "yasei" (hiện là {story.get("style")!r})'))
        if story_date >= K1_KOSHITSU_FROM and (story.get("kicker") or "").strip() not in ("野生と深海の謎", "生き物の衝撃科学", "深海モンスター図鑑"):
            hard.append((f'channel 4 requires "kicker" in 野生と深海の謎 / 生き物の衝撃科学 / 深海モンスター図鑑 (got {story.get("kicker")!r})',
                         f'kênh 4 bắt buộc gắn con dấu 野生と深海の謎 / 生き物の衝撃科学 / 深海モンスター図鑑 (hiện là {story.get("kicker")!r})'))
    if number == 5 and story_date >= K1_MAGAZINE_FROM and not story.get("trial"):
        if story_date >= "2026-12-31":
            if story.get("style") != "fushi":
                hard.append((f'channel 5 requires "style": "fushi" from 2026-12-31 (got {story.get("style")!r})',
                             f'kênh 5 bắt buộc dùng khung "style": "fushi" từ 31/12/2026 (hiện là {story.get("style")!r})'))
        else:
            if story.get("style") not in ("ura", "fushi"):
                hard.append((f'channel 5 requires "style" in ("ura", "fushi") (got {story.get("style")!r})',
                             f'kênh 5 bắt buộc dùng khung "ura" hoặc "fushi" (hiện là {story.get("style")!r})'))
            if story.get("style") == "ura" and story_date >= K1_KOSHITSU_FROM and (story.get("kicker") or "").strip() != "裏マネー学":
                hard.append((f'channel 5 ("ura") requires "kicker": "裏マネー学" (got {story.get("kicker")!r})',
                             f'kênh 5 ("ura") bắt buộc gắn con dấu "裏マネー学" (hiện là {story.get("kicker")!r})'))
    allowed_k6 = ("showa_cinema",) if story_date >= K1_KOSHITSU_FROM else (("showa_cinema", "kiroku") if v3 else ("kiroku",))
    if number == 6 and story_date >= K1_MAGAZINE_FROM and not story.get("trial"):
        if story.get("style") not in allowed_k6:
            hard.append((f'channel 6 requires "style" in {allowed_k6!r} (got {story.get("style")!r})',
                         f'kênh 6 bắt buộc dùng khung {allowed_k6!r} (hiện là {story.get("style")!r})'))
        if story_date >= K1_KOSHITSU_FROM and (story.get("kicker") or "").strip() not in ("昭和レトロ", "昭和の常識", "昭和の学校", "バブル時代"):
            hard.append((f'channel 6 requires "kicker" in 昭和レトロ / 昭和の常識 / 昭和の学校 / バブル時代 (got {story.get("kicker")!r})',
                         f'kênh 6 bắt buộc gắn con dấu 昭和レトロ / 昭和の常識 / 昭和の学校 / バブル時代 (hiện là {story.get("kicker")!r})'))
    if number == 7 and story_date >= K1_MAGAZINE_FROM and not story.get("trial") and story.get("style") != "okane":
        hard.append((f'channel 7 requires "style": "okane" (got {story.get("style")!r})',
                     f'kênh 7 bắt buộc dùng khung "style": "okane" (hiện là {story.get("style")!r})'))
    if number == 8 and story_date >= K1_MAGAZINE_FROM and not story.get("trial"):
        if story.get("style") != "edo":
            hard.append((f'channel 8 requires "style": "edo" (got {story.get("style")!r})',
                         f'kênh 8 bắt buộc dùng khung "style": "edo" (hiện là {story.get("style")!r})'))
        if (story.get("kicker") or "").strip() not in ("江戸秘録", "江戸の暮らし", "江戸の裏知識", "江戸の食と物価"):
            hard.append((f'channel 8 requires "kicker" in 江戸秘録 / 江戸の暮らし / 江戸の裏知識 / 江戸の食と物価 (got {story.get("kicker")!r})',
                         f'kênh 8 bắt buộc gắn con dấu 江戸秘録 / 江戸の暮らし / 江戸の裏知識 / 江戸の食と物価 (hiện là {story.get("kicker")!r})'))
    if number == 9 and story_date >= K1_MAGAZINE_FROM and not story.get("trial"):
        if story.get("style") != "shoku":
            hard.append((f'channel 9 requires "style": "shoku" (got {story.get("style")!r})',
                         f'kênh 9 bắt buộc dùng khung "style": "shoku" (hiện là {story.get("style")!r})'))
        if (story.get("kicker") or "").strip() != "食と健康の裏知識":
            hard.append((f'channel 9 requires "kicker": "食と健康の裏知識" (got {story.get("kicker")!r})',
                         f'kênh 9 bắt buộc gắn con dấu "kicker": "食と健康の裏知識" (hiện là {story.get("kicker")!r})'))
    if number == 10 and story_date >= K1_MAGAZINE_FROM and not story.get("trial"):
        if story_date >= "2026-12-31":
            if story.get("style") != "misuteri":
                hard.append((f'channel 10 requires "style": "misuteri" from 2026-12-31 (got {story.get("style")!r})',
                             f'kênh 10 bắt buộc dùng khung "style": "misuteri" từ 31/12/2026 (hiện là {story.get("style")!r})'))
        else:
            if story.get("style") != "jinja":
                hard.append((f'channel 10 requires "style": "jinja" (got {story.get("style")!r})',
                             f'kênh 10 bắt buộc dùng khung "style": "jinja" (hiện là {story.get("style")!r})'))
            if (story.get("kicker") or "").strip() not in ("神社の作法", "日本の禁忌", "神社の裏知識", "冠婚葬祭の作法", "聖域と禁足地"):
                hard.append((f'channel 10 requires Shinto/ceremony "kicker" (got {story.get("kicker")!r})',
                             f'kênh 10 bắt buộc gắn con dấu lễ nghi/thánh địa (hiện là {story.get("kicker")!r})'))
    if number == 11 and story_date >= K1_MAGAZINE_FROM and not story.get("trial"):
        if story_date >= "2026-12-31":
            ch_obj = story.get("chiri") if isinstance(story.get("chiri"), dict) else {}
            if story.get("style") != "chiri" or str(ch_obj.get("scope") or "").strip().lower() != "world":
                hard.append((f'channel 11 requires "style": "chiri" with chiri.scope="world" from 2026-12-31 (got style={story.get("style")!r}, scope={ch_obj.get("scope")!r})',
                             f'kênh 11 bắt buộc dùng khung "style": "chiri" (chiri.scope="world") từ 31/12/2026'))
        else:
            if story.get("style") != "tabi":
                hard.append((f'channel 11 requires "style": "tabi" (got {story.get("style")!r})',
                             f'kênh 11 bắt buộc dùng khung "style": "tabi" (hiện là {story.get("style")!r})'))
            if (story.get("kicker") or "").strip() not in ("旅と乗り物の裏知識", "世界の衝撃雑学", "ホテルと空港の謎", "鉄道と新幹線の謎"):
                hard.append((f'channel 11 requires transit/world "kicker" (got {story.get("kicker")!r})',
                             f'kênh 11 bắt buộc gắn con dấu phương tiện/thế giới (hiện là {story.get("kicker")!r})'))
    if number == 14 and story_date >= "2026-12-31" and not story.get("trial"):
        ch_obj14 = story.get("chiri") if isinstance(story.get("chiri"), dict) else {}
        if story.get("style") != "chiri" or str(ch_obj14.get("scope") or "").strip().lower() == "world":
            hard.append((f'channel 14 requires domestic Japan "style": "chiri" (world map scope belongs to channel 11)',
                         f'kênh 14 bắt buộc dùng khung bản đồ Nhật Bản "style": "chiri" (bản đồ thế giới scope="world" thuộc kênh 11)'))
    if number == 12 and story_date >= K1_MAGAZINE_FROM and not story.get("trial"):
        allowed_k12 = ("kotoba",) if story_date >= "2026-12-28" else (("kotoba", "2ch") if v3 else ("2ch",))
        if story.get("style") not in allowed_k12:
            hard.append((f'channel 12 requires "style" in {allowed_k12!r} (got {story.get("style")!r})',
                         f'kênh 12 bắt buộc dùng khung {allowed_k12!r} (hiện là {story.get("style")!r})'))
        if story.get("style") == "2ch" and (story.get("kicker") or "").strip() not in ("2chスカッと", "家族の修羅場", "遺産相続スカッと"):
            hard.append((f'channel 12 ("2ch") requires "kicker" in 2chスカッと / 家族の修羅場 / 遺産相続スカッと (got {story.get("kicker")!r})',
                         f'kênh 12 ("2ch") bắt buộc gắn con dấu 2chスカッと / 家族の修羅場 / 遺産相続スカッと (hiện là {story.get("kicker")!r})'))
    allowed_k13 = ("otona",) if v5 else (("otona", "neon") if v3 else ("neon",))
    if number == 13 and story_date >= K1_MAGAZINE_FROM and not story.get("trial") and story.get("style") not in allowed_k13:
        hard.append((f'channel 13 requires "style" in {allowed_k13!r} (got {story.get("style")!r})',
                     f'kênh 13 bắt buộc dùng khung {allowed_k13!r} (hiện là {story.get("style")!r})'))
    if number == 15 and not story.get("trial"):
        rek15 = story.get("rekishi") if isinstance(story.get("rekishi"), dict) else {}
        th15 = str(rek15.get("theme") or "nihonshi").strip().lower()
        if story.get("style") != "rekishi" or th15 != "nihonshi":
            hard.append((f'channel 15 (Long-01 Japanese History 16:9) requires "style": "rekishi" with theme="nihonshi" (got style={story.get("style")!r}, theme={th15!r})',
                         f'kênh 15 (Long-01 Lịch sử Nhật 16:9) bắt buộc dùng "style": "rekishi" và theme="nihonshi"'))
    if number == 16 and not story.get("trial"):
        rek16 = story.get("rekishi") if isinstance(story.get("rekishi"), dict) else {}
        th16 = str(rek16.get("theme") or "").strip().lower()
        if story.get("style") != "rekishi" or th16 != "sekaishi":
            hard.append((f'channel 16 (Long-02 World History 16:9) requires "style": "rekishi" with theme="sekaishi" (got style={story.get("style")!r}, theme={th16!r})',
                         f'kênh 16 (Long-02 Lịch sử Thế giới 16:9) bắt buộc dùng "style": "rekishi" và theme="sekaishi"'))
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
        print("★ = 9 kênh tự xây Content Cinema v5.0 (7 Short 9:16 + 2 Long 16:9; 5 kênh còn lại chạy qua reup_dispatch.py): " + ", ".join(map(str, sorted(FOCUS))) + "\n")
        for number, (name, repo, _, about) in sorted(CHANNELS.items()):
            frame, material = MAKES[number]
            where = "repo news " if repo == NEWS else "repo remix"
            mark = "✕" if number in RETIRED else ("★" if number in FOCUS else " ")
            print(f"{mark}{number:2d}. {name}\n      {where} ({repo.split('/')[1]}) · khung: {frame}\n      {about}\n"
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
        sys.exit(f"there is no channel {number}: the channels are 1–16 (python tools/video_issue.py --list)")
    if number in RETIRED:
        sys.exit(f"channel {number} ({CHANNELS[number][0]}) is retired: only the active channels {sorted(FOCUS)} open new issues")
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
