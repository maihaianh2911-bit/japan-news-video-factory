# Japan Video Factory — `Cinema v5.1` (`31/12/2026`)

Hệ thống sản xuất tự động **14 Kênh Video Nhật Bản** chuẩn **`Cinema v5.1`** (**1 Vỏ Nhận Diện Duy Nhất/Kênh** · **Broadcast Audio `-14.5 LUFS` Vocal-First** · **5-Gate `tools/tiktok_preflight.py`**):
- **9 Kênh Content Tự Xây (`7 Kênh Short 9:16` + `2 Kênh Dài Tài Liệu Lịch Sử 16:9`)**
- **5 Kênh Reup Bình Luận Khóa Phách Video (`Transformative Beat-Locked Commentary 9:16`)**

> **Lưu ý kiến trúc `Cinema v5.0`:** Toàn bộ tài liệu, ví dụ mẫu và quy tắc của 7 kênh tạp học cũ đã nghỉ hưu (`kagaku`, `jintai`, `yasei`, `ura`, `showa_cinema`, `okane`, `edo`, `shoku`, `jinja`, `tabi`, `koshitsu`, `neon`, `2ch`) đã bị xóa bỏ và chặn cứng bằng tường lửa mã nguồn (`CINEMA_V5_ACTIVE_STYLES` từ `2026-12-31`) để luật cũ không bao giờ ảnh hưởng tới video mới.

---

## 1. Danh Mục 14 Kênh Chính Thức (`Cinema v5.0`)

### A. 7 Kênh Short Tự Xây (`9:16` · `1080×1920 @ 30fps` · `60 – 69 giây` BKT)

| Kênh | Định vị nội dung | Style Engine | Giọng đọc | Hồ sơ & 30 Chủ đề |
| :---: | :--- | :---: | :--- | :--- |
| **K01** | Hoàng thất & Chính trị gia Nhật Bản (`1860s–2020s`) | `magazine` | `VOICEVOX:青山龍星` (`1.16x`) | [`docs/KENH-01-KOSHITSU-SEIJIKA.md`](docs/KENH-01-KOSHITSU-SEIJIKA.md) |
| **K05** | Kinh tế, Thuế & Dòng tiền Yên Nhật thực chiến (`@makotosan1.3`) | `fushi` | `VOICEVOX:青山龍星` (`1.15x`) | [`docs/KENH-05-FUSHI-KEIZAI.md`](docs/KENH-05-FUSHI-KEIZAI.md) |
| **K10** | Bí ẩn Lịch sử, Cổ vật & Đất cấm Nhật Bản (`@yofukashi_misuteri`) | `misuteri` | `VOICEVOX:青山龍星` (`1.12x`) | [`docs/KENH-10-MISUTERI.md`](docs/KENH-10-MISUTERI.md) |
| **K11** | Bí ẩn Bản đồ Thế giới & `250` Quốc kỳ (`@nekosukizugi` Global) | `chiri` (`scope: "world"`) | `VOICEVOX:青山龍星` (`1.15x`) | [`docs/KENH-11-SEKAI-CHIRI.md`](docs/KENH-11-SEKAI-CHIRI.md) |
| **K12** | Triết lý sống & Chữa lành qua Trang sách mở (`@shinrinomado`) | `kotoba` | `aivis:まお/おちつき` (`1.15x`) | [`docs/KENH-12-KOTOBA.md`](docs/KENH-12-KOTOBA.md) |
| **K13** | Tâm lý Gia đình, Vợ chồng & Cha mẹ – Con cái (`35mm` Cinema) | `otona` | `VOICEVOX:青山龍星` (`1.13x`) | [`docs/KENH-13-OTONA-KAZOKU.md`](docs/KENH-13-OTONA-KAZOKU.md) |
| **K14** | Bí ẩn Bản đồ 47 Tỉnh thành Nhật Bản (`@nekosukizugi` Domestic) | `chiri` (`scope: "japan"`) | `VOICEVOX:青山龍星` (`1.15x`) | [`docs/KENH-14-NIHON-CHIRI.md`](docs/KENH-14-NIHON-CHIRI.md) |

### B. 2 Kênh Dài Tài Liệu Lịch Sử (`16:9` · `1920×1080 @ 30fps` · `7.5 – 8.5 phút` + Bìa dọc `9:16`)

