# 🎥 Bộ Luật Hình Ảnh & Đạo Diễn Khung Hình Chuẩn `Cinema v5.0` (`29/12/2026`) — 9 Kênh Content Tự Xây (`7 Short + 2 Long 16:9`) & 5 Kênh Transformative Reup

> [!IMPORTANT]
> **Triết lý Thị giác `Cinema v5.0` (Khớp Từng Pixel Với Mã Nguồn Renderer):**
> - **Đã xóa sạch 100% quy tắc hình ảnh của 7 kênh cũ đã nghỉ hưu**.
> - **3 Trụ Cột Chất Lượng `v5.0`**: **① `0%` chữ Hán giả loạn nét AI (`AI文字化けゼロ`) & `0%` watermark** · **② Chuyển động camera float32 `cv2.warpAffine` 1 lượt mượt như lụa (`0` rung lắc `breath`, `0` double-zoom giật giữa cảnh, `0` chớp biên cắt)** · **③ `0.0px` chữ đè mặt chủ thể hay chạm cột nút TikTok (`cx = 540`, `x < 916`, `y < 1470`)**.

---

## PHẦN I — 6 LUẬT HÌNH ẢNH CHUNG BẮT BUỘC

1. **Cấm Tuyệt Đối Hình Độn `0%` Thông Tin & Lặp Ảnh**: Không treo 1 khung hình tĩnh quá `4.5s` trên kênh Short (`16 – 24` shots/video `~68s`); cấm dùng lại cùng 1 bức ảnh/clip 2 lần trong bài.
2. **Đòn Thị Giác `0.2 Giây` Trên `cover` & Frame `0.0s`**:
   - Kênh Nhân vật/Lịch sử (`K01`, `Long-01`, `Long-02` `cover_9x16.png`): **Bắt buộc `100%` chân dung cận mặt con người thật nhận ra ngay** (`0%` tòa nhà rỗng, `0%` tờ tiền/văn kiện phẳng ở `0.0s`).
   - Kênh Khung Thương Hiệu Cố Định (`K05` Bìa trắng `@makotosan1.3`, `K12` Trang sách mở `@shinrinomado`): Giữ đồng bộ `100%` lưới Profile kênh, zoom mượt `+24.5%` tới hết câu đọc tiêu đề.
   - Kênh Bản Đồ (`K11`, `K14`): Kéo polygon quốc gia/tỉnh trượt đè so kích thước thật ngay giây `1.5s` trên nền vệ tinh đêm tối.
3. **Cấm Tuyệt Đối Chữ Giả AI (`AI文字化けゼロ`)**: Mọi prompt tranh AI trên `K05, K10, K12, K13` bắt buộc khóa `strictly zero text, zero kanji, zero letters, zero numbers, zero logos`; giấy tờ/biển hiệu đặt úp hoặc xóa mờ bokeh `f/1.4`.
4. **Chuyển Động Camera 1 Lượt `cv2.warpAffine` (`INTER_CUBIC | WARP_INVERSE_MAP`) + Cache Tham Chiếu Mạnh**: Không bao giờ dùng 2 lớp parallax trên bản đồ phẳng, trang sách hay cảnh dark-cinema (`fx.depth: false`), loại bỏ triệt để hiện tượng rách viền và giật lùi frame 0.
5. **Tọa Độ Chính Tâm `cx = 540` & Phụ Đề Nét `100%` Từ Frame 0**: Toàn bộ phụ đề bật tức thì `100%` độ tương phản (`0` alpha-fade chớp mắt, `0` nảy dọc, lược dấu `。` thừa trên thẻ hiển thị).
6. **Soi Mắt Thực Tế `100%` Trước Khi Xuất Bản**: Luôn mở kiểm tra trực tiếp `cover.jpg` / `cover_9x16.png`, `sheet.jpg` và `_beats_qc.jpg` (với Reup) bằng mắt trước khi giao video.

---

## PHẦN II — ĐẶC TẢ KHUNG HÌNH RIÊNG CHO 9 KÊNH CONTENT TỰ XÂY

### 1. Kênh 1 (`style: "magazine"`, `9:16`) — Tuần San Hoàng Thất & Chính Trị Gia (`1860s – 2020s`)
- **Cửa sổ ảnh `1080×1000` (`y = 0..1000`) + Trang giấy kem `#fbfaf7` (`y = 1009..1920`)**: `100%` ảnh/phim tư liệu lịch sử thật (`wiki:`, `jps:`, `video:`), **`0%` AI**.
- **Frame `0.0s` bắt buộc**: Chân dung cận mặt chính khách/nhân vật Hoàng thất dễ nhận diện (`focus: [0.42..0.56, 0.12..0.26]`, né dấu đỏ `kicker` góc trên–trái `x = 48..264, y = 190..248`) + thẻ định danh đỏ `era` chính tâm `cx = 540` + `headline` bối cảnh xung đột. Văn kiện/tiền cổ phẳng chỉ đưa vào thân bài với `"fit": "contain", "depth": false` (`move` thuộc `"push-in" | "pull-back" | "hold"`).

