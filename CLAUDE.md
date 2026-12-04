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
   notes say `thử`, `mẫu`, `test` or `demo`.
3. **Every video is 61–65 seconds; only the film channel is longer, 2–3 minutes** (owner, 26/11/2026: "trừ phim
   ra, còn lại cho về hết 61-65s"; before, each channel had its own length: `ts` up to 80 s, history up to 138 s).
   A script that runs longer is cut to its main thread and its most gripping details, never delivered long.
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
    previews, stills or progress pictures.
30. **Once a week, for each channel**, the owner sends the numbers of 3–5 videos (views, viewed against swiped
    away, average % viewed); Claude writes what got views into that channel's own rules.

## The 14 channels after 4/12/2026: 4 topics, 4 chats (start here)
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
| Japanese imperial family | 1 | Hoàng gia Nhật | the emperors of the past in a moment of danger: the Shōwa emperor and the war years first (also Meiji, Taishō, Empress Kōjun, the Heisei couple), one real line or act | block 1 | runs | 127K 「良宮でよい」, 75K MacArthur, 2,326 因通寺, 747 宮城事件; a TikTok of another account on why the Shōwa emperor was not executed: about 1.2M |
| | 7 | Hoàng gia 2 | the Reiwa family under pressure (雅子さま, 愛子さま): a criticism, then a documented answer; retold from the owner's long videos | block 7H | runs since 3/12 | 105K 「僕は、皇太子である前に、君の夫だ」 (made on channel 1); market: imperial channels of 200–250K subscribers, a short of 2.07M |
| | 13 | Hoàng gia 3 | 「皇室を離れて〈N〉年、今」: those who left the family or stepped back (清子さん, 眞子さん, 三笠宮家, the former princes), only what is public; Mako and Kei Komuro are private citizens | none yet | **new**: a trial script first; a small pool (20–40), 2–3 videos a week | market: a short on 清子さん's life now, 7.1M |
| | 14 | Hoàng gia 4 | 「皇室の…3選」: court rules, customs and little-known facts | none yet | **new**: a trial script first, then 5 videos before judging | no evidence found: the least certain of the four |
| Japanese stars | 3 | Người nổi tiếng A | 「〈name〉が亡くなって〈N〉年。」 a star who died and the spouse or children living now | block 2 (its series of 1/12, for deaths only) | runs | 60K 團十郎・麻央, 18K 中尾彬, 11K 西城秀樹, 2,382 中山美穂; 356–560 when both of the couple are dead |
| | 4 | Người nổi tiếng B | one moving moment of a **comedian or TV legend** (志村けん, 明石家さんま, タモリ, ドリフ, 桂歌丸…) toward another person | block 6 (its writing of 2/12; the subject narrows) | runs, narrowed: a trial script on a comedian first | own: 114–120 (an actor, a film star, a manga artist); market: shorts of 4–9.8M, all about comedians |
| | 10 | Người nổi tiếng C | 「〈event〉から〈N〉年、〈name〉の今」: a **living** star or athlete after an arrest, an illness, a retirement, a fall; only what they or their family said publicly | block 2's series rules of 1/12 and its model (清原和博) move here | **new**: first video the Kiyohara story `2026-12-01-kiyohara-10nen` if the owner has not posted it yet | market: 「〈name〉 衝撃の現在」 shorts of about 3M |
| | 11 | Người nổi tiếng D | 「…な芸能人3人」: three stars who share one point, life-stage themes (an illness made public, a second career, a late marriage or divorce, a famous parent); never mockery or gossip about a living person | none yet | **new**, the weakest pick: a trial script first, 5 videos then judge | own: 245–247 (two lists of 19/11); market: 1–6M, but the hits are gossip (defamation risk) |
| Japanese history | 5 | Lịch sử A | a battle "how was it done", **only names everyone knows** (秀吉, 信長, 家康, 信玄, 謙信, 政宗…), the huge numbers in the first line | block 3 | runs, narrowed (no lesser-known warlord) | 14K 小田原征伐; 155–267 for 真田昌幸, 竹中半兵衛, 「敵に塩を送る」, 家康's life |
| | 6 | Lịch sử B | true stories of the war and the years after it, of soldiers and ordinary people, in real photographs (a story with the emperor goes to channel 1) | none yet | **new** (Edo life stopped): a trial script first; the least certain of the four | own: Edo life 114–516; market: 戦史研究会, 318K subscribers, the largest history channel found |
| | 8 | Lịch sử C | one person's tragic fate (a princess, a warlord's family, a man punished), told with feeling, never graphic | none yet | **new** (mysteries with AI pictures stopped): a trial script first | own: mysteries 127–177; market: long videos of 3.4M, ミッドナイトムーン |
| | 9 | Lịch sử D | 「日本に実在した…3選」: real things of Japan few know (peoples, vanished villages, forbidden places, old customs), real photographs; the Shōwa and bubble lists leave | block 9 (its `showa` frame and writing stay) | runs, narrowed | 4,046 幻の民族 in one day (posted on account 05); 83 バブル, 198 昭和; market: a サンカ video of 752K |
| British royal family (`japan-remix-video-factory`) | 2 | Hoàng gia Anh | Elizabeth II and her generation (Philip, Margaret, her parents) | remix `CLAUDE.md`, k10 | runs | 101K Philip and Elizabeth, 4,871 Margaret (on account 12), 993, 871, 673, 632 |
| | 12 | Hoàng gia Anh 2 | Diana and her two sons, through to William, Catherine and their children | remix `CLAUDE.md`, k10 (none of its own yet) | **new** (health stopped): a trial script first | own: Diana 169, 399 (not love or family stories); market: shorts of 510K–1.4M |

- **One story on one channel only.** Inside a topic the stories are split by person and time, as the table says: an
  emperor of the past to 1, the Reiwa family to 7, those who left to 13, lists to 14; a dead star with a living family
  to 3, a comedian or TV legend to 4, a living star after an event to 10, lists to 11; a battle to 5, war and postwar
  people to 6, a tragic fate to 8, hidden Japan to 9; Elizabeth's generation to 2, Diana and the Wales family to 12.
  Before writing, read the tables of **every channel of the topic** in `DA-LAM.md`.
- **Stopped on 4/12/2026** (kept in the repos as a record; no video is made unless the owner brings one back): Edo life
  (block 3B), Japan's mysteries with AI pictures (block 10), crimes (block 11), psychology (block 12), the goods
  rankings and the Shōwa and bubble lists (block 9), and in `japan-remix-video-factory` sports news and society news
  (`tin-tuc/`) and health (`health-sign5/`). What the owner was told is lost: the society news had two videos of 3,106
  and 2,490; the sports news ran steadily at 300–800.
- **The new formats (channels 6, 8, 10–14) get their rules by the owner's steps** (owner, 29/11/2026: a trial script
  is written in the chat, corrected and approved before any rule goes to `main`). Until then a chat follows the common
  rules and the format line of the table, and writes nothing of its own as a rule. Channel 10 is the exception: the
  series rules of block 2 (1/12/2026) and the Kiyohara model were approved for it in substance and move to it.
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

## The 14 channels after 30/11/2026 (its table replaced on 4/12/2026 by the section above; its bullets still hold)
The owner went through every channel on 30/11/2026 (scan, old rules, new rules, a trial script, approval, then the
push) and opens **one chat for each channel**. A chat reads the common rules above, the lines "The same for every
kind" and **its own block only** (common rule 4), and `DA-LAM.md` before a story is proposed. The whole list of the 14
channels is the first section of `docs/KENH-NHAT.md` in `maihaianh2911-bit/japan-video-factory`; channels 2 (British
royal family), 10 (sports news), 11 (society news) and 12 (health) are made in `japan-remix-video-factory`.

| # | Channel | Its rules | Frame | Issue title = its label | What the owner sends |
| --- | --- | --- | --- | --- | --- |
| 1 | Japanese imperial family | block 1 | `story`, `album`, `magazine` in turn | `[1. Hoàng gia Nhật]` | a source video, or nothing (Claude proposes) |
| 3 | Famous people A: the series 「…から〈N〉年後の今」 (since 1/12/2026; before, a couple or a family round one moment) | block 2 (its series wins over "2 and 6") | chosen for the video | `[3. Người nổi tiếng A]` | the same |
| 4 | Famous people B: one moving moment (since 2/12/2026; before, a whole life, `ts`) | block 6 (its rules of 2/12 win over "2 and 6") | `full` to start from | `[4. Người nổi tiếng B]` | the same |
| 5 | History A: battles, "how was it done" | block 3 | `jidai` | `[5. Lịch sử A]` | nothing (Claude proposes) |
| 6 | History B: everyday life in Edo | block 3B | `band` with `"gentle"` (since 3/12/2026) | `[6. Lịch sử B]` | nothing (Claude proposes) |
| 7 | Hoàng gia 2: the Japanese imperial family, from the owner's long videos (since 3/12/2026; before, business) | block 7H | chosen for the video (`band` on the first) | `[7. Hoàng gia 2]` | **a long video for every video** |
| 8 | Japan's mysteries, top 3 | block 10 | `nazo` | `[8. Bí ẩn Nhật Bản top 3]` | **the AI pictures**, made from Claude's prompts |
| 9 | Old Japan 「…3選」 (until 4/12/2026: goods rankings, đồ dùng) | block 9 | `showa` | `[9. Đồ dùng]` | nothing (Claude proposes) |
| 13 | Crimes that shook Japan | block 11 | `jiken` | `[13. Vụ án chấn động]` | nothing (Claude proposes the case) |
| 14 | Psychology explainers (ghost stories until 1/12/2026) | block 12 | drawn in 2D with Remotion (`japan-remix-video-factory` → `doodle/remotion`), the model's lay-out | `[14. Truyện kinh dị]` (until the owner renames it) | nothing (Claude proposes the subject; the model: the re-cuts of 心理学チャンネル「深淵回廊」) |

