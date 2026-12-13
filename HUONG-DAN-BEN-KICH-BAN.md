# Hướng dẫn cho bên viết kịch bản — 14 kênh (chốt ngày 8/12/2026)

File này nằm ở gốc repo `japan-news-video-factory` (`HUONG-DAN-BEN-KICH-BAN.md`). Bản tiếng Anh cho Claude nằm ở
đầu file `CLAUDE.md` của cùng repo, mục "What the script side pushes: the story file of each frame"; kênh 8 xem đầu
`CLAUDE.md` của repo `japan-remix-video-factory`. Khi một khung đổi cách ghi, Claude sửa cả hai nơi.

Hai khung mới (`bbs`, `2ch`) đang chờ chủ kênh duyệt trên bản thử ngày 8/12/2026; chủ kênh đổi gì thì file này được
sửa theo. Khung `ikimono` của kênh 13 (mục 3.9) và khung `meiga` của kênh 14 (mục 3.3) đã được chủ kênh chốt ngày
12/12/2026. Khung `countdown` (tình huống 60 giây, 8/12) và khung `fushi` (「…残酷な理由3選」, 9–12/12) đã bỏ cùng các
loại cũ của kênh 14; khung `xpost` (bài đăng dài) đã bỏ cùng loại cũ của kênh 13. Kênh 2 (`band`): bản thử ngày
13/12/2026 đã được duyệt, luật riêng ở mục 3.4.

## 0. Từ 9/12/2026: tập trung sản xuất 6 kênh — 4, 6, 8, 12, 13, 14

Chủ kênh gửi trang TikTok của 6 tài khoản: *"bọn mình sx tập trung làm 6 kênh này"*. Claude dò số kênh của từng tài
khoản theo các video trên trang (`python tools/video_issue.py --list` đánh dấu ★ sáu kênh này):

