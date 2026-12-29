# Video Reup Đã Làm — Hệ thống 5 Kênh TikTok Nhật Bản (`Cloud Reup Localization Pipeline`)

Trang này lưu lịch sử toàn bộ các video đã dựng qua hệ thống **Cloud Reup Localization Pipeline** (`.github/workflows/reup-video.yml` + `tools/reup_pipeline.py` + `tools/reup_dispatch.py`) để **không bao giờ dựng trùng một trích đoạn phim / câu chuyện hai lần**.

## Quy trình vận hành nhanh (2 lệnh trên Windows, xử lý 100% trên GitHub Cloud)

1. **Bước 1 — Bóc băng hội thoại `faster-whisper` + xuất bảng thước đo Hardsub (`y = 0..100%`)**:
   ```powershell
   python tools/reup_dispatch.py transcribe --input "C:\Users\Administrator\Downloads\reup_inbox\1_phim_my\clip.mp4" --job-id 2026-12-30-reup1-good-doctor-01
   ```
2. **Bước 2 — Kiểm tra `<job_id>_frames.jpg`, biên dịch phụ đề tiếng Nhật tự nhiên chuẩn phim/truyền hình & dựng bản `1080x1920` hoàn chỉnh**:
   ```powershell
   python tools/reup_dispatch.py render --spec spec.json --job-id 2026-12-30-reup1-good-doctor-01 --out "C:\Users\Administrator\Downloads\reup_done\"
   ```

---

## Bảng theo dõi 5 Kênh Reup Nhật Bản

### Reup 1 — Phim Mỹ (`US Drama / Medical / Legal / Action`)

- **Cấu hình chuẩn**: `channel: 1`, `audio_mode: "sub_vocal"` (tách giữ nguyên giọng thật đầy cảm xúc của diễn viên Mỹ qua `demucs htdemucs` + lọc sạch nhạc OST bản quyền + lót BGM căng thẳng `-26 dB`), `layout: "face_crop_4x3"` hoặc `"cinema_box"`, `speed_factor: 1.04`, `micro_cut: true`, phụ đề tiếng Nhật chuẩn y khoa/pháp정 TV.
- **Thư mục nhận video thô**: `C:\Users\Administrator\Downloads\reup_inbox\1_phim_my\`

| Ngày | Nguồn / Phim gốc | Tiêu đề Hook (tiếng Nhật) | Ý chính & Cách xử lý | Mã Job |
| --- | --- | --- | --- | --- |

---

### Reup 2 — Phim Hàn (`K-Drama / Revenge / Romance / Suspense`)

- **Cấu hình chuẩn**: `channel: 2`, `audio_mode: "sub_vocal"` (giữ giọng thật diễn viên Hàn Quốc + lọc nhạc OST + lót BGM piano cảm xúc `satie-gymnopedie-3.mp3` ở `-26 dB`), cắt/che sạch hardsub nếu có, phụ đề tiếng Nhật tự nhiên giàu cảm xúc.
- **Thư mục nhận video thô**: `C:\Users\Administrator\Downloads\reup_inbox\2_phim_han\`

| Ngày | Nguồn / Phim gốc | Tiêu đề Hook (tiếng Nhật) | Ý chính & Cách xử lý | Mã Job |
| --- | --- | --- | --- | --- |

---

### Reup 3 — Phim Trung (`C-Drama / Tổng Tài / Cổ Trang / Gia Đấu`)

- **Cấu hình chuẩn**: `channel: 3`, `audio_mode: "sub_vocal"` (giữ giọng diễn viên Trung + lọc nhạc OST + BGM Á Đông `owner-flute-1-long.mp3` ở `-26 dB`), cắt đáy `crop_bottom_pct` (với khung ngang `16:9`) hoặc dải mờ điện ảnh `mask_band: [y1, y2]` (với khung dọc `9:16`) xóa sạch 100% chữ Trung không nhòe.
- **Thư mục nhận video thô**: `C:\Users\Administrator\Downloads\reup_inbox\3_phim_trung\`

| Ngày | Nguồn / Phim gốc | Tiêu đề Hook (tiếng Nhật) | Ý chính & Cách xử lý | Mã Job |
| --- | --- | --- | --- | --- |

---

### Reup 4 — Phân Tích & Tóm Tắt Phim Lẻ (`#映画考察` / `#映画解説`)

- **Cấu hình chuẩn chống trùng lặp tuyệt đối (`Anti-Deduplication Visual Restructuring`)**:
  - `channel: 4`, `audio_mode: "narration"`, `mute_source_audio: true` (`0%` âm thanh gốc / giọng ngoại ngữ), giọng thuyết minh tiếng Nhật trầm cuốn hút `VOICEVOX:青山龍星` (`voice_speed: 1.14`) + BGM kịch tính `-22.5 dB`.
  - **Quy tắc `<= 1/3` thời lượng nguồn & Trộn cảnh phi tuyến tính (`clips`)**: Tổng thời lượng cảnh trích xuất `<= 35%` video gốc; lắp ghép từ `20–30` micro-clips ngắn (`1.8s – 3.2s`, tối đa `<= 3.8s`/cảnh) xáo trộn thứ tự thời gian phi tuyến tính (`>= 40%` bước nhảy lùi thời gian hoặc nhảy cách `> 12s`), cắt sạch viền đen/chữ gốc, đặt trong khung **Black Cinema `9:16` (`1080x1920`)** với Top Hook & phụ đề căn giữa `cx = 540` (`0` blink, `0` bounce).
- **Thư mục nhận video thô**: `C:\Users\Administrator\Downloads\reup_inbox\4_tom_tat_phim\`

| Ngày | Nguồn / Phim gốc | Tiêu đề Hook (tiếng Nhật) | Ý chính & Cách xử lý | Mã Job |
| --- | --- | --- | --- | --- |
| 30/12/2026 | Parasite (2019) (`パラサイト 半地下の家族`) | 9割が見落とした「階段と匂い」の伏線 / 他人の服でも消えなかった残酷な正体 | Phân tích điện ảnh (`映画考察`): ẩn dụ ký sinh hai chiều giữa nhà nghèo & phu nhân nhà giàu, kiến trúc cầu thang đi lên ánh sáng vs đi xuống hầm ngầm (bồn cầu cao hơn sàn nhà, hầm bí mật dưới tầng hầm, cơn mưa lũ vs bầu trời trong lành) và chi tiết chiếc áo từ thiện của người khác sau lũ nhưng phu nhân Park vẫn bịt mũi (`28` micro-clips phi tuyến `2.4–3.0s`, chỉ dùng `7.8%` nguồn, `0%` âm thanh gốc, `VOICEVOX:青山龍星`) | `2026-12-30-reup4-parasite-kousatsu-01` |

---

### Reup 5 — Giải Cứu Động Vật (`Animal Rescue / 感動の救出劇`)

- **Cấu hình chuẩn**: `channel: 5`, `audio_mode: "narration"`, giọng kể chuyện ấm áp truyền cảm `VOICEVOX:青山龍星` hoặc `aivis:まお/おちつき` (`voice_speed: 1.08`), duck tiếng động hiện trường `12%`, BGM piano/acoustic ấm áp `bach-prelude-c-warm.mp3` ở `-23 dB`, phông chữ bo tròn dễ mến `MPLUSRounded1c-ExtraBold`.
- **Thư mục nhận video thô**: `C:\Users\Administrator\Downloads\reup_inbox\5_giai_cuu_dong_vat\`

| Ngày | Nguồn / Phim gốc | Tiêu đề Hook (tiếng Nhật) | Ý chính & Cách xử lý | Mã Job |
| --- | --- | --- | --- | --- |