### 2. Kênh 5 (`style: "fushi"`, `9:16`) — Bìa Trắng `@makotosan1.3` + Tranh Biếm Họa Kinh Tế Màu Nước
- **Scene 1 (`0.0s` & `cover.jpg`)**: Nền trắng `#FFFFFF`, nửa trên (`y = 220..835`, `cx = 540`) ghim tĩnh `3–4` dòng Heavy Mincho đen + hộp xám `#EAEAEA` cho dòng `[...]`; nửa dưới (`872×820`) tranh biếm họa zoom mượt `+24.5%`.
- **Scenes 2..N (`>= 14` shots)**: `100%` `file:` tranh biếm họa mực tàu & màu nước ấm (`風刺絵本`) tràn `1080×1920` (`0` màn tối che tranh), zoom/pan C1 `+21.5..+24.5%`, phụ đề Heavy Mincho `52px` tại `cy = 1135` (bật hào quang đỏ `#e61922` ở câu `"yellow": true`).

### 3. Kênh 10 (`style: "misuteri"`, `9:16`) — Điện Ảnh Tối Bí Ẩn Lịch Sử & Đất Cấm `@yofukashi_misuteri`
- **Full-Bleed `1080×1920` Dark Cinema (`>= 14` shots `file:` AI `9:16`, `fx.depth: false`)**: Camera đẩy mạnh **`+28%..+34%` (`~+30%`)** + pan chéo `11..16%` ngay từ Frame 0, đi kèm **2 lớp sương đêm trôi ngược chiều + hạt tàn lửa/linh quang vàng cổ & đỏ thẫm 30fps**.
- **Typography (`0` hộp băng-rôn đỉnh)**: `中央大見出し` (`scenes[*].misuteri`) chữ `ShipporiMinchoB1-ExtraBold` Đỏ Huyết `#E11D24` + Trắng Ngà `#F8FAFC` tại `cx = 540, y ~ 760..910` có chữ **Furigana `ルビ` trắng viền đen** trên đỉnh Hán tự; phụ đề đáy `58–62px` Mincho không hộp đen, tô Vàng Cổ `#FFCF56` số liệu & Đỏ `#F04438` từ khóa cấm địa.

### 4. Kênh 11 (`style: "chiri"`, `scope: "world"`, `9:16`) — Bản Đồ Vệ Tinh Thế Giới & `250` Quốc Kỳ Offline
- **Vệ tinh tối Esri + `world_countries.json.gz` + `world_flags.zip` (`250` quốc kỳ)**: Kéo polygon Nhật Bản/quốc gia theo **tỷ lệ diện tích cầu thật (`geodesic equal-area`)** đè lên châu Âu/Mỹ, khóa `"locked": true` qua cú cắt cảnh.
- **Gắn quốc kỳ sắc nét** lên cả `map_labels` (`"flag": "GB"`) và thẻ kính mờ `glass_cards` (`"flags": ["JP", "GB"]`). **`0%` ảnh vuông Wikipedia (`photo` bị cấm cứng)**; `masthead` 2 dòng (`<= 17` chữ/dòng) tự ẩn sau Cảnh 1.

### 5. Kênh 12 (`style: "kotoba"`, `9:16`) — Trang Sách Mở `縦書き` + Anime Màu Nước `@shinrinomado`
- **Scene 1**: Phôi sách `file:stories/media/assets/kotoba_book_base.jpg` (`depth: false`) in chữ dọc + mascot mèo, **zoom `+24.5%` giữ liền mạch tới khi giọng `aivis:まお/おちつき` đọc hết câu tiêu đề sách**.
- **Scenes 2..N (`>= 18` góc máy)**: `100%` `file:` anime màu nước sáng tràn `1080×1920`, camera `+22..26%` (`push-in / pan-right / punch-in / pull-back`), cắt `0.08s` trong cảnh + `0.46s` `暗転` (Dip-to-Black) chuyển cảnh, phụ đề trắng tuyết `#FFFFFF` Mincho `50px` tại chính tâm `cx = 540, cy = 960` (`0%` rác `TOP5`/pill cũ).

