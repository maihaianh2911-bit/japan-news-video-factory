# Thiết kế Kênh 11 — Du lịch – Phương tiện & Thế giới (`style: "tabi"`)

> [!IMPORTANT]
> **Kênh 11** đã được kích hoạt trở lại trong hệ thống 13 kênh vận hành chính thức (`FOCUS = {1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14}`), thay thế slot *Review phim B (ĐÃ NGHỈ)* và được khóa tự động từ khâu mở phiếu (``tools/video_issue.py``), kiểm duyệt kịch bản (``tabi_problems``) cho tới bộ dựng khung (``news/render.py``).

---

## 1. Nhận diện Kênh Tiếng Nhật (TikTok / YouTube Shorts)

| Hạng mục | Thiết kế đề xuất | Lý do chọn theo dữ liệu thực chiến Nhật |
| --- | --- | --- |
| **Tên kênh chính (Khuyên dùng)** | **旅と乗り物の裏知識【世界の謎】** | Phủ trọn cả 3 trụ cột (Du lịch + Tàu bay/Du thuyền + Bí ẩn Thế giới) mà vẫn ghim đúng từ khóa kích thích tò mò `裏知識` (kiến thức hậu trường). |
| **Tên thay thế ngắn gọn** | **世界と旅の衝撃雑学** / **旅と空港のミステリー** | Dễ nhớ trên thanh hiển thị TikTok di động, mở rộng biên độ sang sân bay, khách sạn và luật lạ quốc tế. |
| **Bio chuẩn (TikTok & Shorts)** | `飛行機・豪華客船・ホテルの裏側から、世界の衝撃ルールまで1分で解説✈️🌍`<br>`知ると次の旅が10倍面白くなる雑学を毎日配信！` | Nêu rõ giá trị nhận được trong 1 phút, đánh trúng tâm lý thích khám phá hậu trường của tệp khán giả Nhật 25–65+. |
| **Giọng đọc & Tốc độ** | `VOICEVOX:青山龍星` · `speed: 1.20–1.25` · `"voice": 2.4` (`-9.3 dB`) | Giọng nam trầm uy tín kiểu thuyết minh chương trình truyền hình Nhật, giữ chân tốt ở video `>61s` (TikTok Creator Rewards). |
| **Bộ 4 Hashtag cố định** | `#雑学 #旅行 #海外 #豆知識` *(+ 1–2 tag chủ đề bài như `#飛行機`, `#豪華客船`, `#ホテル`, `#空港`)* | Cấm `#shorts` và cấm biến tên con dấu khung hình (`#旅と乗り物の裏知識`, `#現地データ`) thành hashtag rác 0 lượt tìm kiếm. |

---

## 2. Kiến trúc 3 Trụ cột & Tường lửa Chống Đụng Hàng 12 Kênh Còn Lại

```mermaid
flowchart TD
    CH11["Kênh 11: 旅と乗り物の裏知識 (style: tabi)"]
    P1["Trụ 1 (40%): 旅と乗り物の裏知識<br/>Máy bay thương mại, Sân bay, Siêu du thuyền, Tàu đêm"]
    P2["Trụ 2 (35%): ホテルと空港の謎<br/>Khách sạn kỳ dị, Sân bay/Nhà ga/Cao tốc vượt biển độc lạ"]
    P3["Trụ 3 (25%): 世界の衝撃雑学<br/>Vùng cấm hộ chiếu Nhật, Luật phạt sốc & Nghịch lý du lịch quốc tế"]
    CH11 --> P1
    CH11 --> P2
    CH11 --> P3
```

- **Trụ 1 (`40%` — Con dấu `旅と乗り物の裏知識`)**: Giải mã cơ chế an toàn/hậu trường máy bay thương mại, khoang bí mật của tiếp viên, siêu du thuyền 5.000 khách, tàu hỏa hạng sang *(benchmark thực tế trên YouTube Nhật: `@koku_zatugaku` đạt `9,7M` & `9,1M` view; `@kuruuzudaisuki` đạt `1,7M` view chỉ với 3,3K sub)*.
- **Trụ 2 (`35%` — Con dấu `ホテルと空港の謎`)**: Khách sạn 0 phòng ngủ, đường cao tốc biến mất giữa biển, nhà ga/sân bay có thiết kế phi lý *(benchmark thực tế: `@MKITJP` đạt `445K` view sau 2 ngày và `946K` view với Aqua-Line)*.
- **Trụ 3 (`25%` — Con dấu `世界の衝撃雑学`)**: Những nơi hộ chiếu quyền lực số 1 của Nhật cũng không cứu được bạn, luật phạt triệu yên với hành vi đời thường của du khách Nhật ở nước ngoài *(benchmark thực tế: `@naruhodo_chiri` đạt `1,4M – 7,7M` view)*.

