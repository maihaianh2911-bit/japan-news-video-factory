# Video Reup Đã Làm — Hệ thống 5 Kênh TikTok Nhật Bản (`Cloud Reup Localization Pipeline`)

Trang này lưu lịch sử toàn bộ các video đã dựng qua hệ thống **Cloud Reup Localization Pipeline** (`.github/workflows/reup-video.yml` + `tools/reup_pipeline.py` + `tools/reup_dispatch.py`) để **không bao giờ dựng trùng một trích đoạn phim / câu chuyện hai lần**.

## Quy trình vận hành chuẩn (`Beat-Locked Voice-to-Shot Sync` + `Live-Motion Guard`)

1. **Bước 1 — Bóc băng hội thoại `faster-whisper` + xuất bảng thước đo Hardsub (`_frames.jpg`) & lưới 48 cảnh (`_timeline.jpg`)**:
   ```powershell
   python tools/reup_dispatch.py transcribe --input "C:\Users\Administrator\Downloads\reup_inbox\1_phim_my\clip.mp4" --job-id 2026-12-30-reup1-good-doctor-kousatsu-20s
   ```
2. **Bước 2 — Soạn kịch bản `beats: [{"say": ..., "shots": [...]}]` khóa khớp từng khung hình âm thanh–hình ảnh (`0.000s` drift, `<= 1/3` thời lượng nguồn, trộn cảnh phi tuyến, kiểm duyệt chuyển động thật `Live-Motion Guard`) & dựng `1080x1920`**:
   ```powershell
   python tools/reup_dispatch.py render --spec spec.json --job-id 2026-12-30-reup1-good-doctor-kousatsu-20s --out "C:\Users\Administrator\Downloads\reup_done\reup_live_action_kousatsu_demo_20s.mp4"
   ```

---

## Bảng theo dõi 5 Kênh Reup Nhật Bản

### Reup 1 — Phim Mỹ (`US Drama / Medical / Legal / 海外ドラマ考察`)

- **Thư mục nhận video thô**: `C:\Users\Administrator\Downloads\reup_inbox\1_phim_my\`

| Ngày | Nguồn / Phim gốc | Tiêu đề Hook (tiếng Nhật) | Ý chính & Cách xử lý | Mã Job |
| --- | --- | --- | --- | --- |
| 30/12/2026 | The Good Doctor (`グッド・ドクター 名医の条件`) | 手術中に突然オペ室を逃げ出した研修医 / 彼が見抜いた「日本の手術法」の真実 | Phân tích drama y khoa (`海外ドラマ考察` demo `~21s` live-action 100% chuyển động thật): bác sĩ nội trú tự kỷ Shaun bỏ chạy khỏi phòng mổ không phải do hoảng loạn mà do phát hiện mô thực quản lành để áp dụng kỹ thuật tái tạo hỗng tràng rời của Nhật Bản (`遊離空腸再建`), nhường ghế mổ chính cứu bệnh nhân (`5` beats khóa khớp khung hình `0.000s`, `10` cảnh phi tuyến `~2.1s`, `12%` nguồn, `0%` âm thanh gốc, `VOICEVOX:青山龍星`) | `2026-12-30-reup1-good-doctor-kousatsu-20s` |

---

### Reup 2 — Phim Hàn (`K-Drama / 韓国ドラマ考察`)

- **Thư mục nhận video thô**: `C:\Users\Administrator\Downloads\reup_inbox\2_phim_han\`

| Ngày | Nguồn / Phim gốc | Tiêu đề Hook (tiếng Nhật) | Ý chính & Cách xử lý | Mã Job |
| --- | --- | --- | --- | --- |

---

### Reup 3 — Phim Trung (`C-Drama / 中国ドラマ考察`)

- **Thư mục nhận video thô**: `C:\Users\Administrator\Downloads\reup_inbox\3_phim_trung\`

| Ngày | Nguồn / Phim gốc | Tiêu đề Hook (tiếng Nhật) | Ý chính & Cách xử lý | Mã Job |
| --- | --- | --- | --- | --- |

---

### Reup 4 — Phân Tích & Tóm Tắt Phim Lẻ (`#映画考察` / `#映画解説`)

- **Thư mục nhận video thô**: `C:\Users\Administrator\Downloads\reup_inbox\4_tom_tat_phim\`

| Ngày | Nguồn / Phim gốc | Tiêu đề Hook (tiếng Nhật) | Ý chính & Cách xử lý | Mã Job |
| --- | --- | --- | --- | --- |

---

### Reup 5 — Giải Cứu Động Vật (`Animal Rescue / 感動の救出劇`)

- **Thư mục nhận video thô**: `C:\Users\Administrator\Downloads\reup_inbox\5_giai_cuu_dong_vat\`

| Ngày | Nguồn / Phim gốc | Tiêu đề Hook (tiếng Nhật) | Ý chính & Cách xử lý | Mã Job |
| --- | --- | --- | --- | --- |
