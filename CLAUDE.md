# japan-news-video-factory — Production Specs (`Cinema v5.0` — `29/12/2026`)

## 1. Khôi Phục Trọn Bộ Môi Trường GPU Máy Mới Trong 1 Lệnh (`python tools/setup_local.py`)
Khi chuyển sang máy tính mới (bất kể tên tài khoản Windows là gì), chỉ cần chạy duy nhất **1 lệnh**:
```powershell
python tools/setup_local.py
```
Script tự động cài đủ thư viện Python + `skia-python` + tự nhận diện card NVIDIA để cài `onnxruntime-gpu[cuda,cudnn]`, tải toàn bộ **6 model AI ONNX** (`RMBG-1.4`, `LaMa`, `CodeFormer`, `RIFE v4.9`, `Depth-Anything-V2`, `Real-ESRGAN x4`) + **`AivisSpeech-Engine 1.3.1` kèm giọng nữ `まお` (`aivis:まお/おちつき`)** + **`VOICEVOX 0.26.1` GPU (`青山龍星`)** + **`FFmpeg 8.0`** từ GitHub Release `cinema-v3-assets` của chính repo (đối chiếu `SHA-256` trong `tools/cinema-v3-manifest.json`), tải đủ bộ font chữ Nhật (`ShipporiMinchoB1-ExtraBold`, `NotoSerifJP`, `MPLUS1p-Black`, `MPLUSRounded1c-ExtraBold`) và kiểm tra `100% READY` (kiểm tra nhanh: `python tools/setup_local.py --check`).

---

## 2. Kiến Trúc Tổng Thể `Cinema v5.0` (`29/12/2026`): 9 Kênh Content Tự Xây + 5 Kênh Transformative Reup = 14 Kênh

Từ ngày **29/12/2026**, toàn bộ hệ thống sản xuất được tinh gọn và nâng cấp lên **`Cinema v5.0`**, loại bỏ hoàn toàn các ngách tạp học bão hòa/rủi ro thấp RPM và tập trung 100% hỏa lực vào **14 kênh hiệu suất cao nhất**:
- **7 Kênh Short Tự Xây (`9:16` `1080×1920 @ 30fps`, `62 – 74 giây`)**: `K01`, `K05`, `K10`, `K11`, `K12`, `K13`, `K14`.
- **2 Kênh Phim Tài Liệu Lịch Sử Dài Tự Xây (`16:9` `1920×1080 @ 30fps`, `7.5 – 8.5 phút` + Bìa Dọc `9:16`)**: **`K08` (`Long-01 日本史`)**, **`K06` (`Long-02 世界史`)**.
- **5 Kênh Transformative Commentary Reup (`9:16` `1080×1920 @ 30fps`, Cloud/Local `reup_pipeline.py`)**: **`K02`, `K03`, `K04`, `K07`, `K09`** (`Reup 1..5`).
- **14 Kịch Bản Mẫu Chuẩn Vàng Đã Duyệt (`9 Content + 5 Reup`)**: [`docs/14-KICH-BAN-MAU-DA-DUYET-V5.md`](docs/14-KICH-BAN-MAU-DA-DUYET-V5.md).

> **CẢNH BÁO QUAN TRỌNG**: Toàn bộ tài liệu của 7 kênh tự xây cũ đã nghỉ hưu (`KENH-02-KAGAKU`, `KENH-03-JINTAI`, `KENH-04-YASEI`, `KENH-06-SHOWA-CINEMA`, `KENH-07-OKANE`, `KENH-08-EDO`, `KENH-09-SHOKU` cùng các bản cũ `KENH-05-URA-MONEY`, `KENH-10-JINJA`, `KENH-11-TABI`, `14-KICH-BAN-CHUAN-VIRAL-2026-12-28`) đã được xóa sạch khỏi `docs/` để AI không bao giờ đọc nhầm luật cũ.

---

## 3. Bảng Đặc Tả Chi Tiết 9 Kênh Content Tự Xây (`7 Short + 2 Long`)

