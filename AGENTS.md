# Antigravity Workspace Rules — Japan News Video Factory (14/14 Channels)

1. **Nguồn quy chuẩn duy nhất**: Đọc [`CLAUDE.md`](CLAUDE.md) trước khi lên đề tài, viết kịch bản, chọn ảnh/clip hay sửa code dựng. Không đọc `docs/HISTORY.md` trừ khi tra cứu bài cũ trước 16/12/2026.
2. **Chống trùng đề tài tuyệt đối**: Tra [`DA-LAM.md`](DA-LAM.md) trước khi mở phiếu mới; khi chuyển kịch bản sang `"stage": "render"`, bắt buộc ghi dòng bài mới vào đúng bảng kênh tương ứng trong `DA-LAM.md`.
3. **Quy trình chuẩn cho mọi video mới**:
   - Mở phiếu đúng kênh: `python tools/video_issue.py <1..14> "<Tiêu đề tiếng Nhật>" "<Tóm tắt tiếng Việt>"` và ghi số phiếu vào `"issue"` trong `stories/<slug>.json`.
   - Nếu bài có tư liệu local `file:stories/media/...` (như tranh Kênh 5 `ura` hoặc Kênh 12 `2ch`) mà **chưa commit đủ file ảnh/clip**, bắt buộc giữ `"stage": "script"` (không đặt `"stage": "find"` hay `"render"` khi thiếu file trong `stories/media/`).
   - Trước mỗi lần `git push`: chạy `python -m news.custom stories/<slug>.json` và `python tools/video_issue.py --story stories/<slug>.json` (kèm `python tools/readings.py stories/<slug>.json` khi đo thời lượng `VOICEVOX`).
4. **An toàn kho & nhánh**: Không tạo nhánh nháp chứa file `.mp4` nặng trên remote; sau khi giao/tải xong video (`jnews-done`), đóng (`Close`) phiếu Issue để luồng `renders-cleanup.yml` tự động giải phóng dung lượng nhánh `renders`.
5. **Luật sắt về Hình ảnh & Tranh AI `9:16` (`21/12/2026`)**:
   - **Giữ nguyên & bắt buộc dùng Tranh AI `9:16` tự nhiên (`v3.2-deplastic`)** cho toàn bộ cảnh nhân vật/tâm lý/vợ chồng/gia đình/manga (`K12 kotoba >= 80%`, `K13 otona >= 75%`, `K05 ura = 100%` `file:`) và cho **mọi cảnh trên bất kỳ kênh nào mà Wikimedia không có ảnh/video Nhật Bản khớp 100%**. Tuyệt đối không xóa tranh AI để thay bằng ảnh Wikimedia rác, ảnh Âu/Mỹ/Phi, ảnh sai đền chùa (`伏見稲荷` cho `伊勢神宮`), sai thuốc hay dính watermark (`www.*`).
   - **Cấm gài `"trial": true`** trên kịch bản sản xuất để lách `news/custom.py`, và **bắt buộc soi bằng mắt** `review-*.jpg` (`tools/review_picks.py`) + `stills/sheet.jpg` trước khi render/publish.
