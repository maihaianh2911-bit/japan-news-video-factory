# Japan News Video Factory (Kho Trung Tâm 14/14 Kênh Nhật — Cập nhật 16/12/2026)

Hệ thống sản xuất video dọc `1080 × 1920` bằng tiếng Nhật vận hành tập trung toàn bộ **14/14 kênh chính thức** (`1..14`; hồi sinh kênh `3` khung `jintai` và kênh `11` khung `tabi` từ `16/12/2026`). Toàn bộ khâu nghiên cứu đề tài cho khán giả Nhật `35–75+`, viết kịch bản, đo phát âm `VOICEVOX:青山龍星`, tìm ảnh/video (`wiki:`, `jps:`, `nasa:`, `video:`, `web:`), vẽ bản đồ vệ tinh `国土地理院` (`news/chiri.py`), sân khấu ẩn dụ Neon (`news/neon.py`), bảng tin `2ch` (`news/talk.py`) và xuất video âm lượng chuẩn phát sóng (`-9.3 dB`) đều chạy thống nhất tại kho này.

## Bảng 14/14 Kênh Đang Chạy (`python tools/video_issue.py --list`)

| Kênh | Nhãn Phiếu | Khung (`style`) | Định hướng nội dung & hình ảnh (Tệp Nhật 35–75+, 0% trùng lặp) |
| :---: | :--- | :---: | :--- |
| **1** | `1. Hoàng gia Nhật & Thiên hoàng` | `magazine` | Hoàng gia Nhật (Shōwa & Reiwa) + Đối đầu/quyết định lịch sử xoay quanh Thiên hoàng thời Thế chiến 2 (ưu tiên xoay quanh Thiên hoàng trước, xung đột gắt). Nhạc sáo chủ kênh. |
| **2** | `2. Khoa học Vũ trụ & Trái Đất` | `kagaku` | Vũ trụ, Hành tinh & Thiên văn kỳ thú (`宇宙と地球の衝撃科学`) — video `.mp4` & ảnh 4K Public Domain NASA/ESO không khung che + dải thông số mảnh. |
| **3** | `3. Cơ thể người & Não bộ` | `jintai` | 3 trụ Phản xạ cơ thể tự thử được ngay, Bí ẩn Não bộ/Giấc ngủ & Giới hạn sinh học (`人体の衝撃科学` / `脳と睡眠の謎` / `体の不思議チェック`, 0% thực phẩm K9 & 0% giao tiếp K13) — >=40% Video 4K + sơ đồ lâm sàng `jintai_zu` + vòng ngắm sinh trắc & thẻ `人体データ`. |
| **4** | `4. Động vật & Sinh vật Biển sâu` | `yasei` | Giải mã sự thật hài hước & sinh tồn của Động vật & Sinh vật biển (`おもしろ動物・深海の裏生態`) — khung Video `1080×1020` trên nền đen + chữ cà khịa Kansai Vàng (`news/yasei.py`). |
| **5** | `5. Quy luật ngầm Xã hội & Tiền bạc` | `ura` | Châm biếm phân hóa giàu nghèo & quy luật ngầm công sở Nhật (`社会の裏ルール`) — tranh manga châm biếm 2D Nhật full `9:16` + chữ Mincho giữa ngực (`news/ura.py`). |
| **6** | `6. Thế chiến 2` | `kiroku` | Hồ sơ Thế chiến 2 & Thời Shōwa (`1930–1975`) — phim tư liệu Public Domain + bản đồ chiến sự `tools/kiroku_zu.py` + ảnh tư liệu mở sáng ngay từ `0.0s`. |
| **7** | `7. Mẹo Ô tô & Đời sống` | `okane` | Mẹo Ô tô/Bằng lái xe, Tiền điện gia dụng & Luật mới/Lừa đảo sát sườn người Nhật — vật thật + khoanh đỏ `0.0px drift` (`news/okane.py`). |
| **8** | `8. Giai thoại Edo – Chiến Quốc` | `edo` | 2 trụ **Đời sống dân thường Edo (`江戸の暮らし` / `江戸の裏知識`)** & **Luật ngầm/Hình phạt Edo – Chiến Quốc (`江戸秘録`)** — tranh `浮世絵・絵巻` thật (`jps:`, `wiki:`), sơ đồ vật giá/nhà trọ/bản đồ `kiroku_zu` (`kurashi`/`chizu`/`kazu`), thẻ `江戸史料` & tranh AI cùng nét bù cảnh thiếu. |
| **9** | `9. Thực phẩm & Sức khỏe` | `shoku` | Soi nhãn Thực phẩm Siêu thị, Phụ gia & Sống thọ tuổi 40+ (`食と健康の裏知識`) — ~50% Video B-roll thực phẩm + ~50% ảnh hàng Nhật thật + thẻ `原材料チェック`. |
| **10** | `10. Đền chùa & Lễ nghi Nhật` | `jinja` | Bí ẩn Đền chùa, Tâm linh Thần đạo & Phép tắc truyền thống (`神社・風習と日本の禁忌`) — ảnh 4K & B-roll đền Thần đạo không khung che + chữ Mincho sơn son thếp vàng. |
| **11** | `11. Du lịch – Phương tiện & Thế giới` | `tabi` | 3 trụ Máy bay/Siêu du thuyền, Khách sạn/Sân bay/Công trình kỳ dị & Luật lạ Du lịch Thế giới (`旅と乗り物の裏知識` / `世界の衝撃雑学` / `ホテルと空港の謎`) — >=45% Video 4K + ảnh thật Commons + thẻ `現地データ`. |
| **12** | `12. Truyện 2ch gia đình A` | `2ch` | Truyện bảng tin `2ch` gia đình – điều dưỡng cha mẹ già – thừa kế lật kèo (`news/talk.py`). |
| **13** | `13. Tâm lý người trưởng thành` | `neon` | Tâm lý & câu nói cấm kỵ tuổi `35–75+` — bố cục 3 tầng thẻ trắng Mincho + sân khấu cắt giấy Washi 25 ẩn dụ + phụ đề trượt (`news/neon.py`). |
| **14** | `14. Bí ẩn Bản đồ & Địa lý` | `chiri` | Bí ẩn bản đồ & địa lý Nhật Bản — bản đồ tô mảng màu tương phản cao viền trắng + vòng tâm chấn + thẻ ảnh thực địa (`news/chiri.py`). |

