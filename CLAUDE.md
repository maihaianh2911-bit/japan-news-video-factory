# japan-news-video-factory — notes for Claude

## The common rules — every channel of this repo (owner, 26/11/2026)
The owner asked for one list of the rules that hold for every channel, went through it in a chat and said "đẩy bản
quy tắc chung của mày thay cho bản cũ đi" (26/11/2026). It replaces the "Iron rules" of 16/11/2026 and "The owner's
rule changes of 19/11/2026", and **it wins over any older sentence in this file or in `AGENT_JNEWS.md`**. The rules
keep the numbers the owner saw in the chat (12b included). Where an older sentence says "iron rule 1, 2, 3", read
common rules 1, 2, 3; "rule change 1 … 6" are common rules 7, 10, 9, 11, 20, 17. What differs from channel to
channel (the length, the hook pattern, the frame, the voice and its speed, the music, the issue title) is not here:
it stands in that channel's own section.

**A. Iron rules**
1. **The video is in Japanese (tiếng Nhật)**: the voice (a Japanese VOICEVOX voice), the script lines, the
   subtitles and the on-screen text. A script in another language is put into Japanese first. Check the language
   of `lines` and the voice before the voice step, and again on the finished video. A video in the wrong language
   is not delivered: fix it and render again.
2. **Vertical (1080×1920), and never under 61 seconds** (owner, 19/11/2026: "chỉ cần trên 61s"; the "60 seconds"
   of the older text is gone). Under 61 s: add true scenes and details of the same story, never padding, and tell
   the owner what was added. Only exception: a trial or sample video — the owner says so, or the issue title or
   notes say `thử`, `mẫu`, `test` or `demo`. **The machine holds to it since 04/12/2026** (as in
   `japan-remix-video-factory`): `python -m news` refuses a voice under 61 s before the video is made (the run fails
   and the issue says why), unless the story carries `"trial": true` or its name has `thu`, `mau`, `test` or `demo`
   (`2026-11-30-thu-jidai-takamatsu`). A real video is measured with `tools/readings.py` first, so it never gets there.
