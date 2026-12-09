# Hướng dẫn cho bên viết kịch bản — 14 kênh (chốt ngày 8/12/2026)

File này nằm ở gốc repo `japan-news-video-factory` (`HUONG-DAN-BEN-KICH-BAN.md`). Bản tiếng Anh cho Claude nằm ở
đầu file `CLAUDE.md` của cùng repo, mục "What the script side pushes: the story file of each frame"; kênh 8 xem đầu
`CLAUDE.md` của repo `japan-remix-video-factory`. Khi một khung đổi cách ghi, Claude sửa cả hai nơi.

Ba khung mới (`bbs`, `2ch`, `countdown`) đang chờ chủ kênh duyệt trên ba bản thử ngày 8/12/2026, khung `xpost` của
kênh 13 trên bản thử ngày 9/12/2026; chủ kênh đổi gì thì file này được sửa theo.

## 0. Từ 9/12/2026: tập trung sản xuất 6 kênh — 4, 6, 8, 12, 13, 14

Chủ kênh gửi trang TikTok của 6 tài khoản: *"bọn mình sx tập trung làm 6 kênh này"*. Claude dò số kênh của từng tài
khoản theo các video trên trang (`python tools/video_issue.py --list` đánh dấu ★ sáu kênh này):

| Kênh | Tài khoản TikTok | Làm gì (từ 8/12/2026) | Cần gì trước video đầu |
| --- | --- | --- | --- |
| 4 | スターの心に残る瞬間 `@koshitsu_kioku` | Sao Nhật B — cắt từ video YouTube chủ kênh gửi | chủ kênh thả video vào hộp `nguon-kenh-04` (đã có, đang trống) |
| 6 | あの日の昭和 `@anohi_showa12` | Thế chiến 2 — đoạn cắt xen ảnh tư liệu | chủ kênh thả video vào hộp `nguon-kenh-06` (đã có, đang trống) |
| 8 | `user5522168588157` | Từ 9/12/2026: một nghề ở Nhật, người làm nghề tự kể (xưng 私) — lời sâu sắc, bài học, tiền bạc; ảnh tìm được — repo `japan-remix-video-factory` (mục 3.6) | không cần gì: có kịch bản là dựng (video mẫu #58) |
| 12 | 家族の健康ノート `@kazoku_kenko_1` | Truyện 2ch gia đình A — khung `2ch` (mục 3.2) | không cần gì |
| 13 | (tên bị che trên ảnh) | Từ 9/12/2026: truyện tự kể (私) như một bài đăng dài trên mạng xã hội — khung `xpost` (mục 3.7) | không cần gì: có kịch bản là dựng |
| 14 | 命を救った決断 `@inochi_no_ketsudan` | Tình huống 60 giây — khung `countdown` (mục 3.3) | tốt nhất 16–20 tranh vẽ riêng cho bài; không có thì Claude tìm ảnh |

Trang của 6 tài khoản vẫn là nội dung cũ (trước 8/12/2026): chưa kênh nào có video loại mới. Phiếu của 6 kênh này được
Claude dựng trước; kênh 1 vẫn dựng như cũ; phiếu kênh khác vẫn dựng, sau 6 kênh này.

## 1. Mỗi video, bên kịch bản làm 5 việc rồi đẩy lên `main`

1. Đọc `DA-LAM.md` của repo để không viết trùng chuyện đã làm.
2. Mở phiếu: `python tools/video_issue.py <số kênh> "<tên tiếng Nhật>" "<ý chính tiếng Việt>"` → lệnh in ra số phiếu.
   Không gõ tên phiếu bằng tay. `python tools/video_issue.py --list` in bảng 14 kênh.
3. Viết file kịch bản (mẫu ở mục 3) với `"stage": "script"` và `"issue": <số phiếu>`.
4. Đo và sửa cách đọc: `python tools/readings.py stories/<tên>.json` → nhắm **63–64 giây**; chữ nào máy đọc sai thì
   đổi dòng đó thành `{"text": "…", "say": "<cách đọc bằng kana>"}` rồi đo lại. Kiểm tra file:
   `python -m news.custom stories/<tên>.json` (phải in `OK`).
   **Công cụ đo đã được chỉnh lại ngày 8/12/2026** (lấy bản mới trên `main` trước khi đo): nó đếm đúng mọi chỗ
   giọng ngắt (`…`, `！？`, `」「`, `〜`, `→`, `【】`, dấu cách), lệch trung bình 0,3 giây, nhiều nhất 1,2 giây. Bài đã
   đo 63–64 giây bằng bản cũ thì đo lại. Muốn con số chính xác tuyệt đối: chạy `bash tools/voicevox_session.sh`
   một lần (tải máy đọc giọng, 1,9 GB), sau đó công cụ in thêm dòng `measured with the voice engine` — đó là độ dài
   thật của video (trên 5 video đã dựng, lệch nhiều nhất 0,13 giây).
5. Viết caption `captions/<tên>.txt` (mục 4), kiểm tra bằng `python -m news.captions captions/<tên>.txt`.

Đẩy `stories/<tên>.json` + `captions/<tên>.txt` lên `main`. Máy chỉ kiểm tra file và gắn nhãn `jnews-plan` lên phiếu;
chưa tìm ảnh, chưa dựng gì. Claude nhận phiếu, thêm ảnh / đoạn cắt / nhạc và dựng **đúng nguyên văn** kịch bản.

Tên file: `stories/<năm-tháng-ngày>-<tên-ngắn>.json`, chỉ dùng chữ thường không dấu, số, dấu `-` (ví dụ
`2026-12-09-gibo-3000man.json`). **Không** viết `searches`, `photo`, `music`: phần đó của Claude.
Mọi video đọc bằng một giọng nam 青山龍星; các nhân vật được phân biệt bằng hình trên màn hình, không phải bằng giọng.

## 2. Kênh nào ở repo nào, dùng khung gì

| Kênh | Tên (đầu tên phiếu) | Repo | `style` | Hình |
| --- | --- | --- | --- | --- |
| 1 | Hoàng gia Nhật trước Reiwa | news | `story` / `album` / `magazine` / `band` + con dấu `kicker` | ảnh thật Claude tìm |
| 2 | Review phim A | news | `band` (video nguồn dọc: `full`) | đoạn cắt từ video chủ kênh gửi |
| 3 | Sao Nhật A | news | `band` hoặc `magazine` (nguồn dọc: `full`) | đoạn cắt từ video chủ kênh gửi |
| 4 | Sao Nhật B | news | như kênh 3 | như kênh 3 |
| 5 | Review hoạt hình A | news | `band` (nguồn dọc: `full`) | đoạn cắt từ video chủ kênh gửi |
| 6 | Thế chiến 2 | news | `band` hoặc `story` | đoạn cắt + ảnh tư liệu thật Claude tìm |
| 7 | Truyện bảng tin | news | `bbs` | máy tự vẽ bảng tin |
| 8 | Tâm lý hoạt hình 2D (tên tài khoản; từ 9/12/2026 làm "một nghề ở Nhật") | **remix** | (file riêng, mục 3.6) | ảnh Claude tìm |
| 9 | Chuyện thật ít người biết 3選 | news | `showa` | ảnh thật Claude tìm |
| 10 | Review hoạt hình B | news | như kênh 5 | như kênh 5 |
| 11 | Review phim B | news | như kênh 2 | như kênh 2 |
| 12 | Truyện 2ch gia đình A | news | `2ch` | máy tự vẽ bảng thoại |
| 13 | Truyện 2ch gia đình B (tên tài khoản; từ 9/12/2026 làm dạng bài đăng) | news | `xpost` | chữ đen trên nền trắng, tranh minh hoạ nhảy ra theo câu (Claude tìm) |
| 14 | Tình huống 60 giây | news | `countdown` | ảnh phủ kín màn hình (có người đưa, hoặc Claude tìm) |

Máy chặn (báo `WRONG CHANNEL?`) khi: `bbs` không nằm ở phiếu kênh 7; `2ch` không ở kênh 12; `xpost` không ở kênh
13; `countdown` không ở kênh 14; `showa` không ở kênh 9; kênh 1 thiếu một trong ba con dấu `皇室の物語` / `皇室の話題` / `皇室秘話`; kịch bản
kênh 8 đẩy nhầm sang repo news. Các cặp kênh giống nhau (3–4, 5–10, 2–11) máy không phân biệt: số kênh trên
phiếu chính là tài khoản đăng.

## 3. Mẫu file kịch bản của từng khung

Phần chung của mọi file ở repo news:

```json
{"title": "<tên tiếng Nhật, không hiện trong video>", "date": "2026-12-09",
 "stage": "script", "issue": 201, "style": "<khung>",
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [ {"lines": ["một câu", {"text": "một câu khó đọc", "say": "cách đọc bằng kana"}]} ]}
```

### 3.1 Kênh 7 — `bbs` (truyện bảng tin)

```json
{"title": "…", "date": "2026-12-09", "stage": "script", "issue": 201, "style": "bbs",
 "kicker": "深夜の掲示板",
 "masthead": "妻に毎月3万円も渡しているのに出て行かれた",
 "keywords": ["3万円", "離婚通知"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"lines": [
    {"text": "「専業主婦の妻に毎月3万円も渡しているのに出て行かれた。俺が悪いですか？」。", "who": "スレ主"},
    "深夜の掲示板への投稿が、一夜で大炎上しました。",
    {"text": "掲示板の住民からは「それは奴隷扱いだ」「今すぐ弁護士から通知が来るぞ」と批判が殺到します。", "who": "名無しさん"},
    {"text": "数日後、夫が最後に書き込んだ「すべて失いました」という一行に…", "who": "スレ主", "tag": "数日後", "strong": true}]}]}
```

- `kicker`: tên bảng tin (thanh xanh). `masthead`: tiêu đề thread, **tối đa 45 chữ**, hiện to ở trên từ giây đầu.
  `keywords`: các chữ in đỏ.
- Dòng **có `"who"`** = một bài đăng hiện lên bảng đúng lúc giọng đọc tới: mỗi đoạn trong 「…」 là một bài của `who`;
  dòng không có 「」 (hoặc chỉ gồm 「…」) thì cả dòng là một bài. Muốn chữ trên bảng khác chữ trong 「」 thì thêm
  `"post": "<chữ trên bảng>"` (hoặc một danh sách). Mỗi bài tối đa **96 chữ**.
- Dòng **không có `"who"`** = lời người kể, hiện làm phụ đề dưới bảng.
- Tuỳ chọn cho một bài: `"reply": 3` (in 「＞＞3」), `"tag": "続報"` (nhãn nhỏ cạnh tên, tối đa 8 chữ),
  `"strong": true` (cả bài in đỏ — dùng cho cú lật của chuyện).
- Người mở thread (`スレ主`, `イッチ`, `投稿者`) tự in màu đỏ, người khác màu xanh. Không cần `headline`, `label`.

### 3.2 Kênh 12 — `2ch` (truyện 2ch gia đình; kênh 13 từ 9/12/2026 chuyển sang mục 3.7)

```json
{"title": "…", "date": "2026-12-09", "stage": "script", "issue": 202, "style": "2ch",
 "kicker": "2chスカッと",
 "masthead": "回復した義母が放った一言で家族の運命がひっくり返りました",
 "keywords": ["3000万円", "父の名義"],
 "cast": {"イッチ": "#1565c0", "義母": "#c62828", "夫": "#2e7d32", "スレ民": "#546e7a"},
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"lines": ["8年間も寝たきりの義母を一人で介護し続けた私に、回復した義母が放った一言で家族の運命がひっくり返りました。"]},
  {"lines": [
    {"text": "私の預金3000万円は全部、実の娘の義姉子に譲るわ。", "who": "義母"},
    {"text": "8年も丸投げしておいて用済み宣言！？", "who": "スレ民"},
    {"text": "でもこの一軒家、私の父の名義ですけど大丈夫ですか？", "who": "イッチ", "strong": true}]},
  {"lines": ["3日後、二人が泣きながら謝罪の電話をかけてきましたが、着信拒否にしました。"]}]}
```

- Như `bbs`, thêm `"cast"`: màu của từng nhân vật (`"#rrggbb"`). Mỗi câu thoại hiện thành một thẻ có vòng tròn và
  bảng tên đúng màu nhân vật — đây là cách phân biệt người nói.
- **`"text"` chỉ là lời nhân vật nói, không kèm tên và không kèm 「」 ngoài cùng** (tên đã hiện trên thẻ; viết tên
  vào `text` thì máy sẽ đọc cả tên).
- Dòng không có `"who"` là lời người kể (câu mở đầu, câu kết).
- `kicker`: nhãn đỏ; `masthead`: tiêu đề, tối đa 45 chữ.
- **Tranh minh họa (không bắt buộc).** Có tranh (vẽ hoặc AI) thì đẩy vào `stories/media/<tên>/` trên `main`, đặt tên
  `01.jpg`, `02.jpg`… theo thứ tự truyện, ghi trong phiếu tranh nào cho cảnh nào. Tranh **ngang** (khoảng 16:9, rộng
  ít nhất 1280), hiện trong ô giữa tiêu đề và bảng; bảng khi đó thấp hơn, chứa 1–2 lời thoại một lúc. Đã có tranh thì
  **cảnh nào cũng phải có** (cảnh đọc trên 6 giây: 2 tranh), không tranh nào dùng 2 lần, cùng một nhân vật thì giữ
  cùng một dáng vẻ ở mọi tranh. Không có tranh thì bảng chiếm cả trang như bản thử ngày 8/12.

### 3.3 Kênh 14 — `countdown` (tình huống 60 giây)

```json
{"title": "…", "date": "2026-12-09", "stage": "script", "issue": 203, "style": "countdown",
 "clock": 60, "kicker": "60秒の状況",
 "keywords": ["終電", "今すぐ降りろ"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"label": "終電", "headline": "終電の電車で", "lines": [
    {"text": "終電間際のガラガラの電車で、見知らぬ中年男性が突然私を怒鳴りつけ、", "quote": true},
    "人生最大の恐怖を味わいました。"]},
  {"label": "ルール", "value": "ルール1", "headline": "声を出さない", "lines": [{"text": "ルール1。", "quote": true}]},
  {"label": "無人駅", "headline": "今すぐ降りろ", "lines": ["すると次の小さな無人駅に停車した瞬間、…"]}]}
```

- `"clock"`: số giây đồng hồ bắt đầu đếm (10–180, bỏ trống = 60). Đồng hồ chờ câu đầu đọc xong rồi chạy tới 0 đúng
  chữ cuối, 10 giây cuối chuyển đỏ.
- Câu đầu là hook: `"quote": true`, **tối đa 56 chữ**. Câu đầu dài hơn thì tách làm hai dòng (phần đầu là `quote`,
  phần sau là dòng thường), không đổi chữ.
- Mỗi cảnh có `label` và `headline` (không hiện trong khung này, dùng để tra). Một cảnh = một ý, 1–3 câu.
- Cảnh có `"value"` là một **thẻ** đè lên ảnh (chữ `value` trắng, `headline` vàng to, có tiếng nhấn): dùng cho
  "Luật 1", "Bước 2", một lựa chọn. Dòng của cảnh đó là câu `quote` đọc thẻ.
- `keywords`: chữ in vàng trong phụ đề, đỏ trong hook.
- Ảnh nếu bên mày tự làm (vẽ hoặc AI): ảnh **dọc** ít nhất 1080×1920, đẩy vào `stories/media/<tên>/` trên `main`,
  đặt tên `01.jpg`, `02.jpg`… theo thứ tự truyện, ghi trong phiếu ảnh nào cho cảnh nào. **Một video 64 giây cần
  khoảng 16–20 ảnh**: mỗi ảnh hiện 3–4 giây, cảnh đọc trên 6 giây cần 2 ảnh, không ảnh nào dùng 2 lần, ảnh đầu rõ
  mặt nhân vật chính và khớp câu mở đầu, cùng một nhân vật thì giữ cùng một dáng vẻ ở mọi ảnh, trong ảnh không có
  chữ. **Mặt nhân vật nên nằm ở khoảng 1/5 đến 3/5 chiều cao ảnh**: phía trên là đồng hồ, phía dưới là phụ đề.
  Không đưa ảnh thì Claude tự tìm trên mạng: ảnh tìm được chỉ khớp lỏng với truyện (truyện là tình huống tự kể,
  không có ảnh thật của nó), nên ảnh làm riêng cho truyện là cách chính của kênh này.

### 3.4 Kênh 2, 3, 4, 5, 6, 10, 11 — cắt từ video chủ kênh gửi (`band`, nguồn dọc thì `full`)

```json
{"title": "…", "date": "2026-12-09", "stage": "script", "issue": 204, "style": "band",
 "kicker": "映画レビュー", "masthead": "ローマの休日",
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "depth": true, "text": true, "face": true, "enhance": true},
 "scenes": [
  {"label": "導入", "headline": "<tít của cảnh, tối đa 2 dòng, xuống dòng bằng \n>", "lines": [
    {"text": "<câu hook, tối đa 56 chữ>", "quote": true},
    "<câu tiếp theo>"]},
  {"label": "転機", "headline": "…", "lines": ["…", "…"]}]}
```

- Mỗi cảnh: `label` (nhãn ngắn), `headline` (tối đa 2 dòng), `lines`. `kicker` là con dấu ngắn của loại video (tự
  chọn). Với `full` không cần `masthead`.
- **Video nguồn không đẩy vào repo.** Chủ kênh thả vào "hộp" của kênh: GitHub → repo news → Releases → bản nháp
  `nguon-kenh-<hai chữ số>` (ví dụ `nguon-kenh-02`), bấm "Save draft". Trong phiếu ghi rõ **tên file video** và nếu
  được thì **mốc thời gian** của từng cảnh trong video nguồn (ví dụ "cảnh 3: 12:40–13:10").
- Claude cắt: đoạn chuyển động tối đa 5 giây, tắt tiếng gốc, sạch chữ và logo, không đặt hai đoạn liền kề cạnh
  nhau, không dùng lại một đoạn. Kênh 6 xen ảnh tư liệu thật. Kênh review (2, 5, 10, 11): kịch bản **không kể hết
  kết phim**.

### 3.5 Kênh 9 — `showa` (「…3選」) và kênh 1

Kênh 9:

```json
{"title": "日本に実在した、幻の民族3選", "date": "2026-12-09", "stage": "script", "issue": 205, "style": "showa",
 "keywords": ["戸籍", "サンカ"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"label": "幻の民族", "headline": "幻の民族3選", "lines": [{"text": "日本に実在した、幻の民族3選。", "quote": true}]},
  {"label": "1", "value": "1", "headline": "家を持たない人々", "lines": [{"text": "1つ目。", "say": "ひとつめ。", "quote": true}]},
  {"label": "1つ目", "headline": "山と川原の暮らし", "lines": ["昭和の中ごろまで、…", "川べりにテントを張り、…"]}]}
```

- Cảnh 1: tiêu đề 「…3選。」 là câu `quote`. Mỗi mục mở bằng một cảnh-thẻ (`"value": "1"`, `headline` = tên gợi
  của mục, dòng `quote` 「1つ目。」), sau đó 1–2 cảnh nội dung.

Kênh 1 (giữ nguyên như trước): file như phần chung, mỗi cảnh có `label`, `headline`, `lines`, câu đầu `quote`;
`style` là `story` / `album` / `magazine` (loại `皇室秘話`: `magazine` hoặc `band`), bắt buộc
`"kicker": "皇室の物語"` hoặc `"皇室の話題"` hoặc `"皇室秘話"`, và `fx` đủ 5 mục
(`motion`, `depth`, `text`, `face`, `enhance`).

### 3.6 Kênh 8 — repo `japan-remix-video-factory` (một nghề ở Nhật, người làm nghề tự kể)

**Từ 9/12/2026 kênh 8 làm dạng này** (chủ kênh: *"Làm về chủ đề công việc ở nhật đi, ví dụ cho vay nặng lãi, làm gái,
dọn xác v...vv, những công việc mà dễ viết thành kịch bản ấy"*, rồi *"viết luật cho kênh m chọn đi, kênh đó sẽ làm dạng
này"*): một người làm một nghề ở Nhật tự kể, xưng 私, nghề đó cho họ thấy gì về con người, tiền bạc, cuộc đời — tức là
"lời sâu sắc", bài học cuộc sống, tư duy tiền bạc của 3 video mẫu (`doodle/nguon/` của repo remix), nhưng kể từ bên
trong một nghề. Hình là **ảnh tìm được** phủ kín màn hình, chữ to ở giữa; không vẽ nữa. Tên phiếu vẫn là
`[8. Tâm lý hoạt hình 2D]` (đó là nhãn của tài khoản). **Video mẫu: `doodle/stories/kodokushi-genba`** (phiếu #58,
người dọn phòng người chết cô độc, 64,3 giây giọng đọc). Luật bằng tiếng Anh cho Claude: mục đầu `CLAUDE.md` của repo
remix.

**Kịch bản** (rút từ lời chủ kênh trên 3 kịch bản đầu):
1. **Một nghề, một người kể, một video.** Nghề ở Nhật người xem từng nghe mà chưa thấy từ bên trong, dễ thành chuyện
   (ví dụ của chủ kênh: cho vay nặng lãi, nghề đêm, dọn xác; 3 bài đầu: 特殊清掃, quán đêm Kabukichō, thám tử ngoại tình).
2. **Xưng 私, nói です/ます, lời chau chuốt** (chủ kênh: *"dùng từ tôi thôi thôi, kiểu: tôi làm nghề …"*, *"chau chuốt
   lại từ ngữ"*). Không giọng thô, không kể lại lời người khác (「…が言った深い言葉」).
3. **Không đọc tên video làm câu mở** (chủ kênh, về câu 「孤独死の部屋を片付けてきた特殊清掃員が言った、「心に刺さる」深い言
   葉。」: *"bỏ cái hook vớ vẩn đấy đi, m thử tự đọc xm có chấp nhận đc k"*). Câu 1: tôi là ai — nghề, có số thì thêm
   số (「私は、孤独死の現場を片付ける仕事をしています。」, 「私は探偵として、3000件の浮気調査を手がけてきました。」). Câu 2:
   điều đắt nhất nghề cho thấy — một câu nghe đi nghe lại, hoặc một sự trái ngược (「ご遺族から一番多く聞く言葉は、「関わりた
   くない」です。」).
4. **Rồi theo thứ tự**: 3–4 thứ cụ thể người kể thấy, nghe, chạm (mùi qua tường, thư chưa bóc, lịch dừng ở tháng mất,
   tiền mặt trong tủ) → cú xoay (「けれど、亡くなった人が、冷たい人間だったわけではありません。」) → 1–2 bài học ngắn, lời
   thường, hay theo kiểu 「AではなくBです」 → một lời với người xem (「今日、電話してください。」) → câu cuối quay về nghề, có
   điều mới (「「明日でいい」と思っていた人の部屋を、私は何度も片付けてきました。」).
5. **Người kể là nhân vật dựng** (gộp từ lời người làm nghề đó trên báo, sách): kể điều nghề đó thật sự cho thấy; không
   bịa sự việc hay lời nói của một người thật có tên. Caption có dòng ※ nói rõ (「語り手の「私」は、…の仕事をもとにした人
   物で、実在の特定の人ではありません。」); con số trong kịch bản phải đúng, nguồn ghi trong cùng dòng ※.
6. **63–64 giây, đo bằng máy**, 14–17 câu; đọc lại như người xem lướt qua trước khi gửi.

File: `doodle/stories/<tên>/story.json` và `doodle/stories/<tên>/caption.txt`. Mở phiếu **ở repo remix**:
`python tools/video_issue.py 8 "<tên tiếng Nhật>" "<ý chính tiếng Việt>"`.

```json
{"title": "孤独死の現場を片付ける私が、遺族から一番多く聞く言葉", "issue": 58,
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15},
 "lines": [
   {"text": "私は、孤独死の現場を片付ける仕事をしています。"},
   {"text": "ご遺族から一番多く聞く言葉は、「関わりたくない」です。", "end": true},
   {"text": "この国では毎年2万人以上が、…", "say": "このくにではまいねん…"}]}
```

- Mỗi dòng là `{"text": …}`, thêm `"say"` khi cần, `"end": true` ở câu cuối của một phần (máy nghỉ một nhịp). Không cần
  ghi ảnh, nhạc: Claude tìm ảnh (chủ kênh duyệt bảng ảnh trước khi dựng) và thêm nhạc.
- Đo: `python tools/readings.py doodle/stories/<tên>` — nhắm **63–64 giây** như mọi kênh (máy từ chối video dưới
  61 giây).
- Caption theo mẫu `doodle/stories/kodokushi-genba/caption.txt`: dòng tiêu đề, 2–4 câu, các dòng ※ (người kể là nhân
  vật dựng, nguồn con số), dòng hashtag có `#shorts`, dòng cuối:
  `声：VOICEVOX:青山龍星　画像：ウェブ上の写真（出典は credits.txt）`. Dòng 「※一部の画像はAIで生成したイメージです。」
  do Claude thêm sau khi chọn ảnh (bên kịch bản chưa biết ảnh).

### 3.7 Kênh 13 — `xpost` (truyện tự kể như một bài đăng dài, từ 9/12/2026)

Ngày 9/12/2026 chủ kênh gửi video mẫu 「亡くなった同級生を41人目の卒業生にした話」 (197 giây, chữ đen trên nền trắng như
một bài đăng trên X, chỉ có nhạc piano) và bảo chọn kênh 4 hoặc 13; Claude chọn 13. Tên phiếu vẫn là
`[13. Truyện 2ch gia đình B]` (tên tài khoản). Nội dung như video mẫu: **một chuyện của người thường, người trong
chuyện tự kể (xưng 私)**, viết như một bài đăng; chủ kênh chưa nói gì thêm về đề tài.

```json
{"title": "…", "date": "2026-12-10", "stage": "script", "issue": 205, "style": "xpost",
 "masthead": "亡くなった同級生を41人目の卒業生にした話",
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"lines": [
    "修学旅行の帰りのバスで、先生が突然こう言った。",
    "「この中に卒業できない人がいます」",
    "高3の10月。沖縄への修学旅行、その最終日だった。空港へ向かう高速道路の上。"]},
  {"lines": [
    "バスが静まり返った。全員の眠気が一瞬で消えた。",
    "「え、誰？」",
    "「俺か？」"]}]}
```

- `masthead`: tiêu đề bài đăng, **tối đa 45 chữ**, kiểu 「…した話」 như video mẫu. Hiện to, chữ đen đậm ở trên cùng ngay
  từ khung hình đầu; dài khoảng 22 chữ thì nằm gọn 2 dòng, dài hơn thì chữ nhỏ lại thành 3 dòng. **Máy không đọc
  tiêu đề**: giọng bắt đầu từ dòng đầu của `lines`, nên dòng đầu vẫn phải là câu hook (luật chung 12).
- **Mỗi dòng của `lines` là một đoạn** (giữa hai đoạn có khoảng trống). Trong một dòng, **mỗi câu (hết ở 。！？) nằm trên
  một hàng riêng**, và **chữ chảy ra dần theo giọng đọc**, đọc tới chữ nào hiện chữ đó, giọng ngừng thì chữ ngừng (chủ
  kênh, 9/12/2026: "đọc đến đâu chữ hiện đến đây"); câu dài hơn một hàng thì máy xuống hàng sau dấu 、.
  Vậy: các câu đi liền nhau thì để chung một dòng (như 「高3の10月。沖縄への…。空港へ…。」 ở trên), câu thoại 「…」 để
  một dòng riêng — đúng như video mẫu.
- **Mỗi cảnh là một bài đăng**: sang cảnh mới thì trang được xoá, hiện bài mới với số bình luận / chia sẻ / thích / lưu
  mới. Chữ to (khoảng 19 chữ một hàng) nên một trang chứa khoảng 10 hàng; cảnh dài hơn thì máy tự sang trang mới ở
  chỗ giữa hai dòng. Một video 64 giây nên có khoảng 4–6 cảnh, mỗi cảnh một nhịp của chuyện.
- **Ảnh minh hoạ (chủ kênh chốt ngày 9/12/2026: "Chốt, cho ảnh chuyển động nhẹ, kiểu phóng to ấy")**: mọi video kênh
  13 có tranh nhảy ra trong khung bo góc dưới bài đăng, đúng lúc giọng đọc tới câu đó, rồi phóng to dần; khoảng 3–5
  giây một tranh (16–20 tranh cho video 64 giây, không tranh nào dùng hai lần). Ảnh do Claude tìm và
  thêm (`"photo"` với `"line"`: câu thứ mấy của cảnh, đếm từ 0), bên kịch bản không cần ghi gì. Chuyện là của người
  thường nên dùng tranh vẽ hoặc ảnh đồ vật, nơi chốn, không dùng ảnh thật của người thường (nhất là học sinh).
- Không có `who`, `kicker`, `headline`, `label` (máy báo lỗi nếu có `who`). `keywords` không bắt buộc: có thì in đỏ
  (video mẫu không có).
- Số bình luận, chia sẻ, thích, lưu dưới bài là máy tự vẽ cho giống bài đăng, mỗi trang một bộ số khác nhau.
- Một giọng 青山龍星 đọc hết, cả câu thoại; nhạc piano nhẹ. Độ dài vẫn 61–65 giây, đo bằng `tools/readings.py`.
- Bản thử khung: `stories/2026-12-09-thu-xpost-41nin.json` (36,7 giây, lấy nguyên chữ 3 trang đầu của video mẫu, chỉ
  để xem khung, không đăng) và `stories/2026-12-09-thu-xpost-anh.json` (8,4 giây, 4 câu đầu, chữ hiện theo giọng, mỗi
  câu một tranh nhảy ra).

## 4. Caption (repo news): `captions/<tên>.txt`

```
<dòng 1: tiêu đề hook, tối đa 80 chữ>
<2–4 câu ngắn về video>

※<ghi chú nếu có tin đồn / chi tiết chưa xác nhận, 1–3 dòng; không có thì bỏ cả khối này>

#tag1 #tag2 #tag3 #tag4 #shorts

画像出典: 詳しくは credits.txt
```

- 5–8 hashtag trên một dòng. Dòng cuối phải bắt đầu bằng `画像出典`; viết đúng như trên là được (kênh cắt video:
  `画像出典: 元動画 ほか（詳しくは credits.txt）`) để Claude không phải sửa caption sau khi chọn ảnh.

## 5. Claude sẽ không làm gì

- Không viết lại, không rút gọn, không thêm câu vào kịch bản và caption đã đẩy. Chỉ thêm `"say"` khi nghe thấy máy
  đọc sai âm. Kịch bản có lỗi (sai tên, sai chữ, độ dài ngoài 61–65 giây) thì Claude ghi ở phiếu để bên mày sửa.
