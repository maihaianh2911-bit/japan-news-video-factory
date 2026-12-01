# Video mẫu chờ làm

Nhánh này chỉ để chứa video mẫu chủ kênh gửi. Nó tách khỏi nhánh `main`, nên video nặng không làm chậm các chat khác.

- `kenh-9/`: video mẫu của kênh 9 (Đồ dùng).
  - Tải lên ở đây: https://github.com/maihaianh2911-bit/japan-news-video-factory/upload/video-mau/kenh-9
  - Mỗi file tối đa 25 MB khi tải bằng trình duyệt.
- Claude lấy video **cũ nhất chưa làm** trong thư mục.
- Làm xong, video mẫu được chuyển sang `kenh-9/da-lam/`. Video làm ra được ghi một dòng vào bảng "Đồ dùng" của `DA-LAM.md` trên `main`.
- Video mẫu trùng chuyện đã làm (cùng các món, cùng bảng xếp hạng) thì không làm lại: Claude chuyển nó sang `kenh-9/trung/` và ghi lý do ở `kenh-9/trung/README.md`.
