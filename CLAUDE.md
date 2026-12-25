# japan-news-video-factory — Production Specs

## Khôi Phục Trọn Bộ Môi Trường GPU Máy Mới Trong 1 Lệnh (`python tools/setup_local.py`)
Khi chuyển sang máy tính mới (bất kể tên tài khoản Windows là gì), chỉ cần chạy duy nhất **1 lệnh**:
```bash
python tools/setup_local.py
```
Script sẽ tự động cài đủ thư viện Python + `skia-python` + tự nhận diện card NVIDIA để cài `onnxruntime-gpu[cuda,cudnn]`, tải toàn bộ **6 model AI ONNX Nhóm 1** (`RMBG-1.4`, `LaMa`, `CodeFormer`, `RIFE v4.9`, `Depth-Anything-V2`) + **`AivisSpeech-Engine 1.3.1` kèm gói giọng `まお`/`コハク` Nhóm 2** + **`VOICEVOX 0.26.1` GPU (`青山龍星`)** + **`FFmpeg 8.0`** từ **GitHub Release `cinema-v3-assets` của chính repo này** (đối chiếu `SHA-256` trong `tools/cinema-v3-manifest.json`), tải đủ 4 font chữ Nhật và kiểm tra `100% READY` (chỉ kiểm tra nhanh: `python tools/setup_local.py --check`).

## 24/12/2026: ĐẠI TU & KHÓA CỨNG TỪNG KÊNH CHUẨN VIRAL `>= 1 PHÚT` (ƯU TIÊN TUYỆT ĐỐI — THẮNG MỌI MỤC CŨ BÊN DƯỚI)
Từ ngày **24/12/2026**, từng kênh được chốt khóa cứng lại từ gốc (Chủ đề → Phương pháp Kịch bản đa khuôn → Hình ảnh/Edit chống CLT → Trần chữ → Giọng đọc) trong `docs/KENH-XX-*.md`. Kênh nào đã có trong danh sách dưới đây thì **BẮT BUỘC tuân thủ 100% file đặc tả riêng của kênh đó**, nghiêm cấm dùng lại quy tắc cũ:
- **Kênh 1 (`@user9702932172765`) — ĐÃ CHỐT KHÓA CỨNG 5 MỎ `850+` ĐỀ TÀI + KỊCH BẢN ĐẤU KHẨU TRIỆU VIEW + KHUNG `"style": "magazine"` NHẤN ĐỎ `#c8102e` (`25/12/2026`)**: Xem trọn bộ đặc tả & Ngân hàng 30 đề tài mở màn tại [`docs/KENH-01-KOSHITSU-REKISHI.md`](docs/KENH-01-KOSHITSU-REKISHI.md) — Định vị dài hạn **`皇室と昭和・近代日本の決断` (Thiên Hoàng, Chính Trường Shōwa & Những Quyết Định Cứu Nước Nhật Thời Cận Hiện Đại `1868–1989+`)**: xoay vòng **5 mỏ bất hủ (`850+` bài, `0%` phụ thuộc thời sự, `0%` Chiến Quốc, `0%` AI)**: **① Hoàng gia & Bí mật Hoàng cung (`25%`)**, **② Đấu trí thời chiếm đóng GHQ & Khôi phục độc lập (`25%`)**, **③ Quyết định sinh tử cứu hàng vạn người thời chiến (`20%`)**, **④ Ngoại giao & Món nợ ân tình xuyên thế kỷ (`15%`)**, **⑤ Hậu trường quyền lực & Thu phục lòng người của Thủ tướng – Chính khách Shōwa (`15%`)**; gắn đúng 6 dấu đỏ (`皇室の物語 / 皇室秘話 / 令和の皇室 / 皇室の話題 / 昭和の秘話 / 近代史秘話`) trên khung trắng `"magazine"` Safe-Zone (`1080×1000` ảnh trên `>=85%` cận mặt con người, `15–18` cú cắt/bài, dấu đỏ `y=190`, chữ `quote` lớn & phụ đề `58px` nhịp ngắn **tự động tô Đỏ tuần san `#c8102e` cho con số/niên đại/từ khóa đinh** trong `y=1026..1450, x<=912`); khóa cứng **5 luật kịch bản triệu view** (`>=3` câu đấu khẩu trực tiếp `「…」`, mở Curiosity Gap không lộ đáp án sớm, câu ngắn `<=54` chữ cấm lặp đuôi `〜ました`, chi tiết vật lý nhìn thấy được, cắt phụt ở đỉnh `ピーク切り` cấm bôi vĩ thanh bảo tàng/đám tang) + giọng `VOICEVOX:青山龍星` Jet-Cut `1.24–1.26x` (`0.05/0.14s`) + sáo trúc `owner-flute-1-long.mp3` (`volume 0.65–0.70`) + câu hỏi thảo luận (`？`) cuối Caption.
- **Kênh 2 — ĐÃ CHỐT KHÓA CỨNG 4 TRỤ `700+` ĐỀ TÀI + PYTHON TELEMETRY/AUDIO-SPECTRUM HUD + KHUNG `"style": "kagaku"` v3.0 SAFE-ZONE (`26/12/2026`)**: Xem trọn bộ đặc tả & Ngân hàng 30 đề tài cover triệu view tại [`docs/KENH-02-KAGAKU.md`](docs/KENH-02-KAGAKU.md) — Xoay vòng **4 trụ bất hủ (`0%` phụ thuộc thời sự, `0%` tờ rơi phòng chống thiên tai)**: **① Giả định Vật lý & Hành tinh Cực Đoan (`35%` · `もしもの科学検証`)**, **② Bí ẩn Vũ trụ & Trái Đất Khoa học Chưa Giải Mã (`30%` · `宇宙の未解明ミステリー`)**, **③ Âm thanh thật của Vũ trụ & Hành tinh Cực Đoan NASA ghi lại (`20%` · `NASA観測ファイル`)**, **④ Thí nghiệm Tử thần & Sự cố Vũ trụ Có thật (`15%` · `禁断の科学実験`)**; khóa thời lượng **`>= 490` chữ & `>= 620` mora (`68–75s` @ `1.24–1.26x` `VOICEVOX:青山龍星`)**, câu đanh gọn `<= 46` chữ, kết bài bằng **Twist vật lý / Câu hỏi bẫy sinh tồn** (cấm cứng câu khuyên `点検してください / 備えこそが / 携帯トイレ`); khung HUD Safe-Zone `KAGAKU_SAFE_CX = 486` (`x <= 888 < 920`, `y = 188..1452 < 1480`) với phụ đề `60px` tách ưu tiên tại dấu phẩy `、`, hỗ trợ lớp Python HUD `scenes[*].kagaku` (đồng hồ mili-giây + `×1/8 スロー`, vòng sóng âm Neon 64 cột `spectrum`, vòng ngắm vật lý nét đứt `callout`), `>= 55%` đại cảnh AI `9:16` + `>= 3` tư liệu khoa học thật (`>= 2` clip `video:` thật của NASA/Wikimedia, hòa mờ biên vũ trụ mượt `0%` vạch kẻ trắng `2px`).
- **Kênh 3 — ĐÃ CHỐT KHÓA CỨNG 4 TRỤ `600+` ĐỀ TÀI (GIẤC NGỦ × TỶ LỆ NAM/NỮ + NÃO BỘ + TỰ TEST 3 GIÂY) + 5 LUẬT KỊCH BẢN `@stream1886` `7.7M` + KHUNG `"style": "jintai"` v3.0 SAFE-ZONE (`26/12/2026`)**: Xem trọn bộ đặc tả & Ngân hàng 30 đề tài cover triệu view tại [`docs/KENH-03-JINTAI.md`](docs/KENH-03-JINTAI.md) — Nâng cấp theo nguyên văn kịch bản `@stream1886` (`7.7M` / `27.6K shares` 墜落睡眠 × tỷ lệ Nam/Nữ), `@buzzskeleton` (`4.4M`) & `@zatsugaku_brain` (`2.0M`); bộ 5 dấu xanh y sinh (`睡眠と男女の科学 / 脳と睡眠の謎 / 体の不思議チェック / 人体の衝撃科学 / 体内ミクロ科学`); khóa **5 luật kịch bản viral** (`>= 490` chữ & `>= 620` mora = `68–76s` @ `1.24–1.26x` `VOICEVOX:青山龍星`, mở `0.0s` đảo ngược ngộ nhận `実は / 〜ではなく / 勘違い`, bắt buộc `>= 2` con số/tỷ lệ sinh lý thật như `女性20% vs 男性5%・5人に1人`, câu gọn `<= 46` chữ, kết bài bằng câu tự kiểm tra hoặc tag người thân `あなた / 身近に…人がいたら / パートナー`, cấm cứng hook mềm `〜たことはありませんか` & cấm kết thơ mộng/tờ rơi y tế `規則正しい生活を`); khung Safe-Zone `cx = 486` (`x <= 888 < 920`, `y = 188..1452 < 1480`) đồng bộ cả HUD, vòng ngắm sinh trắc `scenes[*].jintai`, phụ đề `60px` lẫn sơ đồ `jintai_zu` (`x = 44..888 < 920`); chặn tự động ảnh mèo/chó/Wellcome/soi màng nhĩ/nền trắng `.svg`.
- **Kênh 4 (`@koshitsu_kioku`) — ĐÃ CHỐT KHÓA CỨNG 3 TRỤ `550+` LOÀI + 5 LUẬT KỊCH BẢN CÀ KHỊA KANSAI `@animal_lovers2310` `8.3M` + KHUNG `"style": "yasei"` v3.0 SAFE-ZONE (`26/12/2026`)**: Xem trọn bộ đặc tả & Ngân hàng 30 đề tài cover triệu view tại [`docs/KENH-04-YASEI.md`](docs/KENH-04-YASEI.md) — Nâng cấp theo nguyên văn `@animal_lovers2310` (`8.3M` マンボウ · `8.2M` シマエナガ), `@animal.okiri` (`6.8M` · `5.1M` ダイオウイカ) & `@gok.animal` (`1.8M` 冥界の巨大クラゲ); bộ 3 dấu (`深海モンスター図鑑 / 野生と深海の謎 / 生き物の衝撃科学`); khóa **5 luật kịch bản viral** (mở `0.0s` bằng mệnh đề tương phản `〜くせに / 〜かわいいが / 実は〜`, `>= 2` con số kích thước/vật lý cực đoan để làm bàn đạp, `>= 5` câu `"yellow": true` ngắn đanh `<= 38` chữ trong đó **`>= 4` câu bắt buộc mang đúng từ khóa cà khịa Kansai `〜やん！ / 〜やろ！ / 〜へん / 〜すぎ / バグ`**, tự tăng `speedScale ×1.05 & intonation 1.18`, câu cuối bắt buộc là `"yellow": true` cắt vòng lặp và cấm kết bài bảo vệ môi trường kiểu SGK, tổng `>= 490` chữ & `>= 620` mora = `68–76s`); khung `news/yasei.py` v3.0 Safe-Zone (`cx = 486`, `x <= 890 < 920`, `y = 184..1464 < 1480`); bắt buộc `>= 8` clip `video:` thật NOAA/MBARI/Wikimedia.
- **Kênh 5 (`@user3583451029447`) — ĐÃ CHỐT KHÓA CỨNG CHUẨN `@akamen_money` × `@burugori_official` (`Dark Money Cinema v2.5` + 5 LUẬT KỊCH BẢN TOÁN TIỀN MẶT · `26/12/2026`)**: Xem trọn bộ đặc tả & Ngân hàng 30 đề tài cover viral tại [`docs/KENH-05-URA-MONEY.md`](docs/KENH-05-URA-MONEY.md) — **`クロメン｜裏マネー学`**: Khóa **5 luật kịch bản viral** theo nguyên văn `@burugori_official` (`551K` Gクラス · `544.7K` たこ焼き屋 · `451.6K` 廃タイヤ) & `@akamen_money` (`42.8%` save ratio): mở `0.00s` lạnh lùng trực diện (cấm `見たことはないだろうか / ご存じだろうか`), kể theo **nhân vật hành động cụ thể** (`社長 / 富豪 / 店 / 税務署`) kèm **`>= 3` phép tính tiền Yên / `%` cụ thể** (`1500万円 → 税金500万円 → 1300万円`), cấm cứng bài giảng tư duy self-help rỗng (`モチベーション / ポジティブ思考`) & cấm thuật ngữ kế toán (`減価償却 / 損金算入 / B2B`), bắt buộc cú lật `"bw_red"` giữa bài + kết lạnh kiểu `KUROMEN` (`>= 15` câu `<= 46` chữ, `>= 490` chữ & `>= 620` mora = `68–76s` @ `1.20–1.24x`); `>= 22` tranh AI `9:16` (`KUROMEN` + `Gray Mannequin`), Biển Hook `0.00s` Vàng/Đỏ Đô + **Biển Chủ Đề 2 Tầng Đỏ–Đen ghim đỉnh thân bài (`y = 187..332, x < 915`)** + phụ đề `MPLUS1p-Black` ở `y = 1365, x < 915`.
- **Kênh 6 (`@anohi_showa12`) — ĐÃ CHỐT KHÓA CỨNG 4 TRỤ HOÀI NIỆM SHŌWA & BUBBLE `1955–1995` (`600+` ĐỀ TÀI, `0%` WW2) + 5 LUẬT KỊCH BẢN `@heisei_revengers` `534K` + KHUNG `"style": "showa_cinema"` v3.0 SAFE-ZONE (`26/12/2026`)**: Xem trọn bộ đặc tả & Ngân hàng 30 đề tài cover viral tại [`docs/KENH-06-SHOWA-CINEMA.md`](docs/KENH-06-SHOWA-CINEMA.md) — Nâng cấp theo nguyên văn `@heisei_revengers` (`534.3K` `01:33` 昭和の良かったこと · `479.2K` 昭和のお葬式5選 · `305.8K` 修学旅行7選); bộ 4 dấu (`昭和レトロ / 昭和の常識 / 昭和の学校 / バブル時代`), tường lửa `0%` Thế chiến 2 (thuộc Kênh 1); khóa **5 luật kịch bản viral** (mở `0.0s` chạm thẳng nút ký ức `もう一度味わいたい / 今じゃ考えられない / 昭和の〜`, nhịp `5選` mảnh ký ức giác quan dồn dập kèm `>= 2` mốc giá tiền/niên đại thật như `20円・100円・8%`, **cấm chèn từ nguyên SGK khô khan `語源は… / 統計によると`**, câu `<= 46` chữ, tổng `>= 490` chữ & `>= 620` mora = `67–76s`, kết câu hỏi gợi ký ức thế hệ `〜ありましたか？ / 覚えていますか？`); khung `showa_cinema` v3.0 Safe-Zone (`cx = 486, x <= 888 < 920, y = 192..1447 < 1480`) tự tô Vàng `#ffd966` & Đỏ `#ff5c5c` trên `>= 65%` tranh AI Kodachrome `9:16`.
- **Kênh 7 — ĐÃ CHỐT KHÓA CỨNG 3 TRỤ Ô TÔ TAY LÁI PHẢI NHẬT, BẰNG LÁI & TIỀN ĐIỆN GIA DỤNG + 5 LUẬT KỊCH BẢN `@ensutoking` `7.5M` + KHUNG `"style": "okane"` v3.0 SAFE-ZONE (`26/12/2026`)**: Xem trọn bộ đặc tả & Ngân hàng 30 đề tài cover triệu view tại [`docs/KENH-07-OKANE.md`](docs/KENH-07-OKANE.md) — Nâng cấp theo nguyên văn `@ensutoking` (`7.5M` 覆面パトカー · `7.3M` & `96.8K saves` A/Cボタン · `3.8M` 黄色センターライン · `3.1M` 免許証右端の数字); khóa **5 luật kịch bản viral** (`0.0s` đúng 1 câu dọa mất tiền/phản trực giác `<= 46` chữ + lao thẳng vào `第3位 / 1つ目 / 結論から` ở `~4.8s`, giọng người lớn khẩn cấp chuẩn `@ensutoking` **`〜んです / 〜なんですよね / で、ここからが重要なんですけど / 解決策はズバリ… / ぜひ覚えておいてください`** `>= 3` câu, bắt buộc cú phá ngộ nhận `実は〜 / ガセネタ / 間違い` + con số thiệt hại/mức phạt thật + lời kêu gọi `保存 / チェック / コメント欄で教えてください`, tổng `>= 490` chữ & `>= 620` mora = `67–75s` @ `1.24–1.26x`); khung `news/okane.py` v3.0 Safe-Zone `OKANE_SAFE_CX = 486` (`x < 892 < 920, y = 184..1450 < 1480`), chặn tự động ảnh táp-lô tay lái trái (`Left-hand drive`) & ổ cắm 220V ngoại quốc (`Schuko / Europlug / NEMA`).
- **Kênh 8 (`@user5522168588157`) — ĐÃ CHỐT KHÓA CỨNG 3 TRỤ ẨM THỰC VẬT GIÁ, ĐỜI SỐNG & LUẬT NGẦM EDO + 5 LUẬT KỊCH BẢN `@edotimetravelno2` `1.3M` + KHUNG `"style": "edo"` v3.0 SAFE-ZONE (`26/12/2026`)**: Xem trọn bộ đặc tả & Ngân hàng 30 đề tài cover triệu view tại [`docs/KENH-08-EDO.md`](docs/KENH-08-EDO.md) — Kết hợp `#221` (`28.9%` full-watch) với nguyên văn `@edotimetravelno2` (`1.3M` `01:00` 江戸っ子最強つまみ3選 · `1.1M` `01:03` 朝食3選); bộ 4 dấu (`江戸の食と物価 / 江戸の暮らし / 江戸の裏知識 / 江戸秘録`); khóa **5 luật kịch bản viral** (mở `0.0s` `"quote": true` `<= 46` chữ, bài `…選` hỗ trợ cả **`一つ目は → 二つ目は → 三つ目は`** lẫn `第3位 → 第1位`, giọng phóng sự điện ảnh **`常体 (〜だった / 〜ていた / 〜のである)`** giàu chi tiết khói bếp/mùi vị — chặn cứng lối kể SGK lặp `> 75%` đuôi `〜ました/〜でした`, bắt buộc `>= 2` con số quy đổi vật giá/đơn vị Edo như `4文＝約100円・1日5合`, khép bằng cú tương phản ấm áp kiểu `高級料理なんていらない… / 焼き魚も卵焼きもない。それでも…`, tổng `>= 490` chữ & `>= 620` mora = `68–76s` @ `1.22–1.26x`); khung `edo` v3.0 Safe-Zone `cx = 486` (`x <= 888 < 920, y = 188..1452 < 1480`) trên cả HUD, phụ đề nâng trên thẻ **`【江戸史料】`** lẫn sơ đồ `kurashi` / `chizu` / `kazu` (`x = 44..888 < 920`).
- **Kênh 12 (`@kazoku_kenko_1`) — ĐÃ CHỐT KHÓA CỨNG CHUẨN `@kano_kotoba` v2.0**: Xem trọn bộ tại [`docs/KENH-12-KOTOBA.md`](docs/KENH-12-KOTOBA.md) — **Tiếng lòng Thầm kín Vợ Chồng & Tâm lý Nam Nữ Hiện đại `TOP 5`** (`0%` tản văn dạy đời ông bà già U70; **Poster Hook `0.0s` 3 tầng `masthead` Trắng/Đỏ/`TOP5` cỡ đại không hộp nền** + mồi khóa chân `特に第1位は…` ngay giây thứ `3`; đếm ngược `第5位 → 第1位` mỗi câu `<= 32 ký tự`; `100%` `file:` AI tả thực `9:16` **khóa đồng nhất 1 nhân vật `32–48 tuổi` bối cảnh căn hộ/nhà phố Nhật hiện đại** xuyên suốt `15–18` cảnh; hộp chữ Gothic `MPLUS1p-Black` `64px` nâng lên tầm mắt `y=1075` bật nét tức thì `0%` karaoke xám mờ + **tự động tô Đỏ `#ff3b3b` / Vàng `#ffd43b` cụm từ sát thương ngay trong câu Trắng**; giọng nữ `aivis:まお/おちつき` tốc độ nhanh `1.18–1.24x` trên BGM căng thẳng tâm lý `kagaku-scifi-tension.mp3`; Caption giấu `第1位` + hỏi gõ con số `何個当てはまった？数字だけでコメント教えて👇`).