> [!WARNING]
> **5 Vùng Cấm Tuyệt Đối (0% chồng lấn với 12 kênh còn lại & tránh sập view)**:
> 1. **0% Ô tô cá nhân / Bằng lái xe / Tiền xăng điện** → thuộc độc quyền **Kênh 7 (`okane`)**.
> 2. **0% Giải đố ranh giới tỉnh thành nội địa Nhật trên bản đồ vệ tinh** → thuộc độc quyền **Kênh 14 (`chiri`)**.
> 3. **0% Review suối nước nóng / cảnh đẹp nội địa kiểu brochure du lịch (`日本の絶景`, `おすすめ温泉`)** → mảng faceless bị vlogger quay thật đè bẹp (`<6.4K` view).
> 4. **0% Re-up clip TikToker Tây nói chuyện (`海外の反応` talking-head)** → tránh dính gậy `Reused Content` khi bật kiếm tiền `>61s`.
> 5. **0% Nhạc piano Satie u buồn (`satie-gymnopedie`, `satie-gnossienne`)** → đã chặn cứng bằng code trong ``tabi_problems``.

---

## 3. Giải phẫu Khung hình `tabi` & Video Mẫu Đã Kết Xuất (`70,5s`)

- **File video `.mp4` mẫu hoàn chỉnh**: ``dist/2026-12-16-thu-tabi-hikouki-mado-ana.mp4`` *(bản sao trong thư mục Artifact: ``kenh11_tabi_sample.mp4``)*
- **Kịch bản & Caption mẫu**: ``docs/examples/2026-12-16-thu-tabi-hikouki-mado-ana.json`` · ``docs/examples/2026-12-16-thu-tabi-hikouki-mado-ana.txt``
- **Thông số kỹ thuật đo thực tế trên file xuất**:
  - Thời lượng: **`70,50s`** (`1080×1920 @ 30fps`, bitrate `3,0 Mbps`).
  - Âm lượng trung bình (`volumedetect`): **`-9,4 dB`** (`max_volume: 0.0 dB`, khớp chuẩn `-9,3 dB` toàn hệ thống).
  - Nhịp cắt hình: **`17` cảnh cắt** (~`4,1s/cảnh`), gồm **`8` đoạn video `.mp4` chuyển động thật (`47,1%`)** + **`9` ảnh 4K Wikimedia Commons**, mở màn `0.00s` bằng 100% video quay từ cửa sổ khoang hành khách.

---

## 4. Công thức Kịch bản Chống Rơi View (`62–72s`) & 15 Đề tài Mở màn Cắn View

### Công thức 4 nhịp bắt buộc cho Kênh 11
1. **`0.0s – 4.5s` (Hook Nghịch lý + Video `.mp4` thật)**: Nêu thẳng con số/chi tiết kỳ lạ ngay câu đầu (`"quote": true`, `<= 46` chữ), tuyệt đối cấm lời chào hay câu hỏi mồi `ご存知ですか`.
2. **`4.5s – 28s` (Giải mã cơ chế vật lý / hậu trường + Khoanh đỏ `scenes[*].tabi`)**: Đưa ảnh/video cận cảnh thật kèm thẻ `【現地データ】` ghi thông số thực tế dưới đáy.
3. **`28s – 55s` (Cú bẻ lái tầng 2 — `中盤の驚き`)**: Chèn một bí mật liên hoàn hoặc thảm kịch/luật lệ lịch sử có thật để chặn đứng điểm rơi view giữa bài *(ví dụ từ lỗ 1mm → thảm kịch cửa sổ vuông Comet 1954 → quy tắc 90 giây mở tấm che cửa sổ)*. Với bài dạng danh sách `…選`, bắt buộc đếm ngược `第4位/第3位 → 第1位`.
4. **`55s – 70s` (Điểm chạm thực tế cho chuyến đi tiếp theo)**: Khép lại bằng một chi tiết khán giả có thể tự mắt kiểm chứng ngay lần tới bước lên máy bay, tàu cao tốc, khách sạn hoặc sân bay.

### 15 Đề tài Mở màn Sẵn Tư liệu 4K Commons (Chia đều 3 Trụ cột)

