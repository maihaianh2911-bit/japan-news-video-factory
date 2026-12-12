# 2026-12-12-thu-meiga-bansho — video mẫu kênh 14 (名画の秘密, khung meiga)

Bản thử 17 giây chủ kênh duyệt ngày 12/12/2026 ("ổn r, đẩy lên đi"). Lời đọc là Claude viết tạm để thử khung; video
thật do bên kịch bản viết.

- `bansho.jpg`: tranh 「晩鐘」 của Millet (Orsay, Wikimedia Commons, bản 1920 px máy tìm về). Bản to dùng để quay,
  `bansho-big.jpg`, không giữ trong kho (5,5 MB): làm lại bằng
  `python3 -I tools/upscale.py stories/media/2026-12-12-thu-meiga-bansho/bansho.jpg stories/media/2026-12-12-thu-meiga-bansho/bansho-big.jpg --long 5400`.
- `millet-nadar.jpg`: ảnh thật của Millet (Nadar chụp). `millet-card.jpg`: ảnh đó trong khung gỗ cổ, nhãn giấy 「1859」
  (`tools/meiga_card.py`).
- `01-fuufu.mp4` (cả bức tranh trên nền đen, máy tiến vào hai vợ chồng), `02-millet.mp4` (khung ảnh Millet, chuyển động
  nhẹ), `03-inori.mp4` (máy đi từ người chồng cầm mũ sang người vợ chắp tay), `04-kago.mp4` (máy hạ xuống cái giỏ, giỏ
  sáng lên, xung quanh tối đi): làm bằng `tools/meiga_zoom.py` theo công thức `<tên>.zoom.txt` bên cạnh mỗi đoạn.