## 22/12/2026: Chốt Cứng Phân Bổ Tranh AI 9:16 & Giọng Đọc Cho Đủ 14/14 Kênh (3 Nhóm A–B–C, Khóa Tự Động `ai_fleet_problems`)
Từ ngày **22/12/2026** (chốt trực tiếp của chủ kênh để chấm dứt vĩnh viễn tình trạng nhầm luật bỏ tranh AI sang ảnh Wikimedia rác — ưu tiên cao nhất):
- **Phân nhóm cứng 14/14 kênh (khóa tự động trong `news/custom.py`)**:
  1. **Nhóm A — 100% Tranh AI 9:16 Độc Bản (`0%` ảnh Wikimedia):**
     - **Kênh 5 (ura)**: 100% `file:` tranh `Dark Money Cinema` 2D Nhật Bản `9:16` khóa Host IP `KUROMEN` & `Gray Mannequin` ([`docs/KENH-05-URA-MONEY.md`](docs/KENH-05-URA-MONEY.md)).
     - **Kênh 12 (kotoba)**: 100% `file:` tranh AI 9:16 tả thực tự nhiên (`v3.2-deplastic`) khóa đồng nhất 1 nhân vật vợ/chồng Nhật hiện đại `32–48 tuổi` ([`docs/KENH-12-KOTOBA.md`](docs/KENH-12-KOTOBA.md)) + **BẮT BUỘC khai báo "speaker": "aivis:まお/おちつき"** (giọng nữ cảm xúc AivisSpeech ở `speed: 1.18–1.24`; nghiêm cấm để trống rơi về giọng nam VOICEVOX:青山龍星).
     - **Kênh 13 (otona)**: 100% `file:` tranh AI 9:16 tả thực tự nhiên (`v3.2-deplastic`) đời sống người Nhật tuổi 50–60+.
  2. **Nhóm B — Chủ Lực Tranh AI 9:16 làm xương sống (8 kênh: K02, K03, K06, K07, K08, K09, K10, K11):**
     - Tuyệt đối không bao giờ được bỏ bộ tranh AI của 8 kênh này để thay bằng ảnh Wikimedia. Tỷ lệ `file:` tranh/clip AI 9:16 tối thiểu bắt buộc:
       - **K06 (showa_cinema)**: Hook `0.0s` là AI + **>= 65%** `file:` AI gia đình/ký ức Shōwa (chỉ xen 2–4 ảnh tàu/đồ vật Nhật thật 100%).
       - **K02 (kagaku)**: **>= 55%** `file:` đại cảnh thảm họa Tokyo/Nhật Bản AI VFX 9:16 + >= 4 clip NASA/khoa học thật.
       - **K03 (jintai)**: Hook `0.0s` là AI + **>= 55%** `file:` người Nhật / giải phẫu kính 3D AI 9:16 + sơ đồ jintai_zu (cấm sơ đồ nền trắng cắt chữ mép phải / hình clipart).
       - **K07 (okane)**: **>= 50%** `file:` AI 9:16 thiết kế riêng đúng ô tô tay lái phải Nhật / ổ cắm dẹt 100V Nhật (cấm lấy ổ điện/lò vi sóng/dây điện Âu–Mỹ–Liên Xô).
       - **K09 (shoku)**: **>= 45%** `file:` AI/clip căn bếp & món ăn Nhật + ảnh món Nhật thật + bảng dinh dưỡng.
       - **K10 (jinja)**: **>= 35%** `file:` AI nghi thức/thánh địa Thần đạo + ảnh chụp đúng ngôi đền Nhật đang kể.
       - **K11 (`tabi`)**: **>= 35%** `file:` AI mặt cắt kỹ thuật tàu/máy bay + video/ảnh Shinkansen & hàng không thật.
       - **K08 (edo)**: **>= 30%** `file:` AI nét khắc gỗ phục dựng đời sống dân thường Edo + >= 1 sơ đồ kiroku_zu (chữ rõ tương phản cao) + tranh Ukiyo-e / bảo tàng Edo thật.
  3. **Nhóm C — Tư liệu thật / Video thật / Bản đồ vệ tinh chuyên biệt (3 kênh: K01, K04, K14):**
     - **K01 (`"style": "magazine"` Safe-Zone — [`docs/KENH-01-KOSHITSU-REKISHI.md`](docs/KENH-01-KOSHITSU-REKISHI.md))**: `100%` ảnh chân dung, kiến trúc, hiện vật & phim tư liệu lịch sử thật Cận hiện đại Nhật Bản (`0%` ảnh AI, `0%` Chiến Quốc) trên khung tuần san nền trắng `"magazine"` chuẩn Safe-Zone (`y=190..1464, x<=912`), mở `0.0s` bằng `「quote」` + giọng Nam trầm `青山龍星` `1.18–1.24x` + BGM sáo trúc `owner-flute-1-long.mp3` / piano cổ điển.
     - **K04 (yasei)**: >= 85% video động vật hoang dã & sinh vật biển thật chuyển động, không lặp trùng cùng 1 clip trong bài.
     - **K14 (chiri)**: Bản đồ vệ tinh 国土地理院 (GSI) tô mảng màu tỉnh + ảnh thực địa Nhật 100% (kiểm tra hộp nhãn bản đồ không chạm thanh tiêu đề vàng trên đỉnh).
## 21/12/2026: Luật Sắt Giữ Tranh AI `9:16` Tả Thực Tự Nhiên (`v3.2-deplastic`) & Cấm Tuyệt Đối Ảnh Wikimedia Rác / Ngoại Quốc / Sai Địa Danh
Từ ngày **21/12/2026** (chốt trực tiếp của chủ kênh sau khi kiểm tra 28 video Đợt 1 & Đợt 2 — ưu tiên cao nhất):
- **Nguyên tắc cốt lõi bất di bất dịch (*"ảnh nào không có thì dùng ảnh AI, vẫn giữ tranh AI đấy, không thể làm hình ảnh một cách vớ vẩn như thế được"*)**:
  1. **Giữ và bắt buộc dùng Tranh AI `9:16` đúng từng câu đọc** (đi qua pipeline tự nhiên `v3.2-deplastic`: hạt phim `35mm` hữu cơ trong `tools/cinema_vfx.py`, tắt `CodeFormer` nhựa trên mặt AI & giảm `Real-ESRGAN MIX=0.38` trong `news/enhance.py`):
     - **Kênh Tâm lý Vợ chồng & Gia đình (`K12 kotoba`), Tâm lý 50+ (`K13 otona`), Manga 2D Xã hội (`K05 ura`)**: **CẤM TUYỆT ĐỐI** xóa tranh AI nhân vật/gia đình Nhật để thay bằng ảnh Wikimedia ngẫu nhiên. Khóa cứng tự động trong `news/custom.py`: `ura` bắt buộc **`100%` `file:` manga 2D**; `kotoba` bắt buộc **Hook `0.0s` + `100%` `file:` tranh AI vợ chồng/nam nữ Nhật `32–48 tuổi` `9:16`**; `otona` bắt buộc **Hook `0.0s` + `>= 75%` `file:` tranh AI đời sống 50+ Nhật `9:16`**.
     - **Trên toàn bộ 14 kênh**: Chỉ dùng ảnh/video Wikimedia Commons khi tư liệu đó **đúng 100% bối cảnh Nhật Bản, đúng nhân vật – vật thể – màu sắc – địa danh – niên đại và sạch watermark**. Bất kỳ cảnh nào Wikimedia **KHÔNG có tư liệu Nhật khớp 100%** (cảnh con người/cảm xúc Shōwa `K06`, chi tiết cơ thể/thuốc `K03`, nội thất xe tay lái phải Nhật `K07`, nghi thức đền chùa cụ thể `K10`, thảm họa giả định tại Nhật `K02`, phục dựng đời sống dân thường Edo `K08`...) → **BẮT BUỘC tạo và dùng Tranh AI `9:16` thiết kế riêng cho đúng câu đọc đó (`file:`)**, tuyệt đối không nhặt ảnh Âu/Mỹ/Phi hay ảnh sai địa danh đắp tạm!
  2. **Cấm gài `"trial": true` trên kịch bản sản xuất & Khóa tự động bộ lọc `pick_metadata_problems` + `ocr_guard`**:
     - Mọi kịch bản sản xuất (`date >= 2026-12-23`, tên file không phải mẫu thử `*-thu-* / *-test-* / mau-*`) bị `news/custom.py` chặn cứng nếu đặt `"trial": true` nhằm lách cổng kiểm duyệt.
     - `found_pictures()` và `tools/review_picks.py` tự động chặn ảnh ngoại quốc trên kênh bối cảnh Nhật (Mỹ/White House/Memphis/911, Anh/Ireland/Wellcome, Đức/Autobahn/Köln, Thụy Điển/Stockholm, Hà Lan/Ý, Uganda, Tajikistan...), chặn lấy cổng đỏ `伏見稲荷` đắp vào bài `伊勢神宮` / `出雲大社`, chặn lấy vỉ thuốc trầm cảm `Paroxetine` cho bài thuốc đau đầu, và quét `news/ocr_guard.py` chặn URL watermark (`www.i-ise.com`...) cùng thẻ tiếng Anh bảo tàng phương Tây.
     - **Cấm tin mù `[auto-pick] 1-1`**: Trước khi xuất bản bất kỳ video nào, bắt buộc chạy `tools/review_picks.py` và mở xem trực tiếp từng trang `review-*.jpg` + `stills/sheet.jpg` bằng mắt để đối chiếu hình với lời đọc.
  3. **Chuẩn Edit & Ngắt Từ Tiếng Nhật (`news/jp_wrap.py`) trên Toàn Bộ 6 Renderer**:
     - Cả 6 bộ dựng (`news/render.py`, `news/kotoba.py`, `news/yasei.py`, `news/okane.py`, `news/chiri.py`, `news/ura.py`) đi qua `news/jp_wrap.py` để không bao giờ cắt vụn từ kana (`きのこ`, `たくあん`), động từ/từ ghép (`切り替える`, `吸い込む`, `冷やしたり`, `落とす`, `滑り止め`), hậu tố (`子どもたち`, `90年前`) hay xé đôi cụm ngoặc kép `「…」` sang 2 thẻ phụ đề.
     - `news/okane.py` + `okane_problems`: Cấm vẽ vòng tròn/mũi tên đỏ đè lên thẻ sơ đồ chữ vẽ bằng code (`zu_*` / `kiroku_zu`).
     - `news/chiri.py`: Dòng ghi nguồn góc dưới tự động thu gọn trong `x = 40..916`, không tràn vào cột nút TikTok bên phải.
     - `news/ura.py`: Phụ đề chữ đỏ dùng viền mực đen sắc nét trực tiếp quanh thân chữ đỏ tươi (không vẽ viền kem ăn lẹm làm rỗng ruột chữ Hán nhiều nét).

## 19/12/2026: Đại Tu Toàn Diện `Cinema Visual Engine v3.0` + Quy Hoạch Chủ Đề Mới & Kịch Bản Bản Xứ `脱AI・放送台本` Cho Đủ 14/14 Kênh
Từ ngày **19/12/2026** (ưu tiên cao nhất, thắng mọi dòng lịch sử cũ bên dưới):
- **Kiến trúc Kịch bản Linh Hoạt & Chống Mùi Dịch AI (`脱AI・放送台本`)**:
  - Mỗi kênh sở hữu **4 lối kể linh hoạt** tùy chất liệu câu chuyện (không ép mọi video vào một khuôn `NG4選` hay `6つの言葉` độc đạo).
  - **Cấm tuyệt đối văn dịch tiếng Anh & đuôi luận văn AI** (`文字どおりの`, `単なる〜ではなく`, `過言ではない`, `究極の省エネを実現`, `〜記憶を静かに伝えているのです`, `何よりの証なのです`, `気づいただろうか`, `〜笑顔で生きられるのだ`, bị chặn tự động bởi `ai_prose_problems`). Ngắt nhịp thở ngắn `12–42 chữ` đan xen `体言止め` và từ thuần Nhật `和語`; luôn chạy kiểm tra phát âm kana của `VOICEVOX` / `AivisSpeech` để khóa `"say"` chuẩn 100%.
- **Bộ Dựng Hình & Âm Thanh `Cinema Visual Engine v3.0` (Nhóm 1 & Nhóm 2 GPU Studio)**:
  - **2-Layer 3D Parallax + Xóa phông ống kính Bokeh (`RMBG-1.4` + `LaMa Inpainting` + `Depth-Anything-V2` trong `news/depth.py`)**: Tách vật thể tiền cảnh + AI tự vẽ bù nền, tăng biên độ chuyển động không bao giờ kéo giãn viền.
  - **Phục chế mặt lịch sử (`CodeFormer ONNX` `fidelity=0.78`) + Làm nét chuẩn `2K` (`Real-ESRGAN x4`, `SMALL=1200, LONGEST=2560` trong `news/enhance.py`)** + **Nội suy khung hình mượt AI (`RIFE v4.9` trong `news/rife.py`)** xóa sổ clip tư liệu giật cục hay đứng hình cuối.
  - **Đồ họa chữ C++ `Skia` (`news/skia_text.py`) + Nhòe chuyển động quang học `Optical Zoom/Whip Motion-Blur` + Bộ hậu kỳ sống 30fps `tools/cinema_vfx.py`** (`steam` hơi nóng bếp/trà, `komorebi` nắng bụi Shōwa/đền chùa, `bio_pulse` xung sáng giải phẫu 3D, `handheld_breath`, `rain_glass`, `ash_storm`) + Bitrate xuất bản **`11 Mbps` (`CRF 18` NVENC)**.
  - **Bàn trộn phát thanh `FFmpeg Sidechain Auto-Ducking` + `NHK Broadcast Warm Voice EQ`** + hỗ trợ song song **`VOICEVOX:青山龍星`** (mặc định) và **`AivisSpeech 1.3.1` (`Style-Bert-VITS2`, `"speaker": "aivis:<tên>/<style>"`)**.
  - **HAI LỆNH CẤM VĨNH VIỄN TRÊN TOÀN BỘ 14 KÊNH**: ① **CẤM VĨNH VIỄN** mọi thanh tiến trình chia đoạn / thanh chạy từng đoạn (`segmented progress bar`); ② **CẤM VĨNH VIỄN** mọi tiếng bịch / tiếng nổ trầm SFX (`BOOM`, `PING`, `HIT`) và nhạc nền có nhịp trống / tim đập (`heartbeat sub-bass`).
- **Định vị Mới Chuẩn Hóa 14/14 Kênh (0% Trùng Lặp)**:
  - **Kênh 1 (ĐÃ CHỐT `25/12/2026` — xem [`docs/KENH-01-KOSHITSU-REKISHI.md`](docs/KENH-01-KOSHITSU-REKISHI.md))**: Thiên hoàng, Chính trường Shōwa & Những quyết định cứu nước Nhật Cận hiện đại (`5` mỏ `850+` bài: Hoàng gia `25%` + GHQ `25%` + Cứu người WW2 `20%` + Ngoại giao ân nghĩa `15%` + Thủ tướng/Chính khách Shōwa `15%`, dấu `皇室の物語 / 皇室秘話 / 昭和の秘話 / 近代史秘話`, `0%` Chiến Quốc, `100%` tư liệu thật trên khung trắng `"magazine"` Safe-Zone `y=190..1464, x<=912`, mở `0.0s` bằng `「quote」`).
  - **Kênh 2**: Khoa học Thảm họa, Khí hậu Cực đoan & Giả định Sinh tồn Nước Nhật – Vũ trụ (`kagaku` Full-bleed `9:16` 30fps).
  - **Kênh 3**: Khoa học Cơ thể Người & Bí ẩn Sinh học Toàn diện từ đầu tới chân (`jintai` + đồ họa giải phẫu kính 3D phát sáng `透明3D人体CG` 30fps).
  - **Kênh 4**: Thế giới Động vật Hoang dã, Mãnh thú, Côn trùng & Biển sâu (`yasei` Video-First + văn nói bình dân × cà khịa Kansai đồng nhất).
  - **Kênh 5**: Bóc trần Cơ chế Ngầm Tiền bạc – Thuế/BHXH – Nhân sự Công sở – Ngân hàng/Nhà đất Nhật (`ura` Manga 2D khóa nhân vật, gỡ bỏ câu sáo ngữ ép buộc `本当に怖いのはここからだ`).
  - **Kênh 6**: Hoài niệm & Chuyện Lạ Đời Sống Shōwa – Thời Bong Bóng `1955–1995` (nhường trọn WW2 cho Kênh 1; khung tràn viền mới `showa_cinema` màu phim Kodachrome ấm áp, `#昭和 #昭和レトロ #バブル #懐かしい`).
  - **Kênh 7**: Mẹo Ô tô (tay lái bên phải chuẩn Nhật), Gia dụng & Đời sống "Không biết là mất tiền oan" (`okane`, hỗ trợ cả `赤丸1点解剖` lẫn `ランキング`).
  - **Kênh 8**: Góc khuất Đời sống, Vật giá, Luật ngầm & Sự thật Edo – Chiến Quốc (`edo`, mở gai góc chuẩn `#221` + phục dựng Edo tả thực & tranh Ukiyo-e 3D Parallax).
  - **Kênh 9**: Bí mật Thực phẩm, Nhãn Siêu thị & Mẹo Ẩm thực Căn Bếp Nhật (`shoku` + hơi nóng `湯気` 30fps, cấm mẹo hiển nhiên & cấm clip bếp Tây).
  - **Kênh 10**: Thánh địa Cấm kỵ (`禁足地`), Bí ẩn Đền Chùa & Nguồn gốc Phong tục – Lễ nghi Quan Hôn Tang Tế Nhật Bản (`jinja` + `木漏れ日` 30fps).
  - **Kênh 11**: Bí mật Tàu Shinkansen/Đường sắt, Máy bay, Siêu du thuyền, Khách sạn & Chuyện lạ Thế giới (`tabi` + đồ họa thước đo kỹ thuật trực quan).
  - **Kênh 12 (ĐÃ KHÓA CỨNG `24/12/2026` — xem [`docs/KENH-12-KOTOBA.md`](docs/KENH-12-KOTOBA.md))**: Tiếng lòng Thầm kín Vợ Chồng & Tâm lý Nam Nữ Hiện đại `TOP 5` (`kotoba` v2.0 chuẩn `@kano_kotoba`: Poster Hook `0.0s` 3 dòng Trắng/Đỏ/`TOP5`, mồi `第1位` ở giây `3`, AI tả thực `9:16` khóa 1 nhân vật `32–48 tuổi` hiện đại + hộp Gothic `64px` ở `y=1075` highlight Đỏ/Vàng ngay trong câu Trắng, giọng nữ `aivis:まお/おちつき` `1.20x`, `#夫婦 #夫婦関係 #恋愛心理学 #本音`).
  - **Kênh 13**: Tâm lý học Đọc Vị Hành Vi Xã Hội & Nghệ Thuật Sống Độc Lập Thanh Thản Tuổi 50+ (0% đụng chuyện gia đình K12; khung mới `otona` cảnh đời thường Nhật 50+ tĩnh tại `9:16` 30fps thay cho hình người que `neon`, giọng tri kỷ `〜です・〜ます`, `#心理学 #人間関係 #50代 #生き方`).
  - **Kênh 14**: Bí ẩn Bản đồ, Ranh giới 47 Tỉnh thành & Ảo giác Địa lý Nhật – Thế giới (`chiri`, nhường sóng thần cho Kênh 2, bỏ đuôi văn trữ tình AI).

## 16/12/2026: Chốt Chính Thức Đủ 14/14 Kênh Vận Hành (`1..14`)
Từ ngày **16/12/2026** (ưu tiên cao nhất, thắng mọi dòng lịch sử cũ bên dưới):
- **Antigravity** phụ trách 100% quy trình khép kín (nghiên cứu đề tài cho khán giả Nhật **`35–75+`**, viết kịch bản, đo phát âm & thời lượng `> 61 s` bằng `VOICEVOX:青山龍星` qua `tools/readings.py`, tự tìm ảnh/video/bản đồ/neon, dựng song song trên GitHub Actions hoặc máy dựng, soi từng khung hình và bàn giao). Claude đã nghỉ hẳn.
- Toàn bộ **14/14 kênh đang chạy** (hồi sinh **Kênh `11`** với ngách **`Du lịch – Phương tiện & Thế giới`** khung `tabi` và hồi sinh **Kênh `3`** với ngách **`Cơ thể người & Não bộ`** khung `jintai` từ `16/12/2026`, `RETIRED = set()`) được gộp 100% về kho duy nhất **`maihaianh2911-bit/japan-news-video-factory`** (`FOCUS = {1..14}`).

### Bảng Đặc Tả 14/14 Kênh Đang Chạy (`python tools/video_issue.py --list`)