- **Every video has one issue, opened with `tools/video_issue.py`, its title starting with the exact name of its
  channel** (owner, 30/11/2026, looking at GitHub's "Created by me" list: "Làm cách nào để tất cả video mai làm đều đc đẩy
  lên phần created by me, và phần tên kênh chính xác (cẩn thận nhầm)"). As soon as the owner approves the script, before
  any story file is pushed: `python tools/video_issue.py <channel number> "<Japanese title>" "<the idea in Vietnamese>"`.
  It writes the title `[<number>. <channel name>] <Japanese title> — <the idea in Vietnamese>` (the names of the table
  above, as in `docs/KENH-NHAT.md`), puts the channel's label (the same words) and `jnews-busy` on it, prints its number
  for the story's `"issue"`, and refuses a channel of the other repo or a GitHub account that is not the owner's (the
  issue would not stand in "Created by me"). Never type a title by hand, never use an old one: **this wins over every
  older issue title in this file** (`[Tin Nhật]`, `[TS]`, `[Lịch sử]`, `[Đời sống Edo]`, `[Doanh nhân]`, `[Tập đoàn]`,
  `[Bí ẩn]`, `[Vụ án]`, `[Kinh dị]`) **and every older kind label** (`jnews`, `ts`, `lich-su`, `edo`, `doanh-nhan`,
  `vu-an`, `kinh-di`): `[Tin Nhật]` stood for three channels (1, 3, 9) and `lich-su` for two (5, 8). The step labels
  (`jnews-find`, `jnews-pick`, `jnews-render`, `jnews-check`, `jnews-done`, `jnews-failed`, `jnews-busy`) stay: the
  workflow moves them by the story's `"issue"`, whatever the title. The workflow's opening step (labels and a comment
  when an issue opens) runs only for `[Tin Nhật]`: nothing is lost, it only called a Claude task this repo does not have.
  `python tools/video_issue.py --list` shows the 14 channels and the repo of each; `--check <issue> <channel>` says
  whether an issue is one of that channel.
- **Not channels** (made only when the owner asks): hidden rules (block 4), places (block 5), disasters, films
  (block 8). **Dropped**: the economy explainer (six trial scripts turned down, 30/11/2026).
- **Nobody is called when a machine step ends**: this repo has no `CLAUDE_TASK_URL` / `CLAUDE_TASK_TOKEN` (the
  workflow writes "Chưa gọi được Claude" on an issue without a fresh `jnews-busy`), so every video is made in a chat:
  keep `jnews-busy` on the issue while working, and end on `jnews-done` with `jnews-check` and `jnews-failed` taken
  off (on 30/11/2026 twenty-two finished issues still carried one of them and were put right).
- **A push that changes a story file runs that story again** (find or render, by its `stage`): a merge that brings
  old story files to `main` renders them all again (it happened on 30/11/2026 with the goods branch). Leave a story
  file as it is once its video is delivered.
- **First thing in a new chat: `bash tools/setup_session.sh`** (add `listen` when the owner sends a source video,
  `cut` for the crime channel's hook): the fonts, ffmpeg, the Python packages of the preview and the effects, the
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
- **Tried end to end on 30/11/2026**: `jidai` (four videos), `jiken` (trial #117), `band` with the source's sound
  (trial #118) on GitHub; `kami` (the rank, the yellow name box, clips) and `nazo` (the hook, a chapter card, keywords,
  a figure) as whole short videos with the voice in a session. `DA-LAM.md` has an empty table ready for the three new
  channels.
- **A line heard in the source's own sound** (made for the ghost-story videos of channel 14, 30/11/2026): `{"text": "<the words>", "sound": "stories/media/<story>/<clip>.mp4"}`
  in `lines` — the voice step puts the clip's sound there instead of the voice (`news/voice.py`, `source_sound`).

The section below is the plan as it stood on 29/11/2026 with the changes of 30/11 written into it: a record of how
each kind came about. Where it differs from the table above, the table wins.

## The plan of 29/11/2026: 14 channels on 9 topics — what this repo makes (owner)
The owner moved the 14 channels onto the strongest topics for Japanese viewers of 35 and over ("Bây giờ sẽ đẩy 14 kênh
của mình về 7 chủ đề mạnh nhất, giữ 1 kênh hoàng gia nhật và 1 kênh hoàng gia anh"). The whole plan, with the owner's
words and what is still only Claude's proposal, is the first section of `docs/KENH-NHAT.md` in
`maihaianh2911-bit/japan-video-factory`. **A chat knows only what is written on `main`**: the owner opens one chat a
kind, so what a kind's chat learns (a rule the owner gives, what a trial showed) is written into that kind's block
here and pushed, or the next chat starts without it. This repo makes:

| Topic of the plan | Kind here | State on 29/11/2026 |
| --- | --- | --- |
| Japanese imperial family (1 channel) | block 1 | running |
| Famous people (2 channels) | A: stars, love and married life (block 2) · B: biographies, `ts` (block 6) | A running · B one video |
| History and everyday life of old Japan (2) | A: battles and people (block 3) · B: **everyday life in the Edo period** | A running · B **the first trial made on 29/11/2026** (issue #109), the owner's verdict awaited |
| Japanese business empires (**1 since 30/11/2026**) | **one channel**: "the father of …" (block 7) and the empire of a company (block 7B) are two ways of writing for it | **merged on 30/11/2026** (owner: "ok chốt, gộp 2 kênh vào nhau"); the channel freed is not given yet |
| The economy (2) | the **explainer channel** ("why …?", "how much …?"); the economy *news* channel is `tin-tuc/` of `japan-remix-video-factory` | **dropped on 30/11/2026** (owner: "BỎ KÊNH NÀY", below); the economy news channel was dropped too the same day (sports news took its place, `tin-tuc/` of the remix repo). **Its place goes to the Japan's mysteries top 3 channel** (block 10); the list of every channel after 30/11/2026 is the first section of `docs/KENH-NHAT.md` |
| Shōwa–Heisei nostalgia (2) | A: **top-3 lists**, the đồ dùng kind; B is the drawn videos of the remix repo | **the đồ dùng kind goes on as rankings of goods** (block 9, 30/11/2026: the two shorts with views are 100-yen/300-yen shop rankings, not nostalgia) |

- **The new kinds have no rules of their own yet** (common rule 4): the common rules, and a trial video the owner
  approves before the kind runs daily. What Claude proposed to the owner in the chat of 29/11/2026 (heard, not
  approved: where to start, not rules):
  - **The economy explainer channel is dropped** (owner, 30/11/2026: "BỎ KÊNH NÀY, CHUYỂN KÊNH KHÁC"). After the
    first video (#108) Claude wrote six trial scripts in the chat of 30/11/2026, every one turned down: the rice
    price of 2024–2026 ("những chuyện thế này ko ai xem"); why wages stood still for 30 years, four drafts (the owner
    kept only his own opening, 「なぜ日本の給料は、この30年間、ほとんど上がらなかったのでしょうか。」 with Toyota's
    zero base-up of 2002, and of the rest: "đoạn sau tao đọc còn k muốn ở lại", "quá chán"); how big the pension fund
    is (GPIF), two drafts ("VẪN Đ HAY, TỪ KỊCH BẢN ĐẾN HOOK … M K VIẾT ĐC"). Claude's reading: without a model video
    that drew views it guessed, and wrote a news report or a lecture. No video of this kind is made unless the owner
    brings it back, best with a model video. What follows is kept as the record of the first video:
  - *the economy explainer*: a question about money everyone feels (why the yen keeps falling, why wages have not
    risen in 30 years, how much a retirement costs), then 3–4 numbered reasons or a worked sum, then what it does to
    the viewer's own purse. Figures from official sources (日本銀行, 財務省, 総務省, 厚生労働省), each checked. The
    `slide` frame with `points` (the owner's sample for it, 27/11/2026: a Vietnamese TikTok of @dieuvu274, a slide
    card with numbered boxes and a picture in a window). Never the day's news: that is the news channel's.
    **The first video**: `2026-11-29-enyasu-naze` (「なぜ円安は止まらないのか」, issue #108, 62.6 s; the owner approved
    the script with "Ok" on 29/11/2026, saw the video and answered "ok thu video 2 di": no change asked, the next
    trial ordered). How it was made (Claude's
    choices, kept until the owner says otherwise): the issue `[Kinh tế] <Japanese title> — <Vietnamese idea>` with the
    label `kinh-te` (`jnews-busy` while working); `"style": "slide"`, `"kicker": "お金のなぜ"` (the red square of the
    card then shows 金: `slide_badge` in `news/render.py`), the `masthead` the theme in at most 9 characters
    (止まらない円安), each scene's `era` 理由 1 … 理由 4, its headline `1つ目\n金利の差`, two or three `points` with
    the scene's figure; pace 1.25 / 0.05 / 0.15, `"voice": 2.4`, the gentle piano at 0.7. The hook gives the biggest
    figure (27兆円), then the question and 「理由は4つあります」. 582 kana were estimated at 63.1 s and came out at
    62.6 s. Pictures: real press photographs from `web:` searches in Japanese words (the currency board showing the
    rate, the governor of the Bank of Japan, a tanker, a petrol price sign, a supermarket till), three a scene, each
    on screen while its phrase is read. A board or a banknote whose figure starts at the picture's edge takes its
    `focus` at that edge (x = 0), or the push-in cuts the first digit (the first render showed 「60.784」 for 160.784
    and was made again once); the portraits on banknotes count as faces for the preview's warnings (take notes shown
    whole, or bundles). Every figure was checked against two sources on the day of the render and listed in the
    issue; the caption says in a ※ note where the figures come from and that a board photograph may show an earlier
    low of the yen. Its table in `DA-LAM.md` is "Kinh tế: giải thích chuyện tiền"; its pictures are in the library
    (`yen-dollar`, `boj`, `frb`, `energy`, `digital`, `stock-market`, `supermarket`);
  - *everyday life in the Edo period*: a question of daily life as the hook (what a day's work paid, how people got
    through a winter without electricity); ukiyo-e and old photographs, with AI pictures of streets, houses and
    unnamed townspeople (common rule 14; the survey the owner brought names the YouTube channel ガチ江戸時代, which
    rebuilds Edo life with AI pictures); the `full` frame.
    **The first video**: `2026-11-29-edo-yoigoshi` (「宵越しの銭は持てなかった」, issue #109, 63.7 s; the owner approved
    the script with "ok dựng đi" on 29/11/2026; the video itself waits for the owner's verdict). How it was made
    (Claude's choices, kept until the owner says otherwise):
    - **the story is one page of an Edo-period record, told as one person's day**: the vegetable hawker of 栗原柳庵
      『文政年間漫録』, every figure from the record (600–700 mon of capital, 200 for rice, 50 for miso and soy sauce,
      12–13 for the child's sweets, 100–200 left). The hook is a saying everyone knows, turned into a promise
      (「「宵越しの銭は持たない」と言われた江戸っ子の、本当の一日の家計が、二百年前の記録に残っています。」); the
      words of the wife and the child are the record's, put into today's Japanese; one sum in today's yen, its
      yardstick said in the narration (soba at 16 mon); the ending turns the saying round (持たないのではなく、
      持てなかった). The caption's ※ notes say where the figures come from, how the yen were reckoned, and that the
      photographs are Meiji;
    - the issue `[Đời sống Edo] <Japanese title> — <Vietnamese idea>` with the label `edo` (`jnews-busy` while
      working, `jnews-done` after; the workflow adds `jnews-check` after the render because the story carries
      `issue`: take it off with the closing comment); `"style": "full"`, `"kicker": "江戸の暮らし"`, each scene's `era`
      the time of the day (夜明け, 日暮れ, 夜, 雨の日); pace 1.25 / 0.05 / 0.15, `"voice": 2.4`, piano (Chopin) at 0.7.
      560 kana were estimated at 63.9 s and came out at 63.7 s;
    - a `say` in kana from the start for 文 (もん), 銭 (ぜに), 市場 (いちば), お米, 一文, 蓮根, 担げる: the dictionary
      reads ぶん, せん, しじょう, おべい;
    - **pictures: no AI picture in the end.** Those the searches brought (`web:… AI 再現`) were landscape and had
      details of the wrong era (rickshaws, carriages). What carried the video: hand-coloured Meiji photographs of a
      vegetable seller (Wellcome Collection through `wiki:振売`, Kusakabe Kimbei at the NGV), ukiyo-e and nishiki-e
      (`wiki:名所江戸百景`, `wiki:大はしあたけの夕立`, Utamaro, the shop prints of museum pages), photographs of the
      rebuilt tenement, stove and soba stall of 深川江戸資料館, real 寛永通宝 coins. `jps:` and plain Commons words
      brought almost nothing; a bamboo money tube has no usable picture;
    - **the `full` frame prints the headline across the middle of the frame (about 0.62–0.74 of its height) and the
      captions under it (to about 0.85)**: a face ends above three fifths, and the thing a line names stands above
      the text too. A landscape photograph is cut to 9:16 in the repository first, the person where the text is not
      (`stories/media/<story>/<name>.jpg` with `<name>.credit.txt`, a `file:` search; **a `file:` search appended
      needs one more push at stage `find` before the render**: the render does not search). A print whose faces
      touch its edge is cut wider and its own paper margin continued at the foot, so that the move keeps every
      face; a headline of one row (`菓子に十二、三文`) covers less than two; `close-up` with the `focus` under the
      figures lifts them above the text (the people on Hiroshige's bridge);
    - **the hook picture**: the Kimbei colour photograph (1280×1008) leaves 488 px of width once cut to the man,
      and the preview refuses that as a first picture (under 640 px). The hook became the Wellcome plate of the
      hawker looking into the camera (746×1327 after the cut), the dots of the old print smoothed (a light blur,
      then an unsharp mask); the same picture closes the video under the last line, printed big (`"quote": true`);
    - a scene's pictures share its time equally, so the scenes were cut where the pictures change: 10 scenes,
      21 pictures (about 3 s each), each on screen while its own phrase is read (`tools/review_picks.py` shows it);
    - its table in `DA-LAM.md` is "Đời sống thời Edo"; its pictures are in the library (`edo-furiuri`, `edo-machi`,
      `edo-nagaya`, `edo-zeni`, `edo-tabemono`, `edo-kodomo`);
  - *the rise and fall of a company*: the company, not its founder (why Sony lost its lead, what broke Toshiba, how
    Toyota grew); the `slide` frame with sales and market share. **Replaced on 30/11/2026 by block 7B**, written from
    the owner's model video;
  - *top-3 nostalgia*: things every home had, snacks, toys, shops and chains that vanished (the đồ dùng kind already
    made 「大流行してたのに一瞬で見なくなったもの」 and 「いつの間にか消えた日本のチェーン店」).
- **Every pair of channels on one topic differs clearly** (the telling and the frame), and a story is never told on
  two channels.
- **The đồ dùng kind has no block in this file** (29/11/2026): its videos are listed in `DA-LAM.md`, its rules live
  only in the chat that makes it. That chat writes them here.
- **Not among the 14 channels** — made only when the owner asks for one: hidden rules (4), places (5), disasters,
  films and stories (8).

## The rules of each kind of video (owner, 26/11/2026: "oke ổn") — one block a kind
**The block numbers are not the channel numbers** (the owner names a chat by its channel number, "kênh 13"): each
heading below ends with its CHANNEL; take the block whose heading names the channel the owner said, never the block
with the same number. Channels 2 and 12 have no block here: they are made in `japan-remix-video-factory`.
**Since 4/12/2026** ("The 14 channels after 4/12/2026") channels 6, 8, 11, 13 and 14 make new formats that have no
block yet (their old blocks are marked STOPPED and are a record); channel 10 follows the series rules of block 2.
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
were taken off again. Each of the two channels of one topic (A and B) is done on its own.

**The same for every kind**, so that no block repeats it: Japanese; 61–65 seconds, only the film kind 2–3
minutes and the psychology channel (block 12: the approved script's length, never under 61 s); the voice 青山龍星 (no `"speaker"` key); **loud: every new story carries `"voice": 2.4`** (owner,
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

| Kind | Issue title (label) | Seal (`kicker`) | `pace`: speed, line pause, scene pause | Music |
| --- | --- | --- | --- | --- |
| 1. Japanese imperial family | `[1. Hoàng gia Nhật]` | `皇室の物語` | 1.25, 0.05, 0.15 | the owner's flute, 0.7 |
| 2. Stars | `[3. Người nổi tiếng A]` | `夫婦の物語`, `家族の物語`, `昭和のスター` | 1.25, 0.05, 0.15 | the owner's flute, 0.7 |
| 3. History | `[5. Lịch sử A]` | `戦国の物語`, `江戸の物語` | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 3B. Everyday life in Edo | `[6. Lịch sử B]` | `江戸の暮らし` | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 4. Hidden rules | not a channel: asked of the owner | `日本の掟` | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 5. Places | not a channel: asked of the owner | `あの場所の真実` | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 6. Moving moments (biographies, `ts`, until 2/12/2026) | `[4. Người nổi tiếng B]` | `人物伝` | 1.3, 0.05, 0.15 | gentle piano, 0.7 |
| 7H. Hoàng gia 2 (channel 7 since 3/12/2026) | `[7. Hoàng gia 2]` | `皇室秘話` | 1.25, 0.05, 0.15 | the owner's flute, 0.7 |
| 7. Business people, politicians (dropped 3/12/2026) | `[7. Doanh nghiệp]` | `創業者の物語` | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 7B. Business empires (same channel as 7 since 30/11) | `[7. Doanh nghiệp]` | not settled (`企業の物語` to start from) | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 9. Old Japan 「…3選」 (goods rankings until 4/12/2026) | `[9. Đồ dùng]` | none on screen (`showa`) | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 10. Japan's mysteries, top 3 | `[8. Bí ẩn Nhật Bản top 3]` | none on screen (`nazo`) | 1.25, 0.05, 0.15 | a dark, quiet piece, 0.7 |
| 11. Crimes that shook Japan | `[13. Vụ án chấn động]` | the bar 日本を震撼させた事件 (`jiken`) | 1.25, 0.05, 0.15 | a dark, quiet piano, 0.7 |
| 12. Psychology explainers (channel 14; ghost stories until 1/12/2026) | `[14. Truyện kinh dị]` | the channel line 「心理のはなし」 (until the owner names it) | 1.25, 0.05, 0.15 | Satie, Gnossienne 1 (piano), 0.7 |
| 8. Films and stories | not settled | not settled | not settled | not settled |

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
  while working and ends on `jnews-done`. The kind numbers of this table are not the channel numbers: kind 2 is
  channel 3, kind 6 channel 4, kind 3 channel 5, kind 3B channel 6, kind 10 channel 8, kind 11 channel 13, kind 12
  channel 14.

### 1. The Japanese imperial family — CHANNEL 1
**Since 4/12/2026** (the section "The 14 channels after 4/12/2026"): channel 1 tells **the emperors of the past in a moment of danger, the Shōwa emperor and
the war years first** (127K, 75K, 2,326, 747 views); the Reiwa family under pressure (雅子さま, 愛子さま) is channel 7's,
those who left the family channel 13's, lists channel 14's. The rules below stand for what is left.
- **Must — the subject**: the Japanese imperial family only (owner, 25/11/2026: "Chat này vẫn chỉ làm hoàng gia
  nhật"; before, angry at a story of a singer: "mày làm hoàng gia nhật cơ mà"): 天皇家, 秋篠宮家, the princesses
  who left it, the emperors and empresses of the past; never a foreign royal family (channel 10 of
  `japan-remix-video-factory`) or a star.
- **Must — the frame is one of three, in turn** (owner, 26/11/2026: "hoàng gia nhật, hoàng gia anh vẫn phải có
  luật khung cụ thể, nhưng có thể thay đổi giữa các khung"; the set is Claude's, approved "oke ổn"): `"story"`
  (the old newspaper: a story of the past, old photographs), `"album"` (the family album: love, a couple, a mother
  and child), `"magazine"` (the weekly-magazine page: news of today, a statement, a press conference). Chosen by
  the story; never more than two videos in a row in the same frame. `"full"` and `"band"` are not used here (the
  looks of the biography and history kinds). Of the 39 videos to 26/11/2026, 35 are in `story`, and the videos
  over 100k views were made before `album` and `magazine` existed: with a week of numbers (common rule 30), see
  which frame draws.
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

### 2. Stars — CHANNEL 3
**Since 4/12/2026** (the section "The 14 channels after 4/12/2026"): channel 3 keeps the series **for deaths only**: 「〈name〉が亡くなって〈N〉年。」 and the
spouse or children living now (60K, 18K, 11K, 2,382 views; 356–560 when both of the couple are dead). A living star's
own "now" after an arrest, an illness, a retirement (the Kiyohara model below) is **channel 10's** (Người nổi tiếng C),
with the series rules below: those rules are channel 10's as much as channel 3's.
- **Must — the series 「〈name〉、〈event〉から〈N〉年後の今」 (owner, 1/12/2026; it wins over every older line of this
  block and over the eight points of "2 and 6" for this channel; channel 4 keeps them).** How it came: the owner asked
  for "cuộc sống của những nghệ sĩ thời xưa (đối tượng khán giả 40+) bây giờ thế nào", "kể cả là cuộc sống của những
  cặp đôi", and gave the example of a Vietnamese star of the past who ended up begging; then "muốn xây 1 series:
  cuộc sống của .... sau ... năm". Three trial scripts were turned down: 大原麗子 dying alone in 2009 ("ko hay"),
  堀ちえみ seven years after tongue cancer, a chain of press quotes ("đổi hẳn cách viết nhé", then "đổi người đi làm
  ơn"; and of the way it was written: "dò báo để lấy chất liệu thôi, k ai chép lại báo như m cả"). The fourth, 清原和博
  ten years after his arrest, was approved ("ổn đấy, cái này ổn hẳn luôn", then "ok lưu lại đi, dựng đi"):
  1. **The subject**: a Showa or Heisei star the audience of 40 and over knows at once (a singer, an actor, an idol, an
     athlete's life off the field), with one big event: an arrest, a grave illness, the death of a spouse, a
     retirement, a debt, a fall. A person alone or a couple or a family; the life since then must be known from the
     press of the last years.
  2. **The first line is the series title, said plainly**: 「〈event〉から〈N〉年。〈name〉の、その後の暮らしです。」 (the
     owner: "mở: sau xxx năm, cuộc sống của ... hoặc cuộc sống của xx sau xx năm"). Nothing before it.
  3. **The body: the event, then the life from then to now, in the order it happened** (owner: "thân bài kể về biến cố
     và cuộc sống đến bh"); the family (the spouse, the children) is the thread through it.
  4. **The press is material only: the script is told in our own words, as a story.** No chain of quotes and figures
     from the articles; one or two real words that hit hardest (a cry, a short line), no more. Every fact is true;
     the telling may be dramatised (common rule 9).
  5. **The end is a real scene of the last years** (in the model, Tokyo Dome calling his name), never a conclusion.
  6. 61–65 s, measured with `tools/readings.py` before a number is given.
- **The model** (63.6 s at 1.25, 15 sentences; `say`: 勝児 かつじ):
  覚醒剤で逮捕されてから10年。清原和博の、その後の暮らしです。2016年2月、甲子園の英雄は、自宅で逮捕されました。そのとき家
  には、もう妻も、二人の息子もいませんでした。本当の地獄は、保釈されてから始まります。重いうつ病に沈み、頭に浮かぶのは、死ぬ
  ことばかりでした。医師は、治ることはないが、回復はできると告げました。そのころ長男の正吾は、父の事件と両親の離婚で野球を
  嫌いになり、自分からバットを置いていました。それでも大学に入ると、父を元気にしたい一心で、6年ぶりにバットを握ります。2023
  年春には、次男の勝児が甲子園でヒットを打ち、ネット裏の父は、何度も拳を突き上げました。2024年9月、神宮球場。慶応の4番に
  座った正吾は、9回2アウトから、同点ホームランを放ちました。「見たか！」と、スタンドの父を指さします。父の目には、涙が浮かん
  でいました。そして2025年11月、東京ドーム。「背番号5、ファースト清原和博」。巨人を去って20年、その名前が、ふたたびドーム
  に響きました。「とんぼ」が流れ、スタンドから声が飛びます。「清原ーッ！」
  (Material: 文藝春秋PLUS 2020/06/10, TV東京 2024/09/25, デイリー 2023/03/21, 2024/09/29, 2025/11/23.)
- **What drew views (common rule 30; the owner's TikTok numbers of 2/12/2026, views / likes)**: `danjuro-mao` 60K / 513,
  `nakao-ikenami` 18K / 185, `saijo-hideki-8nen` 3,460 / 49 (on the day it was posted), `rikuryu` 2,519 / 241;
  against `nomura-sachiyo` 555, `kiki-uchida` 442, `sakamoto-kyu` 345 (`kiyohara-10nen` not posted yet). Claude's
  reading, told to the owner: **the three that drew views open on 「〈name〉が亡くなって〈N〉年。」 and tell the life of
  someone still living** (a husband who has not remarried and a 12-year-old daughter's answer; a wife who tells his last
  days; a wife and three children, a son singing his father's song), with something they said or did in the last two
  years; the three without views are about people who are all dead (Nomura and his wife, Kiki and Uchida, Sakamoto Kyu
  dead since 1985), open on a fact of the past (a court case, a record in America, a death after a death), and end on a
  death or a narrator's conclusion. So for this series: **the "now" is a living spouse or child, in the press of the
  last years**; the end is their scene, never the death. The frame did not decide (`album`, `full`, `band` all drew).
- **Must — the subject**: the love and married life of famous Japanese people — Showa stars, actors, singers,
  athletes: couples, a marriage, a loss, a promise kept (the growth plan the owner accepted on 25/11/2026: "Ok từ
  ngày mai hãy cải thiện"; the kind of story that drew views, `masako-rikon`). No beauty tips, backstage gossip
  or gossip lists (another channel, if the owner opens one).
- **Must — the music**: the owner's flute (above).
- **Must — the script** (owner, 29/11/2026; the steps above were followed, the owner said "Ổn" of the trial script and
  "Đẩy cho nhánh A"). This kind is **branch A of the famous-people topic**: the story of a couple or a family of
  famous people, told round one moment; branch B is a whole life (block 6), and a story stands in one branch only.
  - **Inside branch A the subject is free; only the writing is ruled.** Claude had proposed to keep to love stories
    and to put couples in the news with a happy ending first, and the owner refused: "Ko thể nào, có thể làm cả bi
    kịch v...v.v chứ, đừng ép nội dung, ép cách viết thôi". A love, a marriage, a loss, a tragedy may all be told.
  - **The writing: the eight points of "2 and 6" above, and the nine script rules of block 1 (the imperial family)
    with two changes** (owner, 30/11/2026; the three videos with views do both):
    - **a second line after the first is allowed when it says what the video will show** (「妻の池波志乃が明かした
      最期の姿に、涙する人が後を絶ちません。」, 「父の再婚について聞かれた、12歳の娘の答えに、多くの人が胸を打たれま
      した。」); a reaction of the public in it is a real one a press article reports. A second line that only
      teases, with nothing in it (「それでもお二人は、その日の予定を、一つも変えませんでした。」), stays forbidden;
    - **a short narrator's line that leads into a real line is allowed** (「池波はこう明かしています。」,
      「弔辞の中で、松井は明かします。」). A narrator's sentence that explains, concludes or only carries the story
      on stays forbidden.
    The last sentence follows point 6 of "2 and 6".
  - **The models**: the three videos with views, `2026-11-24-nakao-ikenami`, `2026-11-26-danjuro-mao`,
    `2026-11-24-rikuryu` (their scripts are in `stories/`). The trial script of 29/11/2026 below was written before
    the points of 30/11/2026 and still stands as an example of the nine rules.
  - **The trial script of 29/11/2026** (63.4 s by `tools/readings.py`, 15 sentences; not built as a video yet, and its
    story is free to be made): 内田裕也が勝手に出した離婚届を、樹木希林は裁判で取り消させました。結婚して間もなく、
    夫は酒に酔っては暴れ、わずか1年半で家を出ていきます。そして結婚から8年後、妻に黙って、役所に離婚届を出しました。
    樹木希林は裁判を起こし、その離婚を無効にさせます。一人娘の也哉子さんは、母を問い詰めました。「なぜ、こんな関係を
    続けるの」。母は平然と答えます。「だってお父さんには、ひとかけらの純なものがあるから」。二人が顔を合わせるのは、
    年にほんの数回。それでも、71歳の夫が逮捕されたとき、カメラの前で頭を下げたのは、妻でした。2018年。全身をがんに
    冒された樹木希林は、最期に、夫に会いたがります。75歳で息を引き取った妻の葬儀。喪主の席には、車いすの夫が座って
    いました。その前で娘は、若い日の父が母に送った手紙を読み上げます。手紙は、自分の夢と賭けごとで苦労をかけている
    ことを詫び、こう結ばれていました。「メシ、この野郎、てめぇ。でも、本当に心から愛しています」。その半年後、内田裕也は、
    あとを追うように亡くなります。40年以上、別々に暮らした二人は、いま、同じ墓に眠っています。 (From memory, not
    checked again, so for the caption's ※ note when it is made: the letter's last line and its apology, the wheelchair,
    the shared grave, the arrest at 71 and her apology, the daughter's question and its answer, his death half a year
    later.)
  - **What the look at the batch of 28/11 found**: `sakamoto-kyu` opened on two facts everyone knows, then a vague
    teaser (「残された妻は、夫の歌に、もう一度救われることになります。」), a telling by dates, a turn told without
    its words (「スタッフの言葉に心を動かされたのです」) and a narrator's conclusion as the last line; in the `album`
    frame the photograph takes the top third of the screen and the first one stands for 5 s. `amuro-namie` is a
    summary of a career: more than half of its 16 sentences are ages, figures and records. `rikuryu`, the most viewed
    of the kind: a hook that leaves a question, 18 short sentences each an act or a line, a turn in every scene, a
    picture as the last line.
- **To start from**: the owner's model script (Takeuchi Yuko's widower, in "When the owner sends an original
  video"); what people said on SNS only as a press article reports it; any of the five frames, by the pictures
  (`full` for tall, sharp modern photographs, `album` for a couple or a family looked back on, `magazine` for a
  statement), and when two fit as well, the one the last video did not use; the first picture the most striking
  face of the story, moving from the first frame (with `fx` the engine shows the hook from the very first frame,
  larger when it is short).
- **The growth plan** (25/11/2026, after videos without views; the causes Claude gave: a weak first two seconds, a
  machine voice, one channel mixing every topic, a mass-produced look). Posting is the owner's side: one or two
  videos a day at 19–21 h Japan time, about 20 videos before judging, never delete a video. With the week's
  numbers (common rule 30): 0–50 views a video points at the channel (settings, re-uploads, VPN), a few hundred
  that stop at the videos. The owner refused shorter test videos (25/11/2026, angry: "Sao lại 36s. Video k đc
  dưới 60s cơ mà").
- **What drew views** (common rule 30; owner, 29/11/2026, sending the TikTok copy of `2026-11-24-rikuryu`, issue
  #65: "Vidoe này có nhiều lượt xem nhất" — no numbers yet). What that video has, against the videos made after it:
  - **a couple in the news now, with a happy ending**: Olympic gold in 2/2026, the engagement in 8/2026; young
    athletes the whole country cheered for. (Claude wrote here on 29/11/2026 that the videos after it, mostly a death
    or a loss told years later, drew no views. Wrong: on 30/11/2026 the owner showed the three videos of the kind
    with views, `rikuryu`, `2026-11-24-nakao-ikenami` and `2026-11-26-danjuro-mao`, two of them about a death.
    What the three share is in "2 and 6" above.)
  - **a hook that promises a reveal**: 「「戦友」と呼び合ってきたりくりゅうの二人が、ついに本当の関係を明かしました。」
    (34 characters, the nickname everyone knows, a question the viewer wants answered);
  - **an underdog arc with a turn in every scene**: near retirement at 26, a part-time job → a chance meeting
    (「雷が落ちた」) → 5th place and tears → her line 「璃来が龍一くんのために滑るね」 → gold → the press conference
    that held back → the engagement → the proposal on the rink where they first met → a light last detail (the ring
    stuck at the knuckle, both laughing);
  - **the look**: `full`, tall sharp modern photographs, faces large, 24 pictures in 69 s (a new one about every
    3 s); 青山龍星 and the gentle piano (`Chopin Nocturne`), made before the flute and もち子さん.
  Settle what draws views with the week's numbers (views, viewed vs swiped away, average % viewed) of the three
  videos with views and 3–4 others.
- Its issues: `python tools/video_issue.py 3 …` (title `[3. Người nổi tiếng A] …`), never kind 1's `[1. Hoàng gia Nhật]`.

### 3. History — CHANNEL 5
**Since 4/12/2026** (the section "The 14 channels after 4/12/2026"): **only names everyone knows** (秀吉, 信長, 家康, 信玄, 謙信, 政宗…), the huge numbers in the
first line: 小田原征伐 drew 14K, the lesser-known 真田昌幸, 竹中半兵衛 and the saying 「敵に塩を送る」 155–267.
This kind is **branch A of the history topic**: battles and the people in them. Branch B, everyday life in the Edo
period, is another channel (block 3B); a story stands in one branch only.
- **Must**: the first picture is a drama still or a fine photograph, never an old painting (owner, 24/11/2026,
  angry: "cái hook mở đầu quan trọng nhất mà lại để cái tranh cổ rõ xấu"); the gentle piano (above).
- **Must — the script** (owner, 30/11/2026: "ổn rồi, đẩy luật lịch sử lên"; the owner's steps were followed: the
  owner sent the views of five videos, 1,851 for `2026-11-28-odawara` against 156–403 for `shingen-top3`,
  `yukimura-osaka`, `nobunaga-top3` and `ieyasu`, though `odawara` was posted last; two trial scripts were
  corrected and approved). These win over every older line of this block about the script:
  1. **One story, told as "how was it done"**: why it looked impossible → the trick or the turn → what came of it
     (`odawara`: a castle even 謙信 and 信玄 could not take → a stone castle built in about 80 days and shown all at
     once → the endless council inside → surrender). **No more "top 3"** (they ran 107–137 s and drew fewer views);
     no life told age by age (`ieyasu`: one sentence for each age, the fewest views).
  2. **The first line is one plain statement**: the name everyone knows, with numbers or a concrete contrast that
     promise the "how" (「豊臣秀吉は、二十二万の大軍で、百年続いた北条家をわずか百日で降伏させました。」). It names
     who, where and what. Never a riddle or wordplay (owner, of 「…和睦の約束の、たった一文字で丸裸にしました。」:
     "ko ổn, nhất là câu mồi này"; a trick that needs the kanji to be seen, such as 惣 = すべて, is lost when heard),
     and never a thing left unnamed (owner, of 「…力で落とせなかった城を、湖の中に閉じ込めました。」: "đã bảo k dụ
     bằng những câu k cụ thể, k biết nhắc tới gì kiểu này mà"). Before a script is shown, ask as a Japanese viewer:
     do I understand it, would I stay, do I already know the answer.
  3. **Every scene has one surprising, concrete detail** (a figure, a thing, a place: the 9 km wall, the castle
     that appeared overnight, the tea chest smashed by a cannonball). No dates for their own sake; few names the
     audience does not know.
  4. **A link to today when the story has one**: a word still used (小田原評定), a place people know (Edo), a thing
     still there (the Toyotomi stone wall shown again in 2025). Never forced.
  5. **Told in the order it happened**; the end is the last turn or the link to today, never a narrator's
     conclusion (`yukimura-osaka` ended on 「…今も語り継がれているのです。」).
  6. **Legends and traditional accounts may be told**; where historians now disagree, the caption says so in a ※
     note (common rule 10).
  7. **Every history video is made in the `jidai` frame** (since 30/11/2026, the must below; until then a story full
     of figures went to `slide` with `points`, as `odawara`, and a story with one deciding scene to `band`). A
     figure the story turns on goes into the scene's headline or its `value`.
  8. **61–65 s, measured** with `tools/readings.py` before a number is given.
- **The models**: the video `2026-11-28-odawara`, and two trial scripts approved on 30/11/2026, not built yet (their
  stories are free to be made; every line to be checked against its source before the build, the ※ notes named):
  - **大坂の陣, `slide`** (64.0 s at 1.25, 16 sentences; `say` おおさかじょう in the first line):
    二十万の大軍で囲んでも落ちなかった大坂城を、徳川家康は、和睦からわずか半年足らずで攻め落としました。1614年の冬、
    徳川方は、豊臣秀頼と母・淀殿がこもる大坂城を囲みます。秀吉が築いた城は、何重もの堀に守られていました。真田幸村の
    守る真田丸に攻めかかった徳川軍は、多くの兵を失います。そこで家康は、西洋から手に入れた大砲を、城に撃ち込ませ
    ました。その一発が、淀殿の部屋の茶だんすを打ち砕きます。おびえた淀殿は、和睦を受け入れます。和睦の条件のひとつ
    が、城のいちばん外の堀を埋めること。ところが徳川方は、内側の堀まで、一気に埋めてしまいます。大坂城に残ったのは、
    堀のない本丸だけでした。翌年の夏、家康はふたたび大坂城に攻め寄せます。堀のない城ではもう守れず、豊臣方は城の外へ
    打って出るしかありません。真田幸村は家康の本陣まで斬り込みますが、討ち死にします。大坂城は燃え落ち、秀頼と淀殿は
    自害しました。徳川は、豊臣の城を覆い隠すように、その上に新しい大阪城を築きます。去年の春、その地下に眠っていた
    豊臣の石垣が、四百十年ぶりに、人々の前に姿を見せました。
    (※ notes: the cannonball in Yodo-dono's room is a traditional account; historians now think the inner moats were
    filled as the treaty said. The 豊臣石垣館 opened on 1/4/2025.)
  - **備中高松城の水攻め, `band`** (63.4 s at 1.25, 13 sentences):
    豊臣秀吉が、12日で築いた堤防で、岡山の高松城を水攻めにすると、城主は、小舟の上で腹を切りました。1582年、織田信長
    の命令で、秀吉は毛利方の備中高松城を攻めます。城のまわりは深い沼で、兵も馬も近づけず、ひと月攻めても落ちません。
    そこで秀吉は、近くの村人たちにも土を運ばせ、城を囲む長い堤防を築かせました。梅雨の雨が流れ込み、城はたちまち、
    湖に浮かぶ島になりました。助けに来た毛利の大軍も、湖を前に、手が出せません。そのさなか、京都から知らせが届きます。
    主君・信長が、本能寺で討たれたのです。秀吉は信長の死を隠し、和睦を急ぎます。条件は、城主・清水宗治の命と引き換え
    に、城の兵を助けること。6月4日、白い着物の宗治は、小舟で湖へこぎ出し、能の『誓願寺』を舞ってから、腹を切りました。
    残した歌は、「浮世をば、今こそ渡れ、武士の、名を高松の、苔に残して」。その2日後、秀吉は、京都へ向けて兵を返しまし
    た。1985年の梅雨、大雨で城跡のまわりが水につかり、あの湖が、403年ぶりに姿を現しました。
    (※ notes: the 12 days and the length of the dike are the old accounts, some historians think it was far shorter;
    the 1985 flood looked like the old lake, though the river did not break its banks.)
- **One story a video** (61–65 s since 26/11/2026; the earlier videos ran 63–138 s).
- **Must — three frames for three kinds of content** (owner, 27/11/2026: "chốt 3 khung cho 3 loại nội dung"):
  - **a battle, two sides against each other** → `band` with a `masthead`, no narrator (`sekigahara`,
    `okehazama`; the "top 3" videos `shingen-top3` and `nobunaga-top3` were made in it, and are not made any more
    since 30/11/2026);
  - **the story of one person** (a life, a turn of a life) → `band` with the samurai narrator (`"host": {"name":
    "samurai", …}`; `hideyoshi`, `mitsuhide`; `ieyasu` of 27/11 was made before this rule, without it);
  - **a video full of figures** (troops, guns, the dead, the years) → `"slide"` with `"points"` in its scenes
    (`nagashino`, the trial approved on 27/11/2026). The hook there is printed smaller than the yellow title of the
    battle (owner: "cho chữ hook nhỏ lại, chữ tên trận để to").
  Say in the issue which of the three and why (one line).
  **Since 28/11/2026 two of them** (owner: "làm 2 loại, bỏ loại 2 đi"): the samurai narrator kind is dropped; the
  history videos are battles (`band`) and videos full of figures (`slide`), and the samurai stays in
  `stories/media/host/samurai/` unused unless the owner brings it back.
  **Since 30/11/2026 one frame, `jidai`, for every history video** (the must below): `band` and `slide` stay in the
  engine for the videos made in them and for other kinds.
- **Must — the frame and the pictures** (owner, 30/11/2026: "khung của phần lịch sử khá là k ổn, cả phần trình bày
  và text cũng k ổn, đề xuất cách mới, làm thử video 15s"; of the trial `2026-11-30-thu-jidai-takamatsu`, issue #112:
  "ổn, đẩy cách làm hình lên luôn đi"). What was wrong with the old ones (seen on `odawara` and `itsukushima`): the
  picture took a tenth of the screen in `slide`'s window and a wide band in `band`; a tall scroll put whole in a wide
  box left its people tiny; a modern boat race stood for Motonari's crossing of 1555; a drama still cut out on white
  and a print full of text; one man shown by two actors and a portrait; old portraits too dark and small to show a
  face; the text small, thin and pale gold.
  - **`"style": "jidai"`** (`news/render.py`): a black bar at the top with the `masthead` (the battle or the story,
    12 characters at most) in big white type over a red rule, low enough to stay clear of the app's tabs; the picture
    under it across the whole width (1080×1180), nothing beside it, its foot darkened; the scene's `era` in a red tag
    at the top left of the picture; the headline at the foot of the picture in big type, its first row white, its
    second yellow, with a dark outline; the captions in big white gothic type with a dark outline on the black under
    the picture, pale until the voice reaches them; the hook in big yellow type from the foot of the picture onto the
    black under it. Every scene carries a two-row headline (6–8 characters a row) and an `era`.
  - **Every picture fills the frame**: no `"fit": "contain"` except for a document the line is about; a tall scroll
    or portrait is framed on the face (`focus`), a wide print or folding screen is cut to the part the line names.
  - **One face for one person in the whole video**: the same actor of one drama (Hideyoshi = Ikematsu Sōsuke in
    `豊臣兄弟！`, in the library `toyotomi-hideyoshi`), or the same portrait; never two actors, or an actor and a portrait.
  - **The right era**: no photograph of today for an event of the past; a place today only for a line about today
    (often the last one).
  - **Clean and sharp**: no cut-out on a white ground, no print crowded with writing, no small blurred copy; a
    three-sheet print is cut inside one sheet, so that the white seams between the sheets do not show (the last
    picture of the trial showed them).
  - **Old paintings and prints only when in colour, sharp, with their people large enough to see**; the first picture
    is still a drama still or a fine photograph (the must above).
  - **Faces stand above the text**: the headline and the hook lie on the foot of the picture, so a face ends above
    its lower third (the preview warns of a face under them).
- **To start from**:
  - the `masthead` (a big title of at most 9 characters, the battle or the person; owner, 24/11/2026: "lịch sử dựng
    dạng này đẹp hơn, vì mình toàn tìm đc ảnh ngang");
  - **drama stills first** (owner, 24/11/2026: "nên dùng nhiều hình ảnh phim ảnh hơn"): the people of a history
    story are shown mostly by stills of one taiga drama (one face per person for the whole video: Nobunaga = Oguri
    Shun in `豊臣兄弟！`, Yukimura = Sakai Masato in `真田丸`), found through the press galleries of the episode
    (`page:` of a cinematoday / thetv gallery, `web:<drama> <episode> 場面写真`); two or three real pictures (the
    place today, the real portrait) keep it true;
  - **more old paintings, fewer drama stills** (owner, 27/11/2026, told that the stills of NHK or a film company can
    bring a copyright strike on YouTube: "ok, tăng ảnh tranh cổ, từ video sau thôi"): from the video after
    `nagashino`, the scenes in the middle lean on old pictures free of rights (folding screens such as 長篠合戦図屏風,
    ukiyo-e of Kuniyoshi and Yoshitoshi, the old portraits; `wiki:` and Commons, `jps:`) and on the places today; a
    few drama stills remain where a face must be shown, the first picture still a drama still or a fine photograph
    (the must above);
  - **People on screen, always** (owner, 28/11/2026, of the first cut of `itsukushima`, which opened on the torii in
    the sea and showed mostly maps, prints of the shrine and places: "ảnh người đâu, hook cái cánh cửa…"): the hook
    is the face of the main person (a drama still), and nearly every scene shows a person (a drama still, a portrait,
    an ukiyo-e of the warrior); a place, a map or a wall only for a line that is about it, never several scenes of
    them in a row. A drama still as large as the face itself can be widened with its own blurred copy around it
    (`stories/media/2026-11-28-itsukushima/hook-motonari-frame.jpg`) so that the push-in keeps the whole face;
  - a hook with the name everyone knows and a number or a contrast (「二十七歳の織田信長は、わずか二千の兵で、
    二万五千の大軍を打ち破りました。」).
- The seal by the period of the story: `戦国の物語` / `江戸の物語`.

### 3B. Everyday life in the Edo period (history, branch B) — STOPPED 4/12/2026 (was channel 6)
**Stopped on 4/12/2026** (the section "The 14 channels after 4/12/2026"; its videos drew 114–516): channel 6 (Lịch sử B) now tells true stories of the war
and the years after it, a new format with no rules yet. This block is the record of the Edo videos.
This kind is **branch B of the history topic** (branch A, battles and the people in them, is block 3; a story stands
in one branch only). Its rules were set on 30/11/2026 by the owner's steps (owner, of the first video, not posted yet:
"chưa đăng nên k biết có view k, cứ cải thiện trc đi"; of the trial script below: "ok đc, chốt kênh này"). They win
over the lines about this kind in the plan section above, which tell how the first video was made.
What the look at the first video (`2026-11-29-edo-yoigoshi`, issue #109) found: a first line that only promised
(「…本当の一日の家計が、二百年前の記録に残っています。」); eight sums of money, a budget read out; a narrator's
explaining and bridging lines (「かけそば一杯が十六文の時代ですから…」, 「記録は、こう結ばれています。」) and a
narrator's conclusion as the end; in the pictures, the headline across the middle of prints with people there, Meiji
photographs standing for Edo, museum reconstructions with a modern sky, prints with handwriting, the hawker shown as
two different men, a soft black-and-white first picture. Kept from it: one person's day told in order, the real words
of the record.
- **Must — the script**:
  1. **One story of ordinary life in Edo**: a food, a custom, a trade, or one person's day, told as a story with a
     "why", never a list of facts about Edo.
  2. **The first line is one plain statement** naming who and what, with an everyday figure or a contrast
     (「白いご飯を一日五合も食べた江戸の人々は、「江戸わずらい」という病に苦しみました。」); never a riddle or a vague
     promise.
  3. **Told in order; every scene a thing one can see** (cold rice eaten at noon and at night, swollen legs); two or
     three figures in the whole video at most.
  4. **From the records of the time or trusted sources**, with the words or sayings of the people of the time when
     there are (「江戸の土が合わないのだ」); what historians doubt goes in a ※ note of the caption (common rule 10).
  5. **A link to today when the story has one**, never forced.
  6. **The end is a small, concrete, surprising detail** (the shōgun who loved sweets: 30 of his 31 teeth decayed),
     never a narrator's conclusion or an explaining line.
  7. 61–65 s, measured with `tools/readings.py` before a number is given.
- **Must — the pictures**: Edo prints in colour and sharp; AI pictures for unnamed townspeople, streets and houses
  (common rule 14, with its ※ note); no Meiji photograph standing for Edo; no museum reconstruction with a modern
  background; no print crowded with writing; one main person shown the same way through the video; no scan of a
  book page with its ruler, colour chart or facing page (cut the print out first: `stories/media/<story>/<name>.jpg`
  with its `.credit.txt` and a `file:` search, one more push at stage `find` before the render).
- **Must — the frame: `band` with `"fx": {"gentle": true}`** (owner, 3/12/2026, of the first cut of
  `2026-12-02-doyo-unagi` in `full`: "mất ảnh nhiều quá, kiểu do m cắt khung 16:9 xong m còn zoom vào nên cảm giác ảnh
  bị mất quá nhiều ấy"; shown the same pictures in `full` and in `band` side by side: "hàng dưới ổn hơn đó, dựng
  lại"). The picture stands in the wide band across the middle (1080×780), nearly whole, with no text on it; the
  `masthead` (the subject, at most 9 characters: 「土用丑の日」) at the top, the headline and the captions under the
  band. `"gentle"` (`news/render.py`) keeps the moves small: a push-in or pull-back of about a tenth, a short pan, so
  that the picture is seen to move without losing its edges. A print much wider than the band (about 2:1) is shown
  whole (`"fit": "contain"`, `push-in`) rather than panned, so that the people at its edges are not cut. The first
  videos (#109, #128, #137) were made in `full`, where the picture was cut to 9:16 and zoomed by a quarter or more.
- **The settings**: the frame above, so that the two history channels differ clearly (branch A is `jidai`);
  `"kicker": "江戸の暮らし"`, each scene's `era` the time or the place; pace 1.25 / 0.05 / 0.15, `"voice": 2.4`, the
  gentle piano at 0.7; the issue opened with `python tools/video_issue.py 6 …` (title `[6. Lịch sử B] <Japanese title> —
  <Vietnamese idea>`, `jnews-busy` while working, `jnews-done` after).
- **The model** (the trial script approved on 30/11/2026, 63.9 s at 1.25, 13 sentences; not built yet, its story is
  free to be made; `say`: お米 おこめ, 米の値段 こめのねだん, ビタミンB1 ビタミンビーワン):
  白いご飯を一日五合も食べた江戸の人々は、「江戸わずらい」という病に苦しみました。元禄のころから、江戸では、ぬかを
  削り落とした真っ白なお米が、町人の食卓にまで広がります。一方、田舎では、まだ玄米や麦を混ぜたご飯が当たり前でした。
  江戸っ子は、おかずを削ってでも白いご飯を選び、朝に一日分を炊いて、昼も夜も冷やご飯をかき込みます。ところが、参勤
  交代の侍や、地方から出てきた商人たちが、江戸で暮らすうちに、足がむくみ、しびれ、体がだるくなっていきます。それが、
  故郷に帰ると、すっかり治ってしまうのです。人々は、「江戸の土が合わないのだ」と言い合いました。米の値段が下がり、
  誰もが白いご飯をおなかいっぱい食べられた年ほど、この病は広がりました。医者たちは、白いご飯の代わりに、麦飯やそば、
  小豆を食べさせて治しました。白いお米からは、体に欠かせないビタミンB1が、ぬかと一緒に削り落とされていたのです。
  1866年、14代将軍・徳川家茂は、足がむくんで座ることもできなくなり、21歳で亡くなります。命を奪ったのも、江戸わずら
  いでした。甘いものが大好きだった将軍の歯は、残っていた31本のうち、30本が虫歯でした。
  (For the ※ notes: 「一日五合」 is the figure of popular accounts; the 30 decayed teeth of 31 come from the study of
  his remains, read in retellings; Iemochi's death is taken to be 脚気衝心.)
- **What drew views** (common rule 30; owner, 2/12/2026: "t thấy có ng xem video bệnh ăn cơm trắng rồi"; no numbers
  yet): `2026-12-01-edo-wazurai` (#128), the model above made into a video (63.6 s, `full`). What it has: a thing every
  viewer eats today (white rice) turned into a disease with a name of its own (江戸わずらい); a riddle of the time told
  as people lived it (ill in Edo, well again at home, 「江戸の土が合わないのだ」) and its answer (vitamin B1 gone with the
  bran); a famous person's surprising, physical detail as the last line (the shōgun's 30 decayed teeth of 31).
- **A trial in another form, not taken up** (2/12/2026): after three Vietnamese talking-head shorts the owner sent (a
  world-history anecdote and a one-line lesson), one video was made in that form, `2026-12-02-diogenes` (#142,
  Alexander and Diogenes, 63.0 s), in the frame `"style": "square"` made for it (the quote fixed at the top, the
  picture in a 1:1 square on its own blurred copy, the captions under it; it stays in the engine). The same day the
  owner kept the channel as it was: "kênh lịch sử B này khả năng vẫn làm như cũ đc". The rules above stand; no rule
  of the trial was written.

### 4 and 5. Hidden rules and traditional life; the truth behind places and haunting real photographs — NOT A CHANNEL
- "Luật ngầm & Đời sống truyền thống Nhật Bản" (seal `日本の掟`) and "Sự thật đằng sau những địa danh & bức ảnh
  thật gây ám ảnh" (seal `あの場所の真実`). One video each so far (`sumo-banzuke`, `nagoro-kakashi`, 21/11/2026,
  in the `history` frame). Still made: that is Claude's reading of the owner's "có" of 26/11/2026; if the owner
  says otherwise, they are paused.
- No rules of their own yet: the common rules and the row of the table. What else they need is asked of the
  owner, never borrowed from another kind (common rule 4).

### 6. Famous people's moving moments (until 2/12/2026: biographies, `ts`) — CHANNEL 4
**Since 4/12/2026** (the section "The 14 channels after 4/12/2026"): the writing of 2/12 below stays, **the subject narrows to comedians and TV legends**
(志村けん, 明石家さんま, タモリ, ドリフ, 桂歌丸…): the moving-moment shorts of millions found on Japanese YouTube are all
about comedians, and our three (an actor, a film star, a manga artist) drew 114–120. A trial script on a comedian is
shown to the owner before the next video.
This kind is **branch B of the famous-people topic** (branch A, block 2, is the series 「…から〈N〉年後の今」; a story
stands in one branch only). **Since 2/12/2026 a video tells one moment, not a whole life.** How it came: the owner
showed the channel's TikTok numbers (the two videos made under the whole-life rule, `takakura-haha` 92 views and
`yanase-anpanman` 114: "kênh này có vẻ k ổn lắm"), turned down two trial series ("thật sự là k có loại nào hay"), and
asked Claude to look at Japanese YouTube ("tìm kiếm trên youtube nhật xem họ đang làm như nào"); of the proposal below
and its trial script: "ok đc, viết thử kịch bản", "nội dung ổn, viết cho cuốn hơn", "ok dựng". **The rules of
2/12/2026 win over every older line of this block and over the eight points of "2 and 6" where they differ** (point 4,
the order: here the first moment, then where it began, then what came of it).
- **What the look at YouTube found** (2/12/2026, Shorts in Japanese by views): a whole life of one person draws almost
  nothing (「…の生涯」, 「偉人伝」: 4–9 views; the channel 人生の奥付, a Showa star's life and marriage, mostly 10–60
  thousand). What draws is 「感動する話」, **one moving moment of a famous person**: four or five channels of 70–90
  thousand subscribers (ピヨの芸能感動話, 蘇る芸能人感動エピソード, ハリーの芸人感動雑学, 感動エピソード【感動図書館】), their
  shorts at hundreds of thousands to millions of views (「さんまの一言で柳原可奈子が涙を流した理由」 10.1M,
  「杉良太郎…ベトナムで言われたことがキッカケで里親に」 2.5M, 「志村けんが感動した、やしきたかじんの気遣い」 1.5M,
  「やなせたかし文通をしていた相手が奇跡を起こす」 1.5M, 「志村けんを翻意させた高倉健の本質を見る目」 0.56M). Each tells one
  line or one act of a famous person toward someone else, its title the question 「…した理由」. Lists (「〇〇な芸能人
  3選」) draw too but lean to gossip; 「〇〇 知られざる晩年!」 is too close to channel 3's series.
- **Must — the writing (2/12/2026)**:
  1. **One real moment of a famous person the audience of 40 and over knows**: one line they said or one act they
     did toward another person (a reporter, a colleague, a fan, a parent). A known story may be told (the
     YouTube channels told this one too): the telling is ours.
  2. **The first line is that moment, ending on its tension** (the question put to the person); the answer comes in
     the next line, within the first seconds. Never a line that sets the scene again after it (Claude's first draft
     did, and was asked to be "cuốn hơn").
  3. **The person's own words carry the video**: three or four real lines from interviews, books or TV, quoted as
     said. A line that shows the person human is welcome (「まあ、修行が足りないね」); a line said as a pause before
     the punch may stand alone (「でも、ひとつ付け加えていいですか」).
  4. **Then why: where it began**, one earlier scene with the person's own words (the boy of 15 and the old people
     putting their hands together), and what came of it, in order; few figures.
  5. **The end is a picture that comes back to the first moment with something new** (the same curry, thirteen
     years on, at 79, in Noto); never a conclusion.
  6. 61–65 s, measured with `tools/readings.py`; what rests on one report or an estimate goes in a ※ note.
- **The model** (the trial script approved on 2/12/2026, 63.7 s at 1.3, 13 sentences; the first video,
  `2026-12-02-sugi-baimei`; sources: BuzzFeed Japan 2020/01/01 「もちろん売名だよ」超大物俳優の痛快すぎる福祉論,
  日刊ゲンダイ 2024/01/24; ※ notes: 40億円 is the press's estimate, the date of the 外務省 official's question is not
  known): 震災の避難所でカレーを配っていた杉良太郎に、テレビの記者が聞きました。「それってやっぱり、売名ですか？」
  杉は、すぐに言い返しました。「もちろん売名だよ。売名に決まってるじゃないか」。のちに杉は、こう振り返っています。
  「本当は相手にしない方がいいんだけど、売り言葉に買い言葉で。まあ、修行が足りないね」。外務省の高官に聞かれたとき
  も、「もちろん売名です」と答えて、こう続けました。「でも、ひとつ付け加えていいですか」。「あなた、私がやってきた
  こと全部やってから、もういっぺん同じ質問をしてくれますか」。杉が初めて人のために動いたのは、15歳のときでした。
  当時は高価だったテレビの、一番安い白黒を買って、家族に捨てられた人も多い養老院へ届けます。すると、お年寄りたちが
  ベッドの上に正座して、15歳の少年に手を合わせたのです。「手を合わせるっていうのは、普通は神や仏だけでしょ。人間に
  手を合わせるところなんて、見たことがなかったわけです」。その日から60年あまり、杉は刑務所を回り、ベトナムの孤児
  たちの里親になり、つぎ込んだお金は40億円を超えます。2024年の元日、能登半島を大きな地震が襲いました。避難先で包丁を
  握り、自分の畑で採れた野菜でカレーを作っていたのは、79歳の杉良太郎でした。

What follows was written for the whole-life videos (24/11–1/12/2026); the subject, the pace, the music and the length
still hold, the thread and its models do not.
- **Must — the subject: famous people, never a royal** (owner, 1/12/2026, told that the kind's first video was about
  the emperor: "vô lí, kênh này làm ng nổi tiếng, sao lại có thiên hoàng"): actors, singers, comedians, athletes,
  manga artists, writers and the like whom the Japanese audience loves; never the Japanese imperial family (channel 1)
  nor a foreign royal family (channel 2, `japan-remix-video-factory`). The video `2026-11-24-naruhito-oyamoto` (#66)
  was made before the channels were set: it stands in the imperial family's table of `DA-LAM.md`, not this channel's.
- **Must — one thread through the life** (owner, 30/11/2026: "đc, đẩy 2 luật lên đi"). The rule of 24/11/2026,
  "four or five turns of the life, a sentence each, from childhood to fame", made every draft a list (the four
  志村けん drafts of 29–30/11/2026). Now:
  - **a whole life is told through one thread**: one bond (a master and a pupil, a parent and a child) or one
    passion, followed from where it begins to its end;
  - **the first line is the strongest real moment of that thread**, often near the end of the life (a line at a
    funeral, a diary page in a hospital room); then the story goes back to where the thread began and is told in
    order;
  - **childhood only when the thread begins there**;
  - the last line answers the first (point 6 of "2 and 6").
- **The models** (trial scripts measured with `tools/readings.py` at 1.3, not built as videos yet; their stories are
  free to be made; every line and figure to be checked against its article before the build, because they were
  read through search results only):
  - **松井秀喜, the thread of master and pupil** (64.1 s, 14 sentences): 長嶋茂雄の葬儀で、松井秀喜は、弔辞の最初に
    こう語りかけました。「監督、きょうは素振りないですよね？」1992年、ドラフトのくじで18歳の松井を引き当てたのは、
    監督の長嶋でした。監督は、「君は巨人の星だ」と書いた色紙を贈ります。それから、明かりを消した部屋で、監督がバット
    の音だけを聞く、二人きりの素振りが始まります。2001年、監督が退任を発表した日も、二人はバットを振りました。
    「振っている途中、涙が止まりませんでした。これが最後の素振りになると思ったからです」。翌年、松井はアメリカへ渡り
    ます。それでも監督は、国際電話で、松井のバットの音を聞きました。2025年6月、長嶋茂雄は亡くなります。弔辞の中で、
    松井は明かします。「日本に帰ってくるたび、監督にごあいさつに行くと、監督の言いたそうなことを、言おうとするのに
    言わない。でも、その気持ちはいつも受け取っておりました」。そして、こう結びました。「私は長嶋茂雄から逃げられ
    ません。これからもそうです。それが私の幸せです」。1年半後、松井秀喜は、巨人の監督になりました。背番号は、長嶋が
    初めて監督になったときと同じ、90。天国の師匠からの言葉を聞かれ、松井は笑いました。「『遅いよ』じゃないですかね」。
    (色紙 is read いろがみ: write `say` しきし. For the caption's ※ note: the telephone is the account of a team
    scorer, 三井康浩; that Nagashima wished Matsui to manage the Giants is the press's, not Matsui's words.)
  - **手塚治虫, the thread of the work he loved** (63.8 s, 15 sentences): 手塚治虫が、亡くなる3週間前に病室の日記に
    書いたのは、「今日、すばらしいアイデアを思いついた！」でした。医学生だった手塚は、医者になるか、漫画家になるかで
    迷い、母に相談します。母は、どちらが好きなのかと聞き、漫画だと答えた息子に言いました。「じゃあ、漫画家になり
    なさい」。医師の免許を取ってからも、手塚は漫画を描き続け、『鉄腕アトム』と『ブラック・ジャック』を生みます。
    1988年、手塚の胃に、がんが見つかります。けれど本人には、がんだとは知らされませんでした。入院してからも、手塚は
    病室で連載を描き続けます。病室の日記には、毎日の体の具合と、新しい作品のアイデアが、書き連ねられていきました。
    1月15日の日記に書いたのが、最後のアイデアでした。がんを告げられた患者が、何もしないまま死ぬのはばかげていると、
    病院のトイレの天井に絵を描く。題名は、『トイレのピエタ』。亡くなる2週間前、手塚はもう寝たきりで、意識も薄れて
    いました。それでも目を覚ますと、起き上がろうとして、「鉛筆をくれ」と言います。描きかけのまま残った連載は、3本
    ありました。1989年2月9日、立ち会ったマネージャーが聞いた、手塚の最後の言葉は、「頼むから、仕事をさせてくれ」
    でした。 (The mother's words differ from one retelling to another, and 「鉛筆をくれ」 was found only in
    retellings; the last words are those of his manager 松谷孝征, who was there.)
- **Must**: the life of one person (owner, 24/11/2026: "Cho cái này vào 1 kênh riêng nhé,
  đặt tên là tiểu sử nhân vật nổi tiếng đi, viết tắt kênh ts"), with real pictures of every age; a person the
  Japanese audience loves (the format came from a short on Putin's life the owner sent; the owner agreed that a
  loved person fits better than a foreign politician they dislike); **read fast**, `"pace": {"speed": 1.3,
  "line_pause": 0.05, "scene_pause": 0.15}` (owner: "ban nãy đọc nghe rề rà quá, đọc nhanh như mấy thể loại khác";
  1.2 with pauses was too slow); the gentle piano (above).
- **61–65 s** since 26/11/2026 (before: at most about 80 s, the owner of the first cut at 133 s: "Bình thường chỉ
  80s là cao thôi mà").
- **To start from**: the `"full"` frame (owner, 24/11/2026: "Làm kiểu để ảnh full màn hình") when the pictures are
  tall and sharp, another frame when they are not.
- The video made under the rule of 24/11/2026, `2026-11-24-naruhito-oyamoto` (issue #66), is the emperor's: since
  1/12/2026 it counts as a video of channel 1 (the must on the subject above). Channel 4's own videos: the two of the
  whole-life rule (`2026-12-01-yanase-anpanman` #131, `2026-12-02-takakura-haha` #140, few views), then the
  one-moment videos from `2026-12-02-sugi-baimei` on.

### 7H. Hoàng gia 2: the Japanese imperial family, retold from the owner's long videos — CHANNEL 7
**Since 4/12/2026** (the section "The 14 channels after 4/12/2026"): its stories are **the Reiwa family under pressure** (雅子さま, 愛子さま): a criticism,
then a documented answer (the 105K video of channel 1, 「僕は、皇太子である前に、君の夫だ」, is of this kind). An emperor
of the past is channel 1's, those who left the family channel 13's.
**Since 3/12/2026 channel 7 is no longer the business channel** (owner: "bỏ kênh doanh nhân này, chuyển kênh này
thành hoàng gia 2, t sẽ gửi video dài cho m, m viết kịch bản dựng lại thành video của mình, có thể sử dụng 1 phần hình
video tao gửi (mỗi lần k quá 5s, tránh trùng)"). Blocks 7 and 7B below are the dropped business channel, kept as a
record; a G-SHOCK script written that day was dropped with it. The issue: `python tools/video_issue.py 7 …` (title
`[7. Hoàng gia 2] …`; the old issues keep `[7. Doanh nghiệp]`).
- **Must — what the owner sends**: a long video (the first: 「会うたびに嫌われた上皇后美智子さま 民間ご出身でも歓迎される
  雅子さま」, 24 min, a Japanese YouTube channel of Masako's and Aiko's supporters, burnt-in captions). Claude reads
  every caption (sheets of the caption band, "When the owner sends an original video", step 1), chooses the story,
  writes the script in our own words, shows it, and builds only after the owner's yes. **One long video holds several
  stories**: the owner, when the first gave one script, "video dài thế mà chỉ dựng còn 1 kịch bản thôi à": propose
  the other stories of the same source as further scripts.
- **Channel 1 is not touched by it** (owner: "kênh 1 nó tự làm kịch bản, còn m thì tao gửi, k ảnh hưởng"): channel 1
  writes its own stories, this channel retells the owner's sources. A story already made on one is still not made on
  the other (`DA-LAM.md`).
- **Must — the source's pictures**: a clip or a still of the owner's video is used, **each at most 5 seconds and never
  the same moment twice**, cropped clean of its captions, its title box and its pop-up words (`tools/video_frames.py`
  for stills; ffmpeg for clips, as "Moving clips" says). A source's own label of a picture is checked: the first
  source labels a 2024 funeral walk of Emperor Naruhito 「2000年、香淳皇后の大葬の礼」.
- **Must — the source's claims**: the sources of this kind mix reported events with anonymous-blog rumours. The story
  is built on what a paper or a book reported; a rumour of the source stays in at most one sentence, said as what
  people whispered, and the caption's ※ note says it was never confirmed (common rule 10).
- **The model** (the first script, approved on 3/12/2026, "kịch bản này ổn r, dựng đi"; 63.6 s at 1.25, 13
  sentences; `say`: 喜久子 きくこ, 高松宮 たかまつのみや, 88歳 はちじゅうはっさい, 二太郎 にたろう): the 2000 funeral of
  Empress Kōjun, Masako's short veil, Princess Kikuko (88) who had the right veil ready, then Kikuko's own words in her
  book and in 婦人公論 of 22/1/2002 (「『二太郎』への期待が、雅子妃殿下に過度の心理的負担をお掛けするようなことがあっては
  なりません」), and the end on Aiko turning 25 on 1/12/2026. `stories/2026-12-03-veil-kikuko.json`.
- **The settings of the first video** (Claude's choices, until the owner says otherwise): `band` (the source's pictures
  are landscape), `"kicker": "皇室秘話"`, the `masthead` the name of the incident; pace 1.25 / 0.05 / 0.15, `"voice":
  2.4`, the owner's flute at 0.7 (the flute is the royal channels' music).

### 7. Business people and politicians — DROPPED 3/12/2026 (was channel 7)
**The business topic is one channel since 30/11/2026** (owner, asked whether the two business channels should become
one: "ok chốt, gộp 2 kênh vào nhau"; Claude's reasons, given before: the two branches drew on the same few dozen
companies and founders everyone knows, so they would run out of stories and tell the same ones; the three videos of the
old branch A drew no views and the two new ones were not posted yet; one channel less a day leaves more care for each
video). Blocks 7 and 7B stay as **the two ways of writing of that one channel**: this block (a founder's blows and
comebacks, the Honda model) and 7B (how a company became an empire, told with force, the owner's Toyota model). Both
videos of 30/11/2026, `2026-11-30-honda-soichiro` (#115) and `2026-11-30-toyota-teikoku` (#116), go on the one channel;
**with a week of numbers (common rule 30) the channel keeps the way that holds viewers**. A company or a founder is told
once on it, whichever way. The channel freed goes to a topic that draws views (Claude's proposal: a second goods
channel or a second mysteries channel; the owner has not chosen). Its list in `DA-LAM.md` is one table,
"Doanh nhân, chính trị gia". What follows was written when the two were branches A and B: read "branch" as "way of
writing".
This kind was **branch A of the business topic** ("the father of …"); branch B, how a company became an empire, was
another channel (block 7B). **The rules of 30/11/2026 below win over every older line of this block** (the owner's steps:
the three videos `panasonic-konosuke`, `daiso-yano`, `shinkansen-sogo` were posted and drew no views, "tỉ lệ xem hết
ko quá 10%, thường lướt đi ngay"; a Walkman trial was turned down, "ko hay"; the Honda trial below was approved,
"ok dựng ngầm").
- **Must — the subject**: big, familiar Japanese companies and great scientists the Japanese audience knows well
  (owner: "chọn các tập đoàn lớn, quen thuộc, hoặc các khoa học gia lớn đc ng nhật biết đến nhiều ấy"): Toyota,
  Honda, Sony, Nintendo, Uniqlo, Nissin; 野口英世, 北里柴三郎, 湯川秀樹, 牧野富太郎, 山中伸弥.
- **Must — the script**:
  1. **The first line names the person and the company**: `<company>の生みの親・<name>は…` (owner, of a hook without
     the name: "cả cái hook còn đéo m nhắc đến nhân vật chính, tài thật"), with the boldest concrete fact and a
     number or a contrast (「ホンダの生みの親・本田宗一郎がトヨタに納めた部品は、50本のうち47本が突き返されました。」).
     It never gives away the whole point: a hook that told the founder's refused funeral and its reason left nothing
     to wait for, and spent the best card in the first second.
  2. **Every sentence is something someone did or said**: no profile line (「鍛冶屋の息子に生まれた…」 right after
     the hook stopped the story), no bridge, no line that says the hook again (owner: "cái quy tắc tránh viết những
     câu vô nghĩa đâu rồi").
  3. **The shape: a chain of blows and comebacks, told with force** (the owner's model, a Vietnamese short on 本田宗一郎
     sent on 30/11/2026: "kênh này làm theo kịch bản này đc k"). In 61–65 s: **three blows**, each a scene of three or
     four sentences, each heavier than the one before, tied by one thread (Toyota rejecting his parts → the law that
     would have kept the car trade for Toyota and Nissan). Not a whole life, not nine events of one sentence each.
  4. **The end is a real, concrete detail** (the telegram 「来た、見た、勝った」), not today's sales figure with a
     question to the viewer (the three videos without views all ended so), not a motto.
  5. **Told as it was**: what the model exaggerates is told true (a bill that failed three times, not a ban; the
     factory destroyed by the 三河地震), and what is only retold goes in a ※ note.
  6. 61–65 s, measured with `tools/readings.py` before a number is given.
- **The model** (63.6 s at 1.25, 13 sentences; ※ notes: the 3 of 50 and the school are told in many sources; 「バカヤロー」
  and the telegram are retold, Honda's own page heads the RA272 with 「来た見た勝った」):
  ホンダの生みの親・本田宗一郎がトヨタに納めた部品は、50本のうち47本が突き返されました。大学の教授に調べてもらうと、
  金属の配合が間違っていました。30歳を過ぎた宗一郎は、若い学生にまじって教室の椅子に座り、金属を一から学び直します。
  そして、トヨタの検査を通る部品を作り上げました。ところが1945年、三河地震で、その工場が崩れ落ちます。宗一郎は会社
  を売り払い、1年間、何もせずに過ごしました。そして戦後、軍が使っていた小さなエンジンを拾い集めて、自転車に取り付け
  ます。「バタバタ」と呼ばれたその自転車が、ホンダの始まりです。1961年、ホンダが車を作ろうとすると、通産省は、トヨタ
  や日産のような、いまある会社にしか車を作らせない法律を作ろうとします。宗一郎は役所に乗り込み、役人を「バカヤロー」
  と怒鳴りつけました。そしてわずか4か月半で、スポーツカーと軽トラックを作り上げ、法案は一度も通りませんでした。4年後、
  ホンダのF1マシンは、標高2000メートルを超えるメキシコで世界の強豪を抑え、初優勝します。チームの監督が日本の本社に
  打った電報は、短いものでした。「来た、見た、勝った」。
- **The frame**: the Honda video is made in `jidai` (the big picture and big text of the history kind), without the
  Shiba narrator: the three videos in `band` with the Shiba drew none, their picture a third of the screen and their
  text small. Claude's choice for this video; the owner judges it on the video.
- **The chat of this kind** (owner, 26/11/2026: "Kênh này sẽ làm về doanh nhân, chính trị gia như tao đã dán ở chat
  khác") makes videos of business people, politicians and the like only. It began with a Vietnamese short the
  owner showed (a presenter at the foot, the pictures above, a big title between them: "Cha đẻ của TĐ Phú
  Cường"). Claude first took the film kind's way of working for it and was corrected (owner: "Không đúng, đấy là
  luật riêng của kênh phim mà. Còn luật của mày tao đã ra đâu. Đừng dùng luật của kênh phim vào đây").
- **Must**, as the owner gave them (26/11/2026: "Kịch bản sẽ do m viết, độ dài thì từ 61-120s, chọn những thứ có độ
  nhận diện cao với khán giả nhật bản"; the length became 61–65 s the same day):
  - **Claude writes the script** (the owner does not send a source): Claude chooses the person and the story,
    checks every fact and quote in press or official sources, and shows the script for approval before anything
    is built.
  - **Subjects the Japanese audience recognises at once**: a person, a company, a brand or a product everyone in
    Japan knows.
  - **61 to 65 seconds, written like the owner's three samples** (owner, 26/11/2026, sending three 36-second
    Vietnamese shorts of the TikTok channel @chadecua — "Cha đẻ của Con Cưng", "… Three O'Clock", "… Tập đoàn Sơn
    Hải": "Học cách viết, nhưng của nó chỉ 36s, của mình phải 61-65s"). The length was "61-120s" at first; the first script (安藤百福, about 107 s, the whole life beat
    by beat) was turned down: "Quá dài dòng, thiếu cuốn hút, k giữ chân đc ng xem, giảm xuống, 65s thôi". How
    those shorts are written (their words were taken down with `tools/listen.py`):
    1. **a must** (owner, 26/11/2026, of a draft that opened on the product instead: "Hook bắt buộc: cha đẻ của
       ...."): the first words are the title, "the father of <brand>" (`<ブランド>の生みの親`), with the one striking thing
       about the brand or the founder in the same sentence ("famous for daring to guarantee its motorways for
       10 years", "owns 10 cafés open day and night in her early thirties");
    2. the founder at once: name, birth year, title, one credential that surprises (a PhD in the USA, captain of
       the champion Robocon team, a former policeman);
    3. the year it began and where it stands today in hard figures (700 shops, 4,000 billion đồng of revenue, a
       flagship at a named place), the contrast of the start and today ("began with less than 1 billion");
    4. one decision or turn in a line (paid the deposit for the shop with no business plan);
    5. one saying of the founder, quoted;
    6. the last line asks the viewer ("What do you think of <brand>?").
    Plain, quick, news-like sentences, each one a fact; the brand everyone knows leads, not the life story. With
    61–65 s instead of 36 there is room for two turns of the story more, told as plainly.
    **Plain does not mean unlinked** (owner, 26/11/2026, of 「…失った男でした。その名は、安藤百福。1910年生まれ、
    日清食品の創業者です。理事長を務めていた信用組合が破綻し…」: "Chuyển đoạn kiểu đéo gì vậy"): every sentence
    follows from the one before (その男, それでも, その庭に, こうして, ところが). The name comes as the answer to the
    hook and leads straight into what the hook promised; no card of facts (birth year, title) dropped between two
    sentences of the story.
  - **The owner's own model for this channel** (26/11/2026: the owner named the subject, "Cha đẻ của đế chế
    Panasonic", cut Claude's draft himself and sent it back: "Viết như này này"). Its order, sentence by sentence:
    "the father of the Panasonic empire was a man who left school in the 4th year" → "his name is Matsushita
    Konosuke" → at 9 sent away to work in Osaka → at 23 started the company on the ground floor of a rented house,
    three people (he, his wife, her brother) → the first product earned only 10 yen in 4 months, the kimono went
    to the pawnshop → just as things got going, the Depression: sales halved, the store full of stock → the
    managers: the only way is to cut half the staff → from his sickbed he decided: nobody dismissed, full pay →
    everyone gave up holidays to sell, the stock was gone in 2 months → his saying, quoted → "that company is
    Panasonic today, 8 trillion yen of sales" → a question to the viewer. **What the owner cut: the teaser after
    the hook** (「しかも、会社がつぶれかけたとき、彼は社員を一人も辞めさせませんでした」): no line that announces
    what comes later; after the hook the name, then the life in order, plain facts with ages and figures. Four
    drafts on 安藤百福 (a whole life in a long narration; a teaser of two mysteries; a card of name, birth year and
    title cut into the story; a hook on the product instead of the founder) were turned down before this one.
  - **Its frame is the samples' one, with a narrator of its own** (owner, 26/11/2026, asked whether the frame
    should be like the samples — a character at the foot, the pictures above, the big title 「…の生みの親」 — or a
    plain one: "Vẽ nhân vật, đưa propmt đây"). So: `band` with `"host"`, the `masthead` carrying the title. Claude
    gave the owner the ChatGPT prompts for a character it proposed (a Shiba dog standing like a man, navy suit, red
    tie, anime style like the samurai; a man in a suit as the alternative): sheet 1 = neutral, talk, point, cross;
    sheet 2 = present, surprised; pure green, waist up, figures apart, no hand above the head. When the owner
    sends the two sheets: `python tools/host_cut.py <name> <sheet1>:neutral,talk,point,cross
    <sheet2>:present,surprised`, look at `sheet.jpg`, then a short trial for the owner before the first video.
  - **How the first video was made** (`2026-11-26-panasonic-konosuke`, issue #85; the owner approved the script
    with "Chốt, cho đẩy" and sent sheet 1 of the character; these are Claude's choices where the owner set nothing,
    kept until the owner says otherwise): issue then `[Doanh nhân] …` with the label
    `doanh-nhan` (since 30/11/2026 `python tools/video_issue.py 7 …`, title `[7. Doanh nghiệp] …`); `"style":
    "band"`, `"host": {"name": "shiba", …}`, `"kicker": "創業者の物語"`, `"masthead": "<ブランド>の生みの親"` (the
    check now allows 12 characters: over 9 the title is drawn smaller, 11 characters still stand at about 85 px);
    the default voice 青山龍星 at `"pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}`, `"voice": 2.4`,
    piano at 0.7. **The narrator `shiba`** (a Shiba dog in a navy suit, drawn by ChatGPT from Claude's prompt) has
    four poses so far: `neutral`, `talk`, `point`, `cross`; `present` and `surprised` wait for the owner's second
    sheet, so do not name them in `poses` until `stories/media/host/shiba/` has them.
  - **Length in practice**: 青山龍星 at speed 1.25 reads about 8.8 kana a second, faster than the 6.5 × speed of the
    estimate: a script estimated at 65 s came out at 59.5 s. For 61–65 s write about 540–560 kana (about 470–490
    written characters), and read the real length after the voice step before telling the owner a number. `python tools/readings.py` gives the
    estimate from the reading now (common rule 23).
  - **Check the readings by listening** (second video, `2026-11-27-daiso-yano`, issue #93, 64.4 s): after a render
    run `tools/listen.py <video> ja 13 9` and read it against the script. It caught 暇 read as いとま in
    「値札を付ける暇がありません」; the `say` now writes ひま. Words to write in kana in `say` from the start: 暇,
    質 (しち/しつ), 借家, 夜逃げ, 値札, 銭失い, 度外視, 罵る, numbers with 店 or 億円.
  - **The hook says what the founder did, not what was done to him** (third video, `2026-11-28-shinkansen-sogo`,
    issue #104, 63.6 s, rendered once). The owner of the first hook, 「新幹線の生みの親は、その出発式に呼ばれなかった
    男でした。」: "hook ko hay, chuyện thì ổn"; approved 「新幹線の生みの親は、国会にウソの予算を出した男でした。」
    with "dựng đi". Claude's reading: the two hooks before it named the founder's own striking act or state (left
    school in the 4th year; ran away with a debt of 7 million yen), so the hook takes the boldest thing he did, in
    plain words, and the body explains it. Only the hook was changed; the story stayed.
  Not set yet by the owner: the seal (the choice above stands in); the voice is 青山龍星 as on every channel
  (common rule 21). Never borrow another channel's rule.
- **Business people, politicians and the like**: the "father of …" angle of the sample (「ユニクロを作った男」), people the
  Japanese audience knows. Not the whole life from childhood (that is the `ts` channel): one feat, one decision.
- **A politician** (Claude's proposal, approved on 26/11/2026: "oke ổn"): the same hook, with the work everyone
  knows in the place of the brand (「日本列島改造論の生みの親」 for 田中角栄), then the same order: the name, the
  life in order with ages and figures, one decision, a saying, a question to the viewer.
- **To start from** (the look, not a must): the `band` frame with the narrator `shiba` and the title
  「…の生みの親」 as `masthead`, as on the first video above.

### 7B. Business empires (business, branch B; one channel with block 7 since 30/11/2026) — DROPPED 3/12/2026 (was channel 7)
This kind is **branch B of the business topic**: how a big Japanese company became an empire (branch A, "the father
of …", a founder's blows and comebacks, is block 7; a story stands in one branch only). Its rules were set on
30/11/2026 by the owner's steps (owner: "tập đoàn lớn nhật bản, toyota đã từng suýt phá sản v...v"; then, sending a
Vietnamese short on Toyota: "đây, viết theo dạng này, điều chỉnh 1 chút cho phù hợp với ng nhật hơn"; of the trial
below: "chốt kiểu này"). **Branch A's rules do not hold here** (common rule 4): the narrator's bridge and the lesson
at the end, which block 7 forbids, are part of this kind's model.
- **Must — the subject**: big Japanese companies every Japanese viewer knows (Toyota, Sony, Nintendo, Panasonic,
  Uniqlo …): what built the empire, and the time it nearly fell when the story has one.
- **Must — the script: written like the owner's model video**, a Vietnamese TikTok of about 60 s on Toyota (big
  glowing captions over film of the old factory and the cars). Its order:
  1. the humble start and the founder, in the first line (a corner of his father's loom factory);
  2. the odds against: a poor country, decades behind the West; the pressure on the founder;
  3. the founder's idea, called frightening, in one short phrase (どんなに小さなムダも、徹底的になくすこと);
  4. what it would do to the world (欧米を震え上がらせる), then the bridge 「ここから、<company>帝国の誕生を、一気に
     振り返ります。」;
  5. two or three keys of the rise, each set against the rivals (not flashy design but カイゼン; rivals filling
     their stores while Toyota made only what was needed, ジャスト・イン・タイム);
  6. what the company became (「壊れない車」, the world's share);
  7. the end: back to the start and a hard lesson in two short lines (「派手な発明で、先頭を走る必要はありません。
     容赦のない規律と、毎日1%の改善が、どんな巨人の強みも打ち砕くのです。」).
  Strong words (恐ろしい, 帝国, 震え上がらせる, 打ち砕く), the warm です/ます of the narrator.
- **Must — a model video the owner sends is adapted, not rewritten.** Keep its order, its sentences, its bridge and
  its lesson; change only what a Japanese viewer would find wrong or unclear: the company and the founder named in
  the first line (the model named the founder at second 7 and Toyota at second 25); a wrong fact put right (no
  "ruined Japan" in 1933; "a century behind" became 何十年も); the words the Japanese use for the thing (「壊れない
  車」 for "an indestructible machine"; 「必要なものを、必要なときに、必要なだけ」 added to ジャスト・イン・タイム).
  Claude's first adaptation replaced the model with a story of facts of its own (the self-stopping loom, the
  supermarket, the kanban card, the GM plant in California, GM's bankruptcy) and was turned down: "m sửa như cái đầu
  cặc luôn t thề". Without a model, Claude writes in the same order.
- **Must — 61–65 s**, measured with `tools/readings.py` before a number is given.
- **Not settled yet**: the frame (it must differ clearly from branch A's `jidai`; the plan proposed `slide`; chosen
  on the first video and judged by the owner), the seal. The issue: `python tools/video_issue.py 7 …` (title `[7. Doanh
  nghiệp] <Japanese title> — <Vietnamese idea>`, the same channel as block 7), `jnews-busy` while working, `jnews-done` after.
- **The model** (the trial script approved on 30/11/2026, 64.7 s at 1.25, 15 sentences; not built yet, its story is
  free to be made; for the ※ notes: the car work began in 1933 in a corner of 豊田自動織機製作所; 「欧米を震え上がらせる」
  and 「壊れない車」 are the telling, not a record; カイゼン and ジャスト・イン・タイム are Toyota's own words):
  トヨタの創業者・豊田喜一郎が車づくりを始めたのは、父の織機工場の、狭い片隅でした。資源に乏しい日本は、機械の技術で、
  欧米の大企業に何十年も遅れていました。喜一郎は、生き残りをかけた重圧を背負っていました。力強さや速さを夢見る人
  たちと違い、この物静かな技術者には、恐ろしい考え方がありました。どんなに小さなムダも、徹底的になくすこと。その考え
  が、やがて、欧米を震え上がらせる作り方を生みます。ここから、トヨタ帝国の誕生を、一気に振り返ります。トヨタの躍進を
  支えたのは、派手なデザインではなく、終わりのない改善、「カイゼン」でした。それが、丈夫さの限界を、次々に打ち破って
  いきます。ライバルが大量に作って倉庫を在庫で埋めるなか、トヨタは「ジャスト・イン・タイム」を取り入れます。必要な
  ものを、必要なときに、必要なだけ作る仕組みです。こうしてトヨタの車は「壊れない車」と呼ばれ、その信頼で、黙々と
  世界のシェアを奪っていきました。織機工場の片隅から始まったトヨタの歩みは、厳しい教えを残しています。派手な発明で、
  先頭を走る必要はありません。容赦のない規律と、毎日1%の改善が、どんな巨人の強みも打ち砕くのです。

### 9. Old Japan, 「…3選」 (until 4/12/2026: goods rankings, đồ dùng) — CHANNEL 9
**Since 4/12/2026** (the section "The 14 channels after 4/12/2026"): channel 9 is called **Lịch sử D** and keeps only **「日本に実在した…3選」**: real things of
Japan few know (peoples, vanished villages, forbidden places, old customs) in real photographs. The Shōwa and bubble
lists stop (83 and 198 views against 4,046 for 幻の民族 at the same age). A tragic fate of one person is channel 8's.
**Since 4/12/2026 channel 9 makes the 「…3選」 videos of the YouTube channel 不思議な探究者, no more goods rankings**
(owner, 3/12/2026, after Claude looked at the 143 shorts of that channel: "Kênh 9 đổi sang dạng này", "Giữ 61–65 giây";
three of its videos of a million views and more were retold in our words with our pictures, "ok dựng cả 3"; 4/12/2026:
"Bỏ lệnh đồ dùng đi, kênh này sẽ làm 3 video như t bảo í"). The daily goods video from the box of model videos is
stopped (its scheduled task, trig_01W4m8ymKn3QEqS4SP8zN4XE, switched off on 4/12/2026); the goods rules further down
are kept only as the record of those videos. The models are the three videos: `2026-12-03-showa-megumare` (#155,
62.7 s), `2026-12-03-bubble-shinjirarenai` (#156, 61.7 s), `2026-12-03-maboroshi-minzoku` (#157, 63.2 s).
- **What the model channel does** (Claude's look of 3/12/2026, told to the owner): old Japan that is hard to believe
  today (Shōwa, the bubble, before the war); the title read at second 0 in big yellow and red rows; three numbered
  items, each opened by a card with a deep hit; in each one striking figure set against today (consumption tax 0 %,
  6.08 % on savings); in 幻の民族 the name kept to the last line of each item; an end of one short line
  (「いやー、恵まれてましたね」), no greeting; real old photographs, black and white, faces large, a new one every 3–5 s;
  captions phrase by phrase in the middle, key words in colour; a deep male voice close to 青山龍星; the music very low.
  Its videos run 66–104 s.
- **Must — the writing**:
  1. **The subject is old Japan against today**: Shōwa, the bubble, the years before the war, the Edo period, the
     peoples of Japan; money, food, habits, work, things once used that were dangerous. What a viewer of 40 and over
     remembers or never knew. Not the goods of a shop.
  2. **The first line is the title 「…3選」, read aloud**, nothing before it (「今より、昭和の方が恵まれていたこと3選。」).
  3. **Three items, each opened by its chapter card**: a scene whose only line is the quote 「1つ目。」, with `"value":
     "1"` and the item's name as its `headline`. Then 3–5 short sentences: what it was, one striking figure, against
     today; where the item allows, its name kept to the last line (「…その名前は、サンカ。」).
  4. **Our own words, true facts**: the model's script is retold, never copied; its wrong or unverifiable claims are
     left out or replaced by checked facts (the 幻の民族 model's 「サンカは20万人」 and 「原日本人」 come from the made-up
     books of 三角寛: our narration says they are his, and the caption's ※ note says they are largely invented); a
     figure is checked in two sources, an estimate goes in a ※ note.
  5. **Peoples and minorities are told with respect** (Ainu, Ryukyu): what was done to them, and that they live on
     (the ※ note of #157).
  6. **The end is one short line**: no greeting, no call to subscribe.
  7. 61–65 s, measured with `tools/readings.py`.
- **Must — the editing: the `showa` frame** (`"style": "showa"`, `news/render.py`, made for these videos on
  3/12/2026): real old photographs filling the frame as they are (black and white stays so, a soft vignette only; a
  colourised copy is welcome); the hook stacked in big yellow and red rows with 「3選」 in white; a chapter card on the
  item's own darkened picture (「1つ目」 in white over a red rule, the name in big yellow) with a deep hit on the sound;
  white gothic captions with a heavy black outline in the middle of the frame, the story's `"keywords"` in yellow; no
  `kicker`, no `masthead`. `"fx": {"motion": true, "text": true, "enhance": true}`, pace 1.25 / 0.05 / 0.15,
  `"voice": 2.4`, the gentle piano at 0.7 (`music:Gymnopédie Satie piano`, `music:Satie Gnossienne piano`,
  `music:Chopin Nocturne piano`). 19–24 pictures a video, each on screen while its own phrase is read, found by `wiki:`
  and `web:` searches (Japanese words), never clips of another channel's video; an AI picture only for what has no
  photograph (common rule 14).
- **What drew views** (common rule 30; owner, 4/12/2026, a screenshot of the TikTok list: "video có view trong 3
  video", no numbers yet): `2026-12-03-maboroshi-minzoku`, 「日本に実在した、幻の民族3選」, of the three. Claude's
  reading, told to the owner: a promise of something real about Japan that few know, with names the viewer wants to
  learn (サンカ, アイヌ, 琉球), each kept to the end of its item; the two others told Shōwa and the bubble, which many
  viewers remember. Its model had 1.4 million views on the model channel.
- **How a video is made**: no daily schedule; each video in the chat. Claude proposes the subject and shows the script
  (common rule 5: built only after the owner's yes); a trial script, 「昭和の日本で普通に使われていた、危ない薬3選」
  (赤チン, DDT, ヒロポン), was shown on 3/12/2026 and not answered yet. The issue: `python tools/video_issue.py 9 …` (title
  `[9. Đồ dùng] …` until the owner renames the channel); its line in the table "Đồ dùng" of `DA-LAM.md`. A subject of
  channel 8 (Japan's mysteries) is not told here, and a story told on one is not told on the other.

**The goods rankings, until 4/12/2026** (the record of how those videos were made; not made any more):
This kind ranks goods anyone can buy, above all the "神商品" of the 100-yen and 300-yen shops (Daiso, Seria, 3COINS,
Can★Do), and the other top-N lists it made (souvenirs, chains, local food). It runs in its own chat and **every video is
made from a model video the owner sends** (owner, 30/11/2026: "video đồ dùng tao sẽ gửi video mẫu"; "2 kênh này k cần
làm video mẫu, tao sẽ làm ở chat riêng của kênh"). Its writing and its editing were set on 30/11/2026 from the two
shorts of the kind that drew views, sent by the owner ("ĐÂY LÀ 2 VIDEO CÓ VIEW"; then "oke ổn, xây dựng cách viết và cách
dựng"): 「正直高いけどクソ買うべき3coinsの神商品8選（1〜4）」 and 「再入荷してもスグ即消えるセリアの神商品8選（1〜4）」, both
62 s. (Claude's proposal of 29/11/2026 to turn this kind into Shōwa–Heisei nostalgia is dropped: the views are on goods.)
- **Must — the writing** (as the two shorts are written):
  1. **The first line is the title, read aloud**, nothing before it: a push to buy, the shop, 神商品, the count and the
     part (「再入荷してもスグ即消える、セリアの神商品8選、1から4。」). Keep the model's own hook words; never invent a new
     hook (owner, 24/11/2026: the new ones were turned down).
  2. **Four items a video** (an 8選 in two parts, 1〜4 and 5〜8), about 15 s each, in the order of the model the owner
     sends (the two shorts with views start at 第1位 and go down to 第4位).
  3. **Each item**: the rank and the name, said once and shown in the yellow name box (a quote line: `{"text":
     "解凍プレート", "say": "だいいちい、かいとうプレート", "quote": true}`), then **5–6 short lines, each one use or one
     punchline** (「冷凍肉を乗せるだけで自然解凍できる」「水洗いして繰り返し使えるエコな神だ」「見た目以上の吸着力にきっと
     驚くはず」), the voice reading exactly the caption. No long sentence, no bridge, no closing line: the video ends on the
     last item's last line.
  4. Only what is true of the product (its use as the model shows it, the shop's own name and price); a claim the model
     makes that cannot be checked is left out.
  5. 61–65 s, measured with `tools/readings.py` (the goods videos ran 62–66 s; common rule 3).
- **Must — the editing: the `kami` frame** (`"style": "kami"`, `news/render.py`), the look of the two shorts:
  - **the footage of the product in use fills the frame**: clips cut from the model video (`file:stories/media/<story>/
    <name>.mp4`, `news/clips.py`; the model's burnt-in captions and marks cropped away, made sharper and more vivid, 2–3 s a
    clip, `"move": "hold"`), with pictures found outside for the package and the shop (owner, 24/11/2026: "nhớ là phải tìm
    cả ảnh bên ngoài, đừng dùng nguyên video gốc"): the more of another channel's footage a video carries, the more TikTok
    and YouTube count it as reused content;
  - the scene's `label` (`第1位：`) big and yellow at the top; a quote line in the yellow name box; the captions white
    with a heavy black outline in the lower middle, each one whole at once; the hook (the first scene's quote line)
    stacked in big yellow-to-orange letters over the shop's front; no credits on screen (`credits.txt`);
  - `"fx": {"motion": true, "text": true}` (no depth on clips, no display face); `"cut": "hard"` between items.
  - The `goods` frame (the product's card on a light page, 21/11/2026) stays in the engine for the videos made in it.
- The issue: `python tools/video_issue.py 9 …` (title `[9. Đồ dùng] …`; its videos before 30/11/2026 carried
  `[Tin Nhật]`); its table in `DA-LAM.md` is "Đồ dùng".
- **One video every day, made unattended from the owner's box of model videos** (owner, 1/12/2026: "tạo 1 link github
  cho tao, tao nhét sẵn vào nhiều video, mỗi ngày m tự làm video, k dùng video cũ"; then, asked: "Tự làm hết, khỏi
  hỏi", one video a day, started at about 5:00 Vietnam time). **Common rule 5 does not hold for this daily video**: the
  script is not shown for approval, it is written on the issue and built at once.
  - **The box, in two places.** (a) **The release `kenh9-mau`** (its files, up to 2 GB each): the owner's first
    upload to the folder below failed, "The file is too large" (the browser takes 25 MB a file), so the owner puts the
    model videos there: https://github.com/maihaianh2911-bit/japan-news-video-factory/releases/tag/kenh9-mau, the pencil
    (Edit), the videos dropped on "Attach binaries", "Update release" (the first time, `releases/new` with the new tag
    `kenh9-mau`). A session cannot create, edit or delete a release (GitHub answers 403), so it only reads the files:
    `gh api "repos/maihaianh2911-bit/japan-news-video-factory/releases?per_page=100" --jq '.[] | select(.tag_name ==
    "kenh9-mau") | .assets[] | [.id, .name, .size, .created_at] | @tsv'` lists them (it finds the release while it is
    still a draft, which `releases/tags/kenh9-mau` does not), `gh api
    repos/maihaianh2911-bit/japan-news-video-factory/releases/assets/<id> -H "Accept: application/octet-stream" >
    <file>` fetches one (tried on 1/12/2026 on the draft: it works). GitHub turns the Japanese letters of a file name
    into `_` and `.` (`_.8.5.8.mp4`), so the name says nothing and two files can collide ("An attachment with that
    filename already exists"): the owner was told to rename the files before uploading (in Windows: select them all,
    F2, a new word each time such as the date, so they become `0212 (1).mp4`, `0212 (2).mp4` …). The first three files
    (1/12/2026): 817748928 「昭和に食べてた懐かしのアイス8選（5〜8）」, 817749177 「ガキの頃ばぁちゃん家で食ったなんか
    不味いお菓子8選（1〜4）」, 817749293 「想像の5倍便利 100円なのに凄いSeria神商品8選（1〜4）」, none made before. A file used is written in `kenh-9/da-lam.md` on the branch
    `video-mau` (one line: the id, the name, `xong` and the story's name, or `trung` and the video that made it), never
    renamed or deleted. (b) **The folder `kenh-9/` of the branch `video-mau`** (a branch of its own, holding only the
    model videos, so that the heavy files stay off `main`; nothing runs on a push to it) for files under 25 MB:
    https://github.com/maihaianh2911-bit/japan-news-video-factory/upload/video-mau/kenh-9.
  - **Each morning (4:43 Vietnam time) a scheduled task wakes the channel 9 chat itself**, not a fresh session: the
    first run (2/12/2026) started a fresh session, which had no GitHub access to this repository (no `add_repo`, the
    API and the push answered 403) and made nothing; the task was then bound to the chat of channel 9, which has the
    repository. That chat: (1) takes the oldest file of the release
    (`created_at`) whose id is not in `kenh-9/da-lam.md`, else the first `.mp4` by name of `kenh-9/` (`gh api
    "repos/maihaianh2911-bit/japan-news-video-factory/contents/kenh-9?ref=video-mau"`, the file fetched alone with
    `… contents/kenh-9/<file>?ref=video-mau` and `-H "Accept: application/vnd.github.raw"`), never the whole branch;
    (2) reads its words (the caption sheets of "When the owner sends an original video", step 1; `tools/listen.py`
    when it has none) and **checks `DA-LAM.md` and the stories**: a model whose list is already made (the same shop or
    chain and the same items) is not made again ("k dùng video cũ"; the three models the owner sent on 1/12/2026 were
    all made before: `tabehoudai-top3`, `geinin-koke-top3`, `seria-10-6`): it is marked `trung` in `kenh-9/da-lam.md`
    (a file of the folder goes to `kenh-9/trung/`), with the video that made it, and the next file is taken;
    (3) makes the whole video by this block and the common rules (issue, story, clips cut from the model, searches,
    picks, review, caption, render, one look at the finished video); (4) sends the owner the finished video and its
    caption in that session's chat, and the links on the issue; (5) marks the model `xong` with the story's name in
    `kenh-9/da-lam.md` (a file of the folder moves to `kenh-9/da-lam/<story>.mp4`) and adds the story's line to the
    "Đồ dùng" table of `DA-LAM.md`. No model left in the box: nothing is made, and the session tells the owner so in
    one line.

### 10. Japan's mysteries, top 3 (bí ẩn) — STOPPED 4/12/2026 (was channel 8)
**Stopped on 4/12/2026** (the section "The 14 channels after 4/12/2026"; its videos drew 127–177, and their AI pictures cost the owner much work): channel 8
(Lịch sử C) now tells one person's tragic fate, a new format with no rules yet. This block is the record.
This kind **takes the place of the economy explainer channel** (owner, 30/11/2026: "THAY CHO KÊNH KINH TẾ VỪA BỎ"). The
model is a short the owner sent, 「調べてはいけない日本の秘密3選」 (161 s: 沖ノ島, 仁徳天皇陵, 八咫烏; owner: "ĐÂY LÀ DẠNG
TOP 3 GÌ", then "oke ổn, xây dựng cách viết và cách dựng"). It runs in its own chat; **the owner makes its AI pictures
himself** from Claude's prompts (owner: "kênh bí ẩn kia tao sẽ trực tiếp làm ảnh").
- **Must — the writing** (as the model is written):
  1. **The first line is the title**, nothing before it: a forbidden-to-know promise, Japan, 3選
     (「調べてはいけない日本の秘密3選」, 「絶対に入ってはいけない日本の場所3選」).
  2. **Three secrets, each opened by a chapter card**: its line 「一つ目、沖ノ島。」 is a quote line (the card says it).
  3. **Each secret in four beats**: the taboo (nobody may land, dig, see); its strange rules, each a concrete act
     (「島に入る前には、裸で海に入り、身を清めること」); then 「でも、実は…」 one startling true fact with one figure
     (「およそ8万点にのぼる古代の宝物」); then an open question (「果たして、何を秘密にしようとしているのでしょうか？」).
  4. **Short lines**, each one or two caption rows; the narrator's です/ます with the words of suspense (でも実は、ところが、
     さらに、果たして…でしょうか). The words that carry each beat go in the story's `"keywords"` and print in orange.
  5. **Real places, objects and records first**; a legend is named as one (「…という都市伝説があります」 states what is
     told, it is not a hedge), and what is not confirmed is said in the caption's ※ note (common rule 10). Never a curse
     or a danger told so that a viewer is put at risk; never a private person.
  6. **The end**: the question to the viewer of the model (「皆さんは、どの秘密が一番気になりましたか？コメント欄で教えて
     ください。」) or a last surprising detail.
  7. **61–65 s** (common rule 3), measured: each secret then has about 18 s (the taboo, one rule, the fact, the question).
     The model ran 161 s; a longer length needs the owner's word.
- **Must — the pictures**: dark cinematic pictures, one every 2–3 s (about 20–25 a video): real photographs of the real
  places where they help (the island, the shrine, the mound), AI pictures for what has no photograph (rituals, legends,
  unnamed people), **made by the owner from Claude's prompts**, one prompt a picture, numbered, in English: the scene
  (what, where, the era, the mood, the camera: a close-up, a wide view, from behind) and the same tail every time —
  `vertical 9:16, cinematic photograph, dark and moody, teal and orange colour grade, volumetric light, mist, ultra
  detailed, no text, no watermark`. Never an AI picture of a real person (common rule 14): people are unnamed figures (a
  Shinto priest seen from behind, villagers, a hand). The owner sends the pictures in the chat: each is kept as
  `stories/media/<story>/<nn>.jpg` with `<nn>.credit.txt` (`AI画像（ChatGPTで生成）`) and asked for by a `file:` search; the
  caption carries 「※一部の画像はAIで生成したイメージです」.
- **Must — the editing: the `nazo` frame** (`"style": "nazo"`, `news/render.py`): every picture fills the frame, graded
  teal and orange by the engine with dark corners (so photographs and AI pictures look of one piece); captions white
  serif with a dark outline in the lower middle, each whole at once, the `"keywords"` in orange; **a chapter card** is a
  scene without a picture whose `value` is 「一つ目」 and `headline` the name (「沖ノ島」): dark page, the chapter big in
  gold between two rules, the name under it; **a figure** is a picture scene with a `value` (「8万点」, 「1150年前」) and a
  short `headline` above it, in gold over the picture; the hook (the first scene's quote line) in big white letters with
  its keywords in red. Slow moves on every picture (`push-in`, `pull-back`, `pan-…`), `"cut": "fade"` within a secret,
  `"dip"` before a chapter card. `"fx": {"motion": true, "text": true}`.
- The issue: `python tools/video_issue.py 8 …` (title `[8. Bí ẩn Nhật Bản top 3] <Japanese title> — <Vietnamese
  idea>`; `jnews-busy` while working, `jnews-done` after); its table in `DA-LAM.md` "Bí ẩn Nhật Bản top 3", made with the first video.

### 11. Crimes that shook Japan (vụ án) — STOPPED 4/12/2026 (was channel 13)
**Stopped on 4/12/2026** (the section "The 14 channels after 4/12/2026"; its videos drew 215–262): channel 13 (Hoàng gia 3) now tells those who left the
imperial family, a new format with no rules yet. This block is the record.
A channel of its own since 30/11/2026, on one of the two accounts that were the 3D channels (owner: "làm 1 kênh vụ án
nhật đc ko, series những vụ án chấn động nhật bản, làm từ những năm mà có hình ảnh rồi ấy"; then "làm án mạng ấy" and
"làm series những tên sát nhân ấy"). The 14 videos of the old crime channel (`japan-crime-video-factory`, kênh 5,
mid-November) drew no views ("14 video đó đều k có view"): their first lines named no case and gave no shock
(「現場には、犯人の血、DNA、指紋が残されていた。」), they ran about two minutes in another voice, their pictures were
small black-and-white prints on a dark desk. Their cases may be told again here.
- **Must — the subject**: murders that shook Japan, from the years that have press photographs, told as a series of
  killers: **a killer who was caught, tried and judged**, an adult (少年法: a killer under 20 is never named or shown).
  An unsolved case is not this channel's (it has no face for the killer).
- **What the Japanese crime channels that draw views do** (Claude's look of 2/12/2026, told to the owner): the 29
  biggest 事件解説 channels are long videos (10–20 min) in a synthetic voice, and nearly all tell **Japanese cases**;
  of the channels whose videos could be read, the most viewed titles are a killing inside a family with one strange,
  concrete detail in the title, yakuza shootings and executions, gruesome acts named plainly, compilations
  (総集編) and one famous case told in several parts. The one channel of foreign cases that does well tells Korean
  cases only. Shorts numbers could not be read (YouTube and yutura refused the session).
- **Must — the script, written like the owner's model video** (owner, 3/12/2026, of 怖い事件's most viewed video,
  「桐生のぞみ 9浪の末、母に復讐…『モンスターを倒した、これで安心だ』【滋賀県母親事件】」, 9 min 27 s, 6.04M views:
  "đổi luật, học theo nó"; of the trial script below: "ok dựng"). These win over the rules of 30/11/2026, whose hook
  (the year, the killer's name, the act with its numbers, then the chilling reason: the 秋葉原 model below) and
  "only what belongs to the crime, no profile of the killer" are replaced:
  1. **The subject**: as before, a killer caught, tried and judged, an adult; **first the cases with a long pressure
     behind them**, above all inside a family (a parent and a child, a couple), with a reason a viewer can feel.
  2. **The hook says the year, the place and who stood against whom, plainly** (「2018年、滋賀県。教育熱心な母と、
     その期待に応えようとした娘のあいだで、事件は起きました。」): the relationship, not yet the act. The shock is carried
     by the title on screen (`"masthead"`, 「医学部9浪 母親殺害事件」) and by the caption's first line. The killer's
     name comes in the second sentence.
  3. **The body is the killer's life told as the road to the crime, in the order it happened**, from where the
     pressure began: every step heavier than the one before, every step a concrete act (a lie to the relatives, the
     phone taken away, an iron pipe, kneeling in the garden). A detail of the life that does not push towards the
     crime is still left out (owner, 30/11/2026, of 「静岡の工場で働く25歳の派遣社員」: "đừng viết những chi tiết k liên
     quan kiểu này").
  4. **The peak**: the last push (a real line or act), the night of the crime, and **the killer's own words** (the
     post, the statement), quoted.
  5. **After the crime**: the verdict and the turn (a confession, what the killer says now). The end is the killer's
     words now, or one short line of the narrator's lesson, as the model ends.
  6. **A line the owner writes is kept as written**: only a wrong year, name or figure is corrected, and said so (owner,
     when Claude softened his 「trả đũa」 into the court's word 抗議: "sao m lại thay đổi rồi, m thấy câu của m hay hơn à").
  7. **True and fair**: what the police, the courts, the press and the books on the case made public; a verdict as the
     court gave it; a suspect not yet judged is not named; no rumour that accuses a named person (名誉毀損). The victims
     are never shown; no blood, no bodies, no word of how a body was cut. The narration has no hedging words (the model
     says 「〜そうです」「〜といいます」; common rule 10): what rests on one report or a book goes in a ※ note.
  8. 61–65 s, measured with `tools/readings.py` (the model runs 9 min 27 s; the owner has not asked for long videos).
- **Must — the pictures** (owner: "hình ảnh sẽ dùng hình thật của hung thủ, hiện trường, công an v..v"): real
  photographs of the killer (the press photographs of the arrest, the trial), the scene, the police, the firefighters,
  the court; never a victim's face. **The life before the crime** (3/12/2026, after the model, which shows stock
  footage of unnamed actors and one real photograph of the killer) is shown by pictures **with no face in them**
  (hands, backs, things: a desk of workbooks, a phone, a garden at night, a hospital corridor), dark and cool like the
  model; a ※ note of the caption says they are イメージ. The words that carry each step stand big on the picture as
  the scene's headline (the model's 二人暮らし, 不合格, 尽く落ちる).
- **Must — the hook picture is the killer on the scene** (owner, of the first trial, which opened on the burning
  studio alone: "hình hook có thể dùng hình hung thủ ko, hoặc là tách nền hung thủ ra rồi cho lên cùng với hiện
  trường"): the killer cut out of a press photograph (rembg, model `isnet-general-use`; keep the largest part of the
  mask, fade the cut edges) and laid over a photograph of the scene, his face in the upper half, a thin white edge and a
  soft shadow round him; kept as `stories/media/<story>/hook-<name>.jpg` with its `.credit.txt` (both sources), asked
  for by a `file:` search (one more push at stage `find` before the render), picked with `"depth": false`. Common
  rule 15 ("not a collage") does not hold for this hook. The first trial's composite:
  `stories/media/2026-11-30-thu-jiken-kyoani/hook-aoba-studio.jpg`. **The killer is cut out from the head to the chest,
  never a head alone** (owner, 2/12/2026, of the first 座間 hook, where the shoulders faded into the scene: "ảnh nền chưa
  ổn lắm, nta k xem, m tách nền kiểu gì mà giữ lại mỗi cái đầu thôi v"): the person large on one side, made sharper
  (`news/enhance.py`, `four_times`), the scene darkened and cooled, its foot dark, so that the body goes into the
  shadow where the hook line is printed (`stories/media/2026-12-02-zama-shiraishi/hook-shiraishi-tape.jpg`). The hook
  stays the killer on the scene under the rules of 3/12/2026 too (common rule 15: the first picture shows the main
  person's face).
- **The frame: `"style": "jiken"`** (`news/render.py`; owner, of the trial #117: "kênh 13 khá ổn"; before: "mình sẽ có cái tiêu đề trên đầu video: những vụ án
  chấn động nước nhật, ở dưới sẽ ghi tên vụ"): the `jidai` frame with a taller title bar of two rows, the series
  `"kicker": "日本を震撼させた事件"` in white on a red band and the case (`"masthead"`, 「京アニ放火殺人事件」) in big
  yellow type under it; pace 1.25 / 0.05 / 0.15, `"voice": 2.4`, a dark quiet piano at 0.7.
- The issue: `python tools/video_issue.py 13 …` (title `[13. Vụ án chấn động] <Japanese title> — <Vietnamese
  idea>`; `jnews-busy` while working, `jnews-done` after); its table in `DA-LAM.md` "Vụ án chấn động", made with the first video.
- **The model of 3/12/2026** (the trial script, 64.0 s at 1.25, 16 sentences; `say`: 桐生 きりゅう; for the ※ notes:
  the lie to the relatives, the correspondence courses and her words now come from the model video and 齊藤彩
  『母という呪縛 娘という牢獄』; the iron pipe, the phone smashed and the kneeling in the garden, the post and the 10 years
  on appeal from 現代ビジネス and 文春オンライン; the bath together and the mother's 「あんたが我を通すから…」 of the model
  were not found in the press and were left out):
  2018年、滋賀県。教育熱心な母と、その期待に応えようとした娘のあいだで、事件は起きました。娘の名前は、桐生のぞみ。母は、
  一人娘を医者にすると決め、通信教育の教材ばかりを買い与えます。ところが娘は、国立大学の医学部に落ちてしまいます。すると
  母は、親戚に「医学部に合格した」とうそをつき、娘にも話を合わせるよう命じました。そこから、9年間の浪人生活が始まります。
  母は娘の携帯電話を取り上げ、一日の時間を、すべて管理しました。成績が足りないと、鉄パイプで殴ることもありました。やがて
  看護学科に入った娘は、病院から看護師の内定をもらいます。それでも母は内定を断らせ、助産師になれと迫りました。隠していた
  スマホが見つかると、母は娘を庭で土下座させ、スマホを叩き壊しました。看護師になりたいと打ち明けた娘を、母は夜通し責め
  続けます。その深夜、娘は眠った母の命を奪い、SNSにこう書き込みました。「モンスターを倒した。これで一安心だ」。控訴審で
  殺害を認めた娘に言い渡されたのは、懲役10年。娘はいま、こう話しています。「母と暮らしていた浪人生活より、今のほうが、
  気持ちとしては楽です」
- **The models of 30/11/2026** (written under the replaced rules; approved then: "ổn", "ok ổn"; not built yet but for the 10-second trial #117; their facts
  were checked through press search results, read again before the build; `say` for the names: かとうともひろ,
  あおばしんじ, 京アニ きょうアニ):
  - **秋葉原通り魔事件** (63.3 s at 1.25, 13 sentences; the first three are the owner's hook):
    2008年、加藤智大は、掲示板に「時間です」と書き込み、その23分後、秋葉原の人ごみにトラックで突っ込みました。7人が死に、
    10人が重軽傷を負いました。そして、その理由はぞっとするものでした。掲示板で自分になりすました人たちに、仕返しをするため
    だけだったのです。その7時間前、加藤はこう書き込んでいます。「車でつっこんで、車が使えなくなったらナイフを使います」
    日曜日の昼、歩行者天国の交差点に突っ込んだ2トントラックは、5人をはね、3人が亡くなります。トラックを降りた加藤は、
    刃渡り13センチのダガーナイフで、通行人や警察官を、次々に12人刺していきました。交番から駆けつけた警察官が、一人で
    立ちはだかり、加藤は取り押さえられます。ここまで、わずか3分ほどでした。事件までの3週間あまりで、加藤の書き込みは、
    3000回を超えていました。法廷で加藤は、事件をニュースで知らせれば、なりすましの嫌がらせがやむと思ったと語っています。
    翌年、ダガーナイフは持つことが禁止され、秋葉原の歩行者天国は、2年7か月のあいだ止まりました。2015年に最高裁で死刑が
    確定し、2022年7月26日、加藤智大の死刑が執行されました。
  - **京アニ放火殺人事件** (62.6 s, 14 sentences):
    2019年、青葉真司は、京都アニメーションのスタジオにガソリンをまいて火をつけ、36人を殺しました。32人が重軽傷を負いました。
    理由は、自分の小説を、京アニに盗まれたという思い込みでした。その朝、青葉は、ガソリンスタンドで、携行缶2つに40リットルの
    ガソリンを買っています。午前10時半すぎ、第1スタジオに入った青葉は、ガソリンをまき、火をつけました。炎と黒い煙は、
    またたく間に、建物の中に広がります。亡くなった36人は、みな京アニで働く人たちで、戦後の殺人事件で最も多い犠牲者でした。
    青葉自身も、全身の9割以上にやけどを負い、近くの路上で警察に確保されました。医師たちは手術を重ね、青葉の命を救います。
    青葉は以前、京アニのコンテストに小説を応募し、落選していました。法廷で青葉は、そのアイデアを京アニにパクられたと、
    言い続けます。京アニの社長は、「被告の思い込み」だと証言しました。応募は600作を超え、青葉の作品は、あらすじの段階で
    落ちていたのです。2024年1月、死刑を言い渡された青葉は、自ら控訴を取り下げ、死刑が確定しました。
    (※ notes: the 40 litres are the police's account in the press; 「戦後最多」 is the press's word; the defence asked
    for the withdrawal of the appeal to be void, and the Osaka High Court held it valid in March 2026.)
- **Next cases proposed** (not chosen by the owner): 地下鉄サリン事件, 市橋達也 (two years and seven months on the run),
  福田和子 (caught 21 days before the time limit), 大久保清, 宮崎勤, 附属池田小事件 (宅間守), 和歌山毒物カレー事件 (林眞須美, who
  still says she is innocent: say so in the caption). Made: 秋葉原 (#127), 座間 (#139).

### 12. Psychology explainers (until 1/12/2026: ghost stories) — STOPPED 4/12/2026 (was channel 14)
**Stopped on 4/12/2026** (the section "The 14 channels after 4/12/2026"; its videos drew 101–141): channel 14 (Hoàng gia 4) now makes 「皇室の…3選」, a new
format with no rules yet. This block is the record.
**The ghost-story rules are dropped** (owner, 2/12/2026, sending three full-length re-cuts of the TikTok account of
心理学チャンネル「深淵回廊」 — 「IQ70とIQ160は見えている世界が違う」, 「本当に頭が良い人は何を考えているのか」,
「言語化が上手い人の脳内の仕組み」: "phân tích kịch bản/cách làm hình ảnh/âm thanh của 3 video này, kênh này sẽ
chuyển qua làm dạng này (xoá các luật cũ của riêng kênh kinh dị này)"). Its rules below were set the same day by the
owner's steps: six drafts of one script, corrected each time, a 43-second trial in 2D ("ổn"), then the whole video
(issue #143, `2026-12-02-hitonome-sakkaku`). Nothing of the ghost-story block is borrowed.
- **What the model videos do** (Claude's reading, told to the owner; their sound could not be heard, the files had
  none): the narrator's だ調 with あなた and 今夜; short phrases cut by commas; a ladder or a list as the thread
  (「この帯域の人に、世界は、こう見えている」「だから、困ることは、こうなる」); names of real research; a line that
  turns a point round (「困った人ではない。困っている人だ」); an end with something to do, a question for the comments
  and a kind word. They run 10 minutes and more; ours do not.
- **Must — the writing**:
  1. **One everyday situation carries the whole video** (owner: "Gọn gàng trong 1 tình huống, k cần mồi bằng câu
     hỏi- trả lời nữa"): a moment every viewer has lived (in the model: one word stuck in a meeting, the silence
     coming back at night, the colleague who has already forgotten). It opens the video, every point is told inside
     it, and the end comes back to it.
  2. **Straight into the points.** No promise of what comes later (owner, of 「最後に、初対面の人が本当はあなたを
     どう思っているのか、その答えを話します」: "Bỏ cái này, vào thẳng 3 ảo giác luôn"), no question asked to be
     answered later, no mystery to keep people waiting.
  3. **Each point in the same order**: what the person believes (「…という錯覚」), what really happens, the name
     psychology gives it, at most one figure from the research, and one short line that turns it round
     (「スポットライトは、周りがあなたに当てていたのではない。あなたが、自分に当てていたのだ。」).
  4. **Every sentence follows from the one before, and one thing keeps one word** (owner, of two lines that did not
     link, 「Tiếng ai đó khẽ hắng giọng. Vậy mà người ngồi bên cạnh đã chẳng còn nhớ gì.」: "cái này nối với nhau kiểu
     gì, làm ơn"; before that: "ổn về nội dung, nhưng câu từ thì chưa ổn", "vẫn thấy k hay như bản mẫu t gửi"). The
     narrator speaks だ調, to あなた, in short phrases.
  5. **Only what research shows**, the studies named in the caption's ※ notes and in `credits.txt`; never a
     diagnosis or a treatment.
  6. **The end**: back to the opening situation as a picture (「あの人は、もう、覚えていない。」), then one question for
     the comments about the viewer's own case (「3つの錯覚のうち、あなたに一番当てはまったのは、どれだったか。」).
  7. **The length is the approved script's** (owner, 2/12/2026: "k cần ép thời gian, chốt kịch bản như nào thì làm
     như thế thôi"): common rule 3 (61–65 s) does not hold for this channel, common rule 2 (never under 61 s) does.
     The owner first asked for 120–140 s ("phải cuốn, học cách giữ chân khán giả của nó"), then "Cho kịch bản ngắn
     lại"; the first video ran 93.4 s. The length is measured with `tools/readings.py` before it is given.
- **Must — the making: drawn in 2D with Remotion** (owner: "cái này dựng 2d bằng remotion đc đó nhỉ", then of the
  trial "ổn"). The pictures are drawn by code in `japan-remix-video-factory` → `doodle/remotion/` (the kit of the drawn
  videos), no photograph and no AI picture. The lay-out is the model's: a dark page, the channel line with a short red
  rule, the title in two big rows with its key words red, the picture 16:9 across the middle with the chapter at its
  corner and the words at its foot phrase by phrase, the chips of the points under it, the lower third empty; one
  person (a man in a blue suit) carries the situation; a new picture every 2–5 s, cross-faded. **The pictures were
  redrawn on 2/12/2026** (the owner had Claude judge the first form, 5/10 against the models, then chose to redraw it
  in code: "A, cải thiện cẩn thận vào, đừng để lần sau soát lại vẫn ra 1 đống lỗi"): adult people, never round cartoon
  faces; rooms with light and shade in one palette (night blue, lamp amber); the camera moving in every picture and
  standing in many places (behind the colleagues, over a shoulder, a close face, a reflection); every idea a thing in
  the room with a pinned card, never a chart or an icon alone on an empty background (`src/KokoroArt.tsx`). Before
  the render, two frames of every picture are looked at full size (nothing that matters under the words at the foot
  or the chapter at the top left). The detail is in the last section of `doodle/README.md` of that repo.
- **How a video is made** (the first one): the issue with `python tools/video_issue.py 14 …` here; the story
  `doodle/stories/<name>/story.json` in the remix repo (voice 青山龍星, pace 1.25 / 0.05 / 0.15, the music file in the
  story folder); `bash tools/setup_session.sh doodle` there (if it hangs on the voice step once the engine answers on
  127.0.0.1:50021, stop it and run `npm ci` in `doodle/remotion`); `python -m doodle.voice doodle/stories/<name>`; its
  `out/timing.json` copied to `doodle/remotion/src/timings/<name>.json`; a composition in `src/` timed on it; `npx
  remotion render src/index.ts <id> ../stories/<name>/out/picture.mp4 --muted --concurrency=4
  --browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`;
  `python -m doodle.sound doodle/stories/<name>`; one look at a frame a second. Then here: the caption in
  `captions/<date>-<name>.txt`, the line in `DA-LAM.md`, and the folder `<date>-<name>/` on `renders` (`video.mp4`,
  `caption.txt`, `subtitles.srt`, `cover.jpg`, `credits.txt`, `status.json`), pushed from a light copy of that one
  folder (`git clone --no-checkout --depth 1 --filter=blob:none --branch renders …`, `git sparse-checkout set
  --no-cone '/<folder>/'`), never the whole branch.
- **A source video the owner sends is retold too** (3/12/2026, issue #153, `2026-12-03-uso-boro`, 123 s): a Vietnamese
  video of 5 min 14 s, "6 ways to make a liar give himself away without proof"; the owner: "viết xuống còn 2p", then of
  the script "ok dựng đi" (a first script of Claude's own on the same day, a dinner party and three illusions, was
  turned down: "như cứt"; a second, on asking for help, was set aside for this source). What was done: its six ways
  and its examples kept in its order, told in our own words inside one situation (the partner who says 「残業だった」);
  its claim of "over 60 % more effective" left out (no study found); two real studies put in (a 4-second silence,
  Koudenburg, Postmes & Gordijn 2011; the reverse order, Vrij et al. 2008) and the source's own warnings kept (a
  reaction is not proof). So a "N ways" video stands beside the "3 illusions" one; the rules above hold for both. Its
  chips are the six ways (`src/PsyFrame.tsx`, the lay-out shared by the channel's videos after the first).
- **Not settled**: the channel's name (「心理のはなし」 stands in on screen), the issue title (`[14. Truyện kinh dị]`
  until the owner renames it), the music (Satie's Gnossienne 1, La Pianista, public domain on Commons: Claude's
  choice). Claude proposes the subjects.
- **The model** (the first video, 93.4 s at 1.25, 25 sentences; studies: Gilovich, Medvec & Savitsky 2000; Savitsky &
  Gilovich 2003; Savitsky, Epley & Gilovich 2001):
  会議で、一言だけ、言葉に詰まった。その夜、布団に入っても、そのときの沈黙が、頭の中で何度もよみがえる。ところが、隣の席の
  同僚は、そんなことをもう覚えていない。同じ会議室にいたのに、二人には、まったく違う世界が見えていたのだ。人の目が気になっ
  てしまうのは、気が弱いからではない。あの会議室で、あなたの頭の中には、3つの錯覚が起きていた。一つ目は、あの瞬間、全員が
  自分を見ていた、という錯覚。だが実際には、ほとんどの人は、手元の資料か、次の自分の発言のことを考えていた。心理学では、
  これをスポットライト効果と呼ぶ。人は、自分が見られている量を、実際のおよそ2倍に感じてしまう。スポットライトは、周りが
  あなたに当てていたのではない。あなたが、自分に当てていたのだ。二つ目は、顔が熱くなったのも、声が上ずったのも、全部ばれ
  ていた、という錯覚。これは、透明性の錯覚と呼ばれる。話し手が思うほど、聞き手は、緊張に気づいていない。あなたの焦りは、
  会議室の誰にも、ほとんど見えていなかった。三つ目は、あの一言で、自分の評価が下がった、という錯覚。だが、失敗を見ていた
  人は、本人が恐れるより、ずっと甘く評価することがわかっている。同僚が見ているのは、あの一言ではなく、毎日のあなただから
  だ。3つの錯覚に共通しているのは、あなたが自分を、周りよりずっと厳しい目で見ている、ということだ。人の目が気になるの
  は、それだけ、周りの人を大切にしている証拠でもある。だから今夜、布団の中で、あの一言がまたよみがえったら、隣の席の同僚
  の顔を思い出してほしい。あの人は、もう、覚えていない。コメント欄で聞かせてほしい。3つの錯覚のうち、あなたに一番当て
  はまったのは、どれだったか。
- What stays of the ghost-story time: its one video, `2026-12-01-hasshaku` (#129), in `DA-LAM.md`; its pictures in the
  library (`hasshaku`, `kaidan`, `inaka`, `jizo`); the engine part, a line heard in the source's own sound (the bullet
  in "The 14 channels after 30/11/2026").

### 8. Films and stories — no video made yet — NOT A CHANNEL
- **The chat of this kind** (owner, 26/11/2026: "Ở chat này mình sẽ chỉ làm riêng nội dung về phim hoặc là chuyện.
  Như tao đã nói, mày chỉ cần để ý đến luật chung và luật riêng của kênh này, còn những luật của kênh khác thì
  không cần quan tâm") makes film and story videos only. The owner named it with the business kind ("Tao định đẻ
  thêm 2 loại nội dung cho video này, 1 loại sẽ dành cho doanh nhân, chính trị gia v...v, 1 loại sẽ là
  phim/truyện").
- **Films and stories = film reviews.** Claude warned that in Japan a video telling a whole film with its footage is
  ファスト映画 (arrests in 2021, 500 million yen of damages) and proposed behind-the-scenes stories instead; the owner
  answered "TikTok vẫn cho làm review phim mà". So reviews are made, in our own words with our own comment (the
  film's dialogue is not read out at length). The angle is a question about a film, the owner's example: "vì sao khi
  xem mộ đom đóm những người cứng rắn nhất cũng sẽ khóc".
- **How a video of this kind is made** (owner: "tao sẽ gửi cho mày một video khá dài khoảng 10 phút, hoặc là
  tao sẽ gửi cho mày một kịch bản dài. Sau đó mày sẽ dựa vào đó để dựng lại một kịch bản mới khoảng 3 phút, 2 đến 3
  phút thôi. Sau đó thì phần hình ảnh thì có thể lấy ở video tao gửi, nhưng mà mình sẽ chỉ làm khoảng 5 giây đầu hook
  là video, còn đoạn sau mình sẽ dùng hình ảnh"): the owner sends a long source (a video of about 10 minutes, or a
  long script); Claude writes a new script of **2–3 minutes** from it, shown in the chat and approved before anything
  is built; **the first about 5 seconds (the hook) are moving footage** from the owner's video, everything after is
  still pictures (frames of the owner's video, `tools/video_frames.py`, and the searches).
- **Length**: 2–3 minutes are the owner's words for the film channel, so up to 180 s here; it is the only kind
  longer than 61–65 s (common rule 3, owner 26/11/2026: "trừ phim ra, còn lại cho về hết 61-65s").
- **To start from**: the `band` frame with a narrator (`"host"`), as the short the owner showed.
- **Not settled yet** (Claude's proposals, the owner has not answered): the seal `映画の裏話`; the issue title
  `[Phim] …`; a narrator character (proposed: a cinema attendant in uniform holding popcorn, drawn by ChatGPT on
  green like the samurai); the speed and the music.
- **What the engine lacks for it**: a clip comes from Commons or from an https address only (`video:` in
  `news/find.py`): the hook clip of the owner's video needs `video:file:stories/media/<story>/<name>.mp4`, to be
  added and tried on the first source video (the owner approves the trial). The words of a source video are read from its burnt-in captions; when it has
  none, `tools/listen.py` takes its speech down (above); only if that fails, ask the owner for the script as text.
- A first script was drafted before the owner described this way of working (火垂るの墓, about 70 s, in the chat of
  26/11/2026, not approved): it is rewritten to 2–3 minutes from the owner's source when it comes.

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
- `"style": "kami"` (block 9, 30/11/2026) and `"style": "nazo"` (block 10, 30/11/2026): the frames of the goods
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
   - `"style": "goods"` (owner, 21/11/2026, the goods channel made in this repo: "Ko làm ngay trên repo này đc à"; the
     owner chose "kiểu 3" among three drawn proposals): a ranking of products from a video the owner sends. A light
     page; at the top the product's card (600 square) with the rank on a red ribbon (the scene's `label`, e.g.
     `第4位`); the product's name on a black bar (`headline`, one line); below, a tall card (960×760) with the footage
     of the product in use (`photo`); the line spoken on a yellow bar at the foot. Each scene names its product card
     with `"product": {"pick": "<k>-<n>", "focus": [x, y]}` (a still of the package; only in this style). Between
     ranks the card turns away (`"cut": "flip"`, the default of this style). One clip a rank is fine: a clip shorter
     than its place plays a little slower so that it lasts (`news/render.py`, `Scene.shot`). Cut the source's
     footage and package stills with ffmpeg, sharper and more vivid (owner, 21/11/2026: "nên làm nét, và làm cho
     video đậm màu hơn"): clips `crop=576:720:0:0,scale=864:1080:flags=lanczos,unsharp=5:5:0.9:5:5:0.0,
     eq=saturation=1.3:contrast=1.06` (the source's captions and TikTok marks lie below y 720), stills scaled 2×
     with the same sharpening and colour. Use `"fx": {"motion": true, "text": true}` (the mincho face does not suit
     this frame). Example: `stories/2026-11-21-seria-top4.json` (count down 4 → 1, script approved by the owner).
     **A ranking video opens with "トップ10" as its first word** (owner, 24/11/2026: "luôn bắt đầu bằng dạng: top
     10 …", "của mình sẽ đưa top .. lên đầu"): the source's own hook words follow it, e.g. the source's
     「知らなきゃヤバい マジで便利なセリアの神商品10選」 becomes 「トップ10！知らなきゃヤバい、マジで便利なセリアの神商品。」
     (keep the source's hook words, do not invent a new hook: the owner rejected new ones). Length 62–66 s
     (owner, 24/11/2026: "chỉ cần 62-66s thôi, phải cuốn"), count down from the lowest rank. Pictures: mostly web
     searches (package, product, shop), the source's footage only for moments hard to find (owner, 24/11/2026:
     "nhớ là phải tìm cả ảnh bên ngoài, đừng dùng nguyên video gốc"). Examples: `2026-11-24-osaka-okashi`,
     `2026-11-24-seria-10-6`, `2026-11-24-boom-10-6`.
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
