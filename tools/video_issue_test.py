"""The channel check of tools/video_issue.py on made-up stories: no network, no GitHub.

    python tools/video_issue_test.py
"""
import sys

import video_issue as tool

NEWS, REMIX = tool.NEWS, tool.REMIX


def story(first, *more, title="", **keys):
    return {"title": title or first, "scenes": [{"lines": [{"text": first, "quote": True}, *more]}], **keys}


def stops(made, number, name="2026-12-14-x", repo=None):
    return bool(tool.kind_problems(made, name, number, tool.CHANNELS[number][1] if repo is None else repo))


def main():
    showa = story("日本に実在した、地図から人が消えた場所3選。", style="showa")
    board = story("付き合って4年の彼氏が、私の誕生日を毎年1日ずつ早めて祝う。", style="bbs")
    family = story("寝たきりの義母の介護を10年続けた私に、夫が離婚届を差し出した。", style="2ch")
    neon_psych = story("夫婦で、言ってはいけない6つの言葉。", style="neon")
    chiri_map = story("日本の地図をよく見ると、和歌山県なのに繋がっていない村があります。", style="chiri")
    edo_hist = story("江戸時代には、罪人たちが泣いて震えた刑罰がありました。", style="edo")
    film = story("無実の罪で終身刑になった銀行員は、刑務所で静かに穴を掘り始めました。", style="band")
    checks = [
        # the table: 14 channels, all 14 consolidated in the news repo since 14/12/2026
        (sorted(tool.CHANNELS) == list(range(1, 15)), "the table has channels 1 to 14"),
        (sorted(tool.MAKES) == list(range(1, 15)), "every channel has its frame and material for --list"),
        (tool.FOCUS == {4, 6, 8, 12, 13, 14}, "the six focus accounts are 4, 6, 8, 12, 13, 14"),
        (all(entry[1] == NEWS for entry in tool.CHANNELS.values()), "all 14 channels are consolidated in the news repo"),
        (tool.CHANNELS[1][0] == "昭和の物語", "channel 1 is 昭和の物語 (untouched)"),
        (len({entry[0] for entry in tool.CHANNELS.values()}) == 14, "no two channels share a name"),
        (all(len(f"Kênh {n}: {entry[3]}"[:100]) > 20 for n, entry in tool.CHANNELS.items()), "every channel says what it makes"),
        (tool.FOOTER == "", "Claude footer is removed"),
        # issue titles: the name of today, and older names of the same account
        (tool.channel_of("[7. Truyện bảng tin] x — y") == 7, "a title of today gives its channel"),
        (tool.channel_of("[7. Hậu trường Hoàng gia Nhật] x — y") == 7, "an older name of the account gives the same number"),
        (tool.channel_of("[Tin Nhật] x") is None and tool.channel_of("[15. x] y") is None, "no channel in other titles"),
        (tool.named_now("[7. Truyện bảng tin] x — y", 7), "the name of today is known as such"),
        (not tool.named_now("[7. Hậu trường Hoàng gia Nhật] x — y", 7), "an older name is known as older"),
        (tool.title_of(4, "題", "ý") == "[4. Hoàng gia Nhật Reiwa] 題 — ý", "channel 4 writes its modern imperial title"),
        (tool.title_of(8, "題", "ý") == "[8. Giai thoại Edo – Chiến Quốc] 題 — ý", "channel 8 writes its Edo–Sengoku title"),
        (tool.channel_of("[8. Chuyện người nổi tiếng thế giới] x — y") == 8
         and not tool.named_now("[8. Chuyện người nổi tiếng thế giới] x — y", 8),
         "older channel-8 issues are recognized as older"),
        (tool.title_of(13, "題", "ý") == "[13. Tâm lý người trưởng thành] 題 — ý", "channel 13 writes its adult psychology title"),
        (tool.title_of(14, "題", "ý") == "[14. Bí ẩn Bản đồ & Địa lý] 題 — ý", "channel 14 writes its geography mystery title"),
        (tool.title_of(12, "題", "ý") == "[12. Truyện 2ch gia đình A] 題 — ý", "channel 12 keeps its 2ch title"),
        (tool.story_name("stories/2026-12-14-x.json") == "2026-12-14-x", "a story's name is its file's"),
        # channel 1 remains strictly sealed & untouched; channel 4 shares 皇室秘話 and 令和の皇室
        (tool.SEALS["昭和の物語"] == {1} and tool.SEALS["皇室の物語"] == {1} and tool.SEALS["皇室の話題"] == {1},
         "昭和の物語, 皇室の物語, 皇室の話題 remain channel 1's alone"),
        (tool.SEALS["皇室秘話"] == {1, 4} and tool.SEALS["令和の皇室"] == {4},
         "皇室秘話 is allowed on 1 and 4; 令和の皇室 on 4"),
        (stops(story("昭和天皇は涙を流しました。", style="story"), 1), "a channel-1 story without a seal stops"),
        (stops(story("昭和天皇は涙を流しました。", style="story", kicker="皇室の物語り"), 1), "a mistyped seal stops"),
        (not stops(story("昭和天皇は涙を流しました。", style="story", kicker="皇室の物語"), 1), "皇室の物語 passes on channel 1"),
        (not stops(story("療養中の雅子さまに批判が集まっていました。", style="magazine", kicker="皇室秘話"), 1),
         "皇室秘話 passes on channel 1"),
        (not stops(story("愛子さまは静かに微笑まれました。", style="magazine", kicker="皇室秘話"), 4),
         "皇室秘話 passes on channel 4"),
        (not stops(story("愛子さまは静かに微笑まれました。", style="magazine", kicker="令和の皇室"), 4),
         "令和の皇室 passes on channel 4"),
        (stops(story("愛子さまは静かに微笑まれました。", style="magazine", kicker="令和の皇室"), 1),
         "令和の皇室 stops on channel 1 (channel 1 uses its own 4 seals)"),
        (not stops(story("山口百恵は、マイクをステージに置きました。", style="magazine", kicker="昭和の物語"), 1),
         "昭和の物語 passes on channel 1"),
        (stops(story("山口百恵は、マイクをステージに置きました。", style="magazine", kicker="昭和の物語"), 4),
         "昭和の物語 stops under channel 4"),
        (not stops(story("昭和天皇は涙を流しました。", style="story"), 1, name="2026-12-03-x"),
         "channel-1 stories before 4/12 are left alone"),
        (not stops(story("昭和天皇は涙を流しました。", style="story", trial=True), 1), "a trial needs no seal"),
        (stops(story("雅子さまは静かに答えました。", style="magazine", kicker="皇室秘話"), 7),
         "an imperial seal stops under other channels"),
        # the frames made for one kind
        (tool.FRAMES == {"showa": {9}, "bbs": {7}, "2ch": {12}, "neon": {13}, "chiri": {14}, "kiroku": {6}, "edo": {8}},
         "seven dedicated frames guard their channels"),
        (not stops(chiri_map, 14) and stops(chiri_map, 4) and stops(chiri_map, 6), "chiri is channel 14's"),
        (not stops(neon_psych, 13) and stops(neon_psych, 12) and stops(neon_psych, 4), "neon is channel 13's"),
        (not stops(edo_hist, 8) and stops(edo_hist, 6) and stops(edo_hist, 9), "edo is channel 8's"),
        (not stops(story("x", style="kiroku"), 6) and stops(story("x", style="kiroku"), 9), "kiroku is channel 6's"),
        (not stops(showa, 9) and stops(showa, 6) and stops(showa, 14), "showa is channel 9's"),
        (not stops(board, 7) and stops(board, 12), "bbs is channel 7's"),
        (not stops(family, 12) and stops(family, 13) and stops(family, 7), "2ch is channel 12's"),
        # untouched channels 2, 3, 5, 10, 11 still work as before
        (all(not stops(film, n) for n in (2, 3, 4, 5, 10, 11)), "a clip story in the band frame passes on video channels"),
        (stops(family, 12, repo=REMIX), "a channel-12 story stops in the remix repo"),
        (stops(edo_hist, 8, repo=REMIX), "a new channel-8 story stops in the remix repo (moved to news)"),
        (stops(story("エリザベス女王は微笑みました。", channel="k10"), 2, repo=NEWS), "a k10 story is a stopped kind"),
    ]
    failed = [what for passed, what in checks if not passed]
    for what in failed:
        print(f"FAILED: {what}")
    if failed:
        sys.exit(1)
    print(f"video_issue_test: {len(checks)} checks ok")


if __name__ == "__main__":
    main()