| # | Tài khoản | Nhãn Phiếu (`tools/video_issue.py`) | Khung (`style`) | Kiến trúc Kịch bản & Hình ảnh (Khán giả Nhật `35–75+`, 0% trùng chủ đề) |
| :---: | :--- | :--- | :---: | :--- |
| **1** | `@user9702932172765` (Chủ lực RPM cao) | `1. Hoàng gia Nhật & Thiên hoàng` | `magazine` ([`KENH-01`](docs/KENH-01-KOSHITSU-REKISHI.md)) | **Thiên Hoàng, Chính Trường Shōwa & Những Quyết Định Cứu Nước Nhật Cận Hiện Đại (`明治〜昭和・戦後`, 5 mỏ `850+` bài — `0%` Chiến Quốc, chốt `25/12/2026`)**: Xoay vòng 5 mỏ bất hủ (Hoàng gia `25%` · Đấu trí GHQ `25%` · Quyết định cứu người thời chiến `20%` · Ngoại giao ân nghĩa `15%` · Thủ tướng/Chính khách Shōwa `15%`), bộ 6 dấu đỏ (`皇室の物語 / 皇室秘話 / 令和の皇室 / 皇室の話題 / 昭和の秘話 / 近代史秘話`) trên khung trắng `"magazine"` chuẩn Safe-Zone (`1080×1000` ảnh trên, dấu đỏ `y=190`, chữ đen/đỏ + phụ đề + `quote` lớn trong `y=1026..1450, x<=912`); mở `0.0s` bằng `「quote」`, `13–17` ảnh/phim tư liệu thật (`0%` AI), giọng `青山龍星` `1.18–1.24x` + sáo trúc `owner-flute-1-long.mp3` / piano cổ điển + câu hỏi thảo luận (`？`) cuối Caption. |
| **2** | `@user5586506705404` (`101K` view gốc) | `2. Khoa học Vũ trụ & Trái Đất` | `kagaku` v3.0 ([`KENH-02`](docs/KENH-02-KAGAKU.md)) | **Khoa học Vũ trụ, Bí ẩn Hành tinh & Giả định Vật lý Cực Đoan (`4` trụ `700+` bài — chốt `26/12/2026`)**: Xoay vòng 4 trụ (**① `もしもの科学検証` `35%`**, **② `宇宙の未解明ミステリー` `30%`**, **③ `NASA観測ファイル` âm thanh vũ trụ & ngoại hành tinh `20%`**, **④ `禁断の科学実験` `15%`**); khóa `>= 490` chữ & `>= 620` mora (`68–75s` @ `1.25x` `青山龍星`), kết Twist/Bẫy vật lý (cấm văn khuyên phòng灾); khung Safe-Zone `cx=486` (`x<=888, y=188..1452`), phụ đề `60px` tách theo dấu phẩy + Python Telemetry/Audio-Spectrum HUD, `>= 55%` AI `9:16` + `>= 3` tư liệu NASA/khoa học thật (`>= 2` clip `video:` thật hòa mờ biên vũ trụ) + BGM `kagaku-scifi-tension.mp3`. |
| **3** | *(Hồi sinh 16/12/2026)* | `3. Cơ thể người & Não bộ` | `jintai` v3.0 ([`KENH-03`](docs/KENH-03-JINTAI.md)) | **人体・脳・睡眠と男女のウラ科学 (`4` trụ `600+` bài — chốt `26/12/2026` chuẩn `@stream1886` `7.7M` · `@buzzskeleton` `4.4M` · `@zatsugaku_brain` `2.0M`)**: Bộ 5 dấu (`睡眠と男女の科学 / 脳と睡眠の謎 / 体の不思議チェック / 人体の衝撃科学 / 体内ミクロ科学`), `0%` trùng thực phẩm K9 & tâm lý K13; khóa `>= 490` chữ & `>= 620` mora (`68–76s` @ `1.25x` `青山龍星`), câu `<= 46` chữ, cấm hook mềm `〜たことはありませんか` & kết thơ mộng AI; khung Safe-Zone `cx=486` (`x<=888, y=188..1452`) + sơ đồ `jintai_zu` (`x=44..888 < 920`) + `>= 55%` AI `9:16` giải phẫu kính 3D phát sáng + vòng ngắm `scenes[*].jintai` (`circle`/`tag`). |
| **4** | `@koshitsu_kioku` (`53.2K`, đổi tên/bio JP chuẩn) | `4. Động vật & Sinh vật Biển sâu` | `yasei` v3.0 ([`KENH-04`](docs/KENH-04-YASEI.md)) | **深海モンスター・おもしろ動物の裏図鑑 (`3` trụ `550+` loài — chốt `26/12/2026` chuẩn `@animal_lovers2310` `8.3M` · `@animal.okiri` `6.8M` · `@gok.animal` `1.8M`)**: Bộ 3 dấu (`深海モンスター図鑑 / 野生と深海の謎 / 生き物の衝撃科学`), mở `0.0s` tương phản (`〜くせに / 〜かわいいが`), `>= 5` câu Vàng cà khịa Kansai (tăng `speedScale ×1.05, intonation 1.18`), khóa `>= 490` chữ & `>= 620` mora (`68–76s` @ `1.25x`); nền đen `#000000` + cửa sổ Video thật `1080×880` (`y=382..1262`, bắt buộc `>= 8` clip `video:` thật NOAA/MBARI/Wikimedia, cấm ghép `.jpg->.mp4`) + Trắng/Cyan trên (`y=280`) & Vàng `#ffe600` dưới (`y=1364`, `x<=890 < 920, y<=1464 < 1480` 100% Safe-Zone). |
| **5** | `@user3583451029447` (`14K` view gốc) | `5. Quy luật ngầm Xã hội & Tiền bạc` | `ura` v2.5 ([`KENH-05`](docs/KENH-05-URA-MONEY.md)) | **`クロメン｜裏マネー学` (`Dark Money Cinema v2.5`, chốt `26/12/2026` chuẩn `@akamen_money` × `@burugori_official` `551K`)**: Bóc trần cơ chế đồng tiền, tài sản giới chủ (`Gクラス 4年落ち`), kinh doanh ngược đời (`廃タイヤ`, `コインパーキング`) & cửa tiệm kỳ lạ (`謎のたこ焼き屋`); khóa `>= 490` chữ & `>= 620` mora (`68–76s` @ `1.22x`), `>= 22` tranh AI `9:16` (`KUROMEN` + `Gray Mannequin`), cú lật `"bw_red"`, Biển Hook `0.00s` Vàng/Đỏ Đô + **Biển Chủ Đề 2 Tầng Đỏ–Đen ghim đỉnh thân bài (`y=187..332, x<915`)** + phụ đề `MPLUS1p-Black` 1/3 dưới (`y=1365, x<915`). |
| **6** | `@anohi_showa12` (`25.9K`) | `6. Hoài niệm Shōwa & Bong Bóng` | `showa_cinema` v3.0 ([`KENH-06`](docs/KENH-06-SHOWA-CINEMA.md)) | **昭和レトロ・バブル時代の記憶 (`1955–1995`, `4` trụ `600+` bài — chốt `26/12/2026` chuẩn `@heisei_revengers` `534K`, `0%` WW2)**: Bộ 4 dấu (`昭和レトロ / 昭和の常識 / 昭和の学校 / バブル時代`), khóa `>= 490` chữ & `>= 620` mora (`68–76s` @ `1.22x` `青山龍星`), kết câu hỏi gợi ký ức thế hệ; `>= 65%` tranh AI Kodachrome `9:16` 30fps + dấu đỏ, `era`, `masthead` & hộp Mincho `y=1320` bật nét tức thì tự tô Vàng `#ffd966`/Đỏ `#ff5c5c` gọn trong Safe-Zone `cx=486` (`x<=888 < 920`). |
| **7** | *(Chưa nhảy RPM)* | `7. Mẹo Ô tô & Đời sống` | `okane` v3.0 ([`KENH-07`](docs/KENH-07-OKANE.md)) | **暮らし・車・電気代の損しない裏ワザ (`3` trụ `550+` bài — chốt `26/12/2026` chuẩn `@ensutoking` `8.3M` · `7.3M` `96.8K` saves)**: Khóa `>= 490` chữ & `>= 620` mora (`67–75s` @ `1.25x`), giọng người lớn khẩn cấp `〜んです / 〜なんですよね / で、ここからが重要なんですけど` (`>= 3` câu) + cú phá ngộ nhận `実は〜 / ガセネタ` + lệnh `保存 / コメント欄で教えてください`; Cảnh 1 (`0.0–4.6s`) full `1080×1920` chữ nổ 3–5 tầng tự né vòng/mũi tên đỏ → Thân bài `1080×1350` đáy đen + phụ đề 3 màu Đỏ–Vàng–Trắng tại `y=1015` khóa trục Safe-Zone `cx=486` (`x<892 < 920`), chặn cứng ảnh xe tay lái trái/ổ cắm 220V ngoại quốc. |
| **8** | `user5522168588157` (`11.3K`, `#221` `8.9K` view · `28.9%` full watch) | `8. Giai thoại Edo – Chiến Quốc` | `edo` v3.0 ([`KENH-08`](docs/KENH-08-EDO.md)) | **江戸の食と物価・暮らし・江戸戦国秘録 (`3` trụ `650+` bài — chốt `26/12/2026` chuẩn `#221` × `@edotimetravelno2` `1.3M`)**: Bộ 4 dấu (`江戸の食と物価 / 江戸の暮らし / 江戸の裏知識 / 江戸秘録`), khóa `>= 490` chữ & `>= 620` mora (`68–76s` @ `1.24x`), bài `…選` hỗ trợ `一つ目は→二つ目は→三つ目は` + giọng phóng sự `常体 (〜だった / 〜のである)` + `>= 2` quy đổi `文/両/合 → 円` (chặn `>75%` đuôi SGK `〜ました`); khung Safe-Zone `cx=486` (`x<=888 < 920`) cho HUD, phụ đề `60px` nâng trên thẻ `【江戸史料】` (`y=1394..1452, x<=860`) và toàn bộ sơ đồ `kurashi`/`chizu`/`kazu` (`x=44..888 < 920`). |
| **9** | *(Chưa nhảy RPM, `#228` `10.7%` vs `#239` `2.9%` full watch)* | `9. Thực phẩm & Sức khỏe` | `shoku` | **食と健康の裏知識** (nâng cấp phá điểm gãy `0:02` & vực `Completion Rate` ngày 16/12/2026): Soi nhãn thành phần siêu thị, phụ gia & ăn đúng sống thọ tuổi `40–75+` (**chỉ nêu danh mục chung** như `コーヒーフレッシュ`, `加糖の飲むヨーグルト`, `菓子パン` — **CẤM 100% tên thương hiệu & bao bì lộ logo hãng**). **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` B-roll thực phẩm chuyển động + hiện ngay Tiêu đề lớn `MPLUSRounded1c-ExtraBold` trên lớp `shoku_shade` + Câu Hook `"quote": true` (`#ffb703`, `<= 46 chữ`, 0s rào đón)**; bài `…選` bắt buộc đếm ngược **`第4位/第3位 → 第1位`**, cắt **`>= 15–18` cảnh (`>= 45–55%` Video `.mp4` B-roll + ảnh hàng Nhật không trùng lặp, `"enhance": true`)** + thẻ TV **`【原材料チェック】`** `28–36px` 1–2 dòng sát đáy. |
| **10** | *(Chưa nhảy RPM, `#229` `17.1%` full watch · `7.3%` tim vs `#240` `4.4%`)* | `10. Đền chùa & Lễ nghi Nhật` | `jinja` | **神社・風習と日本の禁忌** (dấu `神社の作法` / `日本の禁忌` / `神社の裏知識`, nâng cấp ngày 16/12/2026): Phép tắc đi lễ đền Thần đạo (`鳥居`, `参道`, `手水舎`, `賽銭`, `お守り`), ngày tốt xấu & lễ nghi truyền thống. **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` 4K đền chùa chuyển động + hiện ngay Tiêu đề lớn `ShipporiMinchoB1-ExtraBold` sơn son thếp vàng (`#ffcf56`) trên lớp gỗ bách `jinja_shade` + Câu Hook `"quote": true` (`<= 46 chữ`, 0s rào đón)**; bài `…選` bắt buộc đếm ngược **`第4位/第3位 → 第1位`**, khóa từ điển `"say"` Thần đạo chuẩn NHK (`手水舎 → ちょうずや`...), nhạc sáo trúc `owner-flute-1-long.mp3`, cắt **`>= 15–18` cảnh (`>= 40–50%` Video `.mp4` B-roll + ảnh 4K `"enhance": true`)** + thẻ **`【正しい作法】`** `28–36px` 1–2 dòng sát đáy. |
| **11** | *(Hồi sinh 16/12/2026)* | `11. Du lịch – Phương tiện & Thế giới` | `tabi` | **旅と乗り物・世界の衝撃雑学** (dấu `旅と乗り物の裏知識` / `世界の衝撃雑学` / `ホテルと空港の謎`, hồi sinh ngày 16/12/2026 theo mẫu `@MKITJP` · `@koku_zatugaku` · `@kuruuzudaisuki` · `@naruhodo_chiri`): Khóa 3 trụ **① Máy bay, Sân bay & Siêu du thuyền** + **② Khách sạn, Nhà ga & Công trình dịch chuyển kỳ dị** + **③ Vùng cấm Hộ chiếu Nhật & Luật lạ Du lịch Thế giới** (0% đụng ô tô K7, 0% bản đồ tỉnh lẻ K14, cấm slide cảnh đẹp thuần du lịch). **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` 4K chuyển động + Tiêu đề lớn `MPLUS1p-Black` trên nền xanh biển đêm `tabi_shade` + Câu Hook `"quote": true` (`#ffd166`, `<= 46 chữ`, 0s câu mồi)**; bài `…選` đếm ngược **`第4位/第3位 → 第1位`**, cắt **`>= 15–18` cảnh (`>= 45–55%` Video `.mp4` + ảnh thật Commons `"enhance": true`)** + thẻ **`【現地データ】`** sát đáy & vòng/mũi tên đỏ `"tabi"` tùy chọn. |
| **12** | `@kazoku_kenko_1` (`10.7K`) | `12. Tâm lý Vợ chồng & Gia đình` | `kotoba` v2.0 ([`KENH-12`](docs/KENH-12-KOTOBA.md)) | **夫婦・男女の本音雑学 `TOP 5` (ĐẠI TU KHÓA CỨNG `24/12/2026` chuẩn `@kano_kotoba` `553K–922K` view)**: Đánh thẳng nỗi bất an & tiếng lòng thầm kín của vợ chồng/nam nữ Nhật `30–55 tuổi` (`0%` tản văn dạy đời U70). **Frame `0.0s` & `cover.jpg` nổ Poster Hook 3 tầng `masthead` (`夫が一瞬で冷める / 妻の行動 / TOP5`, Trắng + Đỏ + `TOP5` Đỏ `96px` không hộp nền)** + mồi khóa `特に第1位は…` ở giây `3`; đếm ngược **`第5位 → 第1位`** (`<= 32 chữ/thẻ`, 3 nhịp Hành động → Tiếng lòng `「…」` → Hậu quả). **`100%` `file:` AI tả thực `9:16` khóa đồng nhất 1 nhân vật `32–48 tuổi` trong nhà/chung cư Nhật hiện đại (`15–18` cảnh)** + **hộp tối nâng lên tầm mắt `y=1075` chữ Gothic `MPLUS1p-Black` `64px` bật nét tức thì, tự highlight Đỏ `#ff3b3b` / Vàng `#ffd43b` ngay trong câu Trắng** + giọng nữ `aivis:まお/おちつき` (`speed: 1.18–1.24`) + BGM tâm lý `kagaku-scifi-tension.mp3` + Caption giấu `#1` kích gõ số `👇`. |
| **13** | (`11K` psych/royal, chưa nhảy RPM) | `13. Tâm lý người trưởng thành` | `otona` | **大人の人間心理・静かな生き方** (`news/kotoba.py`, nâng cấp sang `otona` từ `19/12/2026`, thay cho khung `neon` người que cũ): Tâm lý học đọc vị hành vi xã giao & nghệ thuật sống độc lập thanh thản tuổi `50–60+` (`0%` trùng hôn nhân K12); `100%` tranh AI tả thực `9:16` đời sống Nhật 50+ tĩnh tại + tiêu đề & hộp chữ `Shippori Mincho` tại `y=1210`, nhạc `bach-prelude-c-warm.mp3`. |
| **14** | `@inochi_no_ketsudan` (`11.8K`, chưa nhảy RPM) | `14. Bí ẩn Bản đồ & Địa lý` | `chiri` | **衝撃地図・生存と境界の謎** (`news/chiri.py`, nâng cấp Hướng 1 ngày 15/12/2026): Đề tài bản đồ **Sốc / Sinh tồn – Thiên tai / Nghịch lý ai cũng biết** (`speed: 1.18–1.22`, cấm câu mở *「日本の地図をよく見ると…」*). **Ngay `0.0 s` bắt buộc hiện bản đồ tô mảng màu kẹo tương phản cực rực + viền trắng sắc nét trên biển xanh cô-ban + vòng tâm chấn đỏ khổng lồ (`1分` / `7つの県` / `❌`) + cú slam-zoom `1.6 s` đầu** (cấm mở `0.0 s` bằng ảnh vệ tinh xám trơn). |

### Quy chuẩn Hình ảnh & Âm thanh Bắt buộc trên Toàn bộ 14 Kênh
- **Âm thanh chuẩn phát sóng đồng nhất `-9.3 dB` trên cả 14 kênh**: Giọng `VOICEVOX:青山龍星` to, dày, rõ (`"voice": 2.4`, `mean_volume ~ -9.2 đến -9.6 dB`, `amix=normalize=0` để nhạc nền không bao giờ dìm tiếng đọc). Cả `news/render.py`, `news/talk.py`, `news/chiri.py`, `news/neon.py` và `news/ura.py` đều dùng chung bộ khuếch đại + `alimiter` của `render.loudness()`.
- **Cấm khung hộp chữ đặc che giữa ảnh/video & CẤM VIDEO TOÀN CHỮ (`Wall of Text`)**:
  1. Trên các kênh hình ảnh thực địa/vũ trụ/cơ thể người/thiên nhiên/đền chùa/du lịch/giấy tờ/tranh cổ (`K2, K3, K4, K7, K8, K9, K10, K11`), tuyệt đối không đặt hộp nền đặc đè lên trung tâm bức ảnh — dùng chữ viền đôi đậm sắc nét ở mép trên/dưới + dải tóm tắt mảnh (`evidence`) sát đáy (`y=1726`), và không phóng nắp hộp/nhãn chữ sản phẩm đè sát dưới tiêu đề trên cùng. (Riêng **Kênh 5 `ura`** vẽ tranh truyện tranh full `9:16` không thanh tiêu đề và dùng phụ đề Mincho giữa ngực `y ~ 1140` theo chuẩn `makotosan1.2`; **Kênh 12 `kotoba` v2.0** đặt mặt nhân vật ở nửa trên `y = 220..860` và hộp tối gọn bán trong suốt ở `y = 1075` theo chuẩn `@kano_kotoba`).
  2. **Cấm tuyệt đối dựng video dạng toàn chữ xếp chồng (`Wall of Text`) trên Kênh 12**: Khán giả mỏi mắt và lướt bỏ ngay nếu màn hình chỉ có hộp chữ nhỏ cuộn chồng lên nhau không có nhân vật/bối cảnh. Mọi video Kênh 12 bắt buộc dựng theo chuẩn `kotoba` v2.0 ([`docs/KENH-12-KOTOBA.md`](docs/KENH-12-KOTOBA.md)): toàn màn hình `9:16` nhân vật Nhật hiện đại `32–48 tuổi` rõ mặt ở nửa trên và từng thẻ chữ Gothic `64px` ngắn đanh `<= 32 chữ` ở `y = 1075`.
