# 🗼 PHƯƠNG ÁN `TOKYO STUDIO v6.0` — HỆ THỐNG GIẢ LẬP KHÁN GIẢ NHẬT ĐA TÁC TỬ & KIỂM ĐỊNH ĐA PHƯƠNG THỨC (9 KÊNH CONTENT)

> [!IMPORTANT]
> **Mục tiêu cốt lõi:** Xóa sổ vĩnh viễn cảnh *"AI tự viết, tự khen ổn, đăng lên TikTok Nhật vẫn xịt 100 view"*. Thay vì để chủ kênh người Việt phải tự đoán gu Nhật, mọi video thuộc **9 Kênh Content (`7 Short 9:16` + `2 Long 16:9`)** đều phải đi qua **Hội Đồng 8 Nhân Vật Khán Giả Nhật Bản Cụ Thể + Đạo Diễn `黒田誠` (Nguyên Biên Tập Viên NHK)** chạy **song song, cô lập hoàn toàn, xem trực tiếp `video.mp4` thật (khung hình + âm thanh thật)**, kết hợp **Bộ Đo Tín Hiệu Toán Học** và **Bộ Nhớ Tự Hiệu Chuẩn Từ Số Liệu Thật TikTok Studio (`CALIBRATION-MEMORY.json`)**.

---

## 1. Kiến Trúc 6 Đột Phá + 4 Nâng Cấp Chủ Động (`Tokyo Studio v6.0`)

### A. 6 Đột Phá Cốt Lõi
1. **Hội Đồng 8 Khán Giả Nhật Cụ Thể + Đạo Diễn `黒田誠` (`tools/jp_panel_kit.py`)**:
   - Mỗi nhân vật có **tuổi, giới tính, tỉnh/thành, nghề nghiệp, hoàn cảnh xem TikTok (tàu điện không tiếng / phòng ngủ tối 30% độ sáng / trực đêm bệnh viện / giờ nghỉ trưa lướt 0.8 giây)** và **nút bấm quẹt bỏ (Swipe Triggers)** hoàn toàn riêng biệt:
     | ID | Nhân vật Nhật giả lập | Hồ sơ & Hoàn cảnh xem TikTok thật | Kênh phụ trách |
     | :--- | :--- | :--- | :--- |
     | `sato_kenichi` | **佐藤健一** (`52M`, Saitama) | Trưởng phòng nhà máy; xem trên tàu Saikyo (2s đầu không tiếng/tai nghe nhỏ); cực ghét nói suông không số Yên & giọng dịch AI | `K01, K05, K08, K06` |
     | `takahashi_misaki` | **高橋美咲** (`38F`, Kawasaki) | Mẹ 2 con đi làm; xem 23:30 phòng ngủ tối `30%` độ sáng; dị ứng chữ mờ/tối/chồng chữ & kiểu dạy đời self-help | `K05, K12, K13` |
     | `nakamura_shota` | **中村翔太** (`26M`, Osaka) | Kỹ sư IT; phản xạ quẹt `0.8s`; xem `@nekosukizugi` & `@yofukashi_misuteri` hàng ngày; phát hiện ngay đứng hình Frame 0, nhiễu BGM & lỗi copy-paste caption | `K10, K11, K14, K06` |
     | `watanabe_kazuko` | **渡辺和子** (`63F`, Nagoya) | Làm bán thời gian, có 2 cháu; dùng iPhone chữ to; không đọc nổi chữ trắng nền trắng / chữ `50px` nhạt; thích sự ấm áp & kính trọng lịch sử | `K01, K12, K13, K08` |
     | `suzuki_hina` | **鈴木陽菜** (`23F`, Setagaya Tokyo) | Planner công ty quảng cáo; soi thẩm mỹ & layout trong `0.5s`; bóc trần ngay đồ họa rẻ tiền, màu đục, mùi AI hàng loạt | `K10, K12, K13` |
     | `yamamoto_koji` | **山本浩二** (`47M`, Fukuoka) | Chủ doanh nghiệp nhỏ, mê sử & địa lý; góc nhìn Kyushu (phát hiện thiên lệch Tokyo); thích dữ kiện chuẩn & sa bàn 3D có nhãn số rõ ràng | `K01, K05, K11, K14, K08, K06` |
     | `kobayashi_naomi` | **小林直美** (`56F`, Yokohama) | Y tá sau ca trực đêm; cực nhạy với tiếng ù/rè BGM gây mệt tai & hình ảnh âm u nặng nề; thích câu chốt chạm tâm lý đáng lưu (`保存`) | `K10, K12, K13` |
     | `tanaka_daisuke` | **田中大輔** (`34M`, Funabashi Chiba) | Nhân viên kinh doanh; xem trên tàu Sobu; mê so sánh tỉnh thành, cấm địa & bẫy thuế công sở; hay bình luận cà khịa (`ツッコミ`) | `K05, K10, K11, K14` |
     | `director_kuroda` | **黒田誠** (`44M`, Tokyo) | **Nguyên Đạo diễn biên tập NHK / Producer TikTok dọc** — soi đa phương thức `video.mp4` thật (âm thanh, nguy cơ cờ `背景のノイズを減らす`, độ đọc 35% di động, Frame 0, nhịp cắt, caption) | **Toàn bộ 9 kênh** |

