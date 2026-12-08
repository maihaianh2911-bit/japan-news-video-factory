"""The channel check of tools/video_issue.py on made-up stories: no network, no GitHub.

    python tools/video_issue_test.py

Channels that share one look (2 and 12; 9, 11 and 14) are told apart by what the first line of the story names. A
story opened under the wrong number of such a pair must stop, a right one must pass, a story made before the formats
were split (4/12/2026) is left alone, and a first line that names both sides is counted over the whole script.
"""
import sys

import video_issue as tool


def story(first, *more, title="", **keys):
    return {"title": title or first, "scenes": [{"lines": [{"text": first, "quote": True}, *more]}], **keys}


def stops(made, name, number):
    problems, _ = tool.alike(made, name, number)
    return bool(problems)


def main():
    new, old = "k10-2026-12-05-x", "k10-2026-12-01-x"
    queen = story("13歳で恋した人と73年連れ添ったエリザベス女王は、その人の葬儀で、たった一人で座っていました。", channel="k10")
    diana = story("ダイアナ妃が亡くなる数時間前、15歳と12歳の息子たちは、母からの電話を急いで切っていました。", channel="k10")
    kate = story("「病める時も」と誓い合ってから13年。がんと闘うキャサリン妃のそばには、いつもウィリアム皇太子がいました。",
                 channel="k10")
    mother = story("空襲で家を焼かれたロンドンの人々の怒りは、エリザベス女王の母に向けられました。", channel="k10")
    nobody = story("愛する女性と結婚するため、イギリス国王は、即位からわずか1年足らずで王冠を捨てました。", channel="k10")
    titled = story("15歳と12歳の兄弟は、母の棺の後ろを、黙って歩きました。", title="母の棺を追って ダイアナ妃と二人の息子",
                   channel="k10")
    both = story("ダイアナ妃が亡くなったとき、イギリス国民の怒りは、エリザベス女王に向けられました。",
                 "女王はバルモラル城にいました。", "女王は孫たちのそばを離れませんでした。", "女王は半旗を掲げさせます。",
                 "女王は棺に頭を下げました。", channel="k10")
    checks = [
        # the two British-royal channels
        (not stops(queen, new, 2), "an Elizabeth story passes as channel 2"),
        (stops(queen, new, 12), "an Elizabeth story stops as channel 12"),
        (not stops(diana, new, 12), "a Diana story passes as channel 12"),
        (stops(diana, new, 2), "a Diana story stops as channel 2"),
        (not stops(kate, new, 12) and stops(kate, new, 2), "William and Catherine are channel 12's"),
        (not stops(mother, new, 2) and stops(mother, new, 12), "the Queen's mother is channel 2's"),
        (stops(nobody, new, 2) and stops(nobody, new, 12), "a first line and title that name nobody stop"),
        (not stops(titled, new, 12) and stops(titled, new, 2), "the title is read when the first line names nobody"),
        (not stops(both, new, 2), "a first line with both sides passes on the side the script names more"),
        (bool(tool.alike(both, new, 2)[1]), "… with a LOOK note"),
        (stops(both, new, 12), "… and stops on the side it names far less"),
        (not stops(diana, old, 2), "a story made before the split is left alone"),
        (not stops(diana, new, 5), "a channel outside the pair is not judged by it"),
        # the three list channels in the showa frame
        (not stops(story("日本に実在した、幻の民族3選。", style="showa"), "2026-12-05-x", 9), "a hidden-Japan list is 9's"),
        (stops(story("日本に実在した、幻の民族3選。", style="showa"), "2026-12-05-x", 14), "… and not 14's"),
        (stops(story("日本に実在した、幻の民族3選。", style="showa"), "2026-12-05-x", 11), "… and not 11's"),
        (not stops(story("天皇陛下が持っていないもの3選。", style="showa"), "2026-12-05-x", 14), "an imperial list is 14's"),
        (stops(story("天皇陛下が持っていないもの3選。", style="showa"), "2026-12-05-x", 9), "… and not 9's"),
        (not stops(story("芸能界を離れて、別の道で成功した芸能人3人。", style="showa"), "2026-12-05-x", 11), "a star list is 11's"),
        (stops(story("芸能界を離れて、別の道で成功した芸能人3人。", style="showa"), "2026-12-05-x", 9), "… and not 9's"),
        (not stops(story("日本に実在した、伝説の剣豪3人。", style="showa"), "2026-12-05-x", 9), "3人 alone does not make a history list 11's"),
        (not stops(story("愛子さまと雅子さまの知られざる習慣3選。", style="showa"), "2026-12-05-x", 14), "named royals pass as 14's"),
        (not stops(story("今より、昭和の方が恵まれていたこと3選。", style="showa"), "2026-12-03-x", 14), "old lists are left alone"),
        (not stops(story("昭和天皇は、涙を流しました。", style="story"), "2026-12-05-x", 9), "another frame is not judged"),
        # missing or unknown seals on sealed channels (from SPLIT onwards)
        (bool(tool.seal_problems(story("昭和天皇は涙を流しました。", style="story"), "2026-12-05-x", 1)), "a sealed channel without kicker stops"),
        (bool(tool.seal_problems(story("昭和天皇は涙を流しました。", style="story", kicker="皇室の物語り"), "2026-12-05-x", 1)), "a mistyped kicker stops"),
        (not tool.seal_problems(story("昭和天皇は涙を流しました。", style="story", kicker="皇室の物語"), "2026-12-05-x", 1), "a valid kicker passes"),
        (tool.SEALS["皇室秘話"] == {1, 7}, "皇室秘話 is channel 1's too since 8/12/2026 (the owner posts that kind on account 1)"),
        (not tool.seal_problems(story("療養中の雅子さまに批判が集まっていました。", style="magazine", kicker="皇室秘話"), "2026-12-08-x", 1), "皇室秘話 passes on channel 1"),
        (tool.SEALS["令和の皇室"] == {13}, "the other channels' seals are still theirs alone"),
        (not tool.seal_problems(story("中森明菜は舞台に戻りました。", style="magazine", kicker="あの人の今"), "2026-12-05-x", 3), "あの人の今 passes seal_problems"),
        (tool.SEALS["あの人の今"] == {3}, "あの人の今 belongs solely to channel 3"),
        (not tool.seal_problems(story("大谷翔平はホームランを放ちました。", style="full", kicker="球界秘話"), "2026-12-05-x", 10), "球界秘話 passes seal_problems"),
        (tool.SEALS["球界秘話"] == {10} and tool.SEALS["伝説の瞬間"] == {10}, "球界秘話 and 伝説の瞬間 belong solely to channel 10"),
        (tool.FRAMES["shinen"] == {8}, "shinen frame belongs solely to channel 8"),
        (not tool.frame_problems(story("現代でも再現できない日本の超絶技術3選。", style="shinen"), "2026-12-05-x", 8), "shinen passes on channel 8"),
        (bool(tool.frame_problems(story("現代でも再現できない日本の超絶技術3選。", style="showa"), "2026-12-05-x", 8)), "non-shinen stops on channel 8"),
        (not tool.frame_problems(story("調べてはいけない日本の秘密3選。", style="nazo"), "2026-12-03-x", 8), "pre-SPLIT channel 8 stories are left alone"),
        (tool.FRAMES["dagashi"] == {6}, "dagashi frame belongs solely to channel 6"),
        (not tool.frame_problems(story("今なら一発アウトな、昭和の冬の学校4選。", style="dagashi"), "2026-12-05-x", 6), "dagashi passes on channel 6"),
        (bool(tool.frame_problems(story("今なら一発アウトな、昭和の冬の学校4選。", style="showa"), "2026-12-05-x", 6)), "non-dagashi stops on channel 6"),
        (tool.FRAMES["omotenashi"] == {11} and tool.FRAMES["mochi"] == {14} and tool.FRAMES["showa"] == {9},
         "omotenashi, mochi and showa belong solely to channels 11, 14 and 9"),
        (not tool.frame_problems(story("「これが本当の先進国なんだよ」。", style="omotenashi"), "2026-12-05-x", 11), "omotenashi passes on channel 11"),
        (bool(tool.frame_problems(story("「これが本当の先進国なんだよ」。", style="full"), "2026-12-05-x", 11)), "non-omotenashi stops on channel 11"),
        (not tool.frame_problems(story("高さ15メートルの壁を造り抜いた村長がいました。", style="mochi"), "2026-12-05-x", 14), "mochi passes on channel 14"),
        (bool(tool.frame_problems(story("高さ15メートルの壁を造り抜いた村長がいました。", style="square"), "2026-12-05-x", 14)), "non-mochi stops on channel 14"),
        (not tool.seal_problems(story("昭和天皇は涙を流しました。", style="story"), "2026-12-03-x", 1), "stories before SPLIT are left alone"),
        # every word list belongs to a channel of the 14, and no word stands on two sides of one pair
        (all(channel in tool.CHANNELS for _, _, words in tool.ALIKE for channel in words), "the channels of ALIKE exist"),
        (all(len(set(sum(map(list, words.values()), []))) == sum(map(len, words.values())) for _, _, words in tool.ALIKE),
         "no word on two sides"),
    ]
    failed = [what for passed, what in checks if not passed]
    for what in failed:
        print(f"FAILED: {what}")
    if failed:
        sys.exit(1)
    print(f"video_issue_test: {len(checks)} checks ok")


if __name__ == "__main__":
    main()