| # | Trụ cột | Con dấu (`kicker`) | Đề tài & Câu Hook `0.0s` gợi ý | Nguồn Video/Ảnh 4K Commons |
| --- | --- | --- | --- | --- |
| 1 | Trụ 1 | `旅と乗り物の裏知識` | *(Đã dựng mẫu)* Vì sao cửa sổ máy bay có lỗ nhỏ 1mm + vì sao cửa sổ tròn + mở rèm khi hạ cánh | `Airplane takeoff from cabin`, `Ice crystals cabin window`, `Comet panel` |
| 2 | Trụ 1 | `旅と乗り物の裏知識` | Căn phòng ngủ bí mật không có trên sơ đồ ghế của tiếp viên & phi công trên chuyến bay 14 tiếng (`クルーレスト`) | `Boeing 777/787 crew rest compartment` (rất nhiều ảnh thật rõ nét trên Commons!) |
| 3 | Trụ 1 | `旅と乗り物の裏知識` | Vì sao lốp máy bay nặng 400 tấn chạm đất ở 270km/h bốc khói trắng mà không nổ? (Bơm khí Nitơ + van chì tự xì) | Video `.mp4` `Airplane landing smoke touchdown` + bánh đáp Boeing 747/777 |
| 4 | Trụ 1 | `旅と乗り物の裏知識` | Siêu du thuyền 6.000 khách lấy đâu ra hàng triệu lít nước ngọt mỗi ngày và... phòng xác/phòng giam bí mật dưới đáy tàu | Video `.mp4` `Oasis of the Seas` / `Cruise ship` + buồng máy khử mặn |
| 5 | Trụ 1 | `旅と乗り物の裏知識` | Vì sao ghế máy bay hầu hết đều màu xanh dương và đồ ăn trên độ cao 10.000m luôn phải nêm đậm gấp 1,3 lần? | Nội thất khoang hành khách ANA/JAL/Lufthansa + khay suất ăn hàng không |
| 6 | Trụ 2 | `ホテルと空港の謎` | Vì sao đường cao tốc Tokyo Bay Aqua-Line đang chạy lại "biến mất" thẳng xuống giữa biển? (`海ほたる` + giếng thông gió `風の塔`) | `wiki:東京湾アクアライン`, `wiki:海ほたるパーキングエリア`, `wiki:風の塔` |
| 7 | Trụ 2 | `ホテルと空港の謎` | Vì sao Sân bay Kansai (`関西国際空港`) xây trên biển suốt 30 năm lún hơn 11m mà chưa từng ngập đường băng chính? (900 cột kích thủy lực dưới móng) | `wiki:関西国際空港` + ảnh hệ thống kích nâng cột nhà ga |
| 8 | Trụ 2 | `ホテルと空港の謎` | Khách sạn "0 phòng tường gạch" giữa núi Thụy Sĩ (`Null Stern Hotel`) giá 50.000 yên/đêm vẫn cháy phòng hàng năm | Ảnh dãy Alps Thụy Sĩ + mô hình khách sạn không tường & dịch vụ quản gia |
| 9 | Trụ 2 | `ホテルと空港の謎` | Vì sao giường khách sạn cao cấp luôn trải tấm vải hẹp ngang chân giường (`ベッドスロー`) và đặt 4 chiếc gối cho 1 người? | Ảnh phòng suite khách sạn 5 sao (`Hotel bed runner`) + video buồng phòng |
| 10 | Trụ 2 | `ホテルと空港の謎` | Sân bay nguy hiểm nhất hành tinh nơi máy bay sượt ngay sát đầu du khách trên bãi biển (`プリンセス・ジュリアナ国際空港`) | **Rất nhiều video `.mp4` 1080p thật** trên Commons (`Maho Beach landing video`)! |
| 11 | Trụ 3 | `世界の衝撃雑学` | Đếm ngược 4 hành vi bình thường ở Nhật nhưng bị phạt tiền/bắt giam ngay khi đi du lịch nước ngoài (`第4位 → 第1位`: mang kẹo cao su vào Singapore, cho chim bồ câu ăn ở Venice, chụp ảnh sân bay quân sự, v.v.) | Video `.mp4` Singapore Marina Bay, Quảng trường San Marco Venice, v.v. |
| 12 | Trụ 3 | `世界の衝撃雑学` | Hòn đảo cấm tuyệt đối người ngoài đặt chân tới dù có hộ chiếu Nhật (`北センチネル島`) — chuyện gì xảy ra khi trực thăng bay qua? | Ảnh vệ tinh NASA/Sentinel-2 đảo Bắc Sentinel & quần đảo Andaman |
| 13 | Trụ 3 | `世界の衝撃雑学` | Thị trấn Bắc Cực "cấm được chết" và bắt buộc mang súng khi ra khỏi khách sạn (`スヴァールバル諸島・ロングイェールビーン`) | **Rất nhiều ảnh & video 4K Commons** về Longyearbyen, biển báo gấu Bắc Cực, hầm hạt giống toàn cầu |
| 14 | Trụ 3 | `世界の衝撃雑学` | Quốc gia không có lấy 1 sân bay, 1 đồng tiền riêng hay quân đội nhưng giàu bậc nhất châu Âu (`リヒテンシュタイン` / `モナコ` / `バチカン`) | Video `.mp4` & ảnh 4K Vaduz, Monaco, Vatican trên Commons |
| 15 | Trụ 3 | `世界の衝撃雑学` | Hộ chiếu Nhật mạnh số 1 thế giới nhưng vẫn có 4 nơi cực kỳ khó hoặc không thể tự do nhập cảnh (`第4位 → 第1位`: Turkmenistan, Bhutan phí du lịch mỗi ngày, Nauru, v.v.) | Ảnh 4K Hố lửa Darvaza (`Door to Hell`), Tu viện Paro Taktsang Bhutan |
