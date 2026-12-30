# BÀN GIAO HỆ THỐNG `CINEMA v5.1` (`31/12/2026`) — 9 KÊNH CONTENT TỰ XÂY (`7 SHORT + 2 LONG 16:9`) & 5 KÊNH TRANSFORMATIVE REUP

Cập nhật chính thức: `31/12/2026` (`Cinema v5.1` — Broadcast `-14.5 LUFS` Audio, 1 Vỏ/Kênh, 5-Gate `tiktok_preflight.py`, Zero-`credits.txt` Captions)

---

## 1. Khôi Phục Môi Trường Máy Mới Trong 1 Lệnh Duy Nhất
Khi chuyển sang máy mới hoặc khởi tạo workstation GPU mới:
```powershell
python tools/setup_local.py
python tools/setup_local.py --check
```
- Tự động cài đặt đầy đủ Python packages, `skia-python`, `onnxruntime-gpu`, `FFmpeg 8.0`, `VOICEVOX 0.26.1` (`青山龍星`), `AivisSpeech 1.3.1` (`aivis:まお/おちつき`), 6 model ONNX và trọn bộ font chữ Nhật chuẩn phát sóng.
- Trên GitHub Actions (`.github/workflows/news-video.yml` & `.github/workflows/reup-video.yml`), toàn bộ pipeline dựng Cloud `100%` tự động ở chất lượng `CRF 18–19` mà không cần tải file nặng về máy local.

---

## 2. Danh Mục 14 Kênh `Cinema v5.0` Đã Khóa Cứng & Dọn Sạch Tài Liệu Cũ

Toàn bộ tài liệu của 7 kênh tạp học cũ đã nghỉ hưu (`KENH-02..04`, `KENH-06..09`, cùng bản cũ `URA-MONEY`, `JINJA`, `TABI`, `14-KICH-BAN-CHUAN-VIRAL-2026-12-28`) đã được `git rm` sạch `100%`. Nguyên văn **14 kịch bản mẫu chuẩn Vàng đã duyệt trực tiếp** cho toàn bộ 14 kênh được khóa cứng tại [`docs/14-KICH-BAN-MAU-DA-DUYET-V5.md`](14-KICH-BAN-MAU-DA-DUYET-V5.md). Hệ thống vận hành chính thức gồm:

### A. 7 Kênh Short Content Tự Xây (`9:16` `1080×1920 @ 30fps`, `62 – 74s`)
1. **K01 (`style: "magazine"`, `VOICEVOX:青山龍星`)** — [`docs/KENH-01-KOSHITSU-SEIJIKA.md`](KENH-01-KOSHITSU-SEIJIKA.md): Hoàng thất & Toàn bộ Thủ tướng – Chính trị gia Nhật Bản từ thời có máy ảnh (`1860s – 2020s`); mở `0.0s` cận mặt + thẻ định danh đỏ `era` + câu dẫn dựng xung đột quyền lực → tung `「quote」` knock-out ở Cảnh 2/3.
2. **K05 (`style: "fushi"`, `VOICEVOX:青山龍星`)** — [`docs/KENH-05-FUSHI-KEIZAI.md`](KENH-05-FUSHI-KEIZAI.md): Kinh tế thực chiến, Thuế, BHXH & Toán dòng tiền Yên Nhật trong vỏ bìa trắng + tranh biếm họa `@makotosan1.3` (`>= 3` số liệu Yên/`%` thật, `0%` self-help lò AI).
3. **K10 (`style: "misuteri"`, `VOICEVOX:青山龍星`)** — [`docs/KENH-10-MISUTERI.md`](KENH-10-MISUTERI.md): Bí ẩn lịch sử Nhật Bản, `禁足地`, `オーパーツ` & `空白の4世紀` chuẩn `@yofukashi_misuteri` (`+30%` `warpAffine` + sương đêm/tàn lửa + `中央大見出し` Đỏ Huyết kèm `ルビ` + `Subject-First Hook` nổ tên chủ thể ngay `0.0–1.8s`).
4. **K11 (`style: "chiri"`, `scope: "world"`, `theme: "nekosuki"`)** — [`docs/KENH-11-SEKAI-CHIRI.md`](KENH-11-SEKAI-CHIRI.md): Bản đồ vệ tinh thế giới tối, kéo Nhật Bản đè châu Âu/Mỹ tỷ lệ mặt cầu thật (`geodesic`) + `250` quốc kỳ offline (`world_flags.zip`), `0%` ảnh vuông Wikipedia.
5. **K12 (`style: "kotoba"`, `aivis:まお/おちつき`)** — [`docs/KENH-12-KOTOBA.md`](KENH-12-KOTOBA.md): Mở trang sách chữ dọc `縦書き` (`+24.5%` zoom giữ hết câu tiêu đề) + Storyboard anime màu nước chữa lành `@shinrinomado` (`+22..26%` motion, `0%` rác TOP5 cũ).
6. **K13 (`style: "otona"`, `VOICEVOX:青山龍星`)** — [`docs/KENH-13-OTONA-KAZOKU.md`](KENH-13-OTONA-KAZOKU.md): Điện ảnh nhiếp ảnh tả thực `35mm` Gia đình, Vợ chồng lâu năm & Cha mẹ – Con cái Nhật (`0` lắc `breath`, `0` nảy phụ đề, Thẻ Washi Đỉnh + Pill Washi Đáy).
7. **K14 (`style: "chiri"`, `scope: "japan"`, `theme: "nekosuki"`)** — [`docs/KENH-14-NIHON-CHIRI.md`](KENH-14-NIHON-CHIRI.md): Bản đồ vệ tinh tối 47 tỉnh thành Nhật Bản `@nekosukizugi`, kéo polygon 3D tỉnh đè so diện tích thật ở `1.5s` + `glass_cards` & `cross_section`, `0%` ảnh vuông Wikipedia.