2. **5 Đạo Luật Chống AI "Nịnh Chủ" (`Anti-Yes-Man Laws`)**:
   - **Cô lập ngữ cảnh 100% (`Zero-Shared-Context`)**: Mỗi giám khảo chạy trên một phiên tác tử độc lập hoàn toàn (`run_workflow`), không biết người viết là ai, không nhìn thấy điểm của giám khảo khác, không biết view/số hiệu kênh.
   - **Mặc định là QUẸT BỎ (`Default = SWIPE / REJECT`)**: Ngón tay cái luôn trực quẹt lên trong 2 giây đầu; video phải *tự giành lấy* từng giây xem tiếp.
   - **Mỏ neo `9.0 điểm` = Video Viral Nhật Thật (`55` video đối chiếu)**: Video trung bình chỉ đạt `4.0–5.9`; xem tạm ổn `6.0–7.4`; chỉ video thực sự dừng ngón tay & đáng lưu/bình luận mới đạt `>= 7.8`.
   - **Bắt buộc chỉ rõ `>= 2–3` lỗi cụ thể** (giây thứ mấy, câu tiếng Nhật nào, vùng màn hình nào, mùi AI `翻訳調` bao nhiêu điểm `/10`).
   - **Mô phỏng hành vi thật từng giây (`swipe_second`, `would_like/save/share/comment`, `predicted_jp_comment`)**.

3. **Thẩm Định Đa Phương Thức Thật (`True Multimodal Video+Audio Judge`)**:
   - Giám khảo KHÔNG chấm qua text JSON suông mà **mở trực tiếp `video.mp4` bằng mắt + tai** (`0–10s @ 2 FPS + audio` và phần thân `10–80s + audio`) kèm `cover.jpg` để nghe tận tai tiếng nhiễu BGM/lỗi đọc Kanji và thấy tận mắt lỗi chồng chữ, đứng hình, chữ mờ hay tối khung!

4. **Giải Đấu 3 Biên Kịch (`3-Writer Script Tournament` — `build_script_tournament_prompts`)**:
   - Trước khi dựng bất kỳ tập nào cho 9 kênh, 3 biên kịch độc lập viết 3 góc mở hoàn toàn khác nhau (**Góc A: Nghịch lý/Số liệu sốc**, **Góc B: Kịch tính con người/Hội thoại đời thực**, **Góc C: So sánh trực quan/Đáng lưu `保存`**) → ẩn danh thành `SCRIPT 1/2/3` để Hội đồng người Nhật chấm mù chọn nhà vô địch!

