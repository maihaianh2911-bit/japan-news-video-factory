# Video mẫu chờ làm

Nhánh này chỉ để chứa video mẫu chủ kênh gửi. Nó tách khỏi nhánh `main`, nên video nặng không làm chậm các chat khác.

## Kênh 9 (Đồ dùng): chỗ tải video mẫu

**Cách chính (file to, mỗi file tới 2 GB): bản phát hành `kenh9-mau`**
- Lần đầu, mở https://github.com/maihaianh2911-bit/japan-news-video-factory/releases/new
  1. Ô **Choose a tag**: gõ `kenh9-mau`, rồi bấm dòng **Create new tag: kenh9-mau on publish**.
  2. Ô **Release title**: gõ `Video mẫu kênh 9`.
  3. Kéo thả video vào ô **Attach binaries by dropping them here or selecting them**. Chờ tất cả tải xong (hết thanh chạy).
  4. Bấm nút xanh **Publish release**.
- Những lần sau, mở https://github.com/maihaianh2911-bit/japan-news-video-factory/releases/tag/kenh9-mau
  1. Bấm hình **cây bút chì** (Edit).
  2. Kéo thả video mới vào ô **Attach binaries**, chờ tải xong.
  3. Bấm **Update release**.
- **Trước khi tải, đặt lại tên video**: GitHub đổi chữ Nhật trong tên file thành `_` và `.`, nên hai video có thể ra
  cùng một tên và bị từ chối ("An attachment with that filename already exists"). Trên Windows: chọn hết các video,
  bấm F2, gõ một chữ mới mỗi lần (ví dụ ngày `0212`), rồi Enter. Các file sẽ thành `0212 (1).mp4`, `0212 (2).mp4`…
- Đừng xoá hay đổi tên video đã tải.

**Cách phụ (file dưới 25 MB):** thư mục `kenh-9/`, tải lên tại
https://github.com/maihaianh2911-bit/japan-news-video-factory/upload/video-mau/kenh-9

**Mỗi sáng Claude lấy video cũ nhất chưa làm.** Video đã dùng được ghi trong `kenh-9/da-lam.md`:
- `xong`: đã làm thành video.
- `trung`: trùng chuyện kênh đã làm, nên không làm lại.