3. **Every video is 61–65 seconds; only the film channel is longer, 2–3 minutes** (owner, 26/11/2026: "trừ phim
   ra, còn lại cho về hết 61-65s"; before, each channel had its own length: `ts` up to 80 s, history up to 138 s).
   A script that runs longer is cut to its main thread and its most gripping details, never delivered long. `python -m
   news` refuses a voice over 67 s before encoding (2 s allowance for VOICEVOX pause variance over a 65 s estimate),
   unless `"trial": true` or a trial name.
4. **A channel's own rules are for that channel only** (owner, 26/11/2026: "Đừng dùng luật của kênh phim vào
   đây"). A new channel that has no rules of its own yet follows these common rules and nothing else; ask the
   owner for the rest, never borrow another channel's rule.

**B. The script**
5. **Nothing is built before the owner approves the script** (owner, 21/11/2026: "đã chốt kịch bản đâu mà dựng").
   A script Claude wrote or changed is shown in the chat; no issue, no story file, no push and no search before a
   clear yes ("ok", "chốt", "dựng đi"). A remark about the script ("cuốn hơn", "61s thôi") asks for a new draft.
   (An issue the owner opens from the form with a script is the go-ahead for that script: unattended, Claude says
   on the issue what it changed.)
6. **A script is shown as one continuous text**: the Japanese in one piece, then its Vietnamese meaning in one
   piece; never cut into numbered scenes or bullet points (owner, 18/11/2026).
7. **A script the owner sends may be improved** (owner, 19/11/2026: "Sửa cả kịch bản tao gửi"): cut, add, rewrite
   so that it is better and more gripping, keeping the owner's story and main idea. Say what was changed.
8. **A story, never an encyclopedia**: told like a storyteller, every sentence a new idea (nothing said twice),
   the sentences linked into one flowing narration. If the story itself is not gripping, say so and propose
   another one instead of sending a dull script.
9. **The telling may be dramatised** (feelings, a narrator's lead-in, suspense, the order of the telling); **an
   event or a quote of a real person is never made up and told as a fact.**
10. **Rumours and unconfirmed details may be told. The narration has no hedging words** (owner, 24–25/11/2026:
    no 「…といいます」「…と噂されています」「…らしい」「…ようです」); **what is unconfirmed is said in the posting
    caption only**, in a ※ note (which part is a rumour, what is known). Asked on 26/11/2026 whether the narration
    should name its source for a grave claim about a living person, the owner said: "ko, ghi vào caption thôi".
    Again on 26/11/2026: "cho phép sử dụng tin đồn, k ép phải đúng 100% sự thật, sẽ ghi ở caption sau" — a rumour
    someone has told (the press, social media, the owner's source video) may be used; Claude only never makes one up
    (rule 9). A narrator's line such as 「長く語り継がれてきました」 is not a hedge and may stay (owner, of the hook
    of `masako-rikon` with 「僕は、皇太子である前に、君の夫だ」: "2 câu đó rất hay"): it adds feeling, not doubt.
11. **The ending is free** (owner, 19/11/2026: "Tự do, miễn hay"), and not the same form on every video. An ending
    that comes back to the opening brings something new; it never reads the opening line again.

**C. The hook**
12. **What the hook says.** The first line is one complete sentence that someone who has never heard of the story
    understands: who, what happened, and the one thing of the story worth remembering (a contrast, a number, or a
    real quote). A name the Japanese audience recognises at once stands in the first line; an unknown name comes
    later. A channel with a hook pattern of its own follows it (the business channel: 「…の生みの親」).
12b. **The hook has no length to aim at: it only has to say the whole idea** (owner, 26/11/2026: "hook chỉ cần
    hết ý là đc"; the "about 44–48 characters" of the earlier text is gone). Only what the screen holds stays:
    the line printed big on the first picture (`"quote": true`) takes at most 4 rows, 56 characters; a longer
    first sentence is split in two lines of the story, the first part the big quote, the rest a normal line, the
    words unchanged. A hook read for more than 5 seconds needs two pictures in the first scene.
13. **The hook is on screen from the very first frame; the first picture moves from the first frame** (`push-in`
    or `punch-in`, never `hold`) **and stays at most 5 seconds.** (Since 26/11/2026 for every channel; it was the
    star channel's rule.)

**D. The pictures** (the detail of 15 and 16, and what the machine watches: "The picture rules of the edit" below)
14. **AI pictures are allowed** (owner, 29/11/2026: "Bỏ luật cấm ảnh AI"; until then: real pictures only, never a picture an image generator made up). Claude has no image generator: an AI picture is one found by a search (`web:`, `page:`) or one the owner makes from a prompt Claude writes. What stays, because common rule 9 stays (an event or a quote of a real person is never made up and told as a fact): **a real person is shown by a real photograph**, and an AI picture never stands for a real person in a moment that did not happen, nor passes as a press photo, a film still or a real work. AI pictures show what has no photograph: a scene of the past, an era, a mood, an object, an unnamed crowd. A video that carries one says so in a ※ note of its caption (「一部の画像はAIで生成したイメージです」), and the owner switches on the platform's AI-content label when posting a realistic one (TikTok and YouTube ask for it). Claude still looks at every picture itself. A colourised copy of a real black-and-white
    photograph is a real picture (owner, 26/11/2026: "ảnh có màu ko tính là ảnh AI"). The narrator characters
    (the samurai, the Shiba) were drawn by ChatGPT for the owner.
15. **The first picture is the best of the video**: sharp, the face of the main person clear (or a place or a
    thing the Japanese audience recognises at once), right for the hook line, a photograph (not a newspaper page,
    a document or a collage with text), the face in the upper half of the frame.
16. **Faces**: the whole face stays in the frame while the picture zooms or pans; no text lies over a face; in a
    picture of several people the one spoken of is the clearest; never a picture in which that person's face is
    very small.
17. **Every scene has its own fitting picture; a scene whose words last over 6 seconds has at least two** (about
    6.5 kana a second at speed 1.0); **every picture moves** (no `hold`). A picture with a logo, a watermark or
    burnt-in text, or a small blurred copy, is left out.
18. **The picture library first** (`python tools/library.py`), the searches for what it lacks; a pick that passed
    the review is kept in the library. When no picture passes, search again or tell the owner which scene lacks
    one: a poor picture is never taken just to be done.
19. **The picture review before the render**: every pick is checked against the words spoken while it is on
    screen and against the title and page of its source (the right person, the right event).
20. **The pictures, the footage, the voice and the music of a video the owner sends may be used** (owner,
    19/11/2026). The owner was told the risk (music under copyright is recognised by YouTube; the more of the
    source a video carries, the more it counts as reused content). The engine cannot put a sound of the source
    into a video yet: that needs new code and a trial the owner approves.

**E. Frame, voice, music**
21. **One voice for every channel: 青山龍星, held by the machine** (owner, 26/11/2026: "quay hết về giọng nam cũ của
    kênh hoàng gia"; 27/11/2026, after videos of that day still came out in もち子さん and 玄野武宏: "Ép tất cả các
    kênh quay về giọng nhật cũ, k đổi lung tung nữa, giọng nam cũ của kênh hoàng gia nhật ấy"). The voice step
    reads every line with 青山龍星/ノーマル whatever the story says: a `"speaker"` key is not read
    (`news/voice.py`, `voice_name`; `python -m news.custom` warns of it), so leave it out. No voice trials and no
    other voice offered to the owner. **No channel has a fixed frame, and the look is never a hard rule** (owner,
    26/11/2026: "tao ko muốn có luật cứng như kiểu khung hay full hình… vì luật cứng thì có video phù hợp có
    video ko phù hợp"): the frame, the narrator character, the moves and the cuts are chosen for each video by
    its pictures and its story ("Frame and voice by content"). Where a channel's own rules name a frame (history
    `band`, `ts` `full`), that is where to start, not a must; say in one line which frame and why. One exception the owner made
    (26/11/2026): the imperial-family kind keeps a set of three frames and turns among them (its block in "The
    rules of each kind of video"); the history kind has one frame for each of its three kinds of content (owner,
    27/11/2026: "chốt 3 khung cho 3 loại nội dung", its block). Two things
    the engine ties: a narrator character stands only in the `band` frame, and `full` needs tall, sharp pictures.
    The speed of the voice and the music are the channel's own rule.

**F. Checks and delivery — check before the render, render once** (owner, 26/11/2026: a check that comes only
after the render means rendering again, "như thế sẽ mất thêm nhiều hạn mức")

Before the render (no render is spent):
22. **The reading.** `python tools/readings.py stories/<name>.json` (`pip install pyopenjtalk`) prints every line
    as the voice engine's dictionary reads it. Look at names, numbers and kanji with several readings; a wrong
    one is written `{"text": …, "say": "<kana>"}` in the story, and the tool is run again.
23. **The length.** The same tool estimates the voice from that reading and the real speed of the voice (measured
    on 34 videos: 0.5 s off on average, 1.8 s at most), never from the written characters. Aim at an
    estimate of 63–64 s: the tool warns under 63 s and over 64 s (only the film channel is longer, common rule 3).
    **Since 30/11/2026 it also counts the pauses at quote marks inside a line (「」『』) and at every ・**: three of the
    four videos of that day came out 2–2.5 s longer than estimated for want of them and were rendered again. On 17
    videos the estimate is now 0.6 s off on average, 1.9 s at most; a video estimated over 64 s can come out over
    65 s. The lengths written beside the model scripts in the blocks below were measured before this change:
    measure a script again before the build.
24. **The pictures.** Rule 19 on the preview (the stills of every scene and `tools/review_picks.py`), and every
    `warning:` of the preview settled (a cut face, text over a face); and no face that is very small.
25. **The caption** is written and checked (`python -m news.captions`) before the render, and pushed with it.

After the render (light):
26. **One overall look at the finished video, start to end, once**: one frame a second on sheets (`ffmpeg -i
    video.mp4 -vf "fps=1,scale=320:-1,tile=6x3" sheet-%02d.jpg`: the moves, the text, the faces), and the
    machine's numbers (the real length over 61 s, the right voice). Not a second and a third viewing. Take the
    one file, not the whole `renders` branch (10 GB): `gh api "repos/maihaianh2911-bit/japan-news-video-factory/
    contents/<name>/video.mp4?ref=renders" -H "Accept: application/vnd.github.raw" > video.mp4` (a file under
    100 MB; `status.json`, `sources.json` and `subtitles.srt` the same way).
27. **Faults found there are gathered, fixed in one push and rendered again once.** A fault of the caption alone:
    push the caption alone (only the caption is published, the video is not made again).
28. **Listening to the video** (`tools/listen.py`) only for the first video in a new voice, or when a name is not
    in the dictionary.

Delivery:
29. **Only the finished video is sent**: the video file and its caption file in the chat, with the links. No
    previews, stills or progress pictures. The files are the ones `python tools/video_issue.py --deliver` names
    `kenh<N>-<name>.mp4` from the issue's title, and the message starts with `Kênh <N> · <channel name>` (owner,
    04/12/2026: "cái này mà nhầm là đăng nhầm kênh đấy"; "How every chat works").
30. **Once a week, for each channel**, the owner sends the numbers of 3–5 videos (views, viewed against swiped
    away, average % viewed); Claude writes what got views into that channel's own rules.

## 8/12/2026: only channel 1 matters, and it is not held to one kind (read this first)
On 8/12/2026 the owner showed in a chat a plan another assistant had drawn up from the owner's RPM table of the 14
TikTok accounts (as that plan quotes the table, which Claude did not see: account 1 has a high RPM; accounts 2, 3, 5, 11
and 12 a low one; the others none yet), and corrected the picture: "bây giờ chỉ có kênh 1 là cần giữ , còn lại 12 kênh
đều ko quan trọng , chủ đề kênh 1 bây giờ đang làm là hoàng hậu v...v , mấy video gần đây đều đăng ở đó chứ k phải đăng
ở kênh 7". Asked whether channel 1 now makes only the Empress's stories or the Shōwa emperor's too: "ko ép nữa , chỉ cần
hay là dc , t nghĩ kênh 1 có thể làm về tranh cãi hoàng gia , và cả vài nội dung cũ nổ view rồi". **This section wins
over every older line of this file about what channel 1 makes and about where a video of the block-7H kind is posted.**

- **Account 1 is the one to keep.** Nothing is tried on it: a trial of a new format, frame or voice goes on one of the
  other accounts, never on account 1.
- **The videos of the palace-controversy kind were posted on account 1, not on account 7**: the recent videos of the
  table "kênh 7" of `DA-LAM.md` (#176, #188–#194: Empress Masako under criticism and who stood by her, seal `皇室秘話`;
  the owner did not list them one by one). Their issues keep the title `[7. Hậu trường Hoàng gia Nhật]` and their files
  the name `kenh7-…`: on them the 7 is the kind, not the account.
- **From 8/12/2026 a video made for account 1 is opened as channel 1, whatever its kind**: `python tools/video_issue.py
  1 …`, so that its file comes out as `kenh1-…`, and its line goes into the table "kênh 1" of `DA-LAM.md`. The tool takes
  the seal `皇室秘話` under channel 1 since that day, beside `皇室の物語` and `皇室の話題`. The channel's name in the issue
  title stays `1. Hoàng gia Nhật trước Reiwa`: it is the account's label, and "trước Reiwa" no longer limits what the
  account carries.
- **Channel 1 is not held to one kind** ("ko ép nữa, chỉ cần hay là đc"). What the owner named:
  1. **the imperial family's controversies** ("tranh cãi hoàng gia"): the kind of block 7H, a member of the family under
     pressure or criticism and the answer to it. Written by block 7H (seal `皇室秘話`, `magazine` or `band`) and edited as
     #176 was: every picture shown whole (`"fit": "contain"`) over its own blurred copy, `push-in` and `pull-back` in
     turn (#192–#194 were rendered again that way on 8/12/2026);
  2. **the old kinds that drew views** ("vài nội dung cũ nổ view rồi"): the videos of block 1 with views
     (`2026-11-18-showa-sokushitsu` 127K, `2026-12-01-showa-macarthur` 75K) and the couple's love in a hard spot
     (`2026-11-17-masako-rikon` 105K), written by block 1 (seal `皇室の物語`).
  A story is chosen because it is good, not because it is of one of the two; the block of its kind gives its writing
  rules, and the common rules hold as before.
- **Claude's reading, not the owner's words**: "nội dung cũ nổ view" is taken as the kinds that drew views. Whether a
  story already told may be told a second time was not said, so the rule of `DA-LAM.md` stands: ask the owner before a
  story of the list is made again. Before a story is proposed for channel 1, read the tables "kênh 1" and "kênh 7" both.
- **The other accounts are not important to the owner now.** What is made on them was not decided on 8/12/2026 (the
  other assistant's plan was not taken: 2ch-style stories on accounts 2, 3 and 12, Shōwa legends on 4, the war years on
  6, the rest kept in reserve; its 34-second 2ch sample in 16:9 is on the branch `video-thu-6-kenh` of
  `japan-remix-video-factory`). Their blocks below stay as what was locked in on 4–5/12/2026; a chat makes a video for
  one of them when the owner asks for it.

## The 14 channels after 4/12/2026: 4 topics, 4 chats (start here)
**8/12/2026: for what channel 1 makes, and for the account the block-7H videos are posted on, the section above wins.**

On 4/12/2026 the owner sent the TikTok numbers of all 14 accounts and had them reviewed ("hôm nay tổng kết 14 kênh, xem
nội dung nào hiệu quả thì làm tiếp, nội dung nào k ổn thì dừng, thay đổi"). Of the eight videos over 10K views, all eight
were on four topics (the Japanese imperial family, Japanese stars, the British royal family, Japanese history), and the
explainers (health, psychology, business), the AI-picture videos and the stories of people few know stayed at 40–300.
The owner then decided: "Giảm 14 kênh xuống còn 4 nội dung thôi đc k", and, when Claude proposed running only 8
channels, "ko, 4 nội dung cho đủ 14 kênh, dĩ nhiên là làm mỗi kênh 1 dạng nội dung, nghiên cứu xem". Claude looked at
what draws views in Japan for each topic (Japanese YouTube and TikTok, read through search results: the figures of the
market below are from search summaries, not opened pages, and are a hint, not proof) and proposed one format a
channel; then, asked whether 14 chats are needed, proposed 4; the owner: "bây giờ m chỉnh sửa lại 2 repo trên github đi,
như những gì m vừa nói". **This section wins over every older line of this file about which channel makes what** (the
table of 30/11 below, the plan of 29/11, the headings of the blocks); the bullets of the 30/11 section about issues,
pushes, setup, find folders and lengths still hold.

| Topic and chat | # | Channel (issue label) | The one format of the channel | Its rules | State on 4/12/2026 | Evidence (TikTok views, 4/12/2026) |
| --- | --- | --- | --- | --- | --- | --- |
| Japanese imperial family | 1 | Hoàng gia Nhật trước Reiwa | the imperial family before Reiwa (Shōwa & Kōjun, the Heisei couple Akihito & Michiko, Empress Teimei, the princely brothers; select Meiji/Taishō moments): (a) courage, protecting a spouse or loyal retainer under pressure, and (b) surprising human episodes from chamberlains' memoirs | block 1 (updated 4/12) | runs | 127K 「良宮でよい」, 75K MacArthur; market Shorts: 6.9M Shōwa episode, 5.9M MacArthur, 4.24M defending a retainer, 3.31M fugu episode |
| | 7 | Hậu trường Hoàng gia Nhật | palace winds, contrasts & `スカッと` defences (`皇室秘話`): court/宮内庁 pressure, contrasts between branches (Akishino/Kiko vs the Emperor's household), and poised defences by Kikuko, Hisako, Hanako, Sayako, Masako — autonomous from high-view topics + press photos (owner video optional) | block 7H (updated 4/12) | runs since 3/12 | 105K 「僕は、皇太子である前に、君の夫だ」; market Shorts: 1.83M & 1.28M 違和感, 1.76M Sayako defending Masako, 135K–323K スカッと/ベール事件 |
| | 13 | Gia đình Thiên hoàng Reiwa | the Reiwa household's `神対応` & warm family moments (`令和の皇室`): Naruhito, Masako & Aiko handling unexpected moments at duties/diplomacy/streets + warm bonds (with Sayako, Hanako, Hisako); owner sends long source videos (`<= 5s` non-adjacent cuts + press photos) | block "Gia đình Thiên hoàng Reiwa" (updated 4/12) | **locked in 4/12** | market Shorts: **1M–12.39M views** (12.39M Aiko guide moment, 6.25M Aiko 神対応, 4.58M motorcade yielding to ambulance, 3.57M–3.36M Masako) |
| True life-or-death decisions & unsung heroes | 14 | Người hùng giữa lằn sinh tử | **true stories of one real person making a life-or-death rescue decision or standing against public criticism to save lives (`"style": "mochi"`)**, modeled on `もちもちラボ`: pure white `#ffffff` page, bold black 2-row `masthead`, `920×920` rounded `1:1` silhouette-comic AI illustrations, black captions with red keywords | block "Người hùng giữa lằn sinh tử" (rebuilt 5/12) | **locked in 5/12** | model `もちもちラボ` (12.2K subs, zero flops): **190K** 普代村15.5m水門, **93K** エベレスト400m引き返し, **46K** 関東大震災・大川署長 |
| Japanese stars & athletes | 3 | Chuyện đời sao Nhật | **entertainment stars** (singers, actors, idols — never athletes): **(a)** a star who died & the living spouse/children now, AND **(b)** a **living** star overcoming a major crisis/illness/retirement (`家族の物語` / `夫婦の物語` / `あの人の今`); emotion-matched photos | block 2 (updated 4/12) | **locked in 4/12** | 60K 團十郎・麻央, 18K 中尾彬, 11K 西城秀樹; market: 1.56M, 1.07M 中森明菜, 520K 石橋貴明 |
| | 4 | Khoảnh khắc đẹp của sao Nhật | one moving / `神対応` moment of a **comedian, TV legend or national star** (`人物伝`): topics picked from **hits uploaded in the last 2 weeks** on rival Shorts channels, fact-checked & rewritten in our own words + emotion-matched clean photos (no source video needed) | block 6 (updated 4/12) | **locked in 4/12** | market Shorts in last days: 2.02M Shimura×Hamada (6d), 730K Shimura×Yuki (2d), 460K Sugi (2d), 260K Matayoshi (2d), 120K Udo (21h) |
| | 10 | Bóng chày và thể thao Nhật | **Japanese baseball & national athletes (`球界秘話` / `伝説の瞬間`)**: **one match / one single incident** (never a 20-year biography flashback), picked from **hits in the last 2 weeks** on rival baseball Shorts channels, prioritizing active icons (大谷翔平, 山本由伸, イチロー, ダルビッシュ, 羽生結弦…); clean sports photos, `speed: 1.3`, piano | block "Bóng chày và thể thao Nhật" (updated 4/12) | **locked in 4/12** | market Shorts in last 2w: **12.78M** Ohtani, **4.11M & 3.97M** Ichiro, **3.75M & 3.20M** Yamamoto, **1.14M** Ohtani booing (10d), **575K** Ichiro bow (3d), **125K** Ichiro (1d) |
| Everyday Japanese kindness through foreign eyes | 11 | Lòng tốt của người Nhật | **one quiet everyday moment of ordinary Japanese people (bus drivers, station staff, passengers, shopkeepers, children) moving foreign visitors/residents (`"style": "omotenashi"`)**, modeled on `知られざる日本の輝き`: 16–18 full-bleed candid Japan street AI photos, red `「…」` exclamation hook | block "Lòng tốt của người Nhật" (rebuilt 5/12) | **locked in 5/12** | model `知られざる日本の輝き` (109K subs): **1.24M** peak, **170K** McDonald's (9d), **100K** 路線バス (1d!), **92K** & **91K** last week |
| Japanese history | 5 | Đấu trí thời Sengoku | **warlord wit, confrontation & dialogue drama (`戦国逸話ドラマ`)** around S-tier names (家康, 秀吉, 信長, 政宗, 信玄…), modeled on `ほんまかいな日本史`: `"style": "sengoku"` (100% full-bleed `1080×1920` photorealistic live-action period AI/taiga stills, zero bars/boxes, centered short keyword-colored captions) | block 3 (rebuilt 4/12) | **locked in 4/12** | own: 14K 小田原 (6 `jidai` videos fell to 155–267); model `ほんまかいな日本史` (15.9K subs): **1.04M, 190K, 180K, 164K, 158K, 147K** |
| Shōwa everyday memories | 6 | Ký ức Shōwa | **relatable Shōwa everyday & school/childhood life that would be banned today (`今ならありえない / 今なら一発アウト！昭和の〇〇4選`, `"style": "dagashi"`)**, modeled on `昭和ルーティン`: classroom stoves, school lunches, `駄菓子屋`, winter holidays, night trains, offices (`1955–1989`) contrasted with modern figures + comment question, rendered in 16–20 warm 1970s Ghibli/Shōwa anime AI illustrations | block "Ký ức Shōwa" (rebuilt 4/12) | **locked in 4/12** | model `昭和ルーティン` (23.5K subs, zero flops): **100K** 駄菓子屋4選, **96K** 冬の学校4選, **58K** 小学校 (3d), **57K** 給食/Xmas, **47K** 大掃除 (1d); new 146-sub clone hit **25K** |
| Science, engineering & historical mysteries | 8 | Bí ẩn khoa học và khảo cổ | **uncharted technical, geological, archaeological & historical mysteries — both `…3選` and deep single-mystery stories (`"style": "shinen"`)**, modeled on `@mystery_shinen` (`深淵のアーカイブ`): Japanese lost tech/National Treasures/genome, deep-earth/permafrost/megastructures, and documented ancient/archaeological enigmas (`諸説` noted in `※`); 16–20 photorealistic vertical `9:16` AI cinema stills, `だ・である` voice | block "Bí ẩn khoa học và khảo cổ" (rebuilt 4/12) | **locked in 4/12** | model `深淵のアーカイブ` (33.2K subs): **3.4M** 規格外日本人3選, **1.2M** 永久凍土3選, **1.0M** 異様な存在3選, **942K**, **853K** 地図の嘘, **777K** 地球掘削3選, **728K** 日本人の謎3選, **712K** 大和 |
| | 9 | Nhật Bản bị lãng quên | **hidden & forgotten real Japan `…3選`** (`"style": "showa"`): 4 proven pillars — (1) hidden peoples/roles, (2) vanished villages & forbidden places (`禁足地`), (3) harsh old customs / dangerous items once normal, (4) history erased from textbooks; **search real archival photos first**, AI only for scenes with no surviving photo | block 9 (updated 4/12) | **locked in 4/12** | own: **4,046** 幻の民族 in 1 day (vs 83–198 bubble/Shōwa nostalgia); market: 4.05M 恐ろしい風習, 1.4M 幻の民族, 1.32M 立入禁止, 1.17M 教科書から消えた, 84K (2d, 804 subs) |
| British royal family (`japan-remix-video-factory`) | 2 | Nét đẹp Hoàng gia Anh | British wit, warm family moments and gracious public gestures | remix `CLAUDE.md`, k10 | runs | 101K Philip and Elizabeth, 4,871 Margaret (on account 12), 993, 871, 673, 632 |
| | 12 | Bí mật Hoàng gia Anh | Palace tensions, royal protocols and behind-the-scenes incidents | remix `CLAUDE.md`, k10 | locked in 5/12 | own: Diana 169, 399 (not love or family stories); market: shorts of 510K–1.4M |

- **One story on one channel only.** All 12 channels of this repo now hold distinct, non-overlapping formats:
  pre-Reiwa emperors/royals to 1, palace contrasts & `スカッと` defences to 7, Reiwa `神対応` & warm bonds to 13;
  entertainment stars' bereaved families & living stars overcoming life crises to 3, one backstage/`神対応` moment of a
  comedian or star toward another person to 4, baseball & national athletes to 10; ordinary Japanese citizens' quiet
  everyday kindness through foreign visitors' eyes (`omotenashi`) to 11; warlord confrontation/wit drama (`sengoku`) to 5,
  relatable Shōwa childhood/school/family/workplace memories (`1955–1989`, `今ならありえない昭和の〇〇4選`, `dagashi`) to 6,
  science/engineering/earth/archaeological mysteries in dark cinematic `9:16` AI (`shinen`, `…3選` & single deep mysteries) to 8,
  hidden & forgotten real Japan `…3選` in archival B&W photos (`showa`: vanished villages, forbidden places, hidden peoples,
  harsh village customs, textbook-erased history) to 9; true life-or-death rescue decisions & unsung heroes on a pure white
  `1:1` page (`mochi`) to 14; Elizabeth's generation to 2, Diana and the Wales family to 12. Before writing, read the tables
  of **every channel of the topic** in `DA-LAM.md`.
- **Stopped on 4/12/2026**: Edo life, Japan's mysteries with AI pictures, crimes, psychology, the goods rankings and
  the Shōwa and bubble lists, and in `japan-remix-video-factory` sports news and society news (`tin-tuc/`) and health
  (`health-sign5/`). Their rules were taken out of the notes the same day (owner: "các kênh cũ k hiệu quả thì xoá đi";
  the block "The stopped kinds" says where they can still be read); their videos stay in `DA-LAM.md`. What the owner was
  told is lost: the society news had two videos of 3,106 and 2,490; the sports news ran steadily at 300–800.
- **The new formats have basic rules since 4/12/2026** (owner: "m tự học cách viết, thêm luật cơ bản vào các kênh mới
  (các kênh cũ đã hiệu quả thì để nguyên luật), các kênh cũ k hiệu quả thì xoá đi"): Claude wrote them from what the
  videos with views share (the block of that name, before block 1): the blocks of channels 6, 8, 10, 11, 13 and 14, the
  comedians of channel 4, and channel 12 in the remix repo. They are where to start: the first script of each is shown to
  the owner (common rule 5), and what the owner corrects is written into that channel's block. The rules of the
  channels that work (1, 3, 5, 7, 9 here; 2 in the remix repo) were left as they were.
- **The numbers of 4/12/2026** (all 14 accounts) are in the first section of `docs/KENH-NHAT.md` of
  `maihaianh2911-bit/japan-video-factory`. Videos less than two days old were not judged. Some videos stood on another
  channel's account (幻の民族 of channel 9 on account 05, the Shōwa list on 06; the Sakai fire on both 10 and 11): the
  owner was asked whether that was on purpose.

**Four chats, not fourteen** (Claude's proposal of 4/12/2026, taken by the owner with the table): one chat a topic,
**opened anew every day** (a chat that makes three or four videos grows long and slow), plus one chat a week that reviews
the numbers of all 14 channels (common rule 30).

| Chat | Channels | Repo |
| --- | --- | --- |
| Hoàng gia Nhật | 1, 7, 13, 14 | `japan-news-video-factory` |
| Ngôi sao Nhật | 3, 4, 10, 11 | `japan-news-video-factory` |
| Lịch sử Nhật | 5, 6, 8, 9 | `japan-news-video-factory` |
| Hoàng gia Anh | 2, 12 | `japan-remix-video-factory` |

- **Each channel keeps its own block**, whose heading names the channel; a chat that makes four channels never moves a
  rule from one of them to another (common rule 4: the owner was angry each time a rule of one kind was taken for
  another). What a chat learns is written into the block of the channel it concerns and pushed, so the next day's chat
  starts with it.
- The videos of one chat are made one after another; when a day needs speed, one topic may run in two chats.
- Every video still has its own issue, opened with `python tools/video_issue.py <channel> …` (the names of the table
  above; channels 10–14 were renamed on 4/12/2026, their old issues keep their old titles and labels).

## How every chat works (30/11/2026; still holds)
A chat reads the common rules above, the lines "The same for every kind", "What the videos with views share" and **its
own channel's block only** (common rule 4), and `DA-LAM.md` before a story is proposed. Which chat makes which channel:
"The 14 channels after 4/12/2026" above.

- **Every video has one issue, opened with `tools/video_issue.py`, its title starting with the exact name of its
  channel** (owner, 30/11/2026, looking at GitHub's "Created by me" list: "Làm cách nào để tất cả video mai làm đều đc đẩy
  lên phần created by me, và phần tên kênh chính xác (cẩn thận nhầm)"). As soon as the owner approves the script, before
  any story file is pushed: `python tools/video_issue.py <channel number> "<Japanese title>" "<the idea in Vietnamese>"`.
  It writes the title `[<number>. <channel name>] <Japanese title> — <the idea in Vietnamese>` (the names of the table
  of 4/12/2026, as in `docs/KENH-NHAT.md`), puts the channel's label (the same words) and `jnews-busy` on it, prints its number
  for the story's `"issue"`, and refuses a channel of the other repo or a GitHub account that is not the owner's (the
  issue would not stand in "Created by me"). Never type a title by hand, never use an old one: **this wins over every
  older issue title in this file** (`[Tin Nhật]`, `[TS]`, `[Lịch sử]`, `[Đời sống Edo]`, `[Doanh nhân]`, `[Tập đoàn]`,
  `[Bí ẩn]`, `[Vụ án]`, `[Kinh dị]`) **and every older kind label** (`jnews`, `ts`, `lich-su`, `edo`, `doanh-nhan`,
  `vu-an`, `kinh-di`), and the channel names before 4/12/2026 (`[9. Đồ dùng]`, `[8. Bí ẩn Nhật Bản top 3]`, `[13. Vụ án
  chấn động]`, `[14. Truyện kinh dị]`, `[7. Doanh nghiệp]`): the old issues keep them. The step labels
  (`jnews-find`, `jnews-pick`, `jnews-render`, `jnews-check`, `jnews-done`, `jnews-failed`, `jnews-busy`) stay: the
  workflow moves them by the story's `"issue"`, whatever the title. The workflow's opening step (labels and a comment
  when an issue opens) runs only for `[Tin Nhật]`: nothing is lost, it only called a Claude task this repo does not have.
  `python tools/video_issue.py --list` shows the 14 channels and the repo of each; `--check <issue> <channel>` says
  whether an issue is one of that channel.
- **The channel number of a video comes from one place: the title of its issue** (owner, 04/12/2026: "cái này mà nhầm là
  đăng nhầm kênh đấy"). The video file and its folder carry no channel, so a wrong number is a video posted on the wrong
  account. Three checks, all from the issue's title:
  - **before the push that sets `stage: "render"`** (with the story's line already in its active table of `DA-LAM.md`):
    `python tools/video_issue.py --story stories/<name>.json`. It prints `ok: kênh <N> · <name>`, or stops on
    `WRONG CHANNEL?` when the story's seal (`kicker`, required from 4/12/2026 on every non-list channel), its frame
    (`showa` is 9, 11 and 14's) or its table of `DA-LAM.md` (each heading says `kênh <N>`, and a new story placed in a
    `ĐÃ DỪNG` table is refused) belongs to another channel. Then the issue was opened under the wrong
    number (open a new one under the right channel and write its number in the story) or the story is wrong (fix it);
  - **channels that share one look are told apart by what the first line names** (owner, 04/12/2026, told that the
    machine could not tell two such channels apart: "ko thể sửa đc à"). The list channels 9, 11 and 14 share the `showa`
    frame and carry no seal, so for a story dated from 4/12/2026 the tool reads its first line (the title read aloud):
    imperial words and royals (皇室, 天皇, 皇族, 皇后, 陛下, 宮中, 上皇, 愛子さま, 雅子さま…) are channel 14's, star words
    (芸能人, 芸能界, 俳優, 女優, 歌手, タレント, 芸人…) channel 11's, neither channel 9's (`3人` alone is not counted as 11's). A first
    line of another channel's kind stops on `WRONG CHANNEL?` (channels 2 and 12 of `japan-remix-video-factory` are told
    apart the same way, by the people the first line names; the word lists are `ALIKE` in the tool, tried by `python
    tools/video_issue_test.py`). When the story is right all the same, ask the owner in the chat which channel it is,
    then `python tools/video_issue.py --confirm stories/<name>.json "<the owner's words>"` (a label and a comment on the
    issue; never without the owner's word);
  - **the workflow runs the same check itself** before it searches or renders a story whose issue carries a channel
    number: a mismatch is not made, the issue gets `jnews-failed` and the reason in Vietnamese. So a wrong channel
    cannot reach a finished video even when a chat forgets `--story`. Tried on GitHub on 04/12/2026: a trial list
    「天皇陛下が持っていないもの3選。」 under a channel-9 issue was refused at the step "Check the story" (nothing searched,
    nothing rendered, the reason on the issue), and every story since 30/11/2026 passes the check;
  - **the delivery**: `python tools/video_issue.py --deliver stories/<name>.json <folder>` takes the finished video and
    its caption from `renders` after the same check and names them `kenh<N>-<name>.mp4` and `kenh<N>-<name>-caption.txt`;
    only that file is sent to the owner, and the message starts with `Kênh <N> · <channel name>`;
  - an issue opened before 4/12/2026 keeps the old name of its channel (`[9. Đồ dùng]`): the number is the account, and
    the tool says so.
- **The tools of every channel** (owner, 04/12/2026: "gán các công cụ edit, tìm ảnh, làm nét v..v..v cho tất cả các
  kênh"), in the order of a video; each channel's block says which of them it leans on:
  - the source video (channels 1, 7 and any video the owner sends): `tools/video_frames.py` (a numbered sheet of its
    shots, stills and clips cut clean), `tools/listen.py` (its words when it has no captions; `bash
    tools/setup_session.sh listen`);
  - the script: `tools/readings.py stories/<name>.json` (the reading of every line and the length, before a number is
    given);
  - the pictures: `python tools/library.py list` and `… sheet <subject>` first, then the searches of the story
    (`wiki:`, `web:`, `page:`, `jps:`, `geo:`, `url:`, `file:`, `video:`, a wish ` => …`; the find runs on GitHub), and
    `tools/get_find.sh` to take the found files one by one; `tools/library.py add` keeps the reviewed picks;
  - sharpening: every story carries `"fx": {… "enhance": true}` (the render enlarges every picture under 1100 px on its
    shorter side and gives a dull one its light back); `python tools/upscale.py <in.jpg> stories/media/<story>/<name>.jpg
    --credit "<site>"` by hand for the picture that needs more or must be looked at before and after (the hook, a soft
    old photograph; the same model, kept in the repository); a colourised copy of an old photograph is searched too
    (`web:… カラー化`);
  - faces: the preview's warnings (`news/faces.py`), `tools/mask_faces.py` to cover a face that must not be seen (a
    private person's child, a stranger in the front), `bash tools/setup_session.sh cut` and rembg to cut a person out of
    a photograph;
  - the review: `tools/review_picks.py`, then `"review": "<n>/<n>"`; after the render, one look at a frame a second
    (common rule 26);
  - the caption: `python -m news.captions captions/<name>.txt`; the story: `python -m news.custom stories/<name>.json`;
  - the issue: `tools/video_issue.py <channel> …`; the channel before the render and at the delivery:
    `tools/video_issue.py --story` and `--deliver` (above).
- **Nobody is called when a machine step ends**: this repo has no `CLAUDE_TASK_URL` / `CLAUDE_TASK_TOKEN` (the
  workflow writes "Chưa gọi được Claude" on an issue without a fresh `jnews-busy`), so every video is made in a chat:
  keep `jnews-busy` on the issue while working, and end on `jnews-done` with `jnews-check` and `jnews-failed` taken
  off (on 30/11/2026 twenty-two finished issues still carried one of them and were put right).
- **A push that changes a story file runs that story again** (find or render, by its `stage`): a merge that brings
  old story files to `main` renders them all again (it happened on 30/11/2026 with the goods branch). Leave a story
  file as it is once its video is delivered.
- **First thing in a new chat: `bash tools/setup_session.sh`** (add `listen` when the owner sends a source video,
  `cut` to cut a person out of a photograph): the fonts, ffmpeg, the Python packages of the preview and the effects, the
  reading dictionary and the display typeface in one go; each part answers ok or MISSING.
- **Several chats push to `main` on the same day** (one for each channel): `git pull --rebase origin main` right
  before every push; a push that is refused is pulled and pushed again, never forced. Touch only the files of your own
  video (its story, its caption, its `stories/media/<story>/`, your own table of `DA-LAM.md`, your own block of this
  file, your pictures in the library): then two chats never meet in one file. The machine takes several stories at once.
- **The length**: `tools/readings.py`, aim at 63–64 s (common rule 23, calibrated on 30/11/2026).
- **The files of a find folder, one by one** (never the whole `renders` branch, which holds every video):
  `tools/get_find.sh <story> <dir>` takes `index.json`, `status.json` and the sheets; `tools/get_find.sh <story> <dir>
  3-2.jpg …` the named files; `tools/get_find.sh --picks stories/<story>.json <dir>` every file the story picks. The
  folder to give `--pictures` and `tools/review_picks.py` is `<dir>/<story>/find`. A finished video the same way:
  common rule 26.
- **A line heard in the source's own sound** (made for the ghost-story videos, 30/11/2026): `{"text": "<the words>", "sound": "stories/media/<story>/<clip>.mp4"}`
  in `lines` — the voice step puts the clip's sound there instead of the voice (`news/voice.py`, `source_sound`).


## The rules of each kind of video (owner, 26/11/2026: "oke ổn") — one block a kind
**The block numbers are not the channel numbers** (the owner names a chat by its channel number, "kênh 13"): each
heading below ends with its CHANNEL; take the block whose heading names the channel the owner said, never the block
with the same number. Channels 2 and 12 have no block here: they are made in `japan-remix-video-factory`.
**Since 4/12/2026** ("The 14 channels after 4/12/2026") the blocks of the channels that work keep their numbers
(1, 2 and 6, 2, 3, 6, 7H, 9); the blocks of the new formats are named by their channel ("Ký ức Shōwa … — CHANNEL 6"),
and the blocks of the stopped kinds were taken out ("The stopped kinds", at the end of the blocks).
Each chat makes one kind: it follows the common rules above and its own block here, and never borrows another
kind's block (common rule 4). In a block, **must** is what the owner said for that kind; **to start from** is a
suggestion, because the look of a video is chosen for that video (common rule 21). These blocks win over any
older sentence about a kind further down in this file.

**How the rules of a kind are changed** (owner, 29/11/2026: "Quét, đưa luật cũ, ví dụ cũ, đề xuất lụat mới, viết kịch
bản thử theo luật mới, sửa, duyệt, rồi mới đẩy luật mới lên"): (1) look at the kind's recent videos; (2) show the
owner the kind's old rules; (3) show examples of the old writing; (4) propose the new rules; (5) write one trial script
by them, in the chat; (6) the owner corrects it; (7) the owner approves; (8) only then are the new rules written on
`main`. Nothing of a kind's rules goes to `main` before step 7: on 29/11/2026 Claude pushed rules for two kinds after
step 4 and was told "chưa viết thử kịch bản tao chưa duyệt gì đã đẩy lên nhánh chính, m làm việc kiểu đéo gì đây"; both
were taken off again. Each channel is done on its own. (On 4/12/2026 the owner had Claude write the basic rules of
the new channels without these steps: "m tự học cách viết, thêm luật cơ bản vào các kênh mới". Their first scripts
go through steps 5–8.)

**The same for every kind**, so that no block repeats it: Japanese; 61–65 seconds; the voice 青山龍星 (no `"speaker"` key); **loud: every new story carries `"voice": 2.4`** (owner,
26/11/2026, asked whether the imperial-family and star videos, until then at 1, should come up to the other
kinds: "có, tăng tiếng của mọi video"); the five effects `fx`; the script approved before anything is built; the
checks before the render; the caption. **A story already told is not told again, on any kind** (the same person
may come back, the same story may not). **The list of every video made is `DA-LAM.md`**, at the root of `main`, one
table a kind (owner, 26/11/2026: "xoá hết video cũ đi", and before, of the other repo: "xoá tất cả video đi (t đã lưu
cả rồi), nhưng lưu cái gì lại để khỏi dựng nhầm 1 video 2 lần"): **read it before proposing or accepting a story**,
and tell the owner when the story is already there instead of making it again; **in the push that sets `stage:
"render"`, add the story's line** at the foot of its kind's table (date, Japanese title, the idea in Vietnamese, the
issue, the story's name between backticks; `python -m news.custom` warns of a story at stage render that is not in
the list). The videos on the `renders` branch are deleted once the owner has saved them (all of them on
26/11/2026: Run workflow → "Dọn video cũ" with `keep_days` 0), so a link to an old video no longer works; the story
files stay in `stories/`, and **the picture library stays** (owner, 26/11/2026: "kho ảnh đã đc chọn thì để lại nhé"):
it is on `main` (`stories/media/library/`), and the picks of every reviewed video go into it before its video is
deleted (common rule 18).

| Channel (block) | Issue title (label) | Seal (`kicker`) | `pace`: speed, line pause, scene pause | Music |
| --- | --- | --- | --- | --- |
| 1 (block 1; block 7H's kind too since 8/12/2026) | `[1. Hoàng gia Nhật trước Reiwa]` | `皇室の物語`, `皇室秘話` | 1.25, 0.05, 0.15 | the owner's flute, 0.7 |
| 7 (block 7H) | `[7. Hậu trường Hoàng gia Nhật]` | `皇室秘話` | 1.25, 0.05, 0.15 | the owner's flute, 0.7 |
| 13 (Gia đình Thiên hoàng Reiwa) | `[13. Gia đình Thiên hoàng Reiwa]` | `令和の皇室`, `皇室の絆` | 1.25, 0.05, 0.15 | the owner's flute, 0.7 |
| 14 (paused) | `[14. Người hùng giữa lằn sinh tử]` | *(paused — awaiting new topic)* | 1.25, 0.05, 0.15 | — |
| 3 (block 2) | `[3. Chuyện đời sao Nhật]` | `夫婦の物語`, `家族の物語`, `昭和のスター` | 1.25, 0.05, 0.15 | the owner's flute, 0.7 |
| 4 (block 6) | `[4. Khoảnh khắc đẹp của sao Nhật]` | `人物伝` | 1.3, 0.05, 0.15 | gentle piano, 0.7 |
| 10 (Bóng chày và thể thao Nhật) | `[10. Bóng chày và thể thao Nhật]` | `あの人の今` | 1.25, 0.05, 0.15 | the owner's flute, 0.7 |
| 11 (Lòng tốt của người Nhật) | `[11. Lòng tốt của người Nhật]` | none on screen (`showa`) | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 5 (block 3) | `[5. Đấu trí thời Sengoku]` | `戦国の物語`, `江戸の物語` | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 6 (Ký ức Shōwa) | `[6. Ký ức Shōwa]` | `戦争の記憶` | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 8 (Bí ẩn khoa học và khảo cổ) | `[8. Bí ẩn khoa học và khảo cổ]` | `悲運の人` (the vermilion seal of `history`) | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 9 (block 9) | `[9. Nhật Bản bị lãng quên]` | none on screen (`showa`) | 1.25, 0.05, 0.15 | gentle piano, 0.7 |

- The speed 1.25 is one speed for every kind since 26/11/2026 (the history videos read at 1.08–1.15 before); `ts`
  keeps the owner's 1.3.
- **The owner's flute** (owner, 25/11/2026, after two trials with flute pieces of Commons: "dùng sáo tao gửi này";
  26/11/2026: "cho 2 kênh hoàng gia, kênh nghệ sĩ dùng sáo trúc tao gửi"): the search
  `"music:file:stories/media/music/owner-flute-1-long.mp3"` (the 58.7-second piece
  `stories/media/music/owner-flute-1.mp3` joined three times with 4-second cross-fades, 168 s, so that it never
  jumps where it would loop; credited 提供音源) and `"music": {"pick": "<k>-1", "volume": 0.7}`. No other flute.
- **The gentle piano** (owner, 21/11/2026: "nhạc nền rít quá, cho nhẹ thôi"): `music:Gymnopédie Satie piano`,
  `music:Chopin Nocturne piano`, `music:Debussy Clair de lune piano` at `"volume": 0.7`; no shakuhachi or other
  shrill solo instrument.
- **The issues** (since 30/11/2026, "The 14 channels after 30/11/2026"): Claude in the chat opens the issue with
  `python tools/video_issue.py <channel number> "<Japanese title>" "<Vietnamese idea>"` (the title and the label are the
  channel's exact name, the number of the channel list, not of the blocks here), comments the links, keeps `jnews-busy`
  while working and ends on `jnews-done`. The block numbers are not the channel numbers: block 2 is channel 3, block 6
  channel 4, block 3 channel 5.

### What the videos with views share — where every new channel's writing starts (Claude's reading, 4/12/2026)
The owner, 4/12/2026: "m tự học cách viết, thêm luật cơ bản vào các kênh mới (các kênh cũ đã hiệu quả thì để nguyên
luật), các kênh cũ k hiệu quả thì xoá đi". Claude read the scripts of the videos that drew over 2,000 views on TikTok
(`2026-11-18-showa-sokushitsu` 127K, `2026-11-17-masako-rikon` 105K, Philip and Elizabeth 101K and Margaret 4,871 in
`japan-remix-video-factory`, `2026-12-01-showa-macarthur` 75K, `2026-11-26-danjuro-mao` 60K, `2026-11-24-nakao-ikenami`
18K, `2026-11-28-odawara` 14K, `2026-12-02-saijo-hideki-8nen` 11K, `2026-12-03-maboroshi-minzoku` 4,046,
`2026-12-02-nakayama-miho-2nen` 2,382, `2026-12-02-showa-insuji` 2,326) against the 40–300 of the rest. What they share
is below. **The blocks of the new channels (4's comedians, 6, 8, 10, 11, 13, 14; 12 in the remix repo) start from it;
the blocks of the channels that work (1, 3, 5, 7, 9) keep their own rules and are not changed by it.** The first script
of each new channel is still shown to the owner before anything is built (common rule 5), and what the owner corrects
on it is written into that channel's block.

**A story video**
1. **A face or a name the audience knows at once, in the first words**: the Shōwa emperor, 雅子さま, Elizabeth II,
   團十郎, 中尾彬, 豊臣秀吉, 西城秀樹, 中山美穂; or a thing everyone has heard of and never seen (サンカ). The videos about
   people few know (真田昌幸, 竹中半兵衛, an Edo hawker, a businessman abroad) stayed under 300.
2. **The first line is one plain sentence with the hardest point of the story**, in one of the shapes that held:
   - a real line in 「」: 「皇女ばかりが生まれ、側室を勧められた昭和天皇は、ただひと言、「良宮でよい」と答えたといいます。」;
   - the danger seen from the other side: 「昭和天皇が会いに来たとき、マッカーサーは、命乞いに来たのだと思っていました。」;
   - the time since and the name, then one line that says what the video shows: 「中山美穂が亡くなって2年。残された妹と、
     一人息子の、その後の暮らしです。」;
   - two numbers that make a contrast: 「豊臣秀吉は、二十二万の大軍で、百年続いた北条家をわずか百日で降伏させました。」 (13 years
     old and 73 years together, in the Philip and Elizabeth video).
   Never a riddle, a line nobody can place, or a teaser with nothing in it.
3. **The other side or the danger comes at once**: one American in three wanting the emperor executed; a castle that
   謙信 and 信玄 could not take.
4. **Then the story in the order it happened**: four to six moments, each a scene of two or three sentences, every
   sentence something someone did or said; few dates, few names.
5. **Two to four real lines of the people themselves carry it**, short and plain to the ear: 「責任はすべて私にある」,
   「ぶーちゃん？」, 「見たか！」.
6. **One small thing a viewer can see in each scene**: the hand that trembled when MacArthur lit his cigarette, the
   onigiri for the plane, the apple pie, the ring stuck at the knuckle.
7. **The end is a concrete picture or a real line**, often coming back to the first line with something new: the
   photograph of the emperor beside MacArthur; 「ありがとう！」; the small town of Edo given to Ieyasu; never a narrator's
   conclusion.
8. **13–16 sentences, 61–65 s**, measured with `tools/readings.py` before a number is given.

**A 「…3選」 list** (`maboroshi-minzoku`, 4,046 views in a day; its model had 1.4 million)
1. **The first line is the title, read aloud**, nothing before it: 「日本に実在した、幻の民族3選。」.
2. **Each item opens with its card**: a scene whose only line is the quote 「1つ目。」 (`"value": "1"`, the item's name
   as its `headline`, in the `showa` frame).
3. **Each item in four to six short sentences**: what it was, one thing to see, one figure or year, the turn; **its
   name held to the last line** when it surprises (「その人々の呼び名は、サンカです。」).
4. **The strongest item last; the end is that item's last line**, or one short line; no greeting, no call to
   subscribe.

### 1. The Japanese imperial family — CHANNEL 1
**8/12/2026 — channel 1 is no longer held to this kind alone** (owner: "ko ép nữa, chỉ cần hay là đc"): it also takes the
imperial family's controversies, written by block 7H ("8/12/2026: only channel 1 matters", near the top of this file).
The rules below are the writing rules of the pre-Reiwa kind, one of the old kinds that drew views.
**Updated 4/12/2026 (approved by owner with trial script)**: channel 1 covers **the imperial family before Reiwa** —
the Shōwa emperor and Empress Kōjun, the Heisei couple (Akihito and Michiko), Empress Teimei and the three princely
brothers (Chichibu, Takamatsu, Mikasa), plus select iconic Meiji/Taishō episodes. (The current Reiwa household's
`神対応` and warm moments belong to channel 13; palace drama, contrasts and `スカッと` defences belong to channel 7.)
Two proven pillars on Japanese YouTube (650K–6.9M views):
1. **Courage and protection under heavy pressure**: war/rebellion, foreign pressure, rigid court custom, public hostility
   — answered by one decisive real line or act (protecting a wife, defending a loyal retainer, taking responsibility).
2. **Surprising, warm or humorous human episodes** from chamberlains' diaries and memoirs (`侍従長の回想`, `入江相政日記`…).

- **Must — the script (approved 4/12/2026, winning over older lines below where they differ)**:
  1. **Hook (≤ 56 characters, printed on at most 4 rows)**: name the well-known imperial figure in the first half of the
     sentence + put the sharpest tension or contrast by second 3 (a threat, an insult, or an act wholly out of character,
     such as the gentle Shōwa emperor's single outburst of fury). Never open by giving away a soft emotional outcome
     (「…涙を流しました」) and never open with a vague teaser.
  2. **Put the opposing force or pressure in sentences 2–3**: the rebels, the court faction, the hostile crowd, or the
     dilemma comes immediately after the hook; the body is how the imperial figure answers it.
  3. **One video = one single story thread, with the imperial figure at the centre of the narration**: never pack two
     separate anecdotes into 64 s (the fault of `showa-insuji`, 2,326 views), and never let minor figures (soldiers,
     chamberlains) take over the middle 40 seconds while the emperor disappears (`kyujo-jiken`, 747 views).
  4. **2–3 short real lines, plain to the ear**: archaic written Japanese in diaries/records (`朕`, `悉く`) is put into
     natural spoken Japanese keeping the exact true meaning, with a `※` note in the caption naming the source wording.
     No Wikipedia-style explanation or filler transitions.
  5. **End on a concrete visual scene or a time-jump payoff (X years later)** — never a narrator's moral or conclusion.
  6. **12–15 sentences, `pace`: `1.25 / 0.05 / 0.15`, measured at `63–64 s`** (`tools/readings.py`) so the rendered video
     lands cleanly in `61–65 s`.

- **Must — the pictures and pacing (approved 4/12/2026)**:
  1. **No picture stays on screen too long (~3–5 s per picture, ~16–20 pictures in a 64 s video)**: the hook picture
     stays at most **5 seconds** (if scene 1 lasts over 5 s, give it 2 pictures); in the body, **any scene/idea over 6 s
     must have at least 2 pictures**, and a long beat over 10 s must use 3–4 pictures (or be split into two scenes) so
     the visual rhythm never stalls.
  2. **Hook picture**: the sharpest real photograph of the main imperial figure (enlarged/lit with `enhance` or
     `tools/upscale.py`, or a clean colourised copy `web:… カラー化`), face clear in the upper half, clear of the hook text.
  3. **Body pictures (solving scarce event photos)**: do not force every scene to show a photo of that exact room/hour —
     alternate period portraits of the imperial figure with authentic historical context photos (the snowy street, the
     troops, the opposing statesman, postwar ruins). For Meiji/Taishō stories, crisp colour historical prints (`錦絵` /
     lithographs) may be used in middle scenes, while the hook remains a real portrait.
  4. **Tone, frame, voice, music**: old B&W or light `sepia` for the past, shifting to colour when the ending reaches
     later years; every picture moves (`push-in`, `pull-back`, `pan`), whole face inside the frame, `"depth": false` on
     flat documents/newspapers; turn among `"story"`, `"album"` and `"magazine"` (never >2 in a row); seal `皇室の物語`;
     voice `青山龍星` (`"voice": 2.4`); the owner's flute (`owner-flute-1-long.mp3`, `"volume": 0.7`).

- **Approved model script of 4/12/2026** (2.26 Incident — the one morning the gentle Shōwa emperor erupted in anger to
  defend his loyal chamberlain Suzuki Kantarō; 12 sentences, 629 kana, 63.5 s at 1.25; owner: "đc đó, rất hay"):
  穏やかだった昭和天皇が、生涯でただ一度だけ激怒したのは、信頼していた老臣たちが銃で撃たれた朝でした。1936年2月26日、
  雪の東京で千四百人もの若い兵士が反乱を起こし、重臣たちの屋敷を襲います。侍従長の鈴木貫太郎も四発の銃弾を浴びて倒れ、
  妻が身を挺して、とどめの一撃だけを食い止めました。ところが宮中へ来た陸軍の首脳は、反乱軍を責めるどころか、「国を思う
  気持ちは認めてほしい」とかばい始めたのです。その瞬間、三十四歳の天皇は、陸軍大臣をまっすぐ見据えて言い放ちました。
  「わたしが最も信頼する老臣を倒すのは、真綿でわたしの首を締めるのと同じだ」。それでも軍が討伐をためらうと、天皇はさらに
  言い切ります。「それなら、わたしが自ら近衛師団を率いて鎮圧に行く」。その気迫に押されて軍は動き出し、反乱はわずか四日で
  崩れ去りました。それから九年後の夏、敗戦の瀬戸際で、天皇が総理大臣に呼び戻した人物がいます。あの雪の朝に撃ち込まれた
  銃弾を胸に残したまま、七十七歳で立ち上がった鈴木貫太郎でした。終戦を決める地下の防空壕で、天皇のすぐ隣に座っていたの
  は、あの日、天皇が怒りで守り抜いた老臣でした。
  (※ note: spoken wording adapted from General Honjō Shigeru's diary 『本庄日記』.)

- **Earlier history and references** (kept for context):
  - **Must — the frame is one of three, in turn** (owner, 26/11/2026): `"story"`, `"album"`, `"magazine"`, never more than two videos in a row in the same frame; `"full"` and `"band"` are not used here.
- **Must — the music**: the owner's flute (above).
- **Must — the script** (owner, 29/11/2026, in the chat that looked into the videos without views: of the day's
  videos "0 video nào có view, tỉ lệ xem hết chỉ loanh quanh 8-10%, xem tb cũng ngắn". Claude wrote two trial
  scripts, the owner corrected each draft, then said "2 kịch bản vừa rồi ổn đấy" and "Đẩy luật mới lên đi"). The two
  scripts are the models: `2026-11-29-okinawa-kaenbin` (issue #110) and `2026-11-29-hiza-hihan` (issue #111). They
  win over the older "to start from" lines below:
  1. **The story passes three questions**: is someone in a hard spot (pressure, loss, criticism, illness, a
     choice)? is there one moment that answers it, a real line **or a real act**? does the first sentence leave a
     question? Any member of the family, the faces everyone knows first. (Claude's first proposal, only "a wife
     under pressure and her husband's one line", was turned down: "như thế thì làm đc 10 video là hết nội dung rồi".)
  2. **Rumours may be used, a source need not be certain** (owner: "Đừng ép nguồn phải có dẫn chứng 100%, lời đồn
     v..v cũng đc"). What is unconfirmed is said in the caption's ※ note; Claude never makes one up (common rules 9
     and 10).
  3. **The first sentence is one simple sentence**: the name everyone knows and the tensest point of the story (an
     anger, a criticism, a shock). No second line that teases (owner, of 「それでもお二人は、その日の予定を、一つも
     変えませんでした。」: "Câu này ko hay"; then giving the hook himself: "Thượng hoàng và bà Michiko từng bị ném
     chai xăng khi đi thăm người dân trên đảo X. T thấy chỉ cần tn thôi"). A hook that opens on a line nobody can
     place, with the name at second 4 and the strong word last, does not hold (Claude's first hook,
     「石ぐらい投げられてもいい」。そう言って沖縄へ向かった皇太子に…).
  4. **The other side opens**: the anger of the people, the criticism; the video is then how the person answers it
     (owner: "có thể cho phần tức giận của ng dân lên làm hook, còn thái tử xoa dịu cơn giận dữ ấy").
  5. **Every sentence is something someone did or something someone said.** No sentence of the narrator that
     explains, concludes, or only carries the story from one scene to the next (owner, of 「そこへやって来たのが、
     即位して間もない天皇陛下です。」: "Sao cứ viết mấy câu vô thưởng vô phạt kiểu này? Nó mang ý nghĩa gì đối với
     m?"; of 「天皇は、立ったまま国民に声をかけるもの。それが、それまでの当たり前でした。」: "Sao m có thể viết
     những cái câu ngu xuẩn như thế đc, nó mang lại ý nghĩa gì?").
  6. **One thread told as a story, never a report**: the hard spot, the moment, what the person did in answer, what
     became of it years later; few figures and proper names (owner, of a draft that strung fifteen facts together:
     "M thử tự đọc và cảm nhận xem m đang viết cái cục cứt gì").
  7. **The last sentence is a picture**, not a conclusion (「沿道でお二人を待っていたのは、炎ではなく、歓迎の
     人波でした。」; 「能登の避難所で膝をついていたのは、息子の天皇陛下と、雅子さまでした。」).
  8. **Before a script is shown, read it as a Japanese viewer scrolling past** (owner: "Nếu m là người nhật, m cảm
     thấy hook như vậy có đủ để giữ chân m ko?"): a sentence that would not hold you is rewritten first, and the
     owner is told so plainly. The Vietnamese meaning shown to the owner reads as a story too: the owner judges
     the script by it.
  9. **61–65 s, measured, not guessed**: `tools/readings.py` on the final text before a number is given (owner:
     "Vẫn 64s à ?", of a figure Claude had added up in its head), 12–15 sentences. **No comma after every word in a
     `say`**: the stories of 26–28/11 had it, the voice turned slow and choppy, and only 9–10 sentences fitted in
     64 s (423–442 kana), where the three videos that drew views had 14–15 (663–765 kana in 81–93 s at speed 1.2,
     pauses 0.1 and 0.2).
- **What the look into the videos without views found** (29/11/2026; the owner had them taken apart one by one,
  "Làm lần lượt từ video đầu tiên, lúc nào xong t báo thì mới làm video thứ 2"; only the first, `2026-11-28-
  tennis-court`, was done before the script rules were rewritten): its hook told what everyone knows and gave the
  answer at once; the same sentence stood on screen for 8 s; a small picture in a dark box came right after the hook
  (seconds 13–16); the body was a summary year by year; the teaser of second 8 was paid at second 54. The three
  videos that drew views (Claude's guess from the note on hooks of 44–48 characters: `masako-rikon`,
  `masako-propose`, `showa-sokushitsu`, all in the `story` frame) opened on a hard spot and a real line.
- **What drew views** (common rule 30; owner, 2/12/2026, of `2026-12-01-showa-macarthur`, issue #126: "hay lắm, video
  mới nhất nó view rồi, kịch bản ổn"; no numbers yet). The first video made by the script rules of 29/11 that the owner
  reports with views. Its script is in `stories/` beside the two models. What it has:
  - **a story many viewers already know** (the Shōwa emperor's first meeting with MacArthur, 27/9/1945). Claude, reading
    the first draft as a viewer, proposed to drop it because the answer is known; the owner: "Ko cần, nhiều ng biết thì
    vẫn hay, chủ yếu là cách kể của m thôi". So a known story is not dropped for being known: the telling is rewritten.
  - **what the rewrite changed** (the first draft opened on 「敗戦の翌月、…」 with 命乞い last, read a translated memoir
    sentence of 10 s, and listed known facts in the middle): a short hook, the name first and the strong word at about
    second 3 (「昭和天皇が会いに来たとき、マッカーサーは、命乞いに来たのだと思っていました。」); the other side right
    after it (one American in three wanting him executed); one small physical detail (his hand trembling as MacArthur
    lit his cigarette); the real lines short and plain to the ear (the account of 藤田尚徳: 「責任はすべて私にある。私の
    一身は、どうなろうと構わない。私はあなたにお委せする」, then his plea for the people's food); MacArthur's change shown
    as an act (he had not come out to greet him, and saw him to the door); the less-known turn last (1977: 「男子の一言の
    ごときことは、守らねばならない」); the last sentence the photograph everyone knows. 14 sentences, 576 kana, estimated
    63.9 s, came out 64.7 s; the disputed points in the caption's ※ notes.
  - **the look**: `story`, old photographs; the hook picture cut from the Commons original to the emperor alone, his
    face large in the upper half (`stories/media/2026-12-01-showa-macarthur/hook-showa.jpg`), then MacArthur in the same
    room; 18 pictures in 65 s; the owner's flute. Its picks are in the library (`showa-macarthur-1945`, `macarthur`,
    `showa-tenno`, `postwar-1945`).
- **Less gripping than the MacArthur video** (owner, 2/12/2026, of `2026-12-02-showa-insuji`, issue #136, the Shōwa
  emperor at the orphans' temple 因通寺 in 1949: "khá ổn, nhưng chưa cuốn bằng video trc về thiên hoàng showa"). Its
  hook was the owner's own plain statement (「昭和天皇は、戦争孤児たちが引き取られた佐賀の寺を訪ね、涙を流しました。」,
  after Claude's teasing hook was found too long). Claude's reading, told to the owner, not a rule: the first line
  gave the outcome (he wept) with no danger and no other side; the threat (the men with banners, one with a dagger)
  came only at second 35; two stories in one video (the girl, then the slope), the peak in the middle; no little-known
  turn at the end and no anchoring real photograph (none of the girl). For such a story, open on the other side and
  the danger (the man with the dagger waiting) and tell the gentle scene as what broke him; keep one thread.
- **To start from**: a story with a love, couple or mother-and-child side leads with it in the first line (owner,
  17/11/2026: `masako-rikon` was the only video with views); one moment a video (a whole life is the `ts` kind's);
  the owner's model script of 24/11/2026 ("When the owner sends an original video").
- The seal: `皇室の物語` (`皇室の話題` for news of the day).

### 2 and 6. Famous people: the writing of both branches (owner, 30/11/2026) — CHANNELS 3 AND 4
The famous-people topic has two branches: A, a couple or a family round one moment (block 2), and B, a whole life
(block 6). Their writing was set together on 30/11/2026 (owner, after the list below was shown: "đc, đẩy 2 luật lên
đi"). How it came: four drafts of a life of 志村けん were turned down ("vẫn ko ra gì", "nghe nó đéo liên quan gì đến
nhau mà nó cũng đéo hay"); the owner then showed the three videos of the topic that drew views ("đây là 3 video có
view": `2026-11-24-nakao-ikenami`, `2026-11-26-danjuro-mao`, `2026-11-24-rikuryu`); a script forced into their shape
was turned down too ("nó phải phù hợp với câu chuyện chứ, k thể cứ kể gượng ép như thế đc"); and of a hook: "nếu m là
ng nhật, m đọc hook m có hiểu ko, m có ở lại k hay lướt đi". These points win over any older line of blocks 2 and 6:
1. **The telling follows the story's own shape.** Before writing, say in one sentence what this story is and what
   question its first line asks. Never press the shape of another video onto it: the 志村けん and 松井秀喜 drafts
   that copied the shape of a hit ("N years since …, a promise revealed") promised what the story could not give
   and jumped back and forth in time.
2. **Real words first, writing after.** The heart of the script is three or four real lines of the people of the
   story themselves (the wife, the husband, the child, the master, the pupil), found in press or book sources
   before a sentence is written. A story without such lines is not written: choose another (the 志村けん drafts had
   none).
3. **The first line is one concrete moment or one real line** that a Japanese viewer understands at once and whose
   answer they cannot guess. A vague line (「…には、最後まで言えなかった願いがありました。」) or a riddle whose
   answer everyone knows (Nagashima's wish that Matsui manage the Giants, in every paper for years) is scrolled
   past. Before a script is shown, ask as a Japanese viewer: do I understand it, would I stay, do I already know the
   answer.
4. **After the first line, the story is told in the order it happened**, never back and forth.
5. **Few moments, each told as a scene** in two or three sentences; never one sentence a year.
6. **The end is a small, concrete, private detail or a real line that answers the first line**: the twisted scarf
   she dressed him in (`nakao-ikenami`), the blog title 「ママと結婚式したところだよ」 (`danjuro-mao`), the ring
   stuck at the knuckle (`rikuryu`), 「『遅いよ』じゃないですかね」, 「頼むから、仕事をさせてくれ」. Never a
   narrator's conclusion; never the first line again.
7. **A fresh angle helps**: what the people said recently (an interview, a book, a press conference), with the time
   since the event in the first line (「中尾彬が亡くなって2年半。」, 「…旅立って9年。」).
8. **The subject is free**: a death and a loss draw views as a love story does (`nakao-ikenami` and `danjuro-mao`
   are both about a death).

### 2. Stars: bereaved family & living entertainment stars after a life turn — CHANNEL 3
**Updated 4/12/2026 (owner: "ok chốt, cả việc gộp kênh 3 nữa")**: channel 3 covers **all Shōwa and Heisei entertainment
stars (singers, actors, idols, TV personalities — never athletes, who belong exclusively to channel 10)** across **both**
life-turn branches so its S-tier star pool stays deep (~150+ household names) with zero artificial split:
1. **A deceased star (or deceased spouse/child of a star) and the living family today** (`danjuro-mao` 60K,
   `nakao-ikenami` 18K, `saijo-hideki-8nen` 11K). **Never make a video where both people of the couple are dead**
   (`nomura-sachiyo` 555, `kiki-uchida` 442, `sakamoto-kyu` 345).
2. **A living entertainment star overcoming a major life turn or crisis** — severe illness, peak retirement into an
   unexpected path, or rebuilding life after a fall/debt (`中森明菜`, `山口百恵`, `石橋貴明`, `見栄晴`…). **Fairness rule for
   living people**: only facts confirmed publicly by the person, their family, the courts or major press; never mock age or
   appearance, and never touch unjudged accusations or open scandals. *(One short backstage/`神対応` interaction toward
   another person belongs to channel 4.)*

- **Must — the script (approved 4/12/2026)**:
  1. **Hook (≤ 56 characters, 4 rows max)**: name the household-name star immediately + **plant the striking present-day
     step, turn or contrast that moves viewers** (the quiet step Matsuda Seiko revealed at 62, the 12-year-old daughter's
     answer on her father remarrying, the star's unexpected life years after retiring). **Drop the mechanical suffix
     `「…その後の暮らしです。」`** unless completely natural, so hooks never sound repetitive.
  2. **Chronological 3-beat body (never jump back and forth)**:
     - Beat 1 (the loss or crisis): one concrete visual detail of the parting, illness or turning point.
     - Beat 2 (the quiet struggle after): told in our own storytelling words using press as raw material — never a dry list
       of dates or career records.
     - Beat 3 (the step forward in recent years — the heart of the video): a concrete act or 1–2 real spoken lines in `「」`
       from the last few years, with family as the emotional thread.
  3. **End on a concrete, hopeful present-day scene** (on stage, at home, with a keepsake) — never end on the death, the
     fall, or a narrator's conclusion.
  4. **11–15 sentences, `pace`: `1.25 / 0.05 / 0.15`, measured at `63–64 s`** (`tools/readings.py`, rendered `61–65 s`).

- **Must — pictures & pacing (owner, 4/12/2026: "chỉ cần hình ảnh phù hợp với ý nghĩa câu nói là đc")**:
  1. **Every picture matches the exact meaning and emotion of the line being spoken**: a sorrowful or crisis line takes a
     quiet, somber photograph; a warm memory or hopeful step forward takes a bright, smiling or expressive stage/family
     photograph; switch immediately to the person named by the line (mask any unpublicised minor's face with
     `tools/mask_faces.py`).
  2. **No picture held too long**: hook ≤ **5 s** (2 pictures if scene 1 > 5 s); body pictures **3–4.5 s each** (16–22
     pictures per 64 s; ≥ 2 pictures for any scene > 6 s, 3–4 pictures if > 10 s).
  3. **Look, seal, voice, music**: turn among `"album"`, `"band"`, `"full"` and `"magazine"` by the pictures (never >2
     in a row in the same frame); seal `家族の物語`, `夫婦の物語` or `あの人の今`; voice `青山龍星` (`"voice": 2.4`); owner's flute
     (`0.7`). Autonomous from press + library (no owner source video required).

- **Approved model scripts**:
  - **4/12/2026 — Bereaved family branch** (Matsuda Seiko after losing her only daughter Kanda Sayaka — earning a law degree
    at 62 in silence; 12 sentences, 634 kana, 63.8 s at 1.25):
    一人娘の神田沙也加さんを亡くした松田聖子が、六十二歳で明かした静かな一歩に、多くの人が涙しました。2021年12月、舞台で主
    演を務めていた三十五歳の沙也加さんが、公演当日の札幌で突然この世を去ります。雪の降る斎場の前で、父の神田正輝と並んで小
    さな骨壺を抱えた松田聖子は、深々と頭を下げたまま言葉を失っていました。「しばらくの間、そっとしておいていただけたらあり
    がたいです」。その言葉を残して紅白歌合戦も辞退し、彼女は表舞台から姿を消します。数か月後、黒いドレスでステージに戻った
    彼女は、涙をこらえながら客席へこう語りかけました。「沙也加の歌声は、いまもわたしの中でずっと生き続けています」。そんな
    深い悲しみの中で、彼女が誰にも言わずに続けていたことがありました。毎晩のように一人で机に向かい、通信教育で中央大学法学
    部の勉強をやり遂げていたのです。法律の本を開き、レポートを書き続けた四年間でした。2024年の春、六十二歳で卒業を果たした
    彼女は、「学ぶことが前を向く力をくれた」と明かしました。昨年末には紅白の舞台へ戻り、いまもコンサートではマイクを握りし
    め、空を見上げて娘のデビュー曲『ever since』を歌い続けています。
  - **1/12/2026 — Living comeback pacing reference** (`2026-12-01-kiyohara-10nen`, #133, 63.6 s at 1.25; already posted on
    channel 3 — note: from 4/12/2026 athletes go to channel 10, entertainment stars stay here).
  - **Earlier hits in `stories/`**: `2026-11-26-danjuro-mao` (60K), `2026-11-24-nakao-ikenami` (18K),
    `2026-12-02-saijo-hideki-8nen` (11K).
- Its issues: `python tools/video_issue.py 3 …` (title `[3. Chuyện đời sao Nhật] …`).

### 3. History: warlord wit, confrontation & dialogue drama (`sengoku`) — CHANNEL 5
**Rebuilt 4/12/2026 (owner: "ok chốt phương án cho kênh 5")**: after checking our own results (all 6 videos forced into the
heavy `jidai` frame drew only 155–267 views) and visually inspecting the storyboards of active Japanese History Shorts
channels, channel 5 drops dry battle-map lectures and the cluttered `jidai` frame, adopting the exact content + visual
formula of **`ほんまかいな日本史`** (`UCTgDJtLGfD2Xfw4dRgxQo5g` — only 15.9K subscribers yet hitting **`1.04M`, `190K`, `180K`,
`164K`, `158K`, `147K`** views across its 2026 Shorts).

- **Must — topic & content (`戦国逸話ドラマ`)**:
  1. **One dramatic interpersonal scene — confrontation, bluff, rebuke or unexpected kindness — between a Tier-S warlord
     everyone knows (`徳川家康`, `豊臣秀吉`, `織田信長`, `伊達政宗`, `武田信玄`, `上杉謙信`, `前田利家`…) and a retainer or rival**,
     told like a **60-second short film with direct spoken dialogue in `「」`**. Never dry troop-map lectures, never
     whole-life biographies, never unknown warlords in line 1.
  2. **Source radar**: scan proven `100K–1M+` anecdotes on `ほんまかいな日本史` (`UCTgDJtLGfD2Xfw4dRgxQo5g`), `深掘りJAPAN`
     (`UCrrk65x1q3gnnvIZTnTy-iQ`) and `日本史雑学チャンネル` (`UC52yH5u1rjeERpz71pFtuEQ`), cross-check the historical chronicle
     (`藩翰譜`, `信長公記`, `名将言行録`…; note scholarly disputes in `※` in the caption), and **rewrite completely in our own
     words**.

- **Must — the script**:
  1. **Hook (≤ 56 characters, 0–4 s)**: one crisp, ironic or tense sentence naming the Tier-S warlord + the surprising
     predicament (`敵が残した処刑道具を喜んで持ち帰ろうとした徳川家康は、たった一人の家臣に一喝されました。`). Put 2–3 key words in
     `"keywords"` so the hook highlights them in vivid red.
  2. **Body told straight as a live scene**: enter the scene immediately → the warlord's move or mistake → **1–2 sharp
     spoken lines in `「」`** that turn the tables → crisp resolution.
  3. **`pace`: `1.25 / 0.05 / 0.15`, measured at `63–64 s`** (`tools/readings.py`, rendered `61–65 s`).

- **Must — editing & AI visuals (`"style": "sengoku"` in `news/render.py`)**:
  1. **100% full-bleed vertical frame (`"style": "sengoku"`) — ZERO bars, tags or boxes**: picture fills `1080×1920`
     edge-to-edge; no top `masthead` bar, no `era` badge, no `headline` sub-banner, no bottom black box (`kicker` stays in
     JSON metadata for `video_issue.py` channel verification without cluttering the screen).
  2. **Single centered text focal point (`y ≈ 50–60%`)**:
     - Hook (`0–4 s`): bold white Gothic rows in the center with heavy black stroke and `"keywords"` in **red**.
     - Body (`4–64 s`): short 1–2 line phrases (`~8–13 chars/row`) in **74px bold white Gothic** with heavy black stroke
       near center, `"keywords"` in **yellow**.
  3. **15–18 static photorealistic live-action period AI images + slow `push-in` zoom — generated directly after script
     approval (skip futile web searches)**: because Sengoku interpersonal scenes have no real photographs, do not waste a
     `find` pass on generic web searches or mix actors with AI faces; right after script approval, generate (directly via
     Antigravity's image tool, or via prompt batch when running in Claude Code) a coherent set of **15–18 vertical `9:16`
     photorealistic Japanese live-action cinema stills** (`35mm film, natural lighting, weathered Sengoku armor/kimono,
     consistent character face & outfit across all scenes`) matched directly to each spoken sentence (3.5–4.5 s per image;
     ≥ 2 images if scene > 6 s). Always include `※ 一部の画像はAIで生成したイメージです` in the caption (common rule 14).
  4. **Seal, voice, music**: `"kicker": "戦国の物語"` (or period seal in JSON); voice `青山龍星` (`"voice": 2.4`); gentle piano
     (`0.7`); `"fx": {"motion": true, "text": true, "enhance": true}`.

- **Approved model script (4/12/2026 — Tokugawa Ieyasu scolded by Honda Shigetsugu over Takeda's execution cauldron, from
  `藩翰譜`; 11 sentences, 632 kana, 63.5 s at 1.25)**:
  敵が残した処刑道具を喜んで持ち帰ろうとした徳川家康は、たった一人の家臣に一喝されました。武田家が滅びたあと、新たに手に入れた駿
  河の地を家康が巡回していたときのことです。安倍川の河原に、見たこともないほど大きな鉄の釜が二つ置かれているのを見つけました。物
  を無駄にしない家康は、「これは珍しい、城へ運んで大切に使おう」と上機嫌で命じます。実はその大釜、武田の時代から罪人を釜ゆでにす
  るために使われていた恐ろしい処刑道具でした。まわりの家臣たちが家康の機嫌を損ねるのを恐れて黙り込むなか、鬼作左と呼ばれた本多重
  次だけが立ちはだかります。重次は釜を運ぶ人夫たちを呼び止めると、「殿のお許しなどいらぬ、今すぐここで叩き割れ！」と命じました。
  重たい槌が振り下ろされ、家康お気に入りの大釜はその場で木っ端みじんに砕け散ります。知らせを聞いて駆けつけた家康の前へ進み出ると、
  重次は一歩も引かずにこう言い放ちました。「天下を治めるお方が、人を煮殺すようなむごい道具を城に置いてどうなさいますか！」。「武
  田が滅びたのも、こうしたむごい仕置きで民の心が離れたからでございます」。真っすぐな言葉にハッとした家康は、自分の浅はかさを深く
  恥じてその場で重次に頭を下げ、二度と残酷な刑具を近づけませんでした。
- Its issues: `python tools/video_issue.py 5 …` (title `[5. Đấu trí thời Sengoku] …`).

### 6. Famous people's moving moments & `神対応` (`人物伝`) — CHANNEL 4
**Updated 4/12/2026 (approved by owner)**: channel 4 tells **one moving, generous or `神対応` moment — one spoken line or
one act — of a famous comedian, TV legend or national star toward another person** (a junior, a staffer, a fan, a parent,
disaster victims). Never a whole-life biography (`生涯`).

- **Must — topic selection from the 2-week YouTube radar (owner, 4/12/2026: "lấy những nội dung mà các kênh youtube đã
  dựng gần đây (tạm lấy mốc 2 tuần), xem nội dung nào có view thì mình viết lại kịch bản và dựng lại")**:
  1. **Do NOT brainstorm random old stories from memory** (overexposed stories everyone already knows flop at ~3K views).
     Instead, scan Shorts uploaded within the **last 2 weeks (`直近2週間`)** on the top Japanese channels in this niche:
     - `ハリーの芸人感動雑学` (`UC9-nV3PkE-D6z34n7_mxVaw`)
     - `ピヨの芸能感動話` (`UCUt4iOxXyQeU2wf_0yuTtEQ`)
     - `芸能界ほっこりFile` (`UCuSjP0j-Iz0sYjg1oyoynwA`)
     - `蘇る芸能人感動エピソード` (`UCJzoogtjN98wVXoUao-1N4g`)
     - `芸能人の感動エピソード集` (`UCUH6vxlW5gJxlFoZwXm0TTw`)
     - `感動エピソード【感動図書館】` (`UCGe1sZLQtIr7PnXLgBUCoVw`)
  2. Pick stories from that 2-week window that **already broke out in views** (tens of thousands to millions) and are not
     yet in `DA-LAM.md`.
  3. **Cross-check the primary source** (interview, radio, book, press article) to verify every quote, name and date, then
     **rewrite the script completely in our own storytelling words** (never copy the rival channel's script).
  4. **Autonomous — no owner source video needed**: never cut TV broadcast clips (Fuji TV/NTV/TBS/TV Asahi strikes + burnt-in
     variety telops/logos); build with clean press, stage and event photographs.

- **Who (viewers 35–65+ know at once, never a royal)**:
  - **Core (~70%) — Comedians & TV legends**: 志村けん, 加藤茶 & ドリフ, 明石家さんま, タモリ, ビートたけし, とんねるず,
    ダウンタウン浜田, ナインティナイン, 千鳥大悟, サンドウィッチマン, 江頭2:50, ウド鈴木, ピース又吉, 笑福亭鶴瓶, 桂歌丸…
  - **Also (~30%) — National actors & singers** when a sharp `神対応` or generosity episode breaks out on the 2-week radar
    (杉良太郎, 高倉健, 天海祐希, 由紀さおり, 木村拓哉, 大泉洋…).
  - **Excluded**: anyone in an open scandal or unjudged accusation; deceased star's bereaved family now → channel 3; living
    star's own comeback from illness/retirement/crisis → channel 10.

- **Must — the script (approved 4/12/2026)**:
  1. **Hook (≤ 56 characters, 4 rows max)**: open right at **the contrast (`ギャップ`), pointed question or puzzling act
     while holding back the answer/payoff** so viewers stay for sentence 2 (never spoil the whole resolution in sentence 1,
     and never pad with biographical setup after the hook).
  2. **The person's own real words carry the story**: **2–4 verbatim lines in `「」`** checked against interviews, books or
     broadcasts (self-deprecating jokes or gruff kindness are welcome — they feel human, never preachy).
  3. **4-beat flow**: (1) tension/curiosity hook → (2) the act and real spoken comeback → (3) one earlier scene or creed
     explaining *why* they act that way → (4) a concrete recent/final image echoing the opening (never a moralizing conclusion).
  4. **Read fast**: `"pace": {"speed": 1.3, "line_pause": 0.05, "scene_pause": 0.15}`, measured at **`63–64 s`**
     (`tools/readings.py`, rendered `61–65 s`).

- **Must — pictures & pacing**:
  1. **Every picture matches the exact meaning and emotion of the spoken line**: comedic stage/smiling photos for lighthearted
     or self-deprecating lines; quiet, earnest photos for serious or emotional lines; **switch immediately to the other
     person's face** when the narration names them.
  2. **Clean photographs only**: press, stage and event photographs — **no TV screenshots carrying channel logos, variety
     telops or corner wipes**.
  3. **No picture held too long**: hook ≤ **5 s** (2 pictures if > 5 s); body **3–4.5 s each** (16–22 pictures per 64 s;
     ≥ 2 pictures for any scene > 6 s).
  4. **Look, seal, voice, music**: `"full"` first when tall, sharp pictures are available (`"band"` or `"magazine"` when
     landscape); seal **`人物伝`**; voice `青山龍星` (`"voice": 2.4`); gentle piano (`0.7`).

- **Approved pacing & writing models** (at `speed: 1.3`):
  - **2/12/2026** (`2026-12-02-sugi-baimei`, #150, 63.7 s at 1.3, 13 sentences; BuzzFeed Japan 2020/01/01, 日刊ゲンダイ
    2024/01/24):
    震災の避難所でカレーを配っていた杉良太郎に、テレビの記者が聞きました。「それってやっぱり、売名ですか？」杉は、すぐに言い返し
    ました。「もちろん売名だよ。売名に決まってるじゃないか」。のちに杉は、こう振り返っています。「本当は相手にしない方がいいんだ
    けど、売り言葉に買い言葉で。まあ、修行が足りないね」。外務省の高官に聞かれたときも、「もちろん売名です」と答えて、こう続けま
    した。「でも、ひとつ付け加えていいですか」。「あなた、私がやってきたこと全部やってから、もういっぺん同じ質問をしてくれます
    か」。杉が初めて人のために動いたのは、15歳のときでした。当時は高価だったテレビの、一番安い白黒を買って、家族に捨てられた人
    も多い養老院へ届けます。すると、お年寄りたちがベッドの上に正座して、15歳の少年に手を合わせたのです。「手を合わせるっていうの
    は、普通は神や仏だけでしょ。人間に手を合わせるところなんて、見たことがなかったわけです」。その日から60年あまり、杉は刑務所を
    回り、ベトナムの孤児たちの里親になり、つぎ込んだお金は40億円を超えます。2024年の元日、能登半島を大きな地震が襲いました。避
    難先で包丁を握り、自分の畑で採れた野菜でカレーを作っていたのは、79歳の杉良太郎でした。
  - **4/12/2026** (Egashira 2:50 pacing reference, 63.5 s at 1.3, 12 sentences; note: live stories are chosen from the
    2-week YouTube radar above rather than overexposed classics).
- Its issues: `python tools/video_issue.py 4 …` (title `[4. Khoảnh khắc đẹp của sao Nhật] …`). The earlier whole-life videos
  (`2026-12-01-yanase-anpanman` #131, `2026-12-02-takakura-haha` #140) are retired.

### 7H. Hậu trường Hoàng gia Nhật: palace winds, contrasts & poised defences (`皇室秘話`) — CHANNEL 7
**8/12/2026 — the videos of this kind are posted on account 1** (owner: "mấy video gần đây đều đăng ở đó chứ k phải đăng ở
kênh 7"), and from that day one made for account 1 is opened as channel 1 (`python tools/video_issue.py 1 …`, seal
`皇室秘話`, the table "kênh 1" of `DA-LAM.md`); see "8/12/2026: only channel 1 matters", near the top of this file. The
rules below are the writing rules of the kind, whichever account it is posted on.
**Updated 4/12/2026 (approved by owner with trial script)**: channel 7 tells **behind-the-scenes palace pressure,
contrasts between imperial branches, and poised `スカッと` defences/rescues** — pressure from 宮内庁 or weekly press,
contrasts in conduct at ceremonies/press conferences (Akishino/Kiko vs the Emperor's household), and quiet, dignified
interventions by Princesses Kikuko, Hisako, Hanako, Sayako or Empress Masako. (Pre-Reiwa historical episodes belong to
channel 1; pure Reiwa `神対応` and warm family moments belong to channel 13.)
- **Autonomous operation (owner, 4/12/2026: "ổn, chốt 3 kênh này")**: channel 7 **does not require the owner to download
  and send videos** (since 90% of rival 20-min palace-drama channels on YouTube only slide static photos behind huge
  text). Instead:
  1. Scan high-view topics from the reference channels (`それいけ皇室`, `皇室の輝き`, `みんなの皇室`, `日本を愛で包む`, `皇室栄華`)
     and cross-check facts in `宮内庁` press transcripts, `週刊文春`, `女性自身`, `婦人公論` and chamberlains' memoirs, building
     with crisp original press photographs (16–22 photos per 64 s).
  2. When the owner chooses to send a video with real ceremonial footage, cut `<= 5s` non-adjacent clips as below.
- **Must — the script (4-beat structure, approved 4/12/2026)**:
  1. **Hook (≤ 56 characters, 4 rows max)**: name the royal figure immediately + a concrete, visible anomaly or moment of
     pressure at a ceremony or press conference (the too-short mourning veil, a pointed reporter question, an out-of-place
     seating/gift). Never open with a nameless generality (「祝いの裏で起きた返り討ち…」).
  2. **Raise the isolation/stakes in sentences 2–3**: 1–2 sentences showing why the moment was tense (relentless weekly
     articles, strict court protocol, or public criticism even from within the family).
  3. **The poised turnaround (`スカッと` / rescue)**: the defender answers **without raising their voice** — through
     impeccable protocol or one calm, devastatingly clear real quote in `「」`.
  4. **Safe boundary & visual ending**: no vulgar abuse words (`大発狂`, `意地悪`) that risk strikes/defamation; place
     documented acts side by side so viewers see the contrast themselves, keep unconfirmed palace rumours to at most one
     objective sentence with a `※` note in the caption, and **end on a concrete present-day scene** (never *"あなたはどう思いますか？"*).
  5. **11–15 sentences, `pace`: `1.25 / 0.05 / 0.15`, measured at `63–64 s`** (`tools/readings.py`, rendered `61–65 s`).
- **Must — pictures, source-video cuts & pacing (owner, 4/12/2026)**:
  1. **Source-video cuts ≤ 5 s each, never two adjacent cuts back-to-back**: cut small clips of **at most 5 seconds**
     from the owner's source video (cropped clean of burnt-in captions, title boxes and logos). **Never place two
     consecutive 5 s cuts from adjacent moments of the source video right after each other** (that creates a 10 s
     continuous stretch of the original video and risks duplicate/reused-content detection) — break them up with external
     press photos (`wiki:`, `web:`, `page:`) or jump to a non-adjacent part. **Reusing the same cut or picture later in
     another scene is allowed** when it fits the story. Always verify the year of any photo shown in a source video (the
     first source mislabelled a 2024 photo as 2000).
  2. **No picture held too long; cut on the person named**: hook picture ≤ **5 s** (2 pictures if scene 1 > 5 s); body
     pictures/clips **3–4.5 s each** (16–22 visuals per 64 s; ≥ 2 visuals for any scene > 6 s, 3–4 visuals if > 10 s). In
     contrast scenes, **switch the face on screen immediately when the narration names the other person**.
  3. **Look, seal, voice, music**: alternate `"magazine"` (modern weekly-magazine look) and `"band"` (with `masthead` ≤ 9
     chars when source clips/photos are landscape); seal **`皇室秘話`**; voice `青山龍星` (`"voice": 2.4`); owner's flute
     (`owner-flute-1-long.mp3`, `"volume": 0.7`).
- **Approved model scripts**:
  - **4/12/2026** (2004 press conference — Princess Sayako's calm defence of Masako at the height of palace criticism;
    11 sentences, 640 kana, 63.8 s at 1.25; owner: "hay, ổn"):
    療養中の雅子さまに批判が集まっていた2004年、義理の妹・紀宮さまが会見で返した答えが空気を一変させました。世継ぎの重圧の
    中で雅子さまが公務を離れると、週刊誌は連日のように厳しい記事を書き立てます。さらに秋篠宮さままでが会見で東宮家のあり方
    に苦言を呈し、皇室の中の溝までが公の場で取り沙汰されました。そんな渦中で開かれた、たった一人の義理の妹、紀宮さまの誕生
    日会見。記者たちは、小姑にあたる内親王からも厳しい言葉が出るのではないかと、質問をぶつけます。しかし紀宮さまは、静かな
    声でこう答えました。「東宮妃殿下のお立場やご苦労は、私などには計り知れない重さがあると思います」。さらに公務を休んでい
    ることにも、「何もお気になさらず、ゆっくり休んでいただきたい」と、真っすぐにかばい続けたのです。実際、紀宮さまは報道
    陣の目を避けて東宮御所へ足を運び、幼い愛子さまの遊び相手になって雅子さまを支えていました。翌年に結婚して黒田清子さんと
    なった後も、両陛下は彼女のマンションを笑顔で訪ね、一緒に夕食を囲んでいます。令和の即位礼の日、伊勢神宮の祭主として白い
    装束で誰よりも深く祈りを捧げていたのは、あの日、姉を守り抜いた義理の妹でした。
  - **3/12/2026** (`stories/2026-12-03-veil-kikuko.json`, issue #160, 63.6 s at 1.25): the 2000 funeral of Empress Kōjun,
    Masako's short veil, Princess Kikuko (88) replacing it on the spot and defending her in 婦人公論 (22/1/2002).
  *(Channel 7 was the business channel until 3/12/2026; old issues keep `[7. Doanh nghiệp]`, new ones `[7. Hậu trường Hoàng gia Nhật]`.)*

### 9. Hidden & forgotten real Japan, 「…3選」 (`showa`) — CHANNEL 9
**Updated 4/12/2026 (owner: "ok đc")**: channel 9 (**Nhật Bản bị lãng quên**) drops ordinary Shōwa/bubble nostalgia lists (`83–198`
views, which viewers 40+ already remember) and focuses exclusively on **「…3選」 lists of real, documented things in Japan
that were hidden, erased or shockingly different from what people think** (`2026-12-03-maboroshi-minzoku` drew **4,046
views in 1 day**; market Shorts hit `459K–4.05M`).

- **Must — 4 proven `…3選` pillars & source radar**:
  1. **Hidden peoples, vanished classes & unusual historical trades** (`幻の民族3選`, special Edo/Meiji roles…).
  2. **Villages erased from the map & real forbidden places (`禁足地` / `立入禁止区域`)** (`地図から人が消えた場所3選`,
     submerged dam villages, copper-poisoned valleys, sacred no-entry forests/islands…).
  3. **Harsh documented rural/historical customs** (`かつて実在した過酷な風習3選` — prewar/feudal village rites and severe
     traditions; everyday postwar `1955–1989` Shōwa household items, school life, snacks and medicines belong exclusively to
     **channel 6 (`dagashi`)**).
  4. **Real Japanese history erased from textbooks or events that nearly destroyed Japan** (`教科書から消えた日本史3選`,
     `日本が滅亡しかけた出来事3選`…).
  - **Radar channels**: scan breakout `…3選` Shorts on `@不思議な探究者` (`UCvflSID4rcFXiS5CnQCJcDQ`), `サクトシ`
    (`UCbemdIKbFIOIbBfXM2X3Xuw`), `ノア【人類と地球の記録】` (`UCtwM593h51kB0HktuEgNK0A`), `歴史戦記`
    (`UCfkAta8jW51xNJprKljEsvw`), `なるほど地理` (`UCmzj8pO1YtKLmcmaMPf9wbQ`) and `ヒロの都市伝説`
    (`UCiYX_8_T7vdcIQ80ABxrlCA`). **Strict truth filter**: keep **only documented historical places, peoples and customs**
    (drop fabricated internet horror legends like Inunaki/Sugisawa); verify every figure in two sources, treat minorities
    with respect (Ainu, Ryukyu), and put scholarly disputes in a `※` note.

- **Must — the script (`63–64 s` at `1.25`)**:
  1. **Scene 1 = Title `「…3選。」` + a 1.5 s retention teaser for item #3**: read the title aloud at second 0, immediately
     followed by one short sentence teasing why the 3rd item is the most shocking (`「特に3つ目は、かつて東京の9倍もの人口密度
     がありました。」`) so viewers stay to the end.
  2. **Three items (`「1つ目。」`, `「2つ目。」`, `「3つ目。」`)**: each opened by a chapter card (`"value": "1"`, `"headline"` =
     short intriguing label without giving away the final name if withheld) + 2–3 crisp sentences with one striking figure,
     **holding the item's true name to its very last words** (`「…その村の名前は、徳山村。」`). Put the strongest item at #3.
  3. **Ending**: one quiet, resonant closing sentence; no greeting, no call to subscribe.

- **Must — editing & two-step image workflow (`"style": "showa"`)**:
  1. **Step 1 — Search real archival & site photographs first (`find`)**: run `wiki:`, `jps:` and Japanese `web:` searches
     first, because authentic Meiji/Taishō/Shōwa black-and-white photographs and real desolate site photos are what make
     viewers believe the story immediately.
  2. **Step 2 — AI fallback ONLY when a scene has no surviving photograph**: if a specific pre-camera custom or vanished
     detail returns no usable real photo during `pick`, report that exact scene and generate/supply 1–2 subdued archival-look
     AI images (adding `※ 一部の画像はAIで生成したイメージです` to the caption).
  3. **Pacing & settings**: `"style": "showa"` (full-bleed `1080×1920`, stacked yellow/red + white `3選` hook, chapter cards
     with deep `hit` sound, centered `74px` white gothic captions with `"keywords"` in yellow, no `kicker`), **18–24
     pictures per 64 s** (2.5–4 s per picture, matched to each phrase), `"fx": {"motion": true, "text": true, "enhance":
     true}`, `pace`: `1.25 / 0.05 / 0.15`, `"voice": 2.4`, gentle piano (`0.7`).

- **Approved model scripts**:
  - **4/12/2026** (3 real places in Japan where entire populations vanished from the map; 8 scenes, 15 lines, 619 kana,
    63.4 s at 1.25):
    日本に実在した、地図から人が消えた場所3選。特に3つ目は、かつて東京の9倍もの人口密度がありました。1つ目。明治時代、日本一
    の銅山から流れ出た有毒な煙で、周りの山の木が1本残らず枯れ果てた村がありました。田んぼも畑も作れなくなり、400年続いた村は
    1902年にすべて買い上げられて地図から姿を消します。いまも岩肌がむき出しの渓谷に墓石だけが残るその村は、栃木の松木村。2つ
    目。浜名湖の3倍もの水をためる日本最大のダムを造るため、1500人の住民が1000年受け継いだ土地を離れた岐阜の山奥の村です。
    1987年に学校も神社も深い水の底へ沈みましたが、渇水の夏だけ、昔の橋や石垣が湖の底から姿を現します。その村の名前は、徳山
    村。3つ目。長崎の海に浮かぶ小さな岩の島に、かつて5200人もの炭鉱の家族が肩を寄せ合って暮らしていました。日本初の鉄筋ア
    パートや映画館、学校まで並びましたが、1974年の閉山で全員が島を去り、無人島になりました。その島の名前は、端島、通称・軍艦
    島。かつてそこには、確かに人々の温かい暮らしがありました。
  - **3/12/2026** (`stories/2026-12-03-maboroshi-minzoku.json`, #157, 63.2 s — 4,046 views in 1 day).
- Its issues: `python tools/video_issue.py 9 …` (title `[9. Nhật Bản bị lãng quên] …`). The pre-4/12 goods rankings are stopped.

### Ký ức Shōwa: Shōwa everyday & childhood memories (`今ならありえない昭和` · `dagashi`) — CHANNEL 6
**Rebuilt 4/12/2026 (owner: "đc, chốt kênh 6 làm thời showa" → "ok dựng đi")**: after seeing why dry macro-economic Shōwa
lists (`消費税0%, 郵便貯金`, generic B&W bank photos) stalled at `198` views while **`昭和ルーティン`** (`UC0ft-GjtHiul2fO1wamK0cA`,
23.5K subscribers) hits **`40K–100K` views on every single upload without a flop** (`100K` 駄菓子屋4選, `96K` 冬の学校4選,
`58K` 小学校4選 in 3 days, `47K` 大掃除4選 in 1 day — and even a 146-subscriber copycat `UCfIpJCfHdl58O_9b2KqS49Q` hit `25K`),
channel 6 adopts that exact relatable-memory + warm 1970s anime AI visual formula (`300–500+` video pool).

- **Must — topic & zero-overlap boundary (`今ならありえない / 今なら一発アウト！昭和の〇〇4選`)**:
  1. **Concrete sensory memories of postwar Shōwa (`1955–1989`) that every Japanese viewer aged 45–75 lived through, yet would
     be banned or unthinkable under Reiwa rules** (never dry macro-economic tax/pension lectures):
     - **School & childhood**: winter classrooms, school lunches (`給食`), `駄菓子屋`, dangerous toys & stationery, summer/winter
       vacations, sports days, school checkups.
     - **Home, seasons & neighborhood**: New Year (`年末年始`), year-end cleaning (`大掃除`), living-room CRT TVs, home medicine
       boxes (`赤チン`…), public baths, retro vending machines, vanished snacks/drinks.
     - **Transit & workplace**: sleeper/local trains (`夜行列車`), buses, Shōwa `OL` & office habits, cash paydays, company trips.
  2. **Source radar**: scan breakout Shorts on `昭和ルーティン` (`UC0ft-GjtHiul2fO1wamK0cA`), `昭和タイムカプセル`
     (`UCA8u6KOOROpPS80DgMQtcsg`), `昭和のありえない日常` (`UC7uxYnQTi1BbgE8DRfj8xJw`), `昭和の一生、再現しました。`
     (`UCfIpJCfHdl58O_9b2KqS49Q`) and the Shōwa food/daily-life hits of `@不思議な探究者` (`UCvflSID4rcFXiS5CnQCJcDQ`); verify
     every modern comparison figure against official surveys (`文部科学省`, `厚生労働省`…) and rewrite 100% in our own words.
  3. **Hard boundary with channel 9 (`showa`)**: vanished villages, `禁足地` forbidden zones, hidden peoples (`サンカ`, `アイヌ`),
     harsh feudal village customs and textbook-erased dark history belong strictly to **channel 9** (archival B&W photos).
     Channel 6 covers warm/humorous postwar everyday, school, snack, household and commuter memories in nostalgic anime art.

- **Must — the script (`63–64 s` at `1.25`, warm `です・ます` narration)**:
  1. **Hook (≤ 56 characters, 0–3.5 s)**: read the title straight (`「今なら一発アウトな、昭和の冬の学校4選。」` or
     `「今ならありえない、昭和の〇〇4選。」`), no preamble.
  2. **4 items (`1つ目は…` · `2つ目は…` · `3つ目は…` · `4つ目は…`, or `3選` when details run richer)** — flow straight from item
     to item without dead dark chapter cards:
     - **(a)** Name the familiar Shōwa habit or object;
     - **(b)** Paint **one vivid sensory detail** viewers immediately feel (`bread toasted on the classroom stove`, `drawing
       with fingers on white-fogged windowpanes`, `holding it in till home because the tiled squat toilet was freezing`);
     - **(c)** Contrast directly with **one concrete Reiwa statistic or rule** (`99%+ of public schools now have A/C`,
       `70%+ of school toilets are warm Western seats`, `hygiene rules ban taking an absent child's school bread home`).
  3. **Comment-driving closing question**: end on one warm personal question (`「あなたが通っていた昭和の学校は、いくつ当てはま
     りましたか。」`) so 45–75+ viewers flood the comments with their own memories.
  4. **Pacing**: `"pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}`, measured with `tools/readings.py` at
     **`63–64 s`** (rendered `61–65 s`).

- **Must — editing & warm 1970s anime AI visuals (`"style": "dagashi"` in `news/render.py`)**:
  1. **100% full-bleed warm frame (`"style": "dagashi"`) — ZERO bars, boxes or corner seals**:
     - Hook (`0–3.5 s`): lead stamp (`今なら一発アウト` / `今ならありえない`) in **vivid warm yellow** above the theme + count
       (`昭和の冬の学校4選`) in **crisp white**, both with heavy black stroke.
     - Body captions: centered `74px` bold white Gothic with heavy black stroke, automatically highlighting `1つ目は`..`4つ目は`
       and `"keywords"` in **warm yellow**.
  2. **16–20 vertical `9:16` nostalgic 1970s Japanese anime/watercolor AI illustrations — generated directly after script
     approval (skip futile web searches)**: right after script approval, generate a coherent set of **16–20 vertical `9:16`
     warm hand-drawn 1970s Shōwa anime illustrations** (`Ghibli / Chibi Maruko nostalgic 1970s Japan aesthetic, warm golden
     sunset & classroom wood tones, expressive everyday action matching every spoken phrase`, `3–4 s` per illustration, slow
     `push-in` / `pan`, never > 5 s on one image; never mix B&W archival photos or modern photos). Always include
     `※ イラストはAIで生成した昭和のイメージです` in the caption (common rule 14).
  3. **Voice, music, fx**: voice `青山龍星` (`"voice": 2.4`); gentle nostalgic piano (`music:Gymnopédie Satie piano` at `0.7`);
     `"fx": {"motion": true, "text": true, "enhance": true}`.

- **Approved model script (5/12/2026 — 4 Shōwa winter-school memories unthinkable today; 14 lines, 634 kana, 63.3 s at 1.25;
  modern figures checked against 文部科学省 公立学校施設調査)**:
  今なら一発アウトな、昭和の冬の学校4選。1つ目は、教室の真ん中に置かれた一台だけのストーブです。ストーブのすぐ横は顔が火照るほど
  熱いのに、隙間風の吹く窓際の席はコートを着たいほど震えていました。上に乗せた大きなやかんでお湯を沸かし、給食のパンを温める子も
  いましたが、いまは公立校の99%以上にエアコンがあります。2つ目は、ストーブをつけたまま窓を閉め切ることです。当時の教室は窓ガラス
  がいつも真っ白に曇り、休み時間になると指で絵や文字を書いて遊んでいました。いまでは国の厳しい基準があり、冬でも空気を入れ替える
  ためこまめに窓を開ける決まりになっています。3つ目は、凍えるほど暗くて寒い和式トイレです。タイル張りのトイレは行くのが怖く、水道
  の水も氷のように冷たかったので、家まで我慢する子も珍しくありませんでした。いまでは学校のトイレも、7割以上が温かい洋式に変わって
  います。4つ目は、風邪で休んだ友達の家へ給食のパンを届けることです。放課後になると、近所の子がプリントと一緒に、袋に入れたコッペ
  パンやみかんを玄関まで届けていました。いまでは食中毒を防ぐため、休んだ子の給食を持ち帰るのは禁止されています。あなたが通ってい
  た昭和の学校は、いくつ当てはまりましたか。
- Its issues: `python tools/video_issue.py 6 …` (title `[6. Ký ức Shōwa] …`); its table "Kênh 6 — Ký ức Shōwa" in `DA-LAM.md`.

### Bí ẩn khoa học và khảo cổ: science, engineering, earth & historical mysteries (`shinen`) — CHANNEL 8
**Rebuilt 4/12/2026 (owner: "ok chốt chủ đề này cho kênh 8" → "có, chốt, đẩy luật mới lên đi")**: channel 8 adopts the
content, writing voice and visual formula of **`深淵のアーカイブ` (`@mystery_shinen`, `UCY7uzrS5F7JptQ8pTPV3Beg` — 33.2K
subscribers hitting `3.4M`, `1.2M`, `1.0M`, `942K`, `927K`, `855K`, `853K`, `777K`, `728K`, `712K` views)**, widened across
both `…3選` and single deep-mystery formats plus archaeological/chronicle hypotheses (`400–600+` video pool).

- **Must — topic scope, two formats & YouTube radar**:
  1. **Run BOTH formats in the same `"style": "shinen"` look** so the channel never burns through its topic pool too fast:
     - **`…3選` list videos (~60%)**: 3 extraordinary documented facts, artifacts or anomalies on one tight theme
       (`現代でも再現できない日本の超絶技術3選`, `地球を掘り続けたら見つかったまさかの〇〇3選`, `専門家も解明できない日本人の謎3選`…).
     - **Single deep-mystery videos (~40%, 1 story = 1 video)**: one engineering feat, geological obstacle, historical vessel/
       megastructure or ancient chronicle enigma told in full depth (`黒部ダムを7カ月止めたわずか80mの正体` 240K–950K,
       `日本が小さな島国なのは地図に隠された嘘` 853K, `戦艦大和が2時間で沈んだ本当の理由` 712K, `今の日本人では不可能・江戸時代の馬鹿パワー` 280K…).
  2. **Three core topic pillars** (never textbook trivia every Japanese schoolchild already knows):
     - **Pillar 1 — Japanese lost technology, National Treasures, engineering feats & unsolved Japanese origins**:
       unreproducible crafts (`曜変天目`, `玉鋼`, `万年時計`, `和時計`), megastructures & tunnels (`黒部ダム破砕帯`, underground
       flood cathedrals, hidden foundations), Japanese language isolate / 3-ancestry genome / `YAP` gene, recorded Edo
       physical feats.
     - **Pillar 2 — Deep earth, permafrost, deep ocean & extreme planetary phenomena**: deep drilling (`ちきゅう`, Mponeng,
       Kola Superdeep Borehole), radiation-fed subterranean microbes, permafrost discoveries, megatsunamis, volcanic/island
       resurrection mysteries.
     - **Pillar 3 — Megastructures, ancient artifacts (`オーパーツ`), chronicle enigmas & overturned world myths**:
       archaeological sites, `日本書紀` / ancient records and myth-geology links, map distortions and common-sense myths.
  3. **Source radar & `※` rule (common rules 9 & 10)**: scan proven `100K–3.4M` Shorts on `深淵のアーカイブ`
     (`UCY7uzrS5F7JptQ8pTPV3Beg`), `サクトシ` (`UCbemdIKbFIOIbBfXM2X3Xuw`), `ノア【人類と地球の記録】`
     (`UCtwM593h51kB0HktuEgNK0A`), `ヒロの都市伝説` (`UCiYX_8_T7vdcIQ80ABxrlCA`) and `ワールド雑学総研`
     (`UCFwq-a5vIHm9CPNnWVDnwXw`), plus breakout Japanese engineering/geology/history-mystery Shorts. **Do NOT choke the
     pool by requiring 100% settled science**: documented archaeological/historical hypotheses and ancient chronicle accounts
     (`諸説`) are welcome (add `※ 諸説あります` or scholarly context in the caption; if a famous urban legend is fake, debunk it
     in one crisp sentence and pivot to the weirder real discovery). Drop cheap fabricated internet ghost horror.
  4. **Zero-overlap boundary**: vanished Japanese villages, `禁足地` forbidden zones, hidden peoples and old social customs in
     archival B&W photos belong to **channel 9 (`showa`)**; Sengoku warlord interpersonal dialogue drama belongs to
     **channel 5 (`sengoku`)**.

- **Must — the script (`63–64 s` at `1.25`, crisp `だ・である` archive voice)**:
  1. **Tone**: crisp declarative **`だ・である`** sentences (`〜たった3つだけだ。`, `〜解明できていない。`, `〜戻らないものもあるのだ。`) —
     never `です・ます`, never dry textbook definitions.
  2. **Opening (0–5.5 s)**:
     - **`…3選` format**: Line 1 (`"quote": true`, ≤ 56 chars) reads the `…3選` title straight; Line 2 immediately plants a
       high-curiosity teaser for item #3 (`「最後は、一流技術者100人がかりでも敵わなかった男の話。」`) so viewers stay to the end.
     - **Single-mystery format**: Line 1 (`"quote": true`, ≤ 56 chars) states the concrete paradox or scale shock upfront,
       putting 2–3 key words in `"keywords"` so they highlight in vivid red.
  3. **Body — cognitive flip + visceral physical comparison in every beat**:
     - On `…3選`, open each item upfront with **`「その1、〇〇。」` · `「その2、〇〇。」` · `「その3、〇〇。」`** on its own chapter-card
       scene (`"value": "①"` / `"②"` / `"③"`, `"headline": "<Name>"`, `"quote": true` on the callout line — do NOT hide the
       name till the end like channel 9). Follow with 3 crisp sentences delivering **verified numbers + a cognitive flip or
       physical scale image** (*"upside-down Mt. Everest plus 3 km still doesn't pierce the apple's skin"*, *"modern CT scans
       still cannot reproduce an 800-year-old blade"*, *"100 engineers worked a full year and couldn't match the brass
       baseplate made by one man in 1851"*). Put the strongest item at `その3`.
     - On single-mystery stories, build straight from the opening anomaly → physical obstacle / measurement → surprising
       scientific or historical truth.
  4. **Ending**: one cold, lingering philosophical sentence; never moralize, never ask for likes/follows in speech.
  5. **Pacing**: `"pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}`, measured with `tools/readings.py` at
     **`63–64 s`** (rendered `61–65 s`), with explicit `"say"` readings on technical/historical kanji (`玉鋼 → タマハガネ`,
     `心柱 → シンバシラ`, `曜変天目 → ヨーヘンテンモク`, `田中久重 → タナカヒサシゲ`).

- **Must — editing & AI visuals (`"style": "shinen"` in `news/render.py`)**:
  1. **100% full-bleed vertical frame (`"style": "shinen"`) — ZERO bars, boxes or corner seals**:
     - Hook (`0–3 s`): on `…3選`, bold white Gothic rows with red `"keywords"` above a huge golden **`3選`** (`SHOWA_YELLOW`);
       when Line 2's retention teaser plays (`3–5.5 s`), the big title clears so the zooming visual + centered teaser take
       over. On single-mystery videos, bold centered white Gothic rows with red `"keywords"`.
     - Chapter cards (`…3選`): **`①` / `②` / `③` + Item Name** in bold white Gothic with heavy black stroke directly over
       the bright opening picture of each item (with a deep `hit` sound), keeping the artifact/scene clearly visible above.
     - Body captions: centered `74px` bold white Gothic (`y ≈ 67%`) with heavy black stroke and `"keywords"` in **yellow**.
  2. **16–20 photorealistic vertical `9:16` AI cinema stills — generated directly after script approval (skip futile web
     searches)**: right after the owner approves the script, generate a coherent set of **16–20 vertical `9:16`
     photorealistic dark-cinematic AI images** (`high-contrast dramatic lighting, crisp material textures, main subject
     large in the upper-middle frame clear of lower-center text, darkened edges`) matched phrase-by-phrase to each spoken
     sentence (`3–4 s` per image, slow `push-in` / `pull-back`, never > 5 s on one image; never use tiny landscape web
     photos, cluttered diagrams or text-covered pages). Always include `※ 一部の画像はAIで生成したイメージです` in the caption
     (common rule 14).
  3. **Voice, music, fx**: voice `青山龍星` (`"voice": 2.4`); mysterious/somber piano (`music:Satie Gnossienne piano`,
     `music:Gymnopédie Satie piano`, `music:Chopin Nocturne piano` at `"volume": 0.7`); `"fx": {"motion": true, "text":
     true, "enhance": true}`.

- **Approved model script (4/12/2026 — 3 Japanese technologies modern science still cannot reproduce: Yōhen Tenmoku,
  Tamahagane sword steel, Tanaka Hisashige's 1851 Myriad-Year Clock; 15 lines, 628 kana, 63.9 s at 1.25)**:
  現代でも再現できない、日本の超絶技術3選。最後は、一流技術者100人がかりでも敵わなかった男の話。その1、曜変天目。800年前に焼かれ
  た茶碗で、完全な形で残るのは世界にたった3つだけだ。焼かれた本場の中国には一つも残らず、3つすべてが日本の国宝になっている。器の
  中に浮かぶ青い光は角度で宇宙のように色を変え、何千回試しても誰も再現できていない。その2、日本刀の玉鋼。砂鉄と木炭を三日三晩燃
  やし続ける、古来のたたら製鉄でしか生まれない特別な鋼だ。戦後、最新の金属学で代わりの鉄が試みられたが、同じ品質はついに作れな
  かった。鎌倉時代の名刀は、最新のCTスキャンで解析しても、その鍛え方を再現できていない。その3、万年時計。1851年、職人の田中久重
  が、ゼンマイ一回で一年動く時計をひとりで作り上げた。千個を超える手作り部品が、太陽と月の動きから旧暦の変化まで自動で表示する。
  2005年、100人以上の技術者が復元に挑んだが、丸一年かけても土台の真鍮の板さえ同じ品質で作れなかった。技術は進化すると思われがち
  だが、一度途絶えれば二度と戻らないものもあるのだ。
  (Sources: 静嘉堂文庫美術館 / 藤田美術館 / 大徳寺龍光院 国宝『曜変天目』, 日刀保たたら・日本鉄鋼協会『玉鋼と日本刀の科学』, 国立科学博物館・東芝『万年時計復元プロジェクト』2005.)
- Its issues: `python tools/video_issue.py 8 …` (title `[8. Bí ẩn khoa học và khảo cổ] …`); its table "Kênh 8 — Bí ẩn khoa học và khảo cổ" in `DA-LAM.md`.

### Bóng chày và thể thao Nhật: Japanese baseball & athlete single-moment stories (`球界秘話`) — CHANNEL 10
**Rebuilt 4/12/2026 (owner: "phương án A" → "ok chốt")**: to achieve **0% overlap** with channels 3 and 4, living
entertainment stars returned to channel 3 and channel 10 moved exclusively to **Japanese Pro Baseball / MLB (`プロ野球` ~80%)
and iconic national athletes (~20%: figure skating, Olympics, Sumo)** — one of the largest Shorts niches in Japan
(`12.78M` Ohtani, `4.11M & 3.97M` Ichiro, `3.75M & 3.20M` Yamamoto, `1.14M` Ohtani booing in 10 days, `575K` Ichiro bow in
3 days). Never dry daily game-score news.

- **Must — topic selection from the 2-week YouTube radar (autonomous, no owner source video needed)**:
  1. Scan Shorts uploaded within the **last 2 weeks (`直近2週間`)** on top Japanese baseball/athlete story channels:
     - `なんでジャパン` (`UCn6eoiDrocx1a-nudjFSNDg`)
     - `人生送りバント` (`UCshB0aLPfJb_XBrSvSt_2Dw`)
     - `9回裏の野球雑学` (`UCjhUR4JEP3GM550A6kgsWIw`)
     - `代打の神様` (`UCVQnQcXGx-wOpnAPIgCFmbw`), `ノノたまTV` (`UC4DfUTbVd0dlIsVj3tmIYxA`), `鳥肌ベースボール` (`UCJfHT4b37eP-1B1fFYSwA2A`)
  2. **Prioritize active, currently hot icons first** (大谷翔平, 山本由伸, イチロー, ダルビッシュ有, 佐々木朗希, 今永昇太, WBC侍ジャパン,
     羽生結弦, りくりゅう…) whose recent Shorts broke out in views and are not yet in `DA-LAM.md`.
  3. Cross-check facts & verbatim quotes in sports press (`Full-Count`, `Number Web`, `Sponichi`, `J SPORTS`, `The Answer`),
     then **rewrite completely in our own words** and build with clean sports press photographs (never cut copyrighted
     NPB/MLB/WBC broadcast footage).

- **Must — the script (single-incident rule, approved 4/12/2026)**:
  1. **NEVER jump back 10–20 years to tell biography (`1999年、18歳で…`) in sentence 2** (owner, 4/12/2026: "kể chuyện từ
     năm 1999 thế này có ổn ko" — biographical flashbacks kill Shorts retention). The entire 63 s video **stays locked onto
     ONE single match or ONE single incident from start to finish**!
  2. **Hook (≤ 56 characters, 4 rows max)**: name the star athlete + the high-tension stadium/game moment while holding back
     what they did or said next.
  3. **Straight-line 4-beat flow**: (1) high-tension game/stadium moment → (2) immediate context of *that* match in 1–2
     sentences → (3) the play or act on the field → (4) **1–2 verbatim spoken lines in `「」`** (from the athlete, manager
     or rival) that command respect from fans and media.
  4. **Read fast**: `"pace": {"speed": 1.3, "line_pause": 0.05, "scene_pause": 0.15}`, measured at **`63–64 s`**
     (`tools/readings.py`, rendered `61–65 s`).

- **Must — pictures & pacing**:
  1. **Every picture matches the exact meaning and emotion of the spoken line**: tense crowd/at-bat photos for boos or
     pressure; full-swing/celebration photos for the decisive play; warm smiling interview/dugout photos for the post-game
     quote; switch immediately to the manager/teammate/rival when named.
  2. **Clean sports photographs only**: no TV broadcast screenshots carrying scorebugs, tickers or channel logos. Hook ≤
     **5 s**; body **3–4.5 s each** (16–22 pictures per 64 s; ≥ 2 pictures if scene > 6 s).
  3. **Look, seal, voice, music**: `"full"` or `"band"` (with `masthead` ≤ 9 chars for wide stadium photos); seal
     **`球界秘話`** (baseball) or **`伝説の瞬間`** (other sports/Olympics); voice `青山龍星` (`"voice": 2.4`); **gentle piano
     (`0.7`)** so its sound differs from channel 3's flute.

- **Approved model script (4/12/2026 — Ohtani Shōhei silencing 40,000 booing Blue Jays fans & praising their passion; 12
  sentences, 661 kana, 63.3 s at 1.3; sources: Full-Count & J SPORTS 2024/04/27)**:
  敵地の4万人から激しいブーイングを浴びた大谷翔平が、直後に見せた振る舞いにアメリカ中が静まり返りました。移籍騒動のさなかにトロ
  ント行きの誤報が出たことで、ブルージェイズのファンは大谷の加入をすっかり信じ込んでいました。そのためドジャースの一員として初
  めて敵地に立った瞬間、裏切られたと感じた客席から、地鳴りのようなブーイングが降り注ぎます。しかし第1打席に入った大谷は、表情
  ひとつ変えません。内角へ食い込む変化球を完璧に振り抜くと、打球はそのままライトスタンドへ突き刺さる先制ホームランになったの
  です。騒然としていた球場が一瞬で静まり返り、ベンチへ戻った大谷は、わざとブーイングする仲間たちと無邪気に笑い合いました。ロ
  バーツ監督も、「彼はブーイングを聞いた。そして打席に立てば、ただ打つだけだ」と舌を巻きます。さらに現地メディアを心から驚かせ
  たのは、試合後のインタビューでした。記者から容赦ないブーイングについて聞かれると、大谷は穏やかな笑顔でこう答えたのです。
  「自分のチームが好きだからこそ、相手の選手にブーイングをするんだと思います」。「その熱量に、野球が好きなんだというリスペクト
  を逆に感じましたし、ファンが楽しいのが一番です」。自分を叩いた4万人さえ称えてみせた器の大きさに、翌日の地元メディアやファンか
  らも最大級の賛辞が送られました。
- Its issues: `python tools/video_issue.py 10 …` (title `[10. Bóng chày và thể thao Nhật] …`); its table "Kênh 10 — Bóng chày và thể thao Nhật"
  in `DA-LAM.md`.

### Lòng tốt của người Nhật: everyday Japanese kindness through foreign eyes (`omotenashi`) — CHANNEL 11
**Rebuilt 5/12/2026 (owner: "1 và 2" → "ok chốt")**: channel 11 adopts the active, fast-moving formula of
**`知られざる日本の輝き`** (`UC3epIVVRArb_m-65JYHXJag` — 109K subscribers, hitting **`100K` in 1 day on 3/12/2026**, `170K`,
`92K`, `91K` in the past week, peak `1.24M`), telling **one real, quiet everyday scene of ordinary Japanese people** that
deeply moved a foreign visitor or resident.

- **Must — topic & zero-overlap boundary**:
  1. **Ordinary Japanese citizens only** — bus drivers, train/airport staff, shopkeepers, police officers at neighborhood
     `交番`, schoolchildren, fellow commuters — witnessed by a foreign visitor or foreign parent living in Japan. **Never**
     imperial family members (channels 1, 7, 13) and **never** celebrities or pro athletes (channels 3, 4, 10).
  2. **2–4 week YouTube radar**: scan recent breakout Shorts on `知られざる日本の輝き` (`UC3epIVVRArb_m-65JYHXJag`),
     `海外バズり紹介` and active `海外の反応 日本 感動` Shorts channels; rewrite 100% in our own storytelling words (never copy
     rival scripts and never rip watermarked/copyrighted TikTok videos).

- **Must — the script (`63–64 s` at `1.25`, warm `です・ます` narration)**:
  1. **Hook (≤ 56 characters)**: open immediately with **the foreigner's astonished spoken exclamation inside `「…」`** +
     the ordinary Japanese setting (`「これが本当の先進国なんだよ」。日本の路線バスでイタリア人男性が目撃した光景に、世界が感動し
     ました。`).
  2. **Single-scene 3-beat body (never generic praise)**:
     - **Beat 1**: the concrete helpful act (e.g., the bus driver stepping out to lay a wheelchair ramp for 3 minutes).
     - **Beat 2 *(the emotional core)***: the quiet, unforced reaction of **everyone around them** (not one passenger sighing
       or glancing impatiently at their watch).
     - **Beat 3**: **1–2 reflective lines in `「…」`** from the visitor comparing it to home → warm closing image.
  3. **Pacing**: `"pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}`, measured with `tools/readings.py` at
     **`63–64 s`** (rendered `61–65 s`).

- **Must — editing & candid street AI visuals (`"style": "omotenashi"` in `news/render.py`)**:
  1. **100% full-bleed natural-daylight frame (`"style": "omotenashi"`)**:
     - Hook (`0–4 s`): automatically highlights the `「…」` exclamation and `"keywords"` in **vivid red** over bold white
       Gothic text with heavy black stroke.
     - Body captions: centered `74px` bold white Gothic with heavy black stroke and `"keywords"` in **yellow**.
  2. **16–18 vertical `9:16` photorealistic candid Japan street AI photographs — generated directly after script approval
     (skip futile web searches and never rip foreign TikTok clips)**: generate a coherent set of **16–18 vertical `9:16`
     natural-daylight 35mm documentary-style Japanese street stills** matching every spoken sentence (`3.5–4 s` per image,
     slow `push-in` / `pan`, consistent faces & uniforms across the story). Always include `※ 一部の画像はAIで生成したイメージです`
     in the caption (common rule 14).
  3. **Voice, music, fx**: voice `青山龍星` (`"voice": 2.4`); warm gentle piano (`0.7`); `"fx": {"motion": true, "text": true,
     "enhance": true}`.

- **Approved model script (5/12/2026 — An Italian visitor moved to silence by 3 ordinary minutes on a Japanese city bus; 13
  lines, 647 kana, 63.3 s at 1.25)**:
  「これが本当の先進国なんだよ」。日本の路線バスでイタリア人男性が目撃した光景に、世界が感動しました。日本の街中にあるごく普通
  のバス停に、一台の路線バスが止まったときのことです。車椅子の乗客が乗り込もうとすると、運転手は迷わず席を立ち、外へ駆け寄り
  ました。運転手は慣れた手つきでスロープを歩道に渡し、付き添いの人と一緒にゆっくり車内へ案内します。座席のベルトをしっかり固
  定し終えるまで、バスが止まったままおよそ3分の時間が流れました。しかし撮影していた男性が本当に息をのんだのは、運転手の丁寧さ
  以上に、周りの乗客たちの姿でした。バスが止まっている間、車内の誰一人として不満そうにため息をつく人がいません。イライラして
  腕時計やスマホを気にする素振りさえ見せず、全員が当たり前のように静かに待っていたのです。特別な予約が必要な福祉車両ではなく、
  誰もが毎日乗る普通のバスでの出来事でした。イタリアから訪れた男性は、胸を打たれた様子で動画にこう言葉を添えました。「社会の
  成熟や本当の豊かさは、こうした何気ない数分間にこそ現れる」。「自分の母国で、これほど自然で穏やかな光景を見たことがあっただ
  ろうか」。名もなき運転手と乗客たちの静かな思いやりが、海を越えて多くの人の胸を打ちました。
- Its issues: `python tools/video_issue.py 11 …` (title `[11. Lòng tốt của người Nhật] …`); its table "Kênh 11 — Lòng tốt của người Nhật"
  in `DA-LAM.md`.

### Gia đình Thiên hoàng Reiwa: Reiwa imperial household — `神対応` & warm family moments (`令和の皇室`) — CHANNEL 13
**Approved 4/12/2026 (owner: "ổn, chốt 3 kênh này cho chủ đề này")**: replaces the narrow "those who left the family"
draft. Channel 13 covers **the biggest Imperial Shorts subgenre on Japanese YouTube (1M–12.39M views)**:
1. **`神対応` (poised, heartwarming handling of unexpected moments)** by **Emperor Naruhito, Empress Masako and Princess
   Aiko** at duties, diplomacy or on the street (the imperial motorcade pulling over for an ambulance, Aiko easing a
   flustered guide or police officer, Masako speaking directly in French/English to a nervous guest or child, standing in
   pouring rain…).
2. **`家族の絆` (warm family & human gestures)** of the Reiwa family and close supportive relatives (Kuroda Sayako,
   Princesses Hanako and Hisako; thanking drivers, guards, disaster volunteers).
*(Palace conflicts/Akishino contrasts belong to channel 7; pre-Reiwa Shōwa/Heisei history belongs to channel 1.)*

- **Material & source videos (owner sends long videos for cutting)**:
  - Narrative `神対応` long channels (7–25 min): `日本の雑学` (`@nihon_zatsugaku`), `皇室の華 〜讃美の物語〜` (`@kousitunohana`),
    `令和の光` (`@japan3693`), `日本一新` (`@日本一新`), `皇室CHRONICLES`, `五葉つつじ物語` (`@tutuji-r4s`).
  - Clean 1080p/4K field-footage channels (`現地映像 / ノーカット`, best for cutting clean `<= 5s` moving clips):
    `boardnews / official` (`@boardnewsjp`), `テレ東BIZ` (`【皇室ちょっといい話】`), `日テレNEWS` (`【たっぷり愛子さま映像】`),
    `ANNnewsCH`. (If no video is sent, stories may also be built from verified press reports + high-res press photos.)

- **Must — the script (4-beat `神対応` structure, approved 4/12/2026)**:
  1. **Hook (≤ 56 characters, 4 rows max)**: open right at **the instant the unexpected incident happens** (「天皇ご夫妻の
     車列の真後ろから救急車が迫った瞬間、先導のパトカーが予想外の動きを見せました。」). Never open with generic praise
     (「愛子さまはとても優しい方です…」).
  2. **The normal protocol / tension in sentences 2–3**: 1–2 sentences showing why security or diplomatic protocol made
     the moment tense or unusual.
  3. **The `神対応` act in crisp visual detail + one deeper backstory layer**: show the exact gesture or spoken line, then
     connect it to a standing wish, quiet preparation or principle of the family so the 64 s story has emotional weight
     beyond a 15 s news clip.
  4. **End on the real reaction at the scene** (the paramedic bowing from the ambulance window, the relieved staffer's
     smile, the guests' applause) — never generic narrator praise.
  5. **11–15 sentences, `pace`: `1.25 / 0.05 / 0.15`, measured at `63–64 s`** (`tools/readings.py`, rendered `61–65 s`).

- **Must — pictures, source-video cuts & pacing**:
  1. **Crisp modern visuals, no picture held too long**: hook ≤ **5 s** (2 visuals if scene 1 > 5 s); body visuals
     **3–4.5 s each** (16–22 visuals per 64 s; ≥ 2 visuals for any scene > 6 s, 3–4 visuals if > 10 s).
  2. **Source-video cuts ≤ 5 s each, never two adjacent cuts back-to-back**: crop away any burnt-in captions/banners;
     never place two consecutive 5 s cuts from adjacent timestamps of the source video (break them up with high-res press
     photos `wiki:` / `web:` / `page:` or jump timestamps; reusing one cut in a later scene is allowed).
  3. **Look, seal, voice, music**: `"full"` first (modern tall sharp photos/clips), alternating with `"magazine"` and
     `"album"`; seal **`令和の皇室`** (or `皇室の絆`); voice `青山龍星` (`"voice": 2.4`); owner's flute (`0.7`).
  4. **The issue**: `python tools/video_issue.py 13 …` (`[13. Gia đình Thiên hoàng Reiwa] …`); table `Kênh 13 — Gia đình Thiên hoàng Reiwa` in `DA-LAM.md`.

- **Approved model script of 4/12/2026** (the Emperor and Empress's motorcade pulling over completely for an emergency
  vehicle — 4.58M + 1.68M views on YouTube; 11 sentences, 657 kana, 63.8 s at 1.25):
  天皇ご夫妻の車列の真後ろから救急車が迫った瞬間、先導のパトカーが予想外の動きを見せました。2023年、地方公務へ向かわれてい
  た両陛下の車列が、混雑する片側二車線の道路を走っていたときのことです。本来、天皇皇后両陛下の車列は最高レベルの警備で守ら
  れ、一般の車が追い越すことは許されません。ところが後方からサイレンが響いた途端、先導の警察車両がハザードを点滅させ、左の
  車線へすっと寄りました。それに続いて、菊の紋章をつけた両陛下の御料車までもが左端へ寄り、完全に停車して道を空けたのです。
  その姿を見た前方の車も次々と端へ寄り、渋滞していた道路にまっすぐな一本の道が開かれました。実はこの対応には、両陛下が日頃
  から警察に伝え続けてこられた、強いご意向がありました。「わたしたちの移動よりも、国民の命と暮らしを何より優先してほしい」。
  被災地へ向かう際にも優先通行を控えさせ、一般の車と同じように信号で止まられることも少なくありません。空けられた車線を、救
  急車両は迷うことなく一気に駆け抜けていきました。通り過ぎる助手席から隊員が深く頭を下げたとき、止まった御料車の窓の奥では、
  両陛下がその背中を静かに見送られていました。

### Người hùng giữa lằn sinh tử: true life-or-death decisions & unsung heroes (`mochi`) — CHANNEL 14
**Rebuilt 5/12/2026 (owner: "1 và 2" → "ok chốt")**: channel 14 adopts the gripping real-incident + pure-white `1:1`
illustration formula of **`もちもちラボ`** (`UC8rKqrCRIn71ZuzvvZFd1og` — 12.2K subscribers with zero flops: **`190K`** Mayor
Wamura's 15.5 m Fudai floodgate, **`93K`** turning back 400 m below Everest's summit to save a stranger, **`46K`** Police
Chief Ōkawa Tsukekichi protecting 300 lives in the Great Kantō Earthquake).

- **Must — topic & zero-overlap boundary**:
  1. **One real person in Japan or the world who faced a life-or-death crisis or stood firm against fierce public criticism
     to save human lives** — mountain/sea/air/mine rescues, disaster mayors/engineers/police chiefs/doctors/captains
     (`300–500+` documented stories worldwide). Never royals, entertainment stars, Sengoku warlords (channel 5) or pure
     material/geological trivia without a human decision (channel 8).
  2. **Source radar & fact check**: scan `もちもちラボ` (`UC8rKqrCRIn71ZuzvvZFd1og`) and documented rescue/disaster archives
     in Japanese & international press; verify exact names, dates, heights/distances and survival counts in at least two
     sources, rewriting completely in our own words.

- **Must — the script (`63–64 s` at `1.25`, taut `です・ます` storytelling)**:
  1. **Permanent `masthead` (2 short rows at top) + Hook (≤ 56 characters)**: set a punchy 2-row `"masthead"` (`「高すぎる」
     と笑われた壁が\nあの日、村を救った`), and open Line 1 directly on the harsh criticism or agonizing sacrifice the person
     faced (`「税金の無駄だ」と激しく批判されながら、高さ15メートルの壁を造り抜いた村長がいました。`).
  2. **4-beat dramatic arc**: (1) the past tragedy or lethal danger → (2) public opposition or the lifelong dream on the line
     → (3) **one resolute real quote in `「…」`** locking in the choice → (4) the day disaster strikes & the exact number of
     lives saved, ending on a concrete image that endures today (villagers laying flowers at the mayor's grave).
  3. **Pacing**: `"pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}`, measured with `tools/readings.py` at
     **`63–64 s`** (rendered `61–65 s`).

- **Must — editing & white-page `1:1` silhouette-comic visuals (`"style": "mochi"` in `news/render.py`)**:
  1. **Pure white page (`"style": "mochi"`, `#ffffff`) — visually distinct from all 13 other channels**:
     - Top: fixed 2-row bold `#111111` black Gothic `"masthead"` directly on the white page.
     - Center: **`920×920` rounded-corner (`32px`) `1:1` square window** with smooth `push-in` / `pan` motion.
     - Bottom (`y ≈ 1545`): crisp 2-row bold `#111111` black Gothic captions with `"keywords"` and numbers in **vivid red**.
  2. **15–18 square `1:1` clean graphic-novel / silhouette-character AI illustrations — generated directly after script
     approval (skip futile web searches)**: generate a coherent set of **15–18 square `1:1` crisp black-ink-outlined color
     illustrations with expressive dark silhouette figures against detailed dramatic environments** (the towering black
     tsunami wave halted by the 15.5 m concrete gate, a headlamp beam cutting across Everest's dark snow ridge at 8,450 m;
     `3.5–4 s` per illustration). Always include `※ イラストはAIで生成したイメージです` in the caption (common rule 14).
  3. **Voice, music, fx**: voice `青山龍星` (`"voice": 2.4`); somber piano (`music:Chopin Nocturne piano` or `Satie
     Gnossienne piano` at `0.7`); `"fx": {"motion": true, "text": true, "enhance": true}`.

- **Approved model script (5/12/2026 — Fudai Village Mayor Wamura Kōtoku's ridiculed 15.5 m floodgate saving all 3,000
  villagers on 11/3/2011; 10 lines, 641 kana, 63.3 s at 1.25; sources: 岩手県普代村公式記録『普代水門・太田名部防潮堤』)**:
  「税金の無駄だ」と激しく批判されながら、高さ15メートルの壁を造り抜いた村長がいました。岩手県の海辺にある小さな普代村は、明
  治と昭和の二度の大津波で、439人もの命を失った村です。若き日に泥の中の遺体を見つめた和村幸得は、村長になると巨大な防潮堤と水
  門の建設を訴えました。しかし計画された高さは15.5メートル、費用は35億円を超えます。県の計画でも10メートルまでとされ、周囲か
  らは「高すぎる」「お金の無駄遣いだ」と強い反対の声が上がりました。それでも10期40年も村長を務めた和村は、「明治に15メートル
  の波が来たなら、また必ず来る」と一歩も譲りません。「人が反対しても、命を守る仕事は最後までやり抜け」と言い残し、村長は2007
  年にこの世を去りました。それから4年後の2011年3月11日、20メートルに迫る黒い大津波が三陸の海から押し寄せました。周りの町が次々
  と波に飲まれるなか、巨大な水門が濁流を食い止め、壁の内側にいた村民3000人のうち亡くなった人は一人もいませんでした。小学校も
  家々もそのまま残った村で、救われた人々は亡き村長の墓前に花を供え、いまも深く頭を下げ続けています。
- Its issues: `python tools/video_issue.py 14 …` (title `[14. Người hùng giữa lằn sinh tử] …`); its table "Kênh 14 — Người hùng giữa lằn sinh tử" in
  `DA-LAM.md`.

### The stopped kinds (4/12/2026)
Their rules were taken out of this file on 4/12/2026 (owner: "các kênh cũ k hiệu quả thì xoá đi"): everyday life in
Edo (was channel 6), business people and empires (was channel 7, dropped 3/12), Japan's mysteries with AI pictures (was
8), the goods rankings (was 9), crimes (was 13), ghost stories and psychology (was 14), and the kinds that were never
a channel (hidden rules, places, films, the economy explainer). Their videos stay in `DA-LAM.md` (so that no story is
told twice) and their stories in `stories/`; their frames stay in the engine (`nazo`, `jiken`, `kami`, `goods`,
`slide`, `square`). Their rules, models and lessons are in the version of this file before that day: `git show
9bc918d:CLAUDE.md`. None of them is made unless the owner brings it back.

## Frame and voice by content (owner, 25/11/2026) — for every channel of this repo
Asked whether one frame for every video makes TikTok see "mass-produced content", the owner decided: "M tự đổi
luân phiên, xem nội dung hợp với khung nào thì làm với khung đó, voice thì có thể tùy biến nam nữ ở voicevox, hợp là
đc". (What was explained to the owner: the frame alone is not the main risk; a slideshow of still pictures with a
machine voice and press photos, barely changed, is what gets flagged as unoriginal; TikTok publishes no exact rule.)
- **The frame fits the story: no channel has a fixed frame** (common rule 21, owner 26/11/2026). It is chosen
  for each video by its pictures and its story; when two frames fit as well, take the one the channel's last
  video did not use, so that a channel does not look mass-produced. The five frames to choose from (owner, 25/11/2026: "M có thể tự làm vài khung nữa, t nghĩ
  khoảng 5 khung đổi liên thiên là ổn"; `"album"` and `"magazine"` made that day): `"story"` (old newspaper: Showa
  and old photographs, a story told in the past), `"full"` (the picture fills the screen: tall, sharp modern photos,
  a person's face), `"band"` (blurred picture behind a wide band: landscape press photos and TV stills, history),
  `"album"` (a family photo album: the picture as a print in a white mat on cream paper, the era written under it —
  love, couple, mother-and-child, a life looked back on), `"magazine"` (a clean white weekly-magazine page: the
  picture across the top, a red rule, a bold black headline — today's news, a statement, a controversy, a press
  conference). `"paper"` and `"history"` stay for their own uses. In `album` and `magazine` no text lies on the
  picture (the quote stands under it, like `band`), and no credits are printed (they are in `credits.txt`). The same story may not suit `full` if its pictures are small or wide: then `band` or
  `story`. Say in the issue which frame and why (one line).
- **One voice for every channel: 青山龍星, held by the machine since 27/11/2026** (owner, 26/11/2026: "quay hết về
  giọng nam cũ của kênh hoàng gia"; 27/11/2026: "Ép tất cả các kênh quay về giọng nhật cũ, k đổi lung tung nữa";
  common rule 21). A new story carries no `"speaker"` key; one that does still comes out in 青山龍星. What came before, so
  that nobody goes back to it: on 25/11/2026 the owner allowed the voice to change with the story ("voice thì có
  thể tùy biến nam nữ ở voicevox, hợp là đc") and chose もち子さん for the imperial-family and star videos from a
  sampler of 13 voices; on 26/11/2026, after two videos in it: "Giọng đ hay, quay về giọng cũ đi". 冥鳴ひまり and
  No.7 読み聞かせ were turned down too ("ko hay"), and the history videos tried 剣崎雌雄 (at speed 1.15: "đọc nhanh
  hơi bị cướp chữ, nghe nhiều chữ dính vào nhau") and 玄野武宏. None of these is used any more.
- **No other voice, not even in a trial** (owner, 27/11/2026: "k đổi lung tung nữa"): the voice step does not read
  `"speaker"` (of the story or of a scene; the stories of the voices tried on 25–26/11/2026 keep the key, which is
  not read: a story file changed is rendered again, so they were not edited), and no voice sampler or mp3 of voices
  is made any more. The render credits the voice as `VOICEVOX:青山龍星` on screen and in `credits.txt` (VOICEVOX
  asks for that credit; keep it in the video description). Another voice needs the owner to lift this rule first.
- The speed and the music of each kind: "The rules of each kind of video" above.

## The picture rules of the edit (owner, 19/11/2026: "hook 5s đầu phải là ảnh đẹp, rồi ảnh k bị mất mặt") — approved one by one
Each rule is a question a look at the picture answers with yes or no. A picture that fails one is not used as it
is: frame it again, pick another, or search again.

**The first picture (the hook, about the first 5 seconds)** — owner, 21/11/2026: "quá dài rồi, chỉ nên để 3 dòng
thôi, ảnh hook đầu không quá 5s"; changed on 25/11/2026, after the three videos of the channel with over 100k views
turned out to have hooks of 44–48 characters on 4 rows: "Cho phép kể hết ý chứ k ép xuống 3 dòng". The hook line
printed big (`"quote": true`) tells the whole idea: **at most 4 rows, so at most 56 characters**; a still longer
first sentence is split in two lines of the story, the first part the quote, the rest a normal line (the words stay
the same, also for a script the owner says to keep unchanged); and **the first picture
stays at most 5 seconds** (with `fx` the engine cuts to the scene's next picture after 5 s, so a first scene read
longer than that needs a second picture). `python -m news.custom` prints a `warning:` for both: settle it.
1. It is the best picture of the whole video: sharp, bright, not blurred, not grainy.
2. It shows the face of the main person clearly, or a place or a thing the Japanese audience recognises at once.
3. It matches the hook line: the right person, the story being told.
4. It is a photograph: not a newspaper page, a document, a collage with text or a picture with a logo.
5. The face is in the upper half of the frame, clear of the hook line printed on the foot of the picture.

**Faces (every scene)**
6. The whole face, forehead to chin, stays inside the frame for as long as the picture is shown, while it zooms or
   pans too.
7. The text on the picture (the headline of the scene, a quote, the captions) does not lie over a face.
8. In a picture of several people, the one being spoken of is the clearest; if not, frame that person or change
   the picture.
9. A scene about one person does not use a picture in which that person's face is very small.

**Every picture**
10. When no picture passes, search again (`web:`, `page:`, the owner's video); if there is still none, tell the
    owner which scene lacks one. A poor picture is never taken just to be done.

The owner turned down two more that were proposed, so they are **not** rules: "a picture is used only once in a
video, and two near-identical pictures are not put side by side", and "the last picture must be a fine one too".
A picture may be used again where it fits.

**What the machine watches** (the preview `python -m news --story … --stills …` prints a `warning:` for each; settle
every one before the render): the first picture under 900 px on one side (under 640 px when `"fx": enhance`
enlarges it), looking soft (its sharpness under 12), or shown whole / marked flat (rules 1 and 4). **The picture
search says how crisp every found picture is** (26/11/2026): `"sharp"` in `index.json` and `s27` on the contact
sheet, about 5 (soft, blurred) to 60 and more (crisp, full of detail), under 12 soft; it counts edges, so a plain
studio portrait scores lower than a crowd: a hint to open the picture in full size, not a verdict. Then a face cut by the frame or leaving it during the move, with the `"focus"` that keeps it when there is one
(rule 6); a face under the headline or the hook line, or in the lower half of the first picture (rules 5 and 7).
The faces are found by `news/faces.py` (YuNet of OpenCV Zoo, the model is `news/face_yunet.onnx`); it needs
`pip install opencv-python-headless numpy`, and without it the preview says `note: faces not checked`: then look
at every face yourself. The machine does not see rules 2, 3, 8 and 9: those are for your eyes, at the review.

## The frames and tools of the new kinds of content (owner, 20–26/11/2026)
What each kind makes and must keep is in "The rules of each kind of video" above; this section describes the
frames, the narrator, the clips and the tools they use.
The owner makes more channels with this engine, in this repo (owner, 20/11/2026: "dựng trong repo này luôn"; the
code went to `main` on 21/11/2026: "cho lên nhánh chính luôn đi"). They differ from the imperial-family and star
videos by their frame and by the name in the seal:
- `"style": "history"`: a dark ink page; the picture (1080×1480, from the top of the frame) melts into the page at
  its foot, the `kicker` stands in a vermilion seal written downwards (keep it to 4–7 characters), the scene's
  `era` in gold at the top right, the headline on the melting foot, ivory captions on the dark page. The video
  comes out of black and goes back into it. The owner approved the look on the first trial (`otani-yoshitsugu`).
- `"style": "full"` (owner, 21/11/2026: "để ảnh full màn hình… không cần khoảng tối… để chữ ở giữa màn hình…
  đến ảnh rồi chữ chạy theo", approved on a 9-second trial; first video `uchida-yuki`): the picture fills the whole
  frame, nothing dark laid over it; the scene's `era` (else the `kicker`) in a red tag at the top left; the headline
  and a quote in white with a dark outline in the middle of the frame, a little under its centre, coming in row by
  row after the picture; the captions in pale gold under them, appearing only as the voice reads them. A quote that
  opens a scene stays there as the scene's headline while its next lines are spoken (a list video: the quote
  `"1. …"` opens each scene). Pick tall pictures at least about 1200 px high (a wide or small one is enlarged a
  lot and looks soft); every face stays above three fifths of the frame (the preview warns). No credits are printed
  on the picture (owner, 24/11/2026, of the small lines at the foot: "m ghi những cái gì ở góc cuối màn hình vậy"):
  the source, the voice (VOICEVOX:青山龍星), the music and the pictures are all in `credits.txt`, which the owner
  pastes in the video's description; say so when giving the links.
- `"style": "slide"` (owner, 27/11/2026, from a short he showed, "hợp làm kiểu video có số liệu nhiều"; trial
  `2026-11-27-nagashino`, issue #98, then "chốt 3 khung cho 3 loại nội dung"): the scene's picture blurred and dark
  behind; a light card (y 620–1510) with the `kicker` and a red rule at its head, the `era` on the right; on the right
  of the card the picture in a dark window with three dots (594×400); on the left the headline (first row black,
  the next red) and the scene's `"points"` — a list of 1–3 short strings (16 characters at most), numbered boxes
  01/02/03 that come in one after the other through the scene (`"points": ["織田・徳川 38,000", "武田 15,000"]`);
  the captions on a black pill at the foot of the card; above the card the `masthead` big in yellow (the hook in its
  place while it is read, smaller); a line of words running under the card. The foot of the screen stays empty for
  TikTok's own buttons and text. No text lies on the picture.
- `"style": "kami"` and `"style": "nazo"` (30/11/2026; their kinds stopped on 4/12/2026): the frames of the goods
  rankings and of Japan's mysteries, drawn after the shorts the owner sent; `tools/encode_test.py` encodes both.
- `"style": "jidai"` — **the frame of every history video since 30/11/2026** (block 3, "Must — the frame and the
  pictures"; trial `2026-11-30-thu-jidai-takamatsu`, issue #112, owner: "ổn"): the title bar, the picture across the
  whole width, the headline and the hook on its darkened foot, big captions on the black under it. `tools/encode_test.py`
  encodes it with the other frames.
- `"style": "band"` — **the frame the history videos started from on 24/11/2026** (until 30/11/2026) (where to start, not a must,
  since 26/11/2026: common rule 21; owner, showing a short he liked:
  "lịch sử dựng dạng này đẹp hơn, vì mình toàn tìm đc ảnh ngang"; approved on a 30-second trial: "Dựng đi"): the
  scene's own picture, blurred and dark, fills the frame; at the top the `kicker` small between two gold rules and
  the story's `"masthead"` (a big title of at most 9 characters, e.g. `本能寺の変`) with a small red diamond under it;
  the scene's `era` in gold on the right above the picture; the picture in a wide band across the middle (1080×780,
  between two thin gold lines) — landscape pictures and drama stills fit it whole, a portrait or a scroll is shown
  `"fit": "contain"`; the headline in white and the pale gold captions under the band; the hook quote big and white
  under the band. No text lies on the picture, so a face is never under text; the rule left is that the face stays
  inside the band during the move. First video: `nobunaga-honnoji` (version 3).
- **The narrator ("host")** (owner, 26/11/2026, from a short he liked: "kiểu có 1 con nhân vật ở dưới, còn hình chạy
  ở trên"; trial approved: "Ổn"): a story in the `band` frame may carry `"host": {"name": "samurai", "poses": [one
  per scene]}`. The picture band moves up and becomes 16:9 (1080×608 from y 410), the headline and captions sit under
  it, and the narrator stands at the foot (640 px high, waist up): the scene's gesture for its first 2.2 s, then the
  calm pose with the mouth opening and closing while the voice speaks, a light sway. Poses: `neutral`, `talk` (the
  same with the mouth open), `point`, `cross`, `present`, `surprised`. The character was drawn by ChatGPT for the
  owner (an adult samurai in red and black armour, crescent helmet); `tools/host_cut.py` cut the six poses out of
  the green sheets into `stories/media/host/samurai/`. A new narrator: draw the same six poses on pure green, waist
  up, then `python tools/host_cut.py <name> <sheet>:<pose>,… …`. First video: `2026-11-26-hideyoshi`.
- **Every picture moves** (owner, 24/11/2026: "nhớ phải luôn cho ảnh chuyển động"): no `hold`; a tall picture in the
  band gets `push-in` with its `focus` on the face (a `rise` starts at its foot, with the face out of the band).
  Vary the cuts between scenes (`slide`, `zoom`, `flash`, `dip`, `hard`; owner: "có thể thêm hiệu ứng chuyển cảnh").
- **Clips** (owner: "có thể dùng video (đoạn ngắn)"): a search `video:<words>` finds videos on Wikimedia Commons
  with a free licence (or `video:<address of one video file>`), keeps up to 3 of them as `<k>-<n>.mp4` (30 s at
  most, no sound) and lays six moments of each on `sheet_<k>.jpg` with their time. A picture entry picks one like
  a picture, with `"start"` (seconds into the kept clip) and `"seconds"` (how long, 6 by default):
  `{"pick": "34-1", "start": 0.5, "seconds": 4, "tone": "sepia"}`. The clip plays at its own speed (slowed when
  shorter than its place) and closes in a little; `focus` says which part of it fills the frame. Commons has few
  clips that fit a story (tried on five stories: one or two each); the owner's own videos are the better source.
- `"cut": "flash"`: a burst of pale light on the cut (a blow, a betrayal, the turn of the story).
- `"voice": 2.4` (owner, 21/11/2026: "tăng voice to thêm 70%" → 1.7; 24/11/2026: "tăng voice to hơn 40%" → 2.4):
  how loud the finished sound is, 1 = the usual -16 LUFS (1.7 ≈ -12 LUFS, 2.4 ≈ -9 LUFS with a quicker limiter).
  The music does not come up with it. **Every new video of every kind carries `"voice": 2.4`** (owner, 26/11/2026: "có, tăng tiếng của
  mọi video"; until then the imperial-family and star videos were at 1).
- **Music**: the gentle piano or the owner's flute, by the kind ("The rules of each kind of video").
- **Nothing is built before the owner approves the script** (owner, 21/11/2026, angry that the picture search
  of `shingen-furinkazan` was started right after a rewrite was shown: "đã chốt kịch bản đâu mà dựng"). When the
  script is rewritten or its length changed, show it in the chat and wait for a clear yes (「ok」「dựng đi」「chốt」);
  no issue, no story file, no push and no search before that. An instruction about the script ("cuốn hơn",
  "61s thôi") is a request for a new draft, not a go-ahead.
- **The picture library** (owner, 22/11/2026: "Các lần tìm t thấy đc rất nhiều ảnh luôn, tại sao k lưu những ảnh
  đẹp nhất lại, lần sau chỉ cần quét trong kho là có sẵn"): every picture that passed the review of a video is kept
  in `stories/media/library/<subject>/` (one folder for a person, a couple, a family, a place or an event:
  `masako`, `naruhito`, `naruhito-masako`, `imperial-family`, `aiko`, `kumamoto-2026` …), with `<name>.credit.txt`
  and a line in the folder's `README.md` saying in Vietnamese what it shows; `stories/media/library/README.md`
  lists the subjects. **Before writing the searches of a new video**, run `python tools/library.py list` and
  `python tools/library.py sheet <subject>` for the people, places and events of the story, look at the sheets, and
  add a search `file:stories/media/library/<subject>/<name>.jpg` for every picture that fits (it is credited to its
  first source); search the web only for what the library lacks or to find better. **After the review passes**,
  keep the picks: `python tools/library.py add <find folder> <pick>=<subject>/<name>#<what it shows> …` (the same
  picture is never kept twice; names in lower-case ASCII, a year first when it carries the moment), and push them
  with the story.
- **The `renders` branch is heavy** (26/11/2026): its first `git fetch --depth 1` in a fresh session downloads about
  10 GB and takes about 10 minutes; start it in the background as soon as a story is pushed, and never run two
  fetches at once (the second fails on `shallow.lock`). A find stage with 22 `web:` searches took 13 minutes.
- **Hearing a video without captions** (26/11/2026): the cloud session can take down speech after all.
  `pip install sherpa-onnx numpy`, then `python tools/listen.py <video> [ja|vi|en] [window] [step]` (Whisper
  large-v3-turbo, fetched from a GitHub release, 560 MB; Hugging Face is refused by the network, GitHub is not).
  Over loud music a window can come back as a made-up line: run it twice (windows 20/15 and 13/9) and join.
- Before a render, check every pick against the title and page of its source in `index.json`, not only by eye: on
  the first videos a portrait found by `wiki:` was another man of the same battle, a print was another scene, and a
  web portrait came from the page of the shogun before (`tools/review_picks.py` prints the source beside each).

The owner is Vietnamese and not technical: answer in short, simple Vietnamese, no jargon. They write "tao" (I) and
"mày" (you); answer the same way, "tao" for yourself and "mày" for them. Their standing decisions
are in `maihaianh2911-bit/japan-video-factory` → `docs/HANDOVER.md` (AI pictures allowed since 29/11/2026, common rule 14; Claude looks at every
picture, quality is not traded for usage; a script the owner sends was translated faithfully and never cut or
rewritten until 19/11/2026: it may now be improved, common rule 7).

This repo makes vertical Japanese news shorts (1080×1920): news frame, VOICEVOX voice 青山龍星, captions timed to
the voice. The daily schedule is off (owner, 12/11/2026). Since 13/11/2026 it works like the owner's other channels:
one issue = one video (since 30/11/2026 opened by you in a chat with `tools/video_issue.py`, its title the exact
channel name: "The 14 channels after 30/11/2026"; `[Tin Nhật] …` before). The machine
steps run in `.github/workflows/news-video.yml` (results on the `renders` branch); Claude's steps at each label are
in `AGENT_JNEWS.md`. Unattended, the owner's Claude task "japan-video-factory" does them when GitHub calls it
(it also checks `jnews-*` issues, see `maihaianh2911-bit/japan-video-factory` → `AGENT_NIGHTLY.md`), or this
repo's own task when each repo has its own Claude seat (its prompt: "Làm theo AGENT_JNEWS.md của repo
maihaianh2911-bit/japan-news-video-factory."); either needs the secrets `CLAUDE_TASK_URL` and `CLAUDE_TASK_TOKEN` in this repo. There is no hourly run: a missed call waits for the
button "Gọi Claude ngay" (`wake.yml`) or a chat.

## When you were started by GitHub (a Claude task, nobody in the chat)
The prompt may be as short as "Làm việc đang chờ trong repo này" ("do the work waiting in this repo"), and GitHub
adds a line such as "Phiếu tin Nhật số 2: ảnh đã tìm xong, chờ chọn ảnh". Then: follow `AGENT_JNEWS.md` from §0 (its first check lists the `jnews-*` issues waiting for you). Nobody answers questions, so do not ask; comments go on the issues
(🤖, Vietnamese).

## When the owner pastes a script in a chat
1. Open the issue with `python tools/video_issue.py <channel number> "<Japanese title>" "<the idea in Vietnamese>"
   [--note "<the script as pasted, the owner's wishes>"]` (since 30/11/2026: the title starts with the exact channel
   name, "The 14 channels after 30/11/2026"; before, `[Tin Nhật] …` from the issue form).
2. The tool puts `jnews-busy` on it (keep it while you work), then do the steps of `AGENT_JNEWS.md` for that issue right away. Keep
   `jnews-busy` on while you work and wait in the chat: for an issue with a fresh `jnews-busy` (added less than
   2 hours ago) the workflow does not call the Claude task after a machine step and does not write "chưa gọi được
   Claude" on the issue. On a longer chat remove and add it again; remove it after the closing comment. While a
   machine step runs, say so in one line and wait; if the owner does not want to wait, stop right after one of
   your pushes (once the workflow has moved the step label, see "Claim" in `AGENT_JNEWS.md` §0) and remove
   `jnews-busy`: the Claude task continues from the labels when GitHub calls it after that step.
3. Give the owner the links to the video, the subtitles and `credits.txt`.

## When the owner sends an original video (every morning since 14/11/2026)
A scheduled task reminds the owner at about 8:00 (Vietnam time) to send the day's source video (someone else's
short). Its words are the content; our video retells it in our own words and frame (owner, 16/11/2026: "chỉnh
sửa nhẹ kịch bản, giữ khung nội dung nhưng làm cho hay hơn, cuốn hơn, có thể thêm bớt; đọc nhanh như video gốc;
kèm caption cho mỗi video"):
1. Read every caption burnt into the video: `ffmpeg -i <video> -vf "fps=1,crop=1080:500:0:700,scale=540:-1,
   drawtext=text='%{pts\:hms}':x=5:y=5:fontcolor=yellow:fontsize=24,tile=3x10" cap%02d.jpg` (move the crop to
   where the captions are) and look at the sheets. The narration starts at 0 s, so an opening title is spoken
   too.
2. Rewrite it in Japanese, lightly: the same story and facts in the same order of scenes, but our own sentences,
   more gripping. Open with one hook line printed big (`"quote": true`, e.g. 「夫の葬儀にさえ、参列を許されなかった
   妃がいる。」), keep the rhythm tight, end with a line that stays. You may cut repetition and add a few true,
   well-known details on the same subject (dates, ages, what became of a person); never make up an event or a
   quote of a real person and tell it as a fact (the telling may be dramatised, and a rumour is told plainly, its ※ note in the
   caption: common rules 9 and 10). Keep the quotes of the people as they are. Read it fast like the source:
   the pace of the kind (the table of "The rules of each kind of video": 1.25, 0.05, 0.15); estimate the length with `tools/readings.py` (common rule 23), not at about 6.5 kana-reading
   characters a second at speed 1.0 plus the pauses (common rules 2 and 3: 61–65 s). Tell the owner in the chat what you
   added. Example: `stories/2026-11-16-nobuko.json` and the four other stories of 16/11.
   How to write it (owner, 17/11/2026, after finding the scripts of that morning dull):
   - **The first line is the hook of common rules 12 and 12b** (one complete sentence a stranger understands:
     who, what happened, the one thing worth remembering; no length to aim at), so that the viewer
     remembers it and stays: 「離婚を申し出た雅子さまに、皇太子さまが返した答えは、『僕は、皇太子である前に、君の夫だ』。
     この話は、二人の愛の証として、長く語り継がれてきました。」, 「愛子さまは、母である皇后雅子さまと同じように、とても
     優しい方です。それがよく伝わるのが、…ある午餐会での出来事です。」 Then tell the story. The ending is free (owner,
     19/11/2026: "Tự do, miễn hay"; before: back to the opening, never a question): the line that ends this story
     best, by a new fact or turn, never by saying the opening again.
   - **A story, never an encyclopedia** (owner, 20/11/2026: "đừng viết như wikipedia… kịch bản mà không cuốn thì
     đừng viết còn hơn"). Tell it like a storyteller: a person, a moment, what they felt, what happened next, the
     turn. Every sentence pulls the viewer to the next one (tension, a question left open, a surprise). A date or a
     place only where it carries the drama (an age, a birthday, "25 years later"), a few in a whole script, never
     one per sentence; no report wording (「…でのことです」「医師の診断は…」「…と発表しました」「…と語られました」 as a
     list of events). Before showing a script, read it as a viewer scrolling past: if a sentence sounds like an
     encyclopedia entry, rewrite it; if the story itself is not gripping, say so and propose another story
     instead of sending a dull script.
   - **Every sentence says something new** (owner, 19/11/2026: "mỗi câu đều phải có ý nghĩa, không lặp đi lặp lại").
     No sentence repeats an idea already said: the body does not tell the hook again, the end does not sum up the
     hook, no filler such as 「だからこそ…わかったのでしょう」 or a line that only restates feelings. Before showing a
     script, read it sentence by sentence and cut or replace every sentence that adds no new fact or turn; if the
     script then falls under 61 s, add new true facts of the same story, never repetition.
   - **One flowing narration**: sentences linked by connectives (けれど, そんなある深夜, その言葉が本物だったことを…),
     the warm narrator's です/ます, no chopped fragments such as 「1993年。ハーバード、東大。」 or 「1993年6月、二人は結婚。」.
     **Show the owner a script the same way: one continuous text** (the Japanese in one piece, then its Vietnamese
     meaning in one piece), never cut into numbered scenes or bullet points (owner, 18/11/2026: "Kịch bản phải
     liền mạch, nói bao nhiêu lần rồi, đừng bao giờ chia đoạn ra như thế"). The scenes exist only for the pictures.
   - A story the sources do not confirm is told plainly, without hedging words; what is unconfirmed is said in
     the ※ note of the caption (common rule 10; until 24/11/2026 it was framed once in the narration).
   - Under 61 seconds: add scenes and feelings of the same story, never encyclopedic padding (number of trees,
     treaty years). Do not end every video with 「あなたはどう感じますか？」.
   - A source video too thin for a story (a few captions, no events): tell the owner before making it.
   - Owner, 17/11/2026: the love story (`masako-rikon`: a request for divorce, his answer, the proof, the two
     side by side in 2019) was the only video with views. When a source story has a love, couple or
     mother-and-child side, lead with it in the first line and build the story on it (true facts only). This is
     the rule of the imperial-family and star chats, not a common one (owner, 26/11/2026).
   - **The owner's model script** (24/11/2026, "học tập cách viết này", for the scripts Claude writes on its own
     as for the rest; it was about Takeuchi Yuko's widower): (1) the hook gives the time since the event, the
     person and the striking fact ("6 years since Takeuchi Yuko died, her husband Nakabayashi Taiki has not
     remarried"); (2) a teaser of something still going on that moves people ("what he keeps doing, as if keeping
     a promise to his wife, brings people to tears"); (3) the name again and the event in one plain line; (4) the
     decision or turn; (5) what people said on SNS, quoted in 「」 — only comments a press article reports, never
     made up; (6) a line that raises the stakes ("and his life after that refusal touched people even more"), then
     the payoff details. Short plain sentences, news-like but warm, about 65 seconds (owner, 24/11/2026: "video
     sau cũng chỉ làm 65s thôi"; `"pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}`).
   Examples: `stories/2026-11-17-masako-rikon.json`, `stories/2026-11-17-aiko-kenya.json`.
3. Then as "When the owner pastes a script" above (the issue body holds the source words, the notes say they were
   rewritten), with the frame that fits the story and the voice 青山龍星 ("Frame and voice by content", 25/11/2026; `"story"` was used for every source video from 15/11 to 24/11) and a fitting `kicker` (e.g. `皇室の物語`
   for a story about the imperial family), a `wiki:` search for every person and place of the story, then `web:`
   searches (2–3 per scene, Japanese words; with a wish ` => …` where it helps), 2 pictures for a scene over
   6 seconds of words (1 is enough under that, common rule 17).
   **The pictures and the footage of a video the owner sends may be used, its voice and music too** (owner, 16/11/2026: "lấy cái nào
   đẹp"; 19/11/2026, for every repo: "nếu repo nào đc dựng bằng cách remix video hoặc tao có gửi video, có thể
   sử dụng hình ảnh/video trong video tao gửi"). The owner's video is a picture source like the searches:
   `python tools/video_frames.py <video> <story>` lays out one frame of every shot on a numbered sheet (look at
   it), `… --keep 3,7 [--crop x,y,w,h]` saves the chosen ones as `stories/media/<story>/v-<m>m<ss>s.jpg` and
   prints the `file:` searches to append (credited 元動画). Pick clean moments: a frame with the source's caption,
   logo or watermark over the picture is cropped clean (`--crop` also cuts an inset picture out of its blurred
   background) or left. Prefer a web copy of the same picture when it is larger. **Moving clips** (owner, 18/11/2026: "dùng nhiều đoạn video
   có công chúa trông rất đẹp"; the trial `2026-11-18-aiko-singapore` was delivered and the owner asked for more and
   shorter clips, "nên sử dụng nhiều đoạn video ngắn hơn"): a short clip of the source video (inside one shot, the
   burnt-in captions cropped away, no sound) is kept as `stories/media/<story>/<name>.mp4` and asked for the same
   way, `file:stories/media/<story>/<name>.mp4`; the find stage copies it as `<k>-1.mp4` beside a still of its middle
   (`<k>-1.jpg`, for the sheet and the review). Picked like a picture (`{"pick": "<k>-1", "focus": […], "move":
   "hold"}`, optional `"start": <seconds into the clip>`, so one shot can give several moments), it plays in the
   picture box and the move runs over it; never the depth effect, and never `"fit": "contain"` (a small band on a
   dark page: the owner called it a broken picture). A clip shorter than its time on screen holds its last frame (the
   render warns): cut clips a little longer than needed (`news/clips.py`). 2–3 seconds a piece, up to 4 pieces a
   scene; check every piece in the rendered video (a still of the middle hides a first second of someone's back).
   Keep each clip small (`-crf 20`, at most 1080 px high): they live in the repository. Footage of the TV channels is
   easily recognised by YouTube/TikTok: the owner knows (18/11/2026).
   Owner, 20/11/2026 (`2026-11-20-aiko-heiwa`): "viết kịch bản trc, chốt kịch bản mới làm video" (show the script,
   wait for the owner's yes, then make the video) and "chỉ dùng đoạn video nhỏ cắt từ video tao gửi nhé, k cần tìm
   ảnh ngoài" (that video: only clips of the source, no searches). The source's voice and music are
   allowed since 19/11/2026 as well (rule change 5: the risk was told, and the engine cannot do it yet).
   Names the voice may misread get a `say` in kana.
4. Write the posting caption (every video has one, owner 16/11/2026), see "Posting caption" below. Push it with
   the story.
5. Send the owner only the finished video file in the chat, and the links (owner, 26/11/2026: "chỉ gửi cái video
   lên thôi, mấy cái khác t lấy trong github": the caption, subtitles and `credits.txt` are taken from GitHub, not
   sent as files). Send only the finished videos: no previews, stills or progress pictures (owner,
   18/11/2026: "gửi video cuối cùng đã xong thôi, không cần gửi nhiều").

The workflow only runs for files on `main`: story files and their picks are pushed to `main` (the owner asked
for this way of working on 12/11/2026). If the session may only push to its own branch, say so in one line and
ask the owner to allow `main`.

## Story format, pictures and preview (used by `AGENT_JNEWS.md`)
1. Write `stories/<date>-<short-name>.json` (see `stories/mau-boj.json`; file name in ASCII letters, digits, `.`,
   `_`, `-` only) and push it to `main`. Every story file added, changed or renamed in a push gets its own run.
   - `title` (not shown in the video), `date` (shown on screen), `source` (shown as 出典; leave out if there is
     none), `stage: "find"`, `issue` (the issue number: the workflow then moves its labels, comments and calls
     Claude after each step).
   - `scenes`: one idea each. `label` (short tag), `headline` (≤ 2 lines, `\n` between; longer ones get a smaller
     font, up to 3 lines), `lines` (a list: the script, in Japanese, sentence by sentence — the
     owner's script as improved, common rule 7), optional `value` (a big figure such as `0.5％`) and `evidence` (small text).
     Where they appear: on a picture scene, headline, then value, then evidence under each other below the picture
     (evidence only if it fits above the captions — the preview prints a warning when it does not); on a text card
     (no picture), headline, value, then evidence. A card shows nothing else: no title, so give a text card an
     `evidence` or a `value`. A line the voice may misread is written `{"text": "caption", "say": "reading in kana"}`.
   - Optional `style`: `"news"` (dark blue, default) or `"paper"` (pale yellow old newspaper, serif type), and
     `kicker`: the red tag at the top (default `日本のニュース`; e.g. `皇室の物語` for a story that is not news).
   - `"style": "story"` (trial of 15/11/2026, the owner compares it with `paper`): the old-newspaper page for a
     story told in pictures: the picture fills most of the page, the scene's `era` (`"1921年"`, `"昭和初期"`)
     stands at the top instead of the date, the headline lies on the foot of the picture, the captions are printed
     on the page. Also usable in any frame: a line `{"text": …, "quote": true}` is printed big on the foot of the
     picture, over a soft dark band, while it is spoken (instead of the caption); the faces above stay bright
     (owner, 17/11/2026, and again on 18/11/2026 against printing it on the paper under the picture: "kiểu này thì
     hợp lí hơn" about `masako-rikon`). Never darken the whole picture; a picture `"tone": "sepia"` / `"mono"` / `"color"`
     (sepia for the old years, colour as the story reaches today); `"music": {"pick": "<k>-<n>", "volume": 1}`
     from a search `music:<words>` (recordings on Wikimedia Commons with a free licence, e.g. `music:Gymnopédie
     Satie piano`; index.json gives title, `seconds` and licence; the piece loops, fades in and out, about 17 dB
     under the voice, credited on screen and in credits.txt); `"pace": {"speed": 0.92, "line_pause": 0.35,
     "scene_pause": 0.5}` (slower voice, silence after each line, more around a quote and at the end of a scene).
   - `"style": "goods"`: the stopped goods-ranking frame (kept in the engine so old stories validate and render; see
     "The stopped kinds" above).
   - `"fx": {"motion": true, "depth": true, "text": true, "face": true, "enhance": true}`: the picture effects.
     **The owner switched the first four on for this channel on 17/11/2026 and the fifth on 26/11/2026 ("đẩy công
     cụ lên luôn, cho vào bước phù hợp"): every new story carries this line with all five**; stories made before
     are not changed (a story without `fx` renders exactly as before). What each one does:
     - `enhance` (`news/enhance.py`): before a picked picture goes into the frame, in the preview as in the
       render, a dull one gets its light back (a light stretch, the colours kept) and a small one (shorter side
       under 1100 px) is enlarged by Real-ESRGAN, mixed 60/40 with the plain enlargement so that skin keeps its
       grain (the model alone looked painted on faces). 5–7 seconds a small picture, about 40 seconds a video.
       The model is in the repository (`news/upscale_x4.onnx`, BSD 3-Clause); it needs numpy and onnxruntime, as
       `depth` does, and without them the run log says `warning: enhance effect off` and the picture is enlarged
       the plain way. A picture that must stay as it is gets `"enhance": false` in its picture entry. **It does
       not save a poor picture**: one that is blurred or under about 640 px is still changed for a better one;
     - `motion`: the camera has a light rhythm, a little quicker at first, and keeps moving to the end of the
       picture (owner, 19/11/2026: "nhiều ảnh trông như không chuyển động gì": the moves are now 25–45 % for
       `push-in`/`pull-back`, `close-up` keeps closing in, `hold` drifts; no picture may look still);
     - `depth`: a picture that fills the frame gets a light depth (things near the camera move a little more
       than things far away; a depth map by Depth Anything V2 Small, about a second a picture). A **flat picture
       (a document, a newspaper page, a collage, a chart, a screenshot) gets `"depth": false`** in its picture
       entry (`{"pick": "3-2", "depth": false}`): on it the depth map is wrong and the picture would bend. A
       picture with `"fit": "contain"` never gets it;
     - `text`: the tag, the headline and a quote come in piece by piece, and the caption is there from the start,
       paler, and darkens from left to right as the voice reads it — at the real moment of each character (the
       lengths of the sounds VOICEVOX gives: exact at every pause and for kana, kanji share the sounds of their
       phrase), and each caption starts when the voice reaches it;
     - `face`: the large text (headline, quote, year, captions) is set in Shippori Mincho B1 ExtraBold (SIL Open
       Font License; the workflow fetches it into `fonts/`, not kept in the repository).
     `motion` and `depth` act on pictures that carry a `move` (step 3), so give every picture one. On GitHub the
     render of a story with `fx` installs what the effects need (`.github/workflows/news-video.yml`, step "Hiệu
     ứng hình"); if that fails the video is still made, with flat pictures or the usual typeface, and the run log
     says `warning: depth effect off` or `warning: display font … not found`: say so in the closing comment. To
     preview with the effects here: `pip install numpy opencv-python-headless onnxruntime`, the typeface in
     `fonts/ShipporiMinchoB1-ExtraBold.ttf` (or `NEWS_DISPLAY_FONT=<file>`); the depth model is downloaded on
     first use (99 MB, or `DEPTH_MODEL=<file>`).
   - `searches`: Wikimedia Commons searches, numbered from 1 in order (English works best; `incategory:"…"` for a
     person, building or place). A search `web:<words>` is a free web image search
     (Yahoo! JAPAN, else Bing, else DuckDuckGo; Japanese words work; stock sites with watermarks are left out) and `url:<picture> [<page>]`
     takes one picture (`file:stories/media/…` a picture kept in the repository); their licence is unknown and the site is credited. Only append to the list later: the picks use the numbers, and a pick whose search
     text changed is refused.
   - **Wider search (owner, 19/11/2026: "có cách nào để tìm hình ảnh mở rộng ra ko" → all three):**
     - `web:` looks further: three result pages of Yahoo! JAPAN (about 55 candidates, 20 before), **20 pictures
       kept** (12 before; with a wish, the best 20 of 45). A picture its own site will not give (hotlink refused, a
       page instead of a picture) is taken from the search engine's own full-size copy, still credited to its
       site; a picture the engine says is under 400 px is not even loaded.
     - `page:<address of one article>`: **the pictures that article shows** (up to 20): the page's own picture
       first, then the pictures in the order of the page, each in its largest version, without the page's header,
       footer, menus, side columns and furniture. `"page:https://www.jprime.jp/articles/-/30126"`. For a press
       article or a photo page found by a `web:` search (the `page` of a result in `index.json`) that has more
       pictures of the same event. Credited to the site, licence unknown, as `web:`. A page the site refuses is
       `"unusable"`. Tried on eight press sites on GitHub: between 2 and 20 pictures a page.
     - `jps:<Japanese words>`: **Japan Search** (jpsearch.go.jp), the shared catalogue of Japan's archives,
       libraries and museums (the National Diet Library, city libraries and archives, university collections, the
       cultural-heritage sites): old prints, paintings, photographs, objects, the records catalogued as pictures
       first. Only records with a picture and rights that allow use (public domain, CC0, CC BY, CC BY-SA), up to
       12, credited to the holding site with the licence. `"jps:関東大震災"`, `"jps:土偶"`, `"jps:紫禁城"`. **Search a
       thing, a place or an event, not a person**: a name brings mostly books about that person, whose cover scans
       are left out. For history before about 1950. **A modest source**: tried on GitHub (19/11/2026), of six
       searches two brought 12 pictures (`関東大震災`, `土偶`), two brought 1–2 (`富士山 浮世絵`, `紫禁城`) and two
       names of people none (`西太后`, `明治天皇`). The pictures of ColBase (the national museums) and of the Tokyo
       museums cannot be loaded at present (their addresses in the catalogue answer 404 and 403; the ColBase
       pages are built by script), so those records are passed over. Use it beside `wiki:` and `web:`, not instead.
     A wish ` => …` works on `page:` and `jps:` as on `web:`.
   - Two more kinds of search (17/11/2026, `news/find.py`; the owner found the videos short of fitting pictures):
     - `wiki:<name or Wikidata item>`: every picture **about one thing** (a person, a place, a building, an
       event), through its Wikidata item: the item's own pictures, the pictures of its Japanese and English
       Wikipedia articles, its Commons category, photos taken at its coordinates. Up to 24, the most to the point
       first, free licences with author and licence for `credits.txt`. `"wiki:美空ひばり"`, `"wiki:日本銀行"`; the name
       is the title of its Wikipedia article (Japanese or English), or the item itself (`"wiki:Q17"`) when a name
       fits several things. `index.json` says which item was found (`"wikidata"`: id, label, description, `coord`):
       check it is the right one. **Write one `wiki:` search for every person and place of a story, before the
       `web:` searches.**
     - `geo:<lat>,<lon> <metres>`: Commons photos taken around a point, nearest first, whatever they are called
       (up to 12; 500 m when no distance is given): `"geo:35.6852,139.7528 400"`. The coordinates of a `wiki:`
       item are in `index.json`.
   - A wish (17/11/2026): ` => <what the picture must show, in English>` at the end of a `wiki:`, `geo:`, Commons
     or `web:` search, e.g. `"web:美空ひばり 東京ドーム 1988 => a woman singing on a large stage in a feathered dress"`,
     `"Tokyo residential houses => rows of small houses in a Japanese neighbourhood"`. The machine then looks at
     more pictures than it keeps (Commons 50, web 45, `wiki:` 60), scores each against the wish (CLIP) and keeps
     the best, best first (8, web 20, `wiki:` 24); pictures that do not show the wish (score under 0.18) or look
     unsuitable are left out, so a group can come back small or empty: then ask with other words. The score is
     `match` in `index.json` and `~0.31` on the contact sheet (about 0.30 and more: it shows the thing; near 0.20:
     doubtful). The wish is always English (CLIP does not read Japanese; `news.custom` refuses another script);
     the search words before it stay Japanese for `web:`. Use a wish when a search brings many pictures of the
     wrong moment or thing; a search without a wish keeps the order of its source, as before. When the ranking
     could not be installed on GitHub, the wish is ignored (`"ranked": false` in `index.json`). The wish is part
     of the search text: never add one to a search that was already run (append a new search instead).
   - Check before pushing: `python -m news.custom stories/<name>.json` lists every problem (unknown keys such as
     `photos`, `lines` not a list, bad `focus`/`fit`, missing fields) and the scenes without a picture.
2. The push runs the workflow (find stage, ~2 min). First check that the run for your commit succeeded (the
   session's GitHub tools `actions_list` / `actions_get`); then `git fetch --depth 1 origin +refs/heads/renders:refs/remotes/origin/renders` and check that
   `<name>/find/status.json` has your commit (`commit`) before trusting the folder. Look at
   `<name>/find/sheet_<k>.jpg` yourself. A search with no usable picture has no `sheet_<k>.jpg` (0 results in
   `index.json`). Two things can go wrong with a search, and they are not handled the same (19/11/2026):
   - **Its source did not answer** (network, Wikimedia refusing, no web search engine answering): `"error"` in
     `index.json`, the run is red and `status.json` says `"outcome": "partial"` — run it again (re-run the job, or
     Run workflow → `story` + the name) and only the failed searches are tried again.
   - **It cannot work as written**: a `wiki:` name that names nothing, a `url:` picture the site refuses (403,
     404), that is too small (under 400 px), is not a picture, or did not load in two tries. It has `"unusable"`
     (the reason) in `index.json`, is **never tried again**, and the run stays **green** (the issue comment and
     the run's summary name it): running the find again changes nothing. Append another search instead: the exact
     title of the Wikipedia article or the item `Q…`, a `web:` search, another address of the picture.
   A `url:` picture that another search already found is kept all the same (`"same_as": "<k>-<n>"` names the pick
   it repeats): they are the same picture. If a scene has no fitting picture, append searches
   and push again.
3. Put the picks in the scenes: `"photo": "<k>-<n>"`, or `{"pick": "<k>-<n>", "focus": [x, y]}` (the point kept in
   the frame, 0–1) or `{"pick": …, "fit": "contain"}` (whole picture: portraits, charts), or a list of 1–4 of these:
   the scene shows them one after the other. How a picture moves and how a scene arrives is your choice, by the
   meaning of the lines (owner, 14/11/2026): `"move": "<name>"` in a picture entry, `"cut": "<name>"` and `"why":
   "<one short Vietnamese sentence>"` in the scene, from the table "Bảng cách edit" in `AGENT_JNEWS.md` (moves:
   `push-in`, `pull-back`, `pan-right`, `pan-left`, `rise`, `fall`, `close-up`, `reveal`, `punch-in`, `hold`;
   cuts: `fade`, `page`, `hard`, `dip`). Without them the old automatic choice stays. The preview prints the list
   of edits and writes it to `edits.md`. Owner, 19/11/2026: a scene over 6 seconds of words gets 2 pictures, under
   that 1 is enough (14/11/2026: a new picture every 4–5 seconds; two a scene until 19/11); the video moves: pictures zoom or pan (a different way each), fade into each other, the scene text
   slides in, captions fade in, scenes change with a cross-fade (`news`) or a page turn plus film grain (`paper`). Preview before rendering:
   `python -m news --story stories/<name>.json --pictures <find folder> --stills <out>` and look at `sheet.jpg`
   (needs `sudo apt-get update -qq && sudo apt-get install -y fonts-noto-cjk` and `pip install -r requirements.txt` for budoux; `<find
   folder>`: `git archive origin/renders <name>/find | tar -x -C <dir>`). It also checks the picks against the
   find `index.json` and lists the scenes without a picture. Then **review the pictures** (owner, 18/11/2026):
   `python tools/review_picks.py stories/<name>.json <find folder> <stills folder>` puts every pick beside the
   words spoken while it is on screen and its source title; check each row as `AGENT_JNEWS.md` §2 step 5 says
   (right person, place, event and era for those words; the picture rules of the edit above: the first picture,
   faces whole and seen; clean and sharp),
   re-pick and review again until every row passes. Only then set `stage: "render"` and push.
4. The render (~3–6 min) replaces `renders/<name>/` (keeping `find/`): `video.mp4`, `subtitles.srt`,
   `sources.json` and `credits.txt` (picture credits; `credits.txt` is for the video description), `caption.txt`
   (the posting caption, see below), `stills/sheet.jpg`, `status.json`. Check the run succeeded and that
   `status.json` has your commit (an old video stays there when a render fails). Look at the stills and the
   subtitles, then give the owner the links
   `https://github.com/maihaianh2911-bit/japan-news-video-factory/blob/renders/<name>/video.mp4` (and
   `subtitles.srt`, `credits.txt`, `caption.txt`), and say which scenes have no picture and why. GitHub refuses a file over 100 MB, so the video is
   kept under about 88 MB: full quality up to about 1 min 50 s, a lower bitrate beyond (`news/render.py`). Old
   videos are deleted from `renders` every week (`renders-cleanup.yml`: issue closed for 2 days, or no activity
   for 14 days; `mau-boj` always stays), so tell the owner to download the video.

### Posting caption (owner, 16/11/2026: every video comes with its caption)
Each video has `captions/<name>.txt` beside the story (UTF-8, Japanese, ≤ 2000 characters; example `captions/2026-11-16-nobuko.txt`):
   line 1 a hook title (≤ 80 characters, true to the script), then 2–4 short sentences on the video, a blank line,
   one line of 5–8 hashtags (`#皇室 #昭和 #歴史 #shorts` as fitting), a blank line, and the credit line
   `画像出典: <元動画 when source-video pictures are used>、<main sites> ほか（写真・音楽の全出典は credits.txt）`.
   Only facts of the script. **A video that tells a rumour gets a correction note** (owner, 19/11/2026): 1–3 lines
   starting with ※, between the sentences and the hashtags, saying which part is a rumour and what is known, e.g.
   `※〇〇という話は、一部で噂として伝えられているもので、事実とは確認されていません。`
   `python -m news.captions captions/<name>.txt` checks it (`python -m news.custom` too).
The render publishes it as `renders/<name>/caption.txt` beside `video.mp4`. A push that changes only the caption
(the story file unchanged) does not voice, search or render again: the workflow only adds `caption.txt` to the
finished folder (`tools/publish.sh` with `PUBLISH_MODE=add`, which leaves `video.mp4` and the rest as they are).
Write the caption before the closing comment and link it there next to the video, subtitles and `credits.txt`.

Owner, 14/11/2026: pictures may come from anywhere on the web (`web:` searches), for the best pictures; the owner
was told about the copyright risk and accepted it. Owner, 12/11/2026: a video with only a few pictures is not acceptable. Give every scene its own fitting
picture: write a `wiki:` search for every person and place, 2–3 searches per scene from the start, and search again until each scene has one; a text card is
the exception (pure figures), and the owner is told which scenes have none and why. Wikimedia refuses requests from Claude's cloud session (429), which is why
the search runs on GitHub. The voice engine runs only on GitHub (Docker).

## Changing the pipeline
`python3 -m compileall -q news`, `python -m news.custom` on every story, `python tools/find_test.py` (the picture
search on made-up answers: no network, no torch), and a stills preview of
`stories/mau-boj.json` (look at the sheet), and after a change to the frames or the encoder
`python tools/encode_test.py stories/mau-boj.json <find folder> <out>` (3 seconds of real video in both frames,
needs ffmpeg) and `python tools/edits_test.py stories/mau-boj.json <find folder> <out>` (every move and cut of
the catalogue: look at `moves.jpg` and `cuts.jpg`) and `python tools/fx_test.py stories/mau-boj.json <find folder>
<out>` (the picture effects: the caption timing on a made-up voice answer, stills with the effects on, which must
differ from the plain ones; needs the libraries, the model and the typeface named under `fx` above; look at
`<out>/fx/sheet.jpg`). `stories/mau-boj.json` has no `move`/`cut` and no `fx` on purpose: its
stills must stay the same, which proves that old stories render as before. A push of code to `main` runs the same check on GitHub, offline (no voice, no live sources; the
stills are in the run's Artifacts), also when the same push carries a story. The live demo (`--demo`, boj.or.jp + VOICEVOX)
runs only from Run workflow → `demo`. `tools/publish.sh` replaces a folder of `renders` as a whole and writes
`status.json`. Never touch secrets. No pull requests unless asked.
