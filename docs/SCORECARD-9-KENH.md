# 📊 BẢNG ĐIỂM SỐ LIỆU THỰC CHIẾN 9 KÊNH (`SCORECARD-9-KENH` — `Tokyo Studio v6.0`)

> **Nguồn sự thật duy nhất** theo dõi năng lực từng kênh trong **9 Kênh Content Tự Xây (`7 Short 9:16` + `2 Long 16:9`)** qua từng đợt đăng, song song với độ chính xác dự báo của **Máy Giả Lập Khán Giả Nhật (`Tokyo Studio v6.0`)**.

---

## 1. Đợt 0 — Baseline Trước Nâng Cấp (`30/12/2026` · `Cinema v5.0` · 7 Kênh Short `#434–#440`)

| Hạng Thật | Kênh | Issue | Views (5h) | Avg Watch | Full Watch | Giữ `0:02–0:03` | ❤️ / 🔖 / ↗ / 💬 | Cờ TikTok Studio | Nguyên Nhân Gốc Đã Vá Trong `Cinema v5.1` |
| :---: | :---: | :---: | ---: | ---: | ---: | ---: | :---: | :--- | :--- |
| **#1** | **K01** | `#434` | **1,064** | **20.88s** | **18.4%** | **55% (@0:02)** | `11 / 3 / 2 / 0` (+1FL) | 0 cờ | Chuẩn tốt nhất: cận mặt thật + thẻ đỏ + xung đột ngay 0.0s; vẫn cần âm thanh `-14.5 LUFS` & mồi bình luận (`0💬`). |
| **#2** | **K10** | `#436` | 165 | **14.67s** | **11.5%** | 35% (@0:03) | `0 / 0 / 0 / 0` | ⚠️ **`背景のノイズを減らす`** | Giữ chân #2 nhưng **bị bóp view bởi cờ nhiễu BGM** + âm lượng nén `-8.8 LUFS`. Đã hạ BGM `-36.5 LUFS` & Vocal-First Mixer. |
| **#3** | **K11** | `#437` | 325 | 8.84s | 3.6% | 41% (@0:03) | `1 / 0 / 0 / 0` | 0 cờ | Mở đầu ổn nhưng lỗi copy-paste caption `あなたの県では` & thân bài dài giảm nhịp. |
| **#4** | **K14** | `#440` | 126 | 7.89s | 3.2% | Rớt mạnh `@0:01` | `1 / 0 / 0 / 0` | 0 cờ | Đứng hình `1.3s` đầu (`drag.span[0]=0.16`) + `cross_section` tam giác trơn không nhãn số. |
| **#5** | **K12** | `#438` | 71 | 5.30s | 2.2% | 26% (@0:03) | `1 / 0 / 0 / 0` | 0 cờ | Treo ảnh sách tĩnh `~3.8s` + chữ `50px` nhạt mờ có chớp fade + thời lượng phình `79s`. |
| **#6** | **K05** | `#435` | 136 | 3.42s | 1.5% | Rớt mạnh `@0:02` | `2 / 0 / 0 / 0` | 0 cờ | Bìa trắng chữ nhỏ `50px` chìm giữa nền trắng + băng luật chữ trắng trên nền trắng + clip âm `+1.0 dBTP`. |
| **#7** | **K13** | `#439` | 111 | 3.15s | 0.8% | Rớt mạnh `@0:02` | **`5 / 0 / 0 / 0` (4.5% ❤️!)** | 0 cờ | Nội dung chạm tim mạnh nhất (`4.5%` like!), nhưng chết từ giây 2 vì **chồng 3 khối chữ Cảnh 1** + `16/16` khung tối đục. |

---

## 2. Kết Quả Kiểm Định Mù 100% (`Blind Multimodal Backtest` — `Tokyo Studio v6.0`, `31/12/2026`)