- **Bước Bắt Buộc Sau Khi Viết Nháp Mọi Kịch Bản — Tự Đóng Vai Người Nhật Soi Điểm Lướt Bỏ (`離脱ポイント自己検閲`, chốt 15/12/2026)**:
  Trước khi đo `tools/readings.py` hay đi tìm ảnh, **BẮT BUỘC** đọc lại từng câu từ giây `0` đến giây cuối dưới góc nhìn **1 khán giả Nhật `35–75+` đang cầm điện thoại lướt TikTok rất thiếu kiên nhẫn**, tự trả lời thẳng *"Nếu mình là người Nhật, đọc đến đúng câu nào mình sẽ chán và vuốt bỏ?"* — hễ dính 1 trong 4 điểm rơi sau phải cắt/viết lại ngay lập tức:
  1. **Điểm rơi `0 – 5 s` (Rào đón nói điều hiển nhiên)**: Mọi câu dẫn nước lã kiểu *"Bằng lái xe ai cũng để trong ví..."*, *"Nhìn kỹ bản đồ nước Nhật..."* kéo dài quá giây thứ `5` mà chưa vào mục 1 hoặc xung đột chính → **Chặt bỏ 100%, vào thẳng `第5位` / `第3位` / `1つ目` / biến cố ngay giây `4–5`**.
  2. **Điểm rơi `10 – 25 s` ("Tưởng gì, chuyện này người Nhật nào chả biết")**: Mục đầu tiên quá cũ hoặc quá dễ đoán với người sống ở Nhật lâu năm → **Đẩy ngay chi tiết ngược đời / con số ít người Nhật ngờ tới lên đầu**.
  3. **Điểm rơi `25 – 45 s` (Giọng sách giáo khoa / Wikipedia làm tụt nhịp giữa bài)**: 2–3 câu liên tiếp chỉ liệt kê năm tháng, chức danh hoặc giải thích khô cứng → **Thay bằng phép so sánh đời thường, lời thoại trực tiếp `「…」` hoặc câu nhận xét ngắn sắc bén**.
  4. **Điểm rơi `45 – 63 s` (Lộ hết kết quả sớm, 15 giây cuối rao giảng đạo lý sáo rỗng)**: Hết cái hay từ giây `45` rồi nói lời khuyên chung chung làm gãy tỷ lệ xem hết bài (`Completion Rate`) → **Giấu miếng đắt nhất (`第1位` / cú lật kèo / mẹo phạt tiền `ちなみに…`) ở `10–15 s` cuối và cắt dứt khoát ngay khi vừa dứt câu đinh**.
- **Cấm câu mồi thừa sau tiêu đề & Khớp số liệu Tiêu đề – Nội dung**: Sau câu mở đầu danh sách (`…4選` / `…6つの言葉` / `TOP5`), vào thẳng `1つ目` / `第3位` / `第5位` ngay giây thứ `4–5`. Con số ở tiêu đề/câu đầu và phần thân bài phải khớp tuyệt đối (tránh lệch kiểu đầu bài `約3000万円`, thân bài `約2800万円`), đồng thời ghi `"say"` chuẩn giọng phát thanh viên NHK cho các từ đa âm (`県境 → けんざかい`, `手水舎 → ちょうずや`, `植物油 → しょくぶつゆ`).
- **Bộ Luật Chống Lặp Lỗi Hình Ảnh & Bố Cục (Đúc kết sau đợt quét 15 video ngày 14/12/2026 — bắt buộc kiểm tra 100% trước khi xuất bản)**:
  1. **Luật Hình Hook `0.0 s` — Ai Nhìn Cũng Nhận Ra Ngay & Rõ Mặt (Chốt 15/12/2026, áp dụng đồng bộ như Kênh 1 trên toàn bộ các kênh) & Cấm dùng trùng ảnh gốc**:
     - Giây `0.0` (`Scene 1, Picture 1`) **BẮT BUỘC** phải là hình ảnh **ai nhìn vào cũng nhận ra ngay trong 0.2 giây**: với mọi bài có nhân vật/con người (`Kênh 1, 5, 6, 8, 12`) bắt buộc mở bằng **chân dung/cận cảnh rõ mặt (`rõ mặt`)** của nhân vật chính hoặc cảnh nhân vật cận mặt đúng hành động câu hook; với **Kênh 4 (`yasei` — Động vật & Biển sâu)** **BẮT BUỘC 100% mở `0.0 s` bằng VIDEO `.mp4` chuyển động thật** cận mặt / hành động kỳ lạ nhất của sinh vật (cấm mở `0.0 s` bằng ảnh tĩnh, chữ hook đặt thấp `y=1405` không che mặt thú); với các kênh vật thể/khoa học/cơ thể người/đời sống/du lịch (`Kênh 2, 3, 7, 9, 10, 11`) bắt buộc mở bằng **Video `.mp4` chuyển động hoặc cận cảnh bộ phận/vật thể biểu tượng quen thuộc nhất với người Nhật** (bàn tay trong nước, não bộ phát sáng, `お守り`, `年金手帳`, `メロンパン`, máy bay đáp sát đường băng, siêu du thuyền, hành tinh phun cột nước...), cấm dùng biểu đồ cắt chữ tiếng Anh ở mép khung.
     - Tuyệt đối không dùng trùng 1 ảnh hoặc 1 đoạn cắt 2 lần (kể cả bản tô màu và bản đen trắng/cắt cúp của cùng 1 bức ảnh gốc).
  2. **Xác thực 100% danh tính, địa danh & quốc gia qua `find/index.json` (`tools/review_picks.py`)**: Bắt buộc đọc `title` + `page` URL của từng ảnh trước khi duyệt:
     - Cấm nhìn thumbnail chọn nhầm anh em Hoàng tộc (`秩父宮雍仁親王` vs `昭和天皇`), nhầm tướng lĩnh (`武藤章` vs `杉山元`), nhầm niên đại nội các, hoặc nhầm loài sinh vật (`シロフクロウ` vs loài cú khác).
     - Cấm lấy ảnh kệ siêu thị nước ngoài (`99 Ranch Market` Mỹ...) minh họa cho hàng siêu thị Nhật, và cấm lấy ảnh sông/địa phương khác (`秋川`, `富山`...) gắn nhãn cho địa danh đang kể (`熊野川`, `広島`).
     - Cấm chiếu cảnh nhà/chùa/cổng trống từ xa khi lời đọc đang tả cảnh người thân hoặc nhân vật cảm xúc, và hạn chế giữ 2 ảnh mặt tiền cùng 1 tòa nhà quá 5 giây.
  3. **Khớp đúng động tác, biểu cảm & logic phủ định của câu đọc**: Nói *"bỏ mũ cúi đầu"* không chiếu ảnh đang đội mũ; nói *"khóc sụp xuống"* cấm dùng ảnh cười tươi vẫy tay; nói *"ban đầu tuyệt đối chưa được vẽ mặt"* thì tranh AI phải để mặt búp bê trắng trơn chưa có mắt miệng.
  4. **Độ phân giải tối thiểu & Cấm tuyệt đối watermark chìm**: Chỉ chọn ảnh có cạnh ngắn `>= 480 px` và cạnh dài `>= 640 px` (cấm phóng ảnh thumbnail web nhỏ gây vỡ hạt mờ nhòe trên khung `1080x1920`, cấm `close-up` sát vào ảnh báo in cũ làm lộ hạt tram `halftone`); soi kỹ vùng nền sáng để loại bỏ 100% ảnh bài báo dính lưới watermark chìm (`PIXTA`, `Shutterstock`, `Getty`, `iStock`...) và cấm cắt clip đài truyền hình Nhật hiện đại.
  5. **Soi khung hình từng giây trên bản `.mp4` (Đầu – Giữa – Cuối mỗi cảnh)**:
     - Với ảnh chân dung dọc có vương miện (`ティアラ`), mũ quân phục, tai thú hoặc đầu người cao: bắt buộc đặt `"focus": [0.5, 0.0]`–`[0.5, 0.25]` (hoặc `"fit": "contain"`) để không bao giờ xén mất đỉnh vương miện/đỉnh đầu/tai thú; cấm đặt `push-in` vào khe giữa 2 người làm xén nửa mặt cả hai bên mép trái/phải.
     - Với mọi đoạn cắt `video:`: bắt buộc trích xuất kiểm tra đủ **3 mốc Đầu – Giữa – Cuối** của khoảng `[start, start + seconds]` để không bao giờ lọt cú chuyển cảnh (`scene cut`) sẵn có trong video gốc nhảy sang cảnh phi hành gia chụp selfie, bảng chữ tiêu đề tàu lặn hay MC trường quay.
     - Bố cục chữ & bản đồ không chồng đè: thẻ năm `era` của `kiroku` nằm dưới tiêu đề `KIROKU_TOP` (`y=344`); nhãn địa danh của `tools/kiroku_zu.py` và `news/chiri.py` luôn giữ trong vùng an toàn `y = 325–1315` và tự tách chống đè hộp chữ (`placed_boxes`).
- **Bộ lọc Chống Gậy & Bảo Vệ RPM Tuyệt Đối cho Kênh 1 (Tài khoản chủ lực RPM cao)** — áp dụng bắt buộc cho mọi bài Thiên hoàng / Thế chiến 2 / Hoàng thất:
  1. **Loại bỏ hẳn đề tài nổ súng ám sát / máu me**: Không làm các vụ nổ súng, ném bom ám sát trực diện nguyên thủ (như `虎ノ門事件`, `桜田門事件`) vì rất nhạy cảm với AI quét bạo lực cực đoan tại Nhật.
  2. **Từ vựng sạch chuẩn đài NHK (Cấm từ khóa đỏ dễ ăn gậy/tắt kiếm tiền)**: Tuyệt đối không dùng các từ `暗殺`, `銃撃`, `虐殺`, `殺戮`, `死体`, `血まみれ`, `焼けただれた`, `処刑`, `自決`, `自殺`, `洗脳` trong cả lời đọc, chữ trên hình lẫn caption. Thay bằng cách diễn đạt trang trọng: `命を落とした` / `犠牲になった人々`, `焼け野原となった街`, `傷を負った人々`, `長い抑留生活`.
  3. **Cấm kích động thù hằn quốc gia (`Hate Speech`) & cấm cổ súy chiến tranh**: Không dùng lời lẽ mạt sát/quy kết ác ý theo quốc tịch (Mỹ, Nga/Liên Xô, Trung Quốc...); nêu dự đoán của GHQ hay bối cảnh lịch sử bằng giọng sử liệu trung lập điềm tĩnh (như bài `MacArthur 87,5K`), và luôn đặt Thiên hoàng ở góc nhìn **phản đối chiến tranh – xót thương dân chúng – cầu nguyện hòa bình (`平和への祈り`)**.
  4. **Hình ảnh sạch 100%**: Cấm tuyệt đối ảnh thi thể, vết bỏng/thương tích nặng, cảnh hành quyết, súng chĩa vào người, hoặc biểu tượng phát xít (`ハーケンクロイツ`). Chỉ dùng ảnh chân dung lịch sử trang nghiêm, phòng họp Hoàng cung, tàu cập cảng, người dân vẫy chào.
- **Quy chuẩn Hashtag Chuẩn TikTok Nhật (Chốt tối 14/12/2026 — Cấm bịa tag hẹp, cấm `#shorts`)**:
  - Mỗi video chỉ dùng **`5–6` hashtag**: gồm **`4` hashtag chung lưu lượng lớn cố định theo kênh** (huấn luyện tệp đề xuất của kênh) + **`1–2` hashtag riêng thật ngắn gọn của bài đó** (tên nhân vật chính hoặc từ khóa lõi phổ biến).
  - **Cấm tuyệt đối** nhét tên con dấu khung hình (`#皇室の物語`, `#皇室秘話`, `#昭和の物語`, `#昔ばなし裏録`, `#野生と深海の謎`, `#人体の衝撃科学`, `#脳と睡眠の謎`, `#体の不思議チェック`, `#人体データ`, `#原材料チェック`, `#旅と乗り物の裏知識`, `#世界の衝撃雑学`, `#ホテルと空港の謎`, `#現地データ`), cụm từ tự chế không ai tìm (`#地図ミステリー`, `#大人の学び`, `#家族の物語`, `#全国巡幸`, `#昭和52年`) và `#shorts`.
  - **Bộ 4 Hashtag Chung Cố Định của 14 Kênh**:
    - **Kênh 1** (`Hoàng gia & Thiên hoàng`): `#皇室 #天皇 #歴史 #日本` (+ 1–2 tag riêng, vd `#昭和天皇 #広島` / `#愛子さま #雅子さま`)
    - **Kênh 2** (`Vũ trụ & Trái Đất`): `#宇宙 #科学 #雑学 #地球` (+ 1–2 tag riêng, vd `#NASA #月`)
    - **Kênh 3** (`Cơ thể người & Não bộ`): `#雑学 #人体 #科学 #豆知識` (+ 1–2 tag riêng, vd `#睡眠 #脳科学` / `#体の不思議`)
    - **Kênh 4** (`Động vật & Sinh vật Biển sâu`): `#生き物 #動物 #深海 #雑学` (+ 1–2 tag riêng, vd `#ヒグマ #タコ` / `#シャチ`)
    - **Kênh 5** (`Quy luật ngầm Xã hội & Tiền bạc`): `#お金 #社会 #雑学 #働き方` (+ 1–2 tag riêng, vd `#税金 #人生`)
    - **Kênh 6** (`Thế chiến 2`): `#歴史 #日本史 #昭和 #雑学` (+ 1–2 tag riêng, vd `#太平洋戦争 #京都`)
    - **Kênh 7** (`Mẹo Ô tô/Bằng lái, Tiền điện & Luật Đời sống`): `#雑学 #ライフハック #知らないと損 #暮らし` (+ 1–2 tag riêng, vd `#車 #運転免許証` / `#電気代`)
    - **Kênh 8** (`Edo – Chiến Quốc`): `#歴史 #日本史 #雑学 #江戸時代` (+ 1–2 tag riêng, vd `#島流し`)
    - **Kênh 9** (`Thực phẩm & Sức khỏe`): `#健康 #食事 #雑学 #暮らし` (+ 1–2 tag riêng, vd `#スーパー #添加物`)
    - **Kênh 10** (`Đền chùa & Lễ nghi`): `#神社 #開運 #雑学 #日本` (+ 1–2 tag riêng, vd `#参拝 #初詣`)
    - **Kênh 11** (`Du lịch – Phương tiện & Thế giới`): `#雑学 #旅行 #海外 #豆知識` (+ 1–2 tag riêng, vd `#飛行機 #空港` / `#豪華客船 #ホテル`)
    - **Kênh 12** (`Tâm lý Vợ chồng & Gia đình` — `@kano_kotoba` v2.0): `#夫婦 #夫婦関係 #恋愛心理学 #本音` (+ 1–2 tag riêng, vd `#あるある #旦那` / `#妻の本音`)
    - **Kênh 13** (`Tâm lý trưởng thành`): `#心理学 #人間関係 #言葉 #名言` (+ 1–2 tag riêng, vd `#50代 #生き方`)
    - **Kênh 14** (`Bản đồ & Địa lý`): `#地理 #地図 #雑学 #日本` (+ 1–2 tag riêng, vd `#九州 #南海トラフ`)

### Luật Riêng Kênh 1 (`Navy-Gold Archival Infographic` — `1. Thiên hoàng & Hậu trường Quyền lực Cận hiện đại`, ĐẠI TU KHÓA CỨNG `24/12/2026` — Đọc đầy đủ [`docs/KENH-01-KOSHITSU-REKISHI.md`](docs/KENH-01-KOSHITSU-REKISHI.md))
1. **Phạm vi Đề tài (0% Chiến Quốc, 0% Tiểu sử Wikipedia dàn trải)**:
   - Chỉ làm **Thiên hoàng & Hoàng thất (`明治・大正・昭和・平成・令和`) + Hậu trường quyền lực, quyết định sinh tử & đối thoại phòng kín lịch sử – chính trường Cận hiện đại Nhật Bản** (Minh Trị – Thế chiến 2 – GHQ/Hậu chiến – Chính trường Shōwa/Heisei). **CẤM 100% Chiến Quốc (`戦国`) trên Kênh 1** (Chiến Quốc làm ở kênh riêng).
2. **Phương pháp Kịch bản 4 Nhịp (`65–78 giây` / `330–390 chữ`, 4 Khuôn Xoay vòng A–B–C–D)**:
   - Mở thẳng từ **hồi ký / nhật ký / thực lục thật** (`〇〇の回想では…`, `『昭和天皇実録』によれば…`), cắt đúng **1 tình huống khó xử về thứ bậc / tuổi tác / tiền lệ trong phòng kín** → **1 câu chốt ngắn đanh (`3–12 chữ`)** → **Cầu giữ chân giữa bài bằng Hộp câu hỏi mở** (`相談した相手は？` / `反対したのは誰？`) dẫn sang cuộc chạm mặt thứ 2 → **Kết bằng 1 nét mặt / ánh mắt nhớ mãi hàng chục năm sau** (cấm câu kết dạy đời; chỗ nào hồi ký chỉ ghi đại ý phải dẫn thận trọng `〜という意味の返事をしたそうです`, cấm bịa thoại).
3. **Kiến trúc Hình ảnh `Navy-Gold Archival Infographic` (`100%` ảnh & phim tư liệu thật, `0%` ảnh AI) + Chống CLT + Trần Chữ `<= 50 ký tự`**:
   - **3 tầng**: Header (`▍` Tag nguồn `<= 14 chữ` + Tiêu đề 2 dòng Mincho Trắng/Vàng `6–9 chữ/dòng`, đổi `8–11 lần/bài`) + Sân khấu Giữa xoay vòng **4 loại Card** (① 2 nhân vật + mũi tên vàng `───►`, ② 1 nhân vật + dãy chấm thứ bậc `●●●●🟡`, ③ Hộp thoại đè ảnh chỉ ghi `Tên + ・・・・・・`, ④ Cảnh tư liệu toàn màn hình + Hộp câu hỏi giữa bài) + Hộp phụ đề dưới có vạch đứng vàng `▍` (`9–18 chữ/nhịp`, cắt nhanh `2.0–2.8s`).
   - **Khoán cứng trần chữ `<= 50 ký tự` toàn màn hình**: Trong Card giữa chỉ dùng từ khóa `2–6 chữ` (cấm chép câu dài vào Card, cấm 3 tầng lặp cùng 1 ý).
   - **Chống CLT tuyệt đối**: Cấm dùng 1 video stock nền chạy lặp; **đổi nền kiến trúc/văn kiện tư liệu mờ tối mỗi `6–9s`** (pan/zoom ngược chiều tiền cảnh) + **xen `35%` cảnh tư liệu/phim lịch sử thật bung toàn màn hình phá khung cố định** + chân dung trong Card luôn push-in mượt.
   - **Âm thanh**: Khóa cứng **Giọng Nam trầm** (`VOICEVOX:青山龍星`), tự ngắt nhịp ngắn **`0.25–0.35s`** (cấm ngắt dài `>= 0.6s`); nhạc ambient trầm nhỏ (`volume: 0.12–0.18`, **bỏ hẳn nhạc sáo cũ `owner-flute-1-long.mp3`**).

### Luật Riêng Kênh 2 (`style: "kagaku"` v3.0 — `2. Khoa học Vũ trụ & Trái Đất`, chốt khóa cứng `26/12/2026` tại [`docs/KENH-02-KAGAKU.md`](docs/KENH-02-KAGAKU.md))
1. **Định vị 4 Trụ Bất Hủ (`700+` bài, khóa tự động bởi `kagaku_problems` v3)**:
   - Xoay vòng **4 trụ triệu view**: **① Giả định Vật lý & Hành tinh Cực Đoan (`35%` · `もしもの科学検証`)**, **② Bí ẩn Vũ trụ & Trái Đất Khoa học Chưa Giải Mã (`30%` · `宇宙の未解明ミステリー`)**, **③ Âm thanh Thật của Vũ trụ & Hành tinh Cực Đoan NASA ghi lại (`20%` · `NASA観測ファイル`)**, **④ Thí nghiệm Tử thần & Sự cố Vũ trụ Có thật (`15%` · `禁断の科学実験`)** (hoặc dấu chung `宇宙と地球の科学`).
   - **Thời lượng kiếm tiền `>= 1 phút` & Nhịp câu**: Tổng chữ **`>= 490` ký tự & `>= 620` mora** (mục tiêu `540–600` chữ = `68–75s` ở `pace.speed: 1.22–1.28`, `line_pause <= 0.08`, `scene_pause <= 0.16`); `>= 6` cảnh, `>= 15` câu, Hook `0.0s` (`"quote": true`, `<= 44` chữ), câu thân bài `<= 46` chữ; **cấm cứng câu kết khuyên phòng chống thiên tai** (`点検してください`, `備えこそが`, `携帯トイレ`, `非常食`, `ハザードマップ`...).
2. **Khung Safe-Zone `KAGAKU_SAFE_CX = 486` (`x <= 888 < 920`, `y = 188..1452 < 1480`) & Python HUD (`news/render.py`)**:
   - Đỉnh: Huy hiệu con dấu `(36, 188)` + 1 dòng mốc `value` (`42–78px` tự co trên 1 dòng duy nhất, sửa dứt điểm lỗi nối vỡ nhãn ngắn `<= 4` chữ) + 1 dòng phụ đề Cyan `#7ef9ff` (`beat.headline`, `26–34px`) căn quanh `cx = 486`.
   - Giữa (`y = 432..1210` mở thoáng `100%`): Hỗ trợ lớp Python HUD `scenes[*].kagaku` gồm đồng hồ số mili-giây + `×1/8 スロー` (`0%` thanh tiến trình chia đoạn), vòng sóng âm Neon 64 cột (`"mode": "spectrum"`), và vòng ngắm vật lý nét đứt (`"callout"`).
   - Dưới: Khung kính tối Karaoke `MPLUS1p-Black` **`60px`** (Hook `62px`) căn `cx = 486` (`x = 111..861 < 920`, `y <= 1452 < 1480`), tách thẻ ưu tiên tại dấu phẩy `、` không xé từ tiếng Nhật, tự tô Vàng `#ffe14d` con số, đơn vị vật lý & `keywords`.
