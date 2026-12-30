# 🎥 Bộ Luật Hình Ảnh & Đạo Diễn Khung Hình Chuẩn `Cinema v5.1` (`31/12/2026`) — 9 Kênh Content Tự Xây (`7 Short + 2 Long 16:9`) & 5 Kênh Transformative Reup

> [!IMPORTANT]
> **Triết lý Thị giác `Cinema v5.1` (Khớp Từng Pixel Với Mã Nguồn Renderer & `tools/tiktok_preflight.py`):**
> - **1 Kênh = 1 Vỏ Nhận Diện Duy Nhất**: Không pha trộn vỏ kênh khác nhau trên cùng 1 tài khoản; tối ưu độ sắc nét di động, ánh sáng và chuyển động ngay từ Frame `0.0s` trong đúng 1 vỏ khóa cứng của từng kênh.
> - **4 Trụ Cột Chất Lượng `v5.1`**: **① Broadcast Audio `-14.5 LUFS` sạch không bơm nhiễu nền** · **② Chuyển động ngay `0.0s` (`Frame-0 Motion Gate`: kẹp `drag.span[0] <= 0.02`, cắt bìa `<= 2.2s`)** · **③ Tương phản chữ di động >7:1 (`62px` + gối nền mờ K05/K12, mực đỏ/đen thẻ luật K05, `122px` đỏ tươi K10, vá lỗi chồng 3 khối chữ Cảnh 1 K13 + Kodak Portra sáng ấm)** · **④ `0.0px` chữ đè mặt hay chạm cột nút TikTok (`cx = 540`, `x < 916`, `y < 1470`)**.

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

### 2. Kênh 5 (`style: "fushi"`, `9:16`) — Bìa Trắng Đỏ Đậm `v5.1` + Tranh Biếm Họa Kinh Tế & Bảng Yên `stat_card`
- **Scene 1 (`0.0s – <= 2.2s` & `cover.jpg`)**: Nền trắng `#FFFFFF`, nửa trên (`y = 200..752`, `cx = 540`, `x = 128..912`) chữ Heavy Mincho **`74–82px`** + hộp **Đỏ Tạp Chí `#C8102E` chữ trắng** cho dòng `[...]`; nửa dưới khung tranh lớn `912×864` zoom `+22.5%` mượt C1.
- **Scenes 2..N (`>= 14` shots)**: Tranh biếm họa màu nước ấm tràn `1080×1920`, thẻ luật `scene.value` in **mực Đỏ `#B91C1C` / Đen `#141418`** trên nền kem `#FAF8F4` (diệt lỗi trắng-trên-trắng), phụ đề **`62px`** có gối bóng mờ lông vũ (`stroke 6.6px`), hỗ trợ bảng tiền Yên `scene.fushi.card` để kéo tỷ lệ Save `40–62%`.

### 3. Kênh 10 (`style: "misuteri"`, `9:16`) — Điện Ảnh Tối Bí Ẩn Lịch Sử & Không Ảnh Thật `v5.1`
- **Full-Bleed `1080×1920` Dark Cinema (`>= 14` shots `9:16`, `>= 50%` AI `file:`, cho phép không ảnh/vệ tinh thật Cảnh 1, `fx.depth: false`)**: Camera đẩy `+28..34%` + sương đêm/tàn lửa 30fps, gỡ đè midtone tối xỉn (`0.97 + 0.06*norm`) giữ rõ chi tiết di động.
- **Typography**: `中央大見出し` phóng lớn **`122px` (`<= 5` chữ) / `106px` (`6–7` chữ)** Đỏ Tươi `#FF1E27` kèm Furigana `ルビ`; phụ đề đáy `58–62px` Mincho không hộp đen.

### 4. Kênh 11 (`style: "chiri"`, `scope: "world"`, `9:16`) — Bản Đồ Vệ Tinh Thế Giới & `250` Quốc Kỳ Offline
- **Vệ tinh tối Esri + `world_countries.json.gz` + `world_flags.zip` (`250` quốc kỳ)**: Kéo polygon cầu thật **bắt đầu ngay Frame 0 (`drag.span[0] <= 0.05`)**, `>= 9` cảnh (`10–14` khuyến nghị), khóa `"locked": true` qua cú cắt cảnh. **`0%` ảnh vuông Wikipedia**; `masthead` 2 dòng tự ẩn sau Cảnh 1.

### 5. Kênh 12 (`style: "kotoba"`, `9:16`) — Anime Màu Nước Chữa Lành & Sách Mở Nhanh `v5.1`
- **Scene 1**: Mở sách `kotoba_book_base.jpg` (`<= 2.2s`, `<= 20` chữ) kèm hạt nắng ấm bay từ `0.0s`, HOẶC mở thẳng `0.0s` bằng cảnh cận anime `9:16` (`2027-01-01+`).
- **Scenes 2..N (`>= 18` góc máy)**: Anime màu nước sáng tràn `1080×1920`, `暗転` rút gọn `0.16s`, phụ đề trắng tuyết Mincho **`62px`** (`stroke 5.8px`) có gối nền mờ lông vũ (`x = 132..916`) và chuyển vế tức thì (`0` chớp fade).

### 6. Kênh 13 (`style: "otona"`, `9:16`) — Điện Ảnh Nhiếp Ảnh `35mm` Kodak Portra Sáng Ấm `v5.1`
- **`100%` `file:` ảnh tả thực `35mm` sáng ấm (`Brightness 1.07`, `Color 1.06`, bỏ màn tối đỉnh, giảm màn đáy `<= 92`, `>= 15` shots)**: Nội suy `warpAffine` êm mượt (`0` lắc `breath`, `0` `punch-in`).
- **Bố cục Washi chuẩn (`cx = 540`)**: Cảnh 1 CHỈ bật Thẻ Washi Đỉnh cỡ lớn **`58px`** (`x = 128..912`) + Phụ đề (đã vá lỗi chồng Pill Đáy lên Cảnh 1!); Cảnh Kết mới bật Pill Washi Đáy `kicker` (`y = 1374`).

### 7. Kênh 14 (`style: "chiri"`, `scope: "japan"`, `9:16`) — Bản Đồ Vệ Tinh 47 Tỉnh Thành `v5.1`
- **Vệ tinh tối GSI + `japan_prefs.json.gz`**: Kéo polygon 3D tỉnh **ngay Frame 0 (`drag.span[0] <= 0.05`)**, `>= 9` cảnh (`10–14` khuyến nghị), `cross_section` tự chú thích `海面 0m` & `最高標高/最深` khi chỉ truyền `points`. **`0%` ảnh vuông Wikipedia**.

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