## Quy trình dựng video chuẩn

1. **Mở phiếu đúng kênh (`python tools/video_issue.py --list` xem bảng 14 kênh đang chạy):**
   ```sh
   python tools/video_issue.py <số kênh> "<tiêu đề tiếng Nhật>" "<ý chính tiếng Việt>"
   ```
2. **Tìm tư liệu, kiểm tra và xuất video:**
   - Kiểm tra phát âm & thời lượng thực tế với `VOICEVOX`: `python tools/readings.py stories/<tên>.json` và kiểm tra cú pháp/kênh: `python -m news.custom stories/<tên>.json` + `python tools/video_issue.py --story stories/<tên>.json`.
   - Đẩy lên `main` để GitHub Actions chạy song song (tìm ảnh/tư liệu ở `stage: "find"`, tạo giọng & xuất `.mp4` ở `stage: "render"`), hoặc dựng trực tiếp kèm kiểm tra từng khung hình.
   - Tải và đặt tên file chuẩn theo kênh khi giao: `python tools/video_issue.py --deliver stories/<tên>.json <thư mục>` (`kenh<N>-<tên>.mp4` và `kenh<N>-<tên>-caption.txt`).

Kết quả xuất lên nhánh `renders`, thư mục `<tên>/`: `video.mp4`, `subtitles.srt`, `credits.txt`, `caption.txt`, ảnh tĩnh `stills/` và `status.json`. Quy tắc từng kênh: `CLAUDE.md`, danh sách chống trùng: `DA-LAM.md`. Nhãn kênh trên GitHub được đồng bộ bằng `python tools/video_issue.py --labels`.

## Ghi chú 17/11/2026: tìm ảnh tốt hơn (đã vào bản chính)

Vì video hay thiếu ảnh hợp, phần tìm ảnh được làm thêm ba việc. Phần này **đã vào `main` ngày 17/11/2026** (chủ kênh: "đưa tất cả các phần đã cải thiện lên nhánh chính đi"). Khi đưa vào chưa chạy thử trên GitHub: video đầu tiên sau ngày này là lần chạy thật đầu tiên, nên xem kỹ nhật ký bước tìm ảnh.

