"""The channel check of tools/video_issue.py on made-up stories: no network, no GitHub.

    python tools/video_issue_test.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from news import custom
import video_issue as tool

NEWS, REMIX = tool.NEWS, tool.REMIX


def story(first, *more, title="", **keys):
    return {"title": title or first, "scenes": [{"lines": [{"text": first, "quote": True}, *more]}], **keys}


def stops(made, number, name="2026-12-14-x", repo=None):
    return bool(tool.kind_problems(made, name, number, tool.CHANNELS[number][1] if repo is None else repo))


def main():
    kagaku = story("昭和52年に旅立ったボイジャー1号が、ついに1光日の彼方に到達しました。", style="kagaku")
    mukashi = story("童謡『てるてる坊主』には、消された3番の歌詞があります。", style="mukashi", kicker="昔ばなし裏録")
    okane = story("申請しないと1円ももらえない国のお金4選。", style="okane")
    shoku = story("実はほぼ油と添加物で出来ているスーパーの食品4選。", style="shoku")
    jinja = story("実は神様に失礼になる神社のNG作法4選。", style="jinja")
    tabi = story("飛行機の窓に開いた小さな穴の本当の役割をご存じですか。", style="tabi")
    jintai = story("お風呂で指がシワシワになる本当の理由。", style="jintai")
    showa = story("日本に実在した、地図から人が消えた場所3選。", style="showa")
    board = story("付き合って4年の彼氏が、私の誕生日を毎年1日ずつ早めて祝う。", style="bbs")
    family = story("寝たきりの義母の介護を10年続けた私に、夫が離婚届を差し出した。", style="2ch")
    neon_psych = story("夫婦で、言ってはいけない6つの言葉。", style="neon")
    chiri_map = story("日本の地図をよく見ると、和歌山県なのに繋がっていない村があります。", style="chiri")
    edo_hist = story("江戸時代には、罪人たちが泣いて震えた刑罰がありました。", style="edo", kicker="江戸秘録")
    film = story("愛子さまは静かに微笑まれました。", style="band")
    checks = [
        # the table: Cinema v5.0 (29/12/2026) — strictly 14 channels (1..14): 9 active self-built (7 Short + 2 Long 16:9 on K8 & K6) + 5 Reup accounts (K2, K3, K4, K7, K9)
        (sorted(tool.CHANNELS) == list(range(1, 15)), "the table has strictly channels 1 to 14 (no channel 15 or 16)"),
        (sorted(tool.MAKES) == list(range(1, 15)), "every channel 1..14 has its frame and material for --list"),
        (tool.RETIRED == {2, 3, 4, 7, 9}, "5 old trivia self-built channels are retired in Cinema v5.0 (converted to 5 Reup accounts)"),
        (tool.FOCUS == {1, 5, 6, 8, 10, 11, 12, 13, 14}, "9 active self-built content accounts (7 Short + 2 Long 16:9 on K8 & K6) are locked"),
        (tool.FOCUS & tool.RETIRED == set() and len(tool.FOCUS) + len(tool.RETIRED) == 14, "9 active + 5 Reup = 14 channels"),
        (all(entry[1] == NEWS for entry in tool.CHANNELS.values()), "all channels are consolidated in the news repo"),
        (tool.CHANNELS[1][0] == "Hoàng thất & Chính trị gia Nhật", "channel 1 is Hoàng thất & Chính trị gia Nhật"),
        (tool.CHANNELS[10][0] == "Bí ẩn Lịch sử & Đất cấm Nhật Bản", "channel 10 is Bí ẩn Lịch sử & Đất cấm Nhật Bản"),
        (tool.CHANNELS[11][0] == "Bí ẩn Bản đồ Thế giới", "channel 11 is Bí ẩn Bản đồ Thế giới"),
        (tool.CHANNELS[8][0] == "Bước ngoặt Lịch sử Nhật Bản (Long 16:9)", "channel 8 is Long-01 Japanese History 16:9"),
        (tool.CHANNELS[6][0] == "Đại chiến & Đế chế Thế giới (Long 16:9)", "channel 6 is Long-02 World History 16:9"),
        (len({entry[0] for entry in tool.CHANNELS.values()}) == 14, "no two channels share a name"),
        (all(len(f"Kênh {n}: {entry[3]}"[:100]) > 20 for n, entry in tool.CHANNELS.items()), "every channel says what it makes"),
        (tool.FOOTER == "", "Claude footer is removed"),
        # issue titles: the name of today, and older names of the same account
        (tool.channel_of("[7. Mẹo Ô tô & Đời sống] x — y") == 7, "a title of today gives its channel"),
        (tool.channel_of("[7. Tiền bạc & Chế độ] x — y") == 7, "an older economics name of channel 7 gives 7"),
        (tool.channel_of("[7. Truyện bảng tin] x — y") == 7, "an older board name of channel 7 gives the same number"),
        (tool.channel_of("[7. Hậu trường Hoàng gia Nhật] x — y") == 7, "an even older name of channel 7 gives 7"),
        (tool.channel_of("[3. Sao Nhật A] x — y") == 3 and not tool.named_now("[3. Sao Nhật A] x — y", 3),
         "older channel-3 Sao Nhật A issues remain recognized as channel 3"),
        (tool.channel_of("[11. Review phim B] x — y") == 11 and not tool.named_now("[11. Review phim B] x — y", 11),
         "older channel-11 Review phim B issues remain recognized as channel 11"),
        (tool.channel_of("[1. 昭和の物語] x — y") == 1 and not tool.named_now("[1. 昭和の物語] x — y", 1),
         "older channel-1 昭和の物語 issues remain recognized as channel 1"),
        (tool.channel_of("[1. Hoàng gia Nhật & Thiên hoàng] x — y") == 1 and not tool.named_now("[1. Hoàng gia Nhật & Thiên hoàng] x — y", 1),
         "older channel-1 Hoàng gia Nhật & Thiên hoàng issues remain recognized as channel 1"),
        (tool.channel_of("[4. 昭和の物語] x — y") == 4 and not tool.named_now("[4. 昭和の物語] x — y", 4),
         "older channel-4 昭和の物語 issues remain recognized as channel 4"),
        (tool.channel_of("[Tin Nhật] x") is None and tool.channel_of("[15. x] y") is None and tool.channel_of("[16. x] y") is None, "no channel in non-1..14 titles"),
        (tool.named_now("[7. Mẹo Ô tô & Đời sống] x — y", 7), "the name of today is known as such"),
        (not tool.named_now("[7. Tiền bạc & Chế độ] x — y", 7), "previous Tiền bạc & Chế độ name is recognized as older"),
        (not tool.named_now("[7. Truyện bảng tin] x — y", 7), "an older name is known as older"),
        (tool.title_of(1, "題", "ý") == "[1. Hoàng thất & Chính trị gia Nhật] 題 — ý", "channel 1 writes its Cinema v5.0 imperial & politician title"),
        (tool.title_of(2, "題", "ý") == "[2. Khoa học Vũ trụ & Trái Đất] 題 — ý", "channel 2 keeps its historical label"),
        (tool.title_of(3, "題", "ý") == "[3. Cơ thể người & Não bộ] 題 — ý", "channel 3 keeps its historical label"),
        (tool.title_of(4, "題", "ý") == "[4. Động vật & Sinh vật Biển sâu] 題 — ý", "channel 4 keeps its historical label"),
        (tool.title_of(5, "題", "ý") == "[5. Kinh tế & Thuế Nhật thực chiến] 題 — ý", "channel 5 writes its Cinema v5.0 economy & tax title"),
        (tool.title_of(7, "題", "ý") == "[7. Mẹo Ô tô & Đời sống] 題 — ý", "channel 7 keeps its historical label"),
        (tool.channel_of("[5. Cổ tích & Truyền thuyết] x — y") == 5
         and not tool.named_now("[5. Cổ tích & Truyền thuyết] x — y", 5),
         "older channel-5 folklore issues remain recognized as channel 5"),
        (tool.title_of(8, "題", "ý") == "[8. Bước ngoặt Lịch sử Nhật Bản (Long 16:9)] 題 — ý", "channel 8 writes its Long-01 Japanese history 16:9 title"),
        (tool.channel_of("[8. Giai thoại Edo – Chiến Quốc] x — y") == 8
         and not tool.named_now("[8. Giai thoại Edo – Chiến Quốc] x — y", 8)
         and tool.channel_of("[8. Chuyện người nổi tiếng thế giới] x — y") == 8
         and not tool.named_now("[8. Chuyện người nổi tiếng thế giới] x — y", 8),
         "older channel-8 Edo & celebrity issues are recognized as older"),
        (tool.title_of(9, "題", "ý") == "[9. Thực phẩm & Sức khỏe] 題 — ý", "channel 9 keeps its historical label"),
        (tool.title_of(10, "題", "ý") == "[10. Bí ẩn Lịch sử & Đất cấm Nhật Bản] 題 — ý", "channel 10 writes its Cinema v5.0 dark mystery title"),
        (tool.title_of(11, "題", "ý") == "[11. Bí ẩn Bản đồ Thế giới] 題 — ý", "channel 11 writes its Cinema v5.0 world map title"),
        (tool.title_of(6, "題", "ý") == "[6. Đại chiến & Đế chế Thế giới (Long 16:9)] 題 — ý", "channel 6 writes its Long-02 world history 16:9 title"),
        (tool.channel_of("[6. Hoài niệm Shōwa & Bong Bóng] x — y") == 6
         and not tool.named_now("[6. Hoài niệm Shōwa & Bong Bóng] x — y", 6),
         "older channel-6 Showa issues remain recognized as channel 6"),
        (tool.title_of(12, "題", "ý") == "[12. Triết lý Sách mở & Chữa lành] 題 — ý", "channel 12 writes its Cinema v5.0 open-book healing title"),
        (tool.title_of(13, "題", "ý") == "[13. Tâm lý Gia đình & Vợ chồng] 題 — ý", "channel 13 writes its Cinema v5.0 family psychology title"),
        (tool.title_of(14, "題", "ý") == "[14. Bí ẩn Bản đồ Nhật Bản] 題 — ý", "channel 14 writes its Cinema v5.0 domestic Japan map title"),
        (tool.story_name("stories/2026-12-14-x.json") == "2026-12-14-x", "a story's name is its file's"),
        # channel 1 holds all Imperial seals; channel 4 holds 野生と深海の謎 / 生き物の衝撃科学 (& legacy 昭和の物語); K5 & K8 have their seals
        (tool.SEALS["皇室の物語"] == {1} and tool.SEALS["皇室の話題"] == {1}
         and tool.SEALS["皇室秘話"] == {1} and tool.SEALS["令和の皇室"] == {1}
         and tool.SEALS["昭和の秘話"] == {1} and tool.SEALS["近代史秘話"] == {1}
         and tool.SEALS["政治家の決断"] == {1} and tool.SEALS["日本政治秘話"] == {1},
         "Imperial, Shōwa/Modern History, and Politician seals belong strictly to channel 1"),
        (tool.SEALS["野生と深海の謎"] == {4} and tool.SEALS["生き物の衝撃科学"] == {4} and tool.SEALS["昭和の物語"] == {4},
         "野生と深海の謎 / 生き物の衝撃科学 belong strictly to channel 4"),
        (tool.SEALS["社会の裏ルール"] == {5} and tool.SEALS["昔ばなし裏録"] == {5} and tool.SEALS["江戸秘録"] == {8},
         "社会の裏ルール / 昔ばなし裏録 guard channel 5 and 江戸秘録 guards channel 8"),
        (stops(story("昭和天皇は涙を流しました。", style="story"), 1), "a channel-1 story without a seal stops"),
        (stops(story("昭和天皇は涙を流しました。", style="story", kicker="皇室の物語り"), 1), "a mistyped seal stops"),
        (not stops(story("昭和天皇は涙を流しました。", style="story", kicker="皇室の物語"), 1), "皇室の物語 passes on channel 1"),
        (not stops(story("療養中の雅子さまに批判が集まっていました。", style="magazine", kicker="皇室秘話"), 1),
         "皇室秘話 passes on channel 1"),
        (not stops(story("愛子さまは静かに微笑まれました。", style="magazine", kicker="令和の皇室"), 1),
         "令和の皇室 passes on channel 1"),
        (not stops(story("「全ての責任はこの田中角栄が背負う」と大蔵省で宣言しました。", style="magazine", kicker="昭和の秘話"), 1, name="2026-12-28-x")
         and stops(story("「全ての責任はこの田中角栄が背負う」と大蔵省で宣言しました。", style="magazine", kicker="昭和の秘話"), 6, name="2026-12-28-x")
         and not stops(story("1890年、和歌山沖でトルコの軍艦が座礁しました。", style="magazine", kicker="近代史秘話"), 1, name="2026-12-28-x")
         and stops(story("1890年、和歌山沖でトルコの軍艦が座礁しました。", style="magazine", kicker="近代史秘話"), 8, name="2026-12-28-x"),
         "昭和の秘話 and 近代史秘話 belong strictly to channel 1 on magazine"),
        (stops(story("愛子さまは静かに微笑まれました。", style="magazine", kicker="皇室秘話"), 4),
         "皇室秘話 stops under channel 4"),
        (stops(story("山口百恵は、マイクをステージに置きました。", style="magazine", kicker="昭和の物語"), 1),
         "昭和の物語 stops under channel 1"),
        (not stops(story("水深4000メートルの深海で母ダコが見つかりました。", style="yasei", kicker="野生と深海の謎"), 4),
         "yasei with 野生と深海の謎 passes on channel 4"),
        (stops(story("水深4000メートルの深海で母ダコが見つかりました。", style="yasei", kicker="野生と深海の謎"), 2),
         "yasei stops under channel 2"),
        (not stops(story("昭和天皇は涙を流しました。", style="story"), 1, name="2026-12-03-x"),
         "channel-1 stories before 4/12 are left alone"),
        (not stops(story("昭和天皇は涙を流しました。", style="story", trial=True), 1), "a trial needs no seal"),
        (stops(story("雅子さまは静かに答えました。", style="magazine", kicker="皇室秘話"), 7),
         "an imperial seal stops under other channels"),
        # the frames made for dedicated channels
        (tool.FRAMES == {"koshitsu": {1}, "kagaku": {2}, "jintai": {3}, "yasei": {4}, "fushi": {5, 14}, "ura": {5}, "mukashi": {5}, "kiroku": {6}, "showa_cinema": {6},
                         "okane": {7}, "bbs": {7}, "edo": {8}, "shoku": {9}, "showa": {9}, "jinja": {10}, "misuteri": {10}, "tabi": {11},
                         "2ch": {12}, "kotoba": {12}, "neon": {13}, "otona": {13}, "chiri": {11, 14}, "rekishi": {6, 8}},
         "dedicated frames guard all specialized channels"),
        (not stops(kagaku, 2) and stops(kagaku, 6) and stops(kagaku, 14), "kagaku is channel 2's"),
        (not stops(jintai, 3) and stops(jintai, 9) and stops(jintai, 13), "jintai is channel 3's"),
        (not stops(mukashi, 5) and stops(mukashi, 8) and stops(mukashi, 10), "legacy mukashi stays channel 5's"),
        (not stops(story("この国には残酷なルールがある。", style="ura", kicker="社会の裏ルール"), 5)
         and stops(story("この国には残酷なルールがある。", style="ura", kicker="社会の裏ルール"), 7),
         "ura and 社会の裏ルール belong strictly to channel 5"),
        (not stops(okane, 7) and stops(okane, 9) and stops(okane, 12), "okane is channel 7's"),
        (not stops(shoku, 9) and stops(shoku, 7) and stops(shoku, 2), "shoku is channel 9's"),
        (not stops(jinja, 10) and stops(jinja, 5) and stops(jinja, 8), "jinja is channel 10's"),
        (not stops(tabi, 11) and stops(tabi, 7) and stops(tabi, 14), "tabi is channel 11's"),
        (not stops(chiri_map, 14) and stops(chiri_map, 4) and stops(chiri_map, 6), "chiri is channel 14's"),
        (not stops(neon_psych, 13) and stops(neon_psych, 12) and stops(neon_psych, 4), "neon is channel 13's"),
        (not stops(edo_hist, 8) and stops(edo_hist, 6) and stops(edo_hist, 9), "edo and 江戸秘録 are channel 8's"),
        (not stops(story("x", style="kiroku"), 6) and stops(story("x", style="kiroku"), 9), "kiroku is channel 6's"),
        (not stops(showa, 9) and stops(showa, 6) and stops(showa, 14), "legacy showa frame stays channel 9's"),
        (not stops(board, 7) and stops(board, 12), "legacy bbs frame stays channel 7's"),
        (not stops(family, 12) and stops(family, 13) and stops(family, 7), "2ch is channel 12's"),
        (not stops(story("氷点下40度の雪原をシベリアトラが歩いています。", style="yasei"), 4)
         and stops(story("氷点下40度の雪原をシベリアトラが歩いています。", style="yasei"), 8),
         "yasei belongs strictly to channel 4"),
        (stops(family, 12, repo=REMIX), "a channel-12 story stops in the remix repo"),
        (stops(edo_hist, 8, repo=REMIX), "a new channel-8 story stops in the remix repo (moved to news)"),
        (stops(story("エリザベス女王は微笑みました。", channel="k10"), 2, repo=NEWS), "a k10 story is a stopped kind"),
        (stops(story("昭和天皇は静かに頭を下げられました。", style="story", kicker="皇室の物語"), 1, name="2026-12-16-x")
         and not stops(story("昭和天皇は静かに頭を下げられました。", style="magazine", kicker="皇室の物語"), 1, name="2026-12-16-x"),
         "from 16/12/2026 onwards channel 1 locks strictly to magazine frame"),
        # Channel 2 Option B gates (bad_kana_problems & kagaku_problems)
        (bool(custom.bad_kana_problems({"scenes": [{"lines": [{"text": "エンケラドゥス", "say": "エンケラドュス"}]}]}))
         and not custom.bad_kana_problems({"scenes": [{"lines": [{"text": "エンケラドゥス", "say": "エンケラドゥス"}]}]}),
         "bad_kana_problems catches malformed foreign mora typos in say"),
        (any("quote" in p for p in custom.kagaku_problems({"style": "kagaku", "scenes": [{"lines": [{"text": "もし月が落ちたら"}]}]}))
         and any("ご存じでしょうか" in p for p in custom.kagaku_problems({"style": "kagaku", "scenes": [{"lines": [{"text": "月が離れていることをご存じでしょうか。", "quote": True}]}]}))
         and any("16 visual cuts" in p for p in custom.kagaku_problems({"style": "kagaku", "stage": "render", "searches": ["video:nasa:Moon"], "scenes": [{"photo": [{"pick": "1-1"}], "lines": [{"text": "もし月が落ちたら", "quote": True}]}]}))
         and any("sim_" in p or "OpenCV" in p for p in custom.kagaku_problems({
             "style": "kagaku", "date": "2026-12-22",
             "searches": ["file:stories/media/test/sim_01.mp4", "file:stories/media/music/bach-prelude-c-warm.mp3"],
             "music": {"pick": "2-1"},
             "scenes": [{"value": "発生直後", "lines": [{"text": "もし東京に落ちたら", "quote": True}, {"text": "本当の悪夢はここからです。" + "あ" * 40}, {"text": "ちなみに最後は豆知識です。"}]}],
         }))
         and any("classical/comedic BGM" in p for p in custom.kagaku_problems({
             "style": "kagaku", "date": "2026-12-22",
             "searches": ["file:stories/media/music/bach-prelude-c-warm.mp3"],
             "music": {"pick": "1-1"},
             "scenes": [{"value": "発生直後", "lines": [{"text": "もし東京に落ちたら", "quote": True}]}],
         })),
         "kagaku_problems enforces 0.0s quote hook, bans museum filler hooks, requires >= 16 cuts, and enforces v2.0 Sci-Fi/clean-HUD/no-sim gates"),
        # Channel 4 Cinema yasei gates (yasei_problems & move/accent helpers)
        (any("4 Kansai-tsukkomi" in p for p in custom.yasei_problems({"style": "yasei", "scenes": [{"lines": [{"text": "なんでラッコは手を繋ぐん？"}]}]}))
         and any("end sharply" in p for p in custom.yasei_problems({"style": "yasei", "scenes": [{"lines": [{"text": "a", "yellow": True}, {"text": "b", "yellow": True}, {"text": "c", "yellow": True}, {"text": "d", "yellow": True}, {"text": "最後が白文字"}]}]}))
         and any("more than 2 times" in p for p in custom.yasei_problems({
             "style": "yasei", "stage": "render",
             "searches": ["video:pexels:sea otter", "video:pexels:kelp forest"],
             "scenes": [{
                 "photo": [{"pick": "1-1"}, {"pick": "1-1"}, {"pick": "1-1"}] + [{"pick": "2-1"}] * 2 + [{"pick": f"1-{i}"} for i in range(2, 11)],
                 "lines": [{"text": "なんで？"}, {"text": "1", "yellow": True}, {"text": "2", "yellow": True}, {"text": "3", "yellow": True}, {"text": "4", "yellow": True}],
             }],
         })),
         "yasei_problems enforces >=4 yellow punchlines, yellow loop ending, >=14 cuts, >=80% video, and max 2 slices per source video"),
        # Channel 5 satirical manga gates (ura_problems)
        (any("funnel" in p for p in custom.ura_problems({"style": "ura", "scenes": [{"lines": ["本当に怖いのはここからだ。", "詳しくはプロフのリンクへ"]}]}))
         and any("bw_red" in p for p in custom.ura_problems({"style": "ura", "scenes": [{"lines": ["給与明細を見てため息が出る。"]}]}))
         and any("16 distinct" in p for p in custom.ura_problems({"style": "ura", "stage": "render", "scenes": [{"photo": [{"pick": "1-1"}], "lines": ["だが、本当に怖いのはここからだ。"]}]}))
         and not custom.ura_problems({"style": "ura", "stage": "script", "scenes": [{"lines": ["毎日満員電車に揺られている。", "だが、本当に怖いのはここからだ。"]}]}),
         "ura_problems bans bio-link funnel spam, requires midpoint bw_red twist, and enforces >=16 manga panels at render"),
        # Channel 6 WWII documentary anti-0:02-dropoff gates (kiroku_problems)
        (any("<= 42 chars" in p for p in custom.kiroku_problems({"style": "kiroku", "scenes": [{"lines": ["昭和18年、アメリカ軍の大艦隊に完全包囲された絶海の孤島から5200人を救い出した奇跡の撤退作戦がありました。"]}]}))
         and any("static portrait hook banned" in p for p in custom.kiroku_problems({
             "style": "kiroku", "stage": "render",
             "searches": ["wiki:木村昌福", "video:Destroyer World War II", "file:stories/media/x/chizu-1.mp4"],
             "scenes": [{"photo": [{"pick": "1-1"}] + [{"pick": "2-1"}] * 12 + [{"pick": "3-1"}] * 2, "lines": ["敵艦隊の目の前から5200人が消えた。"]}],
         }))
         and any("4 Public Domain" in p for p in custom.kiroku_problems({
             "style": "kiroku", "stage": "render",
             "searches": ["video:Destroyer World War II", "file:stories/media/x/chizu-1.mp4", "wiki:キスカ島"],
             "scenes": [{"photo": [{"pick": "1-1"}] * 2 + [{"pick": "2-1"}] * 2 + [{"pick": "3-1"}] * 11, "lines": ["敵艦隊の目の前から5200人が消えた。"]}],
         })),
         "kiroku_problems enforces <=42-char 0-2s hook line, 0.0s moving video/map hook, >=15 cuts, >=4 archival films, and >=2 kiroku_zu maps"),
        # Channel 7 @ensutoking car/lifehack gates (style lock, okane_problems, MOVE_ALIASES & zero-drift callouts)
        (stops(board, 7, name="2026-12-16-x") and not stops(okane, 7, name="2026-12-16-x"),
         "from 16/12/2026 onwards channel 7 locks strictly to okane frame (legacy bbs blocked)"),
        (any("okane.stack" in p for p in custom.okane_problems({"style": "okane", "scenes": [{"lines": ["運転免許証の裏の意味3選。"]}]}))
         and any("jump straight" in p for p in custom.okane_problems({
             "style": "okane",
             "scenes": [
                 {"okane": {"stack": ["免許証の", "この数字", "要注意"], "circle": [0.7, 0.7, 0.05, 0.05]}, "lines": ["運転免許証の裏の意味3選。"]},
                 {"lines": ["財布の中にいつも入っている運転免許証ですが、実は秘密があります。"]},
             ],
         }))
         and any("16 rapid" in p for p in custom.okane_problems({
             "style": "okane", "stage": "render",
             "scenes": [
                 {"okane": {"stack": ["免許証の", "この数字", "要注意"], "circle": [0.7, 0.7, 0.05, 0.05]}, "photo": [{"pick": "1-1"}], "lines": ["運転免許証の裏の意味3選。"]},
                 {"okane": {"circle": [0.6, 0.4, 0.06, 0.06]}, "photo": [{"pick": "2-1"}], "lines": ["第3位、最後の12桁目は再発行回数だから注意してね。"]},
                 {"okane": {"arrow": [0.3, 0.2, 0.5, 0.4]}, "photo": [{"pick": "3-1"}], "lines": ["第2位、最初の4桁で取得年が一発で分かるんだよ。"]},
             ],
         }))
         and not custom.okane_problems({
             "style": "okane", "stage": "script",
             "scenes": [
                 {"okane": {"stack": ["免許証の", "この数字", "要注意"], "circle": [0.7, 0.7, 0.05, 0.05]}, "lines": ["運転免許証のこの数字が2以上の人は要注意、裏の意味3選。"]},
                 {"lines": ["第3位、番号の最後の12桁目は再発行回数だから注意してね。", "第2位、最初の4桁で取得年が一発で分かるんだよ。"]},
             ],
         }),
         "okane_problems enforces 0s-filler hook + stack + callout at 0.0s, direct Rank jump in scene 2, conversational tone, and >=16 cuts at render"),
    ]
    from news import okane as ok_mod
    tf0 = ok_mod._view_transform((1600, 1200), 1080, 1350, 0.5, 0.45, "cover", "push", 0.0, False, False)
    tf5 = ok_mod._view_transform((1600, 1200), 1080, 1350, 0.5, 0.45, "cover", "push", 0.5, False, False)
    tf1 = ok_mod._view_transform((1600, 1200), 1080, 1350, 0.5, 0.45, "cover", "push", 1.0, False, False)
    c0, _ = ok_mod._project_callouts([0.62, 0.38, 0.05, 0.05], None, "screen", tf5, tf0)
    c1, _ = ok_mod._project_callouts([0.62, 0.38, 0.05, 0.05], None, "screen", tf5, tf1)
    raw0 = ok_mod._win_to_raw((c0[0], c0[1]), tf0)
    raw1 = ok_mod._win_to_raw((c1[0], c1[1]), tf1)
    checks.append((
        ok_mod._resolve_move("push-in", 0) == "push"
        and ok_mod._resolve_move("pan-right", 0) == "pan_right"
        and ok_mod._resolve_move("hold", 0) == "hold"
        and abs(raw0[0] - raw1[0]) < 1e-6 and abs(raw0[1] - raw1[1]) < 1e-6,
        "okane MOVE_ALIASES maps hyphenated moves and _project_callouts keeps 0.00px drift on raw document coordinates"
    ))
    # Channel 8 Edo Daily Life + Edo–Sengoku documentary gates (style+3-seal lock, countdown, kurashi diagram & AI disclaimer)
    import tools.kiroku_zu as kzu_mod
    k_bukka = kzu_mod.kurashi({
        "heading": "江戸庶民のリアル物価（現代換算）",
        "rows": [
            {"label": "二八そば 1杯", "edo": "16文", "modern": "約400円", "share": 0.22},
            {"label": "裏長屋の家賃（月）", "edo": "500文", "modern": "約1.2万円", "share": 0.55, "accent": True},
        ],
        "note": "※1両＝現代の約10万〜13万円（米価・賃金基準）",
    })(2.5)
    k_madori = kzu_mod.kurashi({
        "mode": "madori",
        "heading": "江戸の裏長屋「九尺二間」（約11㎡）",
        "rooms": [
            {"box": [0.0, 0.0, 0.34, 1.0], "name": "土間・炊事場", "sub": "約1.5畳", "tone": "earth"},
            {"box": [0.34, 0.0, 1.0, 1.0], "name": "居間・寝室（4.5畳）", "sub": "家族4人がここで寝起き！", "tone": "tatami", "accent": True},
        ],
    })(2.5)
    checks.extend([
        (stops(story("x", style="edo"), 8, name="2026-12-16-x")
         and stops(story("x", style="magazine", kicker="江戸秘録"), 8, name="2026-12-16-x")
         and not stops(story("x", style="edo", kicker="江戸秘録"), 8, name="2026-12-16-x")
         and not stops(story("x", style="edo", kicker="江戸の暮らし"), 8, name="2026-12-16-x")
         and not stops(story("x", style="edo", kicker="江戸の裏知識"), 8, name="2026-12-16-x")
         and stops(story("x", style="edo", kicker="江戸の暮らし"), 6, name="2026-12-16-x"),
         "from 16/12/2026 onwards channel 8 locks strictly to style edo + kicker in 江戸秘録 / 江戸の暮らし / 江戸の裏知識"),
        (any("江戸の暮らし" in p for p in custom.edo_problems({"style": "edo", "scenes": [{"lines": [{"text": "いっそ死刑にしてくれ", "quote": True}]}]}))
         and any("fx.depth" in p for p in custom.edo_problems({"style": "edo", "kicker": "江戸の暮らし", "fx": {"depth": False}, "scenes": [{"lines": [{"text": "家族4人でたった4畳半。", "quote": True}]}]}))
         and any("quote" in p for p in custom.edo_problems({"style": "edo", "kicker": "江戸秘録", "scenes": [{"lines": ["江戸時代の箱根関所では女性だけ調べられました。"]}]}))
         and any("江戸時代の人々は" in p for p in custom.edo_problems({"style": "edo", "kicker": "江戸の暮らし", "scenes": [{"lines": [{"text": "江戸時代の人々は質素に暮らしていました。", "quote": True}]}]}))
         and any("第1位" in p for p in custom.edo_problems({
             "style": "edo", "kicker": "江戸の裏知識", "title": "今ならありえない江戸の暮らし4選",
             "scenes": [{"lines": [{"text": "今ならありえない江戸庶民の衝撃生活4選。", "quote": True}, "1つ目は裏長屋のトイレ事情です。"]}],
         }))
         and any("15 rapid" in p for p in custom.edo_problems({
             "style": "edo", "kicker": "江戸秘録", "stage": "render",
             "searches": ["file:stories/media/x/chizu-edo.mp4", "jps:箱根関所"],
             "scenes": [{"photo": [{"pick": "1-1"}, {"pick": "2-1"}], "lines": [{"text": "いっそ死刑にしてくれと泣いた刑罰。", "quote": True}]}],
         }))
         and any("イメージ画像" in p for p in custom.edo_problems({
             "style": "edo", "kicker": "江戸秘録", "stage": "script",
             "searches": ["file:stories/media/x/ukiyoe_ai.jpg"],
             "scenes": [{"lines": [{"text": "いっそ死刑にしてくれと泣いた刑罰。", "quote": True}, "八丈島には今も丸い墓石が並んでいます。"]}],
         }, extra_caption="江戸の島流しの真実 #歴史 #日本史 #雑学 #江戸時代"))
         and not custom.edo_problems({
             "style": "edo", "kicker": "江戸の暮らし", "stage": "render", "fx": {"depth": True, "enhance": True},
             "title": "今ならありえない江戸の暮らし4選",
             "searches": ["file:stories/media/x/kurashi-nagaya.mp4"] + [f"jps:江戸名所図会 {i}" for i in range(14)],
             "scenes": [{
                 "photo": [{"pick": f"{i}-1"} for i in range(1, 16)],
                 "lines": [{"text": "家族4人でたった4畳半。衝撃の江戸暮らし4選。", "quote": True}, "第1位は深川江戸資料館にも残る裏長屋の共同トイレです。"],
             }],
         }, extra_caption="江戸の暮らし #歴史 #日本史 #雑学 #江戸時代 #江戸の暮らし")
         and not custom.caption_hashtag_problems("#歴史 #日本史 #雑学 #江戸時代 #江戸の暮らし")
         and bool(custom.caption_hashtag_problems("#歴史 #江戸の裏知識"))
         and bool(custom.caption_hashtag_problems("#歴史 #江戸史料"))
         and k_bukka.size == (1080, 1920) and k_madori.size == (1080, 1920),
         "edo_problems & kiroku_zu.kurashi support 2-pillar Edo Daily Life (江戸の暮らし/江戸の裏知識/江戸秘録, countdown 第1位, kurashi diagrams)"),
        # Channel 9 food & health gates (style+seal lock & shoku_problems)
        (stops(showa, 9, name="2026-12-16-x")
         and stops(story("x", style="shoku"), 9, name="2026-12-16-x")
         and not stops(story("x", style="shoku", kicker="食と健康の裏知識"), 9, name="2026-12-16-x"),
         "from 16/12/2026 onwards channel 9 locks strictly to style shoku + kicker 食と健康の裏知識 (legacy showa blocked)"),
        (any("食と健康の裏知識" in p for p in custom.shoku_problems({"style": "shoku", "scenes": [{"lines": [{"text": "ほぼ油と添加物の食品4選。", "quote": True}]}]}))
         and any("スジャータ" in p for p in custom.shoku_problems({
             "style": "shoku", "kicker": "食と健康の裏知識", "title": "要注意食品4選",
             "scenes": [{"lines": [{"text": "スジャータは植物油と添加物でできています。", "quote": True}, "第1位は激安みりん風調味料です。"]}],
         }))
         and any("パスコ" in p for p in custom.shoku_problems({
             "style": "shoku", "kicker": "食と健康の裏知識", "title": "朝食NG食品4選",
             "scenes": [{"lines": [{"text": "朝から血糖値が急上昇する食品4選。", "quote": True}, "第1位は菓子パンです。"]}],
         }, extra_caption="パスコの菓子パンには注意 #健康 #食事 #雑学 #暮らし"))
         and any("第1位" in p for p in custom.shoku_problems({
             "style": "shoku", "kicker": "食と健康の裏知識", "title": "朝食NG食品4選",
             "scenes": [{"lines": [{"text": "朝から血糖値が急上昇する食品4選。", "quote": True}, "1つ目は菓子パンです。"]}],
         }))
         and any("video:" in p for p in custom.shoku_problems({
             "style": "shoku", "kicker": "食と健康の裏知識", "title": "朝食NG食品4選",
             "searches": ["url:https://upload.wikimedia.org/test.mp4"],
             "scenes": [{"lines": [{"text": "朝から血糖値が急上昇する食品4選。", "quote": True}, "第1位は菓子パンです。"]}],
         }))
         and any("moving .mp4 food B-roll clip at 0.0s" in p for p in custom.shoku_problems({
             "style": "shoku", "kicker": "食と健康の裏知識", "stage": "render", "title": "朝食NG食品4選",
             "searches": ["wiki:メロンパン", "video:pouring milk"],
             "scenes": [{"photo": [{"pick": "1-1"}] + [{"pick": "2-1"}] * 14, "lines": [{"text": "朝から血糖値が急上昇する食品4選。", "quote": True}, "第1位は菓子パンです。"]}],
         }))
         and not custom.shoku_problems({
             "style": "shoku", "kicker": "食と健康の裏知識", "stage": "script", "title": "朝食NG食品4選",
             "fx": {"enhance": True},
             "scenes": [
                 {"lines": [{"text": "健康に見えて実は血糖値が急上昇する朝食4選。", "quote": True}]},
                 {"lines": ["第4位は加糖の飲むヨーグルト、第1位は菓子パンです。"]},
             ],
         }, extra_caption="朝食で気をつけたい食品4選 #健康 #食事 #雑学 #暮らし"),
         "shoku_problems enforces 食と健康の裏知識 seal, brand taboo in script+caption, 0.0s quote hook + moving B-roll, countdown 第1位, video: prefix, and >=45% video"),
        # Channel 10 Shinto shrine & etiquette gates (style+seal lock & jinja_problems)
        (stops(story("x", style="jinja"), 10, name="2026-12-16-x")
         and stops(story("x", style="magazine", kicker="神社の作法"), 10, name="2026-12-16-x")
         and not stops(story("x", style="jinja", kicker="神社の作法"), 10, name="2026-12-16-x")
         and not stops(story("x", style="jinja", kicker="日本の禁忌"), 10, name="2026-12-16-x"),
         "from 16/12/2026 onwards channel 10 locks strictly to style jinja + Shinto seal (神社の作法 / 日本の禁忌 / 神社の裏知識)"),
        (any("神社の作法" in p for p in custom.jinja_problems({"style": "jinja", "scenes": [{"lines": [{"text": "神様に失礼なNG作法4選。", "quote": True}]}]}))
         and any("quote" in p for p in custom.jinja_problems({"style": "jinja", "kicker": "神社の作法", "scenes": [{"lines": ["神様に失礼なNG作法4選。"]}]}))
         and any("ちょうずや" in p for p in custom.jinja_problems({
             "style": "jinja", "kicker": "神社の作法", "title": "神社参拝NG4選",
             "scenes": [{"lines": [
                 {"text": "神様に失礼になる神社参拝のNG作法4選。", "quote": True},
                 {"text": "第1位、手水舎の柄杓に口をつけること。", "say": "だいいちい、てみずやのひしゃくにくちをつけること。"},
             ]}],
         }))
         and any("第1位" in p for p in custom.jinja_problems({
             "style": "jinja", "kicker": "神社の作法", "title": "神社参拝NG4選",
             "scenes": [{"lines": [{"text": "神様に失礼になる神社参拝のNG作法4選。", "quote": True}, "1つ目は参道の真ん中を歩くことです。"]}],
         }))
         and any("satie" in p.lower() for p in custom.jinja_problems({
             "style": "jinja", "kicker": "神社の作法", "title": "神社参拝NG4選",
             "searches": ["music:file:stories/media/music/satie-gymnopedie-3.mp3"],
             "music": {"pick": "1-1", "volume": 0.5},
             "scenes": [{"lines": [{"text": "神様に失礼になる神社参拝のNG作法4選。", "quote": True}, "第1位は参道の真ん中を歩くことです。"]}],
         }))
         and any("moving .mp4 shrine B-roll clip at 0.0s" in p for p in custom.jinja_problems({
             "style": "jinja", "kicker": "神社の作法", "stage": "render", "title": "神社参拝NG4選",
             "searches": ["wiki:鳥居", "video:Shinto shrine"],
             "scenes": [{"photo": [{"pick": "1-1"}] + [{"pick": "2-1"}] * 14, "lines": [{"text": "神様に失礼になる神社参拝のNG作法4選。", "quote": True}, "第1位は参道の真ん中を歩くことです。"]}],
         }))
         and not custom.jinja_problems({
             "style": "jinja", "kicker": "神社の作法", "stage": "script", "title": "神社参拝NG4選",
             "fx": {"enhance": True},
             "scenes": [
                 {"lines": [{"text": "神様に失礼になる神社参拝のNG作法4選。", "quote": True}]},
                 {"lines": [{"text": "第4位は手水舎の柄杓に直接口をつけること、第1位はお願い事だけして帰ることです。",
                             "say": "だいよんいはちょうずやのひしゃくにちょくせつくちをつけること、だいいちいはおねがいごとだけしてかえることです。"}]},
             ],
         }),
         "jinja_problems enforces Shinto seal, 0.0s quote hook + moving B-roll, NHK readings (手水舎->ちょうずや), countdown 第1位, flute/non-Satie BGM, and >=40% video"),
        # Channel 12 2ch Kiểu 1 family revenge drama gates (style+seal lock, twoch_problems & talk.role_chip_of)
        (stops(story("x", style="2ch"), 12, name="2026-12-16-x")
         and stops(story("x", style="magazine", kicker="2chスカッと"), 12, name="2026-12-16-x")
         and not stops(story("x", style="2ch", kicker="2chスカッと"), 12, name="2026-12-16-x")
         and not stops(story("x", style="2ch", kicker="遺産相続スカッと"), 12, name="2026-12-16-x"),
         "from 16/12/2026 onwards channel 12 locks strictly to style 2ch + 2chスカッと / 家族の修羅場 / 遺産相続スカッと seal"),
        (any("0:01" in p for p in custom.twoch_problems({
             "style": "2ch", "kicker": "2chスカッと", "masthead": "実家を奪った兄の末路",
             "scenes": [
                 {"lines": ["6年間も田舎で父を一人で介護した私に、葬儀の翌日、一度も見舞いに来なかった兄夫婦が言い放った一言で立場が完全に逆転しました。"]},
                 {"lines": [{"text": "長男の俺が全部継ぐ！", "who": "兄"}, {"text": "当然よ！", "who": "兄嫁"}, {"text": "じゃあどうぞ！", "who": "イッチ", "strong": True}]},
             ],
         }))
         and any("<= 62 chars" in p for p in custom.twoch_problems({
             "style": "2ch", "kicker": "2chスカッと", "masthead": "実家を奪った兄の末路",
             "scenes": [
                 {"lines": [{"text": "俺は長男だぞ！父さんの広い屋敷と山の土地は全部俺が相続する！お前には古い仏壇だけやるから、さっさと書類に実印を押して出て行け！", "who": "兄"}]},
                 {"lines": [{"text": "当然でしょ！", "who": "兄嫁"}, {"text": "分かりました！", "who": "イッチ", "strong": True}]},
             ],
         }))
         and any("satie" in p.lower() for p in custom.twoch_problems({
             "style": "2ch", "kicker": "2chスカッと", "masthead": "実家を奪った兄の末路",
             "searches": ["music:file:stories/media/music/satie-gymnopedie-3.mp3"],
             "music": {"pick": "1-1", "volume": 0.5},
             "scenes": [{"lines": [{"text": "俺が全部継ぐ！", "who": "兄"}, {"text": "当然よ！", "who": "兄嫁"}, {"text": "じゃあどうぞ！", "who": "イッチ", "strong": True}]}],
         }))
         and any("13 distinct" in p for p in custom.twoch_problems({
             "style": "2ch", "kicker": "2chスカッと", "masthead": "実家を奪った兄の末路", "stage": "render",
             "scenes": [{"photo": [{"pick": "1-1"}], "lines": [{"text": "俺が全部継ぐ！", "who": "兄"}, {"text": "当然よ！", "who": "兄嫁"}, {"text": "どうぞ！", "who": "イッチ", "strong": True}]}],
         }))
         and not custom.twoch_problems({
             "style": "2ch", "kicker": "2chスカッと", "masthead": "「妹には仏壇だけｗ」と奪った兄の末路", "stage": "script",
             "fx": {"enhance": True},
             "scenes": [
                 {"lines": [{"text": "父の葬儀直後、兄が怒鳴りました。"}, {"text": "長男の俺が実家は全部継ぐ！お前には仏壇だけやるｗ", "who": "兄"}]},
                 {"lines": [{"text": "東京の私たちは忙しいの、1円も要求しないでよ！", "who": "兄嫁"}, {"text": "分かりました、解体費450万円の空き家ごとどうぞ！", "who": "イッチ", "strong": True}]},
             ],
         }),
         "twoch_problems enforces 2ch seal, <=38-char or direct-villain 0:01 hook, <=68-char crisp bubbles, >=3 roles + strong comeback, non-Satie BGM, and >=13 panels at render"),
        # Channel 13 adult psychology (@tosi_hitomote) gates (style lock, neon_problems, kinsoku & 25 acts)
        (stops(story("x", style="xpost"), 13, name="2026-12-16-x")
         and stops(story("x", style="ikimono"), 13, name="2026-12-16-x")
         and not stops(story("x", style="neon"), 13, name="2026-12-16-x"),
         "from 16/12/2026 onwards channel 13 locks strictly to style neon (legacy xpost/ikimono blocked)"),
        (any("bans reading back" in p for p in custom.neon_problems({
             "style": "neon",
             "title": "大人になった我が子に、親が言ってはいけない6つの言葉",
             "masthead": "大人になった我が子に、\n言ってはいけない6つの言葉",
             "kicker": "親子の距離と「信じて待つ」心理",
             "pace": {"speed": 1.16, "line_pause": 0.10, "scene_pause": 0.16},
             "scenes": [{"neon": {"act": "cafe_drift"}, "lines": ["大人になった我が子に、親が言ってはいけない6つの言葉。"]}],
         }))
         and any("pace.speed" in p for p in custom.neon_problems({
             "style": "neon",
             "title": "テスト",
             "masthead": "大人になった我が子に、\n言ってはいけない6つの言葉",
             "kicker": "親子の距離と「信じて待つ」心理",
             "pace": {"speed": 1.08, "line_pause": 0.18, "scene_pause": 0.28},
             "scenes": [{"neon": {"act": "cafe_drift"}, "lines": ["良かれと思ってかけた親の一言ほど、我が子を遠ざけてしまう。"]}],
         }))
         and any("satie" in p.lower() for p in custom.neon_problems({
             "style": "neon",
             "title": "テスト",
             "masthead": "大人になった我が子に、\n言ってはいけない6つの言葉",
             "kicker": "親子の距離と「信じて待つ」心理",
             "pace": {"speed": 1.16, "line_pause": 0.10, "scene_pause": 0.16},
             "searches": ["music:file:stories/media/music/satie-gymnopedie-3.mp3"],
             "music": {"pick": "1-1", "volume": 0.4},
             "scenes": [{"neon": {"act": "cafe_drift"}, "lines": ["良かれと思ってかけた親の一言ほど、我が子を遠ざけてしまう。"]}],
         }))
         and any("identical sentence ending" in p for p in custom.neon_problems({
             "style": "neon",
             "title": "テスト",
             "masthead": "大人になった我が子に、\n言ってはいけない6つの言葉",
             "kicker": "親子の距離と「信じて待つ」心理",
             "pace": {"speed": 1.16, "line_pause": 0.10, "scene_pause": 0.16},
             "scenes": [
                 {"neon": {"act": "cafe_drift"}, "lines": ["良かれと思ってかけた親の一言ほど、我が子を遠ざけてしまう。"]},
                 {"neon": [{"act": f"cafe_drift" if i == 99 else a, "pill": f"テスト{i}"}
                           for i, a in enumerate(("halo_preach", "height_pushdown", "battery_drain", "conveyor_loop",
                                                  "pingpong_hijack", "loudspeaker_wall", "overwater_plant", "taxi_leave",
                                                  "ball_to_thorn", "phone_kidoku", "moon_share"))],
                  "lines": [
                      "「まだ結婚しないの？」は、言わないでおこう。",
                      "「誰のおかげだ」は、言わないでおこう。",
                      "「親の言う通りに」は、言わないでおこう。",
                      "「あの子は立派」は、言わないでおこう。",
                  ]},
             ],
         }))
         and not custom.neon_problems({
             "style": "neon",
             "title": "大人になった我が子に、親が言ってはいけない6つの言葉",
             "masthead": "大人になった我が子に、\n言ってはいけない6つの言葉",
             "kicker": "親子の距離と「信じて待つ」心理",
             "pace": {"speed": 1.16, "line_pause": 0.10, "scene_pause": 0.16},
             "searches": ["music:file:stories/media/music/bach-prelude-c-warm.mp3"],
             "music": {"pick": "1-1", "volume": 0.32},
             "scenes": [
                 {"neon": {"act": "cafe_drift", "step": "導入"},
                  "lines": ["良かれと思ってかけた親の一言ほど、大人になった我が子を遠ざけてしまう。"]},
                 {"neon": [
                     {"from_line": 0, "act": "halo_preach", "pill": "まだ結婚しないの", "strike": True},
                     {"from_line": 1, "act": "height_pushdown"},
                     {"from_line": 2, "act": "battery_drain", "pill": "誰のおかげ", "strike": True},
                     {"from_line": 3, "act": "pingpong_hijack", "pill": "親の言う通り", "strike": True},
                     {"from_line": 4, "act": "loudspeaker_wall", "pill": "あの子は立派", "strike": True},
                     {"from_line": 5, "act": "overwater_plant", "pill": "心配だから", "strike": True},
                     {"from_line": 6, "act": "taxi_leave"},
                     {"from_line": 7, "act": "ball_to_thorn"},
                     {"from_line": 8, "act": "mirror_pause"},
                     {"from_line": 9, "act": "trees_distance"},
                     {"from_line": 10, "act": "moon_share", "pill": "安心したよ", "strike": False},
                 ],
                  "lines": [
                      "1つ目、「まだ結婚しないの？」と帰省のたびに採点する言葉だ。",
                      "実家の玄関が重くなり、足が遠のいてしまう。",
                      "2つ目、「誰のおかげで育ったの」は、無償の愛を借金に変えてしまう。",
                      "3つ目、「あの時、親の言う通りにしていれば」と結果論で責めないでおこう。",
                      "4つ目、「親戚のあの子は立派なのに」と比べるのは今日で終わりにしよう。",
                      "5つ目、「心配だから」と暮らしに口を出し続けるのは手放そう。",
                      "過度な心配は「あなたを信じていない」というサインになる。",
                      "そして一番深い溝を作る6つ目は、「親も先が長くない」で縛ることだ。",
                      "気づいただろうか。",
                      "大人が帰りたい実家は、助言ではなく羽を休められる場所だ。",
                      "次に連絡が来たら、「元気そうで安心したよ」とだけ伝えてみよう。",
                  ]},
             ],
         }),
         "neon_problems bans 0:02 title-echo hooks, slow <1.14x speed, Satie dead-air BGM, >=4 monotonous endings, and enforces >=12 curated acts + >=5 speech pills"),
    ])
    from news import talk as talk_mod
    checks.append((
        talk_mod.role_chip_of("兄嫁", False)[0] == "義理の親族"
        and talk_mod.role_chip_of("兄", False)[0] == "親族"
        and talk_mod.role_chip_of("イッチ", True)[0] == "大逆転",
        "talk.role_chip_of distinguishes 兄嫁 vs 兄 cleanly without duplicate who[:1] badge bug"
    ))
    from news import neon as neon_mod
    wrapped_rows = neon_mod._wrap_neon_subtitle("「私なんて、どうせ誰も気にしてない」は、言わないでおこう。")
    checks.append((
        len(neon_mod.PRIMARY_ACTS) == 25
        and all(r and r[0] not in neon_mod.KINSOKU_HEAD and r[-1] not in neon_mod.KINSOKU_TAIL for r in wrapped_rows)
        and "".join(wrapped_rows) == "「私なんて、どうせ誰も気にしてない」は、言わないでおこう。",
        "neon._wrap_neon_subtitle preserves 100% of text while enforcing Japanese kinsoku & closing-quote-particle binding"
    ))
    from PIL import Image as PilImage
    from news import render as render_mod
    from news.sources import Release as SrcRelease
    from datetime import date as dt_date
    rel_dummy = SrcRelease("", "題", dt_date(2026, 12, 16), "", (), "yasei", "", None, 1.0, 0.0, 0.0, None, 2.4)
    acmd = " ".join(render_mod.audio_cmd(Path("/tmp/v.wav"), rel_dummy, 10.0, Path("/tmp/o.mp4")))
    render_mod.use_fx(None)
    render_mod.use_style("jinja")
    hook_canvas = PilImage.new("RGB", (render_mod.W, render_mod.H), (0, 0, 0))
    render_mod.draw_quote(hook_canvas, "神様に失礼になるNG作法4選。", 0.0, hook=True)
    hook_has_ink = hook_canvas.getbbox() is not None
    render_mod.use_style("news")
    checks.extend([
        (stops(story("x", style="magazine"), 2, name="2026-12-16-x")
         and not stops(story("x", style="kagaku"), 2, name="2026-12-16-x")
         and stops(story("x", style="magazine"), 4, name="2026-12-16-x")
         and not stops(story("x", style="yasei"), 4, name="2026-12-16-x")
         and stops(mukashi, 5, name="2026-12-16-x")
         and not stops(story("x", style="ura"), 5, name="2026-12-16-x")
         and stops(story("x", style="magazine"), 6, name="2026-12-16-x")
         and not stops(story("x", style="kiroku"), 6, name="2026-12-16-x"),
         "from 16/12/2026 onwards channels 2 (kagaku), 4 (yasei), 5 (ura), and 6 (kiroku) lock strictly to their dedicated frames"),
        (any("fx.enhance" in p for p in custom.k1_safety_problems({"style": "magazine", "kicker": "皇室の物語", "fx": {"enhance": False}, "scenes": [{"lines": ["x"]}]}))
         and any("fx.enhance" in p for p in custom.yasei_problems({"style": "yasei", "fx": {"enhance": False}, "scenes": [{"lines": [{"text": "a", "yellow": True}] * 4}]}))
         and any("fx.enhance" in p for p in custom.ura_problems({"style": "ura", "fx": {"enhance": False}, "scenes": [{"lines": ["本当に怖いのはここからだ。"]}]}))
         and any("fx.enhance" in p for p in custom.kiroku_problems({"style": "kiroku", "fx": {"enhance": False}, "scenes": [{"lines": ["敵艦隊の目の前から消えた。"]}]}))
         and any("fx.enhance" in p for p in custom.okane_problems({"style": "okane", "fx": {"enhance": False}, "scenes": [{"lines": ["x"]}]}))
         and any("voice" in p for p in custom.validate({"title": "題", "date": "2026-12-16", "style": "magazine", "kicker": "皇室の物語", "scenes": [{"headline": "題", "lines": ["昭和天皇は静かに頷かれました。"]}]})),
         "all 10 upgraded channels block fx.enhance=false and require broadcast loudness voice>=2.0 (-9.3 dB) from 16/12/2026"),
        (any("caption:" in p and "プロフ" in p for p in custom.ura_problems(
             {"style": "ura", "scenes": [{"lines": ["本当に怖いのはここからだ。"]}]},
             extra_caption="社会の真実 詳しくはプロフのリンクから #お金 #社会 #雑学 #日本"
         ))
         and bool(custom.caption_hashtag_problems("題\n文です。文です。\n\n#皇室の物語 #歴史 #日本 #昭和\n\n画像出典: credits.txt"))
         and bool(custom.caption_hashtag_problems("題\n文です。文です。\n\n#健康 #食事 #原材料チェック #雑学\n\n画像出典: credits.txt"))
         and bool(custom.caption_hashtag_problems("題\n文です。文です。\n\n#雑学 #旅行 #旅と乗り物の裏知識 #海外\n\n画像出典: credits.txt"))
         and bool(custom.caption_hashtag_problems("題\n文です。文です。\n\n#歴史 #日本 #shorts #雑学\n\n画像出典: credits.txt"))
         and not custom.caption_hashtag_problems("題\n文です。文です。\n\n#皇室 #天皇 #歴史 #日本 #昭和天皇\n\n画像出典: credits.txt"),
         "caption checks block ura bio-link funnel spam in caption.txt, #shorts, and dead frame-seal hashtags (#皇室の物語, #原材料チェック, #旅と乗り物の裏知識)"),
        ("alimiter" in acmd and "loudnorm=I=-14.5" in acmd and hook_has_ink,
         "render.audio_cmd produces Broadcast -14.5 LUFS limiter args and draw_quote renders Frame-0 hook text even without fx.text"),
        # Channel 11 travel, transit & world wonders gates (style+seal lock, tabi_problems & draw_tabi_callout)
        (stops(story("x", style="tabi"), 11, name="2026-12-16-x")
         and stops(story("x", style="magazine", kicker="旅と乗り物の裏知識"), 11, name="2026-12-16-x")
         and not stops(story("x", style="tabi", kicker="旅と乗り物の裏知識"), 11, name="2026-12-16-x")
         and not stops(story("x", style="tabi", kicker="世界の衝撃雑学"), 11, name="2026-12-16-x")
         and not stops(story("x", style="tabi", kicker="ホテルと空港の謎"), 11, name="2026-12-16-x"),
         "from 16/12/2026 onwards channel 11 locks strictly to style tabi + its 3 seals"),
        (any("kicker" in p for p in custom.tabi_problems({"style": "tabi", "scenes": [{"lines": [{"text": "客室ゼロのホテル。", "quote": True}]}]}))
         and any("fx.enhance" in p for p in custom.tabi_problems({"style": "tabi", "kicker": "ホテルと空港の謎", "fx": {"enhance": False}, "scenes": [{"lines": [{"text": "客室ゼロのホテル。", "quote": True}]}]}))
         and any("第1位" in p for p in custom.tabi_problems({
             "style": "tabi", "kicker": "世界の衝撃雑学", "title": "絶対に入ってはいけない場所3選",
             "scenes": [{"lines": [{"text": "パスポートがあっても入れない場所3選。", "quote": True}, "1つ目は北センチネル島です。"]}],
         }))
         and any("moving .mp4 B-roll clip at 0.0s" in p for p in custom.tabi_problems({
             "style": "tabi", "kicker": "旅と乗り物の裏知識", "stage": "render", "title": "飛行機の窓の穴の謎",
             "searches": ["wiki:ボーイング787", "video:Airplane landing"],
             "scenes": [{"photo": [{"pick": "1-1"}] + [{"pick": "2-1"}] * 14, "lines": [{"text": "飛行機の窓に開いた小さな穴の秘密。", "quote": True}]}],
         }))
         and not custom.tabi_problems({
             "style": "tabi", "kicker": "旅と乗り物の裏知識", "stage": "script", "title": "飛行機の窓の穴の謎",
             "tabi": None,
             "scenes": [{"tabi": {"circle": [0.5, 0.52, 0.08, 0.08], "pic": 1}, "lines": [{"text": "飛行機の窓に開いた直径1ミリの穴の正体。", "quote": True}]}],
         })
         and render_mod.draw_tabi_callout(PilImage.new("RGB", (render_mod.W, render_mod.H), (0, 0, 0)),
                                          {"circle": [0.5, 0.5, 0.08, 0.08], "arrow": [0.2, 0.3, 0.44, 0.46]}).getbbox() is not None,
         "tabi_problems enforces Channel 11 seals, 0.0s quote<=46-char hook, countdown 第1位, callout bounds, and 0.0s+.mp4>=45% video share"),
        # Channel 3 human body, brain & biological limits gates (style+seal lock, jintai_problems, shoku firewall, draw_jintai_callout & jintai_zu)
        (stops(story("x", style="jintai"), 3, name="2026-12-16-x")
         and stops(story("x", style="magazine", kicker="人体の衝撃科学"), 3, name="2026-12-16-x")
         and not stops(story("x", style="jintai", kicker="人体の衝撃科学"), 3, name="2026-12-16-x")
         and not stops(story("x", style="jintai", kicker="脳と睡眠の謎"), 3, name="2026-12-16-x")
         and not stops(story("x", style="jintai", kicker="体の不思議チェック"), 3, name="2026-12-16-x")
         and stops(story("x", style="jintai", kicker="人体の衝撃科学"), 9, name="2026-12-16-x"),
         "from 16/12/2026 onwards channel 3 locks strictly to style jintai + its 3 bio-teal seals"),
        (any("kicker" in p for p in custom.jintai_problems({"style": "jintai", "scenes": [{"lines": [{"text": "指がシワシワになる理由。", "quote": True}]}]}))
         and any("fx.enhance" in p for p in custom.jintai_problems({"style": "jintai", "kicker": "人体の衝撃科学", "fx": {"enhance": False}, "scenes": [{"lines": [{"text": "指がシワシワになる理由。", "quote": True}]}]}))
         and any("スーパーの食品" in p for p in custom.jintai_problems({
             "style": "jintai", "kicker": "人体の衝撃科学", "title": "危険なスーパーの食品",
             "scenes": [{"lines": [{"text": "スーパーの食品に含まれる添加物の罠。", "quote": True}]}],
         }))
         and any("第1位" in p for p in custom.jintai_problems({
             "style": "jintai", "kicker": "体の不思議チェック", "title": "10人に1人しかできない体の特徴3選",
             "scenes": [{"lines": [{"text": "実は進化の途中で消えた体の特徴3選。", "quote": True}, "1つ目は手首の長掌筋です。"]}],
         }))
         and any("moving .mp4 clip at 0.0s" in p for p in custom.jintai_problems({
             "style": "jintai", "kicker": "脳と睡眠の謎", "stage": "render", "title": "指のシワの謎",
             "searches": ["wiki:正中神経", "video:Human hand"],
             "scenes": [{"photo": [{"pick": "1-1"}] + [{"pick": "2-1"}] * 14, "lines": [{"text": "お風呂で指がシワシワになる本当の理由。", "quote": True}]}],
         }))
         and bool(custom.caption_hashtag_problems("題\n文です。文です。\n\n#雑学 #人体 #人体の衝撃科学 #科学\n\n画像出典: credits.txt"))
         and not custom.jintai_problems({
             "style": "jintai", "kicker": "体の不思議チェック", "stage": "script", "title": "お風呂で指がシワシワになる本当の理由",
             "scenes": [{"jintai": {"circle": [0.5, 0.54, 0.09, 0.09], "pic": 0}, "lines": [{"text": "お風呂で指がシワシワになる理由。水を吸ったからではありません。", "quote": True}]}],
         })
         and render_mod.draw_jintai_callout(PilImage.new("RGB", (render_mod.W, render_mod.H), (0, 0, 0)),
                                            {"circle": [0.5, 0.5, 0.08, 0.08], "arrow": [0.2, 0.3, 0.44, 0.46]}).getbbox() is not None
         and kzu_mod.jintai_zu({
             "heading": "心停止後も生き続ける体のパーツ",
             "rows": [{"label": "角膜（目の表面）", "value": "最大24時間", "share": 0.4}, {"label": "皮膚の細胞", "value": "数日間生存", "share": 1.0, "accent": True}],
         })(2.5).size == (1080, 1920),
         "jintai_problems enforces Channel 3 seals, 0% shoku overlap firewall, countdown 第1位, callout bounds, jintai_zu diagram & >=40% .mp4 video"),
        (not stops(story("夫が黙って皿を洗っていました。", style="kotoba", kicker="夫婦の本音"), 12, name="2026-12-23-x")
         and stops(story("夫が黙って皿を洗っていました。", style="kotoba", kicker="夫婦の本音"), 13, name="2026-12-23-x")
         and not stops(story("50代で手放してよかった習慣。", style="otona", kicker="大人の心理"), 13, name="2026-12-23-x")
         and stops(story("50代で手放してよかった習慣。", style="otona", kicker="大人の心理"), 12, name="2026-12-23-x")
         and not stops(story("1989年の金曜日の夜、タクシーは止まりませんでした。", style="showa_cinema", kicker="バブル時代"), 6, name="2026-12-23-x")
         and stops(story("1989年の金曜日の夜、タクシーは止まりませんでした。", style="showa_cinema", kicker="バブル時代"), 1, name="2026-12-23-x"),
         "Cinema v3.0 frames kotoba (K12), otona (K13), and showa_cinema (K6) guard their exact channels"),
        (bool(custom.ai_prose_problems({"scenes": [{"lines": ["文字どおり世界が止まりました。"]}]}, name="2026-12-23-x"))
         and bool(custom.ai_prose_problems({"scenes": [{"lines": ["それは単なる節約ではなく生存戦略だったのです。"]}]}, name="2026-12-23-x"))
         and not custom.ai_prose_problems({"scenes": [{"lines": ["文字どおり世界が止まりました。"]}]}, name="2026-12-20-x")
         and not custom.ai_prose_problems({"scenes": [{"lines": ["翌朝、机の上には鍵だけが置かれていました。"]}]}, name="2026-12-23-x"),
         "ai_prose_problems blocks AI translationese clichés on Cinema v3.0 stories without breaking legacy dates"),
        (bool(custom.kotoba_problems({
             "style": "kotoba", "kicker": "夫婦の本音", "title": "いい夫婦ほど会話が少ない",
             "scenes": [{"lines": ["この動画をパートナーにLINEで送ってください。"]}],
         }))
         and not custom.kotoba_problems({
             "style": "kotoba", "kicker": "夫婦の本音", "title": "いい夫婦ほど会話が少ない",
             "scenes": [
                 {"lines": [{"text": "いい夫婦ほど、実は会話が少ない。", "quote": True}, "沈黙が気まずくない関係だけが残ります。"]},
                 {"lines": ["言葉で埋めなくても安心できるからです。"]},
             ],
         }),
         "kotoba_problems enforces @kano_kotoba inner-voice realism and blocks LINE share-bait"),
    ])

    # 21/12/2026 visual authenticity, AI storyboard retention, Japanese lexical wrap, okane diagram guard & chiri credit clamp
    from news import chiri as chiri_mod, jp_wrap, kotoba as kotoba_mod, ura as ura_mod, yasei as yasei_mod
    from PIL import Image as _PilImg
    from news.visuals import Photo as _VPhoto
    from news.story import Beat as _VBeat
    from news.sources import Release as _VRel
    from datetime import date as _vdate

    jp_tok_checks = [
        ("きのこ", "きのこを毎日食べると免疫力が上がる"),
        ("たくあん", "たくあんとお味噌汁の塩分に注意"),
        ("子どもたち", "子どもたちが笑顔で手を振った90年前の写真"),
        ("笑顔", "子どもたちが笑顔で手を振った90年前の写真"),
        ("90年前", "子どもたちが笑顔で手を振った90年前の写真"),
        ("切り替える", "冬の車内は内気循環から外気導入へ切り替える"),
        ("吸い込む", "外の冷たい空気を吸い込む仕組みだよ"),
        ("冷やしたり", "首の後ろを冷やしたり温めたりする"),
        ("落とす", "木の上から獲物を狙って落とすんや"),
        ("滑り止め", "実はこれ、ふやけではなく「車の雨用タイヤの溝」と同じ滑り止め機能なのです。"),
        ("はちみつ", "健康のために買うはちみつや梅干し、裏に「／」があればほぼ糖液や油です。"),
        ("4時間目", "昼の12時半、4時間目のチャイムと同時に教室の空気が一斉に弾けました。"),
        ("100円玉", "午後には100円玉を握りしめ、近所の駄菓子屋へ走りました。"),
        ("8枚分", "全長14センチの半分以上は長い尾羽で、本体は1円玉8枚分の重さである。"),
        ("20万円分", "財布の免許証にこの一文がある人、うっかり消すと20万円分の権利を失うんです！"),
        ("ではなく", "ご縁を30年保つ大人は、10割ではなく「腹六分」の距離で付き合う。"),
    ]
    jp_wrap_ok = all(
        any(word in tok for tok in jp_wrap.atomic_phrases(sent))
        and any(word in row for row in jp_wrap.split_balanced_rows(sent, max_rows=2, max_chars_one=10, target_max_chars=15))
        and any(word in row for row in kotoba_mod._wrap_japanese(sent, max_chars=13, max_rows=3))
        and any(word in row for row in ok_mod._wrap_rows(sent))
        and any(word in row for row in yasei_mod._wrap_two_rows(sent))
        and any(word in row for row in chiri_mod._wrap_caption(sent))
        and any(word in row for row in ura_mod._wrap_ura_rows(sent))
        for word, sent in jp_tok_checks
    )
    render_mod.use_style("jintai")
    jintai_chunks = render_mod.caption_chunks("実はこれ、ふやけではなく「車の雨用タイヤの溝」と同じ滑り止め機能なのです。")
    quote_intact = len(jintai_chunks) >= 2 and all(c.count("「") == c.count("」") for c in jintai_chunks)
    checks.append((
        jp_wrap_ok and quote_intact,
        "jp_wrap & all 6 renderers preserve Japanese kana words, compound verbs, suffixes, jukugo, and 「…」 quotes whole",
    ))

    # okane diagram callout suppression + fallback shift to real photo
    zu_photo = _VPhoto(_PilImg.new("RGB", (1080, 1350), (20, 24, 32)), "local:img:zu_k07_naiki.jpg", "zu_k07_naiki.jpg", "オリジナル図解", "CC0", "")
    real_photo = _VPhoto(_PilImg.new("RGB", (1080, 1350), (60, 70, 80)), "https://commons.wikimedia.org/wiki/File:Car_AC_Japan.jpg", "Car_AC_Japan.jpg", "Taro", "CC BY", "")
    ok_beat = _VBeat(label="1", headline="", lines=("内気循環と外気導入を切り替えるよ。", "このボタンを押してみて。"))
    ok_rel = _VRel(url="", title="車", published=_vdate(2026, 12, 24), publisher="", paragraphs=(), style="okane",
                   extra={"scene_okanes": [{"circle": [0.5, 0.5, 0.12, 0.12]}]})
    ok_shots = ok_mod._build_okane_timeline([ok_beat], ok_rel, {0: [zu_photo, real_photo]}, [(0.0, 6.0)], [])
    checks.append((
        len(ok_shots) == 2 and ok_shots[0]["circle"] is None and ok_shots[1]["circle"] == [0.5, 0.5, 0.12, 0.12],
        "okane suppresses red circle/arrow callouts on zu_* diagram cards and shifts scene callout to the real object photo",
    ))

    # chiri bottom credit right-edge safe-zone clamp (x <= 916, zero ink past x = 930)
    ch_blank = _PilImg.new("RGBA", (1080, 1920), (0, 0, 0, 255))
    long_cr = "写真：国土地理院地図・総務省統計データおよび気象庁観測資料を基に非常に長いクレジット文字列 (CC BY-SA 4.0) / VOICEVOX:青山龍星"
    ch_drawn = chiri_mod.draw_caption_and_credit(ch_blank, "鳥取県と島根県の境界線", (), long_cr, reveal_share=1.0).convert("RGB")
    right_strip_max = max(max(ch_drawn.getpixel((x, 1462))) for x in range(930, 1078))
    checks.append((
        right_strip_max < 25,
        "chiri clamps long bottom photo/diagram credits strictly inside TikTok right safe-zone (x <= 916)",
    ))

    # custom.py gates: trial=True backdoor blocked, AI storyboard required on kotoba/otona/ura, foreign/wrong-shrine/wrong-drug picks blocked
    trial_blocked = any(
        '"trial": true is reserved' in p
        for p in custom.validate(
            {
                "title": "題", "date": "2026-12-25", "trial": True, "stage": "script", "style": "kotoba",
                "voice": 2.4, "scenes": [{"lines": ["夫婦の会話が減った夜。"]}],
            },
            name="story_k12",
        )
    )
    kotoba_wiki_blocked = any(
        'custom "file:"' in p
        for p in custom.kotoba_problems({
            "style": "kotoba", "date": "2026-12-25", "stage": "render",
            "searches": ["wiki:夫婦", "file:b3_k12_01.mp4"],
            "scenes": [{"photo": [{"pick": "1-1"}] * 14, "lines": ["夫婦の会話が減った夜。"]}],
        })
    )
    otona_wiki_blocked = any(
        'custom "file:"' in p
        for p in custom.kotoba_problems({
            "style": "otona", "date": "2026-12-25", "stage": "render",
            "searches": ["file:b3_k13_01.mp4", "wiki:喫茶店"],
            "scenes": [{"photo": [{"pick": "1-1"}] + [{"pick": "2-1"}] * 11, "lines": ["ひとりの時間を楽しめる人。"]}],
        })
    )
    ura_wiki_blocked = any(
        '100% custom "file:"' in p
        for p in custom.ura_problems({
            "style": "ura", "date": "2026-12-25", "stage": "render",
            "searches": ["file:b3_k05_01.jpg", "wiki:クレジットカード"],
            "scenes": [{"photo": [{"pick": "1-1"}] * 15 + [{"pick": "2-1"}], "lines": ["リボ払いの裏ルール。"]}],
        })
    )
    okane_zu_callout_blocked = any(
        "programmatic text diagram" in p
        for p in custom.okane_problems({
            "style": "okane", "date": "2026-12-25", "stage": "render",
            "searches": ["file:b2_k07_01.jpg", "file:zu_k07_naiki.jpg"],
            "scenes": [
                {"okane": {"stack": ["冬の車の", "A/Cボタン", "正解はコレ"], "circle": [0.5, 0.5, 0.1, 0.1]},
                 "photo": [{"pick": "1-1"}] * 8, "lines": ["冬の車のA/Cボタンの正解だよ。"]},
                {"okane": {"circle": [0.5, 0.5, 0.1, 0.1]},
                 "photo": [{"pick": "2-1"}] * 8, "lines": ["1つ目は外気導入に切り替えることだから注意してね。"]},
            ],
        })
    )
    ise_story = {"style": "jinja", "title": "伊勢神宮でやってはいけないNG参拝", "scenes": [{"lines": ["伊勢神宮の鳥居をくぐる作法。"]}]}
    headache_story = {"style": "jintai", "title": "頭痛薬が痛む場所を見つける仕組み", "scenes": [{"lines": ["飲んだ鎮痛薬はどこへ行くのか。"]}]}
    kotoba_story = {"style": "kotoba", "title": "母親が手を振る夕暮れ", "scenes": [{"lines": ["実家の路地を出る車。"]}]}
    meta_blocks_all = (
        bool(custom.pick_metadata_problems(kotoba_story, {"title": "File:Kitchenwhitehouse.jpg", "page": "https://commons.wikimedia.org"}, "2-1", 1))
        and bool(custom.pick_metadata_problems(kotoba_story, {"title": "File:I-55 North in Memphis, TN.jpg", "page": "https://commons.wikimedia.org"}, "3-1", 2))
        and bool(custom.pick_metadata_problems(ise_story, {"title": "File:Banana Plantation - Uganda.jpg", "page": "https://commons.wikimedia.org"}, "4-1", 2))
        and bool(custom.pick_metadata_problems(ise_story, {"title": "File:Torii path at Fushimi Inari Shrine, Kyoto.jpg", "page": "https://commons.wikimedia.org"}, "5-1", 3))
        and bool(custom.pick_metadata_problems(ise_story, {"title": "File:Ise_Geku.jpg", "description": "Source: www.i-ise.com", "page": "https://commons.wikimedia.org"}, "6-1", 4))
        and bool(custom.pick_metadata_problems(headache_story, {"title": "File:Paroxetine 20mg tablets.jpg", "page": "https://commons.wikimedia.org"}, "7-1", 2))
    )
    checks.append((
        trial_blocked and kotoba_wiki_blocked and otona_wiki_blocked and ura_wiki_blocked and okane_zu_callout_blocked and meta_blocks_all,
        "custom.py blocks trial=true bypass, enforces AI storyboards on kotoba/otona/ura, blocks okane diagram callouts, and rejects foreign/wrong-shrine/wrong-drug/watermarked picks",
    ))

    # 22/12/2026 14-channel AI 9:16 storyboard 3-tier lock (Tier A 100% + kotoba AivisSpeech, Tier B AI backbone, foreign prop guards)
    k12_missing_aivis = any(
        "aivis:" in p
        for p in custom.ai_fleet_problems({
            "style": "kotoba", "date": "2026-12-26", "stage": "script",
            "scenes": [{"lines": ["妻が高熱で寝込んだ夜。"]}],
        })
    )
    k12_with_aivis_ok = not custom.ai_fleet_problems({
        "style": "kotoba", "date": "2026-12-26", "stage": "script", "speaker": "aivis:まお/おちつき",
        "scenes": [{"lines": ["妻が高熱で寝込んだ夜。"]}],
    })
    k06_low_ai_blocked = any(
        "Tier-B AI-backbone" in p
        for p in custom.ai_fleet_problems({
            "style": "showa_cinema", "date": "2026-12-26", "stage": "render",
            "searches": ["file:stories/media/x/shot_01.jpg", "wiki:ブラウン管"],
            "scenes": [{"photo": [{"pick": "1-1"}] * 4 + [{"pick": "2-1"}] * 10, "lines": ["昭和の茶の間。"]}],
        })
    )
    k06_high_ai_ok = not custom.ai_fleet_problems({
        "style": "showa_cinema", "date": "2026-12-26", "stage": "render",
        "searches": ["file:stories/media/x/shot_01.jpg", "wiki:国鉄"],
        "scenes": [{"photo": [{"pick": "1-1"}] * 10 + [{"pick": "2-1"}] * 4, "lines": ["昭和の茶の間。"]}],
    })
    showa_story = {"style": "showa_cinema", "title": "昭和のブラウン管テレビ", "scenes": [{"lines": ["茶の間のテレビ。"]}]}
    okane_story = {"style": "okane", "title": "冬の電源タップNG3選", "scenes": [{"lines": ["延長コードの発火。"]}]}
    edo_story = {"style": "edo", "title": "江戸の損料屋と風呂敷", "scenes": [{"lines": ["火事と風呂敷。"]}]}
    extra_foreign_blocked = (
        bool(custom.pick_metadata_problems(showa_story, {"title": "File:RCA 630-TS Television.jpg", "page": "https://commons.wikimedia.org"}, "1-1", 1))
        and bool(custom.pick_metadata_problems(showa_story, {"title": "File:CRTslowmotion PetesDragon.jpg", "page": "https://commons.wikimedia.org"}, "2-1", 2))
        and bool(custom.pick_metadata_problems(showa_story, {"title": "File:Antenna-178969.jpg", "description": "Mikkeli, Finland", "page": "https://commons.wikimedia.org"}, "3-1", 3))
        and bool(custom.pick_metadata_problems(showa_story, {"title": "File:A television antenna in Kakinada.JPG", "page": "https://commons.wikimedia.org"}, "4-1", 3))
        and bool(custom.pick_metadata_problems(okane_story, {"title": "File:Soviet shaver power cord.jpg", "page": "https://commons.wikimedia.org"}, "5-1", 1))
        and bool(custom.pick_metadata_problems(okane_story, {"title": "File:2009-365-319 One Power Strip to Rule Them All.jpg", "page": "https://commons.wikimedia.org"}, "6-1", 3))
        and bool(custom.pick_metadata_problems(edo_story, {"title": "File:Furoshiki-wrapped Christmas gift.jpg", "page": "https://commons.wikimedia.org"}, "7-1", 2))
    )
    checks.append((
        k12_missing_aivis and k12_with_aivis_ok and k06_low_ai_blocked and k06_high_ai_ok and extra_foreign_blocked,
        "ai_fleet_problems locks 14-channel 3-tier AI 9:16 ratios, kotoba AivisSpeech まお speaker, and blocks foreign props (RCA/Disney/Finland/India/Soviet/Xmas)",
    ))

    # 24/12/2026 Channel 5 Dark Money Cinema v2.0 (@akamen_money architecture: 2-tier Hook Poster, >=22 panels, Safe-Zone lower-third Gothic)
    ura_v2_missing_hook = any(
        "hook_lead" in p
        for p in custom.ura_problems({
            "style": "ura", "date": "2026-12-28", "stage": "script",
            "scenes": [{"lines": ["現金払いとカード払いの本当の違いを知っているだろうか？"]}],
        })
    )
    ura_v2_low_panels = any(
        "22 distinct" in p
        for p in custom.ura_problems({
            "style": "ura", "date": "2026-12-28", "stage": "render",
            "searches": [f"file:stories/media/x/p_{i}.jpg" for i in range(18)],
            "scenes": [{
                "ura": {"hook_lead": "現金払いとカード払い、この2つの", "hook_box": "本当の違いを\n知っているだろうか？"},
                "photo": [{"pick": f"{i + 1}-1"} for i in range(18)],
                "lines": ["現金払いとカード払いの本当の違いを知っているだろうか？"],
            }],
        })
    )
    ura_v2_lines = [
        {"text": "現金払いとカード払いの本当の違いを知っているだろうか？", "say": "げんきんばらいとカードばらいのほんとうのちがいをしっているだろうか？"},
        {"text": "私たちの財布から消えているのは商品の代金だけではない。", "say": "わたしたちのさいふからきえているのはしょうひんのだいきんだけではない。"},
        {"text": "カードが1回かざされるたび見えない3%が静かに抜かれていく。", "say": "カードがいっかいかざされるたびみえないさんパーセントがしずかにぬかれていく。"},
        {"text": "例えば1万円札が街の店を30回まわっても1万円のままだ。", "say": "たとえばいちまんえんさつがまちのみせをさんじゅっかいまわってもいちまんえんのままだ。"},
        {"text": "だがカード決済で30回まわると約6000円が銀行へ消えていく。", "say": "だがカードけっさいでさんじゅっかいまわるとやくろくせんえんがぎんこうへきえていく。"},
        {"text": "しかも店側は値札にその3%をあらかじめ上乗せするしかない。", "say": "しかもみせがわはねふだにそのさんパーセントをあらかじめうわのせするしかない。"},
        {"text": "結果として現金で払う人まで高い値段を払わされているのだ。", "say": "けっかとしてげんきんではらうひとまでたかいねだんをはらわされているのだ。"},
        {"text": "さらに怖いのはポイント還元の1%で得した錯覚に陥ることだ。", "say": "さらにこわいのはポイントかんげんのいちパーセントでとくしたさっかくにおちいることだ。"},
        {"text": "痛みのない決済は財布のブレーキを壊し支出を2割も増やす。", "say": "いたみのないけっさいはさいふのブレーキをこわしししゅつをにわりもふやす。"},
        {"text": "1%の餌を撒いて20%多く使わせる完璧な集金装置なのだ。", "say": "いちパーセントのえさをまいてにじゅっパーセントおおくつかわせるかんぺきなしゅうきんそうちなのだ。"},
        {"text": "便利さの裏では必ず誰かが通行料を回収する仕組みが動いている。", "say": "べんりさのうらではかならずだれかがつうこうりょうをかいしゅうするしくみがうごいている。"},
        {"text": "街の小さな商店が汗水流して稼いだお金まで自動的に上納されていく。", "say": "まちのちいさなしょうてんがあせみずたらしてかせいだおかねまでじどうてきにじょうのうされていく。"},
        {"text": "たった1枚のプラスチックが世界中の買い物から税金のように富を抜く。", "say": "たったいちまいのプラスチックがせかいじゅうのかいものからぜいきんのようにとみをぬく。"},
        {"text": "しかも一度この便利さに慣れた人間は二度と現金の生活には戻れない。", "say": "しかもいちどこのべんりさになれたにんげんはにどとげんきんのせいかつにはもどれない。"},
        {"text": "大富豪たちが決済インフラの株を絶対に手放さない理由はここにある。", "say": "だいふごうたちがけっさいインフラのかぶをぜったいにてばなさないりゆうはここにある。"},
        {"text": "あなたが毎日かざしているそのカードは誰を太らせるための道具か。", "say": "あなたがまいにちかざしているそのカードはだれをふとらせるためのどうぐか。"},
        {"text": "素人は1%のポイントを追いかけ、プロは3%を抜く側に回るのだ。", "say": "しろうとはいちパーセントのポイントをおいかけ、プロはさんパーセントをぬくがわにまわるのだ。"},
    ]
    ura_v2_valid = not custom.ura_problems({
        "style": "ura", "date": "2026-12-28", "stage": "render", "kicker": "裏マネー学",
        "pace": {"speed": 1.22, "line_pause": 0.05, "scene_pause": 0.12},
        "searches": ["music:file:stories/media/music/kagaku-scifi-tension.mp3", *[f"file:stories/media/x/p_{i}.jpg" for i in range(22)]],
        "music": {"pick": "1-1", "volume": 0.24},
        "scenes": [{
            "ura": {
                "hook_lead": "現金払いとカード払い、この2つの",
                "hook_box": "本当の違いを\n知っているだろうか？",
                "hook_tag": "【見えない3％の罠】",
                "top_lead": "現金払いとカード払い",
                "top_box": "見えない3％の裏ルール",
                "modes": ["red", "normal", "bw_red", *(["gold_box"] * 10)],
            },
            "photo": [{"pick": f"{i + 2}-1"} for i in range(22)],
            "lines": ura_v2_lines,
        }],
    })
    ura_ban_rgba = ura_mod._cached_ura_top_banner("なぜ金持ちの社長は", "1500万円のGクラスに乗るのか？")
    ura_ban_box = ura_ban_rgba.getbbox() or (0, 0, 0, 0)
    test_bg = _PilImg.new("RGB", (1080, 1920), (10, 14, 24))
    spark_bg = ura_mod._apply_gold_particles(test_bg, 1.25)
    hook_frame = ura_mod._paint_ura_hook_poster(
        spark_bg, ("現金払いとカード払い、この2つの",), ("本当の違いを", "知っているだろうか？"), "【見えない3％の罠】", pop_u=1.0
    )
    hook_pop_frame = ura_mod._paint_ura_hook_poster(
        spark_bg, ("現金払いとカード払い、この2つの",), ("本当の違いを", "知っているだろうか？"), "", pop_u=0.04
    )
    sub_frame = ura_mod._paint_ura_subtitle(spark_bg, ("30回決済が回るだけで、", "1万円の富が銀行へ消えていく"), "gold_box", 1.0)
    sub_pop_frame = ura_mod._paint_ura_subtitle(spark_bg, ("客がゼロのたこ焼き屋が、", "5年間も潰れない理由。"), "normal", 0.05)
    ura_v2_accounting_blocked = any(
        "経費として計上" in p or "見たことはないだろうか" in p
        for p in custom.ura_problems({
            "style": "ura", "date": "2026-12-28", "stage": "script",
            "scenes": [{
                "ura": {"hook_lead": "客がゼロの店が、", "hook_box": "なぜ潰れないのか？"},
                "lines": ["謎の店があるのを見たことはないだろうか？", "家賃を経費として計上して利益を圧縮する。"],
            }],
        })
    )
    checks.append((
        tool.SEALS.get("裏マネー学") == {5}
        and ura_v2_missing_hook
        and ura_v2_low_panels
        and ura_v2_accounting_blocked
        and ura_v2_valid
        and spark_bg.tobytes() != test_bg.tobytes()
        and hook_frame.size == (1080, 1920)
        and hook_pop_frame.size == (1080, 1920)
        and hook_frame.tobytes() != spark_bg.tobytes()
        and sub_frame.size == (1080, 1920)
        and sub_pop_frame.size == (1080, 1920)
        and sub_frame.tobytes() != spark_bg.tobytes()
        and ura_ban_box[1] >= 180 and ura_ban_box[2] < 920 and ura_ban_box[3] <= 335,
        "Channel 5 Dark Money Cinema v2.5 locks 0.00s Hook Poster, Persistent 2-Tier Top Banner, >=22 panels, >=490c/>=620m, 裏マネー学 seal, and lower-third Gothic cards",
    ))

    # Channel 12 Open-Book Psychological Story Cinema lock (@shinrinomado format: vertical book hook +24.5% zoom, full-bleed anime cuts, center white Mincho)
    from news import captions as captions_mod
    from types import SimpleNamespace as _SNS
    k12_book_base = {
        "style": "kotoba", "date": "2026-12-31", "stage": "script",
        "title": "「うちはケンカしないから円満」が一番危ない…ある日突然別れを切り出される夫婦に共通する食卓の沈黙",
        "masthead": "ケンカしない夫婦ほど\nある日突然別れる\n本当の理由",
        "kicker": "心理の窓",
        "speaker": "aivis:まお/おちつき",
        "voice": 2.4,
        "pace": {"speed": 1.15, "line_pause": 0.20, "scene_pause": 0.34},
        "searches": [
            "music:file:stories/media/music/kotoba-modern-rhodes.mp3",
            "file:stories/media/assets/kotoba_book_base.jpg",
            "file:stories/media/k12/shot_01.jpg",
        ],
        "music": {"pick": "1-1", "volume": 0.26},
        "scenes": [
            {"lines": [{"text": "ケンカしない夫婦ほど、ある日突然別れる本当の理由。", "say": "ケンカしないふうふほど、あるひとつぜんわかれるほんとうのりゆう。"}]},
            {"lines": [
                {"text": "「うちはケンカしないから円満」と思う人ほど危険です。", "say": "うちはケンカしないからえんまんと、おもうひとほどきけんです。"},
                {"text": "突然別れを切り出される家には、ある共通点があります。", "say": "とつぜんわかれをきりだされるいえには、あるきょうつうてんがあります。"},
            ]},
            {"lines": [
                {"text": "隣のAさん夫婦は、小さなことでよく言い合いをします。", "say": "となりのエーさんふうふは、ちいさなことでよくいいあいをします。"},
                {"text": "「また靴下を裏返しのまま出してる」と妻が怒ります。", "say": "またくつしたをうらがえしのままだしてるとつまがおこります。"},
                {"text": "夫も「今やろうと思ってたよ」と返し、食卓は賑やかです。", "say": "おっともいまやろうとおもってたよとかえし、しょくたくはにぎやかです。"},
                {"text": "文句を言うのは「言えば伝わる」と信じている証拠です。", "say": "もんくをいうのはいえばつたわるとしんじているしょうこです。"},
            ]},
            {"lines": [
                {"text": "一方でBさんの家には、怒鳴り声が一切ありませんでした。", "say": "いっぽうでビーさんのいえには、どなりごえがいっさいありませんでした。"},
                {"text": "夫がスマホを見ながら生返事をしても、妻は黙っています。", "say": "おっとがスマホをみながらなまへんじをしても、つまはだまっています。"},
                {"text": "ただ静かに皿を下げ、台所で小さく息を吐くだけです。", "say": "ただしずかにさらをさげ、だいどころでちいさくいきをはくだけです。"},
            ]},
            {"lines": [
                {"text": "頼んで嫌な顔をされるのがつらくて、一人で片づけます。", "say": "たのんでいやなかおをされるのがつらくて、ひとりでかたづけます。"},
                {"text": "やがて妻は愚痴一つ言わず、穏やかに微笑むようになりました。", "say": "やがてつまはぐちひとついわず、おだやかにほほえむようになりました。"},
                {"text": "夫はそれを「妻が丸くなった」と勘違いします。", "say": "おっとはそれをつまがまるくなったとかんちがいします。"},
            ]},
            {"lines": [
                {"text": "しかし一番危険なサインは、怒りではなく無関心です。", "say": "しかしいちばんきけんなサインは、いかりではなくむかんしんです。"},
                {"text": "「何を言っても無駄」と悟った瞬間、人は黙ります。", "say": "なにをいってもむだとさとったしゅんかん、ひとはだまります。"},
                {"text": "静かなのは仲が良いからではなく、心の引っ越しを終えたからです。", "say": "しずかなのはなかがいいからではなく、こころのひっこしをおえたからです。"},
            ]},
            {"lines": [
                {"text": "相手がまだ文句をぶつけてくるうちは、関係は直せます。", "say": "あいてがまだもんくをぶつけてくるうちは、かんけいはなおせます。"},
                {"text": "本当に怖いのは口論ではなく、テレビの音だけが響く沈黙です。", "say": "ほんとうにこわいのはこうろんではなく、テレビのおとだけがひびくちんもくです。"},
            ]},
        ],
    }
    k12_valid_cap = (
        "ケンカしない夫婦ほど、ある日突然別れる本当の理由\n"
        "怒鳴り声のない食卓ほど、心の中では引っ越しが終わっています。\n"
        "あなたの家の食卓はどちらに近いですか？コメントで教えて👇\n\n"
        "#夫婦 #家族心理 #人間関係 #心理学 #本音\n\n"
        "画像出典: オリジナルイメージ画像（credits.txt）"
    )
    k12_passive_cap = (
        "ケンカしない夫婦ほど、ある日突然別れる本当の理由\n"
        "毎日の会話を大切にしましょう。\n\n"
        "#夫婦 #家族心理 #人間関係 #心理学 #本音\n\n"
        "画像出典: オリジナルイメージ画像（credits.txt）"
    )
    k12_book_gates_ok = (
        stops(story("x", style="2ch", kicker="2chスカッと"), 12, name="2026-12-28-x")
        and not stops(story("x", style="kotoba"), 12, name="2026-12-28-x")
        and not custom.validate(dict(k12_book_base), name="2026-12-31-kenh12-fuufu-chinmoku")
        and not captions_mod.problems(k12_valid_cap)
        and not custom.kotoba_problems(dict(k12_book_base), extra_caption=k12_valid_cap)
        and any("masthead" in p for p in custom.kotoba_problems({**k12_book_base, "masthead": "いい夫婦の物語"}))
        and any("read the exact title printed on the open book" in p for p in custom.kotoba_problems({
            **k12_book_base,
            "scenes": [{"lines": [{"text": "今日は夫婦の話をします。", "say": "きょうはふうふのはなしをします。"}]}, *k12_book_base["scenes"][1:]],
        }))
        and any("animal-fable" in p for p in custom.kotoba_problems({
            **k12_book_base, "title": "ある街のパン屋に白猫のシロがいました",
        }))
        and any("pace.speed" in p for p in custom.kotoba_problems({
            **k12_book_base, "pace": {"speed": 1.04, "line_pause": 0.20, "scene_pause": 0.34},
        }))
        and any("bach-prelude" in p for p in custom.kotoba_problems({
            **k12_book_base, "searches": ["music:file:stories/media/music/bach-prelude-c-warm.mp3"],
        }))
        and any("共有からLINE" in p for p in custom.kotoba_problems({
            **k12_book_base,
            "scenes": [*k12_book_base["scenes"], {"lines": [{"text": "共有からLINEを開いて確認して。", "say": "きょうゆうからラインをひらいてかくにんして。"}]}],
        }))
        and any("caption:" in p for p in custom.kotoba_problems(dict(k12_book_base), extra_caption=k12_passive_cap))
    )
    bk_ph = _SNS(image=kotoba_mod._default_kotoba_book_image(), title="kotoba_book_base.jpg", file="kotoba_book_base.jpg", page="", move="push-in", focus=(0.5, 0.5), depth=False, clip=None, footage=None)
    k12_book_u0 = kotoba_mod._render_photo_at(bk_ph, {}, 0.0, 0.0, 0, "kotoba", book_title=k12_book_base["masthead"])
    k12_book_u1 = kotoba_mod._render_photo_at(bk_ph, {}, 1.0, 3.0, 0, "kotoba", book_title=k12_book_base["masthead"])
    k12_body = _PilImg.new("RGB", (1080, 1920), (24, 28, 36))
    kotoba_mod._draw_book_story_caption(k12_body, "夫がスマホを見ながら生返事をしても、妻は黙っています。", "#ffffff", 0.4, span=3.6)
    clauses_chk = kotoba_mod._split_book_breath_clauses("夫がスマホを見ながら生返事をしても、妻は黙っています。")
    k12_center_clean = (
        k12_book_u0.size == (1080, 1920) and k12_book_u1.size == (1080, 1920)
        and k12_book_u0.tobytes() != k12_book_u1.tobytes()
        and clauses_chk == ("夫がスマホを見ながら", "生返事をしても、", "妻は黙っています。")
        and all(k12_body.getpixel((x, 960)) == (24, 28, 36) for x in range(930, 1080))
        and any(k12_body.getpixel((x, 960)) != (24, 28, 36) for x in range(360, 720, 6))
    )
    checks.append((
        k12_book_gates_ok and k12_center_clean,
        "kotoba locks @shinrinomado Open-Book vertical hook (+24.5% baked page zoom & spoken title sync), pure-white center Mincho breath clauses at cy=960, and 63–69s retention window",
    ))

    # 25/12/2026 Channel 1 Navy-Gold Archival Infographic v2.0 (news/koshitsu.py: Safe-Zone y=182..1438 x=64..918, 4 Cards, <=50-char ceiling, anti-CLT)
    from news import koshitsu as k01_mod
    k01_base_scenes = [
        {
            "era": "鈴木自伝・要旨", "headline": "深夜の皇居と\n異例の総理指名",
            "koshitsu": {"card": "duel", "cold_open": True, "left_pic": 0, "left_role": "43歳", "left_name": "昭和天皇",
                         "right_pic": 1, "right_role": "77歳", "right_name": "鈴木貫太郎", "bg_pic": 2, "speakers": ["right", "left"]},
            "lines": [{"text": "軍人は政治に出ないと決めております。", "voice_role": "B"}, "頼むから承知してもらいたい。"],
        },
        {
            "era": "昭和20年4月", "headline": "77歳の老提督\n突然の皇居召喚",
            "koshitsu": {"card": "profile", "pic": 0, "bg_pic": 1, "dots_total": 7, "dots_active": 7, "dot_label": "最高齢", "role": "枢密院", "name": "鈴木貫太郎"},
            "lines": ["1945年4月、小磯内閣が総辞職した夜でした。"],
        },
        {
            "era": "重臣会議の記録", "headline": "誰も引き受けぬ\n終戦への重責",
            "koshitsu": {"card": "full", "pics": [0, 1], "places": ["旧総理大臣官邸・資料写真", "戦時下の東京・記録映像"]},
            "lines": ["重臣会議でも後任を巡り激しい対立が続きます。"],
        },
        {
            "era": "木戸幸一日記", "headline": "耳が遠いと語り\n二度固辞した",
            "koshitsu": {"card": "duel", "left_pic": 0, "left_role": "内大臣", "left_name": "木戸幸一",
                         "right_pic": 1, "right_role": "77歳", "right_name": "鈴木貫太郎", "bg_pic": 2, "arrow": "就任を要請"},
            "lines": ["鈴木は耳が遠いことを理由に二度も断りました。"],
        },
        {
            "era": "深夜の御文庫", "headline": "前例を破った\nたった一言",
            "koshitsu": {"card": "quote_pause", "pic": 0, "bg_pic": 1, "speaker": "昭和天皇", "accent": "・・・・・・"},
            "lines": [{"text": "「もう他に人はいない。頼むから。」", "quote": True}],
        },
        {
            "era": "異例の言葉の重み", "headline": "沈黙を破られた\n老臣の動揺",
            "koshitsu": {"card": "full", "pics": [0, 1], "places": ["皇居・当時の記録", "枢密院・資料写真"]},
            "lines": ["前例のない直接の頼みに、77歳の鈴木は言葉を失います。"],
        },
        {
            "era": "昭和天皇実録", "headline": "最後に頼った\nもう一人の人物",
            "koshitsu": {"card": "full", "pic": 0, "place": "皇居正門・資料写真", "question": "相談した相手は？"},
            "lines": ["帰宅した鈴木が最後に意見を求めた相手は誰か。"],
        },
        {
            "era": "孝子夫人の証言", "headline": "覚悟を促した\n妻の静かな一言",
            "koshitsu": {"card": "profile", "pic": 0, "bg_pic": 1, "dots_total": 4, "dots_active": 4, "dot_label": "決断", "role": "第42代", "name": "鈴木貫太郎"},
            "lines": ["妻の孝子もまた静かに覚悟を促したといいます。"],
        },
        {
            "era": "昭和20年8月", "headline": "就任から四か月\n聖断への道筋",
            "koshitsu": {"card": "duel", "left_pic": 0, "left_role": "44歳", "left_name": "昭和天皇",
                         "right_pic": 1, "right_role": "首相", "right_name": "鈴木貫太郎", "bg_pic": 2, "arrow": "終戦を決断"},
            "lines": ["就任から四か月後、二人は終戦の聖断を下しました。"],
        },
        {
            "era": "戦後の回想録", "headline": "晩年まで残った\nあの夜の眼差し",
            "koshitsu": {"card": "full", "pic": 0, "place": "終戦期の東京・記録映像"},
            "lines": ["晩年まで鈴木はあの一言の重みを忘れませんでした。"],
        },
    ]
    k01_v2_story = {
        "style": "koshitsu", "date": "2026-12-28", "stage": "script",
        "title": "77歳の鈴木貫太郎が固辞した総理の座と昭和天皇の「頼むから」",
        "kicker": "皇室の物語", "voice": 2.4,
        "pace": {"speed": 1.18, "line_pause": 0.28, "scene_pause": 0.30},
        "searches": ["music:file:stories/media/music/kagaku-scifi-tension.mp3", "wiki:昭和天皇", "wiki:鈴木貫太郎", "wiki:皇居"],
        "music": {"pick": "1-1", "volume": 0.15},
        "scenes": k01_base_scenes,
    }
    k01_valid_cap = (
        "77歳の老提督を動かした昭和天皇の異例の一言\n"
        "1945年4月、誰もが尻込みする局面で鈴木貫太郎が呼ばれます。\n"
        "固辞する老臣に掛けられた前例なき言葉の記録です。\n"
        "皆さんはこの決断をどう受け止めますか？\n\n"
        "#皇室 #天皇 #歴史 #日本 #昭和天皇\n\n"
        "画像出典: 国立国会図書館・Wikimedia Commons（credits.txt）"
    )
    k01_sample_photo = custom.Photo(
        _PilImg.new("RGB", (900, 1200), (88, 92, 102)), "https://commons.wikimedia.org/wiki/File:Test.jpg",
        "Test", "NDL", "PD", "", (0.5, 0.25), "cover", "push-in", False
    )
    k01_sample_beat = custom.Beat(
        "記録", "深夜の皇居で起きた\n異例の総理指名", ("軍人は政治に出ないと決めております。",),
        "photo", era="鈴木自伝・記録要旨", voice_roles=("B",),
    )
    k01_frame_duel = k01_mod._compose_scene_frame(
        0, k01_sample_beat, k01_base_scenes[0]["koshitsu"], [k01_sample_photo, k01_sample_photo, k01_sample_photo],
        0.3, 0.5, 5.0, 0, "軍人は政治に出ないと", 0.5, ("bust", "bust"),
    )
    # Verify Safe-Zone: top y < 172 untouched backdrop, right rail x = 935..1075 untouched backdrop, bottom y > 1465 untouched backdrop
    k01_bg_only = k01_mod._render_archival_backdrop(k01_sample_photo, 0.3, 0.5, 0).convert("RGB")
    k01_safe_ok = (
        all(k01_frame_duel.getpixel((x, 120)) == k01_bg_only.getpixel((x, 120)) for x in range(100, 800, 40))
        and all(k01_frame_duel.getpixel((960, y)) == k01_bg_only.getpixel((960, y)) for y in range(200, 1450, 60))
        and all(k01_frame_duel.getpixel((400, 1520)) == k01_bg_only.getpixel((400, 1520)) for y in range(1))
    )
    # Verify Channel 1 restored classic "magazine" Safe-Zone + unbanned 「quote」 hooks + 0% Sengoku/AI on >= 2026-12-28
    from news import render as render_mod, sources as sources_mod
    render_mod.use_style("magazine")
    render_mod.FX.update({"text": True, "motion": True})
    k01_mag_story = {
        "style": "magazine", "date": "2026-12-28", "stage": "script",
        "title": "「恩は95年経っても忘れない」明治天皇が救ったトルコ軍艦とテヘラン救出機",
        "kicker": "皇室の物語", "voice": 2.4,
        "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.14},
        "fx": {"motion": True, "depth": True, "text": True, "face": True, "enhance": True},
        "searches": ["music:file:stories/media/music/owner-flute-1-long.mp3", "wiki:明治天皇", "wiki:エルトゥールル号遭難事件"],
        "music": {"pick": "1-1", "volume": 0.68},
        "scenes": [
            {
                "era": "1985年・戦火のテヘラン",
                "headline": "48時間後に撃ち落とす\n戦火に取り残された日本人",
                "lines": [
                    {"text": "「48時間後に全ての飛行機を撃ち落とす！」——215名の日本人が取り残された。", "say": "よんじゅうはちじかんごにすべてのひこうきをうちおとす、にひゃくじゅうごめいのにほんじんがとりのこされた。", "quote": True},
                    {"text": "1985年3月、イランの首都テヘランの空港は絶望的なパニックに包まれていた。", "say": "せんきゅうひゃくはちじゅうごねんさんがつ、イランのしゅとテヘランのくうこうはぜつぼうてきなパニックにつつまれていた。"},
                    {"text": "各国が自国民だけを乗せて脱出する中、日本政府の救援機は間に合わなかった。", "say": "かっこくがじこくみんだけをのせてだっしゅつするなか、にほんせいふのきゅうえんきはまにあわなかった。"},
                ],
            },
            {
                "era": "タイムリミット直前",
                "headline": "爆撃まで残りわずか\n滑走路に降りた2機の翼",
                "lines": [
                    {"text": "爆撃開始まで残りわずかとなった夜、滑走路に2機のトルコ航空機が舞い降りる。", "say": "ばくげきかいしまでのこりわずかとなったよる、かっそうろににきのトルコこうくうきがまいおりる。"},
                    {"text": "空港にまだ500人のトルコ人が残っていたにもかかわらず、彼らは日本人を先に搭乗させた。", "say": "くうこうにまだごひゃくにんのトルコじんがのこっていたにもかかわらず、かれらはにほんじんをさきにとうじょうさせた。"},
                    {"text": "一体なぜトルコは、自国民を陸路に回してまで日本人を優先して救ったのか？", "say": "いったいなぜトルコは、じこくみんをりくろにまわしてまでにほんじんをゆうせんしてすくったのか？"},
                ],
            },
            {
                "era": "明治23年（1890年）",
                "headline": "和歌山沖で座礁した軍艦\n嵐の海に投げ出された命",
                "lines": [
                    {"text": "答えは遡ること95年前、和歌山の串本沖で起きた大惨事にあった。", "say": "こたえはさかのぼることきゅうじゅうごねんまえ、わかやまのくしもとおきでおきただいさんじにあった。"},
                    {"text": "台風でトルコの軍艦エルトゥールル号が岩礁に激突し、587名が荒波へ消えたのである。", "say": "たいふうでトルコのぐんかんエルトゥールルごうががんしょうにげきとつし、ごひゃくはちじゅうななめいがあらなみへきえたのである。"},
                    {"text": "貧しい漁村の人々は非常用の食料まで差し出し、自分の肌で遭難者を温め続けた。", "say": "まずしいぎょそんのひとびとはひじょうようのしょくりょうまでさしだし、じぶんのはだでそうなんしゃをあたためつづけた。"},
                ],
            },
            {
                "era": "明治天皇の即断",
                "headline": "ただちに医師団を送れ\n帝国軍艦2隻で本国へ送還",
                "lines": [
                    {"text": "一報を受けた明治天皇は深く心を痛め、側近へこう命じられた。", "say": "いっぽうをうけためいじてんのうはふかくこころをいため、そっきんへこうめいじられた。"},
                    {"text": "「ただちに最高の医師団と医薬品を現地へ送れ！」", "say": "ただちにさいこうのいしだんといやくひんをげんちへおくれ。", "quote": True},
                    {"text": "さらに生存者69名を日本の軍艦2隻に乗せ、丁重にイスタンブールまで送り届けたのだ。", "say": "さらにせいぞんしゃろくじゅうきゅうめいをにほんのぐんかんにせきにのせ、ていちょうにイスタンブールまでおくりとどけたのだ。"},
                ],
            },
            {
                "era": "教科書に刻まれた記憶",
                "headline": "95年間語り継がれた恩義",
                "lines": [
                    {"text": "この日本人の献身はトルコの小学校の教科書に載り、親から子へ95年間語り継がれた。", "say": "このにほんじんのけんしんはトルコのしょうがっこうのきょうかしょにのり、おやからこへきゅうじゅうごねんかんかたりつがれた。"},
                    {"text": "だからこそテヘラン危機の夜、オザル首相は迷わず救援機の派遣を決断したのである。", "say": "だからこそテヘランききのよる、オザルしゅしょうはまよわずきゅうえんきのはけんをけつだんしたのである。"},
                ],
            },
            {
                "era": "時を超えた恩返し",
                "headline": "駐日トルコ大使が語った一言",
                "lines": [
                    {"text": "「エルトゥールル号の恩を、私たちはただお返ししただけです」", "say": "エルトゥールルごうのおんを、わたしたちはただおかえししただけです。"},
                    {"text": "国境も時代も超えたその一言に、215名の日本人と世界中が胸を震わせたのである。", "say": "こっきょうもじだいもこえたそのひとことに、にひゃくじゅうごめいのにほんじんとせかいじゅうがむねをふるわせたのである。"},
                ],
            },
        ],
    }
    mag_rel = sources_mod.Release("題", "2026-12-28", "記録", "", (), kicker="皇室の物語")
    mag_beat = custom.Beat("記録", "和歌山沖で座礁した\nオスマン帝国の軍艦", ("1890年9月、和歌山の海で嵐が吹き荒れました。",), "photo", era="明治23年（1890年）")
    mag_base, mag_layer, mag_parts = render_mod.magazine_layout(mag_beat, mag_rel, True, False)
    mag_canvas = mag_base.convert("RGBA")
    mag_canvas.alpha_composite(mag_layer)
    for _, pic, xy, _ in mag_parts:
        mag_canvas.paste(pic, xy, pic)
    mag_rgb = mag_canvas.convert("RGB")
    render_mod.draw_captions(mag_rgb, "1890年9月、和歌山の海で\n500名を超える命が失われた。", age=2.4, span=2.5)
    # In real Scene.render() during QUOTE_ON=True, both fixed kicker AND 'tag' (era at y=1026..1046) are drawn above draw_quote()
    mag_quote_canvas = mag_base.convert("RGBA")
    for kind, pic, xy, _ in mag_parts:
        if kind in ("fixed", "tag"):
            mag_quote_canvas.paste(pic, xy, pic)
    era_only_rgb = mag_quote_canvas.convert("RGB")
    mag_quote_rgb = era_only_rgb.copy()
    render_mod.draw_quote(mag_quote_rgb, "「95年前の恩を忘れない」——戦火のテヘラン上空へ迷わず飛んだ1機の救出機があった。", age=2.5, hook=True)
    mag_bg_px = mag_base.getpixel((1040, 1890))
    has_caption_crimson = any(
        mag_rgb.getpixel((x, y))[0] > mag_rgb.getpixel((x, y))[1] + 85
        for x in range(110, 880, 4) for y in range(1265, 1435, 4)
    )
    has_quote_crimson = any(
        mag_quote_rgb.getpixel((x, y))[0] > mag_quote_rgb.getpixel((x, y))[1] + 85
        for x in range(90, 890, 4) for y in range(1070, 1435, 4)
    )
    k01_mag_safe_ok = (
        render_mod.MAG_HEIGHT == 1000
        and render_mod.MAG_CAPTION_SIZE == 58
        and has_caption_crimson
        and has_quote_crimson
        # Top y < 180 clear of red kicker seal
        and all(mag_rgb.getpixel((80, y)) == mag_base.getpixel((80, y)) for y in range(20, 178, 24))
        # Red kicker seal sits cleanly inside y = 190..248
        and any(mag_rgb.getpixel((80, y)) != mag_base.getpixel((80, y)) for y in range(195, 242, 8))
        # Era tag band y = 1024..1050 is completely untouched by 4-row draw_quote() (zero overlap!)
        and all(mag_quote_rgb.getpixel((x, y)) == era_only_rgb.getpixel((x, y)) for x in range(60, 500, 16) for y in range(1024, 1052, 4))
        # Right button rail x = 930..1075 untouched below photo divider y = 1015..1900
        and all(mag_rgb.getpixel((x, y)) == mag_bg_px for x in range(930, 1075, 24) for y in range(1020, 1880, 40))
        and all(mag_quote_rgb.getpixel((x, y)) == mag_bg_px for x in range(930, 1075, 24) for y in range(1020, 1880, 40))
        # Bottom TikTok @username/caption zone y = 1480..1910 completely clean white paper
        and all(mag_rgb.getpixel((x, y)) == mag_bg_px for x in range(60, 910, 40) for y in range(1480, 1910, 36))
        and all(mag_quote_rgb.getpixel((x, y)) == mag_bg_px for x in range(60, 910, 40) for y in range(1480, 1910, 36))
    )
    render_mod.use_style("news")

    checks.append((
        not stops(story("x", style="magazine", kicker="皇室の物語"), 1, name="2026-12-28-x")
        and not stops(story("x", style="koshitsu", kicker="皇室の物語"), 1, name="2026-12-28-x")
        and stops(story("x", style="story", kicker="皇室の物語"), 1, name="2026-12-28-x")
        and stops(story("x", style="koshitsu", kicker="皇室の物語"), 6, name="2026-12-28-x")
        and not custom.validate(dict(k01_mag_story), name="2026-12-28-kenh01-ertugrul")
        and not custom.k1_safety_problems(dict(k01_mag_story), extra_text=k01_valid_cap)
        and any("Sengoku" in p for p in custom.k1_safety_problems({**k01_mag_story, "title": "織田信長と本能寺の変"}))
        and any("AI storyboard" in p for p in custom.k1_safety_problems({
            **k01_mag_story, "searches": [*k01_mag_story["searches"], "file:stories/media/x/ai_shot.jpg"],
        }))
        and any("reflection question" in p for p in custom.k1_safety_problems(
            dict(k01_mag_story),
            extra_text="明治天皇の決断\n歴史の記録です。\n#皇室 #天皇 #歴史 #日本",
        ))
        and any("<= 52 chars" in p for p in custom.k1_safety_problems({
            **k01_mag_story,
            "scenes": [{
                **k01_mag_story["scenes"][0],
                "lines": [*k01_mag_story["scenes"][0]["lines"], {"text": "あ" * 56, "say": "あ" * 56}],
            }, *k01_mag_story["scenes"][1:]],
        }))
        and any("monotonous textbook" in p for p in custom.k1_safety_problems({
            **k01_mag_story,
            "scenes": [
                {"era": "1", "headline": "題", "lines": [{"text": "「一」と言いました。", "quote": True}, "二と言いました。"]},
                {"era": "2", "headline": "題", "lines": ["三と言いました。", "四と言いました。"]},
                {"era": "3", "headline": "題", "lines": [{"text": "「五」と言いました。", "quote": True}, "六と言いました。"]},
                {"era": "4", "headline": "題", "lines": [{"text": "「七」と言いました。", "quote": True}]},
            ],
        }))
        and any(">= 3 lines with direct" in p for p in custom.k1_safety_problems({
            **k01_mag_story,
            "scenes": [
                {"era": "1", "headline": "題", "lines": [{"text": "「一つ目の言葉」であった。", "quote": True}, "激しい嵐が吹いた。"]},
                {"era": "2", "headline": "題", "lines": ["すぐに医師を派遣した。", "全員を手厚く看病した。"]},
                {"era": "3", "headline": "題", "lines": [{"text": "これが奇跡の始まりだった。", "quote": True}, "215名が帰還を果たした。"]},
            ],
        }))
        and any(">= 490 spoken chars" in p for p in custom.k1_safety_problems({
            **k01_mag_story,
            "scenes": [
                {"era": "1", "headline": "題", "lines": [{"text": "「短い一文目」であった。", "quote": True}]},
                {"era": "2", "headline": "題", "lines": ["「二文目」であった。"]},
                {"era": "3", "headline": "題", "lines": ["「三文目」であった。"]},
                {"era": "4", "headline": "題", "lines": [{"text": "「四文目」であった。", "quote": True}]},
                {"era": "5", "headline": "題", "lines": ["短い結びであった。"]},
            ],
        }))
        and not custom.validate(dict(k01_v2_story), name="2026-12-28-kenh01-suzuki")
        and not custom.koshitsu_problems(dict(k01_v2_story), extra_caption=k01_valid_cap)
        and any("Sengoku" in p for p in custom.koshitsu_problems({**k01_v2_story, "title": "織田信長と本能寺の変"}))
        and any("AI storyboard" in p for p in custom.koshitsu_problems({
            **k01_v2_story, "searches": [*k01_v2_story["searches"], "file:stories/media/x/ai_shot.jpg"],
        }))
        and any("owner-flute" in p for p in custom.koshitsu_problems({
            **k01_v2_story, "searches": ["music:file:stories/media/music/owner-flute-1-long.mp3"],
        }))
        and any("<= 50 chars" in p for p in custom.koshitsu_problems({
            **k01_v2_story,
            "scenes": [{
                **k01_base_scenes[0],
                "era": "昭和天皇実録・特別記録資料集",
                "headline": "深夜の皇居で起きた異例\n前代未聞の総理大臣指名",
                "koshitsu": {**k01_base_scenes[0]["koshitsu"], "speakers": ["both"], "arrow": "総理大臣就任要請"},
            }, *k01_base_scenes[1:]],
        }))
        and any("0s stale question box" in p for p in custom.koshitsu_problems({
            **k01_v2_story,
            "scenes": [*k01_base_scenes[:6], {**k01_base_scenes[6], "lines": ["誰に相談したのか。", "答えは妻の孝子でした。"]}, *k01_base_scenes[7:]],
        }))
        and any("isolate the climax" in p for p in custom.koshitsu_problems({
            **k01_v2_story,
            "scenes": [*k01_base_scenes[:4], {**k01_base_scenes[4], "lines": ["「頼むから承知してほしい」と強い口調で告げ、奥へ入られました。"]}, *k01_base_scenes[5:]],
        }))
        and any("max hold" in p for p in custom.koshitsu_problems({
            **k01_v2_story,
            "scenes": [*k01_base_scenes[:1], {**k01_base_scenes[1], "lines": ["1945年4月、小磯内閣が総辞職した緊迫の夜でした。", "重臣たちが何時間も議論を重ねましたが、誰もこの難局で総理を引き受けようとはしませんでした。"]}, *k01_base_scenes[2:]],
        }))
        and k01_mod.split_koshitsu_sub_chunks("それでは、前と話が違うではないか。") == ["それでは、前と話が違うではないか。"]
        and k01_safe_ok
        and k01_mag_safe_ok,
        "Channel 1 restores classic magazine Safe-Zone (y=190..1464, x<=912) + unbanned 「quote」 hooks while keeping koshitsu v2.0 engine & 0% Sengoku/AI gates green",
    ))

    # 26/12/2026 Channel 2 ('kagaku' v3.0) 4-Pillar Viral Overhaul: Safe-Zone cx=486 (x<920, y=188..1452),
    # >=490 chars & >=620 moras 1-min lock, anti-PSA pamphlet endings, real NASA video gate, and Python telemetry/spectrum HUD.
    k02_v3_scenes = [
        {
            "label": "異常すぎる月", "value": "異常すぎる天体「月」", "headline": "夜空の月には天文学者も驚く数字が並ぶ",
            "lines": [
                {"text": "偶然で片付けるにはあまりに不自然すぎる天体、「月」の異常な謎3選。", "say": "ぐうぜんでかたづけるにはあまりにふしぜんすぎるてんたい、つきのいじょうななぞさんせん。", "quote": True},
                {"text": "実は地球の隣にある月ほど、太陽系の常識から外れた衛星は他にありません。", "say": "じつはちきゅうのとなりにあるつきほど、たいようけいのじょうしきからはずれたえいせいはほかにありません。"},
            ],
        },
        {
            "label": "第1の謎", "value": "第1の謎 400倍の一致", "headline": "太陽との大きさと距離が寸分違わず一致", "cut": "hard",
            "kagaku": {"tag": "太陽直径＝月の約400倍 // 太陽距離＝月の約400倍"},
            "lines": [
                {"text": "1つ目は、完璧すぎる見かけのサイズです。", "say": "ひとつめは、かんぺきすぎるみかけのサイズです。"},
                {"text": "太陽の直径は月の約400倍ですが、地球からの距離もぴったり約400倍離れています。", "say": "たいようのちょっけいはつきのやくよんひゃくばいですが、ちきゅうからのきょりもぴったりやくよんひゃくばいはなれています。"},
                {"text": "だから空の上で寸分違わず重なり、太陽系で地球だけに完璧な皆既日食が起きます。", "say": "だからそらのうえですんぶんたがわずかさなり、たいようけいでちきゅうだけにかんぺきなかいきにっしょくがおきます。"},
            ],
        },
        {
            "label": "第2の謎", "value": "第2の謎 規格外の大きさ", "headline": "母惑星の直径の4分の1という巨大衛星", "cut": "zoom",
            "lines": [
                {"text": "2つ目は、地球に対して異常に大きすぎることです。", "say": "ふたつめは、ちきゅうにたいしていじょうにおおきすぎることです。"},
                {"text": "木星や土星の衛星は惑星のわずか数十分の1なのに、月は地球の4分の1もあります。", "say": "もくせいやどせいのえいせいはわくせいのわずかすうじゅうぶんのいちなのに、つきはちきゅうのよんぶんのいちもあります。"},
                {"text": "この巨大な引力が地軸を23.4度に安定させ、穏やかな四季を生み出しました。", "say": "このきょだいないんりょくがちじくをにじゅうさんてんよんどにあんていさせ、おだやかなしきをうみだしました。"},
            ],
        },
        {
            "label": "第3の謎", "value": "第3の謎 鳴り響く月", "headline": "アポロ12号の衝突実験で3時間以上も振動", "cut": "flash",
            "kagaku": {"mode": "spectrum", "freq": "APOLLO 12 // SEISMIC WAVE"},
            "lines": [
                {"text": "そして3つ目が、アポロ計画で記録された不可解な振動データです。", "say": "そしてみっつめが、アポロけいかくできろくされたふかかいなしんどうデータです。"},
                {"text": "1969年、NASAがアポロ12号の着陸船を月面に衝突させ地震計で測りました。", "say": "せんきゅうひゃくろくじゅうきゅうねん、ナサがアポロじゅうにごうのちゃくりくせんをげつめんにしょうとつさせじしんけいではかりました。"},
                {"text": "すると月は金属の鐘のように、なんと3時間以上も鳴り響き続けたのです。", "say": "するとつきはきんぞくのかねのように、なんとさんじかんいじょうもなりひびきつづけたのです。"},
            ],
        },
        {
            "label": "科学の解明", "value": "0.1秒後", "headline": "水分のない乾燥した岩石構造と巨大衝突説", "cut": "hard",
            "lines": [
                {"text": "月の内部には水分がほぼ存在せず、振動が減衰しにくい構造だと説明されています。", "say": "つきのないぶにはすいぶんがほぼそんざいせず、しんどうがげんすいしにくいこうぞうだとせつめいされています。"},
                {"text": "45億年前に火星サイズの天体が地球へ激突し、その破片から月が生まれました。", "say": "よんじゅうごおくねんまえにかせいサイズのてんたいがちきゅうへげきとつし、そのはへんからつきがうまれました。"},
            ],
        },
        {
            "label": "永遠の片面", "value": "永遠に見えない裏側", "headline": "自転と公転が27.3日で完全同期する奇跡", "cut": "dip",
            "lines": [
                {"text": "しかも自転と公転が27.3日で完全一致し、地球には永遠に表側しか見せません。", "say": "しかもじてんとこうてんがにじゅうななてんさんにちでかんぜんいっちし、ちきゅうにはえいえんにおもてがわしかみせません。"},
                {"text": "もし月がなければ地球の1日は6時間になり、猛烈な暴風で人類は誕生できません。", "say": "もしつきがなければちきゅうのいちにちはろくじかんになり、もうれつなぼうふうでじんるいはたんじょうできません。"},
                {"text": "これほど完璧に揃った月の条件は、本当にただの偶然だと思いますか？", "say": "これほどかんぺきにそろったつきのじょうけんは、ほんとうにただのぐうぜんだとおもいますか？"},
            ],
        },
    ]
    k02_v3_story = {
        "stage": "script", "issue": 922, "date": "2026-12-28",
        "title": "偶然で片付けるには異常すぎる天体「月」…NASAの観測データが残した3つの未解明ミステリー",
        "source": "NASA アポロ計画月震観測データ",
        "style": "kagaku", "kicker": "宇宙の未解明ミステリー",
        "keywords": ["400倍", "4分の1", "3時間"],
        "pace": {"speed": 1.25, "line_pause": 0.04, "scene_pause": 0.10}, "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "face": True, "enhance": True},
        "searches": [
            "music:file:stories/media/music/kagaku-scifi-tension.mp3",
            "video:nasa:Moon LRO", "video:nasa:solar eclipse", "nasa:Apollo 12",
            *[f"file:stories/media/k2/shot_{i:02d}.mp4" for i in range(1, 14)],
        ],
        "music": {"pick": "1-1", "volume": 0.28},
        "scenes": k02_v3_scenes,
    }
    render_mod.use_style("kagaku")
    render_mod.FX = {"text": True, "enhance": True}
    render_mod.use_keywords(("400倍", "5秒"))
    k02_tag_im = render_mod.uchu_tag("宇宙の未解明ミステリー")
    k02_hud_im, k02_hud_xy = render_mod.uchu_label("② 土星のオーロラ電波｜探査機カッシーニが記録した悲鳴のような怪音")
    k02_short_im, k02_short_xy = render_mod.uchu_label("0.1秒後｜ドライバーが外れドームが完全に閉じた運命の瞬間")
    k02_plate, _, _, _, k02_bh = render_mod._kagaku_caption_layers("kagaku", ("400倍",), "美しい氷のリングの\n見た目とは裏腹に、")
    k02_pbox = k02_plate.getbbox() or (0, 0, 0, 0)
    k02_top_y = min(1452 - k02_bh, render_mod.KAGAKU_CAPTION_Y - (k02_bh + 16) // 2)
    k02_hook_probe = _PilImg.new("RGB", (1080, 1920), "#000000")
    render_mod.draw_quote(k02_hook_probe, "日曜の午後、あなたが東京の公園にいる瞬間、地球の空気が5秒だけ消えたら？", 2.5, hook=True)
    k02_hbox = k02_hook_probe.getbbox() or (0, 0, 0, 0)
    k02_hud_probe = render_mod.draw_kagaku_hud(
        _PilImg.new("RGB", (1080, 1920), "#03060e"),
        {"mode": "spectrum", "timer": [0.0, 5.0], "prefix": "空気が消えて", "badge": "×1/8 スロー", "callout": "気圧 0 hPa", "xy": [0.74, 0.52]},
        1.2, 4.0, 2.4,
    )
    k02_chunks_clean = render_mod.caption_chunks("美しい氷のリングの見た目とは裏腹に、両極からは不気味にうねる電波が噴き出しています。")
    k02_safe_ok = (
        180 <= 188 and (36 + k02_tag_im.width) < 920
        and k02_hud_xy[1] >= 180 and (k02_hud_xy[0] + k02_hud_im.width) < 920
        and k02_short_xy[1] >= 180 and (k02_short_xy[0] + k02_short_im.width) < 920
        and k02_pbox[2] < 920 and (k02_top_y + k02_pbox[3]) < 1480
        and k02_hbox[2] < 920 and k02_hbox[3] < 1480
        and k02_hud_probe.size == (1080, 1920)
        and any("見た目とは裏腹に、" in c.replace("\n", "") for c in k02_chunks_clean)
    )
    # Render-stage fake-video loophole check: 16 AI .mp4 shots with 0 real NASA video: picks must be rejected in v3
    k02_fake_vid_scenes = [
        {**sc, "photo": [{"pick": f"{5 + (i * 2 + j) % 12}-1", "move": "push-in"} for j in range(3 if i < 4 else 2)]}
        for i, sc in enumerate(k02_v3_scenes)
    ]
    k02_real_vid_scenes = [
        {**sc, "photo": (
            [{"pick": "2-1"}, {"pick": "5-1", "move": "push-in"}, {"pick": "6-1", "move": "push-in"}] if i == 0
            else [{"pick": "3-1"}, {"pick": "7-1", "move": "push-in"}, {"pick": "8-1", "move": "push-in"}] if i == 1
            else [{"pick": "4-1", "move": "push-in"}, {"pick": "9-1", "move": "push-in"}, {"pick": "10-1", "move": "push-in"}] if i == 2
            else [{"pick": "11-1", "move": "push-in"}, {"pick": "12-1", "move": "push-in"}, {"pick": "17-1", "move": "push-in"}] if i == 3
            else [{"pick": f"{13 + (i - 4) * 2}-1", "move": "push-in"}, {"pick": f"{14 + (i - 4) * 2}-1", "move": "push-in"}]
        )}
        for i, sc in enumerate(k02_v3_scenes)
    ]
    checks.append((
        all(tool.SEALS.get(s) == {2} for s in ("宇宙と地球の科学", "もしもの科学検証", "宇宙の未解明ミステリー", "NASA観測ファイル", "禁断の科学実験"))
        and not custom.validate(dict(k02_v3_story), name="2026-12-28-kenh02-moon-anomalies")
        and any("civil-defense pamphlet" in p for p in custom.kagaku_problems({
            **k02_v3_story,
            "scenes": [*k02_v3_scenes[:-1], {**k02_v3_scenes[-1], "lines": [*k02_v3_scenes[-1]["lines"][:-1], {"text": "携帯トイレを今すぐ自宅で点検してください。", "say": "けいたいトイレをいますぐじたくでてんけんしてください。"}]}],
        }))
        and any("kana typo" in p for p in custom.kagaku_problems({
            **k02_v3_story,
            "scenes": [*k02_v3_scenes[:2], {**k02_v3_scenes[2], "lines": [{"text": "わずか8分後に到達します。", "say": "わすかはっぷんごにとうたつします。"}, *k02_v3_scenes[2]["lines"][1:]]}, *k02_v3_scenes[3:]],
        }))
        and any(">= 490 spoken chars" in p for p in custom.kagaku_problems({
            **k02_v3_story,
            "scenes": [{**sc, "lines": [sc["lines"][0]]} for sc in k02_v3_scenes],
        }))
        and any("white-background SVG/PNG" in p for p in custom.kagaku_problems({
            **k02_v3_story, "searches": [*k02_v3_story["searches"], "wiki:File:Lunar_orbit_diagram.svg"],
        }))
        and any("forbids 0-real-footage" in p for p in custom.kagaku_problems({
            **k02_v3_story, "stage": "render", "scenes": k02_fake_vid_scenes,
        }))
        and not custom.kagaku_problems({
            **k02_v3_story, "stage": "render", "scenes": k02_real_vid_scenes,
        })
        and k02_safe_ok,
        "Channel 2 kagaku v3.0 locks 4-pillar seals, >=490c/>=620m 1-min floor, anti-PSA ending, real NASA video gate, comma-first chunks, and cx=486 Safe-Zone",
    ))

    # 26/12/2026 Batch 1 — Channel 3 ('jintai' v3.0) & Channel 4 ('yasei' v3.0) Viral + Safe-Zone + Anti-Leak Gates
    import kiroku_zu as kz_mod
    from news import yasei as yasei_mod
    k03_v3_scenes = [
        {
            "label": "墜落睡眠の罠", "value": "3分で寝落ちする罠", "headline": "昼寝しても夜すぐ眠れるのは健康の証ではない",
            "lines": [
                {"text": "昼間にたっぷり寝たのに夜も3分で眠れる人は、寝つきが良いのではなく「脳の強制終了」です。", "say": "ひるまにたっぷりねたのに、よるもさんぷんでねむれるひとは、ねつきがよいのではなくのうのきょうせいしゅうりょうです。", "quote": True},
                {"text": "実は健康な脳なら、布団に入ってから眠りにつくまで10分から20分ほどかかります。", "say": "じつはけんこうなのうなら、ふとんにはいってからねむりにつくまでじゅっぷんからにじゅっぷんほどかかります。"},
            ],
        },
        {
            "label": "脳のシャットダウン", "value": "睡眠ではなく「気絶」", "headline": "限界を超えた脳がブレーカーを落としている状態",
            "jintai": {"circle": [0.52, 0.36, 0.18, 0.13], "tag": "入眠潜時 3分未満 // 脳の強制シャットダウン"},
            "lines": [
                {"text": "枕に頭をつけた瞬間に意識が落ちる現象は、睡眠医療の現場で「墜落睡眠」と呼ばれます。", "say": "まくらにあたまをつけたしゅんかんにいしきがおちるげんしょうは、すいみんいりょうのげんばでついらくすいみんとよばれます。"},
                {"text": "心地よく眠っているのではなく、限界を迎えた脳がブレーカーを落として気絶している状態です。", "say": "ここちよくねむっているのではなく、げんかいをむかえたのうがブレーカーをおとしてきぜつしているじょうたいです。"},
            ],
        },
        {
            "label": "衝撃の男女差", "value": "女性20% vs 男性5%", "headline": "実は女性の5人に1人が隠れ過眠体質を抱えている",
            "lines": [
                {"text": "しかもこの体質には、驚くほど大きな「男女差」があることが分かっています。", "say": "しかもこのたいしつには、おどろくほどおおきなだんじょさがあることがわかっています。"},
                {"text": "昼に3時間寝ても夜8時間眠れる割合は、男性の5%に対して女性は約20%にのぼります。", "say": "ひるにさんじかんねてもよるはちじかんねむれるわりあいは、だんせいのごパーセントにたいしてじょせいはやくにじゅっパーセントにのぼります。"},
                {"text": "実に女性の5人に1人が、慢性的な脳のオーバーヒートを抱えたまま生活しているのです。", "say": "じつにじょせいのごにんにひとりが、まんせいてきなのうのオーバーヒートをかかえたまませいかつしているのです。"},
            ],
        },
        {
            "label": "なぜ女性に多いか", "value": "なぜ女性に4倍多い？", "headline": "ホルモン変動で深いノンレム睡眠が分断されやすい",
            "lines": [
                {"text": "理由は、女性ホルモンの激しい変動が脳の体温調節を狂わせ、深い睡眠を細かく分断するからです。", "say": "りゆうは、じょせいホルモンのはげしいへんどうがのうのたいおんちょうせつをくるわせ、ふかいすいみんをこまかくぶんだんするからです。"},
                {"text": "その結果、何時間寝ても脳のゴミ掃除が終わらず、日中も強い眠気を引きずってしまいます。", "say": "そのけっか、なんじかんねてものうのゴミそうじがおわらず、にっちゅうもつよいねむけをひきずってしまいます。"},
            ],
        },
        {
            "label": "危険サイン3つ", "value": "危険サイン 3選", "headline": "休日の寝だめと電車での即寝落ちは赤信号",
            "lines": [
                {"text": "特に危険なサインは3つあります。", "say": "とくにきけんなサインはみっつあります。"},
                {"text": "第3位は、休日に平日より3時間以上長く寝てしまうこと。", "say": "だいさんいは、きゅうじつにへいじつよりさんじかんいじょうながくねてしまうこと。"},
                {"text": "第2位は、電車に座った途端に数分で意識が飛ぶこと。", "say": "だいにいは、でんしゃにすわったとたんにすうふんでいしきがとぶこと。"},
                {"text": "そして第1位が、布団に入って3分以内に即寝落ちすることです。", "say": "そしてだいいちいが、ふとんにはいってさんぷんいないにそくねおちすることです。"},
            ],
        },
        {
            "label": "セルフチェック", "value": "今夜できる3分チェック", "headline": "寝つきの早さを自慢する人ほど睡眠負債が深刻",
            "lines": [
                {"text": "「自分はどこでも3秒で寝られる」と自慢している人ほど、実は脳が悲鳴を上げています。", "say": "じぶんはどこでもさんびょうでねられるとじまんしているひとほど、じつはのうがひめいをあげています。"},
                {"text": "しかも生まれつきのロングスリーパー体質の場合、無理な早起きは逆効果になります。", "say": "しかもうまれつきのロングスリーパーたいしつのばあい、むりなはやおきはぎゃくこうかになります。"},
                {"text": "あなた自身や大切なパートナーは、布団に入ってから何分で眠りについていますか？", "say": "あなたじしんやたいせつなパートナーは、ふとんにはいってからなんぷんでねむりについていますか？"},
            ],
        },
    ]
    k03_v3_story = {
        "stage": "script", "issue": 931, "date": "2026-12-28",
        "title": "昼間に3時間寝ても夜すぐ眠れる女性は要注意…脳が限界で落ちる「墜落睡眠」の正体",
        "source": "日本睡眠学会データ", "style": "jintai", "kicker": "睡眠と男女の科学",
        "pace": {"speed": 1.25, "line_pause": 0.04, "scene_pause": 0.10}, "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/kagaku-scifi-tension.mp3", "video:wiki:Electroencephalography"],
        "music": {"pick": "1-1", "volume": 0.24},
        "scenes": k03_v3_scenes,
    }
    render_mod.use_style("jintai")
    render_mod.FX = {"text": True, "enhance": True}
    render_mod.use_keywords(("墜落睡眠", "女性20%"))
    k03_tag_im = render_mod.uchu_tag("睡眠と男女の科学")
    k03_hud_im, k03_hud_xy = render_mod.uchu_label("女性20% vs 男性5%｜実は女性の5人に1人が隠れ過眠体質を抱えている")
    k03_zu_im = kz_mod.jintai_zu({
        "kind": "jintai", "heading": "「墜落睡眠」体質の男女差",
        "rows": [{"label": "男性割合", "value": "約5％", "share": 0.18}, {"label": "女性割合", "value": "約20％", "share": 0.80, "accent": True}],
    })(1.5).convert("RGB")
    k03_zu_right_clean = (
        all(max(k03_zu_im.getpixel((x, y))) < 32 for x in range(910, 1075, 16) for y in range(420, 1280, 40))
        and any(max(k03_zu_im.getpixel((x, y))) > 140 for x in range(60, 880, 32) for y in range(440, 960, 24))
    )
    k03_meta_blocks = (
        bool(custom.pick_metadata_problems(k03_v3_story, {"title": "File:Wellcome_collection_brain.jpg", "page": "https://commons.wikimedia.org"}, "2-1", 1))
        and bool(custom.pick_metadata_problems(k03_v3_story, {"title": "File:Cat_sleeping_brain.jpg", "page": "https://commons.wikimedia.org"}, "2-1", 2))
        and bool(custom.pick_metadata_problems(k03_v3_story, {"title": "File:Mola_mola2.jpg", "description": "OpenCage.info", "page": "https://commons.wikimedia.org"}, "2-1", 2))
    )
    checks.append((
        all(tool.SEALS.get(s) == {3} for s in ("人体の衝撃科学", "脳と睡眠の謎", "体の不思議チェック", "睡眠と男女の科学"))
        and not stops(story("x", style="jintai", kicker="睡眠と男女の科学"), 3, name="2026-12-28-x")
        and stops(story("x", style="jintai", kicker="睡眠と男女の科学"), 2, name="2026-12-28-x")
        and not custom.validate(dict(k03_v3_story), name="2026-12-28-kenh03-tsuiraku-suimin")
        and any("soft preamble" in p for p in custom.jintai_problems({
            **k03_v3_story,
            "scenes": [{**k03_v3_scenes[0], "lines": [{"text": "夜中に目が覚めたことはありませんか？", "quote": True}, *k03_v3_scenes[0]["lines"][1:]]}, *k03_v3_scenes[1:]],
        }))
        and any("poetic AI essay" in p for p in custom.jintai_problems({
            **k03_v3_story,
            "scenes": [*k03_v3_scenes[:-1], {**k03_v3_scenes[-1], "lines": [*k03_v3_scenes[-1]["lines"][:-1], {"text": "それは太古の祖先の記憶なのです。", "say": "それはたいこのそせんのきおくなのです。"}]}],
        }))
        and (36 + k03_tag_im.width) < 920
        and k03_hud_xy[1] >= 180 and (k03_hud_xy[0] + k03_hud_im.width) < 920
        and k03_zu_right_clean
        and k03_meta_blocks,
        "Channel 3 jintai v3.0 locks 睡眠と男女の科学 seal, >=490c/>=620m floor, anti-soft-hook/anti-poetic gates, Wellcome/animal/OpenCage blocks, and cx=486 + jintai_zu Safe-Zone",
    ))

    k04_v3_scenes = [
        {
            "label": "深海の黒いカーテン",
            "lines": [
                {"text": "水深3000mを漂うこのクラゲ、全長10メートルと3階建て並みにデカいくせに、", "say": "すいしんさんぜんメートルをただようこのクラゲ、ぜんちょうじゅうメートルとさんかいだてなみにデカいくせに、"},
                {"text": "実は科学者が120年間探しても約100回しか出会えてない幻の深海モンスターなんです。", "say": "じつはかがくしゃがひゃくにじゅうねんかんさがしてもやくひゃっかいしかであえてないまぼろしのしんかいモンスターなんです。"},
                {"text": "見た目完全にラスボスの黒いマントやん！", "say": "みためかんぜんにラスボスのくろいマントやん！", "yellow": True},
            ],
        },
        {
            "label": "規格外のサイズ",
            "lines": [
                {"text": "名前は「スティギオメデューサ・ギガンテア」、直訳すると冥界の巨大メデューサです。", "say": "なまえはスティギオメデューサ・ギガンテア、ちょくやくするとめいかいのきょだいメデューサです。"},
                {"text": "傘の直径だけで1メートルを超え、そこから4本の太い腕が10メートルも伸びています。", "say": "かさのちょっけいだけでいちメートルをこえ、そこからよんほんのふというでがじゅうメートルものびています。"},
                {"text": "もはやクラゲやなくて3階建ての洗濯物やろ！", "say": "もはやクラゲやなくてさんかいだてのせんたくものやろ！", "yellow": True},
            ],
        },
        {
            "label": "毒針ゼロの捕食",
            "lines": [
                {"text": "しかも普通のクラゲと違って、コイツの腕にはチクッと刺す「毒針」が1本もありません。", "say": "しかもふつうのクラゲとちがって、コイツのうでにはチクッとさすどくばりがいっぽんもありません。"},
                {"text": "その代わり、ベタベタに粘着する巨大なリボンで、通りかかった魚を布団みたいに包み込みます。", "say": "そのかわり、ベタベタにねんちゃくするきょだいなリボンで、とおりかかったさかなをふとんみたいにつつみこみます。"},
                {"text": "毒で戦わずハグで窒息させるタイプ一番怖いわ！", "say": "どくでたたかわずハグでちっそくさせるタイプいちばんこわいわ！", "yellow": True},
            ],
        },
        {
            "label": "謎の相棒ウオ",
            "lines": [
                {"text": "あとさらに謎なんが、この巨大カーテンのすぐ横をずっと一緒に泳いでる小魚がおることです。", "say": "あとさらになぞなんが、このきょだいカーテンのすぐよこをずっといっしょにおよいでるこざかながおることです。"},
                {"text": "何もない深海で天敵から隠れるため、この巨大クラゲを「動くタワマン」代わりに使っています。", "say": "なにもないしんかいでてんてきからかくれるため、このきょだいクラゲをうごくタワマンがわりにつかっています。"},
                {"text": "家賃タダでボディーガード付きとか待遇良すぎやろ！", "say": "やちんタダでボディーガードつきとかたいぐうよすぎやろ！", "yellow": True},
            ],
        },
        {
            "label": "300気圧を生き抜く",
            "lines": [
                {"text": "さらに水深3000mは、指先に軽自動車が乗る「300気圧」の世界なんですが、", "say": "さらにすいしんさんぜんメートルは、ゆびさきにけいじどうしゃがのるさんびゃっきあつのせかいなんですが、"},
                {"text": "骨ゼロで体の95%が水やから、逆にどれだけ押されても潰れへんのです。", "say": "ほねゼロでからだのきゅうじゅうごパーセントがみずやから、ぎゃくにどれだけおされてもつぶれへんのです。"},
                {"text": "ほぼ水だけで深海制覇するとか物理バグっとるやろ！", "say": "ほぼみずだけでしんかいせいはするとかぶつりバグっとるやろ！", "yellow": True},
            ],
        },
        {
            "label": "口から出産",
            "lines": [
                {"text": "そして一番ヤバいのが増え方で、なんと卵を産まずにお母さんの体の中で子どもを育てます。", "say": "そしていちばんヤバいのがふえかたで、なんとたまごをうまずにおかあさんのからだのなかでこどもをそだてます。"},
                {"text": "一人前に育った赤ちゃんクラゲが、最後はお母さんの「口」からポンポン飛び出してくるんです。", "say": "いちにんまえにそだったあかちゃんクラゲが、さいごはおかあさんのくちからポンポンとびだしてくるんです。"},
                {"text": "クラゲのくせに出産システムまで謎すぎて情報量が渋滞しとるやろな！", "say": "クラゲのくせにしゅっさんシステムまでなぞすぎてじょうほうりょうがじゅうたいしとるやろな！", "yellow": True},
            ],
        },
    ]
    k04_v3_story = {
        "stage": "script", "issue": 941, "date": "2026-12-28",
        "title": "水深3000mを漂う全長10mの黒いカーテン…冥界の巨大クラゲの裏生態",
        "source": "MBARI・NOAA 深海ROV記録", "style": "yasei", "kicker": "深海モンスター図鑑",
        "pace": {"speed": 1.25, "line_pause": 0.04, "scene_pause": 0.08}, "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/fluffing-a-duck.mp3", *[f"video:noaa:jellyfish_{i}" for i in range(1, 10)]],
        "music": {"pick": "1-1", "volume": 0.20},
        "scenes": k04_v3_scenes,
    }
    k04_top_box = yasei_mod._paint_yasei_texts(
        _PilImg.new("RGB", (1080, 1920), "#000000"), "マンボウは体重2トンと車並みにデカいくせに", "", yellow_age=1.0
    ).getbbox() or (0, 0, 0, 0)
    k04_yel_peak = yasei_mod._paint_yasei_texts(
        _PilImg.new("RGB", (1080, 1920), "#000000"), "", "脳みそはクルミサイズしかないのでアシカに食われても気づかへん！", yellow_age=0.075
    ).getbbox() or (0, 0, 0, 0)
    render_mod.use_style("news")
    checks.append((
        all(tool.SEALS.get(s) == {4} for s in ("野生と深海の謎", "生き物の衝撃科学", "深海モンスター図鑑"))
        and stops(story("x", style="yasei"), 4, name="2026-12-28-x")
        and not stops(story("x", style="yasei", kicker="深海モンスター図鑑"), 4, name="2026-12-28-x")
        and not custom.validate(dict(k04_v3_story), name="2026-12-28-kenh04-meikai-kurage")
        and any("flat encyclopedic noun hooks" in p for p in custom.yasei_problems({
            **k04_v3_story,
            "scenes": [{**k04_v3_scenes[0], "lines": [{"text": "深海に暮らしているとても珍しいクラゲの生態を説明します。", "say": "しんかいにくらしているとてもめずらしいクラゲのせいたいをせつめいします。"}, *k04_v3_scenes[0]["lines"][1:]]}, *k04_v3_scenes[1:]],
        }))
        and any("2 consecutive yellow" in p for p in custom.yasei_problems({
            **k04_v3_story,
            "scenes": [{**k04_v3_scenes[0], "lines": [*k04_v3_scenes[0]["lines"], {"text": "設定盛りすぎやろ！", "say": "せっていもりすぎやろ！", "yellow": True}]}, *k04_v3_scenes[1:]],
        }))
        and any(">= 8 real" in p for p in custom.yasei_problems({
            **k04_v3_story, "stage": "render",
            "searches": ["music:file:stories/media/music/fluffing-a-duck.mp3", *[f"file:stories/media/fake/shot_{i}.mp4" for i in range(14)]],
            "scenes": [{**sc, "photo": [{"pick": f"{2 + i * 2 + j}-1"} for j in range(2 if i < 4 else 3)]} for i, sc in enumerate(k04_v3_scenes)],
        }))
        and k04_top_box[1] >= 180 and k04_top_box[2] < 920 and k04_top_box[3] < yasei_mod.WIN_TOP
        and k04_yel_peak[1] > yasei_mod.WIN_BOT and k04_yel_peak[2] < 920 and k04_yel_peak[3] < 1480,
        "Channel 4 yasei v3.0 locks 深海モンスター図鑑 seal, contrastive 0.0s hook, >=490c/>=620m, >=8 real video: gate, and cx=486/y=1364 Safe-Zone",
    ))

    # 26/12/2026 Batch 2 — Channel 6 ('showa_cinema' v3.0), Channel 7 ('okane' v3.0), Channel 8 ('edo' v3.0) Viral + Safe-Zone Gates
    from news import okane as okane_mod, render as render_mod
    k06_v3_scenes = [
        {
            "label": "土曜の魔法の言葉", "era": "昭和50年代", "headline": "午前中で学校が終わる特別な土曜日",
            "lines": [
                {"text": "昭和の子どもたちが1週間で一番ワクワクした魔法の言葉、「半ドン」を覚えていますか？", "say": "しょうわのこどもたちがいっしゅうかんでいちばんワクワクしたまほうのことば、はんドンをおぼえていますか？"},
                {"text": "今じゃ考えられないことですが、昭和の小学校は土曜日も当たり前のように授業がありました。", "say": "いまじゃかんがえられないことですが、しょうわのしょうがっこうはどようびもあたりまえのようにじゅぎょうがありました。"},
            ],
        },
        {
            "label": "4時間目のチャイム", "era": "土曜の正午", "headline": "給食なしで一斉に校門を飛び出す開放感",
            "lines": [
                {"text": "ただし土曜日は給食がなく、4時間目のチャイムが鳴った瞬間にすべてが終わります。", "say": "ただしどようびはきゅうしょくがなく、よじかんめのチャイムがなったしゅんかんにすべてがおわります。"},
                {"text": "日曜の丸1日休みよりも、なぜか土曜の昼12時に校門を飛び出す瞬間が一番嬉しかったのです。", "say": "にちようのまるいちにちやすみよりも、なぜかどようのひるじゅうにじにこうもんをとびだすしゅんかんがいちばんうれしかったのです。"},
                {"text": "ランドセルを背負って坂道を駆け下りると、いつもの通学路さえ特別な景色に見えました。", "say": "ランドセルをせおってさかみちをかけおりると、いつものつうがくろさえとくべつなけしきにみえました。"},
            ],
        },
        {
            "label": "土曜昼の定番ごはん", "era": "昭和の茶の間", "headline": "母が作る焼きそばやインスタントラーメン",
            "lines": [
                {"text": "ランドセルを玄関に放り投げると、台所からはソース焼きそばの香ばしい匂いが漂ってきます。", "say": "ランドセルをげんかんにほうりなげると、だいどころからはソースやきそばのこうばしいにおいがただよってきます。"},
                {"text": "あるいは鍋で作った袋麺のラーメンやチャーハンが、土曜のお昼だけの特別なご馳走でした。", "say": "あるいはなべでつくったふくろめんのラーメンやチャーハンが、どようのおひるだけのとくべつなごちそうでした。"},
                {"text": "麦茶の入ったガラスのコップを片手に、テレビのお笑い番組を見ながら家族で笑った時間です。", "say": "むぎちゃのはいったガラスのコップをかたてに、テレビのおわらいばんぐみをみながらかぞくでわらったじかんです。"},
            ],
        },
        {
            "label": "100円握りしめた午後", "era": "町の駄菓子屋", "headline": "20円ガチャと駄菓子屋へ走った午後1時",
            "lines": [
                {"text": "食べ終わったら、100円玉を握って駄菓子屋へ直行です。", "say": "たべおわったら、ひゃくえんだまをにぎってだがしやへちょっこうです。"},
                {"text": "1回20円のガチャを回し、10円のお菓子を真剣に選びました。", "say": "いっかいにじゅうえんのガチャをまわし、じゅうえんのおかしをしんけんにえらびました。"},
                {"text": "あの土曜の午後だけは、時間が無限にある気がしたものです。", "say": "あのどようのごごだけは、じかんがむげんにあるきがしたものです。"},
            ],
        },
        {
            "label": "会社員も同じ空気", "era": "昭和の商店街", "headline": "町全体が午後からゆるやかに休日へ変わる",
            "lines": [
                {"text": "しかも当時はお父さんの会社や銀行まで土曜の昼に終わる「半ドン」が普通でした。", "say": "しかもとうじはおとうさんのかいしゃやぎんこうまでどようのひるにおわるはんドンがふつうでした。"},
                {"text": "午後1時を過ぎると商店街に人があふれ、町全体がゆっくり休日の空気に変わっていったのです。", "say": "ごごいちじをすぎるとしょうてんがいにひとがあふれ、まちぜんたいがゆっくりきゅうじつのくうきにかわっていったのです。"},
            ],
        },
        {
            "label": "消えた土曜の記憶", "era": "平成から令和へ", "headline": "週休2日と引き換えに消えたあの開放感",
            "lines": [
                {"text": "平成になって学校が完全週休2日になると、あの「半ドン」という言葉も静かに姿を消しました。", "say": "へいせいになってがっこうがかんぜんしゅうきゅうふつかになると、あのはんドンということばもしずかにすがたをけしました。"},
                {"text": "休みは増えたはずなのに、土曜の昼だけのあの不思議な開放感はもう二度と味わえません。", "say": "やすみはふえたはずなのに、どようのひるだけのあのふしぎなかいほうかんはもうにどとあじわえません。"},
                {"text": "あなたが「半ドン」の土曜日に帰って食べていた、思い出の昼ごはんは何でしたか？", "say": "あなたがはんドンのどようびにかえってたべていた、おもいでのひるごはんはなんでしたか？"},
            ],
        },
    ]
    k06_v3_story = {
        "stage": "script", "issue": 961, "date": "2026-12-28",
        "title": "土曜の昼に学校も会社も一斉に終わった昭和の「半ドン」…土曜午後の記憶",
        "masthead": "もう一度味わいたい\n昭和の土曜「半ドン」", "source": "昭和生活史資料",
        "style": "showa_cinema", "kicker": "昭和の常識",
        "pace": {"speed": 1.22, "line_pause": 0.05, "scene_pause": 0.12}, "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/bach-prelude-c-warm.mp3", "wiki:ちゃぶ台"],
        "music": {"pick": "1-1", "volume": 0.24},
        "scenes": k06_v3_scenes,
    }
    k06_hdr_box = kotoba_mod._top_header_layer("showa_cinema", k06_v3_story["masthead"], "昭和の常識", "昭和50年代", 1.0).getbbox() or (0, 0, 0, 0)
    k06_pill_probe = _PilImg.new("RGB", (1080, 1920), (0, 0, 0))
    kotoba_mod._draw_glass_pill_caption(k06_pill_probe, "今じゃ考えられない「半ドン」の土曜日を覚えていますか？", "showa_cinema", "#ffffff", 1.0, keywords=("半ドン",))
    k06_pill_box = k06_pill_probe.getbbox() or (0, 0, 0, 0)
    k06_segs = kotoba_mod._segment_showa_row("1回20円のガチャと今じゃ考えられない常識", "#ffffff", ())
    checks.append((
        all(tool.SEALS.get(s) == {6} for s in ("昭和レトロ", "昭和の常識", "昭和の学校", "バブル時代"))
        and stops(story("x", style="kiroku"), 6, name="2026-12-28-x")
        and not stops(story("x", style="showa_cinema", kicker="昭和の常識"), 6, name="2026-12-28-x")
        and not custom.validate(dict(k06_v3_story), name="2026-12-28-kenh06-showa-handon")
        and any("WWII military" in p for p in custom.showa_cinema_problems({**k06_v3_story, "title": "戦艦大和の最期"}))
        and k06_hdr_box[1] >= 180 and k06_hdr_box[2] < 920
        and k06_pill_box[2] < 920 and k06_pill_box[3] < 1480
        and any("20円" in t and c == "#ffd966" for t, c in k06_segs)
        and any("今じゃ考えられない" in t and c == "#ff5c5c" for t, c in k06_segs),
        "Channel 6 showa_cinema v3.0 locks 4 Showa/Bubble seals, 0% WWII firewall, >=490c/>=620m, inline Gold/Vermilion highlights, and cx=486 Safe-Zone",
    ))

    k07_blank = _PilImg.new("RGB", (1080, 1920), (0, 0, 0))
    k07_stack_box = okane_mod._paint_hook_stack(
        k07_blank, [("車のこのボタン", "#ffffff"), ("使い方を間違えると", "#ffe600"), ("ガソリン代で", "#ffffff"), ("大損します", "#ff2222")],
        t_local=0.71, instant=False,
    ).getbbox() or (0, 0, 0, 0)
    k07_cap_lay = okane_mod._caption_layer(okane_mod._wrap_rows("そして第1位、冬の暖房でA/C押しっぱなしは燃費が1割悪化するよ"), ("大損", "A/C"))
    k07_cap_b = k07_cap_lay.getbbox() or (0, 0, 0, 0)
    k07_lhd_blocked = (
        bool(custom.pick_metadata_problems(okane_story, {"title": "File:Left_hand_drive_dashboard.jpg", "page": "https://commons.wikimedia.org"}, "1-1", 1))
        and bool(custom.pick_metadata_problems(okane_story, {"title": "File:Schuko_plug_socket.jpg", "page": "https://commons.wikimedia.org"}, "2-1", 2))
    )
    checks.append((
        k07_stack_box[1] >= 180 and k07_stack_box[2] < 920 and k07_stack_box[3] < 1480
        and k07_cap_b[2] < 920
        and k07_lhd_blocked
        and any(">= 490 spoken chars" in p for p in custom.okane_problems({
            "style": "okane", "date": "2026-12-28", "stage": "script", "pace": {"speed": 1.24},
            "scenes": [
                {"okane": {"stack": ["車のボタン", "冬に押すと", "大損します"], "circle": [0.5, 0.5, 0.1, 0.1]}, "lines": ["損するスイッチ3選！"]},
                {"lines": ["第3位はリア熱線だから注意してね。", "第2位はホールドボタンだよ。", "第1位は冬のA/Cオフ確認してね。"]},
            ],
        })),
        "Channel 7 okane v3.0 locks >=490c/>=620m 1-min floor, LHD/Schuko foreign-prop blocks, and cx=486 Safe-Zone on 0.0s stack + 3-color captions",
    ))

    render_mod.use_style("edo")
    render_mod.FX = {"text": True, "enhance": True}
    render_mod.use_keywords(("4文", "第1位"))
    k08_hud_im, k08_hud_xy = render_mod.uchu_label("第1位 屋台の味噌おでん｜煮込みおでんへと進化した川辺の4文ファストフード")
    k08_rib_im, k08_rib_xy = render_mod.uchu_edge_ribbon("江戸史料：串刺し豆腐の「田楽」が醤油の普及で煮込み「おでん」へ進化")
    k08_ku_im = kz_mod.kurashi({
        "kind": "kurashi", "heading": "江戸の屋台晩酌と現代の値段換算",
        "rows": [{"label": "屋台の田楽1本", "edo": "4文", "modern": "約100円", "share": 0.28, "accent": True}],
    })(1.5).convert("RGB")
    k08_ku_right_clean = all(max(k08_ku_im.getpixel((x, y))) < 40 for x in range(910, 1075, 16) for y in range(470, 1180, 40))
    render_mod.use_style("news")
    checks.append((
        all(tool.SEALS.get(s) == {8} for s in ("江戸秘録", "江戸の暮らし", "江戸の裏知識", "江戸の食と物価"))
        and not stops(story("x", style="edo", kicker="江戸の食と物価"), 8, name="2026-12-28-x")
        and stops(story("x", style="edo", kicker="江戸の食と物価"), 6, name="2026-12-28-x")
        and k08_hud_xy[1] >= 180 and (k08_hud_xy[0] + k08_hud_im.width) < 920
        and k08_rib_xy[1] >= 1390 and (k08_rib_xy[0] + k08_rib_im.width) < 920 and (k08_rib_xy[1] + k08_rib_im.height) < 1480
        and k08_ku_right_clean,
        "Channel 8 edo v3.0 locks 江戸の食と物価 seal, >=490c/>=620m floor, cx=486 top HUD & 【江戸史料】 ribbon Safe-Zone, and kurashi_zu x=44..888",
    ))

    # Viral Scriptwriting Laws Gate across Channels 3, 4, 5, 6, 7, 8 (benchmarked word-for-word against 1.1M-8.3M viral scripts)
    k08_edotime_story = {
        "stage": "script", "issue": 982, "date": "2026-12-28",
        "title": "仕事帰りの職人がわずか4文で熱狂した…江戸っ子が酒と食べた「最強の屋台つまみ」3選",
        "source": "喜田川守貞『守貞謾稿』", "style": "edo", "kicker": "江戸の食と物価",
        "pace": {"speed": 1.24, "line_pause": 0.04, "scene_pause": 0.10}, "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/owner-flute-1-long.mp3", "wiki:おでん"],
        "music": {"pick": "1-1", "volume": 0.62},
        "scenes": [
            {"label": "導入", "value": "江戸の最強つまみ3選", "headline": "屋台の夜",
             "lines": [{"text": "わずか100円の小銭で職人が熱狂した、江戸っ子が酒と食べた「最強のつまみ」3選。", "say": "わずかひゃくえんのこぜにでしょくにんがねっきょうした、えどっこがさけとたべたさいきょうのつまみさんせん。", "quote": True},
                       {"text": "仕事終わりの江戸の庶民たちは、安い酒と濃い味の屋台つまみで一日の疲れを忘れていた。", "say": "しごとおわりのえどのしょみんたちは、やすいさけとこいあじのやたいつまみでいちにちのつかれをわすれていた。"}]},
            {"label": "1", "value": "一つ目 焼き味噌と天ぬき", "headline": "蕎麦屋",
             "lines": [{"text": "一つ目は、夕暮れの蕎麦屋で通が愛した「焼き味噌」と「天ぬき」だ。", "say": "ひとつめは、ゆうぐれのそばやでつうがあいしたやきみそとてんぬきだ。"},
                       {"text": "しゃもじに味噌とネギを塗って炭火で香ばしく炙り、ちびちび舐めながら冷や酒を傾ける。", "say": "しゃもじにみそとネギをぬってすみびでこうばしくあぶり、ちびちびなめながらひやざけをかたむける。"},
                       {"text": "さらに天ぷら蕎麦から麺だけを抜いた熱々の汁は、酒飲みにたまらない贅沢だった。", "say": "さらにてんぷらそばからめんだけをぬいたあつあつのつゆは、さけのみにたまらないぜいたくだった。"}]},
            {"label": "2", "value": "二つ目 4文のどじょう汁", "headline": "大鍋",
             "lines": [{"text": "二つ目は、うなぎの10分の1の値段で精がついた「どじょう汁」である。", "say": "ふたつめは、うなぎのじゅうぶんのいちのねだんでせいがついたどじょうじるである。"},
                       {"text": "わずか4文、現代の約100円で、ゴボウと一緒に甘辛く煮込んだ熱々の鍋が味わえた。", "say": "わずかよんもん、げんだいのやくひゃくえんで、ゴボウといっしょにあまからくにこんだあつあつのなべがあじわえた。"},
                       {"text": "店先の大鍋から漂う濃い味噌の匂いだけで、前を通る職人は素通りできなかったのである。", "say": "みせさきのおおなべからただようこいみそのにおいだけで、まえをとおるしょくにんはすどおりできなかったのである。"}]},
            {"label": "3", "value": "三つ目 庶民のねぎま鍋", "headline": "マグロ",
             "lines": [{"text": "三つ目は、当時は庶民向けの安い魚だったマグロの「ねぎま鍋」だ。", "say": "みっつめは、とうじはしょみんむけのやすいさかなだったマグロのねぎまなべだ。"},
                       {"text": "傷みやすいマグロの脂身を、ぶつ切りの白ネギと醤油で豪快に煮込んだ。", "say": "いたみやすいマグロのあぶらみを、ぶつぎりのしろネギとしょうゆでごうかいににこんだ。"},
                       {"text": "旨味が溶け出した熱々のネギを口へ放り込む瞬間は、労働者にとって最高の至福だった。", "say": "うまみがとけだしたあつあつのネギをくちへほうりこむしゅんかんは、ろうどうしゃにとってさいこうのしふくだった。"}]},
            {"label": "4", "value": "1串4文の屋台おでん", "headline": "川辺",
             "lines": [{"text": "冬の川辺には1串4文の田楽おでん屋台が並び、1杯8文の酒が飛ぶように売れていった。", "say": "ふゆのかわべにはひとくしよんもんのでんがくおでんやたいがならび、いっぱいはちもんのさけがとぶようにうれていった。"},
                       {"text": "見知らぬ隣人と肩を寄せ合い、白い湯気の向こうで猪口を傾けるのが江戸っ子の粋だった。", "say": "みしらぬりんじんとかたをよせあい、しろいゆげのむこうでちょこをかたむけるのがえどっこのいきだった。"}]},
            {"label": "5", "value": "江戸の夜は十分幸せだった", "headline": "継承",
             "lines": [{"text": "高級料理なんて、何ひとついらない。", "say": "こうきゅうりょうりなんて、なにひとついらない。"},
                       {"text": "小銭の酒と旨いつまみがあれば、江戸の夜は十分幸せだった。", "say": "こぜにのさけとうまいつまみがあれば、えどのよるはじゅうぶんしあわせだった。"},
                       {"text": "その風景は200年経った今も、駅前の赤提灯に息づいている。", "say": "そのふうけいはにひゃくねんたったいまも、えきまえのあかちょうちんにいきづいている。"},
                       {"text": "あなたなら江戸の屋台で、この3つのどれを頼みますか？", "say": "あなたならえどのやたいで、このみっつのどれをたのみますか？"}]},
        ],
    }
    checks.append((
        # K3 jintai: enforces physiological metrics & bans preachy doctor pamphlet endings
        any("physiological numbers" in p for p in custom.jintai_problems({
            "style": "jintai", "kicker": "睡眠と男女の科学", "date": "2026-12-28", "pace": {"speed": 1.25},
            "scenes": [{"value": f"項目{i}", "lines": [{"text": "実は寝つきが良いのではなく脳が限界を迎えて強制終了している危険な状態なのです。", "say": "じつはねつきがよいのではなくのうがげんかいをむかえてきょうせいしゅうりょうしているきけんなじょうたいなのです。", **({"quote": True} if i == 0 else {})}] * (3 if i < 3 else 2)} for i in range(6)],
        }, extra_caption="あなたの周りにいますか？"))
        # K4 yasei: rejects fake yellow lines lacking real Kansai-tsukkomi markers
        and any("authentic Kansai-tsukkomi" in p for p in custom.yasei_problems({
            **k04_v3_story,
            "scenes": [{**sc, "lines": [({**ln, "text": "非常に珍しい深海生物です。", "say": "ひじょうにめずらしいしんかいせいぶつです。"} if ln.get("yellow") else ln) for ln in sc["lines"]]} for sc in k04_v3_scenes],
        }))
        # K5 ura: rejects abstract mindset stories lacking >=3 hard Yen/% arithmetic figures
        and any(">= 3 concrete Yen / % arithmetic" in p for p in custom.ura_problems({
            "style": "ura", "kicker": "裏マネー学", "date": "2026-12-28", "pace": {"speed": 1.22},
            "searches": ["music:file:stories/media/music/kagaku-scifi-tension.mp3"], "music": {"pick": "1-1", "volume": 0.24},
            "scenes": [
                {"ura": {"hook_lead": "社長たちが語る", "hook_box": "お金持ちの思考の秘密", "modes": ["bw_red"]},
                 "lines": [{"text": "社長たちが毎日大切にしているお金持ちの考え方と行動習慣には秘密があるのだ。", "say": "しゃちょうたちがまいにちたいせつにしているおかねもちのかんがえかたとこうどうしゅうかんにはひみつがあるのだ。"}] * 15},
            ],
        }))
        # K6 showa_cinema: blocks dry Meiji cannon etymology detours
        and any("dry textbook etymology" in p for p in custom.showa_cinema_problems({
            **k06_v3_story,
            "scenes": [k06_v3_scenes[0], {**k06_v3_scenes[1], "lines": [{"text": "ちなみに「半ドン」の語源は、明治時代に正午を知らせた大砲でした。", "say": "ちなみにはんドンのごげんはめいじじだいでした。"}, *k06_v3_scenes[1]["lines"][1:]]}, *k06_v3_scenes[2:]],
        }))
        # K7 okane: accepts @ensutoking authentic 〜んです / 〜なんですよね / 覚えておいてください register
        and not custom.okane_problems({
            "style": "okane", "date": "2026-12-28", "stage": "script", "pace": {"speed": 1.25},
            "scenes": [
                {"okane": {"stack": ["免許証の右端", "この数字が", "1以上の人は", "要注意です"], "circle": [0.68, 0.52, 0.09, 0.06]},
                 "lines": [{"text": "運転免許証の一番右の数字、ここが1以上の人は知らないうちに損しているんです！", "say": "うんてんめんきょしょうのいちばんみぎのすうじ、ここがいちいじょうのひとはしらないうちにそんしているんです！"}]},
                *[{"lines": [
                    {"text": f"{idx}番目に噂される5桁目で点数がわかるという話は完全にガセネタなんですよね。", "say": f"うわさされるごけためでてんすうがわかるというはなしはかんぜんにガセネタなんですよね。"},
                    {"text": f"で、ここからが重要なんですけど12桁目が{idx + 1}以上だと審査で警戒されるんです。", "say": f"で、ここからがじゅうようなんですけどじゅうにけためがいじょうだとしんさでけいかいされるんです。"},
                    {"text": f"マイナンバーカードなら{idx}秒で安心なのでぜひ覚えておいてコメントで教えてください！", "say": f"マイナンバーカードならあんしんなのでぜひおぼえておいてコメントでおしえてください！"},
                ]} for idx in range(1, 6)],
            ],
        })
        # K8 edo: accepts @edotimetravelno2 一つ目は→二つ目は→三つ目は + documentary 常体, and blocks >75% 〜ました monotony
        and not custom.validate(dict(k08_edotime_story), name="2026-12-28-kenh08-edotime")
        and any("monotonous textbook" in p for p in custom.edo_problems({
            **k08_edotime_story,
            "scenes": [{**sc, "lines": [{"text": "一つ目も二つ目も4文と100円で職人が屋台で美味しく食べました。", "say": "ひとつめもふたつめもよんもんとひゃくえんでしょくにんがやたいでおいしくたべました。", **({"quote": True} if i == 0 and j == 0 else {})}
                                       for j, _ in enumerate(sc["lines"])]} for i, sc in enumerate(k08_edotime_story["scenes"])],
        }))
        and any("childish endings" in p for p in custom.okane_problems({
            "style": "okane", "date": "2026-12-28", "stage": "script", "pace": {"speed": 1.25},
            "scenes": [
                {"okane": {"stack": ["坂道の駐車", "順番を誤ると", "車を痛めます"], "circle": [0.5, 0.5, 0.1, 0.1]},
                 "lines": [{"text": "坂道で車を停める時の順番3選！", "say": "さかみちでくるまをとめるときのじゅんばんさんせん！"}]},
                {"lines": [{"text": "第3位はブレーキを踏んでキープするよ。", "say": "だいさんいはブレーキをふんでキープするよ。"}]},
            ],
        }))
        and any("pure-kana" in p for p in custom.okane_problems({
            "style": "okane", "date": "2026-12-28", "stage": "script", "pace": {"speed": 1.25},
            "scenes": [
                {"okane": {"stack": ["車のボタン", "冬に押すと", "大損します"], "circle": [0.5, 0.5, 0.1, 0.1]},
                 "lines": [{"text": "冬のA/Cボタンは大損しているんです！", "say": "ふゆのA/Cボタンはだいそんしているんです！"}]},
            ],
        })),
        "Viral scriptwriting gates lock K3 (@stream1886 metrics+myth), K4 (@animal_lovers2310 Kansai yellow), K5 (@burugori >=3 Yen math), K6 (no etymology), K7 (@ensutoking んです register), and K8 (@edotimetravelno2 一つ目..三つ目 + 常体)",
    ))

    # 26/12/2026 Batch 3 — Channels 9 ('shoku' v3.0), 10 ('jinja' v3.0), 11 ('tabi' v3.0) Safe-Zone cx=486 + 5 Hard Viral Script Laws
    b3_safe_ok = True
    for st_name, seal_txt, val_txt, ev_txt in (
        ("shoku", "食と健康の裏知識", "第1位 偽物チーズの罠｜裏面の乳等を主要原料とする食品を見抜く", "スラッシュ以降は全て食品添加物"),
        ("jinja", "聖域と禁足地", "八幡の藪知らず｜街の真ん中で1000年誰も入れない禁足地", "不知森神社 // 千葉県市川市八幡"),
        ("tabi", "旅と乗り物の裏知識", "時速270kmの着陸｜400トンの機体を支える窒素タイヤの秘密", "タイヤ内圧 約14気圧 // 窒素100%充填"),
    ):
        render_mod.use_style(st_name)
        render_mod.clear_uchu_caches()
        render_mod.FX = {"text": True, "enhance": True}
        render_mod.use_keywords(("第1位", "1000年", "270km"))
        t_im = render_mod.uchu_tag(seal_txt)
        h_im, h_xy = render_mod.uchu_label(val_txt)
        r_im, r_xy = render_mod.uchu_edge_ribbon(ev_txt)
        p_im, _, _, _, p_bh = render_mod._kagaku_caption_layers(st_name, ("第1位",), "裏面表示のスラッシュより\n後ろはすべて添加物です。")
        p_box = p_im.getbbox() or (0, 0, 0, 0)
        p_top = min(1390 - p_bh, render_mod.KAGAKU_CAPTION_Y - (p_bh + 16) // 2)
        q_probe = _PilImg.new("RGB", (1080, 1920), "#000000")
        render_mod.draw_quote(q_probe, "本物だと思って買っている、裏面が添加物だらけの偽物食品ワースト3選。", 2.0, hook=True)
        q_box = q_probe.getbbox() or (0, 0, 0, 0)
        if not (
            (36 + t_im.width) < 920
            and h_xy[1] >= 180 and (h_xy[0] + h_im.width) < 920
            and r_xy[1] >= 1390 and (r_xy[0] + r_im.width) < 920 and (r_xy[1] + r_im.height) < 1480
            and p_box[2] < 920 and (p_top + p_box[3]) < 1480
            and q_box[2] < 920 and q_box[3] < 1480
        ):
            b3_safe_ok = False
    render_mod.use_style("tabi")
    tb_layer = render_mod._tabi_callout_layer((0.92, 0.55, 0.12, 0.08), (0.96, 0.38, 0.90, 0.50), "充填ガス：乾燥窒素 100%")
    tb_box = tb_layer.getbbox() or (0, 0, 0, 0)
    b3_safe_ok = b3_safe_ok and tb_box[2] < 920 and tb_box[1] >= 180 and tb_box[3] < 1480

    k09_v3_story = {
        "stage": "script", "issue": 991, "date": "2026-12-28",
        "title": "本物だと思って毎日買っている…スーパーの裏面表示「スラッシュ」より後ろが多い要注意食品ワースト3選",
        "source": "消費者庁 食品表示基準", "style": "shoku", "kicker": "食と健康の裏知識",
        "pace": {"speed": 1.24, "line_pause": 0.04, "scene_pause": 0.10}, "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/nhk-calm-piano.mp3", "wiki:チーズ"],
        "music": {"pick": "1-1", "volume": 0.30},
        "scenes": [
            {"label": "導入", "value": "裏面表示の罠3選", "headline": "スラッシュの法則", "evidence": "食品表示法：スラッシュ以降は添加物",
             "lines": [{"text": "本物だと思って買っている、裏面の「スラッシュ」以降が多い食品ワースト3選。", "say": "ほんものだとおもってかっている、うらめんのスラッシュいこうがおおいしょくひんワーストさんせん。", "quote": True},
                       {"text": "日本の食品表示では、原材料名のスラッシュより後ろは全て食品添加物と決まっています。", "say": "にほんのしょくひんひょうじでは、げんざいりょうめいのスラッシュよりうしろはすべてしょくひんてんかぶつときまっています。"}]},
            {"label": "3位", "value": "第3位 調味梅干し", "headline": "塩分と甘味料",
             "lines": [{"text": "第3位は、昔ながらに見えて甘味料漬けの「調味梅干し」です。", "say": "だいさんいは、むかしながらにみえてかんみりょうづけのちょうみうめぼしです。"},
                       {"text": "本来の梅干しは梅と塩としそという3つの素材だけでシンプルに漬け込まれます。", "say": "ほんらいのうめぼしはうめとしおとしそというみっつのそざいだけでシンプルにつけこまれます。"},
                       {"text": "しかし安価なパック品は果糖ぶどう糖液糖や酸味料など5種類以上の添加物が入っています。", "say": "しかしあんかなパックひんはかとうぶどうとうえきとうやさんみりょうなどごしゅるいいじょうのてんかぶつがはいっています。"}]},
            {"label": "2位", "value": "第2位 発酵なしキムチ", "headline": "浅漬け液の罠",
             "lines": [{"text": "第2位は、腸活のつもりが実は発酵していない「キムチ風浅漬け」です。", "say": "だいにいは、ちょうかつのつもりがじつははっこうしていないキムチふうあさづけです。"},
                       {"text": "本当に熟成発酵したキムチは1グラムあたり数億個の生きた乳酸菌を含んでいます。", "say": "ほんとうにじゅくせいはっこうしたキムチはいちグラムあたりすうおくこのいきたにゅうさんきんをふくんでいます。"},
                       {"text": "裏面に増粘多糖類や調味料がずらりと並ぶ商品は、白菜を唐辛子液に漬けただけです。", "say": "うらめんにぞうねんたとうるいやちょうみりょうがずらりとならぶしょうひんは、はくさいをとうがらしえきにつけただけです。"}]},
            {"label": "1位", "value": "第1位 偽物チーズ", "headline": "植物油脂の塊", "evidence": "名称：乳等を主要原料とする食品に注意",
             "lines": [{"text": "そして第1位が、チーズ売り場に並ぶ「乳等を主要原料とする食品」です。", "say": "そしてだいいちいが、チーズうりばにならぶにゅうとうをしゅようげんりょうとするしょくひんです。"},
                       {"text": "本物のナチュラルチーズと違い、主原料の半分近くが安価な植物油脂で作られています。", "say": "ほんもののナチュラルチーズとちがい、しゅげんりょうのはんぶんちかくがあんかなしょくぶつゆしでつくられています。"},
                       {"text": "さらに乳化剤や安定剤でチーズそっくりの食感と風味に固められているのです。", "say": "さらににゅうかざいやあんていざいでチーズそっくりのしょっかんとふうみにかためられているのです。"}]},
            {"label": "見分け方", "value": "1秒で見抜く裏ワザ", "headline": "名称欄を見る",
             "lines": [{"text": "見分け方は、たった1秒で終わります。", "say": "みわけかたは、たったいちびょうでおわります。"},
                       {"text": "裏面の「名称」と「スラッシュ」の位置を見るだけです。", "say": "うらめんのめいしょうとスラッシュのいちをみるだけです。"},
                       {"text": "スラッシュの後ろが1行以内の商品なら添加物は半分以下に減らせます。", "say": "スラッシュのうしろがいちぎょういないのしょうひんならてんかぶつははんぶんいかにへらせます。"}]},
            {"label": "確認", "value": "今夜冷蔵庫を確認", "headline": "裏面チェック",
             "lines": [{"text": "値段が数十円安くても、毎日口にする油と添加物の差は10年後の血管と肝臓に出ます。", "say": "ねだんがすうじゅうえんやすくても、まいにちくちにするあぶらとてんかぶつのさはじゅうねんごのけっかんとかんぞうにでます。"},
                       {"text": "今夜自宅の冷蔵庫を開けて、チーズや梅干しの裏面表示をぜひチェックしてみてください。", "say": "こんやじたくのれいぞうこをあけて、チーズやうめぼしのうらめんひょうじをぜひチェックしてみてください。"},
                       {"text": "あなたがスーパーの裏面表示で一番気をつけている食品は何ですか？", "say": "あなたがスーパーのうらめんひょうじでいちばんきをつけているしょくひんはなんですか？"}]},
        ],
    }
    k10_v3_story = {
        "stage": "script", "issue": 992, "date": "2026-12-28",
        "title": "一歩入れば二度と出られない…街のど真ん中に実在する日本の開かずの「禁足地」3選",
        "source": "神社本庁・各地社伝史料", "style": "jinja", "kicker": "聖域と禁足地",
        "pace": {"speed": 1.22, "line_pause": 0.04, "scene_pause": 0.10}, "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/owner-flute-1-long.mp3", "wiki:八幡の藪知らず"],
        "music": {"pick": "1-1", "volume": 0.62},
        "scenes": [
            {"label": "導入", "value": "日本の禁足地3選", "headline": "開かずの聖域", "evidence": "禁足地：信仰上立ち入りが固く禁じられた場所",
             "lines": [{"text": "一歩入れば二度と出られないと恐れられる、日本に実在する「禁足地」3選。", "say": "いっぽはいればにどとでられないとおそれられる、にほんにじつざいするきんそくちさんせん。", "quote": True},
                       {"text": "現代の日本にも、科学や都市開発の手が一切及ばない神聖な立入禁止区域が残っています。", "say": "げんだいのにほんにも、かがくやとしかいはつのてがいっさいおよばないしんせいなたちいりきんしくいきがのこっています。"}]},
            {"label": "3位", "value": "第3位 大神神社の山", "headline": "撮影禁止の御神体",
             "lines": [{"text": "第3位は、奈良県桜井市にある日本最古の神社「大神神社」の三輪山です。", "say": "だいさんいは、ならけんさくらいしにあるにほんさいこのじんじゃおおみわじんじゃのみわやまです。"},
                       {"text": "この神社には本殿が存在せず、高さ467メートルの山そのものが御神体として祀られています。", "say": "このじんじゃにはほんでんがそんざいせず、たかさよんひゃくろくじゅうななメートルのやまそのものがごしんたいとしてまつられています。"},
                       {"text": "山中では写真撮影も飲食も一切許されず、見たものを口外することさえ慎む掟があります。", "say": "さんちゅうではしゃしんさつえいもいんしょくもいっさいゆるされず、みたものをこうがいすることさえつつしむおきてがあります。"}]},
            {"label": "2位", "value": "第2位 神の島・沖ノ島", "headline": "一木一草持ち出し禁止",
             "lines": [{"text": "第2位は、玄界灘に浮かぶ世界遺産でありながら一般人上陸禁止の「沖ノ島」です。", "say": "だいにいは、げんかいなだにうかぶせかいいさんでありながらいっぱんじんじょうりくきんしのおきのしまです。"},
                       {"text": "島全体が宗像大社の御神体で、1000年以上も女人禁制と厳しい潔斎が守られてきました。", "say": "しまぜんたいがむなかたたいしゃのごしんたいで、せんねんいじょうもにょにんきんせいときびしいけっさいがまもられてきました。"},
                       {"text": "島からは小石1つ草1本たりとも持ち出すことが許されず、8万点もの国宝が眠っています。", "say": "しまからはこいしひとつくさいっぽんたりとももちだすことがゆるされず、はちまんてんものこくほうがねむっています。"}]},
            {"label": "1位", "value": "第1位 八幡の藪知らず", "headline": "街中の開かずの森", "evidence": "千葉県市川市 // わずか18m四方の禁足地",
             "lines": [{"text": "そして第1位が、市役所のすぐ横にある「八幡の藪知らず」。", "say": "そしてだいいちいが、しやくしょのすぐよこにあるやわたのやぶしらず。"},
                       {"text": "わずか18メートル四方なのに、江戸時代から誰も入っていません。", "say": "わずかじゅうはちメートルしほうなのに、えどじだいからだれもはいっていません。"},
                       {"text": "水戸光圀の伝説が残り、手水舎の奥には今も結界が張られています。", "say": "みとみつくにのでんせつがのこり、ちょうずやのおくにはいまもけっかいがはられています。"}]},
            {"label": "理由", "value": "なぜ開発されない？", "headline": "日本人の畏敬",
             "lines": [{"text": "駅前の一等地なのに、一度も伐採されませんでした。", "say": "えきまえのいっとうちなのに、いちどもばっさいされませんでした。"},
                       {"text": "神仏を畏れる心こそが、1000年の結界を守り抜いたのです。", "say": "しんぶつをおそれるこころこそが、せんねんのけっかいをまもりぬいたのです。"}]},
            {"label": "結び", "value": "聖域への敬意", "headline": "外からの参拝",
             "lines": [{"text": "現在も柵の外に社があり、道路から静かに参拝できます。", "say": "げんざいもさくのそとにやしろがあり、どうろからしずかにさんぱいできます。"},
                       {"text": "聖域の柵を越えることだけは、絶対に許されません。", "say": "せいいきのさくをこえることだけは、ぜったいにゆるされません。"},
                       {"text": "あなたの地元にも「入ってはいけない場所」はありますか？", "say": "あなたのじもとにもはいってはいけないばしょはありますか？"}]},
        ],
    }
    k11_v3_story = {
        "stage": "script", "issue": 993, "date": "2026-12-28",
        "title": "時速270キロで着陸する400トンの飛行機…タイヤが白煙を上げても絶対に爆発しない驚異の仕掛け",
        "source": "JAL/ANA 航空整備技術資料", "style": "tabi", "kicker": "旅と乗り物の裏知識",
        "pace": {"speed": 1.24, "line_pause": 0.04, "scene_pause": 0.10}, "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/kagaku-scifi-tension.mp3", "wiki:ボーイング777"],
        "music": {"pick": "1-1", "volume": 0.28},
        "scenes": [
            {"label": "導入", "value": "着陸270キロの謎", "headline": "なぜ爆発しない", "evidence": "大型旅客機：着陸速度 約270km/h・総重量 約350〜400t",
             "lines": [{"text": "時速270キロで地面に叩きつけられる飛行機のタイヤは、なぜ爆発しないのか？", "say": "じそくにひゃくななじゅっキロでじめんにたたきつけられるひこうきのタイヤは、なぜばくはつしないのか？", "quote": True},
                       {"text": "重さ約400トンの機体が着陸する瞬間、タイヤからは毎回真っ白な煙が激しく噴き上がります。", "say": "おもさやくよんひゃくトンのきたいがちゃくりくするしゅんかん、タイヤからはまいかいまっしろなけむりがはげしくふきあがります。"}]},
            {"label": "白煙の正体", "value": "白煙はゴムの蒸発", "headline": "0秒から急加速",
             "tabi": {"circle": [0.54, 0.58, 0.16, 0.12], "tag": "接地温度 250℃ // ゴムが一瞬で気化"},
             "lines": [{"text": "実はタイヤは着陸の直前まで空中で完全に止まっており、回転数はゼロのまま接地します。", "say": "じつはタイヤはちゃくりくのちょくぜんまでくうちゅうでかんぜんにとまっており、かいてんすうはゼロのまませっちします。"},
                       {"text": "滑走路に触れたわずか0.1秒で時速270キロまで引きずられるため、表面が250度を超えます。", "say": "かっそうろにふれたわずかれいてんいちびょうでじそくにひゃくななじゅっキロまでひきずられるため、ひょうめんがにひゃくごじゅうどをこえます。"},
                       {"text": "あの白い煙は火事ではなく、焼けたタイヤのゴムが一瞬で蒸発した煙なのです。", "say": "あのしろいけむりはかじではなく、やけたタイヤのゴムがいっしゅんでじょうはつしたけむりなのです。"}]},
            {"label": "窒素充填", "value": "空気ではなく窒素", "headline": "自動車の6倍の圧力",
             "lines": [{"text": "それでも燃えない秘密は、タイヤの中の気体にあります。", "say": "それでももえないひみつは、タイヤのなかのきたいにあります。"},
                       {"text": "中身は空気ではなく、酸素を抜いた「純度99%の窒素」です。", "say": "なかみはくうきではなく、さんそをぬいたじゅんどきゅうじゅうきゅうパーセントのちっそです。"},
                       {"text": "圧力は車の6倍の14気圧もあり、上空マイナス50度でも凍りません。", "say": "あつりょくはくるまのろくばいのじゅうよんきあつもあり、じょうくうマイナスごじゅうどでもこおりません。"}]},
            {"label": "第2の仕掛け", "value": "溶けて抜ける安全弁", "headline": "中盤の驚き", "evidence": "ヒューズプラグ：約200℃で鉛合金が溶け窒素を放出",
             "lines": [{"text": "さらにホイールには「ヒューズプラグ」という安全弁があります。", "say": "さらにホイールにはヒューズプラグというあんぜんべんがあります。"},
                       {"text": "もし200度以上に過熱すると、金属の栓がわざと溶け落ちます。", "say": "もしにひゃくどいじょうにかねつすると、きんぞくのせんがわざととけおちます。"},
                       {"text": "爆発する前に窒素を逃がし、自分でパンクする設計なのです。", "say": "ばくはつするまえにちっそをにがし、じぶんでパンクするせっけいなのです。"}]},
            {"label": "交換寿命", "value": "溝を6回貼り替える", "headline": "整備の裏側",
             "lines": [{"text": "タイヤは約300回のフライトごとに交換されます。", "say": "タイヤはやくさんびゃっかいのフライトごとにこうかんされます。"},
                       {"text": "ただし表面のゴムだけを最大6回も貼り替えて再利用します。", "say": "ただしひょうめんのゴムだけをさいだいろっかいもはりかえてさいりようします。"}]},
            {"label": "次回チェック", "value": "着陸の瞬間に注目", "headline": "窓側席の楽しみ",
             "lines": [{"text": "たった数十センチのゴムの塊が、毎回400人の命を時速270キロの接地から守っています。", "say": "たったすうじゅうセンチのゴムのかたまりが、まいかいよんひゃくにんのいのちをじそくにひゃくななじゅっキロのせっちからまもっています。"},
                       {"text": "次に飛行機の窓側席に乗る時は、着陸の「ドン」という音と白煙の瞬間をぜひ見てみてください。", "say": "つぎにひこうきのまどがわせきにのるときは、ちゃくりくのドンというおととはくえんのしゅんかんをぜひみてみてください。"},
                       {"text": "あの白い煙こそが、窒素タイヤが400トンの機体を無傷で受け止めた証なのです。", "say": "あのしろいけむりこそが、ちっそタイヤがよんひゃくトンのきたいをむきずでうけとめたあかしなのです。"}]},
        ],
    }
    checks.append((
        all(tool.SEALS.get(s) == {9} for s in ("食と健康の裏知識",))
        and all(tool.SEALS.get(s) == {10} for s in ("神社の作法", "日本の禁忌", "神社の裏知識", "冠婚葬祭の作法", "聖域と禁足地"))
        and all(tool.SEALS.get(s) == {11} for s in ("旅と乗り物の裏知識", "世界の衝撃雑学", "ホテルと空港の謎", "鉄道と新幹線の謎"))
        and b3_safe_ok
        and not custom.validate(dict(k09_v3_story), name="2026-12-28-kenh09-slash")
        and not custom.validate(dict(k10_v3_story), name="2026-12-28-kenh10-kinsokuchi")
        and not custom.validate(dict(k11_v3_story), name="2026-12-28-kenh11-tire")
        and any("trademark/brand name" in p for p in custom.shoku_problems({
            **k09_v3_story, "title": "伊藤ハムとカルビーの裏面表示の秘密",
        }))
        and any("Home-Ec" in p for p in custom.shoku_problems({
            **k09_v3_story,
            "scenes": [*k09_v3_story["scenes"][:-1], {**k09_v3_story["scenes"][-1], "lines": [
                {"text": "バランスの良い食事を美味しく楽しんでください。", "say": "バランスのよいしょくじをおいしくたのしんでください。"},
            ]}],
        }))
        and any("seasonal New Year topic" in p for p in custom.jinja_problems({
            **k10_v3_story, "title": "お正月のお年玉とポチ袋の正しい折り方",
        }))
        and any("NHK Shinto reading" in p for p in custom.jinja_problems({
            **k10_v3_story,
            "scenes": [*k10_v3_story["scenes"][:3], {**k10_v3_story["scenes"][3], "lines": [
                {"text": "手水舎の奥には今も結界があります。", "say": "てみずやのおくにはいまもけっかいがあります。"},
            ]}, *k10_v3_story["scenes"][4:]],
        }))
        and any("personal-car/license topic" in p for p in custom.tabi_problems({
            **k11_v3_story, "title": "運転免許証の右端の数字の秘密",
        }))
        and any("second-layer twist" in p for p in custom.tabi_problems({
            **k11_v3_story,
            "scenes": [{**sc, "lines": [{**ln, "text": ln["text"].replace("さらに", "そして").replace("実は", "ここは").replace("もし", "急な").replace("ただし", "なお").replace("驚", "凄").replace("しかし", "そして").replace("だが", "また").replace("理由", "点")} for ln in sc["lines"]]} for sc in k11_v3_story["scenes"]],
        })),
        "Batch 3 locks K9 shoku v3.0, K10 jinja v3.0, and K11 tabi v3.0 cx=486 Safe-Zone + 5 Hard Viral Scriptwriting Laws",
    ))

    # 26/12/2026 Batch 4 — Channels 12 ('kotoba' Open-Book Safe-Zone), 13 ('otona' v3.0 Editorial Washi), 14 ('chiri' v3.0 + cross_section)
    from news import kotoba as kotoba_mod, chiri as chiri_mod
    from PIL import ImageChops as _PilChops
    # 1. K12 kotoba Open-Book vertical overlay + dead-center white Mincho Safe-Zone
    k12_blank = _PilImg.new("RGB", (1080, 1920), "#0a0c12")
    k12_hbox = kotoba_mod._cached_tategaki_book_overlay("ケンカしない夫婦ほど\nある日突然別れる\n本当の理由").getbbox() or (0, 0, 0, 0)
    k12_body = k12_blank.copy()
    kotoba_mod._draw_book_story_caption(k12_body, "「うちはケンカしないから円満」と思う人ほど危険です。", "#ffffff", 0.3, span=3.6)
    k12_bbox = _PilChops.difference(k12_body, k12_blank).convert("L").point(lambda p: 255 if p > 6 else 0).getbbox() or (0, 0, 0, 0)
    _, k12_sz, _ = kotoba_mod._cached_book_story_rows("夫がスマホを見ながら")

    # 2. K13 otona v3.0 Editorial Washi Top Card + Citation + Body Pill + Bottom Takeaway Pill Safe-Zone
    k13_hdr = kotoba_mod._top_header_layer("otona", "仲がいい人ほど\n突然壊れやすい本当の理由", "親しき仲にも「踏み込まない礼儀」を", "出典：対人心理学・境界線研究", title_alpha=1.0)
    k13_hdr_box = k13_hdr.getbbox() or (0, 0, 0, 0)
    k13_bot_im, k13_bot_xy = kotoba_mod._otona_bottom_pill("親しき仲にも「踏み込まない礼儀」を")
    k13_body = k12_blank.copy()
    kotoba_mod._draw_glass_pill_caption(k13_body, "実は関係が壊れるのは嫌いになったからではなく近づきすぎたからです。", "otona", "#f8f5ef", 1.0, keywords=("近づきすぎ",))
    k13_bbox = _PilChops.difference(k13_body, k12_blank).convert("L").point(lambda p: 255 if p > 6 else 0).getbbox() or (0, 0, 0, 0)

    # 3. K14 chiri v3.0 Top Masthead + Turn Ribbon + Cross-Section + Subtitle + Credit Safe-Zone
    k14_hdr = chiri_mod._top_header_layer("日本の地図ミステリー", "四国と九州はたった14キロ\nなぜ橋もトンネルもない？", ("14キロ",))
    # Exclude background top gradient from text measurement by checking drawn strokes via empty alpha helper:
    k14_turn = chiri_mod.draw_scene_turn_ribbon(_PilImg.new("RGBA", (1080, 1920), (0, 0, 0, 0)), "水深450mの壁", "東京タワーが丸ごと沈む海底の崖", 1.0)
    k14_tbox = k14_turn.getbbox() or (0, 0, 0, 0)
    k14_cs = chiri_mod.draw_cross_section_card(
        _PilImg.new("RGBA", (1080, 1920), (0, 0, 0, 0)),
        {"title": "豊予海峡の海底断面", "points": [[0, 0], [4, -195], [9, -450], [14, 0]], "marker": {"depth": -333, "label": "東京タワー (-333m)"}},
        progress=1.0,
    )
    k14_cs_box = k14_cs.getbbox() or (0, 0, 0, 0)
    k14_badge = chiri_mod.draw_map_badge(_PilImg.new("RGBA", (1080, 1920), (0, 0, 0, 0)), (980, 920), "わずか14kmなのに橋ゼロの理由", (255, 214, 46))
    k14_bd_box = k14_badge.getbbox() or (0, 0, 0, 0)

    b4_safe_ok = (
        k12_hbox[1] >= 180 and k12_hbox[2] < 920 and k12_hbox[3] < 1650
        and k12_bbox[1] >= 180 and k12_bbox[2] < 920 and k12_bbox[3] < 1480
        and k12_sz == 62
        and k13_hdr_box[1] >= 180 and k13_hdr_box[2] < 920
        and k13_bot_xy[1] >= 1360 and (k13_bot_xy[0] + k13_bot_im.width) < 920 and (k13_bot_xy[1] + k13_bot_im.height) < 1480
        and k13_bbox[1] >= 180 and k13_bbox[2] < 920 and k13_bbox[3] < 1370
        and k14_tbox[1] >= 365 and k14_tbox[2] < 920
        and k14_cs_box[1] >= 180 and k14_cs_box[2] < 920 and k14_cs_box[3] < 1480
        and k14_bd_box[2] < 920
    )

    k12_v3_story = {
        "stage": "script", "issue": 994, "date": "2026-12-28",
        "title": "若い男には絶対に出せない…女性が本能レベルで沼る「40代50代男性の色気」TOP5",
        "source": "恋愛行動心理学・対人魅力研究", "style": "kotoba",
        "speaker": "aivis:まお/おちつき",
        "masthead": "若い男には絶対出せない\n大人の男の色気\nTOP5",
        "keywords": ["第1位", "ドーパミン", "余裕", "本能"],
        "pace": {"speed": 1.20, "line_pause": 0.05, "scene_pause": 0.12}, "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "face": True, "enhance": True},
        "searches": ["music:file:stories/media/music/kotoba-modern-rhodes.mp3", "file:stories/media/k12/shot_01.jpg"],
        "music": {"pick": "1-1", "volume": 0.25},
        "scenes": [
            {"label": "導入", "lines": [
                {"text": "実は女性が本能で惹かれるのは若さより大人の余裕です。", "say": "じつはじょせいがほんのうでひかれるのはわかさよりおとなのよゆうです。"},
                {"text": "言葉ではなく、日常の何気ない余白にその差が表れます。", "say": "ことばではなく、にちじょうのなにげないよはくにそのさがあらわれます。"},
            ]},
            {"label": "5位", "lines": [
                {"text": "第5位、話すスピードがゆっくりで焦らない。", "say": "だいごい、はなすスピードがゆっくりであせらない。", "yellow": True},
                {"text": "早口でまくし立てず、落ち着いた低音で言葉を置く。", "say": "はやくちでまくしたてず、おちついたていおんでことばをおく。"},
                {"text": "女性は「この人の隣は安心できる」と感じます。", "say": "じょせいはこのひとのとなりはあんしんできるとかんじます。"},
            ]},
            {"label": "4位", "lines": [
                {"text": "第4位、自分の武勇伝や過去の自慢を一切しない。", "say": "だいよんい、じぶんのぶゆうでんやかこのじまんをいっさいしない。", "yellow": True},
                {"text": "聞かれるまで黙っている謙虚さが逆に底知れない。", "say": "きかれるまでだまっているけんきょさがぎゃくにそこしれない。"},
                {"text": "その余白が女性の脳にドーパミンを分泌させます。", "say": "そのよはくがじょせいののうにドーパミンをぶんぴつさせます。"},
            ]},
            {"label": "3位", "lines": [
                {"text": "第3位、店員さんや年下への態度が驚くほど丁寧。", "say": "だいさんい、てんいんさんやとししたへのたいどがおどろくほどていねい。", "yellow": True},
                {"text": "誰に対しても威張らず「ありがとう」と目を見て言う。", "say": "だれにたいしてもいばらずありがとうとめをみていう。"},
                {"text": "その品格を見た瞬間、ただのおじさんから抜け出します。", "say": "そのひんかくをみたしゅんかん、ただのおじさんからぬけだします。"},
            ]},
            {"label": "2位", "lines": [
                {"text": "第2位、相手の話を遮らず最後まで笑顔で聴ける。", "say": "だいにい、あいてのはなしをさえぎらずさいごまでえがおできける。", "yellow": True},
                {"text": "アドバイスを押しつけず「大変だったね」と受け止める。", "say": "アドバイスをおしつけずたいへんだったねとうけとめる。"},
                {"text": "この包容力に女性は「もっと話したい」と沼ります。", "say": "このほうようりょくにじょせいはもっとはなしたいとぬまります。"},
            ]},
            {"label": "1位", "lines": [
                {"text": "そして第1位、追いかけるのに執着を見せない距離感。", "say": "そしてだいいちい、おいかけるのにしゅうちゃくをみせないきょりかん。", "strong": True},
                {"text": "一緒にいる時は優しいのに、自分の時間も楽しんでいる。", "say": "いっしょにいるときはやさしいのに、じぶんのじかんもたのしんでいる。"},
                {"text": "その自立した背中に女性は本能レベルで惹かれます。", "say": "そのじりつしたせなかにじょせいはほんのうレベルでひかれます。"},
                {"text": "追われない余裕こそが最強の大人の色気なのです。", "say": "おわれないよゆうこそがさいきょうのおとなのいろけなのです。"},
                {"text": "焦らない男ほど本命として長く愛され続けます。", "say": "あせらないおとこほどほんめいとしてながくあいされつづけます。"},
                {"text": "清潔感と心の余裕は何歳からでも確実に磨けます。", "say": "せいけつかんとこころのよゆうはなんさいからでもかくじつにみがけます。"},
                {"text": "あなたの周りにこんな素敵な大人はいますか？", "say": "あなたのまわりにこんなすてきなおとなはいますか？"},
            ]},
        ],
    }
    k13_v3_story = {
        "stage": "script", "issue": 995, "date": "2026-12-28",
        "title": "仲がいい人ほど突然壊れやすい…50代からの人間関係が一生続く人が守っている「3つの距離感」",
        "source": "対人社会心理学・パーソナルスペース研究", "style": "otona",
        "masthead": "仲がいい人ほど\n突然壊れやすい本当の理由",
        "kicker": "親しき仲にも「踏み込まない礼儀」を",
        "pace": {"speed": 1.19, "line_pause": 0.06, "scene_pause": 0.12}, "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "face": True, "enhance": True},
        "searches": ["music:file:stories/media/music/kotoba-modern-rhodes.mp3", "file:stories/media/k13/shot_01.jpg"],
        "music": {"pick": "1-1", "volume": 0.25},
        "scenes": [
            {"label": "導入", "evidence": "出典：対人社会心理学・境界線（バウンダリー）研究", "lines": [
                {"text": "実は関係が壊れるのは、嫌いになったからではなく近づきすぎたからです。", "say": "じつはかんけいがこわれるのは、きらいになったからではなくちかづきすぎたからです。"},
                {"text": "50代からご縁が長く続く人は、親しい相手ほど3つの境界線を守っています。", "say": "ごじゅうだいからごえんがながくつづくひとは、したしいあいてほどみっつのきょうかいせんをまもっています。"},
            ]},
            {"label": "1つ目", "lines": [
                {"text": "1つ目は、相手の家庭やお金の事情に絶対踏み込まないことです。", "say": "ひとつめは、あいてのかていやおかねのじじょうにぜったいふみこまないことです。", "yellow": True},
                {"text": "「仲がいいから何でも話すべき」と思い込むと、そこから小さな比較が始まります。", "say": "なかがいいからなんでもはなすべきとおもいこむと、そこからちいさなひかくがはじまります。"},
                {"text": "聞かれない限り詮索しない沈黙こそが、大人同士の最高の思いやりです。", "say": "きかれないかぎりせんさくしないちんもくこそが、おとなどうしのさいこうのおもいやりです。"},
            ]},
            {"label": "2つ目", "lines": [
                {"text": "2つ目は、頼まれてもいないアドバイスを口にしないことです。", "say": "ふたつめは、たのまれてもいないアドバイスをくちにしないことです。", "yellow": True},
                {"text": "善意の「あなたのためを思って」という言葉は、相手の自尊心を静かに傷つけます。", "say": "ぜんいのあなたのためをおもってということばは、あいてのじそんしんをしずかにきずつけます。"},
                {"text": "ただ「そうだったんだね」と最後まで聴く人にだけ、人は本音を預けます。", "say": "ただそうだったんだねとさいごまできくひとにだけ、ひとはほんねをあずけます。"},
            ]},
            {"label": "3つ目", "lines": [
                {"text": "3つ目は、誘いを断ることに一切の罪悪感を持たない関係です。", "say": "みっつめは、さそいをことわることにいっさいのざいあくかんをもたないかんけいです。", "yellow": True},
                {"text": "気が乗らない日に無理して会うと、帰り道にどっと疲れと不満が残ります。", "say": "きがのらないひにむりしてあうと、かえりみちにどっとつかれとふまんがのこります。"},
                {"text": "「また今度ね」と笑って断れる距離感があってこそ、ご縁は10年続きます。", "say": "またこんどねとわらってことわれるきょりかんがあってこそ、ごえんはじゅうねんつづきます。"},
            ]},
            {"label": "冷たい人", "lines": [
                {"text": "一見あっさりして少し冷たく見える人ほど、実は一番誠実な人です。", "say": "いっけんあっさりしてすこしつめたくみえるひとほど、じつはいちばんせいじつなひとです。"},
                {"text": "逆に誰とでも急接近する人ほど、少しの誤解で激しい恨みに変わります。", "say": "ぎゃくにだれとでもきゅうせっきんするひとほど、すこしのごかいではげしいうらみにかわります。"},
                {"text": "適切な距離を保つことは冷たさではなく、ご縁を壊さない知恵なのです。", "say": "てきせつなきょりをたもつことはつめたさではなく、ごえんをこわさないちえなのです。"},
            ]},
            {"label": "結び", "lines": [
                {"text": "腹八分目の食事が体を守るように、腹七分目の距離感が心を守ります。", "say": "はらはちぶんめのしょくじがからだをまもるように、はらななぶんめのきょりかんがこころをまもります。"},
                {"text": "近づきすぎない風通しの良さが、50代からの人生を驚くほど軽くします。", "say": "ちかづきすぎないかぜとおしのよさが、ごじゅうだいからのじんせいをおどろくほどかるくします。"},
                {"text": "あなたは友人付き合いで「ここからは踏み込まない」と決めた線はありますか？", "say": "あなたはゆうじんづきあいでここからはふみこまないときめたせんはありますか？"},
            ]},
        ],
    }
    k14_v3_story = {
        "stage": "script", "issue": 996, "date": "2026-12-28",
        "title": "四国と九州の間はたった「14キロ」しかないのに…なぜ橋も海底トンネルも1本も存在しないのか？",
        "source": "国土地理院 沿岸海域地形図・海上保安庁水路データ", "style": "chiri",
        "kicker": "日本の地図ミステリー",
        "masthead": "四国と九州はたった14キロ\nなぜ橋もトンネルもない？",
        "keywords": ["14キロ", "450メートル", "東京タワー", "中央構造線"],
        "pace": {"speed": 1.21, "line_pause": 0.05, "scene_pause": 0.11}, "voice": 2.4,
        "fx": {"motion": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/chiri-pulse-discovery.mp3", "wiki:豊予海峡"],
        "music": {"pick": "1-1", "volume": 0.24},
        "chiri": {
            "canvases": {"houyo": {"box": [131.5, 32.9, 132.7, 33.7], "z": 9, "source": "gsi"}},
            "polygons": {"ehime": {"pref": "愛媛県", "color": "#ff9f0a"}, "oita": {"pref": "大分県", "color": "#38bdf8"}},
        },
        "scenes": [
            {"label": "14kmの空白", "map": {"canvas": "houyo", "from": [132.02, 33.28, 120.0], "to": [132.02, 33.28, 52.0], "zoom_curve": "hook_slam",
             "layers": [{"poly": "ehime"}, {"poly": "oita"}], "impact": {"kind": "danger_circle", "at": [132.02, 33.28], "big": "橋ゼロ", "sub": "わずか14km"}},
             "lines": [{"text": "四国と九州の間はたった14キロしかないのに、なぜ橋もトンネルも1本もないのか？", "say": "しこくときゅうしゅうのあいだはたったじゅうよんキロしかないのに、なぜはしもトンネルもいっぽんもないのか？"},
                       {"text": "本州と四国の間には巨大な橋が3本も架かっているのに、ここだけは完全に途切れています。", "say": "ほんしゅうとしこくのあいだにはきょだいなはしがさんぼんもかかっているのに、ここだけはかんぜんにとぎれています。"}]},
            {"label": "佐田岬と佐賀関", "value": "手を伸ばせば届く距離", "headline": "愛媛・佐田岬と大分・佐賀関のわずか14km",
             "map": {"canvas": "houyo", "from": [132.02, 33.28, 52.0], "to": [132.02, 33.28, 34.0], "layers": [{"poly": "ehime"}, {"poly": "oita"}]},
             "lines": [{"text": "地図を拡大すると、愛媛県の細長い佐田岬と大分県の佐賀関が今にもくっつきそうに迫っています。", "say": "ちずをかくだいすると、えひめけんのほそながいさだみさきとおおいたけんのさがのせきがいまにもくっつきそうにせまっています。"},
                       {"text": "晴れた日には肉眼で対岸の街並みがはっきり見えるほど近い場所です。", "say": "はれたひにはにくがんでたいがんのまちなみがはっきりみえるほどちかいばしょです。"}]},
            {"label": "海底450mの崖", "value": "東京タワーが沈む深さ", "headline": "水深450mの巨大海釜が橋脚を拒む",
             "map": {"canvas": "houyo", "from": [132.02, 33.28, 34.0], "to": [132.02, 33.28, 30.0], "layers": [{"poly": "ehime"}, {"poly": "oita"}],
                     "cross_section": {"title": "豊予海峡の海底断面", "points": [[0, 0], [4, -195], [9, -450], [14, 0]], "marker": {"depth": -333, "label": "東京タワー (-333m)"}}},
             "lines": [{"text": "最大の理由は、海の底にあります。", "say": "さいだいのりゆうは、うみのそこにあります。"},
                       {"text": "実は海底が深さ450メートルもの巨大な谷になっているのです。", "say": "じつはかいていがふかさよんひゃくごじゅうメートルものきょだいなたにになっているのです。"},
                       {"text": "高さ333メートルの東京タワーが丸ごと沈む深さで、橋の柱が立ちません。", "say": "たかささんびゃくさんじゅうさんメートルのとうきょうタワーがまるごとしずむふかさで、はしのはしらがたちません。"}]},
            {"label": "なぜ深いか", "value": "1日2回の猛烈な潮流", "headline": "関サバ・関アジを育む時速13kmの激流",
             "map": {"canvas": "houyo", "from": [132.02, 33.28, 30.0], "to": [132.02, 33.28, 40.0], "layers": [{"poly": "ehime"}, {"poly": "oita"}]},
             "lines": [{"text": "狭い14キロの隙間に海水が押し寄せ、激流が海底を削りました。", "say": "せまいじゅうよんキロのすきまにかいすいがおしよせ、げきりゅうがかいていをけずりました。"},
                       {"text": "この速い潮のおかげで、最高級の関サバや関アジが育ちます。", "say": "このはやいしおのおかげで、さいこうきゅうのせきサバやせきアジがそだちます。"}]},
            {"label": "海底トンネルは", "value": "日本最大の活断層", "headline": "中央構造線が海峡の真下を直撃",
             "lines": [{"text": "では海底トンネルを掘ればいいと思うかもしれません。", "say": "ではかいていトンネルをほればいいとおもうかもしれません。"},
                       {"text": "ところが真下には巨大活断層「中央構造線」が走っています。", "say": "ところがましたにはきょだいかつだんそうちゅうおうこうぞうせんがはしっています。"},
                       {"text": "深さ450メートルを潜るには40キロもの長い坂道が必要です。", "say": "ふかさよんひゃくごじゅうメートルをもぐるにはよんじゅっキロものながいさかみちがひつようです。"}]},
            {"label": "建設費", "value": "総工費は数兆円の壁", "headline": "フェリー70分が担う海の国道197号",
             "map": {"canvas": "houyo", "from": [132.02, 33.28, 40.0], "to": [132.02, 33.28, 60.0], "layers": [{"poly": "ehime"}, {"poly": "oita"}]},
             "lines": [{"text": "建設費は数兆円にのぼり、採算が取れないと判断されました。", "say": "けんせつひはすうちょうえんにのぼり、さいさんがとれないとはんだんされました。"},
                       {"text": "現在は海の国道197号としてフェリーが70分で結んでいます。", "say": "げんざいはうみのこくどうひゃくきゅうじゅうななごうとしてフェリーがななじゅっぷんでむすんでいます。"}]},
            {"label": "議論", "value": "もし繋がれば15分", "headline": "四国新幹線構想の最大の鍵",
             "map": {"canvas": "houyo", "from": [132.02, 33.28, 60.0], "to": [132.02, 33.28, 95.0], "layers": [{"poly": "ehime"}, {"poly": "oita"}]},
             "lines": [{"text": "もし新幹線トンネルが通れば、大分と松山はたった15分です。", "say": "もししんかんせんトンネルがとおれば、おおいたとまつやまはたったじゅうごふんです。"},
                       {"text": "あなたの県にも「近いのに繋がっていない場所」はありますか？", "say": "あなたのけんにもちかいとにつながっていないばしょはありますか？".replace("ちかいとに", "ちかいのに")}]},
        ],
    }

    checks.append((
        b4_safe_ok
        and not custom.validate(dict(k12_v3_story), name="2026-12-28-kenh12-otona-iroki")
        and not custom.validate(dict(k13_v3_story), name="2026-12-28-kenh13-kyorikan")
        and not custom.validate(dict(k14_v3_story), name="2026-12-28-kenh14-houyo")
        and any("music.volume" in p for p in custom.kotoba_problems({
            **k13_v3_story, "music": {"pick": "1-1", "volume": 0.68},
        }))
        and any("marital/in-law family topic" in p for p in custom.kotoba_problems({
            **k13_v3_story, "title": "50代で夫が一瞬で冷める義母との距離感",
        }))
        and any("AI lyrical/essay cliché" in p for p in custom.chiri_problems({
            **k14_v3_story,
            "scenes": [*k14_v3_story["scenes"][:-1], {**k14_v3_story["scenes"][-1], "lines": [
                {"text": "その歴史がくっきりと刻まれているのです。", "say": "そのれきしがくっきりときざまれているのです。"},
            ]}],
        }))
        and any("sleepy classical Bach" in p for p in custom.chiri_problems({
            **k14_v3_story, "searches": ["music:file:stories/media/music/bach-prelude-c-warm.mp3"],
        })),
        "Batch 4 locks K12 kotoba Open-Book Safe-Zone, K13 otona v3.0 Editorial Washi, and K14 chiri v3.0 + cross_section Safe-Zone",
    ))

    # 26/12/2026 Universal 14-Channel Script Craft Gates (script_craft_problems: NHK counter sandhi, 0 duplicate padding, <=4 ending streak, complete listicles)
    checks.append((
        any("こうし" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "magazine",
            "scenes": [{"lines": [{"text": "4人の皇子を育て上げた。", "say": "よにんのおうじをそだてあげた。"}]}],
        }))
        and any("さんびゃく" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "tabi",
            "scenes": [{"lines": [{"text": "時速300キロで走る。", "say": "じそくさんひゃくキロではしる。"}]}],
        }))
        and any("ついたち" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "magazine",
            "scenes": [{"lines": [{"text": "8月1日の朝だった。", "say": "はちがついちにちのあさだった。"}]}],
        }))
        and any("よっか" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "magazine",
            "scenes": [{"lines": [{"text": "4日間死守した。", "say": "よんにちかんししゅした。"}]}],
        }))
        and any("breathless run-on" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "kagaku",
            "scenes": [{"lines": [{"text": "朝、昼、夕方、夜、深夜までずっと揺れ続けました。", "say": "あさ、ひる、ゆうがた、よる、しんやまでずっとゆれつづけました。"}]}],
        }))
        and any("duplicate spoken line" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "kagaku",
            "scenes": [{"lines": [
                {"text": "太陽の直径は月の約400倍あります。", "say": "たいようのちょっけいはつきのやくよんひゃくばいあります。"},
                {"text": "太陽の直径は月の約400倍あります。", "say": "たいようのちょっけいはつきのやくよんひゃくばいあります。"},
            ]}],
        }))
        and any("robotic cadence" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "kagaku",
            "scenes": [{"lines": [
                {"text": f"わずか{i}秒後に空気が消えていきます。", "say": "わずかにくうきがきえていきます。"}
                for i in range(1, 6)
            ]}],
        }))
        and any("skips item(s) [2, 4]" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "kotoba", "title": "夫が冷める行動TOP5",
            "scenes": [
                {"lines": [{"text": "特に第1位は要注意です。", "say": "とくにだいいちいはようちゅういです。"}]},
                {"lines": [
                    {"text": "第5位は挨拶がないことです。", "say": "だいごいはあいさつがないことです。"},
                    {"text": "第3位はダメ出しすることです。", "say": "だいさんいはダメだしすることです。"},
                    {"text": "第1位は人前で見下すことです。", "say": "だいいちいはひとまえでみくだすことです。"},
                ]},
            ],
        }))
        and any("countdown order broken" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "shoku", "title": "危険な食品ワースト3選",
            "scenes": [
                {"lines": [{"text": "裏面の危険な食品ワースト3選。", "say": "うらめんのきけんなしょくひんワーストさんせん。"}]},
                {"lines": [
                    {"text": "第1位は偽物のチーズです。", "say": "だいいちいはにせもののチーズです。"},
                    {"text": "第2位は発酵なしキムチです。", "say": "だいにいははっこうなしキムチです。"},
                    {"text": "第3位は調味梅干しです。", "say": "だいさんいはちょうみうめぼしです。"},
                ]},
            ],
        }))
        and any("<= 60 moras" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "chiri",
            "scenes": [{"lines": [{"text": "長い導入", "say": "あ" * 64}]}],
        }))
        and any("anti-bloat viral retention ceiling" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "kagaku",
            "scenes": [{"lines": [{"text": f"文{i}です。" + "あ" * 35, "say": "あ" * 52} for i in range(20)]}],
        }))
        and any("semantic repetition" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "tabi",
            "scenes": [
                {"lines": [{"text": "飛行機のタイヤには普通の空気ではなく純度99%の窒素が入っています。", "say": "ひこうきのタイヤにはふつうのくうきではなくじゅんどきゅうじゅうきゅうパーセントのちっそがはいっています。"}]},
                {"lines": [{"text": "飛行機のタイヤに普通の空気が入っていない理由を知っていますか？", "say": "ひこうきのタイヤにふつうのくうきがはいっていないりゆうをしっていますか？"}]},
            ],
        }))
        and any("empty teaser/engagement-bait" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "ura",
            "scenes": [{"lines": [{"text": "本当に残酷なのはここからだ。", "say": "ほんとうにざんこくなのはここからだ。"}]}],
        }))
        and any("hollow exclamation cliché" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "tabi",
            "scenes": [{"lines": [{"text": "さらに驚くべきことに床下に隠し通路があります。", "say": "さらにおどろくべきことにゆかしたにかくしつうろがあります。"}]}],
        }))
        and any('overused AI filler "実は"' in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "chiri",
            "scenes": [{"lines": [
                {"text": "実は長崎県が一番長いのです。", "say": "じつはながさきけんがいちばんながいのです。"},
                {"text": "実は島が971もあります。", "say": "じつはしまがきゅうひゃくななじゅういちもあります。"},
                {"text": "実は北海道を超えています。", "say": "じつはほっかいどうをこえています。"},
            ]}],
        }))
        and any("flat wall-of-prose cadence" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "tabi",
            "scenes": [{"lines": [
                {"text": f"この{i}番目の段落はすべての文が同じ長さで単調に続くニュース原稿のような文章です。", "say": "このだんらくはすべてのぶんがおなじながさでたんちょうにつづくぶんしょうです。"}
                for i in range(1, 13)
            ]}],
        }))
        and any("textbook-essay phrase" in p for p in custom.script_craft_problems({
            "date": "2026-12-28", "style": "tabi",
            "scenes": [{"lines": [{"text": "小さな穴にも航空工学の安全思想が詰まっているのです。", "say": "ちいさなあなにもこうくうこうがくのあんぜんしそうがつまっているのです。"}]}],
        })),
        "Universal 14-channel script_craft_problems locks NHK counter/Imperial sandhi, 0 copy-paste lines, <=4 ending streak, and 1..N monotonic listicles",
    ))

    # 28/12/2026 Channel 1 ("magazine" v4.1, date >= 2026-12-30 only — zero impact on <= 2026-12-29 active renders):
    # NHK month sandhi (4月/7月/9月), expanded Imperial dictionary, anti-headline dialogue spoiler, 0.0s hook context anchor,
    # 100% consistent narrator 文体統一, and <= 545-char / <= 675-mora 1.16x retention ceiling.
    k01_v41_base = {
        **k01_mag_story,
        "date": "2026-12-30",
        "pace": {"speed": 1.16, "line_pause": 0.20, "scene_pause": 0.34},
        "scenes": [
            {
                "era": "昭和60年3月・戦火のテヘラン",
                "headline": "攻撃開始まで残りわずか\n空港に取り残された215名の日本人",
                "lines": [
                    {"text": "「48時間後にイラン上空の飛行機を撃ち落とす！」", "say": "「よんじゅうはちじかんごにイランじょうくうのひこうきをうちおとす！」", "quote": True},
                    {"text": "昭和60年3月、戦火のテヘラン空港に日本人215名が取り残された。", "say": "しょうわろくじゅうねんさんがつ、せんかのテヘランくうこうににほんじんにひゃくじゅうごめいがとりのこされた。"},
                    {"text": "各国が自国民だけを乗せて脱出する中、日本の救援機は飛べなかった。", "say": "かっこくがじこくみんだけをのせてだっしゅつするなか、にほんのきゅうえんきはとべなかった。"},
                ],
            },
            {
                "era": "期限1時間前の滑走路",
                "headline": "自国民500人を陸路へ回し\n日本人を最優先した2機のトルコ機",
                "lines": [
                    {"text": "期限の1時間前、絶望の滑走路へ2機のトルコ航空機が舞い降りた。", "say": "きげんのいちじかんまえ、ぜつぼうのかっそうろへにきのトルコこうくうきがまいおりた。"},
                    {"text": "現地に残るトルコ人500人は陸路を選び、日本人に座席を譲ったのである。", "say": "げんちにのこるトルコじんごひゃくにんはりくろをえらび、にほんじんにざせきをゆずったのである。"},
                    {"text": "なぜ他国の旅客機が、命がけで日本人を優先したのか。", "say": "なぜたこくのりょかくきが、いのちがけでにほんじんをゆうせんしたのか。"},
                ],
            },
            {
                "era": "明治23年9月・和歌山県串本沖",
                "headline": "台風の大島沖で座礁した軍艦と\n非常食を差し出した貧しい漁村",
                "lines": [
                    {"text": "理由は95年前、明治23年9月の和歌山県串本沖にあった。", "say": "りゆうはきゅうじゅうごねんまえ、めいじにじゅうさんねんくがつのわかやまけんくしもとおきにあった。"},
                    {"text": "台風でトルコ軍艦エルトゥールル号が座礁し、500名超が荒波へ消えた。", "say": "たいふうでトルコぐんかんエルトゥールルごうがざしょうし、ごひゃくめいちょうがあらなみへきえた。"},
                    {"text": "貧しい大島の漁民は非常食をすべて出し、肌で生存者69名を温め抜いた。", "say": "まずしいおおしまのぎょみんはひじょうしょくをすべてだし、はだでせいぞんしゃろくじゅうきゅうめいをあたためぬいた。"},
                ],
            },
            {
                "era": "明治天皇と昭憲皇太后の即断",
                "headline": "宮中から現地へ急派された医師団と\n帝国海軍2隻による本国送還",
                "lines": [
                    {"text": "明治天皇はただちに医師団を派遣され、昭憲皇太后も義援金を贈られた。", "say": "めいじてんのうはただちにいしだんをはけんされ、しょうけんこうたいごうもぎえんきんをおくられた。"},
                    {"text": "さらに生存者を日本の軍艦『比叡』と『金剛』に乗せ、祖国まで送り届けたのだ。", "say": "さらにせいぞんしゃをにほんのぐんかん「ひえい」と「こんごう」にのせ、そこくまでおくりとどけたのだ。", "quote": True},
                ],
            },
            {
                "era": "教科書に刻まれた95年間",
                "headline": "親から子へ語り継がれた恩義と\nオザル首相が下した決断",
                "lines": [
                    {"text": "トルコはこの恩義を小学校の教科書に載せ、95年間語り継いできた。", "say": "トルコはこのおんぎをしょうがっこうのきょうかしょにのせ、きゅうじゅうごねんかんかたりついできた。"},
                    {"text": "だからこそテヘラン危機の夜、オザル首相は迷わず救出を命じたのである。", "say": "だからこそテヘランききのよる、オザルしゅしょうはまよわずきゅうしゅつをめいじたのである。"},
                ],
            },
            {
                "era": "時を超えた恩返し",
                "headline": "世界中が胸を打たれた\n駐日トルコ大使の静かな返答",
                "lines": [
                    {"text": "理由を問われた駐日トルコ大使は、ただ静かにこう語っている。", "say": "りゆうをとわれたちゅうにちトルコたいしは、ただしずかにこうかたっている。"},
                    {"text": "「エルトゥールル号の恩を、私たちはただお返ししただけです」", "say": "「エルトゥールルごうのおんを、わたしたちはただおかえししただけです」"},
                ],
            },
        ],
    }
    checks.append((
        not custom.k1_safety_problems(dict(k01_v41_base), extra_text=k01_valid_cap)
        and not custom.k1_safety_problems({**k01_v41_base, "kicker": "政治家の決断"}, extra_text=k01_valid_cap)
        and not custom.k1_safety_problems({**k01_v41_base, "kicker": "日本政治秘話"}, extra_text=k01_valid_cap)
        and any("scene 1 era" in p for p in custom.k1_safety_problems({
            **k01_v41_base, "date": "2026-12-31",
            "scenes": [{**k01_v41_base["scenes"][0], "era": ""}, *k01_v41_base["scenes"][1:]],
        }))
        and not custom.script_craft_problems(dict(k01_v41_base), name="2026-12-30-kenh01-ertugrul")
        # 2026-12-28 & 2026-12-29 stories remain 100% exempt from v4.1 month-sandhi & headline-spoiler gates
        and not custom.script_craft_problems({
            "date": "2026-12-29", "style": "magazine",
            "scenes": [{"lines": [{"text": "昭和37年7月に就任した。", "say": "しょうわさんじゅうななねんなながつにしゅうにんした。"}]}],
        })
        and any("しちがつ" in p for p in custom.script_craft_problems({
            "date": "2026-12-30", "style": "magazine",
            "scenes": [{"lines": [{"text": "昭和37年7月に就任した。", "say": "しょうわさんじゅうななねんなながつにしゅうにんした。"}]}],
        }))
        and any("しがつ" in p for p in custom.script_craft_problems({
            "date": "2026-12-30", "style": "magazine",
            "scenes": [{"lines": [{"text": "昭和2年4月の朝だった。", "say": "しょうわにねんよんがつのあさだった。"}]}],
        }))
        and any("くがつ" in p for p in custom.script_craft_problems({
            "date": "2026-12-30", "style": "magazine",
            "scenes": [{"lines": [{"text": "明治23年9月の嵐だった。", "say": "めいじにじゅうさんねんきゅうがつのあらしだった。"}]}],
        }))
        and any("contextless anonymous dialogue" in p for p in custom.k1_safety_problems({
            **k01_v41_base,
            "title": "「その辺に置いておけ！」天皇陛下の贈り物を床に置かせたマッカーサーと白洲次郎",
            "scenes": [{
                **k01_v41_base["scenes"][0],
                "lines": [{"text": "「ああ、その辺の床にでも置いておいてくれ」", "say": "「ああ、そのへんのゆかにでもおいておいてくれ」", "quote": True}, *k01_v41_base["scenes"][0]["lines"][1:]],
            }, *k01_v41_base["scenes"][1:]],
        }))
        and any("repeating spoken dialogue" in p for p in custom.k1_safety_problems({
            **k01_v41_base,
            "scenes": [*k01_v41_base["scenes"][:5], {
                **k01_v41_base["scenes"][5],
                "headline": "「エルトゥールル号の恩を」\n駐日トルコ大使の返答",
            }],
        }))
        and any("文体統一" in p for p in custom.k1_safety_problems({
            **k01_v41_base,
            "scenes": [*k01_v41_base["scenes"][:4], {
                **k01_v41_base["scenes"][4],
                "lines": [
                    {"text": "トルコはこの恩義を小学校の教科書に載せ、長く語り継いできました。", "say": "トルコはこのおんぎをしょうがっこうのきょうかしょにのせ、ながくかたりついできました。"},
                    k01_v41_base["scenes"][4]["lines"][1],
                ],
            }, k01_v41_base["scenes"][5]],
        }))
        and any("こうじゅんこうごう" in p for p in custom.k1_safety_problems({
            **k01_v41_base,
            "scenes": [*k01_v41_base["scenes"][:3], {
                **k01_v41_base["scenes"][3],
                "lines": [
                    {"text": "香淳皇后も深く心を寄せられた。", "say": "こうじゅんこうたいごうもふかくこころをよせられた。"},
                    k01_v41_base["scenes"][3]["lines"][1],
                ],
            }, *k01_v41_base["scenes"][4:]],
        }))
        and any("0.0s hook picture must show a real person or crowd" in p for p in custom.k1_safety_problems({
            **k01_v41_base,
            "stage": "render",
            "searches": [*k01_v41_base["searches"], "wiki:二百円紙幣 => blank banknote"],
            "scenes": [{
                **k01_v41_base["scenes"][0],
                "photo": [{"pick": "9-1", "fit": "contain", "depth": False, "move": "push-in"}, {"pick": "2-1", "move": "push-in"}],
            }, *[{**sc, "photo": [{"pick": "2-1", "move": "push-in"}, {"pick": "3-1", "move": "pull-back"}, {"pick": "4-1", "move": "push-in"}]} for sc in k01_v41_base["scenes"][1:]]],
        })),
        "Channel 1 v4.1 (date >= 2026-12-30) locks NHK month/Imperial readings, anti-headline dialogue spoilers, 0.0s human-hook & context anchor & narrator 文体統一 without touching <= 2026-12-29 stories",
    ))

    # 28/12/2026 Channel 2 ("kagaku" v4.1, date >= 2026-12-30 + render.py punch/cover refinements):
    # - _kagaku_v4_split_clause never strands adnominal 「の」 (e.g. 「7人の」 | 「前で...」 -> 「スローティンは」 | 「7人の前で...」).
    # - _kagaku_v4_punch_layer strips trailing 「。、，」 at draw time while keeping caption_chunks() intact for voice.py.
    # - draw_kagaku_v4_cover fits rows inside <= 736px (x = 172..908 < 920 Safe-Zone).
    # - kagaku_problems (>= 2026-12-30) locks @holermen 1.08-1.15x pace + pauses, 100% 常体 narrator, 1-line Scene 1 hook,
    #   explicit 2-3 row <=9-char masthead, and <=520-char / <=640-mora 1.11x retention ceiling.
    render_mod.use_style("kagaku")
    k02_split_demo = render_mod.caption_chunks("1946年、物理学者スローティンは7人の前で金属の半球を被せていた。")
    k02_no_stranded_no = not any(c.replace("\n", "").strip().endswith("7人の") for c in k02_split_demo)
    k02_v41_base = {
        "stage": "script",
        "date": "2026-12-30",
        "title": "深宇宙から72秒間だけ届き二度と繰り返されない怪電波…天文学者が赤ペンで囲んだ「Wow! シグナル」の謎",
        "masthead": "深宇宙から届いた\n72秒の怪電波\n「Wow!」の謎",
        "source": "オハイオ州立大学ビッグイヤー電波望遠鏡観測記録",
        "style": "kagaku",
        "kicker": "宇宙の未解明ミステリー",
        "keywords": ["72秒", "30倍", "6EQUJ5", "1420メガヘルツ"],
        "pace": {"speed": 1.11, "line_pause": 0.26, "scene_pause": 0.44},
        "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "face": True, "enhance": True},
        "searches": [
            "music:file:stories/media/music/kagaku-scifi-tension.mp3",
            "wiki:File:Wow signal.jpg",
            "video:nasa:Milky Way Sagittarius starfield",
            "video:nasa:Deep Space Network radio antenna",
        ],
        "music": {"pick": "1-1", "volume": 0.36},
        "scenes": [
            {"label": "導入", "lines": [{"text": "深宇宙から72秒だけ届き、二度と鳴らない謎の電波。", "say": "しんうちゅうからななじゅうにびょうだけとどき、にどとならないなぞのでんぱ。", "quote": True}]},
            {"label": "6EQUJ5", "lines": [
                {"text": "1977年8月、米国の電波望遠鏡が異常な信号を捉えた。", "say": "せんきゅうひゃくななじゅうななねんはちがつ、べいこくのでんぱぼうえんきょうがいじょうなしんごうをとらえた。"},
                {"text": "宇宙の雑音の30倍という強度が、72秒間だけ続いたのである。", "say": "うちゅうのざつおんのさんじゅうばいというきょうどが、ななじゅうにびょうかんだけつづいたのである。"},
                {"text": "記録紙の「6EQUJ5」を赤ペンで囲み、学者は「ワオ！」と書き残した。", "say": "きろくしのシックスイーキュージェイファイブをあかペンでかこみ、がくしゃはワオとかきのこした。"},
            ]},
            {"label": "1420MHz", "lines": [
                {"text": "背筋が凍るのは、その電波が選んだ「1420メガヘルツ」という周波数だ。", "say": "せすじがこおるのは、そのでんぱがえらんだせんよんひゃくにじゅうメガヘルツというしゅうはすうだ。"},
                {"text": "宇宙に最も多い水素の周波数で、地球上の通信では使用が禁じられている。", "say": "うちゅうにもっともおおいすいそのしゅうはすうで、ちきゅうじょうのつうしんではしようがきんじられている。"},
                {"text": "地球の混線ではありえない、知的生命体が選ぶ合図そのものだった。", "say": "ちきゅうのこんせんではありえない、ちてきせいめいたいがえらぶあいずそのものだった。"},
            ]},
            {"label": "72秒の一致", "lines": [
                {"text": "さらに不気味なのが、信号が途切れるまでの「72秒」という時間である。", "say": "さらにぶきみなのが、しんごうがとぎれるまでのななじゅうにびょうというじかんである。"},
                {"text": "固定望遠鏡が自転で空の1点を追える限界が、ぴったり72秒だった。", "say": "こていぼうえんきょうがじてんでそらのいってんをおえるげんかいが、ぴったりななじゅうにびょうだった。"},
                {"text": "発信源は人工衛星ではなく、遥か彼方の「いて座」の暗闇で静止していた。", "say": "はっしんげんはじんこうえいせいではなく、はるかかなたのいてざのくらやみでせいししていた。"},
            ]},
            {"label": "沈黙", "lines": [
                {"text": "世界中の学者が同じ座標へ100回以上も望遠鏡を向け、捜索を続けた。", "say": "せかいじゅうのがくしゃがおなじざひょうへひゃっかいいじょうもぼうえんきょうをむけ、そうさくをつづけた。"},
                {"text": "そこには惑星も恒星もない、何もない虚空が広がっているだけ。", "say": "そこにはわくせいもこうせいもない、なにもないこくうがひろがっているだけ。"},
                {"text": "自然現象なら必ず繰り返すはずの電波は、二度と観測されなかった。", "say": "しぜんげんしょうならかならずくりかえすはずのでんぱは、にどとかんそくされなかった。"},
            ]},
            {"label": "50年の謎", "lines": [
                {"text": "あれから約50年、NASAの最新観測でも正体は謎のままだ。", "say": "あれからやくごじゅうねん、ナサのさいしんかんそくでもしょうたいはなぞのままだ。"},
                {"text": "暗闇の向こうから、誰かが一度だけこちらを照らしたのだろうか？", "say": "くらやみのむこうから、だれかがいちどだけこちらをてらしたのだろうか？"},
            ]},
        ],
    }
    render_mod.use_style("news")
    checks.append((
        k02_no_stranded_no
        and not custom.kagaku_problems(dict(k02_v41_base))
        and not custom.script_craft_problems(dict(k02_v41_base), name="2026-12-30-kenh02-wow-signal")
        and any("1.08–1.15" in p for p in custom.kagaku_problems({**k02_v41_base, "pace": {"speed": 1.25, "line_pause": 0.04, "scene_pause": 0.10}}))
        and any("masthead" in p for p in custom.kagaku_problems({**k02_v41_base, "masthead": ""}))
        and any("<= 9 chars/row" in p for p in custom.kagaku_problems({**k02_v41_base, "masthead": "偶然で片付けるにはあまりに\n謎すぎる天体"}))
        and any("single crisp 0.0s hook line" in p for p in custom.kagaku_problems({
            **k02_v41_base,
            "scenes": [{
                **k02_v41_base["scenes"][0],
                "lines": [*k02_v41_base["scenes"][0]["lines"], {"text": "余計な前置きである。", "say": "よけいなまえおきである。"}],
            }, *k02_v41_base["scenes"][1:]],
        }))
        and any("100% 常体 narrator" in p for p in custom.kagaku_problems({
            **k02_v41_base,
            "scenes": [*k02_v41_base["scenes"][:5], {
                **k02_v41_base["scenes"][5],
                "lines": [
                    {"text": "あれから約50年、正体は謎のままです。", "say": "あれからやくごじゅうねん、しょうたいはなぞのままです。"},
                    k02_v41_base["scenes"][5]["lines"][1],
                ],
            }],
        }))
        and any("まとめ落ち禁止" in p for p in custom.kagaku_problems({
            **k02_v41_base,
            "scenes": [*k02_v41_base["scenes"][:5], {
                **k02_v41_base["scenes"][5],
                "lines": [
                    {"text": "つまりこの電波は、今も宇宙の謎なのである。", "say": "つまりこのでんぱは、いまもうちゅうのなぞなのである。"},
                    k02_v41_base["scenes"][5]["lines"][1],
                ],
            }],
        }))
        and any("> 34 chars essay question" in p for p in custom.kagaku_problems({
            **k02_v41_base,
            "scenes": [*k02_v41_base["scenes"][:5], {
                **k02_v41_base["scenes"][5],
                "lines": [
                    k02_v41_base["scenes"][5]["lines"][0],
                    {"text": "なぜ生命に欠かせないこの物質だけが、これほど都合よく物理法則を破っているのだろうか？", "say": "なぜせいめいにかかせないこのぶっしつだけが、これほどつごうよくぶつりほうそくをやぶっているのだろうか？"},
                ],
            }],
        })),
        "Channel 2 v4.1 (date >= 2026-12-30) locks @holermen 1.11x pace, 100% 常体 narrator, <=9-char masthead, 1-line hook, anti-まとめ落ち climax & no-stranded-の chunking",
    ))

    # 131. Channel 3 ('jintai' v4.2, date >= 2026-12-30): Safe-Zone < 920px sticker subtitles, intact post-numeric modifiers,
    # 1.15x bio-pulse pace + BGM lock, 1-line hook + non-spoiling curiosity masthead, 文体統一, anti-ら抜き言葉 & anti-まとめ落ち.
    render_mod.use_style("jintai")
    k03_chunks_num = render_mod.caption_chunks("英ラフバラ大学の研究で、女性の脳は男性より20分多く睡眠が必要です。")
    k03_chunks_90 = render_mod.caption_chunks("休日に平日より90分以上長く眠る人も、完全な危険信号です。")
    k03_chunks_stub = render_mod.caption_chunks("日本でこの気絶睡眠が多いのは、実は男性ではなく女性です。")
    k03_sub_img, _ = render_mod._jintai_v4_sub_layer("20分多く睡眠が必要です。", ("20分",))
    k03_sub_bb = k03_sub_img.getbbox()
    render_mod.use_style("news")
    k03_v42_base = {
        "stage": "script",
        "issue": 9903,
        "date": "2026-12-30",
        "title": "好きな人の隣で眠くなるのは退屈ではなく「遺伝子レベル」の相性…ドキドキを超える脳とお腹の信頼サイン",
        "masthead": "好きな人の隣で眠くなる\n実は脳が「〇〇」したサイン",
        "source": "スイス・ベルン大学HLA遺伝子嗅覚実験・カナダUBC 155名パートナー臭睡眠研究・自律神経生理学",
        "style": "jintai",
        "kicker": "睡眠と男女の科学",
        "keywords": ["警戒解除", "ドキドキ", "オキシトシン", "副交感神経", "HLA遺伝子", "2%", "9分"],
        "pace": {"speed": 1.15, "line_pause": 0.22, "scene_pause": 0.38},
        "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": [
            "music:file:stories/media/music/chiri-pulse-discovery.mp3",
            "file:stories/media/2026-12-30-kenh03-sukinahito/shot_01.mp4",
            "file:stories/media/2026-12-30-kenh03-sukinahito/shot_02.mp4",
        ],
        "music": {"pick": "1-1", "volume": 0.34},
        "scenes": [
            {"label": "警戒解除", "lines": [{"text": "好きな人の隣で急に眠くなるのは、退屈ではなく脳が「警戒解除」した証拠だ。", "say": "すきなひとのとなりできゅうにねむくなるのは、たいくつではなくのうがけいかいかいじょしたしょうこだ。", "quote": True}]},
            {"label": "ドキドキの正体", "lines": [
                {"text": "恋をして胸がドキドキするのは、実は脳が相手をまだ警戒している反応だ。", "say": "こいをしてむねがドキドキするのは、じつはのうがあいてをまだけいかいしているはんのうだ。"},
                {"text": "交感神経が戦闘モードに入り、心拍を上げて脳がブレーキを握っている。", "say": "こうかんしんけいがせんとうモードにはいり、しんぱくをあげてのうがブレーキをにぎっている。"},
                {"text": "本当に気を許せない人の前では、人間の脳は絶対に眠れない。", "say": "ほんとうにきをゆるせないひとのまえでは、にんげんののうはぜったいにねむれない。"},
            ]},
            {"label": "オキシトシン", "lines": [
                {"text": "だが脳が「絶対安全」と判定した相手の隣だけ、緊急ブレーキが外れる。", "say": "だがのうがぜったいあんぜんとはんていしたあいてのとなりだけ、きんきゅうブレーキがはずれる。"},
                {"text": "愛情ホルモン「オキシトシン」が出て、一気に副交感神経へ切り替わるのだ。", "say": "あいじょうホルモンオキシトシンがでて、いっきにふくこうかんしんけいへきりかわるのだ。"},
                {"text": "心拍と血圧がスッと落ち、隠れていた疲れが猛烈な眠気として押し寄せる。", "say": "しんぱくとけつあつがスッとおち、かくれていたつかれがもうれつなねむけとしておしよせる。"},
            ]},
            {"label": "お腹が鳴る理由", "lines": [
                {"text": "さらに同じ相手の隣で、「お腹がギュルッと鳴る」現象もセットで起きる。", "say": "さらにおなじあいてのとなりで、おなかがギュルッとなるげんしょうもセットでおきる。"},
                {"text": "緊張で止まっていた胃腸の動きまで、副交感神経が再起動させるからだ。", "say": "きんちょうでとまっていたいちょうのうごきまで、ふくこうかんしんけいがさいきどうさせるからだ。"},
                {"text": "デート中にお腹が鳴るのは、恥ずかしいどころか心底安心しているサインだ。", "say": "デートちゅうにおなかがなるのは、はずかしいどころかしんそこあんしんしているサインだ。"},
            ]},
            {"label": "HLA遺伝子と匂い", "lines": [
                {"text": "しかも人間は「HLA遺伝子」の相性がいい相手の匂いほど、脳が深く休まる。", "say": "しかもにんげんはエイチエルエーいでんしのあいしょうがいいあいてのにおいほど、のうがふかくやすまる。"},
                {"text": "恋人のシャツの匂いだけで睡眠効率が2%上がり、深い睡眠も9分増えた。", "say": "こいびとのシャツのにおいだけですいみんこうりつがにパーセントあがり、ふかいすいみんもきゅうふんふえた。"},
                {"text": "特に女性は嗅覚と感情の中枢が近く、遺伝子が合う匂いで一気に眠くなる。", "say": "とくにじょせいはきゅうかくとかんじょうのちゅうすうがちかく、いでんしがあうにおいでいっきにねむくなる。"},
            ]},
            {"label": "遺伝子が選んだ相性", "lines": [
                {"text": "ドキドキする相手より、隣で寝落ちできる相手こそ遺伝子が選んだ相性だ。", "say": "ドキドキするあいてより、となりでねおちできるあいてこそいでんしがえらんだあいしょうだ。"},
                {"text": "あなたの隣ですぐ寝落ちする人は、今そばにいるだろうか？", "say": "あなたのとなりですぐねおちするひとは、いまそばにいるだろうか？"},
            ]},
        ],
    }
    checks.append((
        any("20分多く" in c for c in k03_chunks_num)
        and any("90分以上" in c for c in k03_chunks_90)
        and all(len(c.strip("、。")) > 4 for c in k03_chunks_stub)
        and k03_sub_bb is not None and k03_sub_bb[2] < 920
        and not custom.jintai_problems(dict(k03_v42_base))
        and not custom.script_craft_problems(dict(k03_v42_base), name="2026-12-30-kenh03-sukinahito")
        and any("bio-discovery pulse BGM" in p for p in custom.jintai_problems({
            **k03_v42_base,
            "searches": ["music:file:stories/media/music/kagaku-scifi-tension.mp3", *k03_v42_base["searches"][1:]],
        }))
        and any("1.12..1.18" in p for p in custom.jintai_problems({
            **k03_v42_base,
            "pace": {"speed": 1.25, "line_pause": 0.04, "scene_pause": 0.10},
        }))
        and any("spoils the 0.0s hook reveal" in p for p in custom.jintai_problems({
            **k03_v42_base,
            "masthead": "好きな人の隣で眠くなる\n実は脳が「警戒解除」したサイン",
        }))
        and any("single crisp 0.0s hook line" in p for p in custom.jintai_problems({
            **k03_v42_base,
            "scenes": [{
                **k03_v42_base["scenes"][0],
                "lines": [*k03_v42_base["scenes"][0]["lines"], {"text": "余計な2行目である。", "say": "よけいなにぎょうめである。"}],
            }, *k03_v42_base["scenes"][1:]],
        }))
        and any("文体統一" in p for p in custom.jintai_problems({
            **k03_v42_base,
            "scenes": [*k03_v42_base["scenes"][:5], {
                **k03_v42_base["scenes"][5],
                "lines": [
                    {"text": "隣でのあくびや寝落ちは、嘘をつけない信頼サインです。", "say": "となりでのあくびやねおちは、うそをつけないしんらいサインです。"},
                    k03_v42_base["scenes"][5]["lines"][1],
                ],
            }],
        }))
        and any("ら抜き言葉" in p for p in custom.jintai_problems({
            **k03_v42_base,
            "scenes": [*k03_v42_base["scenes"][:5], {
                **k03_v42_base["scenes"][5],
                "lines": [
                    k03_v42_base["scenes"][5]["lines"][0],
                    {"text": "あなたの隣ですぐ寝れる人は思い当たるだろうか？", "say": "あなたのとなりですぐねれるひとはおもいあたるだろうか？"},
                ],
            }],
        }))
        and any("まとめ落ち" in p for p in custom.jintai_problems({
            **k03_v42_base,
            "scenes": [*k03_v42_base["scenes"][:5], {
                **k03_v42_base["scenes"][5],
                "lines": [
                    {"text": "つまり隣での寝落ちは、脳の信頼サインなのだ。", "say": "つまりとなりでのねおちは、のうのしんらいサインなのだ。"},
                    k03_v42_base["scenes"][5]["lines"][1],
                ],
            }],
        })),
        "Channel 3 v4.2 (date >= 2026-12-30) locks <920px sticker Safe-Zone, intact numeric-modifier chunks, 1.15x bio-pulse BGM/pace, non-spoiling masthead, 文体統一, anti-ら抜き言葉 & anti-まとめ落ち",
    ))

    # 132. Channel 3 ('jintai' v4.2) visual VFX upgrade: _add_bio_pulse genuinely pulses Cyan/Coral-Red glowing organs
    # without drifting dark background pixels, and _jintai_v4_foot_veil protects cy=1382 sticker readability while leaving y<1080 clear.
    import numpy as np
    from tools import cinema_vfx
    vfx_probe = np.zeros((1920, 1080, 3), dtype=np.uint8)
    vfx_probe[:, :] = (8, 19, 32)            # dark slate background (#081320)
    vfx_probe[500:600, 400:500] = (30, 200, 225)   # glowing Cyan organ region
    vfx_probe[650:750, 400:500] = (210, 65, 55)    # glowing Coral-Red organ region
    p_peak_c = cinema_vfx._add_bio_pulse(vfx_probe, t=0.18 / 1.10, rng_seed=0)
    p_trough_c = cinema_vfx._add_bio_pulse(vfx_probe, t=0.78 / 1.10, rng_seed=0)
    p_peak_r = cinema_vfx._add_bio_pulse(vfx_probe, t=0.16 / 1.75, rng_seed=0)
    p_trough_r = cinema_vfx._add_bio_pulse(vfx_probe, t=0.78 / 1.75, rng_seed=0)
    cyan_delta = float(p_peak_c[520:580, 420:480, 2].mean()) - float(p_trough_c[520:580, 420:480, 2].mean())
    red_delta = float(p_peak_r[670:730, 420:480, 0].mean()) - float(p_trough_r[670:730, 420:480, 0].mean())
    bg_drift = abs(float(p_peak_c[100:200, 100:200].mean()) - float(p_trough_c[100:200, 100:200].mean()))
    j_veil = render_mod._jintai_v4_foot_veil()
    checks.append((
        cyan_delta >= 18.0
        and red_delta >= 18.0
        and bg_drift < 2.0
        and j_veil.getpixel((540, 800))[3] == 0
        and j_veil.getpixel((540, 1382))[3] >= 180,
        "Channel 3 v4.2 _add_bio_pulse pulses Cyan (66 BPM) & Coral-Red (105 BPM) organs while _jintai_v4_foot_veil shades y>=1080 behind cy=1382 subtitle",
    ))

    # 133. Channel 4 ('yasei' v4.1, date >= 2026-12-30): comma-safe & no-stranded-の 2-row wrapping, yellow loop ending restored,
    # 2-line masthead, 100% deadpan 常体 White Setup, anti-説明ツッコミ everyday metaphors, and anti-dead-gap Manzai tempo.
    from news import yasei as yasei_v41_mod
    k04_wrap_comma = yasei_v41_mod._wrap_two_rows("妖精ちゃう、\n地元のヤンキーやないかい！")
    k04_wrap_1line = yasei_v41_mod._wrap_two_rows("裏の生態バグりすぎやろ！")
    k04_v41_base = {
        "stage": "script",
        "issue": 9904,
        "date": "2026-12-30",
        "title": "ぬいぐるみみたいに短足なウォンバット、お尻で敵を潰して毎晩100個の「四角いフン」を積むカオスすぎる裏生態",
        "masthead": "ぬいぐるみみたいなウォンバット\n裏の生態ツッコミ所しかない！",
        "source": "豪タスマニア大学ウォンバット生態研究・2019年イグノーベル物理学賞",
        "style": "yasei",
        "kicker": "野生と深海の謎",
        "keywords": ["時速40キロ", "30キロ", "100個", "9メートル", "四角いフン"],
        "pace": {"speed": 1.16, "line_pause": 0.20, "scene_pause": 0.34},
        "voice": 2.4,
        "fx": {"motion": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/fluffing-a-duck.mp3", "video:wiki:Vombatus ursinus"],
        "music": {"pick": "1-1", "volume": 0.24},
        "scenes": [
            {"label": "短足40km", "lines": [
                {"text": "ウォンバットはぬいぐるみみたいに短足なくせに、本気を出すと時速40キロで爆走する。", "say": "ウォンバットはぬいぐるみみたいにたんそくなくせに、ほんきをだすとじそくよんじゅっキロでばくそうする。"},
                {"text": "体重30キロのずんぐり体型で、人間が全力で走っても絶対に追いつけない。", "say": "たいじゅうさんじゅっキロのずんぐりたいけいで、にんげんがぜんりょくではしってもぜったいにおいつけない。"},
                {"text": "その短い足でボルト並みに走るんかい！", "say": "そのみじかいあしでボルトなみにはしるんかい！", "yellow": True},
            ]},
            {"label": "お尻プレス", "lines": [
                {"text": "さらにヤバいのが戦い方で、敵に追われると巣穴へ逃げ込んでお尻で入口を塞ぐ。", "say": "さらにヤバいのがたたかいかたで、てきにおわれるとすあなへにげこんでおしりでいりぐちをふさぐ。"},
                {"text": "お尻は分厚い軟骨の盾になっており、噛みつかれても痛みを感じない。", "say": "おしりはぶあついなんこつのたてになっており、かみつかれてもいたみをかんじない。"},
                {"text": "そのままお尻を天井へ叩きつけ、侵入した肉食獣の頭を押し潰して撃退する。", "say": "そのままおしりをてんじょうへたたきつけ、しんにゅうしたにくしょくじゅうのあたまをおしつぶしてげきたいする。"},
                {"text": "お尻で頭カチ割る肉弾戦やん！", "say": "おしりであたまカチわるにくだんせんやん！", "yellow": True},
            ]},
            {"label": "四角いフン", "lines": [
                {"text": "極めつけはトイレ事情で、世界で唯一「サイコロ型の四角いフン」を出す。", "say": "きわめつけはトイレじじょうで、せかいでゆいいつサイコロがたのしかくいフンをだす。"},
                {"text": "長さ9メートルの腸が2週間かけて水分を絞り、毎晩80個から100個も量産する。", "say": "ながさきゅうメートルのちょうがにしゅうかんかけてすいぶんをしぼり、まいばんはちじっこからひゃっこもりょうさんする。"},
                {"text": "体の中に金型でも仕込んどるんかい！", "say": "からだのなかにかながたでもしこんどるんかい！", "yellow": True},
            ]},
            {"label": "岩の上に積む", "lines": [
                {"text": "しかも出しっぱなしではなく、縄張りの目印として高い岩や丸太の上に並べる。", "say": "しかもだしっぱなしではなく、なわばりのめじるしとしてたかいいわやまるたのうえにならべる。"},
                {"text": "坂道でも転がり落ちないよう、わざわざ角のある四角形に進化したのだ。", "say": "さかみちでもころがりおちないよう、わざわざかどのあるしかっけいにしんかしたのだ。"},
                {"text": "レゴブロック感覚で綺麗に積むなや！", "say": "レゴブロックかんかくできれいにつむなや！", "yellow": True},
            ]},
            {"label": "後ろ向き袋", "lines": [
                {"text": "そんなウォンバットはカンガルーと同じ有袋類で、お腹の袋で赤ちゃんを育てる。", "say": "そんなウォンバットはカンガルーとおなじゆうたいるいで、おなかのふくろであかちゃんをそだてる。"},
                {"text": "だが穴掘りで土が入らないよう、袋の口だけお尻側へ向かって開いている。", "say": "だがあなほりでつちがはいらないよう、ふくろのくちだけおしりがわへむかってひらいている。"},
            ]},
            {"label": "工場の出口", "lines": [
                {"text": "袋から顔を出す赤ちゃんは、毎晩100個の四角いフンが出る真後ろで暮らすのだ。", "say": "ふくろからかおをだすあかちゃんは、まいばんひゃっこのしかくいフンがでるまうしろでくらすのだ。"},
                {"text": "我が子の目の前が工場の出口やんけ！", "say": "わがこのめのまえがこうじょうのでぐちやんけ！", "yellow": True},
            ]},
        ],
    }
    checks.append((
        k04_wrap_comma == ("妖精ちゃう", "地元のヤンキーやないかい！")
        and k04_wrap_1line == ("裏の生態バグりすぎやろ！",)
        and not custom.yasei_problems(dict(k04_v41_base))
        and not custom.script_craft_problems(dict(k04_v41_base), name="2026-12-30-kenh04-wombat")
        and any('2-line "masthead"' in p for p in custom.yasei_problems({**k04_v41_base, "masthead": ""}))
        and any("end sharply on a \"yellow\": true" in p for p in custom.yasei_problems({
            **k04_v41_base,
            "scenes": [*k04_v41_base["scenes"][:5], {
                "label": "最後が白",
                "lines": [{"text": "最後は普通の解説文で終わる。", "say": "さいごはふつうのかいせつぶんでおわる。"}],
            }],
        }))
        and any("100% deadpan 常体" in p for p in custom.yasei_problems({
            **k04_v41_base,
            "scenes": [{
                "label": "敬語混入",
                "lines": [
                    {"text": "ウォンバットは短足なくせに、時速40キロで爆走します。", "say": "ウォンバットはたんそくなくせに、じそくよんじゅっキロでばくそうします。"},
                    *k04_v41_base["scenes"][0]["lines"][1:],
                ],
            }, *k04_v41_base["scenes"][1:]],
        }))
        and any("説明ツッコミ" in p for p in custom.yasei_problems({
            **k04_v41_base,
            "scenes": [*k04_v41_base["scenes"][:2], {
                "label": "説明ツッコミ",
                "lines": [
                    k04_v41_base["scenes"][2]["lines"][0],
                    k04_v41_base["scenes"][2]["lines"][1],
                    {"text": "水分を絞って量産しすぎやろ！", "say": "すいぶんをしぼってりょうさんしすぎやろ！", "yellow": True},
                ],
            }, *k04_v41_base["scenes"][3:]],
        })),
        "Channel 4 v4.1 (date >= 2026-12-30) locks comma-safe 2-row wrapping, yellow loop ending, 2-line masthead, 100% 常体 White Setup & anti-説明ツッコミ",
    ))

    # 134. Channel 5 ('ura' v4.1, date >= 2026-12-30): 2-row readable top_box banner, uncropped vivid Ledger PNG motion,
    # optional bw_red for Khuôn 1 + <=2 bw_red 1-Shot Impact cap, expanded tax-jargon & K07 overlap bans, and cold KUROMEN closer.
    from news import ura as ura_v41_mod
    k05_ban_2row = ura_v41_mod._cached_ura_top_banner("小さな会社の社長たちが揃って", "新車ではなく「4年落ち」の1500万円Gクラスを買う理由")
    k05_ban_bb = k05_ban_2row.getbbox()
    k05_v41_khuon1 = {
        "stage": "script",
        "issue": 9905,
        "date": "2026-12-30",
        "title": "なぜ他人が500円払って捨てる「廃タイヤ」の回収業者が、裏で月1000万円も稼ぎ出せるのか？",
        "source": "日本自動車タイヤ協会（JATMA）統計",
        "style": "ura",
        "kicker": "裏マネー学",
        "keywords": ["500円", "1億本", "月1000万円", "600万円", "3000円"],
        "pace": {"speed": 1.14, "line_pause": 0.22, "scene_pause": 0.38},
        "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/kagaku-scifi-tension.mp3", "file:stories/media/k05/shot_01.jpg"],
        "music": {"pick": "1-1", "volume": 0.28},
        "scenes": [
            {"label": "1億本", "ura": {"hook_lead": "他人が500円払って捨てるゴミが", "hook_box": "なぜ裏で「月1000万円」の\n金の山に化けるのか？"}, "lines": [
                {"text": "あなたが1本500円を払って処分した古いタイヤが、裏でいくらに化けているか知っているか？", "say": "あなたがいっぽんごひゃくえんをはらってしょぶんしたふるいタイヤが、うらでいくらにばけているかしっているか？"},
                {"text": "日本では毎年およそ1億本もの廃タイヤが、ゴミとして吐き出されている。", "say": "にほんではまいとしおよそいちおくほんものはいタイヤが、ゴミとしてはきだされている。"},
            ]},
            {"label": "入口処分料", "lines": [
                {"text": "普通の商売は商品を仕入れる段階でお金が出ていき、売れ残れば赤字になる。", "say": "ふつうのしょうばいはしょうひんをしいれるだんかいでおかねがでていき、うれのこればあかじになる。"},
                {"text": "だが廃タイヤ回収業者は、整備工場から1本300円の処分料をもらって引き取る。", "say": "だがはいタイヤかいしゅうぎょうしゃは、せいびこうじょうからいっぽんさんびゃくえんのしょぶんりょうをもらってひきとる。"},
                {"text": "月に2万本を集めるだけで、売る前から600万円の現金が転がり込む計算だ。", "say": "つきににまんぼんをあつめるだけで、うるまえからろっぴゃくまんえんのげんきんがころがりこむけいさんだ。"},
            ]},
            {"label": "海外輸出", "lines": [
                {"text": "さらに本当の錬金術は、集めた山を選別する「出口」から始まる。", "say": "さらにほんとうのれんきんじゅつは、あつめたやまをせんべつするでぐちからはじまる。"},
                {"text": "日本の道路は舗装が綺麗なため、溝が減ったタイヤでも側面は新品同様に生きている。", "say": "にほんのどうろはほそうがきれいなため、みぞがへったタイヤでもそくめんはしんぴんどうようにいきている。"},
                {"text": "これを東南アジアや中東へ輸出すると、1本1500円から3000円で飛ぶように売れる。", "say": "これをとうなんアジアやちゅうとうへゆしゅつすると、いっぽんせんごひゃくえんからさんぜんえんでとぶようにうれる。"},
            ]},
            {"label": "燃料化", "lines": [
                {"text": "では、完全に裂けて走れないボロボロのタイヤはどうなるのか？", "say": "では、かんぜんにさけてはしれないボロボロのタイヤはどうなるのか？"},
                {"text": "細かく砕いてゴムチップにすれば、石炭を超える高火力のボイラー燃料に変わる。", "say": "こまかくくだいてゴムチップにすれば、せきたんをこえるこうかりょくのボイラーねんりょうにかわる。"},
                {"text": "製紙工場やセメント工場が燃料として買い取るため、廃棄ロスはほぼゼロだ。", "say": "せいしこうじょうやセメントこうじょうがねんりょうとしてかいとるため、はいきロスはほぼゼロだ。"},
            ]},
            {"label": "鉄ワイヤー", "lines": [
                {"text": "しかもタイヤの内部から抜き取った鉄のワイヤーまで、スクラップとして売れる。", "say": "しかもタイヤのないぶからぬきとったてつのワイヤーまで、スクラップとしてうれる。"},
                {"text": "入口で処分料をもらい、出口で中古輸出と燃料の二重に売れば月1000万円を超える。", "say": "いりぐちでしょぶんりょうをもらい、でぐちでちゅうこゆしゅつとねんりょうのにじゅうにうればつきいっせんまんえんをこえる。"},
            ]},
            {"label": "結論", "lines": [
                {"text": "もちろん無許可で空き地に積み上げれば違法だが、正規の許可を持つ業者には独占市場だ。", "say": "もちろんむきょかであきちにつみあげればいほうだが、せいきのきょかをもつぎょうしゃにはどくせんしじょうだ。"},
                {"text": "素人は綺麗な商品を仕入れて値下げ競争に負け、プロは他人が嫌がるゴミの出口を握る。", "say": "しろうとはきれいなしょうひんをしいれてねさげきょうそうにまけ、プロはたにんがいやがるゴミのでぐちをにぎる。"},
            ]},
        ],
    }
    checks.append((
        k05_ban_bb is not None and k05_ban_bb[2] < 920 and k05_ban_bb[3] <= 376
        and ura_v41_mod._is_ledger_source("stories/media/k05/ledger_01.png")
        and not custom.ura_problems(dict(k05_v41_khuon1))
        and not custom.script_craft_problems(dict(k05_v41_khuon1), name="2026-12-30-kenh05-haitaiya")
        and any("1-Shot Impact Rule" in p for p in custom.ura_problems({
            **k05_v41_khuon1,
            "scenes": [{**k05_v41_khuon1["scenes"][0], "ura": {**k05_v41_khuon1["scenes"][0]["ura"], "modes": ["bw_red", "bw_red", "bw_red"]}}, *k05_v41_khuon1["scenes"][1:]],
        }))
        and any("法定耐用年数" in p for p in custom.ura_problems({
            **k05_v41_khuon1,
            "scenes": [*k05_v41_khuon1["scenes"][:5], {
                "label": "専門用語",
                "lines": [
                    {"text": "法定耐用年数を過ぎた資産は定率法で償却する。", "say": "ほうていたいようねんすうをすぎたしさんはていりつほうでしょうきゃくする。"},
                    k05_v41_khuon1["scenes"][5]["lines"][1],
                ],
            }],
        }))
        and any("KUROMEN cold closer law" in p for p in custom.ura_problems({
            **k05_v41_khuon1,
            "scenes": [*k05_v41_khuon1["scenes"][:5], {
                "label": "疑問終わり",
                "lines": [
                    k05_v41_khuon1["scenes"][5]["lines"][0],
                    {"text": "あなたの周りにも不思議な商売はあるだろうか？", "say": "あなたのまわりにもふしぎなしょうばいはあるだろうか？"},
                ],
            }],
        })),
        "Channel 5 v4.1 (date >= 2026-12-30) locks 2-row readable top banner, uncropped Ledger PNGs, optional/capped bw_red, dry tax-jargon bans & cold KUROMEN closer",
    ))

    # 135. Channel 6 ('showa_cinema' v4.1, date >= 2026-12-30): lowered cy=1366 subtitle clearing chabudai props,
    # 1-line Scene 1 hook, anti-MC-filler intro, regional 関東/関西 barrier, anachronism guard, and 0.5s memory-reflex closer.
    k06_v41_base = {
        "stage": "script",
        "issue": 9906,
        "date": "2026-12-30",
        "title": "今では絶対に考えられない昭和の「駅と電車」の懐かしい光景4選…改札鋏のリズムと伝言板、80円のポリ茶瓶の記憶",
        "masthead": "今では考えられない\n昭和の「駅と電車」4選",
        "source": "国鉄・昭和鉄道生活史アーカイブ",
        "style": "showa_cinema",
        "kicker": "昭和の常識",
        "keywords": ["昭和", "改札鋏", "伝言板", "80円", "ポリ茶瓶"],
        "pace": {"speed": 1.14, "line_pause": 0.24, "scene_pause": 0.40},
        "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/bach-prelude-c-warm.mp3", "file:stories/media/k06/shot_01.mp4"],
        "music": {"pick": "1-1", "volume": 0.24},
        "scenes": [
            {"label": "昭和の駅", "era": "昭和45〜60年代", "headline": "人間味にあふれた駅の音", "lines": [
                {"text": "今では絶対に考えられない、昭和の「駅と電車」の懐かしい光景を4つ覚えていますか？", "say": "いまではぜったいにかんがえられない、しょうわのえきとでんしゃのなつかしいこうけいをよっつおぼえていますか？"},
            ]},
            {"label": "1. 改札鋏", "era": "1つ目の記憶", "headline": "硬券とハサミのリズム", "lines": [
                {"text": "1つ目は、駅の改札に一日中響いていた「改札鋏」のリズミカルな金属音です。", "say": "ひとつめは、えきのかいさつにいちにちじゅうひびいていたかいさつきょうのリズミカルなきんぞくおんです。"},
                {"text": "駅員さんが分厚い硬券を受け取り、目にも留まらぬ速さでパチンと切り込みを入れました。", "say": "えきいんさんがぶあついこうけんをうけとり、めにもとまらぬはやさでパチンときりこみをいれました。"},
                {"text": "切符がない瞬間もハサミをカチカチ鳴らして、リズムを保つ職人技に見惚れたものです。", "say": "きっぷがないしゅんかんもハサミをカチカチならして、リズムをたもつしょくにんわざにみとれたものです。"},
            ]},
            {"label": "2. 座席の灰皿", "era": "2つ目の記憶", "headline": "ボックス席と白い煙", "lines": [
                {"text": "2つ目は、電車の座席の肘掛けに当たり前のようについていた「小さな灰皿」です。", "say": "ふたつめは、でんしゃのざせきのひじかけにあたりまえのようについていたちいさなはいざらです。"},
                {"text": "ボックス席で大人たちがタバコに火をつけ、窓から差し込む西日に白い煙が揺れていました。", "say": "ボックスせきでおとなたちがタバコにひをつけ、まどからさしこむにしびにしろいけむりがゆれていました。"},
            ]},
            {"label": "3. 伝言板", "era": "3つ目の記憶", "headline": "白チョークの待ち合わせ", "lines": [
                {"text": "3つ目は、スマホのない時代に待ち合わせを救った改札横の「伝言板」です。", "say": "みっつめは、スマホのないじだいにまちあわせをすくったかいさつよこのでんごんばんです。"},
                {"text": "黒い板に短い白チョークで、「先に行きます」「喫茶店で待つ」と必死に書き残しました。", "say": "くろいいたにみじかいしろチョークで、さきにいきます、きっさてんでまつとひっしにかきのこしました。"},
                {"text": "自分の名前を見つけた瞬間の、胸がホッと温かくなる感覚は忘れられません。", "say": "じぶんのなまえをみつけたしゅんかんの、むねがホッとあたたかくなるかんかくはわすれられません。"},
            ]},
            {"label": "4. 窓買いとポリ茶瓶", "era": "4つ目の記憶", "headline": "80円の温かいお茶", "lines": [
                {"text": "そして4つ目が、電車の重い窓をガチャンと持ち上げてホームから買う駅弁とお茶です。", "say": "そしてよっつめが、でんしゃのおもいまどをガチャンともちあげてホームからかうえきべんとおちゃです。"},
                {"text": "網棚の下で飲んだ、「80円のポリ茶瓶」の温かさ。", "say": "あみだなのしたでのんだ、はちじゅうえんのポリちゃびんのあたたかさ。"},
                {"text": "発車のベルが鳴る中、窓越しにお釣りを受け取るスリルも旅の醍醐味でした。", "say": "はっしゃのベルがなるなか、まどごしにおつりをうけとるスリルもたびのだいごみでした。"},
            ]},
            {"label": "駅の売店のおやつ", "era": "消えた鉄道の記憶", "headline": "キヨスクの定番おやつ", "lines": [
                {"text": "自動改札とスマホで便利になった今、あの人間味あふれる駅の音はもう聴けません。", "say": "じどうかいさつとスマホでべんりになったいま、あのにんげんみあふれるえきのおとはもうきけません。"},
                {"text": "不器用でも温かかった、昭和ならではの鉄道の記憶。", "say": "ぶきようでもあたたかかった、しょうわならではのてつどうのきおく。"},
                {"text": "昭和の駅の売店で、電車に乗る前につい買ってしまった定番のおやつは何でしたか？", "say": "しょうわのえきのばいてんで、でんしゃにのるまえについかってしまったていばんのおやつはなんでしたか？"},
            ]},
        ],
    }
    checks.append((
        not custom.showa_cinema_problems(dict(k06_v41_base))
        and not custom.script_craft_problems(dict(k06_v41_base), name="2026-12-30-kenh06-showa-eki")
        and any("single crisp opening hook line" in p for p in custom.showa_cinema_problems({
            **k06_v41_base,
            "scenes": [{
                **k06_v41_base["scenes"][0],
                "lines": [*k06_v41_base["scenes"][0]["lines"], {"text": "懐かしい4つの光景を振り返ります。", "say": "なつかしいよっつのこうけいをふりかえります。"}],
            }, *k06_v41_base["scenes"][1:]],
        }))
        and any("regional barrier" in p for p in custom.showa_cinema_problems({
            **k06_v41_base,
            "scenes": [*k06_v41_base["scenes"][:2], {
                **k06_v41_base["scenes"][2],
                "lines": [{"text": "日本中の家庭で土曜の昼は吉本新喜劇を見ていました。", "say": "にほんじゅうのかていでどようのひるはよしもとしんきげきをみていました。"}],
            }, *k06_v41_base["scenes"][3:]],
        }))
        and any("memory-reflex question closer" in p for p in custom.showa_cinema_problems({
            **k06_v41_base,
            "scenes": [*k06_v41_base["scenes"][:5], {
                **k06_v41_base["scenes"][5],
                "lines": [k06_v41_base["scenes"][5]["lines"][0], k06_v41_base["scenes"][5]["lines"][1]],
            }],
        })),
        "Channel 6 v4.1 (date >= 2026-12-30) locks cy=1366 chabudai-safe subtitle, 1-line hook, anti-MC filler, 関東/関西 barrier & memory-reflex closer",
    ))

    from news import okane as okane_mod, render as render_mod
    k07_v41_base = {
        "stage": "script",
        "issue": 1007,
        "date": "2026-12-30",
        "title": "運転席にあるのに使い方を間違えると「ガソリン代とレッカー代」で大損する車のスイッチ3選",
        "source": "JAF（日本自動車連盟）ユーザーテスト・自動車取扱説明書（A/C・ブレーキホールド・シフトロック解除仕様）",
        "style": "okane",
        "keywords": ["年間1万円", "レッカー代2万円", "A/Cボタン", "第1位", "修理代10万円"],
        "pace": {"speed": 1.16, "line_pause": 0.18, "scene_pause": 0.32},
        "voice": 2.4,
        "fx": {"motion": True, "text": True, "enhance": True},
        "searches": [
            "music:file:stories/media/music/fluffing-a-duck.mp3",
            "file:stories/media/2026-12-30-kenh07-switch/shot_01.png",
        ],
        "music": {"pick": "1-1", "volume": 0.20},
        "scenes": [
            {
                "label": "スイッチ大損フック",
                "okane": {
                    "stack": [["運転席のスイッチ", "white"], ["間違ったままだと", "white"], ["年間1万円以上", "yellow"], ["大損してます！", "red"]],
                    "circle": [0.48, 0.70, 0.24, 0.06],
                },
                "lines": [{"text": "車のこのスイッチ、使い方を間違えたままだとガソリン代やレッカー代で大損するんです！", "say": "くるまのこのスイッチ、つかいかたをまちがえたままだとガソリンだいやレッカーだいでおおぞんするんです！"}],
            },
            {
                "label": "第3位 HOLDボタン",
                "okane": {"circle": [0.50, 0.36, 0.20, 0.08]},
                "lines": [
                    {"text": "第3位は、信号待ちで足が楽になる「HOLDボタン」の落とし穴です。", "say": "だいさんいは、しんごうまちであしがらくになるホールドボタンのおとしあなです。"},
                    {"text": "便利な機能ですが、凍結した雪道や自走式の洗車機では絶対に切ってください。", "say": "べんりなきのうですが、とうけつしたゆきみちやじそうしきのせんしゃきではぜったいにきってください。"},
                    {"text": "予期せぬタイミングでタイヤがロックし、スリップや接触事故の原因になるんです。", "say": "よきせぬタイミングでタイヤがロックし、スリップやせっしょくじこのげんいんになるんです。"},
                ],
            },
            {
                "label": "第2位 シフトロック解除",
                "lines": [
                    {"text": "第2位は、シフトレバーの横にある小さなフタ「シフトロック解除」です。", "say": "だいにいは、シフトレバーのよこにあるちいさなフタ、シフトロックかいじょです。"},
                    {"text": "ただの飾りだと思っている人が多いんですが、実は緊急脱出ボタンなんですよね。", "say": "ただのかざりだとおもっているひとがおおいんですが、じつはきんきゅうだっしゅつボタンなんですよね。"},
                    {"text": "バッテリー上がりでPから動かない時も、ここを押せばNに入れて車を手で押せます。", "say": "バッテリーあがりでピーからうごかないときも、ここをおせばエヌにいれてくるまをてでおせます。"},
                    {"text": "レッカー代2万円を払う前に必ず知っておきたい機能です。", "say": "レッカーだいにまんえんをはらうまえにかならずしっておきたいきのうです。"},
                ],
            },
            {
                "label": "第1位 冬のA/Cボタン",
                "okane": {"circle": [0.50, 0.34, 0.22, 0.08]},
                "lines": [
                    {"text": "そして第1位が、冬でも緑に光りっぱなしの「A/Cボタン」です。", "say": "そしてだいいちいが、ふゆでもみどりにひかりっぱなしのエーシーボタンです。"},
                    {"text": "車の暖房はエンジンの熱を使うので、晴れた冬にA/Cは要りません。", "say": "くるまのだんぼうはエンジンのねつをつかうので、はれたふゆにエーシーはいりません。"},
                    {"text": "つけっぱなしだとコンプレッサーが回り続け、燃費が約1割悪化して年間1万円の損です。", "say": "つけっぱなしだとコンプレッサーがまわりつづけ、ねんぴがやくいちわりあっかしてねんかんいちまんえんのそんです。"},
                ],
            },
            {
                "label": "曇り除湿と月1メンテ",
                "lines": [
                    {"text": "で、ここからが重要なんですけど、冬にずっと切りっぱなしもNGなんです。", "say": "で、ここからがじゅうようなんですけど、ふゆにずっときりっぱなしもエヌジーなんです。"},
                    {"text": "雨や雪で窓が曇った時はA/Cで除湿し、月1回は5分動かしてオイル切れを防ぎます。", "say": "あめやゆきでまどがくもったときはエーシーでじょしつし、つきいっかいはごふんうごかしてオイルぎれをふせぎます。"},
                    {"text": "これだけで修理代10万円の故障まで防げるんですよね。", "say": "これだけでしゅうりだいじゅうまんえんのこしょうまでふせげるんですよね。"},
                ],
            },
            {
                "label": "確認と保存CTA",
                "lines": [
                    {"text": "次にエンジンをかけた時、晴れた日にA/Cが光っていないか確認してみてください。", "say": "つぎにエンジンをかけたとき、はれたひにエーシーがひかっていないかかくにんしてみてください。"},
                    {"text": "損しないよう保存して、愛車のスイッチを今すぐチェックしてみてください！", "say": "そんしないようほぞんして、あいしゃのスイッチをいますぐチェックしてみてください！"},
                ],
            },
        ],
    }
    tok_9k = okane_mod._tokenize_3color("反則金9,000円と違反2点", ())
    date_chunks = render_mod._kagaku_v4_punch_chunks("実はこの表記、2007年6月1日までに普通免許を取った人の特権なんですよね。")
    checks.append((
        ("9,000円", "#ffe600") in tok_9k
        and ("2点", "#ffe600") in tok_9k
        and any("2007年6月1日" in ch.replace("\n", "") for ch in date_chunks)
        and not custom.okane_problems(dict(k07_v41_base))
        and not custom.script_craft_problems(dict(k07_v41_base), name="2026-12-30-kenh07-switch")
        and any("Channel 11" in p for p in custom.okane_problems({**k07_v41_base, "title": "新幹線の運転席スイッチ3選"}))
        and any("Safe-Zone" in p for p in custom.okane_problems({
            **k07_v41_base,
            "scenes": [k07_v41_base["scenes"][0], {**k07_v41_base["scenes"][1], "okane": {"circle": [0.5, 0.72, 0.2, 0.1]}}, *k07_v41_base["scenes"][2:]],
        })),
        "Channel 7 v4.1 (date >= 2026-12-30) locks comma/unit YELLOW_REGEX, compound-date atomicity, 2-zone callout Safe-Zone & K11/K05 firewalls",
    ))

    k08_v41_base = {
        "stage": "script",
        "issue": 1008,
        "date": "2026-12-30",
        "title": "囚人が支配した江戸の牢獄「伝馬町牢屋敷」…大火事の夜だけ全員を解き放つ衝撃の掟「切り放ち」",
        "masthead": "江戸秘録\n火事の夜に囚人を逃がす掟",
        "source": "『牢獄秘録』・徳川幕府『公事方御定書』伝馬町牢屋敷および切り放ち記録",
        "style": "edo",
        "kicker": "江戸秘録",
        "keywords": ["伝馬町牢屋敷", "12枚", "1両", "約10万円", "切り放ち", "死罪", "極刑"],
        "pace": {"speed": 1.14, "line_pause": 0.24, "scene_pause": 0.40},
        "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": [
            "music:file:stories/media/music/owner-flute-1-long.mp3",
            "wiki:伝馬町牢屋敷 => Edo period Denmacho prison historical diagram",
        ],
        "music": {"pick": "1-1", "volume": 0.60},
        "scenes": [
            {"label": "大火事の夜の掟", "lines": [{"text": "江戸の牢獄には、大火事の夜だけ囚人を全員外へ逃がす信じがたい掟があった。", "say": "えどのろうごくには、おおかじのよるだけしゅうじんをぜんいんそとへにがすしんじがたいおきてがあった。", "quote": True}]},
            {"label": "木造牢と牢名主12枚畳", "lines": [
                {"text": "伝馬町牢屋敷は鉄格子ではなく、太い角材を二重に組んだ暗闇の木造牢である。", "say": "でんまちょうろうやしきはてつごうしではなく、ふといかくざいをにじゅうにくんだくらやみのもくぞうろうである。"},
                {"text": "火気厳禁の牢内には役人すら入らず、囚人のボス「牢名主」が全てを支配していた。", "say": "かきげんきんのろうないにはやくにんすらはいらず、しゅうじんのボス、ろうなぬしがすべてをしはいしていた。"},
                {"text": "平の囚人が板の間に身を縮める横で、牢名主だけは12枚重ねの畳に座っていたのだ。", "say": "ひらのしゅうじんがいたのまにみをちぢめるよこで、ろうなぬしだけはじゅうにまいがさねのたたみにすわっていたのだ。"},
            ]},
            {"label": "ツル1両10万円", "lines": [
                {"text": "新入りは「ツル」と呼ばれる金品を渡さなければ、息も詰まる隅へ追いやられる。", "say": "しんいりはツルとよばれるきんぴんをわたさなければ、いきもつまるすみへおいやられる。"},
                {"text": "差し入れの相場は1両、今の約10万円にのぼり、金がそのまま命綱になった。", "say": "さしいれのそうばはいちりょう、いまのやくじゅうまんえんにのぼり、かねがそのままいのちづなになった。"},
            ]},
            {"label": "切り放ちの口約束", "lines": [
                {"text": "だが、そんな地獄の牢にも一つだけ人間の情けが残されていた。", "say": "だが、そんなじごくのろうにもひとつだけにんげんのなさけがのこされていた。"},
                {"text": "江戸の大火が迫ると、奉行所は鍵を開けて囚人を逃がす「切り放ち」を行ったのである。", "say": "えどのおおかじがせまると、ぶぎょうしょはかぎをあけてしゅうじんをにがすきりはなちをおこなったのである。"},
                {"text": "条件はただ一つ、「火が消えたら必ず戻れ」という口約束だけだった。", "say": "じょうけんはただひとつ、ひがきえたらかならずもどれというくちやくそくだけだった。"},
            ]},
            {"label": "減刑の特例と極刑", "lines": [
                {"text": "そのまま逃げ切れば自由にも見えるが、実際は大半の囚人が自ら戻ってきた。", "say": "そのままにげきればじゆうにもみえるが、じっさいはたいはんのしゅうじんがみずからもどってきた。"},
                {"text": "約束を守って帰れば罪が一段階軽くなり、死罪すら免れる特例があったからだ。", "say": "やくそくをまもってかえればつみがいちだんかいかるくなり、しざいすらまぬがれるとくれいがあったからだ。"},
                {"text": "逆に逃げ続ければ、捕まった瞬間に問答無用の極刑が待っていた。", "say": "ぎゃくににげつづければ、つかまったしゅんかんにもんどうむようのきょっけいがまっていた。"},
            ]},
            {"label": "江戸の法の恐ろしさと粋", "lines": [
                {"text": "監視カメラも手錠もない時代である。", "say": "かんしカメラもてじょうもないじだいである。"},
                {"text": "幕府は鉄の鎖ではなく、「助かりたい」という人間の本音で囚人を繋ぎ止めた。", "say": "ばくふはてつのくさりではなく、たすかりたいというにんげんのほんねでしゅうじんをつなぎとめた。"},
                {"text": "焼け跡の煙の中へ囚人が列をなして戻る光景こそ、江戸の法の恐ろしさと粋だったのだ。", "say": "やけあとのけむりのなかへしゅうじんがれつをなしてもどるこうけいこそ、えどのほうのおそろしさといきだったのだ。"},
            ]},
        ],
    }
    checks.append((
        not custom.edo_problems(dict(k08_v41_base))
        and not custom.script_craft_problems(dict(k08_v41_base), name="2026-12-30-kenh08-denmacho")
        and any("100% vivid documentary 常体" in p for p in custom.edo_problems({
            **k08_v41_base,
            "scenes": [*k08_v41_base["scenes"][:5], {"label": "NG", "lines": [{"text": "江戸の牢屋は不思議な場所でした。", "say": "えどのろうやはふしぎなばしょでした。"}]}],
        }))
        and any("currency conversion error" in p for p in custom.edo_problems({
            **k08_v41_base,
            "scenes": [*k08_v41_base["scenes"][:2], {"label": "NG", "lines": [{"text": "そば1杯は4文、今の約5000円もした。", "say": "そばいっぱいはよんもん、いまのやくごせんえんもした。"}]}, *k08_v41_base["scenes"][3:]],
        }))
        and any("post-1868 modern history" in p for p in custom.edo_problems({**k08_v41_base, "title": "太平洋戦争の東京と長屋"})),
        "Channel 8 v4.1 (date >= 2026-12-30) locks 100% 常体 narration, 1文≒25円 conversion check, pre-1868 firewall & non-question flute closer",
    ))

    k09_v41_base = {
        "stage": "script",
        "issue": 1009,
        "date": "2026-12-30",
        "title": "グツグツ沸騰させたのに食中毒！？「2日目のカレー」に潜む100℃でも死なないウェルシュ菌の罠",
        "masthead": "冬の作り置き要注意チェック\n100℃で死なないカレーの菌",
        "source": "厚生労働省 ウェルシュ菌食中毒予防指針・東京都保健医療局 食品衛生データ",
        "style": "shoku",
        "kicker": "食と健康の裏知識",
        "keywords": ["ウェルシュ菌", "芽胞", "100℃", "45℃", "10分に1回", "保存容器"],
        "pace": {"speed": 1.15, "line_pause": 0.22, "scene_pause": 0.36},
        "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": [
            "music:file:stories/media/music/bach-prelude-c-warm.mp3",
            "wiki:カレーライス => Japanese home-cooked curry simmering in plain pot, unbranded",
        ],
        "music": {"pick": "1-1", "volume": 0.26},
        "scenes": [
            {"label": "沸騰の過信", "lines": [{"text": "「しっかり沸騰させたから安心」が大間違いな、一晩置いたカレーの食中毒リスク。", "say": "しっかりふっとうさせたからあんしんがおおまちがいな、ひとばんおいたカレーのしょくちゅうどくリスク。", "quote": True}]},
            {"label": "ウェルシュ菌と芽胞", "lines": [
                {"text": "原因は、肉や土の野菜に潜む「ウェルシュ菌」。", "say": "げんいんは、にくやつちのやさいにひそむウェルシュきん。"},
                {"text": "この菌は熱を感じると「芽胞」という硬い殻を作り、100℃で1時間煮ても死にません。", "say": "このきんはねつをかんじるとがほうというかたいからをつくり、ひゃくどでいちじかんにてもしにません。"},
                {"text": "他の菌が熱で全滅するため、鍋の中はこの菌だけの独占状態になります。", "say": "ほかのきんがねつでぜんめつするため、なべのなかはこのきんだけのどくせんじょうたいになります。"},
            ]},
            {"label": "無酸素と45℃の罠", "lines": [
                {"text": "しかも皮肉なことに、最初の沸騰が増殖のスイッチになるのです。", "say": "しかもひにくなことに、さいしょのふっとうがぞうしょくのスイッチになるのです。"},
                {"text": "グツグツ煮込むことでカレーの中の酸素が追い出され、鍋の底が無酸素に変わります。", "say": "グツグツにこむことでカレーのなかのさんそがおいだされ、なべのそこがむさんそにかわります。"},
                {"text": "一番危険な温度帯は、冷めかけの「45℃前後」。", "say": "いちばんきけんなおんどたいは、さめかけのよんじゅうごどぜんご。"},
            ]},
            {"label": "10分分裂と無臭の恐怖", "lines": [
                {"text": "深い鍋のままコンロに置くと、このぬるい温度が何時間も続いてしまいます。", "say": "ふかいなべのままコンロにおくと、このぬるいおんどがなんじかんもつづいてしまいます。"},
                {"text": "殻を破った菌はわずか10分に1回の猛スピードで分裂し、一晩で数百万個に激増します。", "say": "からをやぶったきんはわずかじゅっぷんにいっかいのもうスピードでぶんれつし、ひとばんですうひゃくまんこにげきぞうします。"},
                {"text": "恐ろしいのは、腐敗臭も酸味も一切出ないこと。", "say": "おそろしいのは、ふはいしゅうもさんみもいっさいでないこと。"},
            ]},
            {"label": "1時間以内の小分け急冷", "lines": [
                {"text": "翌日に温め直しても、再び殻にこもるだけで生き残り、腸の中で毒素を出します。", "say": "よくじつにあたためなおしても、ふたたびからにこもるだけでいきのこり、ちょうのなかでどくそをだします。"},
                {"text": "鉄則は、鍋のまま放置せず「1時間以内の急冷」。", "say": "てっそくは、なべのままほうちせずいちじかんいないのきゅうれい。"},
                {"text": "浅い保存容器に小分けして保冷剤の上に置き、20℃以下まで一気に下げて冷蔵庫へ入れます。", "say": "あさいほぞんようきにこわけしてほれいざいのうえにおき、にじゅうどいかまでいっきにさげてれいぞうこへいれます。"},
            ]},
            {"label": "冬の室温と今夜確認", "lines": [
                {"text": "暖房が効いた冬のキッチンも室温は20℃を超え、夏と同じくらい危険です。", "say": "だんぼうがきいたふゆのキッチンもしつおんはにじゅうどをこえ、なつとおなじくらいきけんです。"},
                {"text": "今夜カレーやシチューを作ったら、鍋のまま置かず浅い保存容器と冷蔵庫を確かめてください。", "say": "こんやカレーやシチューをつくったら、なべのままおかずあさいほぞんようきとれいぞうこをたしかめてください。"},
            ]},
        ],
    }
    checks.append((
        not custom.shoku_problems(dict(k09_v41_base))
        and not custom.script_craft_problems(dict(k09_v41_base), name="2026-12-30-kenh09-curry-welchii")
        and any("hidden kitchen trademark" in p for p in custom.shoku_problems({
            **k09_v41_base,
            "scenes": [*k09_v41_base["scenes"][:4], {"label": "NG", "lines": [{"text": "浅いタッパーに小分けして冷やします。", "say": "あさいタッパーにこわけしてひやします。"}]}, k09_v41_base["scenes"][5]],
        }))
        and any("preachy Home-Ec teacher imperative" in p for p in custom.shoku_problems({
            **k09_v41_base,
            "scenes": [*k09_v41_base["scenes"][:5], {"label": "NG", "lines": [{"text": "本物の食品を賢く選びましょう。", "say": "ほんもののしょくひんをかしこくえらびましょう。"}]}],
        })),
        "Channel 9 v4.1 (date >= 2026-12-30) bans hidden kitchen trademarks (タッパー/ジップロック), unblocks non-label food toxins, locks >=3 brake beats & fridge-check closer",
    ))

    k10_v41_etiquette = {
        "stage": "script",
        "issue": 1010,
        "date": "2026-12-30",
        "title": "お葬式の香典袋で「御霊前」と「御仏前」を間違えると大恥…浄土真宗・神葬祭・薄墨の決定的な境界線",
        "masthead": "冠婚葬祭の作法\n「御霊前」と「御仏前」の境界",
        "source": "全日本冠婚葬祭互助協会 弔事マナー指針・神社本庁 神葬祭および仏教各宗派表書き基準",
        "style": "jinja",
        "kicker": "冠婚葬祭の作法",
        "keywords": ["御霊前", "御仏前", "四十九日", "絶対NG", "薄墨", "袱紗"],
        "pace": {"speed": 1.13, "line_pause": 0.25, "scene_pause": 0.42},
        "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": [
            "music:file:stories/media/music/owner-flute-1-long.mp3",
            "wiki:香典 => Japanese condolence envelope kodenbukuro etiquette",
        ],
        "music": {"pick": "1-1", "volume": 0.56},
        "scenes": [
            {"label": "表書きの境界フック", "lines": [{"text": "お葬式で「御霊前」と「御仏前」を間違えると、ご遺族に大変な失礼になります。", "say": "おそうしきでごれいぜんとごぶつぜんをまちがえると、ごいぞくにたいへんなしつれいになります。", "quote": True}]},
            {"label": "四十九日の基本", "lines": [
                {"text": "基本の境目は、亡くなってから49日目の「四十九日」です。", "say": "きほんのさかいめは、なくなってからよんじゅうくにちめのしじゅうくにちです。"},
                {"text": "多くの仏教では、この日までは霊として留まり、法要を終えて仏様になると考えます。", "say": "おおくのぶっきょうでは、このひまではれいとしてとどまり、ほうようをおえてほとけさまになるとかんがえます。"},
                {"text": "そのため通夜や葬儀では「御霊前」、四十九日の後は「御仏前」を使うのが基本です。", "say": "そのためつややそうぎではごれいぜん、しじゅうくにちのあとはごぶつぜんをつかうのがきほんです。"},
            ]},
            {"label": "浄土真宗と神葬祭の例外", "lines": [
                {"text": "ただし、ここには大人が一番間違えやすい「2つの例外」があります。", "say": "ただし、ここにはおとながいちばんまちがえやすいふたつのれいがいがあります。"},
                {"text": "1つ目の浄土真宗では、亡くなった瞬間に仏様になる教えのため、通夜から「御仏前」です。", "say": "ひとつめのじょうどしんしゅうでは、なくなったしゅんかんにほとけさまになるおしえのため、つやからごぶつぜんです。"},
                {"text": "2つ目の神式の葬儀「神葬祭」では、そもそも仏様にならないため御仏前は絶対NGです。", "say": "ふたつめのしんしきのそうぎ、しんそうさいでは、そもそもほとけさまにならないためごぶつぜんはぜったいエヌジーです。"},
            ]},
            {"label": "蓮の花と玉串料", "lines": [
                {"text": "神道では「御霊前」か「御玉串料」を選び、蓮の花が描かれた袋も避けてください。", "say": "しんとうではごれいぜんかおたまぐしりょうをえらび、はすのはながえがかれたふくろもさけてください。"},
                {"text": "蓮の花は仏教だけの象徴だからです。", "say": "はすのはなはぶっきょうだけのしょうちょうだからです。"},
            ]},
            {"label": "薄墨とお札・袱紗", "lines": [
                {"text": "さらに筆ペンにも明確な決まりがあります。", "say": "さらにふでペンにもめいかくなきまりがあります。"},
                {"text": "四十九日までは悲しみの涙を表す「薄墨」で書き、それ以降の法要では濃い墨に戻します。", "say": "しじゅうくにちまではかなしみのなみだをあらわすうすずみでかき、それいこうのほうようではこいすみにもどします。"},
                {"text": "中に入れるお札は肖像画を伏せて下向きに揃え、濃い紫の袱紗に左開きで包みます。", "say": "なかにいれるおさつはしょうぞうがをふせてしたむきにそろえ、こいむらさきのふくさにひだりびらきでつつみます。"},
            ]},
            {"label": "短冊セットと事前確認", "lines": [
                {"text": "宗派が事前にわからない場合は、白無地の袋と3種類の短冊が入ったセットが安心です。", "say": "しゅうはがじぜんにわからないばあいは、しろむじのふくろとさんしゅるいのたんざくがはいったセットがあんしんです。"},
                {"text": "いざという日に慌てないよう、自宅の引き出しにある香典袋と筆ペンの色を確かめておきましょう。", "say": "いざというひにあわてないよう、じたくのひきだしにあるこうでんぶくろとふでペンのいろをたしかめておきましょう。"},
            ]},
        ],
    }
    checks.append((
        not custom.jinja_problems(dict(k10_v41_etiquette))
        and not custom.script_craft_problems(dict(k10_v41_etiquette), name="2026-12-30-kenh10-goreizen")
        and any("100% solemn 常体 narration" in p for p in custom.jinja_problems({**k10_v41_etiquette, "kicker": "聖域と禁足地"}))
        and any("cheap street-horror" in p for p in custom.jinja_problems({**k10_v41_etiquette, "title": "マジでヤバい心霊スポットの神社"}))
        and any("calm 100% です・ます" in p for p in custom.jinja_problems({
            **k10_v41_etiquette,
            "scenes": [*k10_v41_etiquette["scenes"][:5], {"label": "NG", "lines": [{"text": "これが葬儀の絶対ルールである。", "say": "これがそうぎのぜったいルールである。"}]}],
        })),
        "Channel 10 v4.1 (date >= 2026-12-30) locks dual-register (禁足地 100% 常体 vs 作法 100% です・ます), expanded NHK readings (お札=おふだ/おさつ, 薄墨, 袱紗) & anti-slang guard",
    ))

    k11_v41_base = {
        "stage": "script",
        "issue": 1011,
        "date": "2026-12-30",
        "title": "日本の感覚で持っていくと空港で即没収・罰金になる海外旅行の意外な持ち物3選",
        "masthead": "海外空港の手荷物要注意\n日本の常識で罰金になる3選",
        "source": "外務省 海外安全ホームページ（タイ電子タバコ所持罰則・シンガポールチューインガム規制・バルバドス迷彩服禁止法）",
        "style": "tabi",
        "kicker": "世界の衝撃雑学",
        "keywords": ["第1位", "罰金", "逮捕", "没収", "30万円", "50万円"],
        "pace": {"speed": 1.15, "line_pause": 0.22, "scene_pause": 0.36},
        "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": [
            "music:file:stories/media/music/kagaku-scifi-tension.mp3",
            "wiki:スワンナプーム国際空港 => Bangkok Suvarnabhumi International Airport departure terminal",
        ],
        "music": {"pick": "1-1", "volume": 0.26},
        "scenes": [
            {"label": "海外空港の持ち物フック", "lines": [{"text": "日本では普通の持ち物なのに、海外の空港で罰金や逮捕になる物が3つあります。", "say": "にほんではふつうのもちものなのに、かいがいのくうこうでばっきんやたいほになるものがみっつあります。", "quote": True}]},
            {"label": "第3位 カリブ諸国の迷彩柄", "lines": [
                {"text": "第3位は、カリブ海の島国へ行く時の「迷彩柄の服や帽子」です。", "say": "だいさんいは、カリブかいのしまぐにへいくときのめいさいがらのふくやぼうしです。"},
                {"text": "バルバドスなどでは軍人以外の着用が法律で禁じられ、子どものカバンでも対象になります。", "say": "バルバドスなどではぐんじんいがいのちゃくようがほうりつできんじられ、こどものカバンでもたいしょうになります。"},
                {"text": "なりすまし防止のため空港で即没収され、最大30万円ほどの罰金が科されます。", "say": "なりすましぼうしのためくうこうでそくぼっしゅうされ、さいだいさんじゅうまんえんほどのばっきんがかされます。"},
            ]},
            {"label": "第2位 シンガポールのガム", "lines": [
                {"text": "第2位は、シンガポールへの「チューインガムの持ち込み」です。", "say": "だいにいは、シンガポールへのチューインガムのもちこみです。"},
                {"text": "道に捨てるだけでなく、スーツケースに入れて持ち込むこと自体が原則禁止です。", "say": "みちにすてるだけでなく、スーツケースにいれてもちこむことじたいがげんそくきんしです。"},
                {"text": "実はきっかけは1992年、地下鉄のドアセンサーにガムが貼られ運行が止まった事件でした。", "say": "じつはきっかけはせんきゅうひゃくきゅうじゅうにねん、ちかてつのドアセンサーにガムがはられうんこうがとまったじけんでした。"},
                {"text": "違反すると10万円以上の高額な罰金になるケースがあります。", "say": "いはんするとじゅうまんえんいじょうのこうがくなばっきんになるケースがあります。"},
            ]},
            {"label": "第1位 タイの電子タバコ", "lines": [
                {"text": "そして第1位が、日本人に人気のタイでの「電子タバコと加熱式タバコ」です。", "say": "そしてだいいちいが、にほんじんににんきのタイでのでんしタバコとかねつしきタバコです。"},
                {"text": "「街で吸わなければ大丈夫」と思う人が多いですが、実はカバンにあるだけで違法です。", "say": "まちですわなければだいじょうぶとおもうひとがおおいですが、じつはカバンにあるだけでいほうです。"},
            ]},
            {"label": "最大50万円と拘束リスク", "lines": [
                {"text": "タイでは持ち込み自体が厳禁で、最大50万円ほどの罰金や拘束の対象になります。", "say": "タイではもちこみじたいがげんきんで、さいだいごじゅうまんえんほどのばっきんやこうそくのたいしょうになります。"},
                {"text": "実際に日本人旅行者が空港や街頭で摘発される被害が相次いでいます。", "say": "じっさいににほんじんりょこうしゃがくうこうやがいとうでてきはつされるひがいがあいついでいます。"},
            ]},
            {"label": "出発前のスーツケース確認", "lines": [
                {"text": "日本の空港売店で買えても、到着した瞬間にその国の法律が適用されます。", "say": "にほんのくうこうばいてんでかえても、とうちゃくしたしゅんかんにそのくにのほうりつがてきようされます。"},
                {"text": "次の海外旅行でスーツケースを閉じる前に、迷彩柄や電子タバコがないか必ず確認してください。", "say": "つぎのかいがいりょこうでスーツケースをとじるまえに、めいさいがらやでんしタバコがないかかならずかくにんしてください。"},
            ]},
        ],
    }
    checks.append((
        not custom.tabi_problems(dict(k11_v41_base))
        and not custom.script_craft_problems(dict(k11_v41_base), name="2026-12-30-kenh11-kaigai-bakkin")
        and any("single crisp [QUOTE] hook line <= 42 chars" in p for p in custom.tabi_problems({
            **k11_v41_base,
            "scenes": [{
                "label": "NG",
                "lines": [
                    k11_v41_base["scenes"][0]["lines"][0],
                    {"text": "海外旅行の前に確認しましょう。", "say": "かいがいりょこうのまえにかくにんしましょう。"},
                ],
            }, *k11_v41_base["scenes"][1:]],
        }))
        and any("Channel 7 okane" in p for p in custom.tabi_problems({**k11_v41_base, "title": "運転免許証の裏ワザ3選"})),
        "Channel 11 v4.1 (date >= 2026-12-30) locks 1-line <=42c hook, centered tabi.tag pill, static callout depth:false, mora ceiling & passenger-observable closer",
    ))

    from news import kotoba as kotoba_mod
    dip_probe = kotoba_mod._apply_dip_to_black(_PilImg.new("RGB", (1080, 1920), (200, 180, 160)), 1.0)
    dip_luma = float(np.asarray(dip_probe.convert("L"), dtype=np.float32).mean())
    checks.append((
        12.0 <= dip_luma <= 28.0
        and any(">= 18 rapid multi-angle 9:16 shots" in p for p in kotoba_mod.kotoba_book_problems({
            **k12_book_base,
            "stage": "render",
            "scenes": [
                {**k12_book_base["scenes"][0], "photo": [{"pick": "2-1", "depth": False}]},
                *[{**sc, "photo": [{"pick": "3-1", "depth": False}]} for sc in k12_book_base["scenes"][1:]],
            ],
        })),
        "Channel 12 kotoba enforces >= 18 multi-angle 9:16 storyboard shots at render stage and cinematic Dip-to-Black transitions",
    ))

    k13_v41_base = {
        "stage": "script",
        "issue": 1013,
        "date": "2026-12-30",
        "title": "50代で「会社の肩書き」にしがみつく人と、静かに手放す人の10年後の決定的な差",
        "source": "パーソル総合研究所「役職定年に関する定量調査」・中高年キャリア自律研究",
        "style": "otona",
        "masthead": "50代で肩書きに執着する人と\n手放す人の「10年後の差」",
        "kicker": "名刺が消えた日に残るものがすべて",
        "keywords": ["50代", "10年後", "孤立", "孤独", "60代"],
        "pace": {"speed": 1.13, "line_pause": 0.24, "scene_pause": 0.40},
        "voice": 2.4,
        "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        "searches": [
            "music:file:stories/media/music/kotoba-modern-rhodes.mp3",
            "file:stories/media/2026-12-30-kenh13-katagaki/shot_01.jpg",
        ],
        "music": {"pick": "1-1", "volume": 0.24},
        "scenes": [
            {"label": "肩書きの錯覚", "lines": [
                {"text": "50代で一番危険なのは収入の減少ではなく、「肩書き＝自分」という錯覚だ。", "say": "ごじゅうだいでいちばんきけんなのはしゅうにゅうのげんしょうではなく、かたがきイコールじぶんというさっかくだ。"},
                {"text": "役職定年を境に気力を失う人と、軽やかに伸びる人は真っ二つに分かれる。", "say": "やくしょくていねんをさかいにきりょくをうしなうひとと、かろやかにのびるひとはまっぷたつにわかれる。"},
                {"text": "パーソル総合研究所の調査でも、役職定年後の意欲低下は深刻な課題とされる。", "say": "パーソルそうごうけんきゅうじょのちょうさでも、やくしょくていねんごのいよくていかはしんこくなかだいとされる。"},
            ]},
            {"label": "1つ目 年下への言葉の向き", "lines": [
                {"text": "1つ目の違いは、年下の同僚に対する「言葉の向き」である。", "say": "ひとつめのちがいは、とししたのどうりょうにたいすることばのむきである。", "yellow": True},
                {"text": "しがみつく人は「俺の若い頃は」と過去の武勇伝で威厳を保とうとする。", "say": "しがみつくひとはおれのわかいころはとかこのぶゆうでんでいげんをたもとうとする。"},
                {"text": "一方で手放せる人はプライドを脱ぎ、年下から素直に新しい技術を学ぶ。", "say": "いっぽうでてばなせるひとはプライドをぬぎ、とししたからすなおにあたらしいぎじゅつをまなぶ。"},
            ]},
            {"label": "2つ目 名刺のいらない居場所", "lines": [
                {"text": "2つ目の違いは、会社の外にある「名刺のいらない居場所」だ。", "say": "ふたつめのちがいは、かいしゃのそとにあるめいしのいらないいばしょだ。", "yellow": True},
                {"text": "会社だけの人間関係は、退職した翌日から驚くほど静かに途切れていく。", "say": "かいしゃだけのにんげんかんけいは、たいしょくしたよくじつからおどろくほどしずかにとぎれていく。"},
                {"text": "損得も肩書きも関係ない小さな繋がりを3つ持つ人は、定年後も孤立しない。", "say": "そんとくもかたがきもかんけいないちいさなつながりをみっつもつひとは、ていねんごもこりつしない。"},
            ]},
            {"label": "3つ目 孤立と孤独の差", "lines": [
                {"text": "3つ目の違いは、「孤立」と「孤独」を決定的に分けていることである。", "say": "みっつめのちがいは、こりつとこどくをけっていてきにわけていることである。", "yellow": True},
                {"text": "誰にも頼れず取り残される孤立は苦しいが、自立した孤独は最高の贅沢だ。", "say": "だれにもたよれずとりのこされるこりつはくるしいが、じりつしたこどくはさいこうのぜいたくだ。"},
                {"text": "一人で喫茶店に入り、一人の機嫌を自分で取れる人は他人に依存しない。", "say": "ひとりできっさてんにはいり、ひとりのきげんをじぶんでとれるひとはたにんにいぞんしない。"},
            ]},
            {"label": "借り物の制服", "lines": [
                {"text": "群れて会社の愚痴を言い合う時間より、静かな一人の時間が心を若く保つ。", "say": "むれてかいしゃのぐちをいいあうじかんより、しずかなひとりのじかんがこころをわかくたもつ。"},
                {"text": "肩書きとは、会社から一時的に借りていた制服のようなものである。", "say": "かたがきとは、かいしゃからいちじてきにかりていたせいふくのようなものである。"},
            ]},
            {"label": "二項対立のピーク切り", "lines": [
                {"text": "過去の肩書きで威張る人は、定年の日にすべての居場所を失う。", "say": "かこのかたがきでいばるひとは、ていねんのひにすべてのいばしょをうしなう。"},
                {"text": "肩書きを脱いで自分の足で立つ人だけが、60代から一番自由になるのだ。", "say": "かたがきをぬいでじぶんのあしでたつひとだけが、ろくじゅうだいからいちばんじゆうになるのだ。"},
            ]},
        ],
    }
    k13_body_nobot = k12_blank.copy()
    kotoba_mod._draw_glass_pill_caption(
        k13_body_nobot, "2つ目は、50代から一気に広がる", "otona", "#f8f5ef", 1.0,
        keywords=("50代", "腹六分"), has_bottom_pill=False,
    )
    k13_nobot_bbox = _PilChops.difference(k13_body_nobot, k12_blank).convert("L").point(lambda p: 255 if p > 6 else 0).getbbox() or (0, 0, 0, 0)
    _, _, _, k13_rows_rgba = kotoba_mod._cached_glass_pill_rows("2つ目は、50代と腹六分の距離感", "otona", "#f8f5ef", ("50代", "腹六分"))
    checks.append((
        len(k13_rows_rgba) >= 1
        and k13_nobot_bbox[1] > k13_bbox[1] + 35 and k13_nobot_bbox[2] < 920 and k13_nobot_bbox[3] < 1438
        and not custom.kotoba_problems(dict(k13_v41_base))
        and not custom.script_craft_problems(dict(k13_v41_base), name="2026-12-30-kenh13-katagaki")
        and any("strict 文体統一" in p for p in custom.kotoba_problems({
            **k13_v41_base,
            "scenes": [*k13_v41_base["scenes"][:5], {"label": "NG", "lines": [{"text": "60代から自由になれます。", "say": "ろくじゅうだいからじゆうになれます。"}]}],
        }))
        and any("binary maxim ピーク切り" in p for p in custom.kotoba_problems({
            **k13_v41_base,
            "scenes": [*k13_v41_base["scenes"][:5], {"label": "NG", "lines": [{"text": "あなたの周りにもこういう人はいないか？", "say": "あなたのまわりにもこういうひとはいないか？"}]}],
        })),
        "Channel 13 v4.1 (date >= 2026-12-30) protects Literary Gold 50代/腹六分, lowers body subtitles to y=1288 off hands, locks 100% 文体統一 & binary maxim ピーク切り",
    ))

    # Channel 14 ("chiri" v4.1, date >= 2026-12-30): cross_section tunnel inside card, emoji tofu strip, danger_circle fit, NHK place readings & <=530c/670m ceiling
    k14_cs_tun = chiri_mod.draw_cross_section_card(
        _PilImg.new("RGBA", (1080, 1920), (0, 0, 0, 0)),
        {
            "mode": "hero",
            "title": "海底トンネル案を阻む活断層と30気圧",
            "banks": ["九州側", "四国側"],
            "points": [[0, 20], [3.0, -80], [7.0, -220], [11.0, -90], [14, 20]],
            "fault": {"x_frac": 0.56, "label": "⚡ 活断層・中央構造線"},
            "tunnel": {"depth": -300, "label": "海面下-300m（水圧30気圧）"},
        },
        progress=1.0,
    )
    # Exclude full-frame hero dimming by measuring card+label pixels below y=1162: zero tunnel leak outside y1=1156!
    k14_cs_tun_diff = _PilImg.new("RGBA", (1080, 1920), (0, 0, 0, 118))
    k14_tun_leaked = any(
        k14_cs_tun.getpixel((x, y))[:3] != (3, 9, 20)
        for y in range(1168, 1340, 4)
        for x in range(170, 910, 12)
    )
    k14_dc = chiri_mod.draw_impact_overlay(
        _PilImg.new("RGBA", (1080, 1920), (0, 0, 0, 0)),
        {"kind": "danger_circle", "xy": (860, 820), "big": "橋・トンネル0", "sub": "わずか14km"},
        lambda lon, lat: (lon, lat),
        t_sec=0.5,
    )
    k14_dc_box = k14_dc.getbbox() or (0, 0, 0, 0)
    k14_v41_base = {
        "stage": "script",
        "issue": 1015,
        "date": "2026-12-30",
        "title": "47都道府県で「県名と県庁所在地が違う」19道県の地図ミステリー…なぜ九州7県だけは100%一致するのか？",
        "source": "国土地理院地図・帝国書院 都道府県庁所在地変遷資料・明治4年廃藩置県記録",
        "style": "chiri",
        "kicker": "日本の地図ミステリー",
        "masthead": "県名と県庁所在地が違う「19道県」\nなぜ九州だけゼロなのか？",
        "keywords": ["47都道府県", "19道県", "九州", "7県", "廃藩置県", "戊辰戦争"],
        "pace": {"speed": 1.15, "line_pause": 0.20, "scene_pause": 0.34},
        "voice": 2.4,
        "fx": {"motion": True, "text": True, "enhance": True},
        "searches": ["music:file:stories/media/music/chiri-pulse-discovery.mp3", "wiki:廃藩置県"],
        "music": {"pick": "1-1", "volume": 0.24},
        "chiri": {
            "canvases": {"japan": {"box": [129.0, 31.0, 145.8, 45.6], "z": 6, "source": "gsi"}},
            "polygons": {
                "kyushu_match": {"prefs": ["福岡県", "佐賀県", "長崎県", "熊本県", "大分県", "宮崎県", "鹿児島県"], "color": "#14b8a6"},
                "diff_sample": {"prefs": ["愛知県", "石川県", "岩手県", "宮城県", "栃木県", "神奈川県", "兵庫県"], "color": "#ff5733"},
            },
        },
        "scenes": [
            {"label": "19道県の謎", "map": {"canvas": "japan", "from": [137.0, 36.5, 1300.0], "to": [136.5, 36.2, 950.0], "zoom_curve": "hook_slam",
             "layers": [{"poly": "diff_sample"}, {"poly": "kyushu_match"}], "impact": {"kind": "counter_circle", "xy": [300, 960], "big": "19道県", "sub": "県名≠県庁"}},
             "lines": [
                 {"text": "47都道府県で県名と県庁所在地が違うのは、北海道を含め19道県あります。", "say": "よんじゅうななとどうふけんでけんめいとけんちょうしょざいちがちがうのは、ほっかいどうをふくめじゅうきゅうどうけんあります。"},
                 {"text": "ところが日本地図を色分けすると、九州の7県だけは1つ残らず全員一致しています。", "say": "ところがにほんちずをいろわけすると、きゅうしゅうのななけんだけはひとつのこらずぜんいんいっちしています。"},
             ]},
            {"label": "明治4年の廃藩置県", "map": {"canvas": "japan", "from": [136.5, 36.2, 950.0], "to": [136.9, 35.4, 340.0], "layers": [{"poly": "diff_sample"}]},
             "lines": [
                 {"text": "なぜ地域でここまで偏ったのでしょうか。", "say": "なぜちいきでここまでかたよったのでしょうか。"},
                 {"text": "カギは明治4年の廃藩置県にあります。", "say": "カギはめいじよねんのはいはんちけんにあります。"},
                 {"text": "複数の藩を合併した県で1つの城下町を県名にすると、他の旧藩が猛反発しました。", "say": "ふくすうのはんをがっぺいしたけんでひとつのじょうかまちをけんめいにすると、ほかのきゅうはんがもうはんぱつしました。"},
             ]},
            {"label": "郡の名前のルール", "map": {"canvas": "japan", "from": [136.9, 35.4, 340.0], "to": [136.8, 35.8, 260.0], "layers": [{"poly": "diff_sample"}]},
             "lines": [
                 {"text": "そこで明治政府は町の名ではなく、県庁がある「郡の名前」を県名に採用したのです。", "say": "そこでめいじせいふはまちのなではなく、けんちょうがあるぐんのなまえをけんめいにさいようしたのです。"},
                 {"text": "名古屋城は愛知郡にあったため愛知県、金沢の周辺は石川郡から石川県になりました。", "say": "なごやじょうはあいちぐんにあったためあいちけん、かなざわのしゅうへんはいしかわぐんからいしかわけんになりました。"},
             ]},
            {"label": "戊辰戦争と東北", "map": {"canvas": "japan", "from": [140.8, 38.8, 420.0], "to": [140.9, 39.0, 320.0], "layers": [{"poly": "diff_sample"}]},
             "lines": [
                 {"text": "さらに地図で見逃せないのが、戊辰戦争との関係です。", "say": "さらにちずでみのがせないのが、ぼしんせんそうとのかんけいです。"},
                 {"text": "新政府と戦った仙台藩は宮城郡から宮城県へ、盛岡藩も岩手郡から岩手県に変わりました。", "say": "しんせいふとたたかったせんだいはんはみやぎぐんからみやぎけんへ、もりおかはんもいわてぐんからいわてけんにかわりました。"},
             ]},
            {"label": "九州7県が一致した理由", "map": {"canvas": "japan", "from": [130.8, 32.6, 380.0], "to": [130.8, 32.6, 300.0], "layers": [{"poly": "kyushu_match"}]},
             "lines": [
                 {"text": "一方、薩摩の鹿児島や肥前の佐賀など九州7県は城下町名が県名になりました。", "say": "いっぽう、さつまのかごしまやひぜんのさがなどきゅうしゅうななけんはじょうかまちめいがけんめいになりました。"},
             ]},
            {"label": "引っ越し組と開港場", "map": {"canvas": "japan", "from": [139.6, 35.8, 320.0], "to": [139.8, 36.2, 260.0], "layers": [{"poly": "diff_sample"}]},
             "lines": [
                 {"text": "もちろん戦争と無関係な「引っ越し組」もあります。", "say": "もちろんせんそうとむかんけいなひっこしぐみもあります。"},
                 {"text": "栃木県は最初の11年間、栃木町に県庁があり、後に北の宇都宮へ移りました。", "say": "とちぎけんはさいしょのじゅういちねんかん、とちぎまちにけんちょうがあり、のちにきたのうつのみやへうつりました。"},
                 {"text": "神奈川の横浜や兵庫の神戸は、開港場に近い宿場や港の名が残った例です。", "say": "かながわのよこはまやひょうごのこうべは、かいこうじょうにちかいしゅくばやみなとのながのこったれいです。"},
             ]},
            {"label": "28都府県と19道県", "map": {"canvas": "japan", "from": [136.5, 36.2, 950.0], "to": [137.0, 36.5, 1250.0], "layers": [{"poly": "diff_sample"}, {"poly": "kyushu_match"}]},
             "lines": [
                 {"text": "たった1枚の日本地図に、明治の合併と引っ越しの歴史がそのまま残っています。", "say": "たったいちまいのにほんちずに、めいじのがっぺいとひっこしのれきしがそのままのこっています。"},
                 {"text": "一致する28都府県と、名前の違う19道県。", "say": "いっちするにじゅうはちとふけんと、なまえのちがうじゅうきゅうどうけん。"},
                 {"text": "あなたの地元は一致する側と違う側のどちらに入っていますか？", "say": "あなたのじもとはいっちするがわとちがうがわのどちらにはいっていますか？"},
             ]},
        ],
    }
    checks.append((
        not k14_tun_leaked
        and chiri_mod._clean_cjk_label("⚡ 活断層・中央構造線") == "活断層・中央構造線"
        and k14_dc_box[0] >= 172 and k14_dc_box[2] < 920
        and not custom.chiri_problems(dict(k14_v41_base))
        and not custom.script_craft_problems(dict(k14_v41_base), name="2026-12-30-kenh14-19douken")
        and any("NHK geographic reading" in p for p in custom.chiri_problems({
            **k14_v41_base,
            "scenes": [k14_v41_base["scenes"][0], {
                "label": "NG",
                "lines": [{"text": "水深460メートルの海釜があります。", "say": "すいしんよんひゃくろくじゅうメートルのうみがまがあります。"}],
            }, *k14_v41_base["scenes"][2:]],
        }))
        and any("fx.depth" in p for p in custom.chiri_problems({
            **k14_v41_base, "fx": {"motion": True, "depth": True, "text": True, "enhance": True},
        })),
        "Channel 14 v4.1 (date >= 2026-12-30) keeps cross_section tunnel inside card, strips emoji tofu, fits danger_circle <920, locks NHK place readings & <=530c/670m ceiling",
    ))

    # Post-12/29 Audit Anti-Regression Locks (date >= 2026-12-30): Japanese lexical/kinsoku subtitle wrapping,
    # chiri non-CC local photo credits, ura 1-row top_lead/top_box gate, and Showa/Shoku/Edo metadata firewalls.
    from types import SimpleNamespace as _SNS
    render_mod.use_style("shoku")
    w_5pct = "\n".join(render_mod.caption_chunks("実は果汁の割合はわずか5％前後しかありません。"))
    w_kato = "\n".join(render_mod.caption_chunks("果糖ぶどう糖液糖や植物油脂が先頭なら要注意です。"))
    w_sura = "\n".join(render_mod.caption_chunks("これはプロセスチーズとすら呼べない別の食品です。"))
    render_mod.use_style("okane")
    w_2t = "\n".join(render_mod.caption_chunks("いわゆる2t車まで運転できるんです。"))
    w_8t_dot = "\n".join(render_mod.caption_chunks("総重量8t未満・最大積載量5t未満の車を運転できるという意味です。"))
    w_2017 = "\n".join(render_mod.caption_chunks("2017年3月以降の今の普通免許だと総重量3.5t未満までなので、"))
    ok_rows_dot = okane_mod._wrap_rows("総重量8t未満・最大積載量5t未満")
    render_mod.use_style("chiri")
    w_14km = "\n".join(render_mod.caption_chunks("九州と四国は最短わずか14キロなのに、"))
    w_1cho = "\n".join(render_mod.caption_chunks("建設費だけで1兆5200億円を超え、"))
    render_mod.use_style("kotoba")
    w_dake = render_mod.caption_chunks("急かさない男の前でだけ本能の警戒を解きます。")
    render_mod.use_style("news")

    chiri_dummy_photo = _PilImg.new("RGB", (800, 600), (30, 60, 90))
    chiri_local_p = _SNS(
        image=chiri_dummy_photo,
        creator="イメージ画像",
        page="",
        license="",
        focus=(0.5, 0.5),
        line=-1,
        note="",
    )
    chiri_rel = _SNS(
        kicker="日本の地図ミステリー",
        masthead="豊予海峡14kmの謎",
        title="豊予海峡14kmの謎",
        keywords=("14キロ",),
        extra={"chiri": {}, "scene_maps": [{"from": [132.0, 33.3, 40.0], "to": [132.0, 33.3, 30.0]}]},
    )
    chiri_stage = chiri_mod.ChiriEngine(
        [_SNS(label="関アジ", headline="速吸の瀬戸", value="", era="", lines=("速吸の瀬戸の関アジです。",))],
        chiri_rel,
        photos={0: [chiri_local_p]},
        offline=True,
    )
    _, chiri_img_credit = chiri_stage.render_scene_visual(
        0, 4.5, 6.0, 4.5, line_starts=[0.0],
    )

    checks.append((
        "5％前後" in w_5pct and "5％前\n後" not in w_5pct
        and "果糖ぶどう糖液糖" in w_kato
        and "チーズとすら" in w_sura and not any(r.startswith("すら") for r in w_sura.splitlines())
        and "2t車" in w_2t and "2t\n車" not in w_2t
        and "8t未満" in w_8t_dot and not any(r.startswith("・") for r in w_8t_dot.splitlines())
        and not any(r.startswith("・") for r in ok_rows_dot)
        and "2017年3月以降" in w_2017
        and "14キロなのに" in w_14km and not any(r.startswith("なのに") for r in w_14km.splitlines())
        and "1兆5200億円" in w_1cho
        and w_dake == ["急かさない男の前でだけ\n本能の警戒を解きます。"]
        and chiri_img_credit == "写真：イメージ画像 / VOICEVOX:青山龍星"
        and "(CC)" not in chiri_img_credit
        and any("top_lead" in p and "top_box" in p for p in custom.ura_problems({**k05_v41_khuon1, "stage": "find"}))
        and any("top_box" in p for p in custom.ura_problems({
            **k05_v41_khuon1,
            "scenes": [{
                **k05_v41_khuon1["scenes"][0],
                "ura": {**k05_v41_khuon1["scenes"][0]["ura"], "top_lead": "廃タイヤ回収の裏側", "top_box": "なぜ裏で月1000万円もの金の山に化けるのか"},
            }, *k05_v41_khuon1["scenes"][1:]],
        }))
        and not custom.ura_problems({
            **k05_v41_khuon1,
            "stage": "find",
            "scenes": [{
                **k05_v41_khuon1["scenes"][0],
                "ura": {**k05_v41_khuon1["scenes"][0]["ura"], "top_lead": "500円で捨てる廃タイヤ", "top_box": "裏で月1000万円のカラクリ"},
            }, *k05_v41_khuon1["scenes"][1:]],
        })
        and bool(custom.pick_metadata_problems(
            k06_v41_base,
            {"title": "File:Schoolkids with crossing guards in Shinagawa, 2018.jpg", "page": "https://commons.wikimedia.org"},
            "2-1", 2,
        ))
        and bool(custom.pick_metadata_problems(
            {"style": "magazine", "date": "2026-12-30", "title": "昭和の銀座と路面電車の記憶", "scenes": []},
            {"title": "File:Hiroshige Meisho Edo Hyakkei Nihonbashi.jpg", "page": "https://commons.wikimedia.org"},
            "2-1", 2,
        ))
        and bool(custom.pick_metadata_problems(
            {"style": "shoku", "date": "2026-12-30", "title": "日本のスーパーで買える本物チーズの見分け方", "scenes": []},
            {"title": "File:Bio-Emmentaler cheese package Migros.jpg", "page": "https://commons.wikimedia.org"},
            "2-1", 1,
        ))
        and bool(custom.pick_metadata_problems(
            {"style": "edo", "date": "2026-12-30", "title": "江戸の夜鳴きそば屋台と二八そば", "scenes": []},
            {"title": "File:Togakushi soba on bamboo zaru.jpg", "page": "https://commons.wikimedia.org"},
            "2-1", 2,
        ))
        and not custom.pick_metadata_problems(
            {"style": "shoku", "date": "2026-12-29", "title": "日本のスーパーで買える本物チーズの見分け方", "scenes": []},
            {"title": "File:Bio-Emmentaler cheese package Migros.jpg", "page": "https://commons.wikimedia.org"},
            "2-1", 1,
        ),
        "Post-12/29 audit locks compound numbers/dates/kinsoku/enclitic wrapping, clean chiri イメージ画像 credits, ura 1-row top_box gate & 2026-12-30+ metadata firewalls",
    ))

    # Post-Render Quality Gate (`tools/post_render_gate.py`) regression tests:
    # must pass clean rendered SRT/stills and reject every post-render bug class before publication to `origin/renders`.
    import tempfile as _tempfile
    import post_render_gate as prg_mod
    clean_srt_sample = (
        "1\n00:00:00,000 --> 00:00:02,800\n四国と九州は\n最短わずか14キロなのに、\n\n"
        "2\n00:00:02,800 --> 00:00:05,600\n建設費だけで\n1兆5200億円を超え、\n\n"
        "3\n00:00:05,600 --> 00:00:08,500\n急かさない男の前でだけ\n本能の警戒を解きます。\n"
    )
    with _tempfile.TemporaryDirectory() as td_prg:
        td_p = Path(td_prg)
        good_srt = td_p / "good.srt"
        good_srt.write_text(clean_srt_sample, encoding="utf-8")
        bad_kinsoku_srt = td_p / "bad_kinsoku.srt"
        bad_kinsoku_srt.write_text("1\n00:00:00,000 --> 00:00:02,500\n総重量8t未満\n・最大積載量5t未満\n", encoding="utf-8")
        bad_unit_srt = td_p / "bad_unit.srt"
        bad_unit_srt.write_text("1\n00:00:00,000 --> 00:00:02,500\nしかし塩分5％前\n後の調味梅干は、\n", encoding="utf-8")
        bad_2t_srt = td_p / "bad_2t.srt"
        bad_2t_srt.write_text("1\n00:00:00,000 --> 00:00:02,500\n引っ越し用の2t\n車でも4tを超え、\n", encoding="utf-8")
        bad_enclitic_srt = td_p / "bad_enc.srt"
        bad_enclitic_srt.write_text("1\n00:00:00,000 --> 00:00:02,500\n安い袋の裏にはチーズと\nすら書けません。\n", encoding="utf-8")
        bad_imbalance_srt = td_p / "bad_imb.srt"
        bad_imbalance_srt.write_text("1\n00:00:00,000 --> 00:00:02,500\n急かさない\n男の前でだけ本能の警戒を解きます。\n", encoding="utf-8")
        bad_orphan_srt = td_p / "bad_orphan.srt"
        bad_orphan_srt.write_text("1\n00:00:00,000 --> 00:00:02,500\n「何でも言える仲」は\n脆く、\n", encoding="utf-8")
        bad_cc_dir = td_p / "bad_cc_dist"
        bad_cc_dir.mkdir()
        (bad_cc_dir / "credits.txt").write_text("写真：イメージ画像 (CC) / VOICEVOX:青山龍星\n", encoding="utf-8")
        # Bare white-on-white otona subtitle still must fail contrast check, while charcoal-pill backed subtitle passes
        otona_bad_dir = td_p / "otona_bad" / "stills"
        otona_bad_dir.mkdir(parents=True)
        im_white = _PilImg.new("RGB", (1080, 1920), (205, 208, 212))
        from PIL import ImageDraw as _IDraw
        d_w = _IDraw.Draw(im_white)
        d_w.rectangle((0, 0, 1080, 760), fill=(48, 54, 64))
        for gy in (1186, 1204, 1222):
            d_w.rectangle((260, gy, 760, gy + 5), fill=(252, 252, 252))
        im_white.save(otona_bad_dir / "shot-03.jpg", quality=95)
        otona_good_dir = td_p / "otona_good" / "stills"
        otona_good_dir.mkdir(parents=True)
        im_backed = _PilImg.new("RGB", (1080, 1920), (205, 208, 212))
        d_b = _IDraw.Draw(im_backed)
        d_b.rectangle((0, 0, 1080, 760), fill=(48, 54, 64))
        d_b.rectangle((240, 1170, 780, 1242), fill=(18, 20, 26))
        for gy in (1186, 1204, 1222):
            d_b.rectangle((260, gy, 760, gy + 5), fill=(252, 252, 252))
        im_backed.save(otona_good_dir / "shot-03.jpg", quality=95)

        prg_ok = (
            not prg_mod.check_subtitles_srt(good_srt)
            and any("leading kinsoku" in p for p in prg_mod.check_subtitles_srt(bad_kinsoku_srt))
            and any("5％前後" in p for p in prg_mod.check_subtitles_srt(bad_unit_srt))
            and any("2t車" in p for p in prg_mod.check_subtitles_srt(bad_2t_srt))
            and any("detached enclitic" in p for p in prg_mod.check_subtitles_srt(bad_enclitic_srt))
            and any("2-row imbalance" in p for p in prg_mod.check_subtitles_srt(bad_imbalance_srt))
            and any("orphan <=2-char" in p for p in prg_mod.check_subtitles_srt(bad_orphan_srt))
            and any("fake '(CC)'" in p for p in prg_mod.check_credits_and_sources(bad_cc_dir, {"style": "chiri"}))
            and any("dark backing contrast" in p for p in prg_mod.check_cover_and_stills(td_p / "otona_bad", {"style": "otona"}))
            and not prg_mod.check_cover_and_stills(td_p / "otona_good", {"style": "otona"})
        )
    checks.append((
        prg_ok,
        "Post-Render Quality Gate (tools/post_render_gate.py) blocks SRT kinsoku/torn-unit/enclitic/imbalance/orphan bugs, fake (CC) credits & unbacked white-on-white otona subtitles",
    ))

    # Channel 10 ("misuteri" @yofukashi_misuteri dark historical-mystery cinema from 2026-12-31)
    # and Channel 11 ("chiri" scope="world" @nekosukizugi Natural Earth 50m geodesic world map from 2026-12-31)
    from news import misuteri as misuteri_mod
    import math as _math
    k10_mis_rev = misuteri_mod._cached_center_reveal_layer(
        "国が調査を禁じる禁足地", "仁徳天皇陵", (("仁徳天皇陵", "にんとくてんのうりょう"),),
    )
    k10_rev_box = k10_mis_rev.getbbox() or (0, 0, 0, 0)
    k10_base_im = _PilImg.new("RGB", (1080, 1920), (14, 18, 24))
    k10_sub_im = misuteri_mod.draw_misuteri_subtitle(
        k10_base_im,
        "全長486メートル、実は明治5年に崩れた石室から黄金の甲冑が見つかりました。",
        ("黄金の甲冑", "486メートル"),
    )
    k10_sub_diff = _PilChops.difference(k10_sub_im, k10_base_im).convert("L").point(lambda p: 255 if p > 8 else 0)
    k10_sub_box = k10_sub_diff.getbbox() or (0, 0, 0, 0)
    k10_shot_ph = _SNS(image=_PilImg.open(Path("stories/media/2026-12-30-kenh10-misuteri-test-15s/shot_00.jpg")), focus=(0.5, 0.48), move="push-in")
    k10_warped_0 = misuteri_mod._render_shot_at(k10_shot_ph, 0.0, 0, moment=0.0)
    k10_warped = misuteri_mod._render_shot_at(k10_shot_ph, 1.0, 0, moment=4.2)
    k10_motion_delta = float(np.abs(np.asarray(k10_warped, dtype=np.float32) - np.asarray(k10_warped_0, dtype=np.float32)).mean())

    k10_mis_story = {
        "stage": "script", "date": "2026-12-31", "title": "日本最大の禁足地「仁徳天皇陵」と空白の4世紀",
        "style": "misuteri", "kicker": "歴史ミステリー",
        "pace": {"speed": 1.12, "line_pause": 0.24, "scene_pause": 0.30}, "voice": 2.4,
        "fx": {"motion": True, "depth": False, "text": True, "face": True, "enhance": False},
        "searches": ["music:file:stories/media/music/owner-flute-1-long.mp3"],
        "music": {"pick": "1-1", "volume": 0.42},
        "scenes": [
            {"misuteri": {"lead": "国が調査を禁じる禁足地", "title": "仁徳天皇陵", "ruby": [["仁徳天皇陵", "にんとくてんのうりょう"]]},
             "lines": [{"text": "日本最大の禁足地「仁徳天皇陵」。ピラミッドを超える巨大墓なのに今も立ち入りが禁じられている。", "say": "にほんさいだいのきんそくち、にんとくてんのうりょう。ピラミッドをこえるきょだいばかなのにいまもたちいりがきんじられている。"}]},
            *[{"lines": [
                {"text": f"全長{480 + i}メートルの敷地には今も調査が許されない謎の石室が眠る。", "say": "ぜんちょうよんひゃくはちじゅうろくメートルのしきちにはいまもちょうさがゆるされないなぞのせきしつがねむる。"},
                {"text": f"明治{i + 1}年の記録には黄金の甲冑が記されていたが直後に封鎖された。", "say": "めいじごねんのきろくにはおうごんのかっちゅうがしるされていたがちょくごにふうさされた。"},
            ]} for i in range(1, 8)],
        ],
    }

    world_countries = chiri_mod.load_world_countries()
    world_polys = chiri_mod.resolve_polygons({
        "japan": {"country": "JPN", "bbox": [127.0, 26.0, 146.2, 45.8], "color": "#f43f5e"},
        "germany": {"country": "DEU", "color": "#38bdf8"},
        "uk": {"country": "英国", "color": "#38bdf8"},
    })
    # Verify exact geodesic distance preservation when transporting Hokkaido->Kyushu across latitudes onto Europe
    jp_arc = [[(141.93, 45.52), (130.66, 31.00)]]
    eu_arc = chiri_mod._shift_rings_equal_area(jp_arc, (137.5, 37.2), (6.3, 46.9), 1.0, rotate_deg=-56.0)

    def _hav_km(p1, p2):
        la1, lo1, la2, lo2 = map(_math.radians, (p1[1], p1[0], p2[1], p2[0]))
        a = _math.sin((la2 - la1) / 2) ** 2 + _math.cos(la1) * _math.cos(la2) * _math.sin((lo2 - lo1) / 2) ** 2
        return 2 * 6371.0 * _math.asin(_math.sqrt(a))

    d_jp_km = _hav_km(jp_arc[0][0], jp_arc[0][1])
    d_eu_km = _hav_km(eu_arc[0][0], eu_arc[0][1])

    checks.append((
        k10_warped.size == (1080, 1920)
        and k10_motion_delta >= 12.0
        and k10_rev_box[0] >= 120 and k10_rev_box[2] < 920 and 620 <= k10_rev_box[1] <= 940
        and k10_sub_box[0] >= 120 and k10_sub_box[2] < 920 and k10_sub_box[3] < 1460
        and "。" not in misuteri_mod._strip_subtitle_punct("全長486メートル。実は、謎がある。")
        and "、" not in misuteri_mod._strip_subtitle_punct("全長486メートル。実は、謎がある。")
        and not custom.misuteri_problems(k10_mis_story)
        and any("fx.depth" in p for p in custom.misuteri_problems({**k10_mis_story, "fx": {"depth": True}}))
        and not stops(story("禁足地「仁徳天皇陵」の謎。", style="misuteri", kicker="歴史ミステリー"), 10, name="2026-12-31-x")
        and stops(story("神社の作法。", style="jinja", kicker="神社の作法"), 10, name="2026-12-31-x")
        and not stops(story("神社の作法。", style="jinja", kicker="神社の作法"), 10, name="2026-12-30-x")
        and not stops(story("世界地図の錯覚。", style="chiri", kicker="世界の地図ミステリー", chiri={"scope": "world"}), 11, name="2026-12-31-x")
        and stops(story("飛行機の謎。", style="tabi", kicker="世界の衝撃雑学"), 11, name="2026-12-31-x")
        and stops(story("世界地図の錯覚。", style="chiri", chiri={"scope": "world"}), 14, name="2026-12-31-x")
        and not stops(story("岩手県の広さ。", style="chiri", chiri={"theme": "nekosuki"}), 14, name="2026-12-31-x")
        and len(world_countries) >= 200
        and all(len(world_polys[k]["rings"]) >= 1 for k in ("japan", "germany", "uk"))
        and abs(d_jp_km - d_eu_km) < 3.0,
        "Channel 10 misuteri (@yofukashi_misuteri Furigana Ruby + warpAffine) & Channel 11 chiri world scope (Natural Earth 50m geodesic spherical projection) pass all locks from 2026-12-31",
    ))

    # Channel 11 offline national flag badges (`news/data/world_flags.zip`, `glass_cards` + `map_labels` + auto-detection)
    flags_map = chiri_mod._world_flags_bytes()
    jp_badge = chiri_mod.render_flag_badge_rgba("JP", width=45, height=30, radius=6, pad=5)
    gb_badge = chiri_mod.render_flag_badge_rgba("GBR", width=33, height=22, radius=5, pad=4)
    auto_world_flags = chiri_mod.resolve_flag_codes({}, "北端：北海道", "ロンドン（英国）", max_flags=2, auto_detect=True)
    auto_dom_off = chiri_mod.resolve_flag_codes({}, "北端：北海道", max_flags=2, auto_detect=False)
    bad_flag_caught = any(
        "unknown national flag code" in p
        for p in custom.chiri_problems({
            "style": "chiri", "trial": True, "date": "2026-12-30", "masthead": "世界地図の錯覚\n日本と欧州",
            "chiri": {
                "scope": "world", "theme": "nekosuki",
                "canvases": {"eu": {"box": [-10, 35, 25, 60], "z": 5}},
                "polygons": {"jp": {"country": "JPN", "color": "#f43f5e"}},
            },
            "scenes": [{
                "map": {
                    "canvas": "eu", "from": [6, 47, 2200],
                    "layers": [{"poly": "jp"}],
                    "glass_cards": [{"at": [6, 47], "flag": "ZZ", "title": "テスト", "lines": ["100km"]}],
                },
                "lines": ["テストです。"],
            }],
        })
    )
    checks.append((
        len(flags_map) >= 240
        and jp_badge is not None and jp_badge.size == (55, 40)
        and gb_badge is not None and gb_badge.size == (41, 30)
        and auto_world_flags == ("jp", "gb")
        and auto_dom_off == ()
        and bad_flag_caught,
        "Channel 11 chiri world maps bundle >=240 offline official national flags, render rounded badges on glass_cards/map_labels, auto-detect on scope=world, and reject unknown codes",
    ))

    # Cinema v5.0 Firewall (2026-12-31+): retired styles/channels blocked, K01 conflict-setup hook allowed, K10 Subject-First, Long-01/02 gates
    from news import rekishi as rekishi_mod
    v5_k01_conflict = {
        **k01_v41_base,
        "date": "2026-12-31",
        "title": "小学校卒の大蔵大臣・田中角栄が東大エリート官僚を一瞬で心服させた伝説の1分訓示",
        "kicker": "政治家の決断",
        "scenes": [
            {
                "era": "大蔵大臣・田中角栄",
                "headline": "東大エリート官僚が\n冷笑した小学校卒の大臣",
                "lines": [
                    {
                        "text": "小学校卒の田中角栄が大蔵大臣として乗り込んだ日、東大出身の官僚たちは冷ややかな視線で彼を見下していた。",
                        "say": "しょうがっこうそつのたなかかくえいがおおくらだいじんとしてのりこんだひ、とうだいしゅっしんのかんりょうたちはひややかなしせんでかれをみくだしていた。",
                    },
                    {
                        "text": "学歴のない大臣に国家予算がわかるはずがないと誰もが値踏みしていたのである。",
                        "say": "がくれきのないだいじんにこっかよさんがわかるはずがないとだれもがねぶみしていたのである。",
                    },
                ],
            },
            *k01_v41_base["scenes"][1:],
        ],
    }
    checks.append((
        all(
            any("Cinema v5.0 firewall" in p for p in custom.validate({
                "stage": "script", "date": "2026-12-31", "title": "旧チャンネル遮断テスト",
                "style": old_st, "voice": 2.4, "searches": [],
                "scenes": [{"headline": "旧", "lines": [{"text": "テストです。", "say": "テストです。"}]}],
            }))
            for old_st in ("kagaku", "jintai", "yasei", "ura", "showa_cinema", "okane", "edo", "shoku", "jinja", "tabi", "koshitsu", "neon", "2ch")
        )
        and all(
            stops(story("旧チャンネル遮断。", style=old_st), ch_num, name="2026-12-31-retired-test")
            for ch_num, old_st in ((2, "kagaku"), (3, "jintai"), (4, "yasei"), (6, "showa_cinema"), (7, "okane"), (8, "edo"), (9, "shoku"))
        )
        and stops(story("旧皇室フレーム遮断。", style="koshitsu", kicker="皇室の物語"), 1, name="2026-12-31-x")
        and stops(story("旧ネオン遮断。", style="neon"), 13, name="2026-12-31-x")
        and not stops(story("日本史長尺。", style="rekishi", rekishi={"theme": "nihonshi"}), 8, name="2026-12-31-long01")
        and stops(story("世界史誤配。", style="rekishi", rekishi={"theme": "sekaishi"}), 8, name="2026-12-31-long01")
        and not stops(story("世界史長尺。", style="rekishi", rekishi={"theme": "sekaishi"}), 6, name="2026-12-31-long02")
        and stops(story("日本史誤配。", style="rekishi", rekishi={"theme": "nihonshi"}), 6, name="2026-12-31-long02")
        and not custom.k1_safety_problems(v5_k01_conflict, extra_text=k01_valid_cap)
        and any("Subject-First Hook" in p for p in custom.misuteri_problems({
            **k10_mis_story,
            "scenes": [
                {
                    **k10_mis_story["scenes"][0],
                    "lines": [{"text": "ピラミッドを超える世界最大級の巨大な墓でありながら今も調査を禁じる禁足地「仁徳天皇陵」。", "say": "ピラミッドをこえるきょだいばかなのにたちいりをきんじるきんそくちにんとくてんのうりょう。"}],
                },
                *k10_mis_story["scenes"][1:],
            ],
        }))
        and not rekishi_mod.rekishi_problems({
            "style": "rekishi", "date": "2026-12-31", "rekishi": {"theme": "sekaishi"},
            "scenes": [{"lines": [{"text": "なぜ中国史上初の統一王朝『秦』は、わずか15年で滅び去ったのか。", "say": "なぜちゅうごくしじょうはつのとういつおうちょうしんは、わずかじゅうごねんでほろびさったのか。"}]}],
        })
        and any("1-sentence direct paradox question" in p for p in rekishi_mod.rekishi_problems({
            "style": "rekishi", "date": "2026-12-31", "rekishi": {"theme": "sekaishi"},
            "scenes": [{"lines": [{"text": "紀元前221年、始皇帝はついに中華全土を統一し巨大な帝国を築き上げた。", "say": "きげんぜんにひゃくにじゅういちねん、しこうていはいだいなるていこくをきずきあげた。"}]}],
        })),
        "Cinema v5.0 firewall blocks all 13 retired styles & 7 retired channels from 2026-12-31, allows K01 narrative conflict setup hook, and enforces K10 Subject-First & Long-02 0.0s paradox question",
    ))

    # Cinema v5.1 Master Upgrade tests (Broadcast -14.5 LUFS Vocal-First mixer, K05 crimson cover/dark-ink law/stat_card,
    # K10 hybrid aerial+122px title, K12 62px scrim, K13 Scene-1 pill fix + 2-role dialogue, K11/K14 Frame-0 drag, tiktok_preflight)
    from news import fushi as fushi_mod, voice as voice_mod
    from news.custom import Music as _Music
    from news.story import Beat as _Beat
    import tiktok_preflight as pf_mod

    render_mod.use_style("misuteri")
    render_mod.use_voice(2.4)
    _, mis_aud_map = render_mod.music_args(_Music("/tmp/flute.mp3", "flute", "", "", "", 0.44, 0.0), 65.0)
    mis_aud_graph = " ".join(mis_aud_map)
    render_mod.use_style("news")
    audio_v51_ok = (
        "acompressor=threshold=-20dB:ratio=2.2" in mis_aud_graph
        and "aformat=sample_rates=44100:channel_layouts=mono,asplit=2[v_main][sc]" in mis_aud_graph
        and "loudnorm=I=-14.5:TP=-1.5:LRA=6" in mis_aud_graph
        and "equalizer=f=1100:t=q:w=1.2:g=-3.5" in mis_aud_graph
        and "equalizer=f=2600:t=q:w=1.4:g=-2.5" in mis_aud_graph
        and "equalizer=f=880" not in mis_aud_graph
        and "volume=13." not in mis_aud_graph
        and any(f"loudnorm=I=-{lv}" in mis_aud_graph for lv in ("35.", "36.", "37.", "34."))
        and "alimiter=limit=0.95" in mis_aud_graph
    )

    # K05 fushi v5.1: crimson cover box, solid dark/crimson ink law banner (zero white-on-white), Yen stat_card
    f_cov = fushi_mod._cached_white_cover_header("昇給100万円なのに\n[手取り半減の罠]", "")
    f_cov_arr = np.asarray(f_cov.convert("RGB"), dtype=np.int16)
    has_crimson_box = bool(((f_cov_arr[..., 0] >= 185) & (f_cov_arr[..., 1] <= 35) & (f_cov_arr[..., 2] <= 65)).sum() >= 500)
    f_law = fushi_mod._cached_law_banner("1. 隠れ社会保険15万円\n手取りは実質半分")
    f_law_rgb = np.asarray(f_law.convert("RGB"), dtype=np.int16)
    f_law_a = np.asarray(f_law.getchannel("A"), dtype=np.uint8)
    # Interior text area must have dark/crimson ink pixels (never washed-out white-on-white)
    f_law_ink = ((f_law_a[22:-22, 22:-22] > 200) & (f_law_rgb[22:-22, 22:-22, 1] < 90)).sum()
    f_stat = fushi_mod._render_fushi_stat_card({
        "title": "年収850万円の手取り現実",
        "rows": [{"label": "昇給額", "value": "+100万円"}, {"label": "手取り増", "value": "+52万円", "accent": True}],
    })
    fushi_v51_ok = (
        has_crimson_box
        and int(f_law_ink) >= 200
        and f_stat.width >= 760 and f_stat.height >= 240
        and any("<= 28 chars" in p for p in custom.fushi_economy_problems({
            "style": "fushi", "date": "2027-01-01", "title": "手取りの罠",
            "scenes": [
                {"lines": [{"text": "昇給100万円なのに手取りが半分消えてしまう本当に残酷な日本の税金の罠について。", "say": "しょうきゅうひゃくまんえんなのにてどりがはんぶんきえるわな。"}]},
                *[{"lines": [{"text": f"年間{i * 10}万円と30%の壁が2027年も続く。", "say": "ねんかんじゅうまんえんとさんじゅっぱーせんとのかべがつづく。"}] * 3} for i in range(1, 6)],
            ],
        }))
    )

    # K10 misuteri v5.1: brighter #FF1E27 title + hybrid aerial Scene 1 allowed on 2027-01-01
    k10_rev_v51 = misuteri_mod._cached_center_reveal_layer("", "禁足地", ())
    k10_rev_arr = np.asarray(k10_rev_v51.convert("RGB"), dtype=np.int16)
    k10_bright_red = int(((k10_rev_arr[..., 0] >= 240) & (k10_rev_arr[..., 1] <= 45) & (k10_rev_arr[..., 2] <= 55)).sum())
    k10_hybrid_ok = not custom.ai_fleet_problems({
        "style": "misuteri", "date": "2027-01-01", "stage": "render",
        "searches": ["wiki:仁徳天皇陵", "file:stories/media/k10/shot_01.jpg"],
        "scenes": [
            {"photo": [{"pick": "1-1"}, {"pick": "2-1"}], "lines": ["a"]},
            {"photo": [{"pick": "2-1"}, {"pick": "2-1"}], "lines": ["b"]},
        ],
    })

    # K12 kotoba v5.1: localized dark scrim behind bright-white anime background while keeping x>=930 untouched
    k12_white_bg = _PilImg.new("RGB", (1080, 1920), (244, 244, 244))
    kotoba_mod._draw_book_story_caption(k12_white_bg, "ただ静かに皿を下げます。", "#ffffff", 0.01, span=2.0)
    k12_scrim_darkened = float(np.asarray(k12_white_bg.crop((320, 910, 760, 1010)).convert("L"), dtype=np.float32).mean()) < 225.0
    k12_rail_clean = all(k12_white_bg.getpixel((x, 960)) == (244, 244, 244) for x in range(930, 1080))

    # K13 otona v5.1: Scene 1 must NOT render bottom Washi pill (only final scene), + 2-role voice_credit
    with _tempfile.TemporaryDirectory() as td_k13:
        td13 = Path(td_k13)
        ot_rel = SrcRelease("", "夫婦", dt_date(2027, 1, 1), "", (), "otona", "毎日の一言が夫婦を救う", None, 1.13, 0.24, 0.40, None, 2.4, "長年連れ添った夫婦の差")
        ot_beats = [
            _Beat("1", "", ("長年連れ添った夫婦が静かにすれ違う瞬間。",), "photo"),
            _Beat("2", "", ("毎日の小さな一言が二人の未来を変える。",), "photo"),
        ]
        ot_dark_ph = _SNS(image=_PilImg.new("RGB", (1080, 1920), (42, 48, 56)), title="a.jpg", file="a.jpg", page="", move="push-in", focus=(0.5, 0.5), depth=False, clip=None, footage=None)
        kotoba_mod.stills_cinema_v3(ot_beats, ot_rel, {0: [ot_dark_ph], 1: [ot_dark_ph]}, td13)
        sc1_im = np.asarray(_PilImg.open(td13 / "scene-01.jpg").convert("L"), dtype=np.float32)
        sc2_im = np.asarray(_PilImg.open(td13 / "scene-02.jpg").convert("L"), dtype=np.float32)
        # Bottom pill zone y=1425..1436 (strictly below max_y_bot=1424 of glass pill, inside Washi pill y=1374..1438)
        k13_sc1_no_pill = float(sc1_im[1425:1436, 360:720].mean()) < 100.0
        k13_sc2_has_pill = float(sc2_im[1425:1436, 360:720].mean()) > 175.0
    duo_credit = voice_mod.voice_credit("", beats=[_Beat("1", "", ("a", "b"), "photo", voice_roles=("husband", "aivis:まお/おちつき"))])

    # K11/K14 chiri v5.1 + tools/tiktok_preflight.py gates
    cs_bare = chiri_mod.draw_cross_section_card(
        _PilImg.new("RGBA", (1080, 1920), (0, 0, 0, 0)),
        {"title": "岩手県の標高断面", "points": [[0, 0], [5, 1900], [10, 0]]},
        progress=1.0,
    )
    cs_bare_arr = np.asarray(cs_bare.convert("RGB"), dtype=np.int16)
    # Auto peak yellow dot/label appears in upper plot zone (y=520..680)
    cs_has_auto_peak = int(((cs_bare_arr[520:680, 220:860, 0] >= 240) & (cs_bare_arr[520:680, 220:860, 1] >= 210) & (cs_bare_arr[520:680, 220:860, 2] <= 90)).sum()) >= 30
    k11_bad_cap_caught = any(
        "あなたの県" in p
        for p in custom.caption_v51_problems(
            "世界地図\nすごい。\nあなたの県ではどう？\n\n#世界地図 #地理 #雑学 #日本\n\n画像出典: credits.txt",
            {"style": "chiri", "chiri": {"scope": "world"}},
        )
    )
    credits_leak_caught = any(
        "credits.txt" in p
        for p in custom.caption_v51_problems(
            "題\n文です。文です。\n\n#歴史 #日本 #政治 #雑学\n\n画像出典: イメージ画像（credits.txt）",
            {"style": "magazine"},
        )
    )
    with _tempfile.TemporaryDirectory() as td_pf:
        pf_d = Path(td_pf)
        (pf_d / "stills").mkdir()
        for idx_dk in range(2, 6):
            _PilImg.new("RGB", (1080, 1920), (14, 14, 16)).save(pf_d / "stills" / f"scene-0{idx_dk}.jpg")
        pf_bad_cap = pf_d / "bad.txt"
        pf_bad_cap.write_text("題\n文1。文2。\n\n#a #b #c #d #e #f #g\n\n画像出典: credits.txt\n", encoding="utf-8")
        pf_good_cap = pf_d / "good.txt"
        pf_good_cap.write_text("題\n文1。文2？\n\n#歴史 #日本 #政治 #雑学\n\n画像出典: イメージ画像・公的資料より作成\n", encoding="utf-8")
        pf_probs = pf_mod.run_preflight(pf_d, {"style": "otona", "date": "2027-01-01"}, caption_path=pf_bad_cap, duration=78.5)
        pf_clean_probs = pf_mod.run_preflight(None, {"style": "magazine", "date": "2027-01-01"}, caption_path=pf_good_cap, duration=65.0)

    checks.append((
        audio_v51_ok
        and fushi_v51_ok
        and k10_bright_red >= 300 and k10_hybrid_ok
        and k12_scrim_darkened and k12_rail_clean
        and k13_sc1_no_pill and k13_sc2_has_pill and duo_credit == "VOICEVOX:青山龍星、AivisSpeech:まお"
        and cs_has_auto_peak and k11_bad_cap_caught and credits_leak_caught
        and any("preflight brightness" in p for p in pf_probs)
        and any("preflight pacing" in p for p in pf_probs)
        and any("credits.txt" in p for p in pf_probs)
        and not pf_clean_probs,
        "Cinema v5.1 Master Upgrade passes all audio (-14.5 LUFS + Vocal Pocket EQ), K05 crimson/dark-ink/stat_card, K10 aerial+122px, K12 scrim, K13 Scene-1 pill fix + 2-role voice, K11/K14 auto-peak & tiktok_preflight gates",
    ))

    failed = [what for passed, what in checks if not passed]
    for what in failed:
        print(f"FAILED: {what}")
    if failed:
        sys.exit(1)
    print(f"video_issue_test: {len(checks)} checks ok")


if __name__ == "__main__":
    main()