| Mã Kênh | File Đặc Tả & 30 Chủ Đề | Engine & Khung (`style`) | Giọng Đọc & Tốc Độ Chuẩn | Kiến Trúc Thị Giác & Luật Mở Màn `Cinema v5.0` |
| :---: | --- | --- | --- | --- |
| **K01**<br>*(Short 9:16)* | [`docs/KENH-01-KOSHITSU-SEIJIKA.md`](docs/KENH-01-KOSHITSU-SEIJIKA.md) | `news/render.py`<br>`"style": "magazine"` | `VOICEVOX:青山龍星`<br>`speed: 1.16`<br>`pause: 0.20 / 0.34`<br>BGM: `owner-flute-1-long.mp3` | **Hoàng thất & Toàn bộ Thủ tướng – Chính trị gia Nhật Bản từ thời có máy ảnh (`1860s – 2020s`)**: Dấu `政治家の決断 / 日本政治秘話 / 皇室の物語...`, `100%` ảnh tư liệu thật (`0%` AI, `0%` Chiến Quốc). Mở `0.0s` bằng **cận mặt nhân vật nhận ra ngay** + thẻ định danh đỏ `era` chính tâm `cx = 540` + **câu dẫn dựng thẳng thế đối đầu/xung đột quyền lực nghẹt thở** (`headline` hiện rõ tình thế; cấm mở bằng câu thoại trống không bối cảnh), rồi mới tung câu thoại nguyên văn `「…」` (`"quote": true`) nét `100%` làm đòn knock-out ở Cảnh 2/3. |
| **K05**<br>*(Short 9:16)* | [`docs/KENH-05-FUSHI-KEIZAI.md`](docs/KENH-05-FUSHI-KEIZAI.md) | `news/fushi.py`<br>`"style": "fushi"` | `VOICEVOX:青山龍星`<br>`speed: 1.15`<br>`pause: 0.18 / 0.28`<br>BGM: `kagaku-scifi-tension.mp3` | **Kinh tế thực chiến, Thuế, BHXH & Toán dòng tiền Yên Nhật**: Vỏ bìa trắng cố định Heavy Mincho + hộp xám `#EAEAEA` + tranh biếm họa màu nước `@makotosan1.3` zoom 1 lượt `cv2.warpAffine` mượt `+21.5..+24.5%`; ruột khóa **`>= 3` con số Yên/`%`/năm thật**, chặn cứng `100%` đạo lý self-help lò AI (`fushi_economy_problems`). |
| **K10**<br>*(Short 9:16)* | [`docs/KENH-10-MISUTERI.md`](docs/KENH-10-MISUTERI.md) | `news/misuteri.py`<br>`"style": "misuteri"` | `VOICEVOX:青山龍星`<br>`speed: 1.12`<br>`pause: 0.22 / 0.28`<br>BGM: `owner-flute-1-long.mp3` / `kagaku-scifi-tension.mp3` | **Bí ẩn lịch sử Nhật Bản, Đất cấm (`禁足地`), Cổ vật (`オーパーツ`) & Thế kỷ trống (`空白の4世紀`)** chuẩn 1:1 `@yofukashi_misuteri`: `100%` dark-cinema AI `9:16`, camera `+30%` `warpAffine` + sương đêm & đốm lửa linh hồn 30fps, `中央大見出し` Đỏ Huyết `#E11D24` kèm Furigana `ルビ`. **Bắt buộc `Subject-First Hook`**: xướng tên cấm địa/cổ vật ngay vế đầu `0.0–1.8s` khớp tiêu đề đỏ, cấm rào bổ ngữ dài 30+ chữ đẩy chủ thể xuống cuối câu! |
| **K11**<br>*(Short 9:16)* | [`docs/KENH-11-SEKAI-CHIRI.md`](docs/KENH-11-SEKAI-CHIRI.md) | `news/chiri.py`<br>`"style": "chiri"`<br>`scope: "world"`<br>`theme: "nekosuki"` | `VOICEVOX:青山龍星`<br>`speed: 1.15`<br>`pause: 0.18 / 0.28`<br>BGM: `chiri-pulse-discovery.mp3` | **Bí ẩn Bản đồ Thế giới, Ảo giác Mercator & Eo biển/Biên giới quốc tế**: Vệ tinh tối Esri + kéo polygon Nhật Bản/quốc gia trượt đè lục địa khác ở **tỷ lệ diện tích mặt cầu thật (`geodesic equal-area`, `locked: true`)** + **`250` quốc kỳ offline (`world_flags.zip`)** gắn trên `map_labels` & `glass_cards` (`0%` ảnh vuông Wikipedia, câu ngắn `<= 32` chữ). |
| **K12**<br>*(Short 9:16)* | [`docs/KENH-12-KOTOBA.md`](docs/KENH-12-KOTOBA.md) | `news/kotoba.py`<br>`"style": "kotoba"` | **`aivis:まお/おちつき`**<br>`speed: 1.15`<br>`pause: 0.20 / 0.34`<br>BGM: `kotoba-modern-rhodes.mp3` | **Trang sách mở `縦書き` + Storyboard Anime màu nước tâm lý chữa lành** chuẩn `@shinrinomado`: Scene 1 trang sách `kotoba_book_base.jpg` zoom sâu `+24.5%` giữ tới đúng lúc đọc dứt câu tiêu đề sách; thân bài `>= 18` góc máy anime màu nước sáng tràn `9:16` (`+22..26%` motion, chuyển cảnh `暗転`), chữ Mincho trắng `#FFFFFF` `50px` chính tâm `cy = 960` (`0%` rác `TOP5`/pill cũ). |
| **K13**<br>*(Short 9:16)* | [`docs/KENH-13-OTONA-KAZOKU.md`](docs/KENH-13-OTONA-KAZOKU.md) | `news/kotoba.py`<br>`"style": "otona"` | `VOICEVOX:青山龍星`<br>`speed: 1.13`<br>`pause: 0.24 / 0.40`<br>BGM: `kotoba-modern-rhodes.mp3` | **Điện ảnh tả thực `35mm` Gia đình, Vợ chồng lâu năm & Cha mẹ – Con cái trưởng thành Nhật Bản (`実家・親子・熟年夫婦`)**: `100%` ảnh `35mm` gia đình Nhật `9:16`, chuyển động `warpAffine` mượt (`0` lắc `breath`, `0` nảy phụ đề), Thẻ Washi Đỉnh Cảnh 1 + Pill Washi Chốt Hạ Đáy Cảnh Kết (`ピーク切り`). |
| **K14**<br>*(Short 9:16)* | [`docs/KENH-14-NIHON-CHIRI.md`](docs/KENH-14-NIHON-CHIRI.md) | `news/chiri.py`<br>`"style": "chiri"`<br>`scope: "japan"`<br>`theme: "nekosuki"` | `VOICEVOX:青山龍星`<br>`speed: 1.15`<br>`pause: 0.18 / 0.28`<br>BGM: `chiri-pulse-discovery.mp3` | **Bản đồ vệ tinh tối 47 tỉnh thành Nhật Bản chuẩn `@nekosukizugi`**: Vệ tinh tối GSI + biển đêm sâu + kéo polygon 3D tỉnh đè so kích thước thật ở `1.5s` (`hook_slam`, `locked: true`) + thẻ kính mờ `glass_cards` & mặt cắt `cross_section` (`0%` ảnh vuông Wikipedia che bản đồ, tự ẩn tiêu đề trên sau Cảnh 1). |
| **K08**<br>*(Long-01 16:9)* | [`docs/KENH-LONG-01-NIHONSHI.md`](docs/KENH-LONG-01-NIHONSHI.md) | `news/rekishi.py`<br>`"style": "rekishi"`<br>`theme: "nihonshi"` | `VOICEVOX:青山龍星`<br>`speed: 1.14` (`~360 c/m`)<br>`pause: 0.28 / 0.08` | **Phim tài liệu Lịch sử Nhật Bản `16:9` (`1920×1080`, `7.5–8.5 phút`, `8分でわかる日本史`)**: Sumi-Black + Vermilion + Gold; `1` cú trượt camera `+30%` liền mạch/ảnh; `2–3` sa bàn địa hình 3D GSI DEM gắn cờ quốc gia & phe phái (`JP / MAKOTO / KINKI`); phụ đề Mincho kèm Furigana `ルビ`; tự xuất bìa dọc `9:16` cận mặt nhân vật; kịch bản 5 hồi `2,700–3,100` chữ. |
| **K06**<br>*(Long-02 16:9)* | [`docs/KENH-LONG-02-SEKAISHI.md`](docs/KENH-LONG-02-SEKAISHI.md) | `news/rekishi.py`<br>`"style": "rekishi"`<br>`theme: "sekaishi"` | **`aivis:まお/おちつき`**<br>`speed: 1.29` (`~355 c/m`)<br>`pause: 0.28 / 0.08` | **Phim tài liệu Chiến tranh hiện đại, Chiến tranh Lạnh & Đế chế sụp đổ `16:9` (`1920×1080`, `7.5–8.5 phút`, `8分でわかる世界史`)**: Midnight-Navy + Amber-Bronze; kho ảnh NARA/Public Domain (`1` cú trượt `+30%`/ảnh) + `2–3` sa bàn 3D DEM toàn cầu gắn `250` quốc kỳ ISO (`world_flags.zip`); phụ đề Furigana `ルビ`; bìa dọc `9:16` cận mặt nhân vật; kịch bản 5 hồi `2,650–3,050` chữ. **Bắt buộc Câu 1 (`0.0s`) bắn thẳng 1 câu hỏi nghịch lý trực diện** (`なぜ中国史上初の統一王朝『秦』は、わずか15年で滅び去ったのか。`), cấm rào đón 2–3 câu tới `0:14s`! |

