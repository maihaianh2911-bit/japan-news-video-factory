# Hồ Sơ Bàn Giao Tiến Độ 14 Kênh Khi Đổi Máy Mới (Cập Nhật `26/12/2026`)

> **Dành cho Antigravity Agent trên máy tính mới**: Chỉ cần đọc file này + [`CLAUDE.md`](../CLAUDE.md) + [`AGENTS.md`](../AGENTS.md) là nắm trọn 100% những gì chủ kênh và Agent trên máy cũ vừa hoàn thành tới ngày **26/12/2026**.

---

## 1. Tóm Tắt Toàn Bộ Công Việc Đã Hoàn Tất & Khóa Trên GitHub (`25–26/12/2026`)

1. **Quét thực chiến TikTok Nhật & Đại tu toàn bộ `14/14` kênh lên chuẩn Viral `>= 1 phút` (`305K – 9.7M` views)**:
   - Đã đăng nhập quét trực tiếp các video tiếng Nhật `>= 1 phút` viral trên TikTok, bóc tách nguyên văn kịch bản, cấu trúc Hook `0.0s`, nhịp cắt hình, Safe-Zone và cách kết bài cho từng kênh một (`K01` → `K14`).
   - Đã viết và khóa cứng **14 bộ hồ sơ đặc tả riêng biệt** tại `docs/KENH-01-*.md` đến `docs/KENH-14-*.md`.
   - Mỗi kênh đã có sẵn **Ngân hàng 30 chủ đề cover triệu view bất hủ (`0%` thời sự mau nguội, `0%` trùng lặp với `DA-LAM.md`)** = tổng cộng **420 chủ đề sẵn sàng sản xuất**.

2. **Nâng cấp toàn bộ Code Engine, BGM CC0 & Khóa Safe-Zone TikTok (`1080×1920 @ 30fps`)**:
   - Đã khóa cứng trục Safe-Zone (`y >= 180`, `y < 1480`, `x < 920` với `SAFE_CX = 486`) trên toàn bộ các bộ dựng: `magazine` (K01 nhấn đỏ `#c8102e`), `kagaku` v3.0 (K02 Telemetry/Spectrum HUD), `jintai` v3.0 (K03), `yasei` v3.0 (K04 Kansai), `ura` v2.5 (K05 KUROMEN), `showa_cinema` v3.0 (K06 Kodachrome), `okane` v3.0 (K07 chồng chữ 4 tầng + khoanh đỏ), `edo` v3.0 (K08), `shoku` v3.0 (K09), `jinja` v3.0 (K10), `tabi` v3.0 (K11), `kotoba` v3.0 (K12 Gothic `64px` + `aivis:まお/おちつき`), `otona` v3.0 (K13 Editorial Washi 3 tầng), `chiri` v3.0 (K14 GSI Map + `cross_section` 3D).
   - Đã tạo và commit sẵn nhạc nền CC0 mới (`stories/media/music/kotoba-modern-rhodes.mp3`, `chiri-pulse-discovery.mp3` bằng `tools/gen_psych_bgm.py`).
   - Tuân thủ tuyệt đối nguyên tắc **`0đ` chi phí phát sinh (100% tự làm bằng Python/Skia/FFmpeg/ONNX + AI image-generator có sẵn, không dùng Blender/API trả phí)**, **cấm thanh progress bar chia đoạn**, **cấm tiếng nổ trầm `BOOM/PING/HIT`**.

3. **Khóa cứng Bộ Kiểm Duyệt Kịch Bản Bản Xứ `9.8/10` (`script_craft_problems` trong `news/custom.py` — `128/128` unit tests PASS)**:
   - Không ép Hook cố định 1 kiểu, không ép chung 1 khuôn mẫu hay 1 kiểu kết bài cho các nội dung khác nhau.
   - Chặn tự động câu lặp ý (`Semantic Repetition Detector`), câu mồi rỗng (`特に第1位は… / 最後まで見て / コメントで教えて` trong lời đọc), câu cảm thán sáo rỗng & lạm dụng `"実は"` (`<= 2`), `"なんと"` (`<= 1`).
   - Chặn cứng văn tổng kết "tập làm văn" (`SCRIPT_TEXTBOOK_SUMMARY_BANNED`: `安全思想が詰まって`, `体への負担は確実に`...) và bắt buộc **nhịp câu ngắn–dài bản xứ (`短文パンチの緩急`: `>= 2` câu ngắn `<= 30` chữ, trung bình toàn bài `<= 39.5` chữ/câu)**.
   - Khóa chặt vùng thời lượng vàng Full-Watch **`61s – 76s` (`490 – 650` chữ, `620 – 820` mora)**.

4. **Đã viết sẵn & kiểm duyệt `14/14 PASS` bộ 14 Kịch Bản + Caption Đầu Tiên (`K01` → `K14`)**:
   - Toàn bộ 14 file JSON kịch bản (`"stage": "script"`) + `caption.txt` mới tinh (`62.2s – 73.5s`) đã được lưu đầy đủ trên GitHub tại:
     👉 [`docs/14-KICH-BAN-CHUAN-VIRAL-2026-12-28.md`](14-KICH-BAN-CHUAN-VIRAL-2026-12-28.md)

---

## 2. Việc Tiếp Theo Cần Làm Ngay Trên Máy Mới (Chưa Dựng Video Của Bộ Mới)

Tính đến thời điểm bàn giao này (`26/12/2026`), phần **nghiên cứu, đại tu code, khóa luật kịch bản/hình ảnh/edit và viết sẵn 14 kịch bản chuẩn viral đầu tiên** đã hoàn thành **100%**, nhưng **chưa bấm dựng video `.mp4` cho bộ 14 kịch bản mới này** (vì chủ kênh tắt máy/đổi máy).

Khi chủ kênh mở máy mới và yêu cầu bắt đầu sản xuất video:
1. Chạy `python tools/setup_local.py --check` (nếu máy mới chưa cài đủ `VOICEVOX`, `AivisSpeech`, `FFmpeg`, `ONNX`, `Fonts` thì chạy `python tools/setup_local.py` để tự tải từ GitHub Release `cinema-v3-assets`).
2. Kiểm tra [`DA-LAM.md`](../DA-LAM.md) và `gh issue list --state open` để đối soát trạng thái mới nhất.
3. Lấy trực tiếp kịch bản từ [`docs/14-KICH-BAN-CHUAN-VIRAL-2026-12-28.md`](14-KICH-BAN-CHUAN-VIRAL-2026-12-28.md) (hoặc viết mới từ 420 đề tài trong `docs/KENH-01..14-*.md`), mở phiếu Issue đúng kênh (`tools/video_issue.py`), tạo tranh AI `9:16` đúng tỷ lệ từng kênh (Nhóm A/B) + tìm/duyệt mắt ảnh tư liệu Nhật chuẩn 100%, rồi dựng video bằng GPU máy mới hoặc đẩy `"stage": "render"` cho GitHub Actions dựng song song trên mây!
4. **Lưu ý**: Không dùng lại gói `batches-2-5-workspace.zip` cũ từ ngày `20/12/2026` vì gói đó viết theo luật cũ trước đợt đại tu viral `26/12/2026`.