### 6. Kênh 13 (`style: "otona"`, `9:16`) — Điện Ảnh Nhiếp Ảnh `35mm` Gia Đình Nhật Bản
- **`100%` `file:` ảnh tả thực `35mm` (`Kodak Portra 400 · v3.2-deplastic`, `>= 15` shots)**: Nội suy `warpAffine` êm mượt (**`0` lắc `breath`, `0` `punch-in`, `0` nảy phụ đề**).
- **Bố cục 3 pha Washi (`cx = 540`)**: Cảnh 1 bật Thẻ Washi Đỉnh `masthead` (`y = 194..388`, đặt mặt nhân vật ở `focus_y = 0.43..0.46`); Cảnh 2..N mở thoáng `y = 200..1040` trên phụ đề Mincho `58px`; Cảnh Kết bật Pill Washi Đáy `kicker` (`y = 1374`).

### 7. Kênh 14 (`style: "chiri"`, `scope: "japan"`, `9:16`) — Bản Đồ Vệ Tinh 47 Tỉnh Thành `@nekosukizugi`
- **Vệ tinh tối GSI + `japan_prefs.json.gz` + Biển đêm sâu**: Polygon tỉnh nổi khối 3D phát sáng, kéo tỉnh đè so diện tích thật ngay giây `1.5s` (`"zoom_curve": "hook_slam"`, khóa `"locked": true` ở cảnh sau), kết hợp `glass_cards`, `routes` và mặt cắt `cross_section` (đối chiếu `東京タワー 333m`). **`0%` ảnh vuông Wikipedia (`photo` bị cấm cứng)**; `masthead` 2 dòng tự ẩn sau Cảnh 1.

### 8. Kênh 8 (`Long-01` · `style: "rekishi"`, `theme: "nihonshi"`, `16:9` `1920×1080`) — Tài Liệu Lịch Sử Nhật Bản
- **Bảng màu**: Sumi-Black `#0B0A0A` + Vermilion `#D63826` + Antique Gold `#D8B15B`.
- **Chuyển động & Sa bàn 3D**: Mỗi ảnh cổ/Nishiki-e chạy đúng **1 cú trượt `+30%` liền mạch không gãy** (`0` double-zoom, `0` ghost crossfade) + `2–3` **sa bàn địa hình 3D GSI DEM (`region: "japan"`)** bay nghiêng phối cảnh 3D kèm cờ quốc gia & phe phái (`JP`, `MAKOTO` 誠の旗, `KINKI` 錦の御旗) trên `stamp_flag` và `callouts`. Phụ đề Mincho có Furigana `ルビ`; bắt buộc xuất bìa dọc **`cover_9x16.png` cận mặt nhân vật lịch sử**.

### 9. Kênh 6 (`Long-02` · `style: "rekishi"`, `theme: "sekaishi"`, `16:9` `1920×1080`) — Tài Liệu Lịch Sử Thế Giới & Đại Chiến
- **Bảng màu**: Midnight-Navy `#07101D` + Amber-Bronze `#DF9B38` + Ice-Silver `#EDF2F7`.
- **Tư liệu & Sa bàn 3D Toàn cầu**: Ảnh lưu trữ độ phân giải cao NARA / U.S. Signal Corps / Commons (`1` cú trượt `+30%` liền mạch/ảnh) + `2–3` **sa bàn 3D DEM toàn cầu (`region: "global"`)** tích hợp **`250` quốc kỳ ISO (`world_flags.zip`)** trên `stamp_flag` & `callouts`. Phụ đề Furigana `ルビ`; bắt buộc xuất bìa dọc **`cover_9x16.png` cận mặt nhân vật lịch sử**.

---

## PHẦN III — QUY CHUẨN KHUNG HÌNH & CHỐNG TRÙNG CHO 5 KÊNH REUP (`reup_pipeline.py`)

1. **Khung `cinema_box` (`1080×1920 @ 30fps`) & Xóa Sạch Hardsub Gốc**: Cắt bỏ dải hardsub ngoại ngữ (`crop_bottom_pct` / `mask_band`), căn khung điện ảnh sắc nét kèm Tiêu đề Hook 2 dòng trên đỉnh (`y ~ 245..365`, tô màu từ khóa `**...**`) và phụ đề tiếng Nhật chính tâm `cx = 540` (`x = 160..920`).
2. **Tường Lửa Nội Dung Reup 3**: Chỉ dùng hoạt hình 3D phương Tây / Pixar / Disney / DreamWorks (**`0%` Japanese Anime**).
3. **Kiểm Định Chuyển Động Thật (`10×10`-Tile Live-Motion Guard)**: Mọi micro-shot (`<= 3.5s`, phi tuyến, tổng `<= 1/3` nguồn, tắt `100%` tiếng gốc) đều phải vượt qua bộ đo chuyển động lưới `10×10` ô (`check_clip_has_real_motion`) và được kiểm tra mắt trên tấm **`<job_id>_beats_qc.jpg`**.