---

## 4. Hệ Thống 5 Kênh Transformative Commentary Reup (`reup-video.yml` / `tools/reup_pipeline.py`)

Vận hành qua `.github/workflows/reup-video.yml`, `tools/reup_pipeline.py` và `tools/reup_dispatch.py`, lưu sổ chống trùng tại [`DA-LAM-REUP.md`](DA-LAM-REUP.md):

### 4.1. Định Vị 5 Kênh Reup Bình Luận Biến Đổi (`Transformative Commentary`)
1. **Reup 1 — Hollywood 考察 (`映画考察・海外名作ドラマ考察`)**: Giải mã chi tiết ẩn, quyết định nghẹt thở và tầng ý nghĩa sâu trong điện ảnh Hollywood & drama y khoa/hình sự Mỹ.
2. **Reup 2 — K-Drama / Netflix 考察 (`韓国ドラマ・Netflix話題作考察`)**: Phân tích tâm lý nhân vật,伏線 (foreshadowing) và nghịch lý xã hội trong bom tấn Hàn Quốc & Netflix Originals.
3. **Reup 3 — Western / Pixar Animation 考察 (`海外・ピクサー3Dアニメ考察`)**: Phân tích thông điệp người lớn và chi tiết cài cắm trong hoạt hình 3D phương Tây / Pixar / Disney / DreamWorks (**LUẬT SẮT BẢN QUYỀN NỘI ĐỊA NHẬT: `0%` Japanese Anime — cấm tuyệt đối đụng tới anime Nhật Bản!**).
4. **Reup 4 — Animal Rescue Story (`動物救出・感動の実話ストーリー`)**: Kể chuyện hành trình giải cứu & phục hồi kỳ diệu của động vật ngoài đời thực bằng lời dẫn tiếng Nhật giàu cảm xúc.
5. **Reup 5 — True Stories & Humanist Courtroom (`実話・人情法廷ドラマ考察`)**: Những phiên tòa nhân văn có thật, phán quyết chạm lương tri và câu chuyện đời thực truyền cảm hứng.