1. **Tìm theo tên người, tên nơi chốn** (`wiki:`): chỉ cần ghi tên một người, một nơi, một tòa nhà, máy lấy luôn các ảnh nói về chính người hay nơi đó trên Wikipedia và kho ảnh Wikimedia (tối đa 24 ảnh), có sẵn tên tác giả và giấy phép dùng tự do.
2. **Tìm ảnh chụp quanh một địa điểm** (`geo:`): ghi tọa độ và bán kính, máy lấy các ảnh chụp ở quanh đó.
3. **Nói rõ ảnh phải có gì**: Claude ghi thêm một câu tả bằng tiếng Anh sau từ khóa (ví dụ "một phụ nữ đang hát trên sân khấu lớn"); máy xem nhiều ảnh hơn, chấm điểm từng ảnh theo câu tả đó, giữ những ảnh đúng nhất và bỏ ảnh lạc đề. Nếu GitHub không cài được bộ chấm điểm thì máy tìm như cũ.

Ngoài ra máy tải vài ảnh cùng lúc nên nhanh hơn, không chờ lâu ở trang web chết, và khi Wikimedia báo "quá nhiều yêu cầu" thì dừng hỏi tiếp trong lượt đó (lượt sau tìm lại phần còn thiếu). Kịch bản cũ không đổi gì. Chưa chạy thử trên GitHub.

## Ghi chú 19/11/2026: luật ảnh của phần edit (chủ kênh duyệt)

**Ảnh mở đầu (5 giây đầu):** (1) là ảnh đẹp nhất của cả video: nét, sáng, không mờ, không vỡ hạt; (2) thấy rõ mặt nhân vật chính, hoặc một nơi hay một vật người Nhật nhìn là nhận ra ngay; (3) khớp với câu mở đầu; (4) là ảnh chụp, không phải trang báo, tài liệu, ảnh ghép chữ hay ảnh có logo; (5) mặt nằm ở nửa trên của khung, không bị dòng chữ mở đầu che.

**Mặt người (mọi cảnh):** (6) cả khuôn mặt, từ trán tới cằm, nằm trọn trong khung suốt thời gian ảnh hiện, kể cả lúc zoom hay lia; (7) chữ trên hình không đè lên mặt; (8) ảnh nhiều người thì người đang được nhắc tới phải rõ nhất; (9) cảnh nói về một người thì không dùng ảnh mà mặt người đó quá nhỏ.

**Mọi ảnh:** (10) không tìm được ảnh đạt thì tìm thêm; vẫn không có thì báo chủ kênh cảnh nào thiếu, không lấy ảnh kém cho xong.

Chủ kênh không nhận hai ý "một ảnh chỉ dùng một lần" và "ảnh cuối cũng phải đẹp", nên đó không phải luật.

Máy tự xem giúp ba việc khi xem trước: ảnh mở đầu quá nhỏ hoặc là ảnh tài liệu; mặt bị khung cắt hay trôi ra ngoài lúc ảnh chuyển động (kèm gợi ý cách canh khung nếu canh được); mặt nằm dưới dòng chữ. Những ý còn lại Claude phải tự nhìn.

## Ghi chú 19/11/2026: chủ kênh đổi 6 luật

Chủ kênh đọc danh sách luật cứng và thấy mấy luật "ko hợp lí", rồi chọn lại như sau (áp dụng cho mọi kênh tiếng Nhật):

1. **Kịch bản chủ kênh gửi:** Claude được cắt, thêm, viết lại cho hay và cuốn hơn, giữ ý chính (trước: dịch sát, không sửa).
2. **Tin đồn:** kênh nào cũng được kể tin đồn và chi tiết chưa xác nhận, có câu kiểu "nghe nói" trong lời đọc và ghi chú đính chính (※) ở caption.
3. **Thêm thắt cho kịch tính:** được thêm cảm xúc, lời dẫn, cách kể. Điều duy nhất còn cấm: dựng ra sự kiện hay câu nói của người thật rồi kể như thật.
4. **Câu kết:** tự do, miễn hay (trước: phải quay về câu mở đầu, không được hỏi người xem).
5. **Giọng và nhạc của video chủ kênh gửi:** được dùng. Rủi ro đã nói: nhạc có bản quyền dễ bị YouTube nhận ra (tắt tiếng, mất tiền quảng cáo, gậy), và dùng càng nhiều của video gốc thì càng dễ bị coi là "nội dung dùng lại". Máy dựng hiện chưa chèn được tiếng của video gốc: phải làm thêm và có bản thử cho chủ kênh duyệt.
6. **Số ảnh mỗi cảnh:** cảnh dài hơn 6 giây thì phải có 2 ảnh, dưới 6 giây thì 1 ảnh cũng được (trước: cảnh nào cũng 2 ảnh).