> **Thiết lập kiểm chứng:** Trộn ngẫu nhiên 7 file `video.mp4` thật của Đợt 0 vào 7 gói ẩn danh `CAND_A..CAND_G` (giấu sạch tên kênh, số issue, view, retention và toàn bộ audit cũ), cho **28 tác tử người Nhật độc lập** (21 Khán giả Nhật + 7 lượt Đạo diễn `黒田誠`) tự mở xem/nghe `video.mp4` thật rồi đối chiếu mù với ảnh chụp TikTok Studio thật:
> - **Tương quan hạng Spearman (`ρ`) giữa Điểm Mù vs Thời lượng xem thật:** **`+0.8214`** (rất cao!)
> - **Tương quan hạng Spearman (`ρ`) giữa Điểm Mù vs Lượt xem thật / Dự báo Avg Watch:** **`+0.7500`**
> - **Bắt trúng Quán quân (#1):** **ĐÚNG 100%** (`K01` hạng 1 mù vs hạng 1 thật `1,064 views / 20.88s`)
> - **Bắt trúng Đáy bảng (#7 & Bottom-3):** **ĐÚNG 100%** (`K13` hạng 7/7 mù vs hạng 7/7 thật; Bottom-3 mù `K12/K05/K13` khớp `3/3` với Bottom-3 thật!)
> - **Tỷ lệ tự phát hiện lỗi gốc (`Flaw Recall`):** **`8/8 = 100.0%`** · **Sai số TB thời lượng xem (`MAE`):** **`3.88 giây`** · **Tỷ lệ nịnh chủ/đậu giả (`False PASS`):** **`0/7 (0%)`**

| Hạng Thật | Kênh | Mã Mù | Điểm Mù (Hội Đồng / Đạo Diễn) | Hạng Mù | Dự Báo Avg Watch vs **Thật** | Nguy Cơ Nhiễu Mù vs **Cờ Thật** | Lỗi Mới Chưa Từng Biết Máy Tự Bóc Ra Khi Nghe `MP4` Thật |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **#1** | **K01** | `CAND_D` | **`5.23`** (`Dir 6.1`) | **#1** | `16.90s` vs **`20.88s`** | `MEDIUM` / 0 cờ | Bắt trúng TTS đọc nhầm `0:24 島村農水大臣` → **`しまむらの薄い大臣`** & lỗi chính tả **`憲法68条の罷権`** (thiếu chữ `免`)! |
| **#2** | **K10** | `CAND_F` | `4.06` (`Dir 4.4`) | #4 | `6.55s` vs **`14.67s`** | **`HIGH`** / ⚠️ **Cờ nhiễu thật** | Bắt trúng **cờ nhiễu TikTok `HIGH`** (đỉnh sáo `1050Hz` + nền ù `57%`) **VÀ** TTS đọc nhầm `0:05 巨大墓だ` → **`きょだいバカだ` ("thằng ngốc khổng lồ" — lý do 0 like!)**! |
| **#3** | **K11** | `CAND_G` | `4.74` (`Dir 4.6`) | **#3** | `9.14s` vs **`8.84s`** | `HIGH` / 0 cờ | Bắt trúng lỗi copy-paste `あなたの県では`, lỗi `credits.txt`, bôi xanh thừa `Egypt` phút `0:30–0:48` & lỗi đọc `全長は約` → `はやく`! |
| **#4** | **K14** | `CAND_C` | `5.17` (`Dir 5.7`) | #2 | `18.53s` vs **`7.89s`** | `LOW` / 0 cờ | Bắt trúng tam giác `cross_section` không nhãn, rách mép bản đồ phía Bắc `23s`, lỗi đọc `人口は約` → `じんこう はやく` & caption lệch `海なし県`! |
| **#5** | **K12** | `CAND_A` | `3.91` (`Dir 4.6`) | #6 | `6.25s` vs **`5.30s`** | `LOW` / 0 cờ | Bắt trúng sách tĩnh `4.4s`, chữ mờ `45px`, dài `79.2s` **VÀ 4/4 người Nhật đồng thanh chỉ ra giọng `aivis:まお` (~360Hz) quá trẻ con so với bài tâm lý người lớn**! |
| **#6** | **K05** | `CAND_B` | `3.97` (`Dir 3.4`) | #5 | `5.22s` vs **`3.42s`** | `HIGH` / 0 cờ | Bắt trúng bìa `66%` nền trắng, băng chữ trắng trên trắng, BGM drone `145Hz` ồn **VÀ mất sạch phụ đề >25 giây khi hiện banner chương**! |
| **#7** | **K13** | `CAND_E` | **`3.75`** (`Dir 4.0`) | **#7** | `4.54s` vs **`3.15s`** | `MEDIUM` / 0 cờ | Bắt trúng chồng 3 khối chữ Cảnh 1, ảnh tối tĩnh **VÀ lỗi phụ đề `0:36` viết sai `無駄だ` ("vô ích") thành `無職だ` ("thất nghiệp")**! |

---

## 3. Đợt 1 — Lô Kiểm Chứng Đồng Loạt 9 Kênh (`2027-01-01` · `Cinema v5.1` + `Tokyo Studio v6.0`)

| Kênh | Định Dạng | Đề Tài Dự Kiến (Chờ Lệnh Chạy Sau Hiệu Chuẩn) | Điểm Hội Đồng Nhật | Cờ Preflight | Views 48h | Avg Watch | Full Watch | 3s Hold | Kết Luận |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **K01** | Short 9:16 | *(Chưa khởi tạo — chờ chốt hiệu chuẩn v6.0)* | — | — | — | — | — | — | Chờ |
| **K05** | Short 9:16 | *(Chưa khởi tạo — chờ chốt hiệu chuẩn v6.0)* | — | — | — | — | — | — | Chờ |
| **K10** | Short 9:16 | *(Chưa khởi tạo — chờ chốt hiệu chuẩn v6.0)* | — | — | — | — | — | — | Chờ |
| **K11** | Short 9:16 | *(Chưa khởi tạo — chờ chốt hiệu chuẩn v6.0)* | — | — | — | — | — | — | Chờ |
| **K12** | Short 9:16 | *(Chưa khởi tạo — chờ chốt hiệu chuẩn v6.0)* | — | — | — | — | — | — | Chờ |
| **K13** | Short 9:16 | *(Chưa khởi tạo — chờ chốt hiệu chuẩn v6.0)* | — | — | — | — | — | — | Chờ |
| **K14** | Short 9:16 | *(Chưa khởi tạo — chờ chốt hiệu chuẩn v6.0)* | — | — | — | — | — | — | Chờ |
| **K08** | Long 16:9 (`8m`) | *(Chưa khởi tạo — chờ chốt hiệu chuẩn v6.0)* | — | — | — | — | — | — | Chờ |
| **K06** | Long 16:9 (`8m`) | *(Chưa khởi tạo — chờ chốt hiệu chuẩn v6.0)* | — | — | — | — | — | — | Chờ |
