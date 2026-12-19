# Antigravity Workspace Rules — Japan News Video Factory (14/14 Channels)

1. **Nguồn quy chuẩn duy nhất**: Đọc [`CLAUDE.md`](CLAUDE.md) trước khi lên đề tài, viết kịch bản, chọn ảnh/clip hay sửa code dựng. Không đọc `docs/HISTORY.md` trừ khi tra cứu bài cũ trước 16/12/2026.
2. **Chống trùng đề tài tuyệt đối**: Tra [`DA-LAM.md`](DA-LAM.md) trước khi mở phiếu mới; khi chuyển kịch bản sang `"stage": "render"`, bắt buộc ghi dòng bài mới vào đúng bảng kênh tương ứng trong `DA-LAM.md`.
3. **Quy trình chuẩn cho mọi video mới**:
   - Mở phiếu đúng kênh: `python tools/video_issue.py <1..14> "<Tiêu đề tiếng Nhật>" "<Tóm tắt tiếng Việt>"` và ghi số phiếu vào `"issue"` trong `stories/<slug>.json`.
   - Nếu bài có tư liệu local `file:stories/media/...` (như tranh Kênh 5 `ura` hoặc Kênh 12 `2ch`) mà **chưa commit đủ file ảnh/clip**, bắt buộc giữ `"stage": "script"` (không đặt `"stage": "find"` hay `"render"` khi thiếu file trong `stories/media/`).
   - Trước mỗi lần `git push`: chạy `python -m news.custom stories/<slug>.json` và `python tools/video_issue.py --story stories/<slug>.json` (kèm `python tools/readings.py stories/<slug>.json` khi đo thời lượng `VOICEVOX`).
4. **An toàn kho & nhánh**: Không tạo nhánh nháp chứa file `.mp4` nặng trên remote; sau khi giao/tải xong video (`jnews-done`), đóng (`Close`) phiếu Issue để luồng `renders-cleanup.yml` tự động giải phóng dung lượng nhánh `renders`.