## Ghi chú 19/11/2026: tìm ảnh rộng hơn, và bớt báo đỏ giả

Chủ kênh hỏi "có cách nào để tìm hình ảnh mở rộng ra ko" và chọn làm cả ba hướng; thêm ý "video tao gửi thì được dùng hình ảnh/video trong đó".

1. **Tìm web rộng hơn** (`web:`): mỗi lần tìm máy xem khoảng 55 ảnh (trước là 20) và giữ 20 ảnh (trước là 12). Ảnh nào trang gốc không cho tải thì máy lấy bản sao cùng cỡ mà Yahoo! JAPAN đang giữ; nguồn ghi vẫn là trang gốc.
2. **Lấy ảnh trong một bài báo** (`page:` + link bài): máy lấy các ảnh lớn của đúng bài đó, tối đa 20 ảnh. Thử trên 8 trang báo: mỗi bài được từ 2 đến 20 ảnh.
3. **Kho lưu trữ Nhật** (`jps:`): Japan Search, nơi gộp thư viện quốc hội, thư viện và kho lưu trữ các thành phố, các trường đại học… Chỉ lấy ảnh được phép dùng (hết bản quyền hoặc giấy phép tự do), có ghi nơi giữ và giấy phép. Hợp với chuyện xưa (tranh, ảnh cũ, hiện vật); nên tìm theo sự việc, địa danh, đồ vật chứ không theo tên người. Nguồn này khiêm tốn: chạy thử 6 lần tìm trên GitHub thì 2 lần được 12 ảnh (động đất Kantō, tượng đất 土偶), 2 lần được 1–2 ảnh, 2 lần tìm theo tên người không được ảnh nào. Ảnh của các bảo tàng quốc gia (ColBase) và bảo tàng Tokyo hiện chưa tải được (link trong danh mục của họ bị hỏng hoặc bị chặn).
4. **Hình từ video chủ kênh gửi**: `tools/video_frames.py` bày mỗi cảnh của video thành một ô trên một tấm ảnh để Claude chọn, rồi cất hình đã chọn vào repo (ghi nguồn 元動画), cắt bỏ được phần chữ hay nền mờ. Đoạn video chuyển động thì chủ kênh cũng cho dùng, nhưng khung hình hiện chỉ hiện ảnh tĩnh: muốn chèn đoạn video phải làm thêm và có bản thử cho chủ kênh duyệt.
5. **Bớt báo đỏ giả**: nguồn ảnh không bao giờ lấy được (tên không có trong Wikidata, ảnh mà trang web từ chối) chỉ còn là một dòng ghi chú; máy không báo lỗi và không thử lại. Nguồn tạm thời không trả lời thì vẫn báo đỏ để chạy lại.

Không thêm Thư viện Quốc hội Mỹ: chạy thử trên GitHub mất 35 giây cho một lần hỏi và bị từ chối ngay lần hỏi thứ hai; các bộ ảnh hết bản quyền nổi tiếng của họ đã có trong Wikimedia Commons, nơi máy vẫn tìm.

## Ghi chú 17/11/2026: hiệu ứng hình (chủ kênh đã đồng ý bật cho kênh này)

Từ 17/11/2026, mọi video **mới** của kênh dùng bốn hiệu ứng của bản B (video Chiêu Hòa – Kuroyanagi đã gửi trong chat): máy quay có nhịp nhanh chậm, ảnh có chiều sâu mức nhẹ, tiêu đề và câu trích hiện từng dòng còn phụ đề đậm dần theo đúng lời đọc, và phông chữ Shippori Mincho B1 (phông miễn phí, giấy phép SIL OFL). Claude bật bằng dòng `"fx"` trong file kịch bản. Video cũ không đổi gì; muốn làm lại một video cũ với hiệu ứng thì nói trong phiếu.