| Kênh | Tài khoản TikTok | Làm gì (từ 8/12/2026) | Cần gì trước video đầu |
| --- | --- | --- | --- |
| 4 | スターの心に残る瞬間 `@koshitsu_kioku` | Từ 9/12/2026: khoa học vũ trụ (hành tinh, bão, con số so với Trái Đất), tối thiểu 60 giây, không giới hạn trên — khung `uchu` (mục 3.8) | không cần gì: ảnh NASA/ESA Claude tìm (video mẫu #199, HD 189733b); kịch bản "nếu… thì sao" thì Claude vẽ bằng code là chính (video mẫu 11/12/2026, mục 3.8) |
| 6 | あの日の昭和 `@anohi_showa12` | Từ 9/12/2026: tài liệu lịch sử trầm tĩnh, nhiều số liệu, có cú chốt ngược, **từ 60 giây trở lên** (11/12/2026) — khung `kiroku` (mục 3.7) | không cần gì: ảnh tư liệu Claude tìm (video mẫu #198, chiến tranh Tây Nam) |
| 8 | `user5522168588157` | Từ 9/12/2026: **Chuyện người nổi tiếng thế giới** — chuyện thật của một người nổi tiếng thế giới, kể ở ngôi thứ ba, trên ảnh thật của người đó — repo `japan-remix-video-factory` (mục 3.6) | không cần gì: có kịch bản là dựng (khung `PersonFrame`) |
| 12 | 家族の健康ノート `@kazoku_kenko_1` | Truyện 2ch gia đình A — khung `2ch` (mục 3.2) | không cần gì |
| 13 | (tên bị che trên ảnh) | Từ 12/12/2026: **sinh vật kỳ lạ** (生き物の不思議) — ảnh và video thật, **không dùng ảnh AI** — khung `ikimono` (mục 3.9) | không cần gì: có kịch bản là dựng (ảnh, video Claude tìm) |
| 14 | 命を救った決断 `@inochi_no_ketsudan` | Từ 12/12/2026: **bí mật của danh hoạ** (名画の秘密) — kể một câu chuyện từ một bức tranh thật, máy quay lướt trên tranh, **không dùng ảnh AI** — khung `meiga` (mục 3.3) | không cần gì: có kịch bản là dựng (tranh, ảnh hoạ sĩ Claude tìm) |

Trang của 6 tài khoản vẫn là nội dung cũ (trước 8/12/2026): chưa kênh nào có video loại mới. Phiếu của 6 kênh này được
Claude dựng trước; kênh 1 vẫn dựng như cũ; phiếu kênh khác vẫn dựng, sau 6 kênh này.

## 1. Mỗi video, bên kịch bản làm 5 việc rồi đẩy lên `main`

1. Đọc `DA-LAM.md` của repo để không viết trùng chuyện đã làm.
2. Mở phiếu: `python tools/video_issue.py <số kênh> "<tên tiếng Nhật>" "<ý chính tiếng Việt>"` → lệnh in ra số phiếu.
   Không gõ tên phiếu bằng tay. `python tools/video_issue.py --list` in bảng 14 kênh.
3. Viết file kịch bản (mẫu ở mục 3) với `"stage": "script"` và `"issue": <số phiếu>`.
4. Đo và sửa cách đọc: `python tools/readings.py stories/<tên>.json` → nhắm **63–64 giây** (kênh 6 khung
   `kiroku`: **từ 60 giây**, không giới hạn trên, mục 3.7; kênh 4, kênh 13 và kênh 14 cũng không giới hạn trên, mục 3.8, 3.9 và 3.3); chữ nào máy đọc sai thì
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
| 2 | Review phim A | news | `band` (video nguồn dọc: `full`); từ 13/12/2026 hook là cảnh sốc nhất phim, mọi câu `"quote": true` (mục 3.4) | đoạn cắt từ video chủ kênh gửi |
| 3 | Sao Nhật A | news | `band` hoặc `magazine` (nguồn dọc: `full`) | đoạn cắt từ video chủ kênh gửi |
| 4 | Sao Nhật B (tên tài khoản; từ 9/12/2026 làm khoa học vũ trụ) | news | `uchu` (mục 3.8, chốt 9/12/2026) | ảnh NASA/ESA, ảnh thật Claude tìm; ảnh so sánh và hoạt hình Claude làm bằng code (kịch bản "nếu… thì sao": vẽ bằng code là chính) |
| 5 | Review hoạt hình A | news | `band` (nguồn dọc: `full`) | đoạn cắt từ video chủ kênh gửi |
| 6 | Thế chiến 2 (tên tài khoản; từ 9/12/2026 làm tài liệu lịch sử) | news | `kiroku` (mục 3.7; ảnh trong ô vuông 1:1, tiêu đề trên đầu từ 12/12/2026) | ảnh tư liệu thật Claude tìm |
| 7 | Truyện bảng tin | news | `bbs` | máy tự vẽ bảng tin |
| 8 | Chuyện người nổi tiếng thế giới (từ 9/12/2026) | **remix** | (file riêng, mục 3.6) | ảnh thật của người đó, Claude tìm |
| 9 | Chuyện thật ít người biết 3選 | news | `showa` | ảnh thật Claude tìm |
| 10 | Review hoạt hình B | news | như kênh 5 | như kênh 5 |
| 11 | Review phim B | news | như kênh 2 | như kênh 2 |
| 12 | Truyện 2ch gia đình A | news | `2ch` | máy tự vẽ bảng thoại |
| 13 | Truyện 2ch gia đình B (tên tài khoản; từ 12/12/2026 làm sinh vật kỳ lạ) | news | `ikimono` (mục 3.9) | ảnh và video thật của con vật (Claude tìm), thước so kích thước Claude vẽ bằng code; không ảnh AI |
| 14 | Tình huống 60 giây (tên tài khoản; từ 12/12/2026 làm bí mật của danh hoạ 名画の秘密) | news | `meiga` (mục 3.3) | tranh thật đã hết bản quyền và ảnh thật của hoạ sĩ (Claude tìm); máy quay lướt trên tranh vẽ bằng code; không ảnh AI |

Máy chặn (báo `WRONG CHANNEL?`) khi: `bbs` không nằm ở phiếu kênh 7; `2ch` không ở kênh 12; `ikimono` không ở kênh
13; `meiga` không ở kênh 14; `showa` không ở kênh 9; `kiroku` không ở kênh 6; `uchu` không ở kênh 4; kênh 1 thiếu
một trong ba con dấu `皇室の物語` / `皇室の話題` / `皇室秘話`; kịch bản kênh 8 đẩy nhầm sang repo news. Các cặp kênh giống nhau
(3–4, 5–10, 2–11) máy không phân biệt: số kênh trên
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

### 3.2 Kênh 12 — `2ch` (truyện 2ch gia đình)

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

### 3.3 Kênh 14 — `meiga` (bí mật của danh hoạ 名画の秘密, chốt ngày 12/12/2026)

Ngày 12/12/2026 chủ kênh thấy tranh biếm hoạ ChatGPT vẽ cho kênh 14 và nói: *"đây cũng là tranh AI, chuyển sang chủ đề
nào k cần tranh AI đc k"*, chọn chủ đề số 4 Claude đề xuất (*"ok chọn cái 4"*: bí mật của danh hoạ), gửi hai video mẫu
(「最後の晩餐」 của một kênh Ả Rập: *"làm dạng này đc k nhỉ"*; tranh 「Breaking Home Ties」 của Norman Rockwell kể từng chi
tiết: *"phải kể 1 câu chuyện từ bức tranh"*), rồi xem bản thử 17 giây về 「晩鐘」 của Millet: *"ổn r, đẩy lên đi"*.
**Mục này là toàn bộ luật riêng của kênh 14.** Kênh 14 **không dùng ảnh AI** (luật chung 14 cho phép ảnh AI không áp
cho kênh này). Dạng 「…残酷な理由3選」 (`fushi`, 9–12/12/2026) đã bỏ, luật cũ đã xoá; video #202 vẫn nằm trong danh sách.
Tên phiếu vẫn là `[14. Tình huống 60 giây]` (tên tài khoản).

**Mỗi video: một bức tranh thật nổi tiếng và câu chuyện thật nằm trong nó**, kể từ chính bức tranh, từng chi tiết một:
- Chọn tranh người Nhật nhìn là biết ngay (「晩鐘」, 「落穂拾い」, 「叫び」, 「真珠の耳飾りの少女」, 「最後の晩餐」, 「星月夜」,
  「モナ・リザ」, tranh của 北斎, 広重…).
- Kể ai có trong tranh, mỗi người đang làm gì và điều đó có nghĩa gì (bàn tay, ánh mắt, một đồ vật); hoạ sĩ là ai, năm nào.
- Rồi một bí mật hay một cú lật: X-quang thấy gì dưới lớp sơn, những người trong tranh sau này ra sao, vì sao vẽ, bán
  được bao nhiêu.
- Là **câu chuyện**, không phải bài giảng lịch sử mỹ thuật. Một video một bức tranh; tranh khác hay ảnh chỉ đưa vào khi
  câu chuyện nhắc tới.
- **Chỉ tranh đã hết bản quyền**: hoạ sĩ mất hơn 70 năm (Rockwell mất năm 1978 nên tranh của ông chưa dùng được).
- **Đúng sự thật**: chuyện nào còn tranh cãi (như cái hộp giống quan tài trẻ em dưới giỏ trong 「晩鐘」: ảnh X-quang năm 1963
  thấy một hình hộp, Dalí cho rằng đó là quan tài) thì kể là "người ta tìm thấy / người ta nói", và caption ghi ※ điều đã
  biết chắc.
- Độ dài: **tối thiểu 61 giây, không giới hạn trên**; đo bằng `python tools/readings.py`.

```json
{"title": "…", "date": "2026-12-13", "stage": "script", "issue": 211, "style": "meiga",
 "kicker": "名画の秘密", "keywords": ["ある秘密", "1859年", "思いもよらないもの"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"label": "晩鐘", "headline": "晩鐘の秘密", "lines": ["ミレーの「晩鐘」で祈る夫婦の足元には、ある秘密が隠されていました。"]},
  {"label": "ミレー", "headline": "ミレー 1859年", "lines": ["描いたのは、農民の画家ミレー。1859年のことです。"]},
  {"label": "祈り", "headline": "祈る二人", "lines": ["夫は帽子を握りしめ、妻は手を合わせて、うつむいています。"]},
  {"label": "かご", "headline": "かごの下", "lines": ["ところが、足元のかごの下から、のちに思いもよらないものが見つかったのです。"]}]}
```

- **Khung**: tranh phủ kín màn hình, máy quay lướt trên tranh như video mẫu. Nhãn đỏ sẫm `kicker` ở góc trên trái
  (「名画の秘密」); phụ đề trắng ngay dưới giữa màn hình, từ trong `keywords` tô **vàng kim**. **Không viết hay vẽ gì lên
  tranh** (không vòng tròn, mũi tên, nhãn chữ).
- **Câu đầu** nêu tên bức tranh và điều nó giấu hay câu hỏi của nó (như câu đầu bản thử ở trên).
- `keywords` (vàng kim): con số và từ mạnh.
- `value` của cảnh (một năm, một con số: 「1963年」) sẽ hiện chữ lớn ở trên suốt cảnh; không bắt buộc, bản thử không có.
- `headline`, `label`: không hiện, vẫn ghi (để liệt kê). Cảnh 1–3 câu, mỗi cảnh một chi tiết nếu được; Claude có thể
  tách cảnh để máy quay đổi chi tiết, chữ giữ nguyên. Tên hoạ sĩ, tên tranh đọc sai thì thêm `say`.
- Bên kịch bản **không** ghi `searches`, ảnh, nhạc: Claude thêm.
- **Claude làm phần hình**:
  - tìm bản tranh lớn nhất của bảo tàng và làm nét;
  - giây 0.0 hiện cả bức tranh trên nền đen rồi máy tiến vào các nhân vật trong 2 giây;
  - mỗi câu một chi tiết phủ kín màn hình (khuôn mặt, bàn tay, đồ vật), lia chậm từ người này sang người kia;
  - chi tiết nằm trong bóng tối thì làm sáng lên;
  - ảnh thật của hoạ sĩ trong khung gỗ cũ, nhãn giấy ghi năm;
  - tranh khác hay ảnh X-quang khi câu chuyện nhắc tới;
  - mỗi đoạn tối đa 5 giây.
- **Viết câu nào cũng chỉ vào một chi tiết nhìn thấy được thì Claude dễ dựng nhất**: 「夫は帽子を握りしめ」, 「足元のかご」,
  「左の女性の手」.
- Nhạc: Satie Gymnopédie số 3, nhỏ (0.7).
- Caption: như mọi kênh; hashtag kiểu `#名画 #絵画 #アート #shorts` và tên hoạ sĩ; dòng ※ cho chuyện còn tranh cãi.
- Bản thử khung (chỉ để xem khung, không đăng): `stories/2026-12-12-thu-meiga-bansho.json` (17 giây, 「晩鐘」 của Millet; 4
  câu trong đó là Claude viết tạm cho bản thử, kịch bản thật do bên kịch bản viết).

### 3.4 Kênh 2, 3, 5, 10, 11 — cắt từ video chủ kênh gửi (`band`, nguồn dọc thì `full`)

(Kênh 6 thôi làm dạng này từ 9/12/2026: mục 3.7. Kênh 4 cũng vậy: mục 3.8.)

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
  nhau, không dùng lại một đoạn. Kênh review (2, 5, 10, 11): kịch bản **không kể hết
  kết phim**.

**Riêng kênh 2 (bản thử 13/12/2026 đã duyệt).** Chủ kênh gửi video review tiếng Việt của phim kinh dị Nhật
「不安の種」 (2013). Bản thử thứ nhất mở bằng cảnh đầu phim (hạt mắt bò trên đường, gia đình chuyển đến), kể đều đều,
và bị chê: "hook như thế thì đ ai xem". Bản thứ hai, `stories/2026-12-13-thu-kenh2-fuan.json` (15,8 giây; 3 câu
trong đó là Claude dịch tạm từ lời người review, chỉ để thử khung), được duyệt: "Duyệt". Luật riêng của kênh 2:
- **Hook là cảnh sốc nhất của phim, không phải cảnh mở đầu phim**: câu đầu nói thẳng cái sốc, khoảng giây 3–4 là
  người xem biết chuyện gì xảy ra (「生け垣で「助けて」と叫ぶ男を引っ張り出すと、その体は、半分しかありませんでした。」).
  Câu sau quay lại lúc mọi chuyện bắt đầu (「…声を聞いたのが、始まりでした。」), rồi kể theo thứ tự. Vẫn không kể kết phim.
- **Mọi câu đều `"quote": true`** (cả câu hiện chữ to dưới khung hình; bản thử đầu chữ phụ đề nhỏ quá). Vì vậy mỗi
  câu **tối đa 56 chữ**; câu dài hơn thì tách làm hai câu, giữ nguyên chữ. `headline` vẫn ghi (để danh sách) nhưng
  không hiện. Khung `band` không tô màu `keywords`: không cần ghi.
- **Video review bằng tiếng khác** (tiếng Việt…) cũng là nguồn: bên kịch bản kể lại câu chuyện bằng tiếng Nhật;
  Claude cắt hình phim trong đó, bỏ hết chữ, logo, phụ đề của người review. Nguồn 1080p không chữ thì đẹp hơn.
- Trong phiếu ghi **mốc thời gian của cảnh sốc nhất** trong video nguồn (ví dụ "hook: 1:26–2:02"), để Claude cắt
  đúng cảnh đó cho giây đầu.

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

### 3.7 Kênh 6 — `kiroku` (tài liệu lịch sử trầm tĩnh, từ 9/12/2026; ảnh trong ô vuông 1:1 và tiêu đề trên đầu từ 12/12/2026)

Chủ kênh gửi video mẫu 「10分でわかる満州国」 (10 phút, giọng trầm, ảnh tư liệu, ô năm ở góc, nhãn đỏ, phụ đề trong hộp
tối) và nói: *"dựng kiểu này nhưng nhanh hơn, thế này lâu quá, bỏ luật dựng cũ"*. Kênh 6 bỏ dạng cũ (đoạn cắt từ
video nguồn) và luật 61–65 giây: một sự kiện lịch sử kể trầm tĩnh, nhiều số liệu, có cú chốt ngược ở cuối, **từ 60
giây trở lên, không giới hạn trên** (chủ kênh, 11/12/2026: *"Trên 60s là đc"*; trước đó 90–100 giây), đo bằng máy ở tốc độ 1.25. Video mẫu đầu tiên: phiếu #198, `stories/2026-12-09-seinan-senso.json`
(chiến tranh Tây Nam, 22 câu, khoảng 93 giây).

```json
{"title": "…", "date": "2026-12-10", "stage": "script", "issue": 205, "style": "kiroku",
 "kicker": "日本で最後の内戦", "masthead": "西南戦争",
 "keywords": ["西郷隆盛", "賊軍", "32万発"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "depth": true, "text": true, "face": true, "enhance": true, "gentle": true, "window": true},
 "scenes": [
  {"label": "西南戦争", "era": "1877", "headline": "なぜ英雄は、\n賊軍の将となったのか", "lines": [
    "1877年、日本で最後の内戦が起こりました。", "西南戦争。"]},
  {"label": "改革", "era": "1873年〜1876年", "headline": "徴兵令・廃刀令・秩禄処分", "lines": ["…", "…"]},
  {"label": "田原坂", "era": "1877年3月", "value": "約32万発", "evidence": "政府軍が1日に撃った弾",
   "headline": "17昼夜の激戦", "lines": ["政府軍が1日に撃った弾は、およそ32万発。"]}]}
```

- **Từ 12/12/2026 mọi ảnh nằm trong một ô vuông 1:1, dưới tiêu đề của video** (chủ kênh, khi ảnh tư liệu ngang bị
  khung dọc cắt mất hai bên: *"Hay cho to lên nhưng k cho tràn viền, kiểu khung 1 1 ấy, xong có tí nền"*, rồi *"có thể
  làm 1 cái tiêu đề trên đầu video đc k"* và *"ổn, đưa lên đi"*; video mẫu: bản thử
  `stories/2026-12-12-thu-kiroku-mado.json`). Bên kịch bản chỉ cần hai việc:
  1. **`fx` có thêm `"gentle": true, "window": true`** như ví dụ trên (quên thì Claude thêm);
  2. **`headline` của cảnh 1 (câu hỏi trên thẻ tiêu đề) cũng là tiêu đề đứng trên đầu video suốt cả video**, sau khi thẻ
     tiêu đề đi: nên viết **tối đa 2 dòng, mỗi dòng khoảng 15 chữ** (`\n` để xuống dòng; từ có trong `keywords` tô đỏ).
  Phần còn lại Claude lo: ảnh được đặt trong ô vuông viền vàng giữa màn hình, nền phía sau là chính ảnh đó làm mờ và
  tối; ô năm ở góc trên bên phải của ô vuông; nhãn đỏ, tên ảnh và phụ đề nằm dưới ô vuông. Thẻ tiêu đề (khoảng 5 giây
  đầu) và cảnh tổng kết "3 lý do" vẫn tràn cả màn hình như trước. Các video làm trước ngày 12/12/2026 giữ nguyên.
- **Không dùng ảnh người chết, vết thương, cảnh hành quyết** (chủ kênh, 12/12/2026: *"có, thêm cái 2 vào"*; TikTok
  gắn cảnh báo, không đẩy lên trang đề xuất hoặc gỡ video có những ảnh này, kể cả ảnh tư liệu): không xác người, vết
  thương, máu, lúc hành quyết hay lúc chết, người chết đói hay bị bỏng, kể cả ở góc ảnh hay trong tranh vẽ. **Kịch bản
  vẫn kể được cái chết và con số thương vong như thường**: chỉ phần ảnh bị giới hạn, và Claude lo phần đó (câu nói về
  người chết thì ảnh là người lúc còn sống, nơi xảy ra, đài tưởng niệm, hoặc hình con số vẽ bằng code).
- **Cảnh 1 là thẻ tiêu đề**, hiện ngay từ khung hình đầu: `headline` là câu hỏi của video (2 dòng, xuống dòng bằng
  `\n`; từ nào có trong `keywords` thì tô đỏ), `kicker` là dòng vàng nhỏ (tối đa khoảng 10 chữ), `masthead` là tên
  sự kiện viết rất to (tối đa 12 chữ), `era` là năm, viết giãn chữ màu vàng dưới tên. Cảnh 1 không cần `"quote"`.
  **Từ bản thử 11/12/2026** thẻ tiêu đề chỉ đứng khoảng 5 giây đầu rồi nhường chỗ cho khung thường (ô năm, ảnh, phụ
  đề), dù cảnh 1 dài bao nhiêu câu; cảnh 1 ngắn dưới 7 giây thì thẻ đứng đến hết cảnh. Bên kịch bản không phải đổi gì.
- **Mỗi cảnh sau**: `era` (năm hoặc tháng, hiện trong ô viền vàng ở góc phải trên; từ 12/12/2026 ở góc ô vuông),
  `headline` (nhãn đỏ giữa màn hình, từ 12/12/2026 ở mép dưới ô vuông; ngắn: khoảng 14 chữ một dòng, tối đa 2 dòng), `lines` (1–3 câu: cảnh ngắn thì ảnh đổi nhanh).
- **Cảnh có `value`** mở bằng một thẻ lớn trong 3 giây đầu (có tiếng "dằn"): `value` là con số (in vàng: `約32万発`)
  hoặc tên sự kiện (in trắng: `城山総攻撃`), `evidence` là dòng vàng nhỏ dưới vạch đỏ (ngày giờ, hoặc con số đó đếm
  cái gì). Sau thẻ thì hiện ô năm và nhãn đỏ. Mỗi video nên có 3–5 cảnh như vậy, đặt ở chỗ có số liệu hoặc mốc lớn.
- Chữ trên màn hình (`kicker`, `masthead`, `headline`, `value`, `evidence`, `keywords`) lấy đúng lời của kịch bản.
- Một câu nói thật của nhân vật có thể đứng riêng thành một dòng `{"text": "…", "quote": true}`: nó được in to giữa
  màn hình thay cho phụ đề. Không đặt câu đó trong cảnh có `value`.
- **Cảnh sau thẻ tiêu đề có thể không có `headline`** (từ 11/12/2026): khi đó cảnh không có nhãn đỏ, như nhiều đoạn của
  video mẫu (ví dụ đoạn kết chỉ có ảnh và phụ đề).
- **Cảnh tổng kết "3 lý do"** (từ 11/12/2026, như cuối video mẫu 「満州国が13年で終わった3つの理由」): thêm `"points"`
  vào cảnh, 1–3 thẻ, mỗi thẻ viết `"<tên lý do>｜<dòng nhỏ>"` (tên tối đa 12 chữ, có thể tự xuống dòng bằng `\n`;
  dòng nhỏ tối đa 24 chữ, có thể bỏ). `headline` của cảnh là tiêu đề vàng ở trên (`戦艦大和が沈んだ3つの理由`). Thẻ hiện
  lần lượt, từng thẻ đúng lúc giọng đọc tới câu của nó: các câu cuối của cảnh, mỗi câu một thẻ (câu đầu là
  câu hỏi). **Từ bản thử 11/12/2026** các thẻ là những hàng ngang xếp chồng từ trên xuống (trước đó đứng song song,
  chữ quá nhỏ): mỗi hàng có ảnh của lý do đó ở đầu, số thứ tự trên nền vàng, tên lý do in to trên một dòng (không cần
  `\n` nữa, có cũng không sao) và dòng nhỏ bên dưới; ảnh nền phía sau chỉ mờ đi, không còn tối. Ảnh của từng hàng do
  Claude chọn. Ví dụ (phiếu #203):
  ```json
  {"label": "3つの理由", "era": "まとめ", "headline": "戦艦大和が沈んだ3つの理由",
   "points": ["時代遅れの\n戦術｜大艦巨砲の時代は終わっていた", "護衛ゼロの\n出撃｜味方の戦闘機が一機もなかった",
              "勝算のない\n特攻｜海軍の意地で送られた"],
   "lines": ["世界最大の戦艦は、なぜ沈んだのか。", "一つ目は、…", "二つ目は、…", "三つ目は、…"]}
  ```
- **Ảnh sáng hơn, đổi nhanh hơn** (chủ kênh, 11/12/2026: *"phần hình ảnh làm cho đẹp hơn, sáng hơn, nhanh hơn"*): khung
  không còn làm tối ảnh, chỉ giữ lớp xanh đậm ở góc và dưới chân cho chữ dễ đọc; mỗi ảnh khoảng 2,5–3 giây.
- Claude thêm phần còn lại: ảnh (mỗi ảnh **tối đa 5 giây** và **khớp với ý câu đang đọc**: đúng người, đúng nơi, đúng
  trận được nhắc tới; khoảng 30 ảnh cho 90 giây, không ảnh nào dùng hai lần), tên
  ảnh in nhỏ ở góc trái (`"note"`, ví dụ `熊本城（1874年）`) và nhạc piano nhẹ.
- **Bản thử 11/12/2026, `stories/2026-12-11-thu-kiroku-yamato.json`** (chủ kênh, khi Claude nêu 4 điểm có thể làm tốt
  hơn ở video #203: *"Cả 4, sau đó làm thử 15s"*). Bốn thay đổi đã có trong máy và **chủ kênh đã chốt cả
  bốn ngày 12/12/2026** (*"Chốt cả 4 thay đổi này"*): từ nay là luật của kênh 6; bên kịch bản không phải viết thêm gì
  cho chúng:
  1. thẻ tiêu đề chỉ đứng khoảng 5 giây (ở trên);
  2. **bản đồ và hình so sánh do Claude vẽ bằng code**, 3–4 đoạn một video, mỗi đoạn tối đa 5 giây, ở chỗ kịch bản
     nói về một nơi, một đường đi hay một con số: bản đồ có đường đi vẽ dần (`chizu`), kích thước rồi khoảng cách cùng
     tỉ lệ (`sunpou`: con tàu 263 mét bên cạnh tầm bắn 40 km), số lượng bên này so với bên kia (`kazu`). Hình chỉ dùng
     **đúng con số và địa danh có trong kịch bản**, không tự thêm phép so sánh nào; địa danh và ngày tháng ghi trên bản
     đồ được Claude kiểm tra lại; đường đi vẽ ước lượng và ghi rõ như vậy trong `credits.txt`. Ảnh tư liệu vẫn là phần
     chính của video. Kịch bản càng có số liệu và địa danh cụ thể thì càng có chỗ để vẽ;
  3. ảnh vào đúng lúc giọng đọc tới câu của nó (Claude ghi `"line"` trong phần chọn ảnh);
  4. cảnh tổng kết to hơn, sáng hơn (ở trên).

### 3.8 Kênh 4 — `uchu` (khoa học vũ trụ, chốt ngày 9/12/2026; cách dựng "vẽ bằng code" chốt ngày 11/12/2026)

Chủ kênh gửi 2 video mẫu 「ピンク色の惑星わたあめ惑星」 và 「地球の台風と木星の嵐」 (nền sao đen, hành tinh nằm giữa màn
hình, đặt cạnh Trái Đất hay sao Mộc để so, chữ trắng lớn ở trên, phụ đề chữ mincho trắng) cùng kịch bản HD 189733b và
hỏi: *"dạng này dựng đc ko, nếu đc thì làm cho kênh 4"*. Kênh 4 bỏ dạng cũ (cắt video sao Nhật). Mỗi video: **một**
hành tinh / mặt trăng / cơn bão, kể bằng con số, **mỗi con số đặt cạnh một thứ người xem biết** (Trái Đất, sao Mộc,
cơn bão mạnh nhất Nhật Bản, tốc độ âm thanh), một cú lật (thật ra nó là gì), và cuối là điều khoa học còn chưa biết.
Luật chung về độ dài không áp cho kênh này: **tối thiểu 60 giây, không giới hạn trên** (xem đoạn dưới), đo bằng `python tools/readings.py` ở tốc độ 1.25.

**Khung đã chốt ngày 9/12/2026** trên bản thử 10 giây `stories/2026-12-09-thu-uchu-hd189733b.json` (tranh hành tinh
của ESA, ảnh thật biển Trái Đất, đoạn hoạt hình quỹ đạo Claude vẽ bằng code; chủ kênh: *"Đc, quá ổn, chốt kênh trc,
đẩy luật mới lên cho kênh này đi"*). Luật đầy đủ bằng tiếng Anh: khối "`uchu` — channel 4" trong `CLAUDE.md`.

**Từ 13/12/2026, kịch bản kênh 4 do Claude tự viết** (chủ kênh, trong chat kênh 4: *"cập nhật luật mới"*, rồi *"tự
viết kịch bản"*). Bên kịch bản không cần viết cho kênh 4. Claude đưa kịch bản vào chat cho chủ kênh duyệt, rồi mới mở
phiếu và dựng. Kịch bản chủ kênh hoặc bên kịch bản tự gửi thì vẫn dựng đúng như gửi.

**Độ dài: tối thiểu 60 giây, không giới hạn trên** (chủ kênh, 9/12/2026: *"Bỏ luật thời gian, chỉ cần tối thiểu 60s,
còn lại cứ làm theo kịch bản t đưa là đc"*; trước đó là 61–65 giây). Máy từ chối video kênh 4 dưới 60 giây, không chặn
video dài. Kịch bản chủ kênh tự đưa thì Claude dịch sang tiếng Nhật đúng từng câu, từng ý, không cắt, không thêm
(#199: 19 câu, đo ra 82,5 giây).

**Đừng ước độ dài bằng số chữ.** Kịch bản HD 189733b đầu tiên ước "~65 giây (~348 chữ)" nhưng đo ra **46 giây** (428
mora) ở giọng của mình; chính video mẫu 1 cũng chỉ 50 giây nếu đọc bằng giọng mình. 60 giây cần khoảng **560 mora**.
Đo bằng `python tools/readings.py stories/<tên>.json`.

```json
{"title": "…", "date": "2026-12-10", "stage": "script", "issue": 206, "style": "uchu",
 "kicker": "宇宙の不思議",
 "keywords": ["青い惑星", "約64光年", "ガラスの雨"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "depth": true, "text": true, "face": true, "enhance": true},
 "scenes": [
  {"label": "青い惑星", "headline": "地球そっくりの青い惑星", "lines": [
    {"text": "地球そっくりの美しい青い惑星が見つかりました。", "quote": true}]},
  {"label": "距離", "value": "約64光年", "headline": "宇宙ではご近所", "lines": [
    "地球から約64光年と、宇宙ではかなりのご近所にあります。"]}]}
```

- `kicker`: nhãn tím nhỏ ở góc trên trái, suốt video (tối đa khoảng 8 chữ; video mẫu ghi 「1本目」).
- **Câu đầu là hook** `{"text": "…", "quote": true}` (tối đa 56 chữ): in to giữa màn hình, từ nào có trong `keywords`
  thì tô đỏ.
- `keywords` (tô đỏ): các con số và từ mạnh. **Đừng ghi tên hành tinh vào đó**: tên có trong `keywords` thì cả dòng
  chữ lớn ở trên (tên hành tinh) đỏ hết.
- **`value` của cảnh = chữ trắng lớn ở trên màn hình** suốt cảnh đó: tên hành tinh, khoảng cách, con số
  (`HD 189733b`, `約64光年`, `約1000℃`); tối đa 2 dòng, khoảng 12 chữ một dòng. Không cần cảnh nào cũng có. Cảnh có hai
  con số nối nhau (「約1000度」 rồi 「秒速2000m」) thì Claude tách thành tên trên từng ảnh, lấy đúng chữ trong câu.
- `headline`, `label`: không hiện trong khung này, vẫn ghi (để liệt kê). Cảnh 1–3 câu.
- Tên riêng và số đọc khó (`HD 189733b`, `TOI-791 b`) phải có `say`: máy đọc 「HD 189733b」 thành
  「ジューハチマンキューセン…」; đọc đúng: `エイチディー・イチハチキューナナサンサン・ビー`.
- Claude thêm phần còn lại: ảnh (ảnh vẽ và ảnh chụp của NASA, ESA, JAXA trước: hành tinh của ngôi sao khác chưa có ảnh
  chụp, chỉ có ảnh vẽ của các cơ quan đó; ảnh thật cho những thứ trên Trái Đất đem ra so; ảnh so sánh hai hành tinh
  Claude tự ghép; **các đoạn hoạt hình Claude vẽ bằng code** ở chỗ kể một chuyển động hay một con số: quỹ đạo, so
  kích thước, con số chạy lên, gió hay mưa quét ngang — **cần bao nhiêu đoạn thì vẽ bấy nhiêu** (từ 11/12/2026;
  trước đó là 3–4 đoạn một video); ảnh AI chỉ khi không có gì khác, và caption ghi ※), chữ lớn
  trên từng ảnh (tên, con số lấy đúng chữ trong câu), mỗi ảnh **tối đa 5 giây**, không ảnh nào dùng hai lần, nhạc
  piano nhẹ. Bên kịch bản không cần gửi ảnh, không cần ghi chỗ nào có hoạt hình.
- Caption: như mục 4; điều khoa học chưa chắc (ví dụ "mưa thủy tinh" là suy ra từ quan sát, chưa ai thấy tận mắt)
  ghi trong dòng ※.

**Dạng "nếu… thì sao" (もし…) — video vẽ bằng code là chính (chốt ngày 11/12/2026).** Chủ kênh đưa kịch bản 13 câu
「もし今この瞬間、地球が太陽の引力から外れて、宇宙へ放り出されたら…」 (Trái Đất văng khỏi lực hút Mặt Trời: 8 phút đầu
chưa ai biết, rồi trời tối giữa trưa, 1 tuần biển bắt đầu đóng băng, 1 năm âm 70 độ, vài trăm năm âm 200 độ và "tuyết"
ni-tơ, vi sinh vật vẫn sống quanh miệng phun đáy biển), Claude dựng bản thử, tự soi ra 11 lỗi rồi làm bản 2; chủ kênh:
*"Có , đẩy lên cho kênh 4 , lấy vidoe vừa làm làm video mẫu"*. **Video mẫu**: `stories/2026-12-11-thu-uchu-taiyo-nashi.json`
(67,6 giây; video nằm trên nhánh `renders`, thư mục cùng tên). Kịch bản loại này không ảnh thật nào chụp được, nên
Claude vẽ bằng code là chính (video mẫu: 16 đoạn vẽ, 9 ảnh thật chen giữa). File kịch bản vẫn là khung `uchu` như
trên, không cần ghi gì thêm. Viết thế này thì dựng đẹp và nhanh:

- **Một vật xuyên suốt, đổi dần theo chuyện** (video mẫu: Trái Đất sáng → tối, chỉ còn đèn thành phố → băng lan từ hai
  cực → trắng xoá → mất khí quyển → bổ ra thấy lõi nóng).
- **Chia thành các mốc rõ ràng, mỗi mốc một con số**: 「8分後」, 「1週間後」, 「1年後」, 「数百年後」; 0 độ, âm 70 độ, âm 200
  độ. Mốc thành chữ lớn ở trên màn hình, con số chạy ngay trong hình đúng lúc giọng đọc tới.
- **Câu nào cũng nói một thứ nhìn thấy được.** Chỗ nào nhắc tới thứ có thật (băng trôi, rừng đóng băng, sao Diêm
  Vương, miệng phun đáy biển, vi sinh vật) thì Claude chen ảnh thật vào: kịch bản có vài chỗ như vậy thì video không
  bị thành một đoạn vẽ dài.
- **Câu mở nói luôn sự việc** (「もし今この瞬間、地球が…」): hình cho xảy ra ngay trong giây đầu. Câu mở dài quá 3 giây
  thì Claude tách làm hai dòng chữ to tại dấu phẩy, lời không đổi; các câu dài khác cũng được tách dòng tại dấu phẩy
  như vậy.
- `kicker` của video mẫu: 「もしもの宇宙」.
- **Dựng nhanh hay chậm tuỳ vật được vẽ**: chuyện về **Trái Đất** thì Claude đã có sẵn quả Trái Đất vẽ bằng code (ngày,
  đêm, đóng băng, bổ đôi), Mặt Trời, quỹ đạo, ánh sáng đi 8 phút, số nhiệt độ chạy, tuyết rơi, Trái Đất trôi giữa dải
  Ngân Hà: dùng lại được ngay. Chuyện về một thiên thể khác (Mặt Trăng, sao Hoả, lỗ đen…) thì Claude phải vẽ mới
  thiên thể đó trước, lâu hơn.
- **Sai khoa học trong kịch bản**: Claude báo trên phiếu, vẫn dựng đúng lời, và caption ghi dòng ※. Video mẫu trộn hai
  giả thuyết: "Trái Đất bị hất văng" và "Mặt Trời tắt hẳn" (chuyện 8 phút sau trời tối, 1 tuần xuống dưới 0 độ chỉ
  đúng với giả thuyết sau); chủ kênh bảo *"giữ nguyên"*.
- 5 đề xuất Claude nêu cùng ngày từ 3 video mẫu khác (mỗi video 2 tin ngắn 「1本目」「2本目」, câu mở dạng tin mới, phụ
  đề ngắn hơn, cho dùng lại ảnh thiên thể chính, mỗi video một tin vũ trụ mới) **chủ kênh chưa trả lời: chưa phải
  luật**.

### 3.6 Kênh 8 — repo `japan-remix-video-factory` (Chuyện người nổi tiếng thế giới)

**Từ 9/12/2026 kênh 8 chỉ làm chuyện người thật** (chủ kênh gửi video mẫu José Mujica 「一国の大統領が給料を受け取らない
「深すぎる」理由」 cùng kịch bản Chuck Feeney, chốt kênh 8, rồi: *"Chỉ chuyện người thật"*, đổi tên kênh thành *"Chuyện Ng
nổi tiếng thế giới"* và bảo xoá luật cũ). Một người thật nổi tiếng thế giới, một chuyện có thật, kể ở ngôi thứ ba, trên
ảnh thật của người đó. Tên phiếu: `[8. Chuyện người nổi tiếng thế giới]`. Dạng "một nghề ở Nhật, người làm nghề tự kể
(私)", 3 video mẫu "lời sâu sắc" và dạng tâm lý vẽ 2D đã bỏ cùng luật của chúng; video #58 (`kodokushi-genba`) chỉ còn
là bản ghi trong `DA-LAM.md` của repo remix. Luật bằng tiếng Anh cho Claude: mục đầu `CLAUDE.md` của repo remix.

**Kịch bản**:
1. **Một người thật nổi tiếng thế giới, một chuyện có thật**: người xem từng nghe tên, hoặc việc người đó làm gây bất
   ngờ ngay (tổng thống không nhận lương, tỉ phú không có nhà, không có xe). Tiếng Nhật. **Dài bao nhiêu cũng được,
   tối thiểu 60 giây** (chủ kênh 11/12/2026: *"kịch bản bao nhiêu thì dựng bấy nhiêu, tối thiểu 60s là đc"*; video mẫu
   Mujica dài 93 giây). Kịch bản dài được dựng nguyên, không cắt.
2. **Câu đầu là tiêu đề, đọc lên trong lúc khung tiêu đề nền trắng hiện giữa màn hình**: một câu có sự trái ngược, kiểu
   「深すぎる」理由 (「一国の大統領が給料を受け取らない「深すぎる」理由。」, 「1兆円の大富豪が、家も車も持たない「深すぎる」
   理由。」), có `"end": true`. Các dòng của khung tiêu đề ghi vào `"card"`: 2–4 dòng, mỗi dòng khoảng 10 chữ, chữ in nhỏ
   (trợ từ) đặt trong `{}` (「1兆円{の}大富豪{が}」).
3. **Rồi kể ở ngôi thứ ba** (この老人, 彼): trước hết một điều nhỏ người xem nhìn thấy được (chiếc đồng hồ rẻ, chuyến
   tàu), rồi cú xoay (thật ra ông là ai), việc ông làm, lý do bằng lời thật của chính ông, kết bằng một cảnh hoặc một câu
   nói thật.
4. **Chữ đỏ**: ghi vào `"keys"` 2–6 cụm ngắn, chép đúng từng chữ trong câu (số tiền, cái tên, câu nói thật trong 「」).
5. **Đúng sự thật**: không bịa, không kể sai sự việc hay lời nói của người có tên. Câu nào Claude không tìm được
   nguồn (hoặc nguồn nói ngược lại) thì **vẫn giữ nguyên, caption ghi dòng ※** là chưa được xác nhận (chủ kênh
   11/12/2026, về câu 「あの時、本当に正しかったのか分からない」 trong kịch bản Edward VIII: *"Giữ nguyên, ghi ※"*); Claude
   ghi lên phiếu những câu đó. Ngày tháng, con số sai rõ ràng thì sửa. Bản thử từng sai ở đây: Feeney mất
   ngày 9/10/2023 chứ không phải năm 2020; ông giữ bí mật việc cho tiền đến năm 1997, không phải suốt 38 năm; chiếc
   đồng hồ là Casio khoảng 15 đô. Điều chưa chắc ghi ở dòng ※ của caption.
6. **Người ít ảnh** (như Feeney): nên ghi vào phiếu những cảnh mình hình dung cho từng câu; câu nào không thể có ảnh
   đúng thì nên viết lại trước khi gửi.

**Ảnh** (Claude lo; bên kịch bản biết để viết cho dễ có ảnh). Bản thử `feeney-thu` chưa được duyệt (*"Video tao gửi cho
m đâu có chuyện chữ che mất mặt nhân vật như vậy, hơn nữa ảnh và cảnh cũng k đúng"*), nên: mặt nhân vật ở nửa trên màn
hình, ảnh nửa người hoặc cả người như video mẫu, không dùng ảnh cận mặt to kín màn hình; chữ đứng cùng một độ cao trên
mọi ảnh; câu nào cũng có ảnh đúng điều câu đó nói (nói đồng hồ 1.500 yên thì thấy đồng hồ rẻ trên cổ tay, nói đi tàu thì
thấy ông lão trên tàu). Từ 11/12/2026 Claude không hỏi duyệt ảnh trước khi dựng (*"lần sau đừng hỏi lại, làm đi"*):
câu nào không có ảnh đúng, ảnh nào Claude chưa chắc, Claude ghi trong tin nhắn giao video.

**5 luật ảnh từ 12/12/2026** (chủ kênh: *"m k cần xem kịch bản , chỉ cần cải thiện phần hình ảnh thôi"*; Claude rút
từ các lỗi ảnh của video #59 Marie Curie, đề xuất 6 luật, chủ kênh: *"bỏ luật 4"* — luật "ảnh trông như AI" không phải
luật):
1. **Câu nói về nhân vật thì ảnh là chính nhân vật.** Ảnh người khác chỉ hiện ở câu có nhắc tới người đó.
2. **Ảnh một nhóm người thật chỉ dùng khi đúng là những người câu đang nói tới**, không lấy nhóm người khác đóng vai.
3. **Ảnh đồ vật đúng thứ, đúng nước, đúng thời** (không lấy tiền vàng Thụy Sĩ cho một nhà khoa học Pháp).
4. **Người thời xưa thì ưu tiên ảnh tô màu**, ít nhất ảnh mở đầu và ảnh kết là ảnh màu.
5. **Chuyển động hợp với từng ảnh**: lia theo hàng người hay người đang đi, lùi ra để thấy nơi chốn, cận vào mặt ở câu
   nói thật, chớp trắng và cận nhanh ở cú xoay, gần như đứng yên ở câu lặng; không phải ảnh nào cũng phóng vào chậm.

Bên kịch bản giúp được ở luật 1 và 2: câu nào nói về một nhóm người hay một người khác thì nên nêu rõ đó là ai.

File: `doodle/stories/<tên>/story.json` và `doodle/stories/<tên>/caption.txt`. Mở phiếu **ở repo remix**:
`python tools/video_issue.py 8 "<tên tiếng Nhật>" "<ý chính tiếng Việt>"`.

```json
{"title": "1兆円の大富豪が、家も車も持たない「深すぎる」理由", "issue": 0,
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15},
 "card": ["1兆円{の}大富豪{が}", "家も車も持たない", "「深すぎる」理由"],
 "keys": ["1兆円を超える資産", "チャック・フィーニー"],
 "lines": [
   {"text": "1兆円の大富豪が、家も車も持たない「深すぎる」理由。", "end": true},
   {"text": "1500円の腕時計をつけ、電車で移動するこの老人。"},
   {"text": "実は、1兆円を超える資産を持つ大富豪でした。", "end": true},
   {"text": "彼の名は、チャック・フィーニー。"}]}
```

- `"issue"`: số phiếu công cụ in ra. Mỗi dòng là `{"text": …}`, thêm `"say"` khi cần, `"end": true` ở câu cuối của
  một phần (máy nghỉ một nhịp). Không cần ghi ảnh, nhạc: Claude tìm ảnh và thêm nhạc.
- Đo: `python tools/readings.py doodle/stories/<tên>` (chạy ở repo remix) — **tối thiểu 60 giây**, không có mức
  trên (máy từ chối video dưới 60 giây).
- **Chuyện đã làm rồi thì đừng gửi**: đọc `DA-LAM.md` của repo remix, cả hai bảng Hoàng gia Anh cũ. Edward VIII và
  Wallis đã làm ngày 24/11/2026; chủ kênh 11/12/2026: *"Đổi người khác"*.
- Caption: dòng tiêu đề, 2–4 câu, các dòng ※ (điều chưa chắc), dòng hashtag có `#shorts`, dòng cuối:
  `声：VOICEVOX:青山龍星　画像：ウェブ上の写真（出典は credits.txt）`.

### 3.9 Kênh 13 — `ikimono` (sinh vật kỳ lạ, chốt ngày 12/12/2026)

Ngày 12/12/2026 chủ kênh xem bản thử khung `xpost` có tranh ChatGPT vẽ và nói: *"đổi nội dung cho kênh này ( k dùng ảnh
AI nữa )"*, rồi *"ko đc trùng với các kênh khác"*, *"chọn chủ đề thì phải nghĩ xem hình ảnh lam fnhuw nào mới đc chứ"*.
Claude đề xuất **sinh vật kỳ lạ** vì có nhiều ảnh và video thật; chủ kênh: *"ok chốt"*, duyệt 4 điểm về hình ảnh của
Claude, xem bản thử 16 giây rồi: *"chốt kênh 13"*. **Mục này là toàn bộ luật riêng của kênh 13.** Kênh 13 **không dùng
ảnh AI** (luật chung 14 cho phép ảnh AI không áp cho kênh này). Dạng bài đăng dài (`xpost`, 9–12/12/2026) đã bỏ; video
#204 vẫn nằm trong danh sách. Tên phiếu vẫn là `[13. Truyện 2ch gia đình B]` (tên tài khoản).

**Mỗi video: một con vật có thật** (động vật, sinh vật biển sâu, côn trùng, vi sinh vật…) có cơ thể hoặc cách sống kỳ
lạ, kể bằng con số thật. **Chỉ chọn con vật có ảnh thật và video thật** (biển sâu có video của NOAA, cơ quan đại dương Mỹ,
dùng tự do; con vật ở thủy cung Nhật có ảnh của thủy cung). Không trùng kênh 4 (vũ trụ), kênh 9 (「…3選」 Nhật Bản bị lãng
quên), kênh 6 (lịch sử). Độ dài: **tối thiểu 61 giây, không giới hạn trên**; đo bằng `python tools/readings.py`.

```json
{"title": "…", "date": "2026-12-13", "stage": "script", "issue": 210, "style": "ikimono",
 "kicker": "生き物の不思議", "keywords": ["5年以上", "50センチ", "一度もエサを"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"label": "絶食", "headline": "何も食べない生き物", "lines": [
    {"text": "5年以上、何も食べずに生き続けた生き物がいます。", "quote": true}]},
  {"label": "深海", "headline": "深海に暮らす", "lines": ["深海に暮らす、ダイオウグソクムシです。"]},
  {"label": "大きさ", "value": "体長 約50cm", "headline": "体長50センチ", "lines": ["体長は、なんと50センチ近くにもなります。"]}]}
```

- **Khung**: nhãn xanh lá `kicker` ở góc trên trái (「生き物の不思議」); **chữ trắng lớn ở trên**: tên con vật, con số hay
  nơi chốn của ảnh đang hiện (Claude ghi theo từng ảnh), hoặc `value` của cảnh; **ảnh hay video nằm trong khung ngang bo
  góc ở giữa màn hình**, nền phía sau là chính ảnh đó làm mờ; phụ đề trắng dưới khung, từ trong `keywords` tô **vàng**;
  câu hook in to dưới khung. Dưới cùng để trống cho chữ của TikTok.
- **Câu đầu là hook** `{"text": "…", "quote": true}`: nói ngay điều kỳ lạ nhất (bản thử: 「5年以上、何も食べずに生き続けた
  生き物がいます。」).
- `keywords` (tô vàng): con số và từ mạnh. **Đừng ghi tên con vật vào đó** (tên nằm trong `keywords` thì cả dòng chữ lớn
  ở trên vàng hết).
- **`value` của cảnh = chữ trắng lớn ở trên** suốt cảnh (một con số: 「体長 約50cm」); cảnh có `value` thì Claude không
  ghi tên trên ảnh của cảnh đó. Không cần cảnh nào cũng có.
- `headline`, `label`: không hiện, vẫn ghi (để liệt kê). Cảnh 1–3 câu. Tên đọc sai thì thêm `say`.
- Bên kịch bản **không** ghi `searches`, ảnh, `note`, nhạc: Claude thêm. Claude tìm ảnh thật (15–20 ảnh cho 64 giây, mỗi
  ảnh tối đa 5 giây, không ảnh nào hai lần), 2–4 đoạn video thật (NOAA, Wikimedia Commons, thủy cung), và vẽ bằng code
  phần so sánh kích thước (thước kẻ chạy tới con số, như cảnh 「体長 約50cm」 của bản thử). Ảnh phải đúng loài, không có
  chữ, logo hay hình mờ; ưu tiên con vật còn sống; không máu me, không cảnh ăn thịt nhau, không xác chết.
- Câu nói về kích thước, con số thì Claude dễ vẽ so sánh nhất: viết rõ con số (50センチ, 5年, 水深800メートル).
- Nhạc: Satie Gymnopédie số 3, nhỏ (0.7).
- Bản thử khung (chỉ để xem khung, không đăng): `stories/2026-12-12-thu-ikimono-guso.json` (16 giây, con
  ダイオウグソクムシ; 5 câu trong đó là Claude viết tạm cho bản thử, kịch bản thật do bên kịch bản viết).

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
  đọc sai âm. Kịch bản có lỗi (sai tên, sai chữ, độ dài ngoài 61–65 giây; kênh 4 và 14 không có trần) thì Claude ghi ở phiếu để
  bên mày sửa.