3. **Luật Hình Ảnh (`>= 55%` AI `9:16` + `>= 3` Tư Liệu Khoa Học Thật) & BGM (`kagaku-scifi-tension.mp3`)**:
   - `>= 16` cuts (`>= 3` chuyển cảnh `"flash"/"hard"/"zoom"/"dip"`), **`>= 55%` `file:` đại cảnh `9:16`** (`tools/kagaku_vfx.py` mặc định chạy `"cinema"` Parallax sạch, `render.py` không gán nhầm `zu_exact` lên clip AI) + **bắt buộc `>= 3` tư liệu khoa học thật không phải `file:` (trong đó `>= 2` clip `video:` thật của NASA/ESO/Wikimedia)**, chặn `.svg/.gif` & sơ đồ `.png` nền trắng; clip NASA `16:9` tự hòa mờ biên vào nền sao `#03060e` kèm 4 dấu góc ngắm Cyan (`0%` vạch kẻ trắng `2px`, `0%` SFX tiếng bịch).

### Luật Riêng Kênh 3 (`style: "jintai"` — `3. Cơ thể người & Não bộ`, hồi sinh 16/12/2026)
1. **Định vị 3 Trụ Xoay Vòng Cho Tệp Nhật `35–75+` (`0%` trùng 13 kênh còn lại)**:
   - **Gợi ý Tên hiển thị & Bio kênh tiếng Nhật**: **`人体と脳のウラ科学`** — *「お風呂で指がシワになる理由から睡眠・脳の不思議まで、思わず自分の体で試したくなる人体の裏科学を1分で解説🧬🧠」*.
   - **3 Trụ Đề tài Xoay Vòng (Kiểm chứng thực chiến từ `@毎日1分健康雑学` `2.0M`, `@wqta-manabiya` `8.6M`, `@eggtomato` `3.7M`, `@yukkuri_suugaku` `4.7M`, `@zot.toshidensetsu` `4.8M`)**:
     1. **Trụ 1 — Phản xạ Cơ thể Kỳ lạ & Tự Kiểm chứng Ngay Trên Tay/Mắt (`kicker: "体の不思議チェック"`)**: Lý do chỉ đầu ngón tay nhăn trong bồn tắm (`正中神経` + rãnh lốp đi mưa), sợi cơ gân cổ tay `長掌筋` 14% người Nhật đã tiến hóa biến mất, điểm mù võng mạc `盲点`, giật mình như rơi xuống vực khi vừa chợp mắt (`ジャーキング`), tiếng ù trong tai hay đốm trôi trước mắt (`飛蚊症`).
     2. **Trụ 2 — Bí ẩn Não bộ, Giấc ngủ, Ký ức & Giác quan (`kicker: "脳と睡眠の謎"`)**: Hiện tượng `分離脳` (hai bán cầu não có ý thức độc lập), cơ chế rửa độc não `グリンパティック系` khi ngủ sâu, bóng đè `金縛り`, tại sao não tự xóa ký ức trước 3 tuổi, tại sao nghe lại giọng ghi âm của chính mình lại thấy ghê (`骨伝導`).
     3. **Trụ 3 — Giới hạn Sinh học & Cơ chế Tự Vệ Sống Còn của Cơ thể (`kicker: "人体の衝撃科学"`)**: Cơ thể người chịu được cực hạn tới đâu, thứ tự các giác quan tắt dần (thính giác còn hoạt động đến phút cuối), phản xạ lặn `潜水反射` khi mặt chạm nước lạnh, cơn sốt `38.5℃` thực chất là vũ khí diệt virus của hệ miễn dịch.
   - **Tường lửa Chống Trùng Tuyệt Đối (`jintai_problems` chặn tự động)**:
     - **0% Thực phẩm siêu thị / Phụ gia / Nhãn nguyên liệu** (`スーパー`, `原材料`, `食品添加物`, `菓子パン`, `コーヒーフレッシュ`... thuộc độc quyền **Kênh 9 `shoku`**).
     - **0% Tâm lý giao tiếp xã hội / Câu nói cấm kỵ vợ chồng – con cái** (thuộc độc quyền **Kênh 13 `neon`**).
     - **0% Sinh vật hoang dã / Biển sâu** (thuộc **Kênh 4 `yasei`**) và **0% Thiên văn / Hành tinh** (thuộc **Kênh 2 `kagaku`**).
     - **Cấm tuyệt đối tuyên bố chữa khỏi bệnh nan y / bài thuốc thần kỳ** (`ガンが消える`, `絶対に治る`, `認知症が完治`...) để bảo vệ 100% an toàn chính sách Y tế TikTok/YouTube Nhật.
2. **Kiến trúc Kịch bản Chống Rơi `0:02` & Kích Thích Tự Thử (`62–68 s`, `speed: 1.22–1.24`, `line_pause: 0.05`, `scene_pause: 0.14`)**:
   - **Hook `0.0 s` (`Scene 1, Line 1`)**: Bắt buộc bật **`"quote": true`**, dài **`<= 46 ký tự`**, bẻ gãy ngay ngộ nhận phổ biến nhất về cơ thể trong 3 giây đầu (*vd:「お風呂で指がシワシワになる理由。実は『水を吸ったから』ではありません。」* — **CẤM TUYỆT ĐỐI** câu mở rề rà `人間の体には…`, `私たちの体には…`, `ご存じでしょうか`).
   - **Cầu giữ chân giữa bài (`20–40 s`)**: Bắt buộc gài 1 bằng chứng lâm sàng thật (năm/đại học/ca tổn thương thần kinh) hoặc 1 động tác khán giả có thể nhìn xuống bàn tay thử ngay lập tức (`今、自分の手首を見てみてください…`). Bài `…選` bắt buộc đếm ngược **`第4位/第3位 → 第1位`**. Cấm nhạc Satie u ám (dùng `bach-prelude-c-warm.mp3`).
3. **Luật Hình ảnh 4K Video-First & Bộ dựng `jintai_shade` + Sơ đồ `jintai_zu` + Vòng ngắm Sinh trắc (`news/render.py` + `tools/kiroku_zu.py`)**:
   - **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` chuyển động** (`video:` bàn tay dưới làn nước, đồng tử co giãn, xung thần kinh não bộ, nhịp tim...), hiện ngay 100% Tiêu đề lớn **`MPLUS1p-Black` (`54–82px`, nhấn xanh ngọc sinh học `#4ff0c8` & bạc hà `#99f6e4`)** trên lớp MRI-slate C¹ mượt `jintai_shade` + Câu Hook `"quote": true` ở `y=1405`.
   - **Bắt buộc bật `"fx.enhance": true`** *(không bật `"depth": true` trên ảnh/clip 4K thật)*, cắt **`>= 15–18` cảnh nhanh (`~3.6s/cảnh`)** với **`>= 40–55%` là Video `.mp4`** kết hợp **sơ đồ lâm sàng động `tools/kiroku_zu.py` (`"kind": "jintai"`, khóa `1:1` trong vùng sáng `y = 478..1172`)** và ảnh giải phẫu/thực tế sắc nét trên Wikimedia Commons (`wiki:`).
   - **Thẻ TV Y khoa `【人体データ】` sát đáy (`y = 1692..1718`) & Vòng ngắm Sinh trắc (`scenes[*].jintai`)**: Dòng `"evidence"` tự động dựng thành huy hiệu xanh y khoa **`【人体データ】`** + hộp tối bo góc viền ngọc `28–36px`; các cảnh soi giải phẫu/đầu ngón tay/dây thần kinh gắn thêm `"jintai": {"circle": [cx, cy, rx, ry], "arrow": [x0, y0, x1, y1], "pic": 0}` để vẽ vòng ngắm sinh trắc kép (`#4ff0c8` crosshair ngoài + `#ff2e4c` vòng đỏ trong + mũi tên viền trắng khử răng cưa `2x`).