- Phụ đề giờ đậm dần theo thời điểm thật của từng chữ do máy tạo giọng báo lại, không còn ước lượng theo số chữ.
- Ảnh phẳng (tài liệu, trang báo, ảnh ghép, biểu đồ) không dùng chiều sâu, để khỏi bị méo.
- Nếu GitHub không cài được thư viện hay không tải được phông chữ thì video vẫn được dựng, chỉ thiếu hiệu ứng đó (ảnh phẳng như cũ, hoặc phông chữ thường); Claude sẽ nói rõ trong phiếu.
- Mỗi lần sửa mã, GitHub tự dựng thử ảnh mẫu có bật hiệu ứng để chắc là thư viện, mô hình chiều sâu và phông chữ chạy được trên đó. Phần này chưa chạy thử trên GitHub lần nào; lần đẩy mã đầu tiên sẽ cho biết.

## Luồng tự tìm tin (chạy tay)

1. Đọc thông cáo từ [Ngân hàng Trung ương Nhật Bản](https://www.boj.or.jp/rss/whatsnew.xml) [Bộ Kinh tế, Thương mại và Công nghiệp Nhật Bản](https://www.meti.go.jp/press/index.html) và [Cục Thống kê Nhật Bản](https://www.stat.go.jp/data/cpi/sokuhou/tsuki/index-z.html). Nếu thiếu tin đủ mới và có đủ dữ kiện, ghi lý do trong run summary.
2. Dùng mẫu lời dẫn tiếng Nhật bám theo thông cáo. Tin về lãi suất và CPI có phần giải thích theo loại số liệu. Những tin khác dùng các câu trích có ghi nguồn từ thông cáo. Mục tiêu là 60–90 giây. Bản tin có thể ngắn hơn khi thông cáo ngắn.
3. Tìm ảnh đúng cơ quan trên Wikimedia Commons và lọc theo giấy phép. Ảnh được ghi rõ là ảnh tư liệu (資料写真), kèm credit. Các cảnh số liệu và tài liệu dùng nội dung gốc, ngày công bố và tên cơ quan. Khi thiếu ảnh phù hợp, cảnh mở dùng thẻ thông cáo.
4. Tạo giọng đọc tiếng Nhật với VOICEVOX:青山龍星, canh phụ đề theo lời đọc rồi xuất MP4. Video được lưu trong Actions để tải về.

## Chạy thử

Mở [Actions → Japan News Video](https://github.com/maihaianh2911-bit/japan-news-video-factory/actions/workflows/news-video.yml) rồi chọn **Run workflow**.

| Chế độ | Đầu vào |
| --- | --- |
| `story` | Tên file trong `stories/` (không có `.json`): tìm ảnh hoặc dựng video, theo `stage` trong file |
| `daily` | Tìm tin trong ngày hoặc hôm trước theo giờ Nhật |
| `demo` | Quyết định lãi suất BOJ ngày 24/01/2025, đánh dấu là tin cũ để thử dựng |
| `source` | Dán link thông cáo HTML của BOJ, METI hoặc trang CPI toàn quốc vào `source_url` |

Đẩy mã (không phải kịch bản) lên `main` chạy một bước kiểm tra không cần mạng: dựng ảnh tĩnh và 3 giây video thử của `stories/mau-boj.json`, không tạo giọng, không đọc trang BOJ. Video mẫu `demo` chỉ chạy khi chọn tay.

Khi job xong, tải `japan-news-video-<run>-<n>` trong **Artifacts**. Artifact được giữ 14 ngày. Chạy thử bằng nguồn cũ sẽ hiển thị ngày công bố trên video.

## Chạy trên máy

Cần Python 3.12, FFmpeg, font Noto Sans CJK JP và Docker. VOICEVOX chạy cục bộ, luồng cơ bản không cần API key.

```sh
python -m pip install -r requirements.txt
docker run --rm -p 127.0.0.1:50021:50021 voicevox/voicevox_engine:cpu-0.26.1
```

Mở terminal khác rồi chạy:

```sh
python -m news --demo
python -m news --plan-only
python -m news --url 'https://www.boj.or.jp/mopo/mpmdeci/state_2025/k250124a.htm'
```

Xem trước một kịch bản (không cần VOICEVOX, cần font Noto CJK và `budoux` trong `requirements.txt`):

```sh
python -m news.custom stories/mau-boj.json            # kiểm tra file kịch bản
python -m news --story stories/mau-boj.json --pictures <thư mục find> --stills /tmp/stills
```

`--plan-only` in nguồn và lời dẫn. Chạy dựng đầy đủ sẽ lưu kết quả trong `dist/`.