### 4.2. Năm (5) Chốt Chặn Kỹ Thuật Bắt Buộc Của `reup_pipeline.py`
1. **Beat-Locked Frame-Exact Voice-to-Shot Sync (`beats: [{"say": ..., "shots": [...]}]`)**: Khóa khớp chính xác từng khung hình video theo đúng thời lượng từng câu thoại TTS (`0.000s` trôi lệch âm–hình).
2. **Tỷ Lệ Sử Dụng Nguồn `<= 1/3` (`<= 33% – 35%` Source Usage Ratio)**: Chặn cứng việc cắt nguyên 1 đoạn dài liên tục từ video gốc.
3. **Trộn Cảnh Phi Tuyến Bằng Micro-Clips `<= 3.5 Giây` (`Non-Linear Shuffled Micro-Clips`)**: Xáo trộn thứ tự thời gian và chia nhỏ thành các cú cắt động `1.5s – 3.5s` theo đúng luận điểm phân tích (`考察`).
4. **Tắt `100%` Âm Thanh Gốc + Thuyết Minh Tiếng Nhật Mới `100%`**: Loại bỏ hoàn toàn thoại/nhạc bản quyền gốc, thay bằng giọng bình luận tiếng Nhật (`VOICEVOX:青山龍星` hoặc `aivis:まお/おちつき`) + BGM sạch bản quyền + khung `cinema_box` xóa sạch hardsub ngoại ngữ.
5. **Hard `10×10`-Tile Spatial Live-Motion Guard (`check_clip_has_real_motion`) + Bảng Kiểm Định `_beats_qc.jpg`**: Chia khung hình thành lưới không gian `10×10` ô để đo chuyển động diễn viên/camera thật, tự động từ chối mọi đoạn ảnh tĩnh slideshow giả video và xuất tấm `<job_id>_beats_qc.jpg` đối chiếu trực quan từng beat lời đọc với khung hình thực tế.