5. **Kiểm Định Mù Hồi Cứu Trên Số Liệu Thật (`100% Blind Backtest Calibration`)**:
   - Trước khi tin tưởng giao quyền duyệt cho máy, toàn bộ 7 video sống thật của Đợt 0 (`#434–#440`) được trộn thứ tự ẩn danh (`CAND_A..CAND_G`), giấu sạch view/retention/lỗi cũ, rồi đưa máy chấm mù từ đầu → đối chiếu độ tương quan **Spearman `ρ`** và **tỷ lệ bắt trúng lỗi thật (`Flaw Recall %`)** với ảnh chụp TikTok Studio thật!

6. **Bộ Nhớ Tự Tiến Hóa (`docs/CALIBRATION-MEMORY.json`)**:
   - Sau mỗi đợt đăng 48h, chỉ cần cập nhật số liệu TikTok Studio thật → `jp_panel_kit.py` tự tính sai số từng nhân vật (`mean_error_vs_truth`), tự động siết chặt hệ số bù (`score_bias_offset`) nếu nhân vật nào chấm quá rộng tay, và ghi nhận luật thực chứng mới vào trí nhớ vĩnh viễn.

### B. 4 Nâng Cấp Chủ Động Đã Bổ Sung Sẵn
1. **Bộ Đo Tín Hiệu Toán Học `Scroll-Stop & SNR Meter` (`analyze_video_objective`)**: Giải mã trực tiếp sóng âm PCM `16kHz` từ `video.mp4` để đo **Speech-to-Bed SNR (dB)**, **tỷ lệ rít cao tần `3.5–8kHz`**, **LUFS / True Peak / LRA**, **chuyển động pixel Frame 0 (`t=0.04s→0.60s`)**, **tỷ lệ khoảng trắng/vùng tối trên bìa thu nhỏ `35%`** và **kiểm tra lỗi caption tự động** — chặn các lỗi chí mạng bằng toán học cứng trước cả khi tốn token gọi Hội đồng.
2. **Đường Cong Giữ Chân Giả Lập (`Simulated Survival Curve`)**: Tổng hợp giây quẹt bỏ của hội đồng thành biểu đồ `100% @ 0s → @2s → @3s → @10s → @30s`, khớp trực tiếp hình dạng đồ thị `継続率` trong TikTok Studio.
3. **Bộ Đo "Mùi Dịch AI (`ai_smell_score`)" & Dự Báo Bình Luận Bản Xứ (`predicted_jp_comment`)**: Phạt nặng văn phong `翻訳調 / ChatGPT臭` và bắt buộc mỗi kênh phải kích được bình luận tự nhiên kiểu Nhật để phá "nhà tù 200 view".
4. **Bảng Duyệt Thị Giác 60 Giây Cho Chủ Kênh Người Việt (`tools/side_by_side_qc.py`)**: Xuất 1 ảnh PNG tổng hợp cả 7–9 kênh cùng lúc ở tỷ lệ màn hình điện thoại thật `35%` (có vẽ sẵn cột icon phải + vùng chữ đáy TikTok), kèm đèn giao thông kỹ thuật & điểm Hội đồng Nhật để chủ kênh nhìn lướt 60 giây là quyết được ngay mà không cần biết tiếng Nhật.

---

## 2. Quy Trình 6 Cổng Song Song Cho Toàn Bộ 9 Kênh (Mỗi Đợt Sản Xuất)