### Luật Riêng Kênh 4 (`style: "yasei"` — `4. Động vật & Sinh vật Biển sâu` / `news/yasei.py`, nâng cấp Cinema 16/12/2026)
1. **Công thức Kịch bản "Giọng Trầm Nghiêm Túc × Văn Nói Bình Dân + Cà Khịa Kansai (`ギャップ・ツッコミ`)" (`64–72 s`, `speed: 1.20–1.24`, `line_pause: 0.05`, `scene_pause: 0.08`)**:
   - **Ngôn ngữ đời thường gần gũi (CẤM văn sách giáo khoa/NHK, cấm `ご存じでしょうか`)**: Dùng chính giọng trầm `VOICEVOX:青山龍星` đọc từ vựng nói chuyện hàng ngày (`コイツら`, `デカい`, `めちゃ`, `ヤバい`, từ tượng thanh `ジタバタ`, `グルグル`, `スリスリ`, `ペロンと`).
   - **Mạch 5 nhịp nối liền không nghỉ (`また` → `あと` → `そして`, 0% chia chương, 0% kết đạo lý, tối thiểu `>= 4` câu `"yellow": true`)**:
     1. **Hook `0.0 s` (`0–8s`)**: Hỏi thẳng vào hành động lạ trên clip đang chạy (*「なんで〇〇は〜ん？…と思うかもしれませんが、実はコイツら…」*) → Lật sự thật bằng câu chữ Vàng ở dưới.
     2. **Giải mã cơ chế đời thường + Câu cảm thán/cà khịa chữ Vàng**.
     3. **`また…`**: Chi tiết sinh tồn ngược đời / so sánh hài hước + Câu ví von chữ Vàng (`もはや〜やん`).
     4. **`あと…`**: Con số quy đổi đời thường cực dễ hình dung (vd quy ra người `60kg` mỗi ngày ăn `15kg` hải sản) + Câu cà khịa chữ Vàng.
     5. **`そして…`**: Kỷ lục cực đoan hoặc sự thật chấn động tại Nhật Bản → **Chốt phụt bằng 1 câu đùa Kansai chữ Vàng (`"yellow": true`, vd `〜やろな`) rồi cắt ngay** để kích bình luận & xem lặp (`yasei_problems` khóa bắt buộc câu cuối `"yellow": true`, đồng thời `narration()` tự cộng nhịp nghỉ hài `+0.25s` sau các câu Vàng giữa bài).
   - Không trùng với Kênh 2 (Vũ trụ) và không lặp 2 bài cũ Kênh 13 (`クマムシ` #208, `ウーパールーパー` #213). Nhạc nền mặc định: `music:file:stories/media/music/fluffing-a-duck.mp3` (`"volume": 0.22`).
2. **Luật Hình ảnh CINEMA VIDEO-FIRST & Bố cục `1080×1020` (`news/yasei.py` + `news/find.py`)**:
   - **Nền đen `#000000` (`1080×1920`) + Khung Video Cinema `1080×1020` (`y = 456..1476`, chiếm `53%` chiều cao màn hình) + viền mảnh tinh tế & hậu kỳ `Cinema Wildlife Grade`** (tự khử sương mờ kính bể cá, tăng sắc độ màu tự nhiên và `UnsharpMask` làm nét từng sợi lông/ánh mắt; bỏ sạch tiêu đề tĩnh và logo rác).
   - **Nguồn Video `1080p/4K` Không Cần API Key (`CRF 21`) & Tỷ lệ Video `>= 75–90%` (`>= 14` cuts, Hook `0.0 s` 100% là Video cận mặt rõ chủ thể)**: Tìm tự động 0 cần key qua **`video:wiki:<tên loài>`** (tự ánh xạ Wikidata sang danh pháp khoa học Latin `P225` + nhãn tiếng Anh + ưu tiên bản gốc `1080p/4K` trên Commons, chặn lỗi hạ xuống bản preview `240p/480p`), **`video:noaa:<từ khóa>`** (ROV biển sâu `Okeanos Explorer` `1080p`) và **`video:ia:<từ khóa>`** (`USFWS` / `NOAA` HD Public Domain); **cấm cắt lặp 1 file video gốc quá 2 lần**; phần còn lại (`<= 25%`) dùng ảnh 4K cận mặt chạy **hiệu ứng chiều sâu 3D (`Depth-Anything-V2 parallax`)** sống động như ống kính quay thật.
   - **Tung hứng Chữ TV Show Nhật (`MPLUSRounded1c-ExtraBold`, khóa to đều `60–74 px`, viền đen dày `6px` + bóng đổ)**: Chữ Trắng (`#ffffff`) nhảy nhanh từng nhịp gọn `<= 12–13` chữ/dòng ở `y=330` và **tự động tô Xanh Ngọc `#3df5ff` / Đỏ `#ff5e5e` vào con số & từ khóa sốc**; khi đọc đến câu `"yellow": true`, chữ Trắng trên đứng yên giữ câu dẫn còn **chữ Vàng tươi (`#ffe600`) bật nảy `pop-in` (`0.12s`) ở `y=1600`**.

### Luật Riêng Kênh 5 (`style: "ura"` — `5. Quy luật ngầm Xã hội & Tiền bạc` / `社会の裏ルール`, chốt 15/12/2026)
1. **Định vị Nội dung & Cấu trúc Kịch bản (`65–80 s`, `18–22 câu`, `speed: 1.18–1.24`, `line_pause: 0.08–0.10`)**:
   - Đánh trực diện vào nỗi đau công sở & chênh lệch giàu nghèo tại Nhật: cơ chế thuế/bảo hiểm xã hội trừ trước lương (`給与所得`) vs cơ chế tài sản/khấu trừ (`資本・事業`), kim tứ đồ `ESBI`, lạm phát vật giá (`値上げ`), tâm lý đám đông Nhật ép nhau cam chịu (`みんなで苦しむ暗黙のルール`, kéo chân người muốn bứt phá).
   - **5 nhịp kịch bản bắt buộc**: (1) **Hook `0.0 s` đối lập gắt** trong 2–3 câu đầu (kẻ nhàn hạ tiền tự đẻ vs người làm công kiệt sức trên tàu điện chật cứng); (2) **Phá vỡ ngộ nhận** (*"không phải do kém tài hay lười biếng, mà do không biết quy luật ngầm"*); (3) **Giải mã cơ chế tiền bạc/xã hội** dễ hiểu như kể chuyện; (4) **Cú lật giữa bài (`だが、本当に怖いのはここからだ。`)** bóc trần lý do trường học và công ty Nhật không bao giờ dạy điều này; (5) **Thức tỉnh & tự chủ** (**CẤM** nhét đoạn lùa phễu bán khóa học / dẫn link bio cuối bài để ăn trọn RPM TikTok Beta sạch 100%).
2. **Luật Hình ảnh Bắt buộc — Tranh Manga Châm Biếm 2D Nhật Bản (`日本風刺漫画・アニメ塗り`, CẤM NÉT CHÂU ÂU)**:
   - **Tuyệt đối CẤM** dùng từ khóa `European / Franco-Belgian / Western caricature` (gây ra mặt người Tây, nhà cửa Paris, kính một mắt châu Âu).
   - **Bắt buộc truyền ảnh mẫu khóa phong cách (`ImagePaths`)** từ `stories/media/library/ura-style/anchor-salaryman.jpg` và `stories/media/library/ura-style/anchor-office.jpg` khi gọi `generate_image` (`AspectRatio: "9:16"`): giữ **nét mực manga G-pen đen sạch + tô màu cel-shaded / gouache phẳng ấm, da mặt phẳng kiểu anime/manga châm biếm Nhật** (mắt trắng nửa vầng trăng lòng đen chấm nhỏ, tóc đen xoăn thưa, áo khoác nâu cũ), **100% bối cảnh & con người Nhật Bản** (sân ga `JR` gạch vàng `点字ブロック`, văn phòng Nhật đóng dấu `ハンコ` & tượng `だるま`, chung cư `アパート`, bát cơm đũa gỗ, siêu thị Nhật, tháp Tokyo, hoa anh đào).
   - Full màn hình `9:16` tràn viền (không thanh tiêu đề trên/dưới, không chữ/bóng thoại trong tranh gốc); mặt nhân vật đặt ở nửa trên khung hình để không đụng vùng chữ giữa ngực.
3. **Luật Dựng & Phụ đề Mincho Giữa Ngực (`news/ura.py` + `ura_problems` khóa 16/12/2026)**:
   - Đổi tranh liên tục theo từng câu đọc (**bắt buộc `>= 16` tranh `9:16` riêng biệt**, `~3.2–4.2 s/tranh`) kèm chuyển động camera (`push-in`, `pull-back`, `pan-left`, `pan-right`, `rise`, `fall`, `punch-in`) mượt + dải tối mờ đỡ chữ vùng ngực (`_CHEST_VIGNETTE`) + hạt giấy mịn; cắt sắc ở câu Đỏ cuối bài (không fade-to-black) để kích xem lặp.
   - Phụ đề `ShipporiMinchoB1-ExtraBold` (**khóa `50–62 px`** dễ đọc cho tệp `35–75+`, ngắt dòng `kinsoku`) đặt giữa ngực (`y ~ 1140`) trượt sáng từ trái sang phải khớp từng âm `VOICEVOX:青山龍星` theo **5 chế độ**: `"normal"` (trắng viền đen dày), `"red"` (đỏ tươi cho câu hook `0.0 s` & câu chốt), `"gold_box"` (dải đen bo góc viền vàng kim cho quy luật tài sản), `"red_box"` (dải đen bo góc viền đỏ cho luật ngầm công sở), và **bắt buộc có tối thiểu 1 cú `"bw_red"`** (nền tranh giật sang đen trắng tương phản cao + rung nhẹ + chữ đỏ ở câu lật giữa bài); cấm tuyệt đối từ khóa lùa phễu/bán khóa học (`プロフ / リンク / LINE / サロン / 無料講座`).

### Luật Riêng Kênh 7 (`style: "okane"` — `7. Mẹo Ô tô & Đời sống` / `news/okane.py`, nâng cấp chuẩn `@ensutoking` 16/12/2026)
1. **3 Trụ Đề Tài Đời Sống Sát Sườn Người Nhật (`0%` kinh tế vĩ mô / trợ cấp cũ / bảng chữ `bbs` cũ)**:
   - **① Ô tô, Bằng lái xe & Giao thông Nhật**: Dòng `中型車(8t)` trên bằng lái, ý nghĩa dãy 12 số bằng lái (`12桁目`), nút `A/C` mùa đông, nhận diện xe cảnh sát chìm (`覆面パトカー`), vạch kẻ đường vàng/trắng, cổng `ETC`, hạn đăng kiểm.
   - **② Tiền điện & Gia dụng Mùa Đông / Hè**: So sánh tiền điện `エアコン` vs `セラミックヒーター` vs `こたつ`, chế độ `自動` vs `弱`, nút ẩn trên điều khiển/tủ lạnh/máy giặt Nhật.
   - **③ Luật Đời Sống Mới & Cảnh Báo Lừa Đảo Sát Sườn**: Con dấu/ký hiệu thật-giả trên giấy tờ Nhật (`国勢調査`, bưu phẩm, hóa đơn), quy định phạt tiền `2万円以下` khi quên cập nhật mặt sau bằng lái...
2. **Kiến trúc Kịch bản "0 Giây Câu Mồi" (`62–65 s`, `speed: 1.18–1.22`, `line_pause: 0.03–0.05`)**:
   - **Cảnh 1 (`0.0 – 4.8 s`)**: Chỉ đúng **1 câu Hook duy nhất (`<= 46 ký tự`)** chỉ thẳng vào chi tiết trên ảnh; **CẤM TUYỆT ĐỐI** câu dẫn nước lã (*"Tấm bằng lái ai cũng để trong ví..."*).
   - **Cảnh 2 (`~4.8 s`)**: Bắt buộc **nhảy thẳng vào `第3位` / `第4位` / `1つ目` / `①`** (`okane_problems` chặn tự động nếu Scene 2 còn rào đón).
   - **Văn nói thân mật kiểu `@ensutoking` + Mẹo phạt tiền cuối bài**: Dùng giọng `VOICEVOX:青山龍星` đọc văn nói gần gũi (`〜だよ`, `〜注意して`, `〜気をつけて`, `〜確認してね`); cấm văn viết cứng (`〜覚えておいてください`, `〜いかがでしょうか`) và cấm nhạc piano tang lễ `satie-gymnopedie` / `satie-gnossienne`. Cuối bài chốt bằng 1 mẹo phạt tiền thật (`ちなみに…`) rồi cắt gọn tạo Loop.
3. **Luật Hình ảnh 2 Tầng & Khoanh Đỏ Bám Vật Thể (`news/okane.py`)**:
   - **Shot 0 (`0.0 – 4.8 s`)**: Ảnh vật thật cận cảnh full `1080×1920` + **`"okane.stack"` (`3–5` dòng ngắn `<= 11 chữ/dòng`, `MPLUS1p-Black` `108–132px` nổ đủ trong `0.0 – 1.0s` đầu kèm `pop-bounce`)** + **`"circle"` / `"arrow"` màu đỏ viền trắng** chỉ thẳng vào chi tiết đinh.
   - **Thân bài (`4.8 – 64 s`)**: Khung trên `1080×1350` (`y = 0..1350`, có lớp tối mờ đáy `y = 740..1350`) + đáy đen `#000000` (`y = 1350..1920`); tối thiểu **`>= 16` cú cắt nhanh** (`~2.8–3.4 s/cảnh`) và **`>= 3` cảnh có khoanh đỏ/mũi tên đỏ** (hỗ trợ cả `"space": "screen"` khớp 1:1 `stills/shot-XX.jpg` lẫn `"space": "image"` khớp ảnh gốc `find/`, tự bám theo zoom/pan với **`0.0px` drift**) + phụ đề 3 màu Đỏ–Vàng–Trắng (`66–86px`, tối đa 3 dòng gọn bảo vệ từ ghép) tại `y = 1015`.

### Luật Riêng Kênh 8 (`style: "edo"` — `8. Giai thoại Edo – Chiến Quốc`, nâng cấp 2 trụ **Đời sống Edo + Luật ngầm Edo** trên nền công thức thắng `#221` `28.9%` full watch ngày 16/12/2026)
1. **Kiến trúc 2 Trụ Đề Tài Xoay Vòng (`60–66 s`, bộ 3 con dấu `"kicker"` thuộc `江戸の暮らし` / `江戸の裏知識` / `江戸秘録`)**:
   - **Trụ A (`55–60%` sản lượng — Con dấu `"江戸の暮らし"` hoặc `"江戸の裏知識"`) — Đời sống Dân thường, Vật giá, Ăn ở & Nghề lạ thời Edo**:
     - Nhà trọ `裏長屋` *(`九尺二間` = `4畳半` cho cả nhà 4 người, chung giếng chung nhà xí nhưng tiền thuê chỉ `500文 ≈ 1,2万円/tháng`)*; hệ thống thu mua chất thải `下肥買い` *(phân người được mua bằng bạc nén, phân khu võ sĩ đắt hơn phân dân thường)*; đồ ăn nhanh vỉa hè `屋台` *(`握り寿司` to bằng nắm cơm onigiri, `二八そば` `16文 ≈ 400円`, `天ぷら` xiên que ăn đứng)*; đội cứu hỏa `町火消し` *(chữa cháy bằng cách giật sập nhà hàng xóm `破壊消火`)*; tiệm cho thuê mọi thứ từ chăn đệm tới khố `損料屋`; nhà tắm công cộng `銭湯（湯屋）`; cách tránh nóng/sưởi ấm/nhổ răng/sinh nở thời Edo; lương bổng & quy tắc ngặt nghèo của cung nữ `大奥` / kỹ nữ `吉原` / đoàn rước `参勤交代`.
     - *(Lưu ý chống trùng)*: Kiểm tra cả bảng cũ `Đời sống thời Edo (ĐÃ DỪNG)` trong `DA-LAM.md` — **không làm trùng** 4 chuyện cũ đã dựng (`#109` sổ chi tiêu người bán rau, `#128` bệnh tê phù `江戸わずらい`, `#137` đàn ông độc thân Edo, `#149` lươn ngày Sửu `土用の丑の日`).
   - **Trụ B (`40–45%` sản lượng — Con dấu `"江戸秘録"`) — Hình phạt, Luật ngầm & Số phận rùng mình Edo – Chiến Quốc**:
     - Như bài thắng `#221` `島流し` (`28.9%` xem hết, giữ chân đi ngang từ `0:04` đến `1:02`), `#238` `箱根関所・出女`, nhà ngục `伝馬町牢屋敷`, hình xăm tội phạm `入れ墨刑`, nghề đao phủ/thử kiếm `山田浅右衛門`, luật trả thù `敵討ち`, mật thám `御庭番`...
2. **Công thức Kịch bản Chống Rơi `0:02` & Đếm ngược**:
   - **Hook `0.0 s` (`Scene 1, Line 1`)**: Bắt buộc bật **`"quote": true`**, dài **`<= 46 ký tự`**, đập thẳng con số quy đổi / nghịch lý sinh hoạt / tiếng kêu sốc nhất ngay giây đầu (*「家族4人でたった4畳半。それでも江戸っ子が幸せだった理由。」*, *「江戸時代、人間の排泄物は『奪い合いになる高級品』でした。」* — **CẤM TUYỆT ĐỐI** mở kiểu SGK `江戸時代の人々は…`, `江戸時代の暮らしは…`, `ご存知ですか`).
   - **Thứ tự Đếm ngược Bắt buộc (`第4位/第3位 → 第1位`)**: Mọi bài danh sách (`今ならありえない江戸の暮らし4選`, `現代より凄かった江戸の裏仕事4選`...) bắt buộc đếm ngược và giấu chuyện sốc nhất ở `第1位` (`edo_problems` chặn tự động nếu liệt kê phẳng `1つ目..4つ目`).
   - **Kết bài bằng Dấu tích thật / Từ vựng còn sống / Hiện vật Bảo tàng**: Với Trụ Đời sống Edo, kết bằng từ ngữ/món ăn vẫn dùng ở Nhật hôm nay hoặc nhà phục dựng thật tại `深川江戸資料館` / `江戸東京たてもの園`; với Trụ Hình phạt, kết bằng di tích/bia mộ thật. **CẤM** câu tổng kết SGK trừu tượng (`…裏で縛り続けていたのです`, `…今に伝えているのです`).
   - **Hashtag cố định**: `#歴史 #日本史 #雑学 #江戸時代` (+ 1–2 tag chủ đề như `#江戸の暮らし`, `#浮世絵`, `#日本文化`; cấm biến dấu `#江戸秘録`, `#江戸の裏知識`, `#江戸史料` thành hashtag).
3. **Luật Hình ảnh, Kho Tư liệu `jps:` & Bộ dựng `edo_shade` + Thẻ `【江戸史料】` + Sơ đồ `"kurashi"` (`news/render.py` + `tools/kiroku_zu.py`)**:
   - **Frame `0` (`0.00 s`) bắt buộc hiện 100% Tiêu đề lớn `ShipporiMinchoB1-ExtraBold` (`52–76px`) trên đỉnh** + Câu Hook `"quote": true` dưới chân + **thẻ TV 2 phần `【江戸史料】` (`28–36px`, 1–2 dòng sắc nét viền vàng kim sát đáy `y = 1692..1718`)** ghi rõ quy đổi tiền Yên hiện đại (`16文＝現代の約400円`) hoặc trích dẫn sử liệu (`『守貞謾稿』『江戸名所図会』`).
   - **Bắt buộc bật `"fx": {"motion": true, "depth": true, "text": true, "face": true, "enhance": true}`** (3D parallax trên tranh khắc gỗ 2D) và cắt **`>= 15–18` cảnh nhanh (`~3.8s/cảnh`)** gồm:
     - Tranh khắc gỗ `浮世絵・絵巻・風俗画` thật từ **Japan Search & Wikimedia**: ưu tiên truy vấn `jps:守貞謾稿`, `jps:江戸名所図会`, `jps:熈代勝覧`, `jps:北斎漫画`, `jps:歌川広重 東都`, `jps:歌川国芳`, `wiki:深川江戸資料館`, `wiki:長屋`, `wiki:屋台`.
     - **Tối thiểu `>= 1–2` sơ đồ/bản đồ động `tools/kiroku_zu.py` (khóa `1:1` không đè chữ)**: dùng **`"kind": "kurashi"`** (`mode: "bukka"` cho bảng quy đổi vật giá Edo → Yên hiện đại, hoặc `mode: "madori"` cho sơ đồ mặt bằng nhà trọ `裏長屋 九尺二間`), **`"kind": "kazu"`** (so sánh dân số/con số), hoặc **`"kind": "chizu"`** (bản đồ tuyến đường/lưu đày).
     - Ảnh hiện vật bảo tàng / khu phố Edo phục dựng thật (**cấm tuyệt đối** tượng ma-nơ-canh nhựa hiện đại và ảnh flycam dính khách sạn/cao ốc hiện đại) + tối đa 2–3 tranh AI nét khắc gỗ washi bù cảnh thiếu (bắt buộc kèm `一部イメージ画像を含みます` trong `caption.txt`).

### Luật Riêng Kênh 9 (`style: "shoku"` — `9. Thực phẩm & Sức khỏe`, nâng cấp phá điểm gãy `0:02` & vực `Completion Rate` 16/12/2026)
1. **Kiến trúc Kịch bản Chống Rơi `0:02` & Đếm Ngược Giữ Chân (`62–66 s`, con dấu bắt buộc `"kicker": "食と健康の裏知識"`)**:
   - **Hook `0.0 s` (`Scene 1, Line 1`)**: Bắt buộc bật **`"quote": true`**, dài **`<= 46 ký tự`**, đập thẳng thành phần/nguy cơ gây sốc ngay giây đầu (*「ミルクでも生クリームでもない、ほぼ植物油と添加物の白い液体…」* — **CẤM TUYỆT ĐỐI** câu mở rề rà 3 giây kiểu `健康や手軽さのために…`, `毎日の食卓で…`).
   - **Thứ tự Đếm ngược Bắt buộc (`第4位/第3位 → 第1位`)**: Mọi bài danh sách (`…4選` / `…3選` / `ランキング`) bắt buộc đi theo thứ tự đếm ngược và **giấu món sốc nhất, quen thuộc nhất trong bếp người Nhật ở `第1位` (12–15 giây cuối)** thay vì liệt kê phẳng `1つ目..4つ目` (nguyên nhân bài `#239` rơi xuống `2.9%` xem hết).
   - **An toàn Thương hiệu Tuyệt đối (`SHOKU_BRAND_TABOO`)**: Chỉ gọi tên **danh mục thực phẩm chung** (`コーヒーフレッシュ`, `加糖の飲むヨーグルト`, `フルーツグラノーラ`, `菓子パン`, `みりん風調味料`, `準チョコレート`); **CẤM 100%** nêu tên hãng/nhãn hiệu cụ thể (`スジャータ`, `ヤクルト`, `カルビー`, `パスコ`, `山崎製パン`, `明治`, `森永`...) trên kịch bản, `caption.txt` lẫn ảnh bao bì lộ logo thật (như lỗi lộ nắp `BETTER HALF` trên `#228`).
2. **Luật Hình ảnh & Bộ dựng `shoku_shade` + `MPLUSRounded1c-ExtraBold` + Thẻ TV `【原材料チェック】` (`news/render.py` + `shoku_problems`)**:
   - **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` B-roll thực phẩm chuyển động** (rót sữa, bẻ bánh, chiên/nấu cận cảnh — cấm mở bằng ảnh tĩnh hay quầy siêu thị Mỹ dính biển tiếng Anh `MEAT & DELI`), hiện ngay 100% Tiêu đề lớn `MPLUSRounded1c-ExtraBold` (`52–74px`, nhấn màu cam ấm `#ffb703`) trên lớp tối espresso `shoku_shade` + Câu Hook `"quote": true` dưới đáy.
   - **Bắt buộc bật `"fx.enhance": true`** (làm nét và tươi màu món ăn, cấm tắt `"enhance": false`), cắt **`>= 15–18` cảnh nhanh (`~3.6s/cảnh`)** với **`>= 45–55%` là Video `.mp4` B-roll** (dùng tiền tố `video:`, chặn lỗi viết nhầm `url:...mp4`), cấm lặp 1 ảnh sản phẩm 2 lần (kể cả qua 2 truy vấn khác nhau), cấm dùng ảnh sai món (nói `飲むヨーグルト` mà chiếu cà phê + salad) và cấm nhạc piano u ám `satie-gymnopedie` / `satie-gnossienne`.
   - **Thẻ TV Sức Khỏe 2 phần sát đáy (`y = 1692..1718`)**: Dòng `"evidence"` tự động dựng thành huy hiệu đỏ **`【原材料チェック】`** + hộp tối bo góc chữ `MPLUSRounded1c-ExtraBold` **`28–36 px`** (1–2 dòng sắc nét cho khán giả `40–75+`, thay dải `24px` mờ nhạt cũ), giữ vùng món ăn trung tâm `y = 405..1225` sáng rõ 100%.

### Luật Riêng Kênh 10 (`style: "jinja"` — `10. Đền chùa & Lễ nghi Nhật`, nâng cấp phá điểm gãy `0:02` & sơn son thếp vàng 16/12/2026)
1. **Kiến trúc Kịch bản Thần Đạo & Phát âm Chuẩn NHK (`62–66 s`, con dấu bắt buộc `"kicker"` thuộc `神社の作法` / `日本の禁忌` / `神社の裏知識`)**:
   - **Hook `0.0 s` (`Scene 1, Line 1`)**: Bắt buộc bật **`"quote": true`**, dài **`<= 46 ký tự`**, đập thẳng hành động thất lễ gây giật mình ngay giây đầu (*「実は神様に一番失礼になる、神社参拝のNG作法4選。」* — **CẤM TUYỆT ĐỐI** câu rào đón chậm 2.5s kiểu `初詣やお参りで良かれと思って…`, `年末年始や初詣の前にぜひ…`).
   - **Thứ tự Đếm ngược Bắt buộc (`第4位/第3位 → 第1位`)**: Mọi bài danh sách (`…4選` / `…3選` / `ランキング`) bắt buộc đếm ngược và **giấu điều kiêng kỵ sốc nhất, gần gũi nhất ở `第1位` cuối bài** (thay cho liệt kê phẳng `1つ目..4つ目` khiến `#240` rơi xuống `4.4%` full watch).
   - **Khóa Từ điển Phát âm Thần đạo Chuẩn NHK (`JINJA_NHK_READINGS`)**: Hễ câu đọc có các từ đa âm Thần đạo (`手水舎 → ちょうずや`, `御札/お札 → おふだ`, `古札納所 → こさつおさめしょ`, `御神体 → ごしんたい`, `祝詞 → のりと`, `注連縄 → しめなわ`, `お神酒 → おみき`, `大祓 → おおはらえ`, `玉串 → たまぐし`) bắt buộc ghi rõ `"say"` chuẩn NHK (`jinja_problems` chặn tự động lỗi đọc `手水舎` thành `てみずや`).
   - **Nhạc nền Sáo Trúc Nhật truyền thống**: Dùng `music:file:stories/media/music/owner-flute-1-long.mp3` (đã chứng minh trên `#229` đạt `17.1%` xem hết & `7.3%` tim); **CẤM** nhạc piano phương Tây u ám `satie-gymnopedie` / `satie-gnossienne`.
2. **Luật Hình ảnh 4K B-roll Đền Chùa & Bộ dựng Sơn Son Thếp Vàng (`news/render.py` + `jinja_problems`)**:
   - **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` 4K đền chùa chuyển động** (`鳥居`, `参道`, dòng nước `手水舎`, đèn lồng đung đưa — cấm mở bằng ảnh tĩnh chụp bàn gỗ tối), hiện ngay 100% Tiêu đề lớn **`ShipporiMinchoB1-ExtraBold` (`mincho_font`, `54–80px`, vàng kim `#ffcf56`)** trên lớp gỗ bách C¹ mượt `jinja_shade` + Câu Hook `"quote": true` dưới đáy + thẻ **`【正しい作法】`** `28–36px` 1–2 dòng viền vàng kim sát đáy.
   - **Bắt buộc bật `"fx.enhance": true`** (làm trong sắc đỏ chu sa `朱色` & rừng bách, cấm tắt `"enhance": false`), cắt **`>= 15–18` cảnh nhanh (`~3.6s/cảnh`)** với **`>= 40–50%` là Video `.mp4` B-roll đền chùa Nhật** (`video:`), giữ vùng kiến trúc linh thiêng trung tâm `y = 485..1185` lộ sáng 100% không khung che.

### Luật Riêng Kênh 11 (`style: "tabi"` — `11. Du lịch – Phương tiện & Thế giới`, hồi sinh 16/12/2026)
1. **Định vị 3 Trụ Xoay Vòng Cho Tệp Nhật `35–75+` Thích Xê Dịch (`0%` trùng 12 kênh còn lại)**:
   - **Gợi ý Tên hiển thị & Bio kênh tiếng Nhật**: **`旅と世界のウラ雑学`** — *「飛行機・豪華客船・奇抜なホテルから海外のヤバいルールまで、次の旅で誰かに話したくなる移動と世界の裏知識を1分で解説✈️🚢🌍」*.
   - **3 Trụ Đề tài Xoay Vòng (Đúc kết từ các kênh triệu view `@koku_zatugaku` `9.7M`, `@kuruuzudaisuki` `1.7M`, `@MKITJP` `946K`, `@naruhodo_chiri` `7.7M`)**:
     1. **Trụ 1 — Phương tiện Du lịch Hạng nặng (`kicker: "旅と乗り物の裏知識"`)**: Hậu trường Máy bay thương mại (`ボーイング787`, lỗ nhỏ trên cửa sổ, hàng ghế an toàn, buồng lái), Siêu du thuyền (`豪華客船` — bữa ăn, ngày lênh đênh, cơ chế chống bão), Tàu hạng sang *(CẤM làm ô tô cá nhân / bằng lái xe để 0% trùng Kênh 7 `okane`)*.
     2. **Trụ 2 — Khách sạn, Sân bay & Công trình Dịch chuyển Kỳ dị (`kicker: "ホテルと空港の謎"`)**: Khách sạn 0 phòng ngủ / thiết kế ngược đời, luật ngầm nhân viên khách sạn không nói với khách, sân bay 190 tỷ yên không có chuyến bay, đường cao tốc lao xuống đáy biển (`東京湾アクアライン`), nhà ga có kiến trúc gây tranh cãi (`京都駅`) *(CẤM làm slide giới thiệu cảnh đẹp / onsen thuần du lịch kiểu brochure vì faceless bị vlogger thực địa đè xuống `< 6K` view)*.
     3. **Trụ 3 — Du lịch Thế giới, Vùng cấm Hộ chiếu Nhật & Luật lạ Xứ người (`kicker: "世界の衝撃雑学"`)**: Những vùng đất cầm hộ chiếu Nhật cũng không được đặt chân tới, thói quen lịch sự ở Nhật nhưng bị phạt nặng ở Singapore/Dubai/Châu Âu, thành phố & sân bay kỳ dị nhất thế giới *(CẤM làm tin địa chính trị / chiến sự khô khan và CẤM làm bản đồ ranh giới hành chính nội địa Nhật để 0% trùng Kênh 14 `chiri`; CẤM cắt re-up clip TikToker người Tây nói trước camera để bảo vệ 100% tính nguyên bản TikTok Creator Rewards)*.
2. **Kiến trúc Kịch bản Chống Rơi `0:02` & Đếm Ngược (`62–66 s`, `speed: 1.18–1.22`, `line_pause: 0.06–0.08`)**:
   - **Hook `0.0 s` (`Scene 1, Line 1`)**: Bắt buộc bật **`"quote": true`**, dài **`<= 46 ký tự`**, đập thẳng nghịch lý / con số gây sửng sốt ngay giây đầu (*vd:「実は飛行機の窓に開いた直径1ミリの穴がないと、上空で窓ガラスが割れます。」* — **CẤM TUYỆT ĐỐI** câu mở brochure chậm chạp kiểu `旅行に行くときに…`, `飛行機に乗るときに皆さんは…`, `ご存じでしょうか`).
   - **Thứ tự Đếm ngược Bắt buộc (`第4位/第3位 → 第1位`)**: Mọi bài danh sách (`…4選` / `…3選` / `ランキング`) bắt buộc đếm ngược và **giấu chi tiết/địa điểm sốc nhất ở `第1位` (12–15 giây cuối)**. Cấm nhạc piano tang lễ `satie-gymnopedie` / `satie-gnossienne`.
3. **Luật Hình ảnh 4K Video-First & Bộ dựng `tabi_shade` + `MPLUS1p-Black` + Thẻ `【現地データ】` (`news/render.py` + `tabi_problems`)**:
   - **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` 4K chuyển động** (`video:` máy bay đáp xuống đường băng, siêu du thuyền rẽ sóng, cao tốc vượt biển, đại lộ Dubai... — cấm mở `0.0 s` bằng ảnh tĩnh), hiện ngay 100% Tiêu đề lớn **`MPLUS1p-Black` (`tabi_font`, `54–82px`, nhấn vàng kim `#ffd166` & xanh bầu trời `#7dd3fc`)** trên lớp xanh biển đêm C¹ mượt `tabi_shade` + Câu Hook `"quote": true` ở `y=1405`.
   - **Bắt buộc bật `"fx.enhance": true`**, cắt **`>= 15–18` cảnh nhanh (`~3.5s/cảnh`)** với **`>= 45–55%` là Video `.mp4` B-roll** kết hợp ảnh thực địa độ phân giải cao trên Wikimedia Commons (`wiki:`), giữ khung trung tâm `y = 485..1185` sáng rõ 100%.
   - **Thẻ TV `【現地データ】` sát đáy (`y = 1692..1718`) & Khoanh đỏ chi tiết tùy chọn (`scenes[*].tabi`)**: Dòng `"evidence"` tự động dựng thành huy hiệu xanh hàng không **`【現地データ】`** + hộp tối bo góc viền xanh băng `28–36px`; các cảnh soi chi tiết nhỏ (lỗ cửa sổ máy bay, lối xuống hầm biển, đảo cấm...) gắn thêm `"tabi": {"circle": [cx, cy, rx, ry], "arrow": [x0, y0, x1, y1], "pic": 0}` để vẽ vòng/mũi tên đỏ viền trắng khử răng cưa `2x`.

### Luật Riêng Kênh 12 (`style: "kotoba"` v2.0 — `12. Tâm lý Vợ chồng & Gia đình` / `news/kotoba.py`, ĐẠI TU KHÓA CỨNG `24/12/2026` CHUẨN `@kano_kotoba` — Đọc đầy đủ [`docs/KENH-12-KOTOBA.md`](docs/KENH-12-KOTOBA.md))
1. **Định vị Đề tài & 4 Khuôn Kịch bản `TOP 5` Tiếng Lòng Thầm Kín (`61–66 s`, khóa tự động bởi `kotoba_v2_problems`)**:
   - Đánh trực diện vào **nỗi bất an, sự tủi thân và suy nghĩ thật không dám nói ra của Vợ – Chồng / Nam – Nữ Nhật độ tuổi `30–55`** (**CẤM 100%** tản văn êm đềm ông bà già tóc bạc U70 kiểu `いい話エッセイ` và cấm mồi share LINE thô `LINEで送って` / `共有からLINE`).
   - **Xoay vòng 4 Khuôn `TOP 5` ăn khách nhất của `@kano_kotoba`**: ① Hành động vô tâm làm đối phương nguội lạnh tức thì (`夫が一瞬で冷める妻の行動TOP5`), ② Tiếng lòng & dấu hiệu rạn nứt ngầm (`心が離れた妻が見せる危険サインTOP5`), ③ Đặc điểm/cử chỉ khiến đối phương yêu lại từ đầu (`夫が密かに惚れ直す妻の言動TOP5`), ④ Sai lầm khiến bản thân mất giá trong hôn nhân (`「俺ってATM？」夫が家に帰りたくなくなる理由TOP5`).
   - **Mồi khóa chân `第1位` ngay giây thứ `3` & Đếm ngược `第5位 → 第1位` (`<= 32 ký tự/câu`)**: Cảnh 1 bắt buộc gài câu nhá hàng `特に第1位は、〇〇のつもりでやっています` trong 5 giây đầu để giữ khán giả chờ đến giây 50; mỗi thứ hạng triển khai đúng 3 câu ngắn sắc như dao (① Hành động cụ thể → ② Tiếng lòng đâm tim đen `「俺ってATMなのかな」` / `二度と手伝いません` → ③ Hậu quả tâm lý).
2. **Poster Hook `0.0s` 3 Tầng & Hộp Chữ Gothic `64px` Đa Sắc Nâng Lên Tầm Mắt (`y = 1075`, `news/kotoba.py` + `news/skia_text.py`)**:
   - **Poster Hook `0.0s` & `cover.jpg`**: Bắt buộc khai báo `"masthead"` 2–3 dòng ngắn (`<= 13 chữ/dòng`, kết thúc bằng `TOP5` / `5選`, vd `"夫が一瞬で冷める\n妻の行動\nTOP5"`). Ngay `0.0s` (và ảnh bìa `cover.jpg`), máy dựng in Poster Gothic `MPLUS1p-Black` không hộp nền: Dòng 1 Trắng `#ffffff`, Dòng 2 Đỏ `#ff3b3b`, Dòng 3 Huy hiệu `TOP5` Đỏ `#ff2a2a` khổng lồ `96px` viền đen dày `9px`.
   - **Hộp chữ thân bài nâng cao lên `y_center = 1075` (`x = 152..928`, sạch `100%` dải nút TikTok bên phải)**: Bỏ hoàn toàn hiệu ứng quét karaoke xám mờ; chữ Gothic `MPLUS1p-Black` `64px` bật nét `100%` ngay lập tức, đồng thời `render_multicolor_line_rgba` **tự động tô Đỏ `#ff3b3b` (cụm từ sát thương/`第1位`/`keywords`) và Vàng `#ffd43b` (`第5位..第2位`/ngoặc kép) nằm liền mạch ngay bên trong câu chữ Trắng `#ffffff`** với `0.0px` lệch kerning.
3. **Luật Hình ảnh AI `9:16` Khóa Đồng Nhất 1 Nhân Vật Hiện Đại `32–48 Tuổi` & Âm Thanh / Caption Kích Bình Luận**:
   - **`100%` `file:` ảnh/clip AI tả thực `9:16` (`15–18` cảnh, `0%` ảnh Wikimedia)**: Mỗi video **khóa cố định 1 nhân vật chính (hoặc 1 cặp vợ chồng) người Nhật hiện đại `32–48 tuổi`** đồng nhất khuôn mặt/kiểu tóc/trang phục đời thường trong căn hộ/nhà phố Nhật hiện đại (`LDK`, sofa, giỏ đồ giặt, đĩa thức ăn bọc màng bọc thực phẩm, smartphone tối đèn...); **đặt đầu và mặt nhân vật ở nửa trên `y = 220..860`** (`"focus": [0.5, 0.34]`) để lộ trọn biểu cảm phía trên hộp chữ `y = 1075`.
   - **Giọng nữ & Nhạc nền**: Khóa `"speaker": "aivis:まお/おちつき"`, `"voice": 2.4`, nhịp nhanh `"pace": {"speed": 1.20, "line_pause": 0.05, "scene_pause": 0.12}` và BGM căng thẳng tâm lý (`music:file:stories/media/music/kagaku-scifi-tension.mp3`, `"volume": 0.24`; **cấm nhạc cổ điển êm buồn ngủ `bach-prelude` / `satie`**).
   - **Caption Kéo Bình Luận Con Số**: Tuyệt đối không tiết lộ `第1位` trong `captions/<slug>.txt`; dòng cuối đoạn mở bắt buộc đặt câu hỏi tương tác gõ số (*`何個当てはまった？数字だけでコメント教えて👇`*).

### Luật Riêng Kênh 13 (`style: "neon"` — `13. Tâm lý người trưởng thành` / `news/neon.py`, nâng cấp phá điểm gãy `0:02` & khóa chữ/25 ẩn dụ 16/12/2026)
1. **Kiến trúc Kịch bản Chống Gãy `0:02` & Chống Đều Đều Giây `22` (`62–67 s`, `speed: 1.15–1.18`, `line_pause: 0.08–0.12`, `scene_pause: 0.14–0.18`, khóa tự động bởi `neon_problems`)**:
   - **CẤM TUYỆT ĐỐI đọc lặp lại tiêu đề ở Cảnh 1 (`0.0 s`)**: Thẻ trắng trên đỉnh (`"masthead"`, `1–32` chữ chia 2 dòng) đã hiện sẵn tiêu đề (*vd: `大人になった我が子に、\n言ってはいけない6つの言葉`*); nếu giọng đọc ở `0.0 s` đọc lại nguyên văn tiêu đề đó suốt 4.5s, khán giả Nhật sẽ vuốt bỏ ngay mốc `0:02` (nguyên nhân bài `#242` gãy ở `0:02` / `12.92s`). **Cảnh 1 (`Scene 1, Line 1`) bắt buộc chỉ gồm `1` câu Hook nghịch lý tâm lý nhói lòng (`<= 44 ký tự`, `~3.2s`)** đâm thẳng tim đen (*vd:「良かれと思ってかけた親の一言ほど、大人になった我が子を実家から遠ざけてしまう。」*), rồi **nhảy thẳng vào mục 1 / `第6位` ngay giây `~3.5`**.
   - **Cấm điệp khúc máy móc & Giấu mục thấm nhất ở cuối bài**: Cấm lặp lại cùng 1 đuôi câu (`…は、言わないでおこう。` / `…は、やめておこう。`) từ `4` lần trở lên trong bài (biến hóa tự nhiên giữa câu dẫn, câu cảnh báo nhẹ và hậu quả tâm lý; đặt câu nói sát sườn, gây nhói nhất ở mục cuối trước khi lật sang bản chất tâm lý `気づいただろうか` + 1 câu thay thế ấm áp làm được ngay hôm nay).
   - **Nhạc nền Piano Ấm Nhịp Chảy Liên Tục (`CC0`)**: Dùng `music:file:stories/media/music/bach-prelude-c-warm.mp3` (`"volume": 0.30–0.34`, có tiếng ngay từ `0.00 s` ở `-24 dB`); **CẤM 100%** nhạc Satie (`satie-gymnopedie` / `satie-gnossienne` bị câm `-38 dB` suốt 4 giây đầu làm rơi người xem).
2. **Luật Hình ảnh & Bố cục 3 Tầng `@tosi_hitomote` Mở Rộng (`news/neon.py` + `neon_problems`)**:
   - **Bố cục dọc cân đối trong vùng an toàn TikTok (`y = 290..1436`)**: Thẻ trắng bo góc `ShipporiMinchoB1-ExtraBold` (`62–66px`, mực đen `#151722` + đỏ đất nung `#a23a1c`) ở trên (`y = 290..542`) + **Sân khấu cắt giấy Washi mở rộng `1080×720` (`3:2`, `y = 576..1296`)** + Dải tóm tắt tâm lý trắng dưới đáy (`"kicker"`, `6–28` chữ, `y = 1330..1436`).
   - **Tối thiểu `>= 12–18` cảnh cắt giấy ẩn dụ tự chọn (`scenes[*].neon`) & `>= 5` thẻ câu thoại `"pill"` (`<= 14 chữ`)**: Không dùng 2 cảnh liên tiếp trùng `act`; các câu cấm kỵ gắn `"pill"` + `"strike": true` để hiện thẻ giấy lời thoại kèm **nét gạch chéo đỏ + dấu `×` góc thẻ** (vẫn đọc rõ 100% nét chữ Hán bên dưới), còn câu thay thế cuối bài gắn `"pill"` + `"strike": false` viền vàng ấm; góc trái trên sân khấu luôn chạy **thanh tiến độ vàng + huy hiệu bước (`導入` → `1 / 6`..`6 / 6` → `本音と核心`)** để giữ mạch xem đến giây cuối.
   - **Chuẩn Chữ Nhật `anchor="ls"` & `kinsoku` `0.0px` giật chữ**: Cả thẻ Mincho trên/dưới lẫn phụ đề `44px` `NotoSansCJK-Bold` dưới chân sân khấu (`72px` cách gót giày nhân vật) đều vẽ trên đường chân chữ `anchor="ls"` + kerning prefix thật (dấu `、` `。` `「」` nằm chuẩn dưới chân dòng, `0.0px` lệch giữa lúc chữ đang trượt và lúc hiện đủ, không chẻ từ ghép Hán tự).

### Luật Riêng Kênh 14 (`style: "chiri"` — `14. Bí ẩn Bản đồ & Địa lý` — Nâng cấp chống gãy giây 22 ngày 16/12/2026)
1. **Đổi Ngách Đề Tài Bản Đồ Gây Sốc / Sinh Tồn / Nghịch Lý Quen Thuộc (Khớp cả tệp follower `@inochi_no_ketsudan`)**:
   - **Bỏ đề tài lịch sử hành chính khô khan**; chỉ chọn 3 mỏ đề tài bản đồ nổ view cao tại Nhật:
     1. **Bản đồ Sinh tồn & Thiên tai cực đoan**: Thị trấn sóng thần `南海トラフ` ập tới chỉ sau **`1分`** (`串本町`...), nơi duy nhất không giáp biển/nằm dưới mực nước biển, đường bay hạ cánh thấp `300m` sát mặt biển...
     2. **Nghịch lý Tên gọi & Ranh giới ai ở Nhật cũng biết**: *Chỉ có `7` tỉnh sao lại gọi là `九州` (9 châu)?*, *Cùng 1 tỉnh `愛知県` mà `尾張` và `三河` như 2 quốc gia khác nhau*, *Rộng ngang 23 quận Tokyo nhưng không có lấy `1` tuyến tàu điện*.
     3. **Địa điểm Cô lập & Biên giới sát vách**: *Di sản thế giới ở Nhật không có nổi `1` con đường đi vào (`知床岬`)*, *Hòn đảo Nga nằm sát vách Hokkaido mắt thường nhìn thấy*.
2. **Luật Kịch Bản & Nhịp `8–10 Cảnh Nhanh` Chống Gãy Giây `22` (`speed: 1.20–1.22`, `line_pause: 0.08–0.10`, `62.5–66.0 s`, khóa tự động bởi `chiri_problems`)**:
   - **CẤM TUYỆT ĐỐI** mở đầu bằng câu rề rà *「日本の地図をよく見ると…」* / *「地図をよく見ると…」* hay đọc lặp lại nguyên văn tiêu đề trên đầu. Câu đầu tiên ở `0.0 s` phải đập thẳng con số / nghịch lý gây sốc ngay trong `2.5 giây` đầu!
   - **Tối thiểu `7–10` cảnh ngắn (`~5–7 s/cảnh`)**: Từ Cảnh 2 trở đi, mỗi cảnh ghi rõ `"value"` + `"headline"` ngắn gọn để hiện **dải thẻ chuyển nhịp động (`Turn Ribbon`, `y=302`)** ngay dưới tiêu đề chính; cấm đọc liệt kê danh sách dài kiểu sách giáo khoa ở giây `18–40`.
3. **Luật Hình Ảnh `news/chiri.py` — Bản Đồ Viền Trắng + Ranh Giới Tỉnh Lân Cận + Thẻ Ảnh Nổi (`Inset Photo Card`)**:
   - **Scene 1 (`0.0 s`) BẮT BUỘC mở thẳng bằng Bản đồ tô mảng màu tương phản cực mạnh (`fill: 175–190`) + đường viền trắng sắc nét (`white_rim: true`) trên biển xanh cô-ban + đường ranh giới mờ (`県境線`) cho các tỉnh giáp ranh**, kèm tối thiểu 1 tiêu điểm `0.0 s` (`"impact": {"kind": "danger_circle" | "counter_circle" | "alert_banner"}`, `"marks"` hoặc `"arrows"`) + cú `"hook_slam"` zoom `1.6 s` đầu.
   - **Ảnh thực địa (`photo`) luôn đóng khung Thẻ Cửa Sổ Nổi viền trắng (`Inset Photo Card`) trên nền bản đồ làm tối nhẹ** (bảo toàn 100% chiều ngang ảnh `3:2`/`16:9` của cầu, eo biển, thị trấn; tự làm mờ nhãn bản đồ phía sau để không đè chữ, và không bao giờ đè mất giây `0.0 s` của bản đồ cảnh đó).
   - Tiêu đề `76 px` và phụ đề dưới đáy khóa cứng baseline `anchor="ls"` + ngắt dòng `禁則処理` (`kinsoku`, gắn chặt dấu ngoặc đóng `」` với trợ từ đi sau).

### Luật Riêng Kênh 1 (Đã hợp nhất lên mục Luật Riêng Kênh 1 phía trên & khóa cứng tại [`docs/KENH-01-KOSHITSU-REKISHI.md`](docs/KENH-01-KOSHITSU-REKISHI.md) từ `24/12/2026`)

### Luật Riêng Kênh 2 (`style: "kagaku"` — `2. Khoa học Vũ trụ & Trái Đất` / Phương án B, khóa chuẩn 16/12/2026)
1. **Định vị Nội dung — Giả định Sinh tồn Vũ trụ & Trái Đất Sát Sườn Người Nhật (`もしも地球が…`, `62–68 s`)**:
   - **CẤM TUYỆT ĐỐI** làm bản tin thuyết minh tàu thăm dò / vệ tinh xa xôi khô khan (như `Voyager 1` `#225` chỉ `221` view / `14.2s`, `Enceladus` `#233` chỉ `184` view / `11.0s`).
   - **Chỉ chọn đề tài Giả định / Thảm họa Vũ trụ – Trái Đất tác động trực tiếp tới cuộc sống người Nhật**: *Nếu Mặt Trăng rơi xuống Trái Đất thì bầu trời Tokyo ra sao?*, *Nếu oxy Trái Đất biến mất đúng 5 giây?*, *Nếu từ trường Trái Đất đảo cực / Mặt Trời tắt 8 phút?...*
   - **Công thức 5 nhịp giữ chân >30s**:
     1. **Hook `0.0 s` (`"quote": true`, `<= 42 chữ`)**: Đập thẳng cú lật ngược suy nghĩ đám đông ngay giây thứ 3–4 (cấm rào đón *「…ご存じでしょうか」*, *「…知っていますか」*).
     2. **Tác động trực diện lên Nhật Bản (`10–22 s`)**: Sóng thần/nhiệt độ/bầu trời ngay tại **Vịnh Tokyo, núi Phú Sĩ, tháp Tokyo, vệ tinh thời tiết `ひまわり` (`3万6000km`)**.
     3. **Đỉnh điểm Cơ chế Khoa học Thị giác (`22–44 s`)**: Giải thích hiện tượng vật lý cực đoan (như `ロシュ限界 1万8000km` xé Mặt Trăng thành vành đai Sao Thổ) bằng hình mô phỏng chuyển động rõ nét.
     4. **Cú lật Hậu quả Đáng sợ (`44–56 s`)**: *「美しい景色に見えますが、本当の悪夢はここからです」* — đẩy căng thẳng lên nấc cuối để khán giả không thoát ở giây 45.
     5. **Câu chốt Sự thật Đời thường (`56–65 s`, `ちなみに…`)**: 1 con số thực tế ví von đời thường cực dễ nhớ (vd *Mặt Trăng thật đang rời xa 3.8cm/năm bằng tốc độ mọc móng tay*) rồi cắt ngay.
2. **Luật Hình ảnh & Mô phỏng Chuyển động (`news/custom.py` chặn cứng)**:
   - **Hook `0.0 s` BẮT BUỘC 100% là Video `.mp4` chuyển động** thấy rõ hiện tượng ngay trong `0.2 giây`.
   - **Tối thiểu `16–22` cảnh cắt nhanh (`~3.0–3.6 s/cảnh`)** và **tối thiểu `>= 55–70%` là Video `.mp4` chuyển động**: kết hợp **video mô phỏng vật lý/bản đồ 30fps tự dựng bằng code Python/OpenCV (`1080×1920`)** + **video 4K thật của NASA/ESO**.
   - **Mọi cảnh đều phải hiện tiêu đề lớn phía trên (`y=300`)**: Dùng `"value"` + `"headline"` (hoặc `"headline"` tự fallback sau bản vá `news/render.py`), mọi sơ đồ ngang đặt `"fit": "contain"`, loại bỏ cảnh tối đen `>75%` màn hình, luôn bật `"enhance": true`.


### Luật Riêng Kênh 6 (`style: "kiroku"` — `6. Thế chiến 2`, khóa chuẩn 16/12/2026)
1. **Nhịp phim tài liệu chiến sự nhanh & Phá điểm gãy `0:02` (`62–68 s`, `speed: 1.20–1.24`, khóa bởi `kiroku_problems`)**:
   - **Hook `0.0 s` (`Scene 1, Picture 1`) BẮT BUỘC 100% là Phim tư liệu chiến sự `.mp4` (`video:` Commons/NARA) hoặc Bản đồ vòng vây động `tools/kiroku_zu.py`** (tuyệt đối cấm mở `0.0 s` bằng ảnh chân dung thẻ tĩnh; đổi sang shot 2 ngay ở `~2.5 s`, câu 1 ngắn đanh `<= 42 chữ` nêu thẳng con số/nghịch lý chiến cuộc).
   - Luôn bật `"fx": {"motion": true, "depth": true, "text": true, "face": true, "enhance": true, "gentle": true, "window": true}` (khung cửa sổ `1:1` `880×880` dưới tiêu đề cố định trên đỉnh; `headline` của Scene 1 tối đa `2 dòng × ~15 chữ`).
2. **Cấu trúc Hình ảnh & Sơ đồ Chiến sự (`>= 15` cuts)**:
   - Gồm **`>= 4` đoạn phim tư liệu `.mp4`** + **`>= 2–4` bản đồ/sơ đồ động `tools/kiroku_zu.py`** (`chizu` đường tiến quân, `sunpou` so sánh kích thước/tầm bắn, `kazu` tương quan lực lượng; lưu ở `stories/media/<story>/<name>.mp4` kèm `<name>.zu.txt` và `<name>.credit.txt`, đặt `"focus": [0.5, 0.12]`, `"move": "hold"`) + ảnh tư liệu lịch sử thật.
   - **An toàn hình ảnh tuyệt đối (chống gậy TikTok)**: Cấm 100% ảnh thi thể, vết thương hở, máu me, cảnh hành quyết hoặc cờ phát xít (`ハーケンクロイツ`). Khi lời đọc nhắc con số thương vong, dùng chân dung khi còn sống, tàu/địa danh, đài tưởng niệm hoặc biểu đồ `kazu`.

> *(Lịch sử các khung thử nghiệm cũ trước ngày 16/12/2026 đã được tách sang [`docs/HISTORY.md`](docs/HISTORY.md) để tránh nhiễu luật cũ).*

## Story format, pictures and preview (used by `AGENT_JNEWS.md`)
1. Write `stories/<date>-<short-name>.json` (see `stories/mau-boj.json`; file name in ASCII letters, digits, `.`,
   `_`, `-` only) and push it to `main`. Every story file added, changed or renamed in a push gets its own run.
   - `title` (not shown in the video), `date` (shown on screen), `source` (shown as 出典; leave out if there is
     none), `stage: "find"`, `issue` (the issue number: the workflow then moves its labels, comments and calls
     Claude after each step).
   - `scenes`: one idea each. `label` (short tag), `headline` (≤ 2 lines, `\n` between; longer ones get a smaller
     font, up to 3 lines), `lines` (a list: the script, in Japanese, sentence by sentence — the
     owner's script as improved, common rule 7), optional `value` (a big figure such as `0.5％`) and `evidence` (small text).
     Where they appear: on a picture scene, headline, then value, then evidence under each other below the picture
     (evidence only if it fits above the captions — the preview prints a warning when it does not); on a text card
     (no picture), headline, value, then evidence. A card shows nothing else: no title, so give a text card an
     `evidence` or a `value`. A line the voice may misread is written `{"text": "caption", "say": "reading in kana"}`.
   - Optional `style`: `"news"` (dark blue, default) or `"paper"` (pale yellow old newspaper, serif type), and
     `kicker`: the red tag at the top (default `日本のニュース`; e.g. `皇室の物語` for a story that is not news).
   - `"style": "story"` (trial of 15/11/2026, the owner compares it with `paper`): the old-newspaper page for a
     story told in pictures: the picture fills most of the page, the scene's `era` (`"1921年"`, `"昭和初期"`)
     stands at the top instead of the date, the headline lies on the foot of the picture, the captions are printed
     on the page. Also usable in any frame: a line `{"text": …, "quote": true}` is printed big on the foot of the
     picture, over a soft dark band, while it is spoken (instead of the caption); the faces above stay bright
     (owner, 17/11/2026, and again on 18/11/2026 against printing it on the paper under the picture: "kiểu này thì
     hợp lí hơn" about `masako-rikon`). Never darken the whole picture; a picture `"tone": "sepia"` / `"mono"` / `"color"`
     (sepia for the old years, colour as the story reaches today); `"music": {"pick": "<k>-<n>", "volume": 1}`
     from a search `music:<words>` (recordings on Wikimedia Commons with a free licence, e.g. `music:Gymnopédie
     Satie piano`; index.json gives title, `seconds` and licence; the piece loops, fades in and out, about 17 dB
     under the voice, credited on screen and in credits.txt); `"pace": {"speed": 0.92, "line_pause": 0.35,
     "scene_pause": 0.5}` (slower voice, silence after each line, more around a quote and at the end of a scene).
   - `"style": "goods"`: the stopped goods-ranking frame (kept in the engine so old stories validate and render; see
     "The stopped kinds" above).
   - `"fx": {"motion": true, "depth": true, "text": true, "face": true, "enhance": true}`: the picture effects.
     **The owner switched the first four on for this channel on 17/11/2026 and the fifth on 26/11/2026 ("đẩy công
     cụ lên luôn, cho vào bước phù hợp"): every new story carries this line with all five**; stories made before
     are not changed (a story without `fx` renders exactly as before). What each one does:
     - `enhance` (`news/enhance.py`): before a picked picture goes into the frame, in the preview as in the
       render, a dull one gets its light back (a light stretch, the colours kept) and a small one (shorter side
       under 1100 px) is enlarged by Real-ESRGAN, mixed 60/40 with the plain enlargement so that skin keeps its
       grain (the model alone looked painted on faces). 5–7 seconds a small picture, about 40 seconds a video.
       The model is in the repository (`news/upscale_x4.onnx`, BSD 3-Clause); it needs numpy and onnxruntime, as
       `depth` does, and without them the run log says `warning: enhance effect off` and the picture is enlarged
       the plain way. A picture that must stay as it is gets `"enhance": false` in its picture entry. **It does
       not save a poor picture**: one that is blurred or under about 640 px is still changed for a better one;
     - `motion`: the camera has a light rhythm, a little quicker at first, and keeps moving to the end of the
       picture (owner, 19/11/2026: "nhiều ảnh trông như không chuyển động gì": the moves are now 25–45 % for
       `push-in`/`pull-back`, `close-up` keeps closing in, `hold` drifts; no picture may look still);
     - `depth`: a picture that fills the frame gets a light depth (things near the camera move a little more
       than things far away; a depth map by Depth Anything V2 Small, about a second a picture). A **flat picture
       (a document, a newspaper page, a collage, a chart, a screenshot) gets `"depth": false`** in its picture
       entry (`{"pick": "3-2", "depth": false}`): on it the depth map is wrong and the picture would bend. A
       picture with `"fit": "contain"` never gets it;
     - `text`: the tag, the headline and a quote come in piece by piece, and the caption is there from the start,
       paler, and darkens from left to right as the voice reads it — at the real moment of each character (the
       lengths of the sounds VOICEVOX gives: exact at every pause and for kana, kanji share the sounds of their
       phrase), and each caption starts when the voice reaches it;
     - `face`: the large text (headline, quote, year, captions) is set in Shippori Mincho B1 ExtraBold (SIL Open
       Font License; the workflow fetches it into `fonts/`, not kept in the repository).
     `motion` and `depth` act on pictures that carry a `move` (step 3), so give every picture one. On GitHub the
     render of a story with `fx` installs what the effects need (`.github/workflows/news-video.yml`, step "Hiệu
     ứng hình"); if that fails the video is still made, with flat pictures or the usual typeface, and the run log
     says `warning: depth effect off` or `warning: display font … not found`: say so in the closing comment. To
     preview with the effects here: `pip install numpy opencv-python-headless onnxruntime`, the typeface in
     `fonts/ShipporiMinchoB1-ExtraBold.ttf` (or `NEWS_DISPLAY_FONT=<file>`); the depth model is downloaded on
     first use (99 MB, or `DEPTH_MODEL=<file>`).
   - `searches`: Wikimedia Commons searches, numbered from 1 in order (English works best; `incategory:"…"` for a
     person, building or place). A search `web:<words>` is a free web image search
     (Yahoo! JAPAN, else Bing, else DuckDuckGo; Japanese words work; stock sites with watermarks are left out) and `url:<picture> [<page>]`
     takes one picture (`file:stories/media/…` a picture kept in the repository); their licence is unknown and the site is credited. Only append to the list later: the picks use the numbers, and a pick whose search
     text changed is refused.
   - **Wider search (owner, 19/11/2026: "có cách nào để tìm hình ảnh mở rộng ra ko" → all three):**
     - `web:` looks further: three result pages of Yahoo! JAPAN (about 55 candidates, 20 before), **20 pictures
       kept** (12 before; with a wish, the best 20 of 45). A picture its own site will not give (hotlink refused, a
       page instead of a picture) is taken from the search engine's own full-size copy, still credited to its
       site; a picture the engine says is under 400 px is not even loaded.
     - `page:<address of one article>`: **the pictures that article shows** (up to 20): the page's own picture
       first, then the pictures in the order of the page, each in its largest version, without the page's header,
       footer, menus, side columns and furniture. `"page:https://www.jprime.jp/articles/-/30126"`. For a press
       article or a photo page found by a `web:` search (the `page` of a result in `index.json`) that has more
       pictures of the same event. Credited to the site, licence unknown, as `web:`. A page the site refuses is
       `"unusable"`. Tried on eight press sites on GitHub: between 2 and 20 pictures a page.
     - `jps:<Japanese words>`: **Japan Search** (jpsearch.go.jp), the shared catalogue of Japan's archives,
       libraries and museums (the National Diet Library, city libraries and archives, university collections, the
       cultural-heritage sites): old prints, paintings, photographs, objects, the records catalogued as pictures
       first. Only records with a picture and rights that allow use (public domain, CC0, CC BY, CC BY-SA), up to
       12, credited to the holding site with the licence. `"jps:関東大震災"`, `"jps:土偶"`, `"jps:紫禁城"`. **Search a
       thing, a place or an event, not a person**: a name brings mostly books about that person, whose cover scans
       are left out. For history before about 1950. **A modest source**: tried on GitHub (19/11/2026), of six
       searches two brought 12 pictures (`関東大震災`, `土偶`), two brought 1–2 (`富士山 浮世絵`, `紫禁城`) and two
       names of people none (`西太后`, `明治天皇`). The pictures of ColBase (the national museums) and of the Tokyo
       museums cannot be loaded at present (their addresses in the catalogue answer 404 and 403; the ColBase
       pages are built by script), so those records are passed over. Use it beside `wiki:` and `web:`, not instead.
     A wish ` => …` works on `page:` and `jps:` as on `web:`.
   - Two more kinds of search (17/11/2026, `news/find.py`; the owner found the videos short of fitting pictures):
     - `wiki:<name or Wikidata item>`: every picture **about one thing** (a person, a place, a building, an
       event), through its Wikidata item: the item's own pictures, the pictures of its Japanese and English
       Wikipedia articles, its Commons category, photos taken at its coordinates. Up to 24, the most to the point
       first, free licences with author and licence for `credits.txt`. `"wiki:美空ひばり"`, `"wiki:日本銀行"`; the name
       is the title of its Wikipedia article (Japanese or English), or the item itself (`"wiki:Q17"`) when a name
       fits several things. `index.json` says which item was found (`"wikidata"`: id, label, description, `coord`):
       check it is the right one. **Write one `wiki:` search for every person and place of a story, before the
       `web:` searches.**
     - `geo:<lat>,<lon> <metres>`: Commons photos taken around a point, nearest first, whatever they are called
       (up to 12; 500 m when no distance is given): `"geo:35.6852,139.7528 400"`. The coordinates of a `wiki:`
       item are in `index.json`.
   - A wish (17/11/2026): ` => <what the picture must show, in English>` at the end of a `wiki:`, `geo:`, Commons
     or `web:` search, e.g. `"web:美空ひばり 東京ドーム 1988 => a woman singing on a large stage in a feathered dress"`,
     `"Tokyo residential houses => rows of small houses in a Japanese neighbourhood"`. The machine then looks at
     more pictures than it keeps (Commons 50, web 45, `wiki:` 60), scores each against the wish (CLIP) and keeps
     the best, best first (8, web 20, `wiki:` 24); pictures that do not show the wish (score under 0.18) or look
     unsuitable are left out, so a group can come back small or empty: then ask with other words. The score is
     `match` in `index.json` and `~0.31` on the contact sheet (about 0.30 and more: it shows the thing; near 0.20:
     doubtful). The wish is always English (CLIP does not read Japanese; `news.custom` refuses another script);
     the search words before it stay Japanese for `web:`. Use a wish when a search brings many pictures of the
     wrong moment or thing; a search without a wish keeps the order of its source, as before. When the ranking
     could not be installed on GitHub, the wish is ignored (`"ranked": false` in `index.json`). The wish is part
     of the search text: never add one to a search that was already run (append a new search instead).
   - Check before pushing: `python -m news.custom stories/<name>.json` lists every problem (unknown keys such as
     `photos`, `lines` not a list, bad `focus`/`fit`, missing fields) and the scenes without a picture.
2. The push runs the workflow (find stage, ~2 min). First check that the run for your commit succeeded (the
   session's GitHub tools `actions_list` / `actions_get`); then `git fetch --depth 1 origin +refs/heads/renders:refs/remotes/origin/renders` and check that
   `<name>/find/status.json` has your commit (`commit`) before trusting the folder. Look at
   `<name>/find/sheet_<k>.jpg` yourself. A search with no usable picture has no `sheet_<k>.jpg` (0 results in
   `index.json`). Two things can go wrong with a search, and they are not handled the same (19/11/2026):
   - **Its source did not answer** (network, Wikimedia refusing, no web search engine answering): `"error"` in
     `index.json`, the run is red and `status.json` says `"outcome": "partial"` — run it again (re-run the job, or
     Run workflow → `story` + the name) and only the failed searches are tried again.
   - **It cannot work as written**: a `wiki:` name that names nothing, a `url:` picture the site refuses (403,
     404), that is too small (under 400 px), is not a picture, or did not load in two tries. It has `"unusable"`
     (the reason) in `index.json`, is **never tried again**, and the run stays **green** (the issue comment and
     the run's summary name it): running the find again changes nothing. Append another search instead: the exact
     title of the Wikipedia article or the item `Q…`, a `web:` search, another address of the picture.
   A `url:` picture that another search already found is kept all the same (`"same_as": "<k>-<n>"` names the pick
   it repeats): they are the same picture. If a scene has no fitting picture, append searches
   and push again.
3. Put the picks in the scenes: `"photo": "<k>-<n>"`, or `{"pick": "<k>-<n>", "focus": [x, y]}` (the point kept in
   the frame, 0–1) or `{"pick": …, "fit": "contain"}` (whole picture: portraits, charts), or a list of 1–4 of these:
   the scene shows them one after the other. How a picture moves and how a scene arrives is your choice, by the
   meaning of the lines (owner, 14/11/2026): `"move": "<name>"` in a picture entry, `"cut": "<name>"` and `"why":
   "<one short Vietnamese sentence>"` in the scene, from the table "Bảng cách edit" in `AGENT_JNEWS.md` (moves:
   `push-in`, `pull-back`, `pan-right`, `pan-left`, `rise`, `fall`, `close-up`, `reveal`, `punch-in`, `hold`;
   cuts: `fade`, `page`, `hard`, `dip`). Without them the old automatic choice stays. The preview prints the list
   of edits and writes it to `edits.md`. Owner, 19/11/2026: a scene over 6 seconds of words gets 2 pictures, under
   that 1 is enough (14/11/2026: a new picture every 4–5 seconds; two a scene until 19/11); the video moves: pictures zoom or pan (a different way each), fade into each other, the scene text
   slides in, captions fade in, scenes change with a cross-fade (`news`) or a page turn plus film grain (`paper`). Preview before rendering:
   `python -m news --story stories/<name>.json --pictures <find folder> --stills <out>` and look at `sheet.jpg`
   (needs `sudo apt-get update -qq && sudo apt-get install -y fonts-noto-cjk` and `pip install -r requirements.txt` for budoux; `<find
   folder>`: `git archive origin/renders <name>/find | tar -x -C <dir>`). It also checks the picks against the
   find `index.json` and lists the scenes without a picture. Then **review the pictures** (owner, 18/11/2026):
   `python tools/review_picks.py stories/<name>.json <find folder> <stills folder>` puts every pick beside the
   words spoken while it is on screen and its source title; check each row as `AGENT_JNEWS.md` §2 step 5 says
   (right person, place, event and era for those words; the picture rules of the edit above: the first picture,
   faces whole and seen; clean and sharp),
   re-pick and review again until every row passes. Only then set `stage: "render"` and push.
4. The render (~3–6 min) replaces `renders/<name>/` (keeping `find/`): `video.mp4`, `subtitles.srt`,
   `sources.json` and `credits.txt` (picture credits; `credits.txt` is for the video description), `caption.txt`
   (the posting caption, see below), `stills/sheet.jpg`, `status.json`. Check the run succeeded and that
   `status.json` has your commit (an old video stays there when a render fails). Look at the stills and the
   subtitles, then give the owner the links
   `https://github.com/maihaianh2911-bit/japan-news-video-factory/blob/renders/<name>/video.mp4` (and
   `subtitles.srt`, `credits.txt`, `caption.txt`), and say which scenes have no picture and why. GitHub refuses a file over 100 MB, so the video is
   kept under about 88 MB: full quality up to about 1 min 50 s, a lower bitrate beyond (`news/render.py`). Old
   videos are deleted from `renders` every week (`renders-cleanup.yml`: issue closed for 2 days, or no activity
   for 14 days; `mau-boj` always stays), so tell the owner to download the video.

### Posting caption (owner, 16/11/2026: every video comes with its caption)
Each video has `captions/<name>.txt` beside the story (UTF-8, Japanese, ≤ 2000 characters; example `captions/2026-11-16-nobuko.txt`):
   line 1 a hook title (≤ 80 characters, true to the script), then 2–4 short sentences on the video, a blank line,
   one line of 5–8 hashtags (`#皇室 #昭和 #歴史 #shorts` as fitting), a blank line, and the credit line
   `画像出典: <元動画 when source-video pictures are used>、<main sites> ほか（写真・音楽の全出典は credits.txt）`.
   Only facts of the script. **A video that tells a rumour gets a correction note** (owner, 19/11/2026): 1–3 lines
   starting with ※, between the sentences and the hashtags, saying which part is a rumour and what is known, e.g.
   `※〇〇という話は、一部で噂として伝えられているもので、事実とは確認されていません。`
   `python -m news.captions captions/<name>.txt` checks it (`python -m news.custom` too).
The render publishes it as `renders/<name>/caption.txt` beside `video.mp4`. A push that changes only the caption
(the story file unchanged) does not voice, search or render again: the workflow only adds `caption.txt` to the
finished folder (`tools/publish.sh` with `PUBLISH_MODE=add`, which leaves `video.mp4` and the rest as they are).
Write the caption before the closing comment and link it there next to the video, subtitles and `credits.txt`.

Owner, 14/11/2026: pictures may come from anywhere on the web (`web:` searches), for the best pictures; the owner
was told about the copyright risk and accepted it. Owner, 12/11/2026: a video with only a few pictures is not acceptable. Give every scene its own fitting
picture: write a `wiki:` search for every person and place, 2–3 searches per scene from the start, and search again until each scene has one; a text card is
the exception (pure figures), and the owner is told which scenes have none and why. Wikimedia refuses requests from Claude's cloud session (429), which is why
the search runs on GitHub. The voice engine runs only on GitHub (Docker).

## Changing the pipeline
`python3 -m compileall -q news`, `python -m news.custom` on every story, `python tools/find_test.py` (the picture
search on made-up answers: no network, no torch), and a stills preview of
`stories/mau-boj.json` (look at the sheet), and after a change to the frames or the encoder
`python tools/encode_test.py stories/mau-boj.json <find folder> <out>` (3 seconds of real video in both frames,
needs ffmpeg) and `python tools/edits_test.py stories/mau-boj.json <find folder> <out>` (every move and cut of
the catalogue: look at `moves.jpg` and `cuts.jpg`) and `python tools/fx_test.py stories/mau-boj.json <find folder>
<out>` (the picture effects: the caption timing on a made-up voice answer, stills with the effects on, which must
differ from the plain ones; needs the libraries, the model and the typeface named under `fx` above; look at
`<out>/fx/sheet.jpg`). `stories/mau-boj.json` has no `move`/`cut` and no `fx` on purpose: its
stills must stay the same, which proves that old stories render as before. A push of code to `main` runs the same check on GitHub, offline (no voice, no live sources; the
stills are in the run's Artifacts), also when the same push carries a story. The live demo (`--demo`, boj.or.jp + VOICEVOX)
runs only from Run workflow → `demo`. `tools/publish.sh` replaces a folder of `renders` as a whole and writes
`status.json`. Never touch secrets. No pull requests unless asked.