---

## 5. Các Luật Chung Cốt Lõi & Lệnh Kiểm Định Trước Khi Xuất Bản

1. **6 Khóa Kịch Bản Bản Xứ Tự Động (`script_craft_problems` & `ai_prose_problems` trong `news/custom.py`)**:
   - Cấm sạch câu dẫn MC sách giáo khoa (`今回は〜について解説します`, `ご存知でしょうか`), câu mồi rỗng (`特に第1位は`, `最後まで見てください`, `コメント欄で教えてください` trong voice), câu cảm thán hộ khán giả (`まさに奇跡`, `信じられない光景`) và câu nhai lại ý (`Semantic Repetition Detector`).
   - Nhịp câu có phanh ngắn – đấm dài (`>= 2` câu `<= 30` chữ, độ dài TB `<= 38.5–39.5` chữ/câu), nhất quán `100%` văn thể (`文体統一`), `100%` dòng có `"say"` thuần kana đã kiểm chứng phát âm NHK.
   - Hai lệnh cấm vĩnh viễn trên mọi kênh: **① Cấm thanh tiến trình chia đoạn (`segmented progress bar`)**; **② Cấm tiếng nổ trầm SFX (`BOOM/HIT/PING`) và nhạc nền có tiếng tim đập (`heartbeat sub-bass`)**.
2. **Quy Trình Kiểm Tra Lệnh Chuẩn**:
   ```powershell
   # Kiểm tra kịch bản & toàn bộ cổng an toàn kênh Short (7 kênh):
   python -m news.custom stories/<slug>.json
   python tools/video_issue_test.py

   # Kiểm tra & dựng phim tài liệu lịch sử dài 16:9 (Long-01 / Long-02):
   python tools/rekishi_test.py
   python -m news.render stories/<long-slug>.json /tmp/out-long

   # Kiểm tra & chạy pipeline Reup 5 kênh:
   python tools/reup_test.py
   python tools/reup_dispatch.py transcribe --input "<raw.mp4>" --job-id <job_id>
   python tools/reup_dispatch.py render --spec <spec.json> --job-id <job_id> --out "<out.mp4>"
   ```
