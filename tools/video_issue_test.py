"""The channel check of tools/video_issue.py on made-up stories: no network, no GitHub.

    python tools/video_issue_test.py

The table of the 14 channels of 8/12/2026: channel 1 is as it was (its three seals, asked for); the frames made for one
kind belong to that kind's channels (showa 9, bbs 7, 2ch 12, xpost and ikimono 13, fushi and meiga 14 — countdown,
14's kind of 8/12/2026, stopped on 9/12/2026); the seals, frames and first-line
words of the kinds that stopped on 8/12/2026 are gone, so a new story of a changed channel (2, 5, 6, 7, 8, 10, 11, 12,
13, 14) is not stopped for them; the pairs that make the same kind (2 and 11, 3 and 4, 5 and 10) are not
told apart by content (12 and 13 made the same kind until 9/12/2026).
"""
import sys

import video_issue as tool

NEWS, REMIX = tool.NEWS, tool.REMIX


def story(first, *more, title="", **keys):
    return {"title": title or first, "scenes": [{"lines": [{"text": first, "quote": True}, *more]}], **keys}


def stops(made, number, name="2026-12-09-x", repo=None):
    return bool(tool.kind_problems(made, name, number, tool.CHANNELS[number][1] if repo is None else repo))


def main():
    showa = story("日本に実在した、地図から人が消えた場所3選。", style="showa")
    board = story("付き合って4年の彼氏が、私の誕生日を毎年1日ずつ早めて祝う。", style="bbs")
    family = story("寝たきりの義母の介護を10年続けた私に、夫が離婚届を差し出した。", style="2ch")
    post = story("修学旅行の帰りのバスで、先生が突然こう言った。", style="xpost")
    clock = story("終電で、隣の男がナイフを出しました。あなたならどうしますか。", style="countdown")
    satire = story("なぜ「優しい人」ほど一生貧乏なのか？残酷な理由3選。", style="fushi")
    film = story("無実の罪で終身刑になった銀行員は、刑務所で静かに穴を掘り始めました。", style="band")
    checks = [
        # the table: 14 channels, one of them in the remix repo, every one with its frame for --list
        (sorted(tool.CHANNELS) == list(range(1, 15)), "the table has channels 1 to 14"),
        (sorted(tool.MAKES) == list(range(1, 15)), "every channel has its frame and material for --list"),
        (len(tool.FOCUS) == 6 and tool.FOCUS <= set(tool.CHANNELS), "the six focus accounts of 9/12/2026 are channels"),
        ([n for n, entry in tool.CHANNELS.items() if entry[1] == REMIX] == [8], "channel 8 alone is made in the remix repo"),
        (tool.CHANNELS[1][0] == "昭和の物語", "channel 1 is 昭和の物語 since 11/12/2026"),
        (len({entry[0] for entry in tool.CHANNELS.values()}) == 14, "no two channels share a name"),
        (all(len(f"Kênh {n}: {entry[3]}"[:100]) > 20 for n, entry in tool.CHANNELS.items()), "every channel says what it makes"),
        # issue titles: the name of today, and an older name of the same account
        (tool.channel_of("[7. Truyện bảng tin] x — y") == 7, "a title of today gives its channel"),
        (tool.channel_of("[7. Hậu trường Hoàng gia Nhật] x — y") == 7, "an older name of the account gives the same number"),
        (tool.channel_of("[Tin Nhật] x") is None and tool.channel_of("[15. x] y") is None, "no channel in other titles"),
        (tool.named_now("[7. Truyện bảng tin] x — y", 7), "the name of today is known as such"),
        (not tool.named_now("[7. Hậu trường Hoàng gia Nhật] x — y", 7), "an older name is known as older"),
        (tool.title_of(8, "題", "ý") == "[8. Chuyện người nổi tiếng thế giới] 題 — ý",
         "channel 8 is named Chuyện người nổi tiếng thế giới since 9/12/2026"),
        (tool.channel_of("[8. Tâm lý hoạt hình 2D] x — y") == 8 and not tool.named_now("[8. Tâm lý hoạt hình 2D] x — y", 8),
         "an issue of channel 8 under its old name (#58) is channel 8, of the older kind"),
        (tool.title_of(12, "題", "ý") == "[12. Truyện 2ch gia đình A] 題 — ý", "the tool writes the title of today"),
        (tool.story_name("stories/2026-12-09-x.json") == "2026-12-09-x", "a story's name is its file's"),
        (tool.story_name("doodle/stories/kokoro-x/story.json") == "kokoro-x", "a drawn story's name is its folder's"),
        # channel 1: 昭和の物語 since 11/12/2026, its imperial seals of before still pass
        (tool.SEALS["皇室の物語"] == {1} and tool.SEALS["皇室の話題"] == {1} and tool.SEALS["皇室秘話"] == {1},
         "the three imperial seals are channel 1's alone"),
        (stops(story("昭和天皇は涙を流しました。", style="story"), 1), "a channel-1 story without a seal stops"),
        (stops(story("昭和天皇は涙を流しました。", style="story", kicker="皇室の物語り"), 1), "a mistyped seal stops"),
        (not stops(story("昭和天皇は涙を流しました。", style="story", kicker="皇室の物語"), 1), "皇室の物語 passes on channel 1"),
        (not stops(story("療養中の雅子さまに批判が集まっていました。", style="magazine", kicker="皇室秘話"), 1),
         "皇室秘話 passes on channel 1"),
        (tool.SEALS["昭和の物語"] == {1}, "the seal 昭和の物語 is channel 1's alone (11/12/2026)"),
        (not stops(story("山口百恵は、マイクをステージに置きました。", style="magazine", kicker="昭和の物語"), 1),
         "昭和の物語 passes on channel 1"),
        (stops(story("山口百恵は、マイクをステージに置きました。", style="magazine", kicker="昭和の物語"), 3),
         "昭和の物語 stops under another channel"),
        (not stops(story("昭和天皇は涙を流しました。", style="story"), 1, name="2026-12-03-x"), "channel-1 stories before 4/12 are left alone"),
        (not stops(story("昭和天皇は涙を流しました。", style="story", trial=True), 1), "a trial needs no seal"),
        (stops(story("雅子さまは静かに答えました。", style="magazine", kicker="皇室秘話"), 7), "an imperial seal stops under another channel"),
        # the frames made for one kind
        (tool.FRAMES == {"showa": {9}, "bbs": {7}, "2ch": {12}, "xpost": {13}, "ikimono": {13}, "fushi": {14},
                         "meiga": {14}, "kiroku": {6}, "uchu": {4}}, "nine frames belong to a kind"),
        (not stops(story("x", style="meiga"), 14) and stops(story("x", style="meiga"), 4)
         and stops(story("x", style="meiga"), 6), "meiga is channel 14's (since 12/12/2026)"),
        (not stops(story("x", style="ikimono"), 13) and stops(story("x", style="ikimono"), 4),
         "ikimono is channel 13's (since 12/12/2026)"),
        (not stops(story("x", style="kiroku"), 6) and stops(story("x", style="kiroku"), 9), "kiroku is channel 6's"),
        (not stops(showa, 9) and stops(showa, 6) and stops(showa, 14), "showa is channel 9's"),
        (not stops(board, 7) and stops(board, 12), "bbs is channel 7's"),
        (not stops(family, 12) and stops(family, 13) and stops(family, 7), "2ch is channel 12's (since 9/12/2026)"),
        (not stops(post, 13) and stops(post, 12) and stops(post, 4), "xpost is channel 13's"),
        (not stops(satire, 14) and stops(satire, 9) and stops(satire, 4), "fushi is channel 14's (since 9/12/2026)"),
        ("countdown" not in tool.FRAMES and not stops(clock, 9), "countdown, stopped on 9/12/2026, is no channel's"),
        # the changed channels: nothing of the kinds of 4–5/12 stops a new story
        (all(not stops(film, n) for n in (2, 3, 4, 5, 6, 10, 11)), "a clip story in the band frame passes on every video channel"),
        (all(not stops(story("x", style=frame), n) for n in (2, 3, 4, 5, 6, 10, 11)
             for frame in ("full", "magazine", "story", "album", "sengoku", "shinen", "dagashi", "omotenashi", "mochi")),
         "the old frames belong to no channel any more"),
        (all(seal not in tool.SEALS for seal in ("令和の皇室", "皇室の絆", "球界秘話", "伝説の瞬間", "戦国の物語", "江戸の物語",
                                                  "英国王室の物語", "英国王室秘話", "戦争の記憶")), "the seals of the stopped kinds are gone"),
        (not stops(story("x", style="band", kicker="球界秘話"), 10) and not stops(story("x", style="band", kicker="戦国の物語"), 5),
         "an old seal left in a story stops nothing"),
        (not hasattr(tool, "ALIKE") and not hasattr(tool, "REQUIRED_FRAMES"), "the first-line words and required frames are gone"),
        (tool.SEALS["人物伝"] == {3, 4} and tool.SEALS["あの人の今"] == {3, 4}, "the star seals are channels 3 and 4's together"),
        (not stops(story("x", style="magazine", kicker="人物伝"), 3) and not stops(story("x", style="band"), 4),
         "a star story passes on 3 and on 4, with or without a seal"),
        (stops(story("x", style="band", kicker="人物伝"), 6), "a star seal stops under another channel"),
        # the repo of a channel, and the stopped engine
        (stops(family, 12, repo=REMIX), "a channel-12 story stops in the remix repo (the channel moved to news)"),
        (stops(film, 2, repo=REMIX), "a channel-2 story stops in the remix repo"),
        (not stops({"title": "x", "lines": ["x"]}, 8, repo=REMIX) and stops({"title": "x", "lines": ["x"]}, 8, repo=NEWS),
         "channel 8 is made in the remix repo"),
        (stops(story("エリザベス女王は微笑みました。", channel="k10"), 8, repo=REMIX), "a k10 story (British royals) is a stopped kind"),
    ]
    failed = [what for passed, what in checks if not passed]
    for what in failed:
        print(f"FAILED: {what}")
    if failed:
        sys.exit(1)
    print(f"video_issue_test: {len(checks)} checks ok")


if __name__ == "__main__":
    main()