| Cổng | Tên Cổng | Cơ Chế Thực Thi | Ngưỡng Đậu (`PASS`) |
| :---: | :--- | :--- | :--- |
| **Gate 1** | **Radar Đề Tài & Bình Luận Thật** | Quét `DA-LAM.md` (0% trùng) + đối chiếu chủ đề & comment viral thật trên TikTok Nhật | Đề tài mới 100%, có nút tranh luận/lưu rõ ràng |
| **Gate 2** | **Giải Đấu 3 Biên Kịch + Hội Đồng Nhật Mù** | 3 biên kịch viết song song × Hội đồng 3–4 người Nhật chấm mù (`run_workflow`) | `Median >= 7.8` (Short) / `>= 8.0` (Long), `AI Smell <= 3.5`, `>= 75%` xem qua 3s |
| **Gate 3** | **Khóa Nguồn Ảnh / Đồng Nhất Nhân Vật AI** | Kiểm định `find` + đồng nhất khuôn mặt/màu phim trước khi render | 0 ảnh lệch bối cảnh, 0 chữ lạ trên ảnh AI |
| **Gate 4** | **Render Full Cloud + Cổng Toán Học `Preflight`** | Chạy `news-video.yml` (`Cinema v5.1`) + `tiktok_preflight.py` + `jp_panel_kit.py measure` | `-17..-12 LUFS`, `TP <= -0.5`, `SNR >= 14dB`, `Frame-0 Δ >= 0.85` |
| **Gate 5** | **Hội Đồng Đa Phương Thức Xem `video.mp4` + Bảng Duyệt 60s** | Chạy `tools/tokyo_studio_workflow.py` xem/nghe MP4 thật + xuất PNG `side_by_side_qc.py` | **0 cờ đỏ**, `Director >= 7.5`, Chủ kênh gật đầu bảng PNG trong 60s |
| **Gate 6** | **Vòng Lặp Tự Hiệu Chuẩn 48h TikTok Studio** | Chủ kênh gửi ảnh chụp 48h → chạy `jp_panel_kit.py score-backtest --update-memory` | Cập nhật `CALIBRATION-MEMORY.json` & `SCORECARD-9-KENH.md` |

---

## 3. Cây Quyết Định Sau 48 Giờ Đăng (`TikTok Studio Decision Tree`)

- **Nhánh XANH (Scale ngay):** `Views >= 1,500`, `Avg Watch >= 20s` (Short) / `>= 120s` (Long), `3s Hold >= 50%`, `0` cờ Quality Advisor → Khóa làm mẫu chuẩn mới cho kênh & nhân bản chuỗi chủ đề tương tự.
- **Nhánh VÀNG (Tối ưu móc nối):** `3s Hold >= 45%` nhưng `Avg Watch < 15s` hoặc `0 comments` → Hook hình/tiêu đề đã thắng, chỉ cần siết nhịp thân bài + chèn câu mồi tranh luận mạnh hơn ở 15s cuối và caption.
- **Nhánh ĐỎ (Mổ xẻ ngay trước tập tiếp theo):** `3s Hold < 30%` hoặc dính bất kỳ cờ Quality Advisor nào → Đưa ngay vào `CALIBRATION-MEMORY.json`, kiểm tra xem lỗi lọt qua khâu toán học hay khâu nhân vật giả lập để vá cứng ngay lập tức.

---

## 4. Lệnh Vận Hành Nhanh (`CLI`)

```bash
# 1. Đo tín hiệu toán học (LUFS, Speech-to-Bed SNR, Frame-0 Motion, Cover 35%) cho 1 gói video:
python tools/jp_panel_kit.py measure --dir <packet_dir>

# 2. Đóng gói job chấm mù không rò rỉ dữ liệu cho run_workflow:
python tools/jp_panel_kit.py prepare-blind-jobs --packets-dir <dir> --out blind_jobs.json --use-calibration-notes

# 3. Chạy Hội đồng Nhật Đa Phương Thức song song qua tool run_workflow với tools/tokyo_studio_workflow.py

# 4. Chấm hiệu chuẩn với số liệu TikTok Studio thật & ghi vào bộ nhớ:
python tools/jp_panel_kit.py score-backtest --verdicts verdicts.json --truth truth.json --out report.json --update-memory

# 5. Xuất Bảng Duyệt Thị Giác 60 Giây (PNG) cho Chủ Kênh:
python tools/side_by_side_qc.py --packets-dir <dir> --report report.json --out qc_board.png
```