### B. 2 Kênh Phim Tài Liệu Lịch Sử Dài Tự Xây (`K08` & `K06` · `16:9` `1920×1080 @ 30fps`, `7.5 – 8.5 Phút`)
8. **K08 (`Long-01`, `style: "rekishi"`, `theme: "nihonshi"`, `VOICEVOX:青山龍星` `~360 chars/min`)** — [`docs/KENH-LONG-01-NIHONSHI.md`](KENH-LONG-01-NIHONSHI.md): Bước ngoặt lớn Lịch sử Nhật Bản (`8分でわかる日本史`, Sumi-Black + Vermilion + Gold, `1` cú trượt `+30%`/ảnh, sa bàn 3D GSI DEM gắn cờ `JP / MAKOTO / KINKI`, phụ đề Furigana `ルビ`, bìa dọc `cover_9x16.png` cận mặt nhân vật).
9. **K06 (`Long-02`, `style: "rekishi"`, `theme: "sekaishi"`, `aivis:まお/おちつき` `~355 chars/min`)** — [`docs/KENH-LONG-02-SEKAISHI.md`](KENH-LONG-02-SEKAISHI.md): Chiến tranh hiện đại, Chiến tranh Lạnh & Sự sụp đổ các Đế chế Thế giới (`8分でわかる世界史`, Midnight-Navy + Amber-Bronze, ảnh NARA/Public Domain + sa bàn 3D DEM toàn cầu gắn `250` quốc kỳ ISO, phụ đề Furigana `ルビ`, bìa dọc `cover_9x16.png` cận mặt nhân vật).

### C. 5 Kênh Transformative Commentary Reup (`K02, K03, K04, K07, K09` · `9:16` `1080×1920`, `reup-video.yml` / `reup_pipeline.py`)
10. **Reup 1 — Hollywood 考察**
11. **Reup 2 — K-Drama / Netflix 考察**
12. **Reup 3 — Western / Pixar Animation 考察** (**`0%` Japanese Anime!**)
13. **Reup 4 — Animal Rescue Story**
14. **Reup 5 — True Stories & Humanist Courtroom**
- Khóa cứng 5 chốt chặn: `Beat-Locked` `0.000s` voice-to-shot sync · `<= 1/3` source ratio · non-linear shuffled micro-clips `<= 3.5s` · `100%` tắt tiếng gốc + thuyết minh tiếng Nhật mới · `10×10`-tile `Live-Motion Guard` + bảng kiểm định `_beats_qc.jpg` (ghi sổ chống trùng tại [`DA-LAM-REUP.md`](../DA-LAM-REUP.md)).

---

## 3. Bộ Kiểm Tra Tự Động Bắt Buộc (`100% PASS`)
```powershell
python tools/video_issue_test.py
python tools/rekishi_test.py
python tools/reup_test.py
python tools/tiktok_preflight.py --dist dist --story stories/<slug>.json --caption captions/<slug>.txt
```