| Kênh | Định vị nội dung | Style Engine | Giọng đọc | Hồ sơ & 30 Chủ đề |
| :---: | :--- | :---: | :--- | :--- |
| **K08 (`Long-01`)** | Bước ngoặt Lịch sử Nhật Bản (`8分でわかる日本史`) | `rekishi` (`theme: "nihonshi"`) | `aivis:阿井田 茂/Calm` (`1.04x`) | [`docs/KENH-LONG-01-NIHONSHI.md`](docs/KENH-LONG-01-NIHONSHI.md) |
| **K06 (`Long-02`)** | Đại chiến & Đế chế Thế giới sụp đổ (`8分でわかる世界史`) | `rekishi` (`theme: "sekaishi"`) | `aivis:Shinjou Tomoharu/ノーマル` (`1.05x`) | [`docs/KENH-LONG-02-SEKAISHI.md`](docs/KENH-LONG-02-SEKAISHI.md) |

### C. 5 Kênh Reup Bình Luận Khóa Phách Video (`K02, K03, K04, K07, K09` · `9:16` · `.github/workflows/reup-video.yml`)

1. **Reup 1 — Hollywood 考察 (`洋画・海外ドラマ考察`)**
2. **Reup 2 — K-Drama / Netflix 考察 (`韓ドラ・Netflix考察`)**
3. **Reup 3 — Western / Pixar 3D Animation 考察** (**Tuyệt đối `0%` Anime Nhật Bản**)
4. **Reup 4 — Animal Rescue Story (`保護動物救出ドキュメント`)**
5. **Reup 5 — True Stories & Humanist Courtroom (`海外の感動実話・人情法廷`)**

---

## 2. Tài Liệu Luật Gốc Bắt Buộc Đọc Trước Khi Sản Xuất

1. [`AGENTS.md`](AGENTS.md) & [`CLAUDE.md`](CLAUDE.md) — Tổng chỉ huy kiến trúc & quy trình kiểm định `Cinema v5.0`.
2. [`docs/14-KICH-BAN-MAU-DA-DUYET-V5.md`](docs/14-KICH-BAN-MAU-DA-DUYET-V5.md) — **14 kịch bản mẫu chuẩn Vàng đã được chủ kênh duyệt trực tiếp (`9 Content + 5 Reup`)**.
3. [`docs/BO-LUAT-KICH-BAN-14-KENH-V4.md`](docs/BO-LUAT-KICH-BAN-14-KENH-V4.md) — Bộ luật kịch bản `Cinema v5.0`.
4. [`docs/BO-LUAT-HINH-ANH-14-KENH-V4.md`](docs/BO-LUAT-HINH-ANH-14-KENH-V4.md) — Bộ luật hình ảnh, camera `warpAffine` & Safe-Zone `Cinema v5.0`.
5. [`DA-LAM.md`](DA-LAM.md) & [`DA-LAM-REUP.md`](DA-LAM-REUP.md) — Sổ đối soát chống trùng đề tài.
6. [`docs/PHUONG-AN-TOKYO-STUDIO-V6.md`](docs/PHUONG-AN-TOKYO-STUDIO-V6.md), [`docs/SCORECARD-9-KENH.md`](docs/SCORECARD-9-KENH.md) & [`docs/CALIBRATION-MEMORY.json`](docs/CALIBRATION-MEMORY.json) — Hệ thống giả lập **8 Khán giả Nhật + Đạo diễn `黒田誠`** (`tools/jp_panel_kit.py`, `tools/tokyo_studio_workflow.py`, `tools/side_by_side_qc.py`).

---

## 3. Lệnh Kiểm Tra & Vận Hành Chuẩn

```powershell
# Khôi phục trọn bộ môi trường GPU máy mới trong 1 lệnh:
python tools/setup_local.py
python tools/setup_local.py --check

# Chạy toàn bộ bộ kiểm thử tự động & Cổng Tiền Kiểm TikTok Cinema v5.1:
python tools/video_issue_test.py
python tools/rekishi_test.py
python tools/reup_test.py
python tools/tiktok_preflight.py --dist dist --story stories/<slug>.json --caption captions/<slug>.txt

# Kiểm tra kịch bản mới & mở phiếu 9 kênh tự xây trong 14 kênh (1, 5, 6, 8, 10, 11, 12, 13, 14):
python -m news.custom stories/<slug>.json
python tools/video_issue.py --list

# Đẩy job Reup lên GitHub Actions dựng đám mây:
python tools/reup_dispatch.py transcribe --input "<raw.mp4>" --job-id <job_id>
python tools/reup_dispatch.py render --spec <spec.json> --job-id <job_id> --out "<out.mp4>"
```
