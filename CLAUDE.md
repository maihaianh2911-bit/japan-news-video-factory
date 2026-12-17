# japan-news-video-factory — Production Specs

## 16/12/2026: Chốt Chính Thức Đủ 14/14 Kênh Vận Hành (`1..14`)
Từ ngày **16/12/2026** (ưu tiên cao nhất, thắng mọi dòng lịch sử cũ bên dưới):
- **Antigravity** phụ trách 100% quy trình khép kín (nghiên cứu đề tài cho khán giả Nhật **`35–75+`**, viết kịch bản, đo phát âm & thời lượng `> 61 s` bằng `VOICEVOX:青山龍星` qua `tools/readings.py`, tự tìm ảnh/video/bản đồ/neon, dựng song song trên GitHub Actions hoặc máy dựng, soi từng khung hình và bàn giao). Claude đã nghỉ hẳn.
- Toàn bộ **14/14 kênh đang chạy** (hồi sinh **Kênh `11`** với ngách **`Du lịch – Phương tiện & Thế giới`** khung `tabi` và hồi sinh **Kênh `3`** với ngách **`Cơ thể người & Não bộ`** khung `jintai` từ `16/12/2026`, `RETIRED = set()`) được gộp 100% về kho duy nhất **`maihaianh2911-bit/japan-news-video-factory`** (`FOCUS = {1..14}`).

### Bảng Đặc Tả 14/14 Kênh Đang Chạy (`python tools/video_issue.py --list`)

| # | Tài khoản | Nhãn Phiếu (`tools/video_issue.py`) | Khung (`style`) | Kiến trúc Kịch bản & Hình ảnh (Khán giả Nhật `35–75+`, 0% trùng chủ đề) |
| :---: | :--- | :--- | :---: | :--- |
| **1** | `54.7K` (Chủ lực RPM cao) | `1. Hoàng gia Nhật & Thiên hoàng` | `magazine` | **Hoàng gia Nhật (Shōwa & Reiwa) + Đối đầu lịch sử xoay quanh Thiên hoàng thời Thế chiến 2** (dấu `皇室の物語`, `皇室秘話`, `令和の皇室`, `皇室の話題`). **Ưu tiên viết xoay quanh Thiên hoàng (`昭和天皇`) & Hoàng thất trước**, chỉ làm bài có xung đột gắt / phản đòn / tình người mạnh (cấm bài thăm hỏi nhạt nhòa, cấm nhét ca sĩ/diễn viên). Nhạc sáo `owner-flute-1-long.mp3`. |
| **2** | `@user5586506705404` (`101K` view gốc) | `2. Khoa học Vũ trụ & Trái Đất` | `kagaku` | **もしもの地球・宇宙の衝撃シミュレーション (Nâng cấp Phương án B 16/12/2026)**: Bỏ hẳn bản tin tàu thăm dò khô khan (`Voyager`, `Enceladus` chỉ đạt 200 view); chỉ làm **Giả định Sinh tồn Vũ trụ – Trái Đất gắn trực diện vào Nhật Bản / Tokyo** (*Nếu Mặt Trăng rơi xuống Trái Đất*, *Nếu oxy biến mất 5 giây*, *Nếu siêu thiên thạch/siêu núi lửa thức giấc...*). **Hook `0.0 s` 100% là Video `.mp4` chuyển động + `18–24` cảnh cắt nhanh (`~3s/cảnh`, `>= 60%` là Video `.mp4` gồm clip mô phỏng Python/OpenCV 30fps tự vẽ + clip 4K NASA/ESO)** + tiêu đề lớn luôn hiện trên đỉnh `y=300` + dải thông số sát đáy `y=1726`. |
| **3** | *(Hồi sinh 16/12/2026)* | `3. Cơ thể người & Não bộ` | `jintai` | **人体・脳・睡眠のウラ科学** (dấu `人体の衝撃科学` / `脳と睡眠の謎` / `体の不思議チェック`, hồi sinh ngày 16/12/2026 theo mẫu `@毎日1分健康雑学` `2.0M` · `@wqta-manabiya` `8.6M` · `@eggtomato` `3.7M` · `@yukkuri_suugaku` `4.7M`): Khóa 3 trụ **① Phản xạ kỳ lạ & Cận cảnh cơ thể người ai cũng tự thử được ngay** + **② Bí ẩn Não bộ, Giấc ngủ, Ký ức & Giác quan** + **③ Giới hạn sinh học & Đặc điểm cơ thể hiếm gặp tại Nhật** (**0% trùng thực phẩm siêu thị/phụ gia K9, 0% trùng tâm lý giao tiếp xã hội K13, 0% trùng thú hoang K4**). **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` chuyển động + Tiêu đề lớn `MPLUS1p-Black` xanh ngọc sinh học `#4ff0c8` trên nền `jintai_shade` + Câu Hook `"quote": true` (`<= 46 chữ`, 0s câu mồi)**; bài `…選` đếm ngược **`第4位/第3位 → 第1位`**, cắt **`>= 15–18` cảnh (`>= 40–55%` Video `.mp4` + sơ đồ lâm sàng `jintai_zu` khóa `1:1` + ảnh giải phẫu/thực tế Commons `"enhance": true`)** + thẻ **`【人体データ】`** sát đáy & vòng ngắm sinh trắc `"jintai"` (`#4ff0c8` + `#ff2e4c`). |
| **4** | `@koshitsu_kioku` (`53.2K`, chưa nhảy RPM) | `4. Động vật & Sinh vật Biển sâu` | `yasei` | **おもしろ動物・深海の裏生態** (`news/yasei.py`, chốt 15/12/2026 theo mẫu kênh thú cà khịa Kansai): Giọng trầm nghiêm túc `青山龍星` (`speed: 1.20–1.24`, `line_pause: 0.04`) đọc văn nói bình dân (`実はコイツら…`) + **câu cà khịa Kansai (`ツッコミ`)**. **Nền đen `#000000` + Khung Video chuyển động `1080×876` chính giữa (`85–95%+` là Video `.mp4`, Hook `0.0 s` 100% Video, chỉ dùng ảnh 4K chỗ không có clip) + Chữ `MPLUSRounded1c` Trắng trên (`y=416`) / Vàng tươi `#ffe600` dưới (`y=1506`)**, nhạc nền dí dỏm `fluffing-a-duck.mp3`. |
| **5** | `@user3583451029447` (`14K` view gốc) | `5. Quy luật ngầm Xã hội & Tiền bạc` | `ura` | **社会の裏ルール・残酷な格差の真実** (`news/ura.py`, chốt 15/12/2026 theo mẫu `makotosan1.2`): Châm biếm phân hóa giàu nghèo, cơ chế thuế/tài sản & luật ngầm công sở Nhật (`65–78 s`, nhịp nhanh `speed: 1.18–1.22`, bỏ phễu bán khóa học cuối bài). **Tranh manga châm biếm 2D Nhật Bản (`日本風刺漫画・アニメ塗り`, nét mực G-pen + màu phẳng ấm, bối cảnh & con người Nhật 100%, khóa mẫu nhân vật qua `stories/media/library/ura-style/` — CẤM nét biếm họa tả thực kiểu châu Âu/phương Tây)** full `9:16` không thanh tiêu đề + **chữ Mincho giữa ngực trượt theo giọng đọc** (trắng viền đen · đỏ hook · dải đen viền vàng kim/đỏ · lật đen trắng giữa bài). |
| **6** | `@anohi_showa12` (`25.9K`, chưa nhảy RPM) | `6. Thế chiến 2` | `kiroku` | **昭和・大戦の歴史秘話** (`1930–1975`, nâng cấp phá điểm gãy `0:02` ngày 16/12/2026): Nhịp nhanh `62–68 s`, **Hook `0.0 s` BẮT BUỘC 100% là Phim tư liệu chiến sự `.mp4` (`video:` Commons/NARA) hoặc Bản đồ vòng vây động `tools/kiroku_zu.py`** (CẤM mở `0.0 s` bằng ảnh thẻ chân dung tĩnh, đổi sang shot 2 ngay ở `~2.5 s`, câu 1 ngắn đanh `<= 42 chữ` đập thẳng con số/nghịch lý). Tổng **`>= 15` cuts** gồm **`>= 4` phim tư liệu `.mp4` + `>= 2–4` bản đồ/biểu đồ `kiroku_zu.py` (khóa `1:1` ở `y=435..1005`) + ảnh tư liệu thật** dưới dải tối Navy đỉnh `alpha=222` + tiêu đề `50–66px` viền dày `5px`. |
| **7** | *(Chưa nhảy RPM)* | `7. Mẹo Ô tô & Đời sống` | `okane` | **暮らし・車・電気代の損しない裏ワザ** (`news/okane.py`, nâng cấp chuẩn `@ensutoking` / `エンスト大王`, bỏ hẳn kinh tế/trợ cấp/bảng chữ cũ): Khóa 3 trụ đề tài **① Ô tô, Bằng lái xe & Giao thông Nhật** (`中型車8t`, số bằng lái, nút `A/C`, xe cảnh sát chìm, vạch vàng, `ETC`) + **② Tiền điện & Gia dụng mùa đông/hè** + **③ Luật mới & Cảnh báo lừa đảo sát sườn người Nhật**. **Cấm tuyệt đối câu mồi (`0s` filler)**: Cảnh 1 (`0.0–4.8 s`) vật thật full `1080×1920` + **vòng/mũi tên đỏ bám chặt vật thể (`0.0px` drift)** + **3–5 dòng `MPLUS1p-Black` Đỏ/Vàng nổ đủ trong `1.0s` đầu** rồi **nhảy thẳng vào `第3位` / `1つ目` ở giây `~4.8`**; thân bài khung trên `1080×1350` + đáy đen, cắt **`16–22 cảnh` nhanh** (`2.8–3.4 s/cảnh`, `>= 3` cảnh khoanh đỏ) + phụ đề 3 màu Đỏ–Vàng–Trắng (`66–86px`) tại `y=1015`, giọng `青山龍星` văn nói `〜だよ / 〜注意して / 〜確認してね` (`62–65 s`). |
| **8** | `user5522168588157` (`11.3K`, `#221` `8.9K` view · `28.9%` full watch) | `8. Giai thoại Edo – Chiến Quốc` | `edo` | **江戸の暮らし・江戸戦国秘録** (3 dấu `江戸の暮らし` / `江戸の裏知識` / `江戸秘録`, bơm mạnh trụ **Đời sống Dân thường Edo** ngày 16/12/2026 trên nền công thức thắng `#221`): Xoay vòng **2 trụ lớn**: **① Đời sống, Vật giá, Ăn ở & Nghề lạ Dân thường Edo (`55–60%`)** (nhà trọ `裏長屋` 4,5 chiếu, buôn chất thải `下肥買い`, đồ ăn nhanh `屋台`, chữa cháy giật nhà `町火消し`, tiệm cho thuê mọi thứ `損料屋`, `銭湯`, `大奥`) + **② Hình phạt, Luật ngầm & Góc khuất Edo – Chiến Quốc (`40–45%`)** (`60–66 s`). **Frame `0` (`0.00 s`) hiện ngay 100% Tiêu đề lớn `ShipporiMinchoB1-ExtraBold` trên lớp `edo_shade` + Câu Hook `"quote": true` (`<= 46 chữ`, 0s SGK) + thẻ 2 phần `【江戸史料】` `28–36px` sát đáy**; bài `…選` bắt buộc đếm ngược **`第4位/第3位 → 第1位`**, bật **`"depth": true` & `"enhance": true`**, cắt **`>= 15–18` cảnh nhanh (`~3.8s/cảnh`)** gồm tranh `浮世絵・絵巻` thật (`jps:`, `wiki:`), **`>= 1–2` sơ đồ đời sống/vật giá `"kurashi"` hoặc bản đồ `"chizu"` (`tools/kiroku_zu.py` khóa `1:1`)**, ảnh bảo tàng phục dựng (`深川江戸資料館`...) & 2–3 tranh AI nét khắc gỗ (`※一部イメージ画像を含みます`). |
| **9** | *(Chưa nhảy RPM, `#228` `10.7%` vs `#239` `2.9%` full watch)* | `9. Thực phẩm & Sức khỏe` | `shoku` | **食と健康の裏知識** (nâng cấp phá điểm gãy `0:02` & vực `Completion Rate` ngày 16/12/2026): Soi nhãn thành phần siêu thị, phụ gia & ăn đúng sống thọ tuổi `40–75+` (**chỉ nêu danh mục chung** như `コーヒーフレッシュ`, `加糖の飲むヨーグルト`, `菓子パン` — **CẤM 100% tên thương hiệu & bao bì lộ logo hãng**). **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` B-roll thực phẩm chuyển động + hiện ngay Tiêu đề lớn `MPLUSRounded1c-ExtraBold` trên lớp `shoku_shade` + Câu Hook `"quote": true` (`#ffb703`, `<= 46 chữ`, 0s rào đón)**; bài `…選` bắt buộc đếm ngược **`第4位/第3位 → 第1位`**, cắt **`>= 15–18` cảnh (`>= 45–55%` Video `.mp4` B-roll + ảnh hàng Nhật không trùng lặp, `"enhance": true`)** + thẻ TV **`【原材料チェック】`** `28–36px` 1–2 dòng sát đáy. |
| **10** | *(Chưa nhảy RPM, `#229` `17.1%` full watch · `7.3%` tim vs `#240` `4.4%`)* | `10. Đền chùa & Lễ nghi Nhật` | `jinja` | **神社・風習と日本の禁忌** (dấu `神社の作法` / `日本の禁忌` / `神社の裏知識`, nâng cấp ngày 16/12/2026): Phép tắc đi lễ đền Thần đạo (`鳥居`, `参道`, `手水舎`, `賽銭`, `お守り`), ngày tốt xấu & lễ nghi truyền thống. **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` 4K đền chùa chuyển động + hiện ngay Tiêu đề lớn `ShipporiMinchoB1-ExtraBold` sơn son thếp vàng (`#ffcf56`) trên lớp gỗ bách `jinja_shade` + Câu Hook `"quote": true` (`<= 46 chữ`, 0s rào đón)**; bài `…選` bắt buộc đếm ngược **`第4位/第3位 → 第1位`**, khóa từ điển `"say"` Thần đạo chuẩn NHK (`手水舎 → ちょうずや`...), nhạc sáo trúc `owner-flute-1-long.mp3`, cắt **`>= 15–18` cảnh (`>= 40–50%` Video `.mp4` B-roll + ảnh 4K `"enhance": true`)** + thẻ **`【正しい作法】`** `28–36px` 1–2 dòng sát đáy. |
| **11** | *(Hồi sinh 16/12/2026)* | `11. Du lịch – Phương tiện & Thế giới` | `tabi` | **旅と乗り物・世界の衝撃雑学** (dấu `旅と乗り物の裏知識` / `世界の衝撃雑学` / `ホテルと空港の謎`, hồi sinh ngày 16/12/2026 theo mẫu `@MKITJP` · `@koku_zatugaku` · `@kuruuzudaisuki` · `@naruhodo_chiri`): Khóa 3 trụ **① Máy bay, Sân bay & Siêu du thuyền** + **② Khách sạn, Nhà ga & Công trình dịch chuyển kỳ dị** + **③ Vùng cấm Hộ chiếu Nhật & Luật lạ Du lịch Thế giới** (0% đụng ô tô K7, 0% bản đồ tỉnh lẻ K14, cấm slide cảnh đẹp thuần du lịch). **Frame `0` (`0.00 s`) BẮT BUỘC mở bằng Video `.mp4` 4K chuyển động + Tiêu đề lớn `MPLUS1p-Black` trên nền xanh biển đêm `tabi_shade` + Câu Hook `"quote": true` (`#ffd166`, `<= 46 chữ`, 0s câu mồi)**; bài `…選` đếm ngược **`第4位/第3位 → 第1位`**, cắt **`>= 15–18` cảnh (`>= 45–55%` Video `.mp4` + ảnh thật Commons `"enhance": true`)** + thẻ **`【現地データ】`** sát đáy & vòng/mũi tên đỏ `"tabi"` tùy chọn. |
| **12** | `@kazoku_kenko_1` (`10.7K`, `#222` `26.9%` full watch vs `#241` gãy `0:01` `13.6%`) | `12. Truyện 2ch gia đình A` | `2ch` | **2ch家族・相続スカッと** (dấu `2chスカッと` / `家族の修羅場` / `遺産相続スカッと`, đại tu Kiểu 1 ngày 16/12/2026): Điều dưỡng cha mẹ già (`介護`), thừa kế (`遺産相続`), mẹ chồng/anh em lật kèo (`61.5–65.5 s` đo đúng phân vai `multi_voice` qua `tools/readings.py`). **Phá gãy `0:01`**: Mở thẳng `0.0s` bằng **lời gào hống hách của phản diện (`"who"`) + tranh hống hách** (hoặc câu dẫn `<= 38 chữ` `0%` nhấp nháy); **Sân khấu tranh tươi sáng `1080×832` (`53%` màn hình) + 1 hộp thoại to thoáng `62px` (`y=1208..1736`, mỗi lượt `<= 62 chữ`, thẻ vai diễn rõ nghĩa + thẻ đỏ `⚡ 大逆転` ở cú `"strong": true`, `>= 13–16` tranh biểu cảm)** + lồng tiếng nam/nữ `VOICEVOX` + nhạc nền nhịp nhanh (cấm piano `satie`). |
| **13** | (`11K` psych/royal, chưa nhảy RPM) | `13. Tâm lý người trưởng thành` | `neon` | **大人の人間心理・言葉** (`news/neon.py`, nâng cấp phá điểm gãy `0:02` & chuẩn `@tosi_hitomote` 16/12/2026): `62–66 s` ở `speed: 1.15–1.18`, giọng trầm ấm (`pitchScale=-0.015`), nhạc nền piano ấm nhịp chảy liên tục `bach-prelude-c-warm.mp3` (**CẤM** Cảnh 1 đọc lại tiêu đề thẻ trắng & cấm nhạc Satie im lìm 4s đầu). **Bố cục 3 tầng cân đối (`y=290..1436`)**: thẻ trắng Mincho trên/dưới khóa `anchor="ls"` + **sân khấu `1080×720` (`3:2`) cắt giấy 2D Washi (`25` ẩn dụ đổi ~3.5s/câu + huy hiệu tiến độ động `1 / 6`..`6 / 6` + thẻ câu cấm kỵ `"pill"` gạch đỏ `"strike"`)** + **phụ đề `44px` trượt sáng `0.0px` giật chữ**. |
| **14** | `@inochi_no_ketsudan` (`11.8K`, chưa nhảy RPM) | `14. Bí ẩn Bản đồ & Địa lý` | `chiri` | **衝撃地図・生存と境界の謎** (`news/chiri.py`, nâng cấp Hướng 1 ngày 15/12/2026): Đề tài bản đồ **Sốc / Sinh tồn – Thiên tai / Nghịch lý ai cũng biết** (`speed: 1.18–1.22`, cấm câu mở *「日本の地図をよく見ると…」*). **Ngay `0.0 s` bắt buộc hiện bản đồ tô mảng màu kẹo tương phản cực rực + viền trắng sắc nét trên biển xanh cô-ban + vòng tâm chấn đỏ khổng lồ (`1分` / `7つの県` / `❌`) + cú slam-zoom `1.6 s` đầu** (cấm mở `0.0 s` bằng ảnh vệ tinh xám trơn). |

### Quy chuẩn Hình ảnh & Âm thanh Bắt buộc trên Toàn bộ 14 Kênh
- **Âm thanh chuẩn phát sóng đồng nhất `-9.3 dB` trên cả 14 kênh**: Giọng `VOICEVOX:青山龍星` to, dày, rõ (`"voice": 2.4`, `mean_volume ~ -9.2 đến -9.6 dB`, `amix=normalize=0` để nhạc nền không bao giờ dìm tiếng đọc). Cả `news/render.py`, `news/talk.py`, `news/chiri.py`, `news/neon.py` và `news/ura.py` đều dùng chung bộ khuếch đại + `alimiter` của `render.loudness()`.
- **Cấm khung hộp chữ đặc che giữa ảnh/video & CẤM VIDEO TOÀN CHỮ (`Wall of Text`)**:
  1. Trên các kênh hình ảnh thực địa/vũ trụ/cơ thể người/thiên nhiên/đền chùa/du lịch/giấy tờ/tranh cổ (`K2, K3, K4, K7, K8, K9, K10, K11`), tuyệt đối không đặt hộp nền đặc đè lên trung tâm bức ảnh — dùng chữ viền đôi đậm sắc nét ở mép trên/dưới + dải tóm tắt mảnh (`evidence`) sát đáy (`y=1726`), và không phóng nắp hộp/nhãn chữ sản phẩm đè sát dưới tiêu đề trên cùng. (Riêng **Kênh 5 `ura`** vẽ tranh truyện tranh full `9:16` không thanh tiêu đề và dùng phụ đề Mincho giữa ngực `y ~ 1140` theo chuẩn `makotosan1.2`).
  2. **Cấm tuyệt đối dựng video dạng toàn chữ xếp chồng (`Wall of Text`) trên Kênh 12 (`2ch`)**: Khán giả `35–75+` mỏi mắt và lướt bỏ ngay nếu màn hình chỉ có hộp chữ nhỏ cuộn chồng lên nhau không có nhân vật/bối cảnh. Mọi video Kênh 12 từ đợt tới bắt buộc phải có **hình ảnh nhân vật biểu cảm + bối cảnh gia đình ở phần chính màn hình** và chỉ hiện từng câu thoại chữ to, gọn, rõ nét ở bên dưới (hoặc chuyển sang khung kể chuyện có hình minh họa toàn khung theo chốt của chủ kênh).
- **Bước Bắt Buộc Sau Khi Viết Nháp Mọi Kịch Bản — Tự Đóng Vai Người Nhật Soi Điểm Lướt Bỏ (`離脱ポイント自己検閲`, chốt 15/12/2026)**:
  Trước khi đo `tools/readings.py` hay đi tìm ảnh, **BẮT BUỘC** đọc lại từng câu từ giây `0` đến giây cuối dưới góc nhìn **1 khán giả Nhật `35–75+` đang cầm điện thoại lướt TikTok rất thiếu kiên nhẫn**, tự trả lời thẳng *"Nếu mình là người Nhật, đọc đến đúng câu nào mình sẽ chán và vuốt bỏ?"* — hễ dính 1 trong 4 điểm rơi sau phải cắt/viết lại ngay lập tức:
  1. **Điểm rơi `0 – 5 s` (Rào đón nói điều hiển nhiên)**: Mọi câu dẫn nước lã kiểu *"Bằng lái xe ai cũng để trong ví..."*, *"Nhìn kỹ bản đồ nước Nhật..."* kéo dài quá giây thứ `5` mà chưa vào mục 1 hoặc xung đột chính → **Chặt bỏ 100%, vào thẳng `第3位` / `1つ目` / biến cố ngay giây `4–5`**.
  2. **Điểm rơi `10 – 25 s` ("Tưởng gì, chuyện này người Nhật nào chả biết")**: Mục đầu tiên quá cũ hoặc quá dễ đoán với người sống ở Nhật lâu năm → **Đẩy ngay chi tiết ngược đời / con số ít người Nhật ngờ tới lên đầu**.
  3. **Điểm rơi `25 – 45 s` (Giọng sách giáo khoa / Wikipedia làm tụt nhịp giữa bài)**: 2–3 câu liên tiếp chỉ liệt kê năm tháng, chức danh hoặc giải thích khô cứng → **Thay bằng phép so sánh đời thường, lời thoại trực tiếp `「…」` hoặc câu nhận xét ngắn sắc bén**.
  4. **Điểm rơi `45 – 63 s` (Lộ hết kết quả sớm, 15 giây cuối rao giảng đạo lý sáo rỗng)**: Hết cái hay từ giây `45` rồi nói lời khuyên chung chung làm gãy tỷ lệ xem hết bài (`Completion Rate`) → **Giấu miếng đắt nhất (`第1位` / cú lật kèo / mẹo phạt tiền `ちなみに…`) ở `10–15 s` cuối và cắt dứt khoát ngay khi vừa dứt câu đinh**.
- **Cấm câu mồi thừa sau tiêu đề & Khớp số liệu Tiêu đề – Nội dung**: Sau câu mở đầu danh sách (`…4選` / `…6つの言葉`), vào thẳng `1つ目` / `第3位` ngay giây thứ `4–5`. Con số ở tiêu đề/câu đầu và phần thân bài phải khớp tuyệt đối (tránh lệch kiểu đầu bài `約3000万円`, thân bài `約2800万円`), đồng thời ghi `"say"` chuẩn giọng phát thanh viên NHK cho các từ đa âm (`県境 → けんざかい`, `手水舎 → ちょうずや`, `植物油 → しょくぶつゆ`).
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
    - **Kênh 12** (`2ch gia đình`): `#2ch #スカッと #家族 #人間関係` (+ 1–2 tag riêng, vd `#義母 #介護`)
    - **Kênh 13** (`Tâm lý trưởng thành`): `#心理学 #人間関係 #言葉 #名言` (+ 1–2 tag riêng, vd `#夫婦`)
    - **Kênh 14** (`Bản đồ & Địa lý`): `#地理 #地図 #雑学 #日本` (+ 1–2 tag riêng, vd `#九州 #南海トラフ`)

### Luật Riêng Kênh 1 (`style: "magazine"` — `1. Hoàng gia Nhật & Thiên hoàng`, nâng cấp chống gãy giây 22 ngày 16/12/2026)
1. **Tầm vóc Đề tài & Khung `magazine`**:
   - Tập trung vào các **cuộc đối đầu & quyết định tầm vóc quốc gia / lịch sử thế giới xoay quanh Thiên hoàng (`昭和天皇`) & Hoàng thất** (xung đột gắt với cường quốc/GHQ/quân bộ/lệ cung đình, phản đòn hoặc tình người chấn động). Dùng khung `"magazine"` theo khóa kiểm tra kênh của `tools/video_issue.py`.
2. **CẤM mở đầu câu 1 (và tiêu đề) bằng `「Câu thoại」——` hay dấu gạch ngang `——`**:
   - Mở câu 1 bằng **1 câu kể trần thuật tự nhiên đọc liền 1 hơi (`≤ 52 ký tự`)**, đặt ngay tên nhân vật Hoàng gia ở nửa đầu câu + thế hiểm/sức ép từ phía đối diện ngay giây thứ 3; **tuyệt đối không tiết lộ trước kết quả** (*"ai đó đã khóc / cả nước ca ngợi"*) ở câu 1.
3. **Kiến trúc Chống Gãy Giây `22` — Vùng vàng `62.5 – 65.5 giây` · `7–10 cảnh ngắn` (`10–14 câu` ngắn `20–48 chữ`)**:
   - **Cấm "tua ngược giảng giải bối cảnh" ở giây `5 – 20` (`背景説明`)**: Hết Hook ở giây `4–5`, giây thứ `6` phải đẩy thẳng vào cuộc đối đáp/hành động ngay; **đúng giây `17–22` bắt buộc đặt cầu trượt hành động** (bức điện mật vừa đánh đi, cánh cửa mở ra, nhân vật cất lời...) để kéo khán giả trượt qua mốc `22 s`.
   - **Giấu câu nói thật đắt nhất (`「…」`) cho đỉnh cao trào (`giây 23–40`)**, kèm **"Cú lật tầng 2" ở giây `38–46`** để giữ tỷ lệ xem hết bài (`Completion Rate`).
   - **Câu kết bắt buộc tả 1 khung hình / bức ảnh thật còn lưu lại (hoặc cảnh cụ thể X năm sau)**: Cấm tuyệt đối câu bình luận ca ngợi đạo lý của người dẫn truyện ở cuối bài.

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

### Luật Riêng Kênh 12 (`style: "2ch"` — `12. Truyện 2ch gia đình A` / `news/talk.py`, đại tu Kiểu 1 phá gãy `0:01` ngày 16/12/2026)
1. **Kiến trúc Kịch bản Đối Đáp Nhanh & Đòn Mở Màn `0:01` (`61.5–65.5 s`, con dấu bắt buộc `"kicker"` thuộc `2chスカッと` / `家族の修羅場` / `遺産相続スカッと`)**:
   - **Phá điểm gãy `0:01` (`Scene 1, Line 1`)**: Bắt buộc mở thẳng tại `0.0s` bằng **câu gào hống hách/trơ trẽn nhất của phe phản diện (`"who": "兄" / "義母" / "夫"...`) kèm tranh nhân vật mặt hống hách chỉ tay đòi nhà/đuổi dâu**, hoặc chỉ dùng đúng 1 câu dẫn mở màn cực ngắn **`<= 38 ký tự` (`<= 2.5s`)** rồi nổ thoại phản diện ngay câu kế tiếp (**CẤM TUYỆT ĐỐI** độc thoại dẫn truyện 60–70 chữ kéo dài 8 giây trên tranh uống trà hiền hòa như `#241`).
   - **Mỗi lượt thoại gọn `<= 62 ký tự` & Đa vai đối thoại (`>= 3` vai)**: Tách lời thoại dài thành 2 nhịp đối đáp nhanh để hộp chữ luôn to `56–62 px` (2–3 dòng cực thoáng cho tệp `35–75+`); bắt buộc có tối thiểu **1 câu phản đòn lật kèo bật `"strong": true`** (tự động kích hoạt thẻ viền đỏ rực + huy hiệu **`大逆転`**).
   - **Đo thời lượng phân vai chuẩn 100% (`tools/readings.py`) & Cấm nhạc Piano tang lễ**: `tools/readings.py` tự đo theo từng giọng `VOICEVOX` phân vai (`青山龍星` dẫn, `四国めたん/ツンツン` mẹ chồng/chị dâu, `玄野武宏` anh/chồng, `No.7` nữ chính, `剣崎雌雄` dân mạng) để khóa chặt `61.5–65.5 s` (tránh vọt lên `72s`); **CẤM** nhạc piano u ám `satie-gymnopedie` / `satie-gnossienne` (dùng nhạc nhịp dí dỏm/kịch tính như `fluffing-a-duck.mp3` âm lượng `0.18–0.24`).
2. **Luật Hình ảnh & Bố cục Kiểu 1 Toàn Màn Hình (`news/talk.py` + `twoch_problems`)**:
   - **Sân khấu Tranh `1080×832` (`y = 358..1190`, sát khít dưới vạch đỏ tiêu đề, chiếm `53%` khung hình) + Hộp Thoại To Thoáng `1000×528` (`y = 1208..1736`)**: Xóa sạch khoảng trống xanh đen chết `385px` ở đáy cũ; dùng phông tròn dày `MPLUSRounded1c-ExtraBold` + thẻ tên đầy đủ kèm nhãn vai diễn (`スレ主`, `親族`, `義理の親族`, `義実家`, `ネットの声`, `大逆転` — xóa sạch lỗi cắt chữ đầu `兄 兄嫁` / `兄 兄`) và khóa `amount = 1.0` không bao giờ nhấp nháy chữ Hook giữa các chunk.
   - **Tối thiểu `>= 13–16` tranh biểu cảm `いらすとや` (Irasutoya) màu tươi sáng (`~4.0s/tranh`, bật `"fx.enhance": true`)**: Đổi biểu cảm nhân vật liên tục theo từng lượt đối đáp (hống hách → sững sờ toát mồ hôi → tái mặt ôm đầu → nữ chính mỉm cười bình thản).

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

### Luật Riêng Kênh 1 (`style: "magazine"` — `1. Hoàng gia Nhật & Thiên hoàng`, khóa chuẩn 16/12/2026)
1. **Khung nhận diện & Nhịp đọc đĩnh đạc cho tệp `50–75+` (`64–78 s`)**:
   - **Khóa cứng khung `"style": "magazine"`** + con dấu `皇室の物語` / `皇室秘話` / `令和の皇室` / `皇室の話題` + nhạc sáo `music:file:stories/media/music/owner-flute-1-long.mp3` (`"volume": 0.7`) + `"voice": 2.4`.
   - **Nhịp đọc (`pace`)**: Đặt **`"speed": 1.18–1.20`, `"line_pause": 0.10–0.12`, `"scene_pause": 0.18`** (thay vì `1.25 / 0.05` bị gấp), giữ khoảng lặng cảm xúc (`間`) trang trọng khi đọc lời nói trực tiếp của Thiên hoàng / Hoàng thất hoặc thơ Waka.
2. **Luật Kịch bản Kênh 1 (Đúc kết từ các bài `127K`, `105K`, `87.5K` view & Bộ khóa `news/custom.py`)**:
   - **Hook `0.0 s` trên `magazine`**: Khi câu 1 của Scene 1 bật `"quote": true`, dòng `headline` sẽ ẩn đi — do đó câu 1 (`<= 54 chữ`) **BẮT BUỘC nêu trực tiếp Tên nhân vật Hoàng thất + Con số / Vật thể / Câu nói xung đột đinh ngay trong vế đầu** (tuyệt đối cấm mở đầu 6 giây khen chung chung mà giấu chủ đề).
   - **Đồng nhất số liệu `100%`**: Mọi con số có đơn vị ở `title` (`万円`, `人`, `年`, `歳`, `か月`, `キロ`...) bắt buộc khớp tuyệt đối với con số trong thân bài (`news/custom.py` chặn tự động).
   - **Cấm câu kết tán dương văn mẫu AI ở `10 giây` cuối**: Cấm kết bài bằng câu cảm thán trừu tượng kiểu *「…今も空に静かに息づいています」*, *「…今も歴史に刻まれています」*, *「…国民の心を照らし続けています」*. Câu kết bắt buộc là **1 chi tiết hậu truyện cụ thể / con số năm tháng / hành động có thật** rồi cắt dứt khoát để giữ `Completion Rate`.
   - **Từ vựng sạch chuẩn NHK**: Code `news/custom.py` chặn cứng 11 từ khóa đỏ (`暗殺`, `銃撃`, `虐殺`, `殺戮`, `死体`, `血まみれ`, `焼けただれた`, `処刑`, `自決`, `自殺`, `洗脳`) trên cả kịch bản lẫn `caption.txt`.
3. **Luật Hình ảnh & Chống xén Vương miện / Mũ (`news/render.py`)**:
   - **Bảo toàn Vương miện (`ティアラ`), Mũ quân phục/mũ phớt & Chống xẻ đôi mặt người đứng cạnh**: Với ảnh chân dung dọc có vương miện hoặc mũ cao, đặt `focus_y` thấp (`0.05–0.18`) và kiểm tra sạch cảnh báo `headroom` (`32%` phía trên chân mày) + `sliced vertically in half` của `face_warnings()`.
   - **Phối ảnh sống động & Đồng nhất chất liệu**: Tối đa **3 ảnh chân dung thẻ tĩnh đơn lẻ (`mugshot`)** trong 1 bài `16–18` ảnh (ưu tiên ảnh hiện trường có bối cảnh, đối thoại, hành động); bài lịch sử đen trắng giữ đồng nhất tông tư liệu đến cảnh cuối (không nhét ảnh màu du lịch hiện đại lạc tông vào 2 giây cuối); không dùng lặp lại ảnh chủ đạo của 5 bài Kênh 1 liền trước.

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

### [ĐÃ HỦY TỪ TỐI 14/12/2026 — KHÔNG ÁP DỤNG] ~~11/12/2026: channel 1 becomes 昭和の物語~~
> **LƯU Ý QUAN TRỌNG**: Toàn bộ mục `11/12/2026` bên dưới (gộp ca sĩ/diễn viên `昭和の物語` vào Kênh 1 và dùng hashtag `#昭和の物語 #shorts`) **ĐÃ HỦY TỪ TỐI 14/12/2026**. Kênh 1 nay làm **thuần Hoàng gia Nhật & Thiên hoàng** theo bảng đầu file và `Luật Riêng Kênh 1` ở trên (cấm ca sĩ/diễn viên, cấm `#shorts`). Chỉ giữ lại chữ cũ bên dưới làm hồ sơ lịch sử cho các phiếu `#201, #214`.

The owner, 11/12/2026: "Chủ đề hoàng gia k còn nội dung để làm nữa rồi, với tệp khán giả 80% 35+ thế này, có thể tiếp
nối chủ đề nào vào kênh này". Claude proposed two kinds from the videos that drew views, and the owner chose: "gộp cả
hai, làm 昭和の物語 đi".

- **The name** *(đã hủy 14/12)*: `1. 昭和の物語`.
- **What a video is** *(đã hủy 14/12)*: lịch sử các bài `#201, #214, #218, #234` (giữ trong `DA-LAM.md` để tra chống trùng).
- **The move of each picture fits that picture and its line** *(vẫn giữ quy tắc chuyển động camera hợp từng bức ảnh)*:
  - Pan along a row of people or a walk.
  - Rise or fall on a tall picture.
  - Close-up on a face when the line turns to it.
  - Punch-in on a shock.
  - Hold on a quiet line.
  Most pictures fill the frame. `"fit": "contain"` is only for a document, a magazine page, a TV frame, or a picture
  whose faces a move would cut.

### Who does what
- **The script side** (another assistant working with the owner) writes the script, measures it at 63–64 s
  (`python tools/readings.py stories/<name>.json`), sets the readings (`"say"`), writes the posting caption and opens the
  issue (`python tools/video_issue.py <channel> "<Japanese title>" "<the idea in Vietnamese>"`), and **pushes it all to
  `main`**: `stories/<name>.json` at `"stage": "script"` with the issue's number in `"issue"`, and `captions/<name>.txt`.
- **Claude** (every chat of this repo) does the engineering of the repositories, the frames, the cuts of the source
  videos, the pictures and the video. **Claude writes no script and proposes none** (owner, 8/12/2026: "m sẽ chỉ phụ
  trách dựng, m đéo biết viết kịch bản"): every older line of this file that has Claude write, improve or lengthen a
  script (common rules 5–12, "When the owner pastes a script", the script rules of the blocks) is now the script side's
  business. They stay below as the record of what the owner asked of a script.
  **Channel 4 since 13/12/2026: Claude writes its scripts itself** (owner, in channel 4's chat; the block of `uchu`).
- **`"stage": "script"`** is the hand-over. A push of such a story only checks it (`python -m news.custom`, and the
  channel of its issue), puts `jnews-plan` on the issue and says so there: nothing is searched or rendered. Claude
  then adds the searches and sets `"stage": "find"`, picks, reviews, sets `"stage": "render"`, checks the video and
  delivers it, as `AGENT_JNEWS.md` and "Story format, pictures and preview" say.

### The coordination rules (owner, 8/12/2026: "để mọi chat sau đều tuân thủ")
1. **An issue whose script and caption are on `main` is built as written.** Claude does not rewrite, shorten, lengthen
   or reword the approved script or its caption. The one thing Claude may add is a `"say"` (the reading in kana) where
   the voice reads a word wrongly. The words on screen are the script's too (`headline`, `masthead`, `kicker`,
   `keywords`, the posts). A long first sentence may still be cut into two lines of the story where the frame needs it
   (a big quote takes 56 characters), the words unchanged. A fault of the script itself (a wrong name, a wrong
   character, a length under 61 s) is said on the issue for the script side to fix; it is not fixed silently.
   **And the video is built all the same, without waiting for an answer** (owner, 9/12/2026, when Claude held the
   render of #196 for a sentence the law had overtaken: "Cứ dựng, lần sau đừng tự ý dừng"): the fault is written on
   the issue and said in the delivery message, and the video is made as written. (Claude's reading: this is about a
   fault of the script; the refusals of the machine, such as a voice under 61 s, still stop a render.)
2. **The picture rules, all four mandatory:**
   - **(a) The first picture or cut, at second 0.0,** shows the face of the main person clearly, or the most striking
     scene of the story, and fits the opening line.
   - **(b) No picture and no cut is used twice in one video.** This replaces the line of 19/11/2026 "a picture may be
     used again where it fits" and the same allowance in block 7H. `python -m news.custom` refuses it for a story dated
     from 2026-12-09.
   - **(c) No empty building, gate or street while the voice speaks of a person**: the picture shows the people the
     words are about.
   - **(d) After the render, the frames of every second are looked at** (common rule 26): no half face of a stranger
     cut by the edge of the frame. Such a picture is framed again (`focus`), cropped, masked (`tools/mask_faces.py`)
     or changed, and the video rendered again.

### The 14 channels (owner, 8/12/2026) — `python tools/video_issue.py --list` prints this table
| # | Issue title | Repo | Frame (`style`) | What it is made of |
| --- | --- | --- | --- | --- |
| 1 | `[1. 昭和の物語]` since 11/12/2026 (before, `[1. Hoàng gia Nhật trước Reiwa]`): Shōwa stars' love and family, famous Japanese of Meiji–Shōwa, now and then the imperial family | news | `magazine` (or `story` · `album` · `band`); seal `昭和の物語`, or `皇室の物語` / `皇室の話題` / `皇室秘話` for an imperial story | real photographs Claude searches; a video the owner sends when there is one; the move of each picture fits it (section "11/12/2026") |
| 2 | `[2. Review phim A]` romance films, TV drama (the trial of 13/12/2026, approved, was a horror film the owner sent: "Channel 2" below) | news | `band` (a 16:9 source in the wide band), `full` for a vertical source; since 13/12/2026 the hook the film's most shocking moment and every line `"quote": true` | cuts of the video the owner sends |
| 3 | `[3. Sao Nhật A]` Japanese stars, cut from YouTube videos (the account out of beta) | news | `band` · `magazine`, `full` for a vertical source | cuts of the video the owner sends |
| 4 | `[4. Sao Nhật B]` (the account's label) since 9/12/2026: a space explainer, at least 60 s, no ceiling | news | **`uchu`** (fixed 9/12/2026) | NASA/ESA/JAXA drawings and photographs, real photographs Claude searches; comparisons and animations Claude makes in code (`tools/space_pair.py`, `tools/uchu_anim/`); a script no photograph can show is drawn in code for the most part (the model video of 11/12/2026) |
| 5 | `[5. Review hoạt hình A]` anime reviews | news | `band`, `full` | cuts of the video the owner sends |
| 6 | `[6. Thế chiến 2]` (the account's label) since 9/12/2026: a calm documentary of history, at least 60 s | news | **`kiroku`** (9/12/2026; the pictures in a 1:1 window under the video's title since 12/12/2026) | real archive pictures Claude searches (`wiki:`, `jps:`, `web:`), each at most 5 s, fitting the words read; maps and figures Claude draws in code (`tools/kiroku_zu.py`, approved 12/12/2026) |
| 7 | `[7. Truyện bảng tin]` a story told on a thread board | news | **`bbs`** (new) | nothing: the board is drawn by the machine |
| 8 | `[8. Chuyện người nổi tiếng thế giới]` since 9/12/2026: the true story of a real person known around the world, told in the third person | **remix** | `PersonFrame.tsx` of the `doodle` kit (`doodle/stories/<name>/story.json`) | real photographs of the person, Claude searches |
| 9 | `[9. Chuyện thật ít người biết 3選]` | news | `showa` (block 9) | real photographs Claude searches |
| 10 | `[10. Review hoạt hình B]` to compare with 5 | news | as 5 | cuts of the video the owner sends |
| 11 | `[11. Review phim B]` crime films, true stories | news | as 2 | cuts of the video the owner sends |
| 12 | `[12. Truyện 2ch gia đình A]` (the account stays in beta) | news | **`2ch`** (new) | the board is drawn; illustrations when someone supplies them |
| 13 | `[13. Truyện 2ch gia đình B]` (the account's label) since 12/12/2026: strange creatures (生き物の不思議) | news | **`ikimono`** (fixed 12/12/2026) | real photographs and real footage Claude searches (Commons, NOAA, the aquariums), comparisons Claude draws in code (`tools/ikimono_thuoc.py`); no AI picture |
| 14 | `[14. Tình huống 60 giây]` (the account's label) since 12/12/2026: the secrets of famous paintings (名画の秘密), a story told from one real painting | news | **`meiga`** (fixed 12/12/2026) | paintings out of copyright and the painter's photograph Claude searches (Commons, the museums); the camera over the painting drawn in code (`tools/meiga_zoom.py`), the painter's card (`tools/meiga_card.py`); no AI picture |

- **The three new frames were shown to the owner as trials on 8/12/2026** (`2026-12-08-thu-bbs-3man`,
  `2026-12-08-thu-2ch-gibo`, `2026-12-08-thu-countdown-shuden`, made from the script side's own sample scripts) and wait
  for the owner's word ("dựng bản thử ngắn cho tao duyệt khung trước"). What the owner changes on them is written here.
  The `xpost` frame of channel 13 and the `fushi` frame of channel 14 were shown the same way on 9/12/2026, and fixed
  the same day; `countdown` went with channel 14's old kind. The `ikimono` frame of channel 13 was shown on a
  16-second trial on 12/12/2026 and fixed the same day; `xpost` went with channel 13's old kind. The `meiga` frame
  of channel 14 was shown on a 17-second trial on 12/12/2026 and fixed the same day; `fushi` went with channel 14's
  old kind. Channel 2's `band` was shown on a 16-second trial on 13/12/2026 (a horror film) and approved ("Channel 2"
  under the block of the video channels).
- **The channel check** (`tools/video_issue.py`): the issue's title gives the channel. The seals, frames and first-line
  words that told the kinds of 4–5/12/2026 apart were taken out on 8/12/2026 (the owner: "khi bên kịch bản mở phiếu mới
  không bị máy chặn lỗi WRONG CHANNEL"). What is still held: channel 1 carries one of its three seals; `bbs` is 7's,
  `2ch` 12's, `ikimono` 13's (and `xpost`, for the issues opened before 12/12/2026), `meiga` 14's (and `fushi`, for the issues opened before 12/12/2026), `showa` 9's, `kiroku` 6's, `uchu` 4's; a story of channel 8 is a `doodle` story of the remix repo; a
  story stands in the table of its own channel in `DA-LAM.md`. The pairs (3 and 4, 5 and 10, 2 and 11) make
  the same kind and are not told apart by the machine: the number in the issue's title is the account. An issue opened
  under an older name of its channel (`[7. Hậu trường Hoàng gia Nhật]`) is of the old kind: only its table is compared.
  `--confirm` and the label `Chủ kênh đã xác nhận kênh` went with the first-line check.
- **`DA-LAM.md` keeps every video ever made** (the script side reads it so that no story is told twice): the tables of
  the kinds stopped on 8/12/2026 are marked `ĐÃ DỪNG`, and each channel has a new table for its kind of today. Claude
  adds the story's line in the push that sets `"stage": "render"`, as before.
- **The picture library `stories/media/library/` stays** as it is.

### What the script side pushes: the story file of each frame
(**The same in Vietnamese, for the script side to read: `HUONG-DAN-BEN-KICH-BAN.md` at the root of this repo.** A
change of what a frame's story carries is written in both, in the same push.)

Every story (the keys of "Story format, pictures and preview" hold): `title` (Japanese, not shown), `date`, `"stage":
"script"`, `issue`, `style`, `"pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}`, `"voice": 2.4`, `fx`,
`scenes` (each with `lines`: a sentence, or `{"text": …, "say": "<kana>"}`). No `searches`, no `photo`, no `music`:
Claude adds them. One voice reads everything, 青山龍星 (common rule 21): the speakers of a story are told apart by what
is seen, not heard.
- **The caption** is `captions/<name>.txt` ("Posting caption" below; `python -m news.captions captions/<name>.txt`): a
  title line, 2–4 short sentences, a ※ note where something is unconfirmed, a blank line, one line of 5–8 hashtags, a
  blank line, and the credit line. The script side does not know the pictures yet, so the credit line is written
  `画像出典: 詳しくは credits.txt` (a video channel: `画像出典: 元動画 ほか（詳しくは credits.txt）`), and Claude leaves the
  caption as it is.

**`bbs` — channel 7.** The thread's title on top, a green board that fills post by post, the narrator's words under it.
```json
{"title": "…", "date": "2026-12-09", "stage": "script", "issue": 201, "style": "bbs",
 "kicker": "深夜の掲示板",
 "masthead": "妻に毎月3万円も渡しているのに出て行かれた",
 "keywords": ["3万円", "離婚通知"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"lines": [
    {"text": "「専業主婦の妻に毎月3万円も渡しているのに出て行かれた。俺が悪いですか？」。", "who": "スレ主"},
    "深夜の掲示板への投稿が、一夜で大炎上しました。",
    {"text": "掲示板の住民からは「それは奴隷扱いだ」「今すぐ弁護士から通知が来るぞ」と批判が殺到します。", "who": "名無しさん"},
    {"text": "数日後、夫が最後に書き込んだ「すべて失いました」という一行に…", "who": "スレ主", "tag": "数日後", "strong": true}]}]}
```
- `kicker`: the name of the board (in its green bar). `masthead`: the title of the thread, 45 characters at most, big
  at the top from the first frame. `keywords`: printed in red.
- **A line with `"who"` puts a post on the board** at the moment the voice reaches it: each 「…」 of the line is one
  post of `who`; a line that has no 「」, or is nothing but its 「」, is one post as a whole (and gets no caption).
  `"post": "<words>"` (or a list) gives the words of the board when they are not the 「…」 of the line. The posts are
  numbered in order (`3：名無しさん`); the thread starter (`スレ主`, `イッチ`, `投稿者`) is red, the others green.
- **A line without `"who"` is the narrator's**: read as a caption under the board; before the first post it stands big
  on the empty board.
- `"reply": 3` prints 「＞＞3」 over the post; `"tag": "続報"` a small mark beside the name (8 characters); `"strong":
  true` the whole post in red (the turn of the story). A post holds 96 characters at most.
- `headline` and `label` are not needed. Scenes only group the lines (a short pause between scenes).
- The board holds about four posts at a time: it moves up for the newest one, and the older ones fade out at its top
  edge (`EDGE` in `news/talk.py`), so that a row of text is never cut in half there.

**`2ch` — channel 12.** A navy page: a red tag and the title, a cream board on which each speaker's words come
as a card with a round mark and a name plate in the speaker's colour.
```json
{"title": "…", "date": "2026-12-09", "stage": "script", "issue": 202, "style": "2ch",
 "kicker": "2chスカッと",
 "masthead": "回復した義母が放った一言で家族の運命がひっくり返りました",
 "keywords": ["3000万円", "父の名義"],
 "cast": {"イッチ": "#1565c0", "義母": "#c62828", "夫": "#2e7d32", "スレ民": "#546e7a"},
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"lines": ["8年間も寝たきりの義母を一人で介護し続けた私に、回復した義母が放った一言で家族の運命がひっくり返りました。"]},
  {"lines": [
    {"text": "私の預金3000万円は全部、実の娘の義姉子に譲るわ。", "who": "義母"},
    {"text": "8年も丸投げしておいて用済み宣言！？", "who": "スレ民"},
    {"text": "でもこの一軒家、私の父の名義ですけど大丈夫ですか？", "who": "イッチ", "strong": true}]},
  {"lines": ["3日後、二人が泣きながら謝罪の電話をかけてきましたが、着信拒否にしました。"]}]}
```
- The keys of `bbs`, plus `"cast"`: the colour of each speaker (`"#rrggbb"`); a name without one gets a colour of its
  own (`イッチ` blue, `スレ民` and `名無し` grey). `kicker`: the red tag; `masthead`: the title, 45 characters at most.
- **`"text"` is what the speaker says, without the name and without the outer 「」** (the card shows the name; a name
  in the text would be read aloud). A line without `"who"` is the narrator's (the opening, the ending).
- A scene may carry pictures (an illustration in a window between the title and the board); then every scene shows
  one. Without pictures the board takes the whole page. Supplied illustrations are wide (about 16:9, at least 1280
  across), in `stories/media/<name>/` on `main` as `01.jpg`, `02.jpg`… in the order of the story. The window starts
  under the title whatever its rows and ends at y 920; the board under it holds one or two cards at a time, and the
  opening sentence is set in the largest type that stands inside it (both put right on 8/12/2026: with a two-row
  title the picture lay over the title, and the opening sentence ran out of the small board).

**`meiga` — channel 14 (fixed on 12/12/2026).** The secrets of famous paintings (名画の秘密): one real painting a
video and the true story it holds, told from the painting itself, detail by detail, with the camera moving over it
(owner, 12/12/2026, of the caricatures ChatGPT drew for `fushi`: "đây cũng là tranh AI, chuyển sang chủ đề nào k cần
tranh AI đc k", then of Claude's topics "ok chọn cái 4"; of a first trial on 「叫び」 hung small in a gilt frame on a
dark wall: "ko ổn, m xem lại phần hình ảnh, nếu là t khả năng cao tao sẽ bỏ đi"; sending an Arabic short on 「最後の
晩餐」: "làm dạng này đc k nhỉ", then Norman Rockwell's 「Breaking Home Ties」 read detail by detail: "phải kể 1 câu
chuyện từ bức tranh, chứ cái bức m chọn thì có ý nghĩa đ gì đâu"; of the 17-second trial on Millet's 「晩鐘」: "ổn r,
đẩy lên đi"). **These lines are the whole of channel 14's own rules**; the common rules hold beside them, but common
rule 14 (AI pictures allowed) does not: **no AI picture on this channel**. The issue title stays `[14. Tình huống 60
giây]` (the account's label). The model is the trial `stories/2026-12-12-thu-meiga-bansho.json` (16.9 s; its four
lines are a placeholder Claude wrote for the trial only, the script side writes the real scripts; its clips, their
recipes and its pictures are in `stories/media/2026-12-12-thu-meiga-bansho/`, whose `README.md` says what each is).
- **The kind** (the script side writes it): one painting the Japanese audience knows at once (「晩鐘」, 「落穂拾い」,
  「叫び」, 「真珠の耳飾りの少女」, 「最後の晩餐」, 「星月夜」, 「モナ・リザ」, 北斎, 広重 …) and a story it holds: who is in
  it and what each one does, read for its meaning (a hand, a look, an object); the painter and the year; and a secret
  or a turn (what an X-ray found under the paint, what became of the people, why it was painted, what it was sold
  for). A story, not a lesson of art history. One painting a video; another painting or a photograph only where the
  story names it.
- **Only paintings out of copyright** (Claude's reading, said to the owner of Rockwell's painting of 1954, the second
  sample, whose painter died in 1978): the painter died more than 70 years ago, or the file's page (Commons, the
  museum's open access) says the work is in the public domain.
- **True** (common rule 9): what the painting shows and its history are checked on their sources; a reading that is
  disputed (the child's coffin under the basket of 「晩鐘」: the Louvre's X-ray of 1963 shows a dark box there, and Dalí
  read it as a coffin) is told as what was found or what is said, and the caption's ※ note says what is known.
- **The length**: at least 61 s (common rule 2), no ceiling (common rule 3).
- **Claude wrote the script of #209 itself and built it at once** (owner, 13/12/2026, in channel 14's chat, after
  Claude had reported the rules of `meiga`, by which the script side writes: "tự viết đi, xong dựng luôn"). For
  that video this won over "Claude writes no script" of the first section and over common rule 5 (nothing built
  before the owner approves the script): the script was checked on its sources, measured with the voice engine
  (86.6 s), built, and shown in the delivery message (common rule 6). **Claude's reading**: the words were said of
  one video; whether every channel-14 script is now Claude's, and built without waiting, was not said and was asked
  of the owner in the delivery. Until the owner answers, a script the script side pushes is built as given.
  The video is `2026-12-13-saigo-no-bansan` (「最後の晩餐」, 26 clips: over the painting, Leonardo's card, two
  photographs of the refectory today and three of 1943; its folder's `README.md` says what each shows).
  **#217 「叫び」 (14/12/2026)**: the owner asked for a script ("viets 1 kich ban"); Claude wrote one, checked on its
  sources and measured with the voice engine (89.4 s), showed it (common rule 6), and built it on the owner's "ok dung
  di" (common rule 5). The question of #209 is still unanswered. The video is `2026-12-14-sakebi` (23 clips over the
  painting, the lithograph of 1895 with Munch's handwriting, three other paintings of his, his card, a medal of
  Lillehammer 1994 and the old National Gallery; its folder's `README.md` says what each shows).
- **The look** (`news/render.py`, `STYLES["meiga"]`: the `uchu` frame underneath): the painting fills the screen and
  the camera moves over it, as in the samples; the `kicker` in a crimson tag at the top left (「名画の秘密」); the
  captions a little under the middle (about y 1410, 2 rows), white mincho with a dark outline, the `keywords` in gold;
  a line `"quote": true` stands bigger at the same place (3 rows at most). **Nothing is written or drawn on the
  painting**: no ring, arrow or label (a second trial with gold rings drawn round the hands was passed over for the
  samples' look). A scene's `value` or a picture's `"note"` stands big at the top when one is given (a year, a figure:
  「1963年」; a second part after 「｜」 small in gold under it); the trial has none, and none stands over the
  painter's card. A scene without a picture shows its value (else its label) on a dark warm page.
- What the script side pushes (no searches, pictures, notes or music: Claude adds them):
```json
{"title": "…", "date": "2026-12-13", "stage": "script", "issue": 211, "style": "meiga",
 "kicker": "名画の秘密", "keywords": ["ある秘密", "1859年", "思いもよらないもの"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"label": "晩鐘", "headline": "晩鐘の秘密", "lines": ["ミレーの「晩鐘」で祈る夫婦の足元には、ある秘密が隠されていました。"]},
  {"label": "ミレー", "headline": "ミレー 1859年", "lines": ["描いたのは、農民の画家ミレー。1859年のことです。"]},
  {"label": "祈り", "headline": "祈る二人", "lines": ["夫は帽子を握りしめ、妻は手を合わせて、うつむいています。"]},
  {"label": "かご", "headline": "かごの下", "lines": ["ところが、足元のかごの下から、のちに思いもよらないものが見つかったのです。"]}]}
```
  (The trial's opening, Claude's placeholder.) The first line names the painting and what it hides or asks (common
  rule 12). `headline` and `label` are not shown (kept for the lists). Scenes of 1–3 lines, one detail a scene where
  the words allow it; Claude may cut a scene in two where the camera needs it, the words unchanged. A painter's name
  or a title the voice reads wrongly gets a `say`.
- **The pictures** (Claude's):
  1. **The painting at full size**: `wiki:<its Japanese title>`, `wiki:<its English title> (painting)`, or the
     museum's open-access file, the largest copy (the trial's Commons file is 7050 px wide; the find keeps 1920),
     sharpened with `python3 -I tools/upscale.py <in> <out> --long 5400`, so that a tenth of its width still fills the
     frame. The colours as the museum shows them; no copy with a frame, a wall, a watermark or words on it.
  2. **Every picture of the painting is a clip of the camera over it**: `python tools/meiga_zoom.py <spec> <out.mp4>`
     (its docstring says how; `--at <seconds> <still.jpg>` writes one frame to look at). **The first picture, at
     0.0 s, is the whole painting across the width on black, coming in on its figures within 2 seconds** (as both
     samples open; rule 2a); then, line by line, the detail the voice speaks of, full screen (the face, the hands,
     the object), and a slow pan from one figure to the next when the line goes from one to the other; a detail
     painted in the dark (the basket of 「晩鐘」) is lit (`lift`) while the rest goes a little darker (`dim`). What the
     line speaks of stays between y 300 and y 1300 of the frame (the tag above it, the captions under it). Each clip
     at most 5 s and as long as its time on screen plus half a second: `python tools/uchu_anim/clips.py
     stories/<story>.json` prints those times from the real voice (the voice engine running: `bash
     tools/voicevox_session.sh`; it also says the clips have no entry in its recipe file, which is for channel 4's
     animations: leave it). Kept as `stories/media/<story>/<NN-name>.mp4` beside its recipe `<NN-name>.zoom.txt` (not
     `.json`) and `<NN-name>.credit.txt` (the painting, its painter, years, museum and licence, then 「…をコードで拡大」),
     picked as `file:` with `"move": "hold"`. A second clip over the same painting is a new picture (rule 2b; Claude's
     reading, as on channel 4); the same view twice is not.
     **A clip that goes on from the one before** (the camera keeps moving over the same part of the painting, as
     #209's Judas → his hand → the bag) starts at the view where the other one ends **and closer (narrower) by the
     frame's own zoom** ("wider" until 14/12/2026 was wrong; the formula below was right): the frame zooms every `hold` picture 8–15 % over its time (`news/render.py`, `named_photo`: 1 + g·p,
     g = 0.03 × its seconds on screen, kept within 0.08–0.15), so the clip fading out is that much closer than its
     recipe says, and two clips of nearly the same view at two sizes fade into a ghost: a ring like a halo round a
     head (#209's first two renders, 1:16). The first width of the next clip = the last width of the one before ×
     (1 + g₂·1.15·0.25/t₂) / (1 + g₁·(1 + 0.21/t₁)), t₁ and t₂ their seconds on screen; a view kept in the picture
     at an edge zooms round the middle of what is seen, not round the recipe's centre (`README.md` of #209).
  3. **The painter's card** where the voice names the painter (the insert of 「Breaking Home Ties」): `python
     tools/meiga_card.py <painting> <photo> <year> <out.jpg>` sets a real photograph of the painter (or a
     self-portrait) in an old wooden frame over the painting blurred, a torn paper label with the year under it; a
     clip of it then moves it a little (two views from 1.0 to 0.95 of its width, the tool's docstring).
  4. **Other pictures the story names** (another painting of the painter, the X-ray, the museum, a photograph of the
     time) full screen too, as clips over them or picked with a gentle `push-in`; each the right thing, checked on its
     page (common rule 19).
  5. The searches run on GitHub (`wiki:` for the painting and the painter, `web:<title> X線 => <wish>` and the like);
     `tools/get_find.sh` takes the files one by one.
- **Music**: Satie's Gymnopédie No.3 at 0.7 (`music:file:stories/media/music/satie-gymnopedie-3.mp3`), as the trial.
- **The caption** (the script side's): as every channel's; hashtags such as `#名画 #絵画 #アート #shorts` and the
  painter's name; the ※ note for a disputed reading; the credit line names the museum.

**`kiroku` — channel 6 (9/12/2026; the four changes of the trial of 11/12/2026 approved on 12/12/2026; the 1:1 window and the title at the top since 12/12/2026: the first bullet under the example wins over the lines here where they differ).** The look
of 「10分でわかる満州国」 in the vertical frame, quicker: the archive picture fills the screen, a little darker, its corners and its foot in dark navy; the scene's `era` in a small
gold-ruled tag at the top right; the scene's `headline` in a red label (about y 1090); what the picture shows, the
picture's `"note"` (24 characters at most, Claude writes it with the picks: `熊本城（1874年）`), small at the left after
a gold bar; the captions whole in a dark navy box, bold mincho, the `keywords` in gold (about y 1400, clear of the app's
text at the foot). **The first scene is the title card**, there from the first frame (for about 5 seconds since the
trial of 11/12/2026: under the example): its `headline` the question (2
rows, `\n`; its keywords red), the `kicker` small and spaced in gold, the `masthead` very big, a gold rule, the
scene's `era` spaced in gold under it; no `"quote"` needed. **A scene with a `value`** opens on a card over its
darkened picture for its first 3 seconds, with the hit on the sound: the `value` big (gold when it holds a figure,
ivory when it is a name), the `evidence` spaced in gold under a red rule; its year and its label come after it. A
line `"quote": true` is printed big in the middle instead of the caption (not in a scene with a value). A face stays
above 0.36 of the height on the first two pictures (the title starts at y 700) and above 0.54 on the others (the label):
the preview warns. **Since 11/12/2026** (owner, with the Yamato script of issue #203 and the sample again: "phần hình
ảnh làm cho đẹp hơn, sáng hơn, nhanh hơn"): the pictures are no longer darkened (only the navy of the corners and the
foot stays, lighter), a picture every 2.5–3 seconds or so; a scene after the title card may have no `headline` (no red
label, as many shots of the sample); and **a scene with `"points"` is the summary** of the sample
(「満州国が13年で終わった3つの理由」): its picture out of focus behind them, its `headline` in gold on top, 1–3 cards
(`"<title>｜<small text>"`, the title 12 characters at most, the small text 24; side by side until the trial of
11/12/2026, rows one under the other since: under the example), each coming in
as the voice reaches its line (the last lines of the scene, one a card). Scenes of 1–3 lines; **every picture at most 5 seconds** (a scene read longer has two or more; up to 8 a scene in this frame, so that the title card, which holds the hook, can change its picture every 2.5–3 s: `python -m news.custom`) **and
showing what its words say** (the person, the place, the event named while it is on screen: owner, 9/12/2026, "ảnh phù
hợp với ý"); the video goes back into black at its end.
```json
{"title": "…", "date": "2026-12-10", "stage": "script", "issue": 205, "style": "kiroku",
 "kicker": "日本で最後の内戦", "masthead": "西南戦争", "keywords": ["西郷隆盛", "賊軍", "32万発"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "depth": true, "text": true, "face": true, "enhance": true, "gentle": true, "window": true},
 "scenes": [
  {"label": "西南戦争", "era": "1877", "headline": "なぜ英雄は、\n賊軍の将となったのか",
   "lines": ["1877年、日本で最後の内戦が起こりました。", "西南戦争。"]},
  {"label": "田原坂", "era": "1877年3月", "value": "約32万発", "evidence": "政府軍が1日に撃った弾",
   "headline": "17昼夜の激戦", "lines": ["政府軍が1日に撃った弾は、およそ32万発。"]}]}
```
- **Since 12/12/2026 every picture stands in a 1:1 window, under the video's title** (owner, of the wide archive
  pictures the tall frame cut to their middle: "Nhưng làm đầy khung 16:9 thế này thì video sẽ mất nội dung, cả ảnh cũng
  thế", then "Hay cho to lên nhưng k cho tràn viền, kiểu khung 1 1 ấy, xong có tí nền"; of the trial "ok đc làm thử
  đi", "có thể làm 1 cái tiêu đề trên đầu video đc k", and of its second version "ổn, đưa lên đi"). The model is the
  trial `stories/2026-12-12-thu-kiroku-mado.json` (18.9 s, the Yamato). **Every channel-6 story carries `"fx": {…
  "gentle": true, "window": true}`**: the script side writes it (`HUONG-DAN-BEN-KICH-BAN.md` §3.7), and Claude adds it
  when it is missing (`python -m news.custom` warns of a `kiroku` story dated from 2026-12-12 without it). The videos
  made before keep the full frame. What it does (`news/render.py`):
  - **the title card** (the first ~5 s) and **the summary** (`points`) still fill the frame; as the card goes, its
    picture fades into the window;
  - **every other picture is shot square and set in a window 880×880 at (100, 380)**, a thin gold outline and a
    shadow under it, over its own copy blurred, darkened and laid with navy (the "tí nền");
  - **the first scene's `headline`** (the question of the title card) **stays at the top for the whole video** once
    the card is gone (from y 190: white, its `keywords` red, up to 62 px, 2 rows, a short gold rule under it), so it is
    **2 rows of about 15 characters at most** (`python -m news.custom` warns of a longer one);
  - the year tag in the window's top-right corner (on the first scene at the top right while the card stands, then
    gone with it), the red label straddling the window's foot (y 1260), the picture's note under it (y 1320), the
    captions in their navy box at y 1480; a quote and the card of a `value` as before;
  - **the moves are gentle** (about a tenth), so that the window keeps what the picture shows; a face stays above 0.93
    of the window's height (the preview warns); a wide group photograph whose side people would be cut by the window
    is shown whole (`"fit": "contain"`; rule 2d: on the trial a pan cut a sailor's face in half at the window's edge);
  - a map or a figure drawn in code (`tools/kiroku_zu.py`, its content at y 250–1020 of the tall clip) is picked with
    `"focus": [0.5, 0.12]`, so that the window shows the top square of the clip, where the map stands;
  - `tools/kiroku_high.py` is for the full frame only: the pictures under the title card.
- **No picture of the dead, of a wound or of an execution** (12/12/2026; Claude pointed out that TikTok puts a
  warning on such pictures, keeps the video off the feed or takes it down, archive photographs too, and that the stories
  of Okinawa, Hiroshima or Iwo Jima will bring them; the owner: "có, thêm cái 2 vào"):
  - not in any picture or clip of a channel-6 video: a body or a part of one, an open wound, blood, an execution or the
    moment of a death, a starved or burnt person. Not even small in a corner, and not in a drawing, a woodblock print or
    a film still that shows it plainly;
  - a battle print of fighting men is fine, and so are wounded men carried by others with no wound seen (the print of
    #198);
  - where the words tell of deaths (「3000人以上が命を落としました」), the picture shows the people alive (the crew, a
    portrait), the place, a memorial, or the figure drawn in code (`kazu`);
  - the script still tells the deaths and their numbers: only the pictures are held. Claude checks every pick for it at
    the review (common rule 19) and leaves out a picture that crosses it, whatever its search found.
- **The trial of 11/12/2026, `2026-12-11-thu-kiroku-yamato`** (owner, asked what could be better on #203, of Claude's
  four points: "Cả 4, sau đó làm thử 15s"; the trial is about 23 s, as the three sentences of the summary alone take
  10). The changes are in the engine since that day and **were approved on the trial on 12/12/2026** (owner: "Chốt cả
  4 thay đổi này"): they are channel 6's rules; what the owner changes on them later is written here.
  1. **The title card stays about 5 seconds**, not the whole first scene (17 s on #203): it goes as the voice reaches
     a new line, when one starts within a second and a half of second 5 (`KIROKU_TITLE_SECONDS`), and the first scene
     goes on in the usual frame: the year tag, the pictures with their notes, the captions, no red label (its
     `headline` was the question on the card). An opening scene under 7 seconds keeps the card to its end (#198). The
     first two pictures stand under the card: their faces stay above 0.36 of the height.
  2. **Maps and figures drawn in code, 3–4 a video**, where a place, a route or a figure of the script is told (as
     channel 4's animations): `python tools/kiroku_zu.py <spec> <out.mp4>` (`--at <seconds>` writes one frame to
     look at; about 20 s a clip; Python and Pillow, nothing to install). Three kinds: `chizu`, a map (the coast of
     Natural Earth, a route drawn in red as it was made, a red cross where it stops, the way never made in gold
     dashes, the places named); `sunpou`, a size and then a distance at the same scale (the ship's profile under a
     rule that counts to 263 m, then shrunk to its true size beside the 40 km of its guns); `kazu`, a count against
     another (380 planes against none; written, not yet shown to the owner). Each clip at most 5 s, kept as
     `stories/media/<story>/<name>.mp4` with its spec (`<name>.zu.txt`, JSON inside; not named `.json`: the workflow takes every `.json` under `stories/` for a story and fails on it) and `<name>.credit.txt` (the data or the
     drawing it is made from, then 「コードで描いた…」), asked for as `file:…mp4`, picked with `"move": "hold"` and a
     `note`. Its content stands in the upper half (y 250–1020), clear of the label, the note and the captions. (On the trial's first render the name 徳山沖 stood at y 190 beside the year tag: the map was moved down. The tool does not check it: look at a frame with `--at`.) **The
     words on a map are places and dates that are true and checked** (the Yamato sailed from 徳山沖 on 6 April 1945,
     not from 呉; she sank at 30°43′N 128°04′E), a route is drawn roughly and its credit says so (航路は概略), and a
     figure shows the script's own numbers: no comparison the script does not make. The archive pictures stay the
     most of the video. Another region of the world: `python tools/kiroku_zu.py land <out.json> --box w,s,e,n
     <ne_10m_land.geojson>` (Natural Earth, from GitHub); `tools/kiroku_zu/higashi-ajia.json` holds East Asia and the
     western Pacific.
  3. **A picture comes in with its line**: `"line": <n>` in a pick (the lines of the scene counted from 0) starts that
     picture as the voice reaches that line; the pictures between two such share the time between them, and a scene
     without any shares its time equally, as before. For every clip drawn in code (it starts with the words it
     shows) and for the pictures of the summary; the lines named rise with the pictures (`python -m news.custom`).
  4. **The summary is larger and lighter**: its 1–3 cards are rows across the frame, one under the other (1000×204
     each; until then side by side, 311 px wide, their small text at 24 px), each with the picture of its reason at
     its head, its number on a gold tab, its title at up to 72 px on one row (the `\n` of the story is no longer
     needed and does no harm) and its small text at up to 42 px; the picture behind them is out of focus, no longer
     dark. **The last pictures of the scene are the heads of the rows, one a row, in their order** (four lines and
     four pictures: the first picture stands behind the opening line; fewer pictures than rows: the rows carry their
     number in a gold ring and no picture). Pick for each row a wide picture that shows its reason, and give it the
     `"line"` of its sentence.
  5. **The tools**: `python tools/kiroku_high.py <in.jpg> stories/media/<story>/<name>.jpg` sets a wide photograph
     high across the frame over a ground made of itself (`--ground mirror`: a ship on the sea under the title card),
     so that it fills the frame clear of the label and the captions, and prints the search and the pick (the fourteen
     compositions of #203 were made this way by hand). And a story may carry `"review": "<passed>/<pictures>"`, the
     record of the picture review: `python -m news.custom` refused the key that "The tools of every channel" tells
     Claude to write (the first render of #203 failed on it); it now takes it and warns when it does not count every
     pick.

**`uchu` — channel 4 (fixed on 9/12/2026; the video drawn in code on 11/12/2026).** The look of the two space shorts the owner sent: a black starfield; a picture
that fills the frame, or a planet shown whole (`"fit": "contain"`) floating on the sky, its edges melting into it;
the story's `kicker` in a purple tag at the top left (「宇宙の不思議」; the samples' 「1本目」); **a big white label at
the top** (about y 320, mincho, 2 rows at most, the `keywords` red): the scene's `value`, or the `"note"` of the
picture on screen (24 characters at most), which changes with the picture: the name of the planet, a distance, a
figure (「HD 189733b」, 「約64光年」, 「秒速2000m超え」); the captions short, white mincho with a dark outline, a little
under the middle (y 1290), the `keywords` red; the hook (a line `"quote": true`, 56 characters at most) big in the
middle (y 0.62 of the height), white with the keywords red, and any other line `"quote": true` the same. A scene
has a `value` or pictures with notes, not both (`python -m news.custom` refuses it). A scene without a picture
shows its `value` (else its `label`) big on the sky. Scenes of 1–3 lines; every picture at most 5 seconds, fitting
the words read while it is on screen. Fixed on the 10-second trial `2026-12-09-thu-uchu-hd189733b` (owner: "Đc, quá
ổn, chốt kênh trc, đẩy luật mới lên cho kênh này đi"). **These lines are the whole of channel 4's own rules**; the
common rules hold beside them. What the script side pushes (no searches, pictures, notes or music: Claude adds them):
```json
{"title": "…", "date": "2026-12-10", "stage": "script", "issue": 206, "style": "uchu",
 "kicker": "宇宙の不思議", "keywords": ["青い惑星", "約64光年", "ガラスの雨"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "depth": true, "text": true, "face": true, "enhance": true},
 "scenes": [
  {"label": "青い惑星", "headline": "地球そっくりの青い惑星", "lines": [
    {"text": "地球そっくりの美しい青い惑星が見つかりました。", "quote": true}]},
  {"label": "距離", "value": "約64光年", "headline": "宇宙ではご近所", "lines": ["地球から約64光年と、宇宙ではかなりのご近所にあります。"]}]}
```
- **The kind** (the samples 「ピンク色の惑星わたあめ惑星」, 「地球の台風と木星の嵐」): one thing of space — a planet, a moon, a
  star, a storm — told with its figures, **each figure set against something the viewer knows** (the Earth, Jupiter,
  the strongest typhoon of Japan, the speed of sound, a jet); a turn (what it really is, why it looks so); at the end
  what science still does not know. The hook names the striking thing (「地球そっくりの美しい青い惑星が見つかりました。」).
- **The length: at least 60 s, no ceiling** (owner, 9/12/2026, of the script of #199: "Bỏ luật thời gian, chỉ cần
  tối thiểu 60s, còn lại cứ làm theo kịch bản t đưa là đc"; until then 61–65 s, common rule 3). `python -m news`
  refuses an `uchu` voice under 60 s and has no ceiling for it; `python tools/readings.py` warns only under 60 s.
  Measured with the tool, never guessed from the characters: the first script of #199 ("~65 s, ~348 characters")
  measured 46 s, and the first sample itself reads 50 s in our voice; 60 s takes about 560 moras.
- **Claude writes channel 4's scripts itself since 13/12/2026** (owner, in channel 4's chat, after Claude had said
  that it writes no script and that the script side would write the light-speed video: "cập nhật luật mới", then "tự
  viết kịch bản"). For channel 4 this wins over "Claude writes no script and proposes none" of the first section.
  **Claude's reading**: said in channel 4's chat, it is taken for channel 4 alone; the other channels keep the script
  side until the owner says otherwise.
  - The script is shown in the chat as one text, the Japanese and then its meaning in Vietnamese, measured with the
    voice engine (`bash tools/voicevox_session.sh`, then `python tools/readings.py`). Nothing is built before the
    owner's clear yes (common rules 5 and 6). Then Claude opens the issue (`python tools/video_issue.py 4 …`), writes
    the story, the caption and the searches, and builds.
  - A script the owner or the script side sends is still built as given (the next bullet).
  - **What the owner turned down** (11/12/2026, two drafts on light speed):
    - a row of figures, each set against something known (the Shinkansen, a year of mankind's energy, a pebble as
      nine Hiroshima bombs, the clocks of GPS): "cảm thấy câu chuyện rất rời rạc";
    - the same figures told as one journey to the nearest star and back: "Ko hay tí nào".
  - **What the owner's own model script does instead** (`2026-12-11-thu-uchu-taiyo-nashi`, Claude's reading):
    - a 「もし…」 question as the hook;
    - then steps, each with its marker (8分後, 1週間, 1年後, 数百年), each changing what one would see (the sky black at
      noon, the sea freezing, the air falling as snow);
    - few figures, and a last image.
- **The owner's own script is built as given** (the same words: "cứ làm theo kịch bản t đưa"): a script the owner
  pastes in Vietnamese is put into Japanese faithfully (common rule 1), every sentence and idea kept, nothing cut or
  added; a sentence may become two lines of the story, and a scene may be cut where its pictures need it. #199 is the
  first: the owner's script, 19 sentences, measured at 82.5 s.
- **The words on screen** (the script's): `kicker` (「宇宙の不思議」, the purple tag all through); `keywords` in red, the
  figures and the strong words, **not the planet's name** (a name in it turns its whole label red); the hook
  `"quote": true`, 56 characters at most; a scene's `value` (its one figure, 2 rows of about 12 characters) stands at
  the top for the whole scene, and its pictures then carry no `note`. A name or a figure the voice reads wrongly has a
  `say` (`HD 189733b` → `エイチディー・イチハチキューナナサンサン・ビー`). `headline` and `label` are not shown (kept for the
  lists).
- **The label of each picture** (Claude's, with the picks): its `note`, 24 characters at most, what the picture shows:
  the name (「HD 189733b」), the figure its line reads, in the line's own words (「約1000度」), or, on a photograph of the
  Earth, where it is (「地球の海（与論島）」); on the hook's picture a short name (「青い惑星」).
- **The pictures, in this order** (the owner's question; fixed on the trial):
  1. **the first picture, at 0.0 s**: the planet itself, an agency's drawing (NASA, ESA, JAXA: `wiki:<the planet>`
     finds them on Commons), whole on the sky (`"fit": "contain"`, `push-in`). A drawing whose planet touches its
     edges is padded first (the planet about three quarters of a square on black): the frame's soft edge cuts it
     otherwise (the trial's first render);
  2. **the agencies' drawings and photographs** of the planet, its star, its sky (`wiki:`, `web:… 想像図`, `page:` of a
     NASA or ESA page): the planets of other stars have no photograph; each credited with its creator and licence;
  3. **real photographs of the Earth for every comparison on it** (the sea, a typhoon from space, a jet, molten glass,
     sand), filling the frame. A landscape photograph shows its middle third: take the one whose subject fills that
     strip (the trial: a sea to the horizon, not a sky of clouds over a strip of sea);
  4. **comparisons composed by Claude**: `tools/space_pair.py` (two planets on the frame's sky, a line for a distance,
     「＜」 for a size);
  5. **animations drawn in code** (`tools/uchu_anim/`, Remotion; its `README.md` is the how-to), where a motion or a
     figure is told: an orbit (`kidou`, the trial), a size or a distance growing, a figure counting up, wind or rain
     across a planet, the Earth changing. **As many as the script needs** (owner, 11/12/2026; "3–4 a video" until
     then): three or four in a video about a thing the agencies have pictures of, where the real pictures stay the
     most of the video (#199); the most of the video where no photograph can show what is told (the next bullet).
     Each at most 5 s, on the frame's own sky. **A clip is as long as its picture's time on screen plus half a
     second** (the next picture fades in over it for that long; a shorter clip is slowed down by the frame, which
     the first version of the model showed: every clip about a tenth too slow): `python tools/uchu_anim/clips.py
     stories/<story>.json` reads the story with the real voice and prints that length for every clip, `… --stills`
     draws three moments of each to look at, `… --render` renders them into `stories/media/<story>/` (about 40 s a
     clip; `npm install` in the folder once; the recipe of each clip in `tools/uchu_anim/clips/<story>.json`). When
     a line of the story changes, the times change: the tool says which clips to render again. The compositions:
     `kidou` (the camera draws back from the planet to its star and the orbit; the trial, then #199 for 「1年は2日
     あまり」), `katagawa` (one face always to the star: the day side glows with heat, the other stays black), `kaze`
     (wind streaks racing across the planet from the day side to the night side), `ame` (molten glass driving
     sideways through a stormy blue sky, no planet), all four drawn from the story's own agency picture (`python
     tools/uchu_anim/prep.py <picture>`); and `taiyo`, the sixteen shots of the model video, drawn from NASA's maps
     of the Earth kept in the folder (`python tools/uchu_anim/prep_earth.py`; the table of the shots is in the
     README); and `mokusei`, the twenty shots of issue #207 (an astronaut falling into Jupiter, drawn from
     the Cassini map and NASA's photograph of 1984 kept in the folder: `python tools/uchu_anim/prep_jupiter.py`); and `jiten`, the sixteen shots of issue #216 (the Earth's turning stopped: the Earth seen from any latitude, its clouds sliding over a stopped ground and its sea moving to two polar oceans, `src/world.ts`, from the Terrain Tiles: `python3 -I tools/uchu_anim/prep_jiten.py <folder>`). A clip is asked for as `file:…mp4`, picked with its `note` and `"move": "hold"` (it moves by itself),
     and credited in `<name>.credit.txt` (the picture it is drawn from and its licence, then 「コードで描いた動き
     （Remotion）」: the find stage credits the clip by that file's first line). A new animation is a new shot or a
     new composition in `tools/uchu_anim/src/` (`Root.tsx`; `earth.ts` draws the Earth, `common.tsx` holds the sky,
     the planet disc and a seeded random);
  6. **an AI picture** only for what none of these shows (common rule 14, the ※ line in the caption).
- **A script no photograph can show — the video drawn in code (owner, 11/12/2026).** The owner pasted a script of
  13 sentences in Vietnamese (the Earth thrown out of the Sun's pull: for 8 minutes nobody notices, then the sky goes
  black at noon; the sea starts to freeze in a week; −70 度 in a year; under −200 度 in a few centuries, the air
  itself falling as a snow of nitrogen and oxygen; microbes living on at the vents of the sea floor; the Earth
  drifting through the galaxy for ever) with "nếu kịch bản kiểu này thì m nghĩ nên dựng thế nào", then "giữ nguyên ,
  dựng thư kịch bản t gửi". Claude built the trial `2026-12-11-thu-uchu-taiyo-nashi` (67.6 s) and was asked "M tự
  xem lại video vừa làm xem đã ổn chưa , có chỗ nào cần cải thiện ko": it found eleven faults in its own pictures
  and made a second version; asked whether this way of building is fixed for channel 4, the owner: "Có , đẩy lên cho
  kênh 4 , lấy vidoe vừa làm làm video mẫu , lần sau dựng có nhanb hơn ko". **The second version is the model
  video**: its story `stories/2026-12-11-thu-uchu-taiyo-nashi.json`, its clips in `stories/media/` under the same
  name, their recipe `tools/uchu_anim/clips/2026-12-11-thu-uchu-taiyo-nashi.json`, the video itself on `renders`
  (the weekly cleanup keeps that folder: `tools/renders_cleanup.py`). A video of this kind is built as the model is:
  - **One thing drawn in code runs through the video and changes with the story.** The model: the Earth, a lit
    sphere drawn from NASA's maps — in sunlight, then black with its city lights, freezing from the poles, white,
    without its rim of air, cut open to its hot centre, a point among the stars. 25 pictures of 2–4.3 s: 16 clips
    and 9 real photographs.
  - **A real photograph between the clips wherever the words name something of the real world** (the model: the
    crowd of the Shibuya crossing for 「私たちは何も気づきません」, a sky full of stars, drift ice of the Sea of
    Okhotsk, the frozen trees of Zao, a Siberian town in winter, Pluto's nitrogen ice, Europa, a vent on the sea
    floor, a microbe under the microscope). The video must not look like one long drawing.
  - **The label at the top names the step or the thing on screen** (the picture's `note`: 「8分後」, 「1週間後」,
    「1年後」, 「数百年後」, 「冥王星の窒素の氷」; a row holds 8 characters). **A figure the voice says runs inside the
    clip and reaches its value as the voice says it** (the temperature 15 → −1 → −70 → −200 度, the 8分19秒 of the
    sunlight): its place in the clip is timed from `clips.py`.
  - **The hook: the event itself inside the first second** (the Earth comes off its orbit), and a hook read for more
    than about 3 seconds is cut in two `"quote"` lines at a comma, each with its own clip, so that the big words
    change with the voice. **A long line is cut at its commas the same way** (the words unchanged; coordination rule
    1 allows it; `tools/readings.py` again after it, since each line is voiced on its own): a caption then never
    breaks inside a phrase and each part has its own picture.
  - **What the look at the first version found — looked for on every video of this kind before it is sent**:
    (1) nothing happened in the first 3 seconds and the hook's words stood unchanged for 6; (2) the Earth was still
    lit like day after the Sun had gone: after an event everything is drawn as it left things (`cold` in
    `earth.ts`); (3) the frozen globe stood in the middle of the frame five times: the same thing is not shown twice
    from the same place (its limb from close, the view drawing back, cut open, small among the stars); (4) a
    photograph whose subject was not the thing named (the Shibuya crossing under billboards: changed for the crowd
    seen from above); (5) a photograph whose colours fought the black page (a lime-green micrograph: turned to a
    dark field, which its credit and the caption's ※ line say); (6) a label lying on the drawing: what matters of a
    clip stays between y 430 and y 1200; (7) captions broken inside a phrase; (8) a running figure showing through
    the next picture: words and figures of a clip are gone half a second before its end; (9) the pale light of a
    `flash` cut glaring between two dark pictures: `hard` there; (10) the video ending before its last clip had gone
    to black; (11) every clip slowed down, being shorter than its place (item 5).
  - **A fault of the script is built as written** (coordination rule 1): the model's script mixes two cases, the
    Earth thrown away and the Sun gone out (the sky black after 8 minutes and the sea frozen in a week hold for the
    second only). Claude said so before building, the owner: "giữ nguyên"; the caption says it in a ※ line.
  - **How fast** (the owner's question): the next video about the Earth takes its clips from the sixteen shots, as
    they are or with other figures, and its Earth from the kept maps, with no search to wait for; a video about
    another body needs that body drawn first (a new shot or composition), which is the long part.
  - **Claude's reading**: the owner fixed the way of building and named the model. What a channel-4 script is about
    stays the owner's and the script side's: the kind of 9/12/2026 (one planet, moon or storm with its figures) and
    this 「もし…」 are both channel 4's, and a video about a thing the agencies have pictures of is still built on
    them (the list above). The five changes Claude proposed the same day from three other samples of the owner (two
    short news items a video under 「1本目」 and 「2本目」, a hook that is a piece of news, shorter captions, a picture
    of the main body used again, a fresh piece of space news in every video) were not answered: they are not rules.
- **Each picture at most 5 seconds, fitting the words read while it is on screen, none twice** (rule (b)). The
  pictures of a scene share its time equally (`Scene.lengths`): one picture a line when the lines are of about the same
  length, two for a line over 5 s. **Claude's reading**: a composite or an animation drawn from a picture is a new
  picture, so the drawing of the hook may stand again inside them (as on the trial).
- **Music**: gentle piano at 0.7; the trial: `"music:file:stories/media/music/satie-gymnopedie-3.mp3"` (kept in the
  repository).
- **The caption** (the script side's): as every channel's; what science infers and nobody has seen (the glass rain) in
  a ※ line.
- **The model**: the trial `stories/2026-12-09-thu-uchu-hd189733b.json` (the look and the pictures); the first video
  is issue #199 (`stories/2026-12-09-hd189733b.json`), the owner's script of 9/12/2026 (82.5 s); for a video drawn
  in code, **the model video of 11/12/2026**, `stories/2026-12-11-thu-uchu-taiyo-nashi.json` (67.6 s; kicker
  「もしもの宇宙」; Satie's Gymnopédie No.3 at 0.7).

**`ikimono` — channel 13 (fixed on 12/12/2026).** Strange creatures of the real world (生き物の不思議), told over real
photographs and real footage: **no AI picture on this channel** (owner, 12/12/2026, after a trial of `xpost` with
pictures ChatGPT drew: "đổi nội dung cho kênh này ( k dùng ảnh AI nữa )"; then "ko đc trùng với các kênh khác" and
"chọn chủ đề thì phải nghĩ xem hình ảnh lam fnhuw nào mới đc chứ"; asked which topic suits the Japanese, Claude proposed
strange creatures for their pictures, the owner: "ok chốt , bây giờ nghiên cứu xem phần hình ảnh nên làm như nào"; of
Claude's four points on the pictures, "có , chốt , dựng thử 15s cho kênh 13"; of the trial, "chốt kênh 13"). **These
lines are the whole of channel 13's own rules**; the common rules hold beside them, but common rule 14 (AI pictures
allowed) does not. The issue title stays `[13. Truyện 2ch gia đình B]` (the account's label). The model is the trial
`stories/2026-12-12-thu-ikimono-guso.json` (16 s; its five lines are a placeholder Claude wrote for the trial only,
the script side writes the real scripts).
- **The look** (`news/render.py`, `STYLES["ikimono"]`: the `uchu` frame underneath): the story's `kicker` in a green
  tag at the top left (「生き物の不思議」); **a big white label at the top** (from y 318, mincho, 2 rows at most, the
  `keywords` in yellow): the `"note"` of the picture on screen (24 characters at most; about 10 a row at the largest
  size), which changes with the picture: the creature's name, a figure, a place (「ダイオウグソクムシ」, 「体長 約50cm」,
  「水深816m」, 「鳥羽水族館（三重）」), or the scene's `value`; **the picture or the clip in a 3:2 window in the middle**
  (960×640 at (60, 540), rounded, a thin light rule and a shadow) **over its own copy blurred and darkened**, which
  fills the frame; the captions under the window (about y 1310), white mincho with a dark outline, the `keywords` in
  yellow; the hook (`"quote": true`) big under the window instead of its caption (about y 1360, 3 rows at most);
  under y 1500 nothing (the app's own text). A scene without a picture shows its `value` (else its `label`) big on a
  dark green page.
- What the script side pushes (no searches, pictures, notes or music: Claude adds them):
```json
{"title": "…", "date": "2026-12-13", "stage": "script", "issue": 210, "style": "ikimono",
 "kicker": "生き物の不思議", "keywords": ["5年以上", "50センチ", "一度もエサを"],
 "pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}, "voice": 2.4,
 "fx": {"motion": true, "text": true, "enhance": true},
 "scenes": [
  {"label": "絶食", "headline": "何も食べない生き物", "lines": [
    {"text": "5年以上、何も食べずに生き続けた生き物がいます。", "quote": true}]},
  {"label": "深海", "headline": "深海に暮らす", "lines": ["深海に暮らす、ダイオウグソクムシです。"]},
  {"label": "大きさ", "value": "体長 約50cm", "headline": "体長50センチ", "lines": ["体長は、なんと50センチ近くにもなります。"]}]}
```
- **The kind** (Claude's proposal, chosen by the owner; the writing is the script side's): one real creature a video —
  an animal, a deep-sea creature, an insect, a microbe — whose body or life is strange, told with its true figures;
  **only a creature that has real photographs and real footage** (the owner: the topic is chosen with its pictures in
  mind): the deep sea has NOAA's footage, which is in the public domain; a creature of Japan's aquariums has their
  photographs. Not channel 4's space, not channel 9's 「…3選」 of hidden Japan, not channel 6's history.
- **The length**: at least 61 s (common rule 2), no ceiling (common rule 3).
- **The words on screen** (the script's): `kicker`; `keywords` (yellow), the figures and the strong words, **not the
  creature's name** (a name in it turns its whole label yellow); the hook `"quote": true`; a scene's `value` (its one
  figure) stands at the top for the whole scene, and its pictures then carry no `note` (`python -m news.custom`
  refuses both in one scene, as in `uchu`). `headline` and `label` are not shown (kept for the lists). Names the
  voice reads wrongly get a `say`.
- **The pictures** (Claude's four points, approved by the owner on 12/12/2026):
  1. **Real photographs, 15–20 in a 64-second video, each at most 5 seconds and showing what its words say, none twice;
     and 2–4 real clips** (NOAA's ROV footage of the deep sea, the `video:` search of Commons, the aquariums' own
     footage), cut with ffmpeg to the moment that fits (`ffmpeg -ss <start> -i <clip> -t <seconds> -an`), kept as
     `stories/media/<story>/<name>.mp4` and picked as `file:` with `"move": "hold"` (they move by themselves). Two
     clips of Commons can be the same footage under two names (the trial: `Bathynomus giganteus.webm` and the ROV clip
     at 816 m): one of them only.
  2. **Comparisons drawn in code** where a size or a figure is told: `python tools/ikimono_thuoc.py <picture> <out.mp4>
     --cm 50 --seconds <time on screen + 0.5>` lays the creature, cut out of a dark ground (a museum specimen on black),
     on a dark green page and draws a yellow ruler under it counting to the figure (the trial's 「体長 約50cm」). Kept
     and picked as a clip, with `<name>.credit.txt` 「コードで描いた比較（写真: <its credit>）」. A creature under a
     millimetre: `--cm 1 --unit mm`, and `--span 0.6` draws it shorter than the ruler for a line that says it is under
     the figure (#208, 「体長は1ミリにも満たず」).
  3. **The right species, checked on the page of every pick** (common rule 19): the `wiki:` search of a creature mixes
     in others (the trial's: a crab, a fish), and a web picture of the same look can be another species (the trial: a
     photograph of 「エノスイグソクムシ」, a new species of the same genus, was found for the giant isopod and left out).
  4. **Live animals before specimens**; a museum specimen where it shows best (a face in close-up, the ruler); **no
     words, logo or watermark in the picture** (an aquarium's 「©TOBA AQUARIUM」 in a corner is cut off:
     `05-toba.jpg` of the trial lost its foot); **no gore, no animal killed or eaten, no dead animal shown as such**
     (the TikTok feed, as channel 6's rule); a person in a picture (a keeper, a scientist holding the animal) only
     with the face away or out of the window (`tools/mask_faces.py` else).
  The first picture, at 0.0 s, is the creature itself, sharp, its face or its whole body (coordination rule 2a).
  Every picture moves (`push-in`, `pan-right`, `pull-back`, a `focus` on the creature) except the clips.
- **The searches**, for each creature: `wiki:<its Japanese name>`, `video:<its Latin name>`, `web:<Japanese name> 水族館
  => <wish>`, `web:<English name> => <wish>`; the find-only story `stories/2026-12-12-thu-ikimono-anh.json` tried them
  on three creatures (the giant isopod: about 15 good photographs, some of 4288×2848, and NOAA clips of 854×480; the
  tardigrade: micrographs and two clips of 1706×960; the naked mole-rat: few free photographs, Japanese zoos' on the
  web). Each pick is credited in `<name>.credit.txt` when it is kept as `file:` (the author or agency and the licence).
- **Music**: Satie's Gymnopédie No.3 at 0.7, as the trial (`music:file:stories/media/music/satie-gymnopedie-3.mp3`).
- **The caption** (the script side's): as every channel's; hashtags with `#生き物 #深海` or the like and `#shorts`.

**The video channels — 2, 3, 5, 10, 11** (channel 6 left them on 9/12/2026: `kiroku` above; channel 4 the same day:
`uchu` above). The usual story file with `"style": "band"` (`"full"` when the source
video is vertical), the five effects (`"fx": {"motion": true, "depth": true, "text": true, "face": true, "enhance":
true}`), a `kicker` (a short seal of the kind, free), a `masthead` of 12 characters at most (the name of the film, the
star), and for every scene `label`, `headline` (2 rows at most) and `lines`; the first line a `"quote": true` hook.
The issue says which video of the box the story is cut from (the file's name).
- **The video itself is not pushed.** The owner drops it into the channel's box, a draft release `nguon-kenh-<NN>`
  (GitHub → Releases; a draft is seen by the owner alone; "Save draft", never "Publish"). `python
  tools/source_clips.py boxes` lists the boxes, `… get <channel> <file> <folder>` takes a video out.
- **The cuts** (owner, 8/12/2026): moving, **5 seconds at most**, **without the sound of the source**, clean of
  burnt-in words and logos (`--crop`), **never two neighbours in a row** (two cuts shown one after the other are taken
  5 seconds apart at least in the source), none twice. `python tools/video_frames.py <video> <story>` lays out the
  shots with their times; `python tools/source_clips.py cut <video> <story> 75.4-79.6,1:32-1:36 [--crop x,y,w,h]`
  cuts them into `stories/media/<story>/a_00754_042.mp4` (source, start and length in tenths of a second) and prints
  the `file:` searches; `python -m news.custom` holds a story dated from 2026-12-09 to these rules.
- The reviews (2, 5, 10, 11) do not tell the ending of the
  film: that is the script's rule, and Claude does not show the last scenes of the source either.
- The risk the owner knows: footage of films, anime and TV is recognised by the platforms, and a whole film kept in a
  public repository can be taken down by its owner: the boxes stay drafts and a video is deleted from its box once
  its story is made.

**Channel 2 (the trial of 13/12/2026, approved).** The owner sent a Vietnamese review of the Japanese horror film
「不安の種」 (2013; 20 minutes, 854×480) with "làm thử kênh 2, m nghĩ nên làm như nào", then "bản dựng thử ngắn thôi
nhé". The first trial opened on the film's own opening (eye-like seeds crawling on a road, a family moving in, told
flatly) and was turned down: "hook như thế thì đ ai xem". The second, `stories/2026-12-13-thu-kenh2-fuan.json`
(15.8 s; its three lines are a placeholder Claude translated from the reviewer's words, for the trial only; the
script side writes the real scripts), was approved: "Duyệt". Its cuts and what each shows:
`stories/media/2026-12-13-thu-kenh2-fuan/README.md`. **These lines are channel 2's own rules beside the block above**
(not 3, 5, 10, 11: common rule 4).
- **The hook is the most shocking moment of the film, not its opening**: the first line says it in plain words, the
  shock said by about second 3–4 (「生け垣で「助けて」と叫ぶ男を引っ張り出すと、その体は、半分しかありませんでした。」), and
  the next line goes back to how it began (「…声を聞いたのが、始まりでした。」); then the story in its order. The ending of
  the film is still not told (the block above).
- **The hook's cuts follow its words**: two or three cuts in the first scene, each the moment its words speak of (the
  man in the hedge at 0.0 s, the hand parting the branches, the fall), about 2 seconds each. A cut may hold the
  shots of one moment (the fall: three shots in 3.4 s).
- **Every line is `"quote": true`**: the whole line big under the band, no headline under it (on the first trial
  the captions under the band were small and grey). Each line is then 56 characters at most (common rule 12b): a
  longer one is two lines of the story, the words unchanged. The script side writes it; Claude adds it where it is
  missing. The `band` frame prints no `keywords` in colour: a story needs none.
- **A review video in another language is a source like the film itself**: the script side retells its story in
  Japanese; the cuts are taken from the film's footage inside it, cropped clean of everything the reviewer laid on
  it (its title bar, logo, watermark, subtitles, subscribe buttons: the trial's crop `--crop
  0.151,0.24,0.598,0.76`, found on a sheet of frames of that video; another video needs its own). A source of
  1080p without words is better: the trial's 480p is enlarged in the band.
- **No blood and no wound in a cut** (Claude's choice on the trial, not the owner's word: TikTok, as channels 6 and
  13): the frames with blood of the source (113–117.5 s) were left out.
- **Music**: the trial used Satie's Gnossienne No.1 at 0.7
  (`music:file:stories/media/music/satie-gnossienne-1.ogg`), darker than the gentle piano, for a horror film.
- **Claude's reading, not the owner's words**: the table of 8/12/2026 gives channel 2 romance films and TV drama,
  and the owner sent a horror film for it and approved its trial; so channel 2 reviews the films the owner sends to
  it, of whatever kind. The label and the issue title stay `[2. Review phim A]`.

**Channel 9** (`showa`) and **channel 1**: as their blocks below say (block 9; blocks 1 and 7H). **Channel 8** is made
in `japan-remix-video-factory` (the first section of its `CLAUDE.md`): the script side pushes
`doodle/stories/<name>/story.json` (`title`, `issue`, `pace`, `card`: the rows of the white title card, `keys`: the
words in red, `lines`: each `{"text": …}` with an optional `"say"` and `"end": true` on the last line of a part) and
`doodle/stories/<name>/caption.txt` there, opens the issue in that repo with the same tool, and measures with `python
tools/readings.py doodle/stories/<name>` there (at least 60 s, no upper limit: owner, 11/12/2026, "kịch bản bao nhiêu
thì dựng bấy nhiêu, tối thiểu 60s là đc"; a line Claude finds no source for stays, with a ※ note in the caption). What a channel-8 script must be since 9/12/2026 (a
real person known around the world, told in the third person, the first line the title read over the white card,
nothing of a named person made up or told wrong): the section "The script of a channel-8 video" of that file.

### What Claude could not do on 8/12/2026
- **The boxes of channels 1, 2, 4, 6, 10 and 11 do not exist yet, and the boxes of 3, 5 and 9 are published** (anyone
  can download their videos): a cloud session may not create or edit a release ("Creating, editing, or deleting
  releases is not permitted for this session type"), and Claude did not go round that. The owner makes a box in a
  minute: Releases → "Draft a new release" → tag `nguon-kenh-02` (two digits) → title `Kênh 02 · Review phim A — Hộp
  thả video nguồn` → "Save draft". A published box is public: the owner deletes the videos in it that are no longer
  needed, or deletes the release and makes a new draft with the same tag.
- **On 9/12/2026 the boxes 02, 03, 04, 05, 06, 10 and 11 stand as drafts, all empty** (`gh api
  repos/maihaianh2911-bit/japan-news-video-factory/releases`): the owner made them. There is no `nguon-kenh-01` (channel
  1 searches its pictures) and no `nguon-kenh-09` (the draft `kenh9-mau` keeps 3 sample videos).

## The common rules — every channel of this repo (owner, 26/11/2026)
The owner asked for one list of the rules that hold for every channel, went through it in a chat and said "đẩy bản
quy tắc chung của mày thay cho bản cũ đi" (26/11/2026). It replaces the "Iron rules" of 16/11/2026 and "The owner's
rule changes of 19/11/2026", and **it wins over any older sentence in this file or in `AGENT_JNEWS.md`**. The rules
keep the numbers the owner saw in the chat (12b included). Where an older sentence says "iron rule 1, 2, 3", read
common rules 1, 2, 3; "rule change 1 … 6" are common rules 7, 10, 9, 11, 20, 17. What differs from channel to
channel (the length, the hook pattern, the frame, the voice and its speed, the music, the issue title) is not here:
it stands in that channel's own section.

**A. Iron rules**
1. **The video is in Japanese (tiếng Nhật)**: the voice (a Japanese VOICEVOX voice), the script lines, the
   subtitles and the on-screen text. A script in another language is put into Japanese first. Check the language
   of `lines` and the voice before the voice step, and again on the finished video. A video in the wrong language
   is not delivered: fix it and render again.
2. **Vertical (1080×1920), and never under 61 seconds** (owner, 19/11/2026: "chỉ cần trên 61s"; the "60 seconds"
   of the older text is gone). Under 61 s: add true scenes and details of the same story, never padding, and tell
   the owner what was added. Only exception: a trial or sample video — the owner says so, or the issue title or
   notes say `thử`, `mẫu`, `test` or `demo`. **The machine holds to it since 04/12/2026** (as in
   `japan-remix-video-factory`): `python -m news` refuses a voice under 61 s before the video is made (the run fails
   and the issue says why), unless the story carries `"trial": true` or its name has `thu`, `mau`, `test` or `demo`
   (`2026-11-30-thu-jidai-takamatsu`). A real video is measured with `tools/readings.py` first, so it never gets there.
3. **Every video is over 60 seconds, with no ceiling** (owner, 11/12/2026, when Claude asked whether the 聖断 script
   of issue #205, measured at 82 s, was kept or cut to 64 s: "đã bỏ luật cũ rồi cơ mà, giờ chỉ cần trên 60s là đc").
   The video is as long as its script: Claude does not ask about the length of a long script and does not cut it;
   the 61–65 s and 63–64 s of the lines below and of the blocks are the old aims, no longer a limit. The floor stays
   (rule 2: `python -m news` refuses a voice under 61 s, under 60 s for `uchu` and `kiroku`). `python -m news` has no
   ceiling for any video since 11/12/2026, and `tools/readings.py` no longer warns of a long script; `"max_seconds"`
   is still read in the older stories and does nothing. The record of the old rule: **until 11/12/2026, every video
   was 61–65 seconds; only the film channel was longer, 2–3 minutes** (owner, 26/11/2026: "trừ phim
   ra, còn lại cho về hết 61-65s"; before, each channel had its own length: `ts` up to 80 s, history up to 138 s).
   A script that ran longer was cut to its main thread and its most gripping details, never delivered long. `python -m
   news` refused a voice over 67 s before encoding (2 s allowance for VOICEVOX pause variance over a 65 s estimate),
   unless `"trial": true` or a trial name. **A video the owner allows to run longer** carries `"max_seconds": <n>`
   (67 < n ≤ 90): the ceiling of that one video becomes n (owner, 9/12/2026, of the Nogi script of issue #197 measured
   at 72.6 s: "Cho dài 72 giây lần này"; `2026-12-09-nogi-meiji` carries 75). Only on the owner's word, for one video.
   **Channel 4's `uchu` videos are at least 60 s with no ceiling** (owner, 9/12/2026: "Bỏ luật thời gian, chỉ cần
   tối thiểu 60s"; the block of `uchu`). **Channel 14's videos have no ceiling either** (owner, 11/12/2026, of a
   `fushi` script: "Đổi luật, cứ làm đúng như kịch bản t gửi, đừng quan tâm đến thời gian"; `meiga` since 12/12/2026). **Nor
   channel 13's `xpost` videos** (owner, 11/12/2026, of a script of 158 s: "Giữ nguyên, dựng đi"; the block of
   `xpost`). **Channel 6's `kiroku` documentary is at least 60 s, with no ceiling** (owner, 11/12/2026: "Trên 60s là đc";
   90–100 s from 9/12/2026): `python -m news` refuses a `kiroku` voice under 60 s, as channel 4's.
4. **A channel's own rules are for that channel only** (owner, 26/11/2026: "Đừng dùng luật của kênh phim vào
   đây"). A new channel that has no rules of its own yet follows these common rules and nothing else; ask the
   owner for the rest, never borrow another channel's rule.

**B. The script**
5. **Nothing is built before the owner approves the script** (owner, 21/11/2026: "đã chốt kịch bản đâu mà dựng").
   A script Claude wrote or changed is shown in the chat; no issue, no story file, no push and no search before a
   clear yes ("ok", "chốt", "dựng đi"). A remark about the script ("cuốn hơn", "61s thôi") asks for a new draft.
   (An issue the owner opens from the form with a script is the go-ahead for that script: unattended, Claude says
   on the issue what it changed.)
6. **A script is shown as one continuous text**: the Japanese in one piece, then its Vietnamese meaning in one
   piece; never cut into numbered scenes or bullet points (owner, 18/11/2026).
7. **A script the owner sends may be improved** (owner, 19/11/2026: "Sửa cả kịch bản tao gửi"): cut, add, rewrite
   so that it is better and more gripping, keeping the owner's story and main idea. Say what was changed.
8. **A story, never an encyclopedia**: told like a storyteller, every sentence a new idea (nothing said twice),
   the sentences linked into one flowing narration. If the story itself is not gripping, say so and propose
   another one instead of sending a dull script.
9. **The telling may be dramatised** (feelings, a narrator's lead-in, suspense, the order of the telling); **an
   event or a quote of a real person is never made up and told as a fact.**
10. **Rumours and unconfirmed details may be told. The narration has no hedging words** (owner, 24–25/11/2026:
    no 「…といいます」「…と噂されています」「…らしい」「…ようです」); **what is unconfirmed is said in the posting
    caption only**, in a ※ note (which part is a rumour, what is known). Asked on 26/11/2026 whether the narration
    should name its source for a grave claim about a living person, the owner said: "ko, ghi vào caption thôi".
    Again on 26/11/2026: "cho phép sử dụng tin đồn, k ép phải đúng 100% sự thật, sẽ ghi ở caption sau" — a rumour
    someone has told (the press, social media, the owner's source video) may be used; Claude only never makes one up
    (rule 9). A narrator's line such as 「長く語り継がれてきました」 is not a hedge and may stay (owner, of the hook
    of `masako-rikon` with 「僕は、皇太子である前に、君の夫だ」: "2 câu đó rất hay"): it adds feeling, not doubt.
11. **The ending is free** (owner, 19/11/2026: "Tự do, miễn hay"), and not the same form on every video. An ending
    that comes back to the opening brings something new; it never reads the opening line again.

**C. The hook**
12. **What the hook says.** The first line is one complete sentence that someone who has never heard of the story
    understands: who, what happened, and the one thing of the story worth remembering (a contrast, a number, or a
    real quote). A name the Japanese audience recognises at once stands in the first line; an unknown name comes
    later. A channel with a hook pattern of its own follows it (the business channel: 「…の生みの親」).
12b. **The hook has no length to aim at: it only has to say the whole idea** (owner, 26/11/2026: "hook chỉ cần
    hết ý là đc"; the "about 44–48 characters" of the earlier text is gone). Only what the screen holds stays:
    the line printed big on the first picture (`"quote": true`) takes at most 4 rows, 56 characters; a longer
    first sentence is split in two lines of the story, the first part the big quote, the rest a normal line, the
    words unchanged. A hook read for more than 5 seconds needs two pictures in the first scene.
13. **The hook is on screen from the very first frame; the first picture moves from the first frame** (`push-in`
    or `punch-in`, never `hold`) **and stays at most 5 seconds.** (Since 26/11/2026 for every channel; it was the
    star channel's rule.)

**D. The pictures** (the detail of 15 and 16, and what the machine watches: "The picture rules of the edit" below)
14. **AI pictures are allowed** (owner, 29/11/2026: "Bỏ luật cấm ảnh AI"; until then: real pictures only, never a picture an image generator made up). Claude has no image generator: an AI picture is one found by a search (`web:`, `page:`) or one the owner makes from a prompt Claude writes. What stays, because common rule 9 stays (an event or a quote of a real person is never made up and told as a fact): **a real person is shown by a real photograph**, and an AI picture never stands for a real person in a moment that did not happen, nor passes as a press photo, a film still or a real work. AI pictures show what has no photograph: a scene of the past, an era, a mood, an object, an unnamed crowd. A video that carries one says so in a ※ note of its caption (「一部の画像はAIで生成したイメージです」), and the owner switches on the platform's AI-content label when posting a realistic one (TikTok and YouTube ask for it). Claude still looks at every picture itself. A colourised copy of a real black-and-white
    photograph is a real picture (owner, 26/11/2026: "ảnh có màu ko tính là ảnh AI"). The narrator characters
    (the samurai, the Shiba) were drawn by ChatGPT for the owner.
15. **The first picture is the best of the video**: sharp, the face of the main person clear (or a place or a
    thing the Japanese audience recognises at once), right for the hook line, a photograph (not a newspaper page,
    a document or a collage with text), the face in the upper half of the frame.
16. **Faces**: the whole face stays in the frame while the picture zooms or pans; no text lies over a face; in a
    picture of several people the one spoken of is the clearest; never a picture in which that person's face is
    very small.
17. **Every scene has its own fitting picture; a scene whose words last over 6 seconds has at least two** (about
    6.5 kana a second at speed 1.0); **every picture moves** (no `hold`). A picture with a logo, a watermark or
    burnt-in text, or a small blurred copy, is left out.
18. **The picture library first** (`python tools/library.py`), the searches for what it lacks; a pick that passed
    the review is kept in the library. When no picture passes, search again or tell the owner which scene lacks
    one: a poor picture is never taken just to be done.
19. **The picture review before the render**: every pick is checked against the words spoken while it is on
    screen and against the title and page of its source (the right person, the right event).
20. **The pictures, the footage, the voice and the music of a video the owner sends may be used** (owner,
    19/11/2026). The owner was told the risk (music under copyright is recognised by YouTube; the more of the
    source a video carries, the more it counts as reused content). The engine cannot put a sound of the source
    into a video yet: that needs new code and a trial the owner approves.

**E. Frame, voice, music**
21. **One voice for every channel: 青山龍星, held by the machine** (owner, 26/11/2026: "quay hết về giọng nam cũ của
    kênh hoàng gia"; 27/11/2026, after videos of that day still came out in もち子さん and 玄野武宏: "Ép tất cả các
    kênh quay về giọng nhật cũ, k đổi lung tung nữa, giọng nam cũ của kênh hoàng gia nhật ấy"). The voice step
    reads every line with 青山龍星/ノーマル whatever the story says: a `"speaker"` key is not read
    (`news/voice.py`, `voice_name`; `python -m news.custom` warns of it), so leave it out. No voice trials and no
    other voice offered to the owner. **No channel has a fixed frame, and the look is never a hard rule** (owner,
    26/11/2026: "tao ko muốn có luật cứng như kiểu khung hay full hình… vì luật cứng thì có video phù hợp có
    video ko phù hợp"): the frame, the narrator character, the moves and the cuts are chosen for each video by
    its pictures and its story ("Frame and voice by content"). Where a channel's own rules name a frame (history
    `band`, `ts` `full`), that is where to start, not a must; say in one line which frame and why. One exception the owner made
    (26/11/2026): the imperial-family kind keeps a set of three frames and turns among them (its block in "The
    rules of each kind of video"); the history kind has one frame for each of its three kinds of content (owner,
    27/11/2026: "chốt 3 khung cho 3 loại nội dung", its block). Two things
    the engine ties: a narrator character stands only in the `band` frame, and `full` needs tall, sharp pictures.
    The speed of the voice and the music are the channel's own rule.

**F. Checks and delivery — check before the render, render once** (owner, 26/11/2026: a check that comes only
after the render means rendering again, "như thế sẽ mất thêm nhiều hạn mức")

Before the render (no render is spent):
22. **The reading.** `python tools/readings.py stories/<name>.json` (`pip install pyopenjtalk`) prints every line
    as the voice engine's dictionary reads it. Look at names, numbers and kanji with several readings; a wrong
    one is written `{"text": …, "say": "<kana>"}` in the story, and the tool is run again.
23. **The length.** The same tool estimates the voice from that reading and the real speed of the voice (measured
    on 34 videos: 0.5 s off on average, 1.8 s at most), never from the written characters. Aim at an
    estimate of 63–64 s: the tool warns under 63 s and over 64 s (only the film channel is longer, common rule 3).
    **Since 30/11/2026 it also counts the pauses at quote marks inside a line (「」『』) and at every ・**: three of the
    four videos of that day came out 2–2.5 s longer than estimated for want of them and were rendered again. On 17
    videos the estimate is now 0.6 s off on average, 1.9 s at most; a video estimated over 64 s can come out over
    65 s. The lengths written beside the model scripts in the blocks below were measured before this change:
    measure a script again before the build.
    **Measured again on 8/12/2026, against the voice engine itself** (the two board trials had come out 1.0 and
    1.8 s longer than estimated): the tool now counts the sounds as the engine does (a small ャ ュ ョ is no sound of
    its own) and every stop of the voice inside a line once (a run of marks between two spoken stretches: 、 。 ！？
    … 「」 ・ 〜 → 【】 or a space; ！？ is one stop, 」「 is one, … is one — it counted ！？ twice and … not at all).
    On the 977 lines of 70 stories the estimate is 0.3 s off on average for a whole story, 1.2 s at most (the
    formula before: 0.9 and 3.4 on the same stories). **With a voice engine in the session the length is measured,
    not estimated**: `bash tools/voicevox_session.sh` starts one (1.9 GB, about a minute), and the tool then
    prints `measured with the voice engine: … s`: on five finished videos (62.7–65.8 s) that was 0.13 s from the
    real length at most. A script that was measured at 63–64 s with the tool before 8/12/2026 can read differently
    now: the number of today counts.
24. **The pictures.** Rule 19 on the preview (the stills of every scene and `tools/review_picks.py`), and every
    `warning:` of the preview settled (a cut face, text over a face); and no face that is very small.
25. **The caption** is written and checked (`python -m news.captions`) before the render, and pushed with it.

After the render (light):
26. **One overall look at the finished video, start to end, once**: one frame a second on sheets (`ffmpeg -i
    video.mp4 -vf "fps=1,scale=320:-1,tile=6x3" sheet-%02d.jpg`: the moves, the text, the faces), and the
    machine's numbers (the real length over 61 s, the right voice). Not a second and a third viewing. Take the
    one file, not the whole `renders` branch (10 GB): `gh api "repos/maihaianh2911-bit/japan-news-video-factory/
    contents/<name>/video.mp4?ref=renders" -H "Accept: application/vnd.github.raw" > video.mp4` (a file under
    100 MB; `status.json`, `sources.json` and `subtitles.srt` the same way).
27. **Faults found there are gathered, fixed in one push and rendered again once.** A fault of the caption alone:
    push the caption alone (only the caption is published, the video is not made again).
28. **Listening to the video** (`tools/listen.py`) only for the first video in a new voice, or when a name is not
    in the dictionary.

Delivery:
29. **Only the finished video is sent**: the video file and its caption file in the chat, with the links. No
    previews, stills or progress pictures. The files are the ones `python tools/video_issue.py --deliver` names
    `kenh<N>-<name>.mp4` from the issue's title, and the message starts with `Kênh <N> · <channel name>` (owner,
    04/12/2026: "cái này mà nhầm là đăng nhầm kênh đấy"; "How every chat works").
30. **Once a week, for each channel**, the owner sends the numbers of 3–5 videos (views, viewed against swiped
    away, average % viewed); Claude writes what got views into that channel's own rules.

## 8/12/2026: only channel 1 matters, and it is not held to one kind (read this first)
**Changed on 11/12/2026**: channel 1 is now 昭和の物語 (section "11/12/2026: channel 1 becomes 昭和の物語" near the top),
and the moves of #176 ("push-in and pull-back in turn") were replaced on 9/12/2026 by a move that fits each picture. The
rest of this section is the record of 8/12/2026.
On 8/12/2026 the owner showed in a chat a plan another assistant had drawn up from the owner's RPM table of the 14
TikTok accounts (as that plan quotes the table, which Claude did not see: account 1 has a high RPM; accounts 2, 3, 5, 11
and 12 a low one; the others none yet), and corrected the picture: "bây giờ chỉ có kênh 1 là cần giữ , còn lại 12 kênh
đều ko quan trọng , chủ đề kênh 1 bây giờ đang làm là hoàng hậu v...v , mấy video gần đây đều đăng ở đó chứ k phải đăng
ở kênh 7". Asked whether channel 1 now makes only the Empress's stories or the Shōwa emperor's too: "ko ép nữa , chỉ cần
hay là dc , t nghĩ kênh 1 có thể làm về tranh cãi hoàng gia , và cả vài nội dung cũ nổ view rồi". **This section wins
over every older line of this file about what channel 1 makes and about where a video of the block-7H kind is posted.**

- **Account 1 is the one to keep.** Nothing is tried on it: a trial of a new format, frame or voice goes on one of the
  other accounts, never on account 1.
- **The videos of the palace-controversy kind were posted on account 1, not on account 7**: the recent videos of the
  table "kênh 7" of `DA-LAM.md` (#176, #188–#194: Empress Masako under criticism and who stood by her, seal `皇室秘話`;
  the owner did not list them one by one). Their issues keep the title `[7. Hậu trường Hoàng gia Nhật]` and their files
  the name `kenh7-…`: on them the 7 is the kind, not the account.
- **From 8/12/2026 a video made for account 1 is opened as channel 1, whatever its kind**: `python tools/video_issue.py
  1 …`, so that its file comes out as `kenh1-…`, and its line goes into the table "kênh 1" of `DA-LAM.md`. The tool takes
  the seal `皇室秘話` under channel 1 since that day, beside `皇室の物語` and `皇室の話題`. The channel's name in the issue
  title stays `1. Hoàng gia Nhật trước Reiwa`: it is the account's label, and "trước Reiwa" no longer limits what the
  account carries.
- **Channel 1 is not held to one kind** ("ko ép nữa, chỉ cần hay là đc"). What the owner named:
  1. **the imperial family's controversies** ("tranh cãi hoàng gia"): the kind of block 7H, a member of the family under
     pressure or criticism and the answer to it. Written by block 7H (seal `皇室秘話`, `magazine` or `band`) and edited as
     #176 was: every picture shown whole (`"fit": "contain"`) over its own blurred copy, `push-in` and `pull-back` in
     turn (#192–#194 were rendered again that way on 8/12/2026);
  2. **the old kinds that drew views** ("vài nội dung cũ nổ view rồi"): the videos of block 1 with views
     (`2026-11-18-showa-sokushitsu` 127K, `2026-12-01-showa-macarthur` 75K) and the couple's love in a hard spot
     (`2026-11-17-masako-rikon` 105K), written by block 1 (seal `皇室の物語`).
  A story is chosen because it is good, not because it is of one of the two; the block of its kind gives its writing
  rules, and the common rules hold as before.
- **Claude's reading, not the owner's words**: "nội dung cũ nổ view" is taken as the kinds that drew views. Whether a
  story already told may be told a second time was not said, so the rule of `DA-LAM.md` stands: ask the owner before a
  story of the list is made again. Before a story is proposed for channel 1, read the tables "kênh 1" and "kênh 7" both.
- **The other accounts**: later the same day the owner gave each of them a kind and fixed who does what: the first
  section of this file (the other assistant's first plan, 2ch-style stories on accounts 2, 3 and 12 and its 34-second
  2ch sample in 16:9 on the branch `video-thu-6-kenh` of `japan-remix-video-factory`, was the starting point of it).

## The 14 channels of 4/12/2026 — replaced on 8/12/2026 (history)
On 4/12/2026 the owner had the TikTok numbers of all 14 accounts reviewed and put the 14 channels on four topics (the
Japanese imperial family, Japanese stars, Japanese history, the British royal family), one format a channel, made in
four chats. On 8/12/2026 the owner kept channel 1 and gave every other channel a new kind (the first section of this
file). The table of 4/12, its evidence and the four chats: `git show 548dab8:CLAUDE.md`; the numbers of every account
on 4/12/2026: `docs/KENH-NHAT.md` of `maihaianh2911-bit/japan-video-factory`. A chat now makes whatever issue the
owner names, by the table of 8/12/2026.

## How every chat works (30/11/2026; still holds)
A chat reads the common rules above, the lines "The same for every kind", "What the videos with views share" and **its
own channel's block only** (common rule 4), and `DA-LAM.md` before a story is proposed. Which chat makes which channel:
"The 14 channels after 4/12/2026" above.

- **Every video has one issue, opened with `tools/video_issue.py`, its title starting with the exact name of its
  channel** (owner, 30/11/2026, looking at GitHub's "Created by me" list: "Làm cách nào để tất cả video mai làm đều đc đẩy
  lên phần created by me, và phần tên kênh chính xác (cẩn thận nhầm)"). As soon as the owner approves the script, before
  any story file is pushed: `python tools/video_issue.py <channel number> "<Japanese title>" "<the idea in Vietnamese>"`.
  It writes the title `[<number>. <channel name>] <Japanese title> — <the idea in Vietnamese>` (the names of the table
  of 4/12/2026, as in `docs/KENH-NHAT.md`), puts the channel's label (the same words) and `jnews-busy` on it, prints its number
  for the story's `"issue"`, and refuses a channel of the other repo or a GitHub account that is not the owner's (the
  issue would not stand in "Created by me"). Never type a title by hand, never use an old one: **this wins over every
  older issue title in this file** (`[Tin Nhật]`, `[TS]`, `[Lịch sử]`, `[Đời sống Edo]`, `[Doanh nhân]`, `[Tập đoàn]`,
  `[Bí ẩn]`, `[Vụ án]`, `[Kinh dị]`) **and every older kind label** (`jnews`, `ts`, `lich-su`, `edo`, `doanh-nhan`,
  `vu-an`, `kinh-di`), and the channel names before 4/12/2026 (`[9. Đồ dùng]`, `[8. Bí ẩn Nhật Bản top 3]`, `[13. Vụ án
  chấn động]`, `[14. Truyện kinh dị]`, `[7. Doanh nghiệp]`): the old issues keep them. The step labels
  (`jnews-find`, `jnews-pick`, `jnews-render`, `jnews-check`, `jnews-done`, `jnews-failed`, `jnews-busy`) stay: the
  workflow moves them by the story's `"issue"`, whatever the title. The workflow's opening step (labels and a comment
  when an issue opens) runs only for `[Tin Nhật]`: nothing is lost, it only called a Claude task this repo does not have.
  `python tools/video_issue.py --list` shows the 14 channels and the repo of each; `--check <issue> <channel>` says
  whether an issue is one of that channel.
- **The channel number of a video comes from one place: the title of its issue** (owner, 04/12/2026: "cái này mà nhầm là
  đăng nhầm kênh đấy"). The video file and its folder carry no channel, so a wrong number is a video posted on the wrong
  account. Three checks, all from the issue's title (what the tool compares since 8/12/2026: the first section of
  this file, "The channel check"):
  - **before the push that sets `stage: "render"`** (with the story's line already in its channel's table of
    `DA-LAM.md`): `python tools/video_issue.py --story stories/<name>.json`. It prints `ok: kênh <N> · <name>`, or
    stops on `WRONG CHANNEL?` when the story's frame, its seal (channel 1) or its table belongs to another channel, or
    when the story stands in a `ĐÃ DỪNG` table. Then the issue was opened under the wrong number (open a new one under
    the right channel and write its number in the story) or the story is wrong (the script side fixes it);
  - **the workflow runs the same check itself** before it takes, searches or renders a story whose issue carries a
    channel number: a mismatch is not made, the issue gets `jnews-failed` and the reason in Vietnamese;
  - **the delivery**: `python tools/video_issue.py --deliver stories/<name>.json <folder>` takes the finished video and
    its caption from `renders` after the same check and names them `kenh<N>-<name>.mp4` and `kenh<N>-<name>-caption.txt`;
    only that file is sent to the owner, and the message starts with `Kênh <N> · <channel name>`;
  - an issue opened under an older name of its channel keeps it (`[9. Đồ dùng]`, `[7. Hậu trường Hoàng gia Nhật]`): the
    number is the account, and the tool says so.
- **The tools of every channel** (owner, 04/12/2026: "gán các công cụ edit, tìm ảnh, làm nét v..v..v cho tất cả các
  kênh"), in the order of a video; each channel's block says which of them it leans on:
  - the source video (channels 1, 7 and any video the owner sends): `tools/video_frames.py` (a numbered sheet of its
    shots, stills and clips cut clean), `tools/listen.py` (its words when it has no captions; `bash
    tools/setup_session.sh listen`);
  - the script: `tools/readings.py stories/<name>.json` (the reading of every line and the length, before a number is
    given);
  - the pictures: `python tools/library.py list` and `… sheet <subject>` first, then the searches of the story
    (`wiki:`, `web:`, `page:`, `jps:`, `geo:`, `url:`, `file:`, `video:`, a wish ` => …`; the find runs on GitHub), and
    `tools/get_find.sh` to take the found files one by one; `tools/library.py add` keeps the reviewed picks;
  - sharpening: every story carries `"fx": {… "enhance": true}` (the render enlarges every picture under 1100 px on its
    shorter side and gives a dull one its light back); `python tools/upscale.py <in.jpg> stories/media/<story>/<name>.jpg
    --credit "<site>"` by hand for the picture that needs more or must be looked at before and after (the hook, a soft
    old photograph; the same model, kept in the repository); a colourised copy of an old photograph is searched too
    (`web:… カラー化`);
  - faces: the preview's warnings (`news/faces.py`), `tools/mask_faces.py` to cover a face that must not be seen (a
    private person's child, a stranger in the front), `bash tools/setup_session.sh cut` and rembg to cut a person out of
    a photograph;
  - the review: `tools/review_picks.py`, then `"review": "<n>/<n>"` (pictures passed / pictures picked; `python -m
    news.custom` takes the key since 11/12/2026 and warns when it does not count every pick); after the render, one look at a frame a second
    (common rule 26);
  - the caption: `python -m news.captions captions/<name>.txt`; the story: `python -m news.custom stories/<name>.json`;
  - the issue: `tools/video_issue.py <channel> …`; the channel before the render and at the delivery:
    `tools/video_issue.py --story` and `--deliver` (above).
- **Nobody is called when a machine step ends**: this repo has no `CLAUDE_TASK_URL` / `CLAUDE_TASK_TOKEN` (the
  workflow writes "Chưa gọi được Claude" on an issue without a fresh `jnews-busy`), so every video is made in a chat:
  keep `jnews-busy` on the issue while working, and end on `jnews-done` with `jnews-check` and `jnews-failed` taken
  off (on 30/11/2026 twenty-two finished issues still carried one of them and were put right).
- **A push that changes a story file runs that story again** (find or render, by its `stage`): a merge that brings
  old story files to `main` renders them all again (it happened on 30/11/2026 with the goods branch). Leave a story
  file as it is once its video is delivered.
- **First thing in a new chat: `bash tools/setup_session.sh`** (add `listen` when the owner sends a source video,
  `cut` to cut a person out of a photograph): the fonts, ffmpeg, the Python packages of the preview and the effects, the
  reading dictionary and the display typeface in one go; each part answers ok or MISSING.
- **Several chats push to `main` on the same day** (one for each channel): `git pull --rebase origin main` right
  before every push; a push that is refused is pulled and pushed again, never forced. Touch only the files of your own
  video (its story, its caption, its `stories/media/<story>/`, your own table of `DA-LAM.md`, your own block of this
  file, your pictures in the library): then two chats never meet in one file. The machine takes several stories at once.
- **The length**: `tools/readings.py`, aim at 63–64 s (common rule 23; calibrated against the voice engine on
  8/12/2026, and measured by the engine itself after `bash tools/voicevox_session.sh`).
- **The files of a find folder, one by one** (never the whole `renders` branch, which holds every video):
  `tools/get_find.sh <story> <dir>` takes `index.json`, `status.json` and the sheets; `tools/get_find.sh <story> <dir>
  3-2.jpg …` the named files; `tools/get_find.sh --picks stories/<story>.json <dir>` every file the story picks. The
  folder to give `--pictures` and `tools/review_picks.py` is `<dir>/<story>/find`. A finished video the same way:
  common rule 26.
- **A line heard in the source's own sound** (made for the ghost-story videos, 30/11/2026): `{"text": "<the words>", "sound": "stories/media/<story>/<clip>.mp4"}`
  in `lines` — the voice step puts the clip's sound there instead of the voice (`news/voice.py`, `source_sound`).


## The rules of each kind of video (owner, 26/11/2026: "oke ổn") — one block a kind
**The block numbers are not the channel numbers** (the owner names a chat by its channel number, "kênh 13"): each
heading below ends with its CHANNEL; take the block whose heading names the channel the owner said, never the block
with the same number. Channels 2 and 12 have no block here: they are made in `japan-remix-video-factory`.
**Since 4/12/2026** ("The 14 channels after 4/12/2026") the blocks of the channels that work keep their numbers
(1, 2 and 6, 2, 3, 6, 7H, 9); the blocks of the new formats are named by their channel ("Ký ức Shōwa … — CHANNEL 6"),
and the blocks of the stopped kinds were taken out ("The stopped kinds", at the end of the blocks).
Each chat makes one kind: it follows the common rules above and its own block here, and never borrows another
kind's block (common rule 4). In a block, **must** is what the owner said for that kind; **to start from** is a
suggestion, because the look of a video is chosen for that video (common rule 21). These blocks win over any
older sentence about a kind further down in this file.

**How the rules of a kind are changed** (owner, 29/11/2026: "Quét, đưa luật cũ, ví dụ cũ, đề xuất lụat mới, viết kịch
bản thử theo luật mới, sửa, duyệt, rồi mới đẩy luật mới lên"): (1) look at the kind's recent videos; (2) show the
owner the kind's old rules; (3) show examples of the old writing; (4) propose the new rules; (5) write one trial script
by them, in the chat; (6) the owner corrects it; (7) the owner approves; (8) only then are the new rules written on
`main`. Nothing of a kind's rules goes to `main` before step 7: on 29/11/2026 Claude pushed rules for two kinds after
step 4 and was told "chưa viết thử kịch bản tao chưa duyệt gì đã đẩy lên nhánh chính, m làm việc kiểu đéo gì đây"; both
were taken off again. Each channel is done on its own. (On 4/12/2026 the owner had Claude write the basic rules of
the new channels without these steps: "m tự học cách viết, thêm luật cơ bản vào các kênh mới". Their first scripts
go through steps 5–8.)

**The same for every kind**, so that no block repeats it: Japanese; over 60 seconds, no ceiling (common rule 3, 11/12/2026); the voice 青山龍星 (no `"speaker"` key); **loud: every new story carries `"voice": 2.4`** (owner,
26/11/2026, asked whether the imperial-family and star videos, until then at 1, should come up to the other
kinds: "có, tăng tiếng của mọi video"); the five effects `fx`; the script approved before anything is built; the
checks before the render; the caption. **A story already told is not told again, on any kind** (the same person
may come back, the same story may not). **The list of every video made is `DA-LAM.md`**, at the root of `main`, one
table a kind (owner, 26/11/2026: "xoá hết video cũ đi", and before, of the other repo: "xoá tất cả video đi (t đã lưu
cả rồi), nhưng lưu cái gì lại để khỏi dựng nhầm 1 video 2 lần"): **read it before proposing or accepting a story**,
and tell the owner when the story is already there instead of making it again; **in the push that sets `stage:
"render"`, add the story's line** at the foot of its kind's table (date, Japanese title, the idea in Vietnamese, the
issue, the story's name between backticks; `python -m news.custom` warns of a story at stage render that is not in
the list). The videos on the `renders` branch are deleted once the owner has saved them (all of them on
26/11/2026: Run workflow → "Dọn video cũ" with `keep_days` 0), so a link to an old video no longer works; the story
files stay in `stories/`, and **the picture library stays** (owner, 26/11/2026: "kho ảnh đã đc chọn thì để lại nhé"):
it is on `main` (`stories/media/library/`), and the picks of every reviewed video go into it before its video is
deleted (common rule 18).

| Channel (block) | Issue title (label) | Seal (`kicker`) | `pace`: speed, line pause, scene pause | Music |
| --- | --- | --- | --- | --- |
| 1 (blocks 1 and 7H) | `[1. Hoàng gia Nhật trước Reiwa]` | `皇室の物語`, `皇室の話題`, `皇室秘話` (one of them, held by the machine) | 1.25, 0.05, 0.15 | the owner's flute, 0.7 |
| 9 (block 9) | `[9. Chuyện thật ít người biết 3選]` | none on screen (`showa`) | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 7 (`bbs`), 12 (`2ch`) | `[7. Truyện bảng tin]`, `[12. Truyện 2ch gia đình A]` | the board's name or tag, the script's | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 13 (`ikimono`) | `[13. Truyện 2ch gia đình B]` | the script's `kicker` (「生き物の不思議」), in a green tag at the top left | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 14 (`meiga`) | `[14. Tình huống 60 giây]` | the script's `kicker` (「名画の秘密」), in a crimson tag at the top left | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 6 (`kiroku`) | `[6. Thế chiến 2]` | the script's `kicker`, small in gold on the title card | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 4 (`uchu`) | `[4. Sao Nhật B]` | the script's `kicker`, in a purple tag at the top left | 1.25, 0.05, 0.15 | gentle piano, 0.7 |
| 2, 3, 5, 10, 11 (the video channels) | `[2. Review phim A]` … `[11. Review phim B]` | free, the script's | 1.25, 0.05, 0.15 | gentle piano, 0.7 |

- The speed 1.25 is one speed for every kind since 26/11/2026 (the history videos read at 1.08–1.15 before); `ts`
  keeps the owner's 1.3.
- **The owner's flute** (owner, 25/11/2026, after two trials with flute pieces of Commons: "dùng sáo tao gửi này";
  26/11/2026: "cho 2 kênh hoàng gia, kênh nghệ sĩ dùng sáo trúc tao gửi"): the search
  `"music:file:stories/media/music/owner-flute-1-long.mp3"` (the 58.7-second piece
  `stories/media/music/owner-flute-1.mp3` joined three times with 4-second cross-fades, 168 s, so that it never
  jumps where it would loop; credited 提供音源) and `"music": {"pick": "<k>-1", "volume": 0.7}`. No other flute.
- **The gentle piano** (owner, 21/11/2026: "nhạc nền rít quá, cho nhẹ thôi"): `music:Gymnopédie Satie piano`,
  `music:Chopin Nocturne piano`, `music:Debussy Clair de lune piano` at `"volume": 0.7`; no shakuhachi or other
  shrill solo instrument.
- **The issues** (since 30/11/2026, "The 14 channels after 30/11/2026"): Claude in the chat opens the issue with
  `python tools/video_issue.py <channel number> "<Japanese title>" "<Vietnamese idea>"` (the title and the label are the
  channel's exact name, the number of the channel list, not of the blocks here), comments the links, keeps `jnews-busy`
  while working and ends on `jnews-done`. The block numbers are not the channel numbers: block 2 is channel 3, block 6
  channel 4, block 3 channel 5.

### What the videos with views share — where every new channel's writing starts (Claude's reading, 4/12/2026)
The owner, 4/12/2026: "m tự học cách viết, thêm luật cơ bản vào các kênh mới (các kênh cũ đã hiệu quả thì để nguyên
luật), các kênh cũ k hiệu quả thì xoá đi". Claude read the scripts of the videos that drew over 2,000 views on TikTok
(`2026-11-18-showa-sokushitsu` 127K, `2026-11-17-masako-rikon` 105K, Philip and Elizabeth 101K and Margaret 4,871 in
`japan-remix-video-factory`, `2026-12-01-showa-macarthur` 75K, `2026-11-26-danjuro-mao` 60K, `2026-11-24-nakao-ikenami`
18K, `2026-11-28-odawara` 14K, `2026-12-02-saijo-hideki-8nen` 11K, `2026-12-03-maboroshi-minzoku` 4,046,
`2026-12-02-nakayama-miho-2nen` 2,382, `2026-12-02-showa-insuji` 2,326) against the 40–300 of the rest. What they share
is below. **The blocks of the new channels (4's comedians, 6, 8, 10, 11, 13, 14; 12 in the remix repo) start from it;
the blocks of the channels that work (1, 3, 5, 7, 9) keep their own rules and are not changed by it.** The first script
of each new channel is still shown to the owner before anything is built (common rule 5), and what the owner corrects
on it is written into that channel's block.

**A story video**
1. **A face or a name the audience knows at once, in the first words**: the Shōwa emperor, 雅子さま, Elizabeth II,
   團十郎, 中尾彬, 豊臣秀吉, 西城秀樹, 中山美穂; or a thing everyone has heard of and never seen (サンカ). The videos about
   people few know (真田昌幸, 竹中半兵衛, an Edo hawker, a businessman abroad) stayed under 300.
2. **The first line is one plain sentence with the hardest point of the story**, in one of the shapes that held:
   - a real line in 「」: 「皇女ばかりが生まれ、側室を勧められた昭和天皇は、ただひと言、「良宮でよい」と答えたといいます。」;
   - the danger seen from the other side: 「昭和天皇が会いに来たとき、マッカーサーは、命乞いに来たのだと思っていました。」;
   - the time since and the name, then one line that says what the video shows: 「中山美穂が亡くなって2年。残された妹と、
     一人息子の、その後の暮らしです。」;
   - two numbers that make a contrast: 「豊臣秀吉は、二十二万の大軍で、百年続いた北条家をわずか百日で降伏させました。」 (13 years
     old and 73 years together, in the Philip and Elizabeth video).
   Never a riddle, a line nobody can place, or a teaser with nothing in it.
3. **The other side or the danger comes at once**: one American in three wanting the emperor executed; a castle that
   謙信 and 信玄 could not take.
4. **Then the story in the order it happened**: four to six moments, each a scene of two or three sentences, every
   sentence something someone did or said; few dates, few names.
5. **Two to four real lines of the people themselves carry it**, short and plain to the ear: 「責任はすべて私にある」,
   「ぶーちゃん？」, 「見たか！」.
6. **One small thing a viewer can see in each scene**: the hand that trembled when MacArthur lit his cigarette, the
   onigiri for the plane, the apple pie, the ring stuck at the knuckle.
7. **The end is a concrete picture or a real line**, often coming back to the first line with something new: the
   photograph of the emperor beside MacArthur; 「ありがとう！」; the small town of Edo given to Ieyasu; never a narrator's
   conclusion.
8. **13–16 sentences, 61–65 s**, measured with `tools/readings.py` before a number is given.

**A 「…3選」 list** (`maboroshi-minzoku`, 4,046 views in a day; its model had 1.4 million)
1. **The first line is the title, read aloud**, nothing before it: 「日本に実在した、幻の民族3選。」.
2. **Each item opens with its card**: a scene whose only line is the quote 「1つ目。」 (`"value": "1"`, the item's name
   as its `headline`, in the `showa` frame).
3. **Each item in four to six short sentences**: what it was, one thing to see, one figure or year, the turn; **its
   name held to the last line** when it surprises (「その人々の呼び名は、サンカです。」).
4. **The strongest item last; the end is that item's last line**, or one short line; no greeting, no call to
   subscribe.

### 1. The Japanese imperial family — CHANNEL 1
**11/12/2026 — channel 1 is 昭和の物語** (section "11/12/2026" near the top): an imperial story is now one of its kinds
among others, written by the rules below.
**8/12/2026 — channel 1 is no longer held to this kind alone** (owner: "ko ép nữa, chỉ cần hay là đc"): it also takes the
imperial family's controversies, written by block 7H ("8/12/2026: only channel 1 matters", near the top of this file).
The rules below are the writing rules of the pre-Reiwa kind, one of the old kinds that drew views.
**Updated 4/12/2026 (approved by owner with trial script)**: channel 1 covers **the imperial family before Reiwa** —
the Shōwa emperor and Empress Kōjun, the Heisei couple (Akihito and Michiko), Empress Teimei and the three princely
brothers (Chichibu, Takamatsu, Mikasa), plus select iconic Meiji/Taishō episodes. (The current Reiwa household's
`神対応` and warm moments were channel 13's kind until 8/12/2026, stopped since; palace drama, contrasts and `スカッと` defences belong to channel 7.)
Two proven pillars on Japanese YouTube (650K–6.9M views):
1. **Courage and protection under heavy pressure**: war/rebellion, foreign pressure, rigid court custom, public hostility
   — answered by one decisive real line or act (protecting a wife, defending a loyal retainer, taking responsibility).
2. **Surprising, warm or humorous human episodes** from chamberlains' diaries and memoirs (`侍従長の回想`, `入江相政日記`…).

- **Must — the script (approved 4/12/2026, winning over older lines below where they differ)**:
  1. **Hook (≤ 56 characters, printed on at most 4 rows)**: name the well-known imperial figure in the first half of the
     sentence + put the sharpest tension or contrast by second 3 (a threat, an insult, or an act wholly out of character,
     such as the gentle Shōwa emperor's single outburst of fury). Never open by giving away a soft emotional outcome
     (「…涙を流しました」) and never open with a vague teaser.
  2. **Put the opposing force or pressure in sentences 2–3**: the rebels, the court faction, the hostile crowd, or the
     dilemma comes immediately after the hook; the body is how the imperial figure answers it.
  3. **One video = one single story thread, with the imperial figure at the centre of the narration**: never pack two
     separate anecdotes into 64 s (the fault of `showa-insuji`, 2,326 views), and never let minor figures (soldiers,
     chamberlains) take over the middle 40 seconds while the emperor disappears (`kyujo-jiken`, 747 views).
  4. **2–3 short real lines, plain to the ear**: archaic written Japanese in diaries/records (`朕`, `悉く`) is put into
     natural spoken Japanese keeping the exact true meaning, with a `※` note in the caption naming the source wording.
     No Wikipedia-style explanation or filler transitions.
  5. **End on a concrete visual scene or a time-jump payoff (X years later)** — never a narrator's moral or conclusion.
  6. **12–15 sentences, `pace`: `1.25 / 0.05 / 0.15`, measured at `63–64 s`** (`tools/readings.py`) so the rendered video
     lands cleanly in `61–65 s`.

- **Must — the pictures and pacing (approved 4/12/2026)**:
  1. **No picture stays on screen too long (~3–5 s per picture, ~16–20 pictures in a 64 s video)**: the hook picture
     stays at most **5 seconds** (if scene 1 lasts over 5 s, give it 2 pictures); in the body, **any scene/idea over 6 s
     must have at least 2 pictures**, and a long beat over 10 s must use 3–4 pictures (or be split into two scenes) so
     the visual rhythm never stalls.
  2. **Hook picture**: the sharpest real photograph of the main imperial figure (enlarged/lit with `enhance` or
     `tools/upscale.py`, or a clean colourised copy `web:… カラー化`), face clear in the upper half, clear of the hook text.
  3. **Body pictures (solving scarce event photos)**: do not force every scene to show a photo of that exact room/hour —
     alternate period portraits of the imperial figure with authentic historical context photos (the snowy street, the
     troops, the opposing statesman, postwar ruins). For Meiji/Taishō stories, crisp colour historical prints (`錦絵` /
     lithographs) may be used in middle scenes, while the hook remains a real portrait.
  4. **Tone, frame, voice, music**: old B&W or light `sepia` for the past, shifting to colour when the ending reaches
     later years; every picture moves (`push-in`, `pull-back`, `pan`), whole face inside the frame, `"depth": false` on
     flat documents/newspapers; turn among `"story"`, `"album"` and `"magazine"` (never >2 in a row); seal `皇室の物語`;
     voice `青山龍星` (`"voice": 2.4`); the owner's flute (`owner-flute-1-long.mp3`, `"volume": 0.7`).

- **Approved model script of 4/12/2026** (2.26 Incident — the one morning the gentle Shōwa emperor erupted in anger to
  defend his loyal chamberlain Suzuki Kantarō; 12 sentences, 629 kana, 63.5 s at 1.25; owner: "đc đó, rất hay"):
  穏やかだった昭和天皇が、生涯でただ一度だけ激怒したのは、信頼していた老臣たちが銃で撃たれた朝でした。1936年2月26日、
  雪の東京で千四百人もの若い兵士が反乱を起こし、重臣たちの屋敷を襲います。侍従長の鈴木貫太郎も四発の銃弾を浴びて倒れ、
  妻が身を挺して、とどめの一撃だけを食い止めました。ところが宮中へ来た陸軍の首脳は、反乱軍を責めるどころか、「国を思う
  気持ちは認めてほしい」とかばい始めたのです。その瞬間、三十四歳の天皇は、陸軍大臣をまっすぐ見据えて言い放ちました。
  「わたしが最も信頼する老臣を倒すのは、真綿でわたしの首を締めるのと同じだ」。それでも軍が討伐をためらうと、天皇はさらに
  言い切ります。「それなら、わたしが自ら近衛師団を率いて鎮圧に行く」。その気迫に押されて軍は動き出し、反乱はわずか四日で
  崩れ去りました。それから九年後の夏、敗戦の瀬戸際で、天皇が総理大臣に呼び戻した人物がいます。あの雪の朝に撃ち込まれた
  銃弾を胸に残したまま、七十七歳で立ち上がった鈴木貫太郎でした。終戦を決める地下の防空壕で、天皇のすぐ隣に座っていたの
  は、あの日、天皇が怒りで守り抜いた老臣でした。
  (※ note: spoken wording adapted from General Honjō Shigeru's diary 『本庄日記』.)

- **Earlier history and references** (kept for context):
  - **Must — the frame is one of three, in turn** (owner, 26/11/2026): `"story"`, `"album"`, `"magazine"`, never more than two videos in a row in the same frame; `"full"` and `"band"` are not used here.
- **Must — the music**: the owner's flute (above).
- **Must — the script** (owner, 29/11/2026, in the chat that looked into the videos without views: of the day's
  videos "0 video nào có view, tỉ lệ xem hết chỉ loanh quanh 8-10%, xem tb cũng ngắn". Claude wrote two trial
  scripts, the owner corrected each draft, then said "2 kịch bản vừa rồi ổn đấy" and "Đẩy luật mới lên đi"). The two
  scripts are the models: `2026-11-29-okinawa-kaenbin` (issue #110) and `2026-11-29-hiza-hihan` (issue #111). They
  win over the older "to start from" lines below:
  1. **The story passes three questions**: is someone in a hard spot (pressure, loss, criticism, illness, a
     choice)? is there one moment that answers it, a real line **or a real act**? does the first sentence leave a
     question? Any member of the family, the faces everyone knows first. (Claude's first proposal, only "a wife
     under pressure and her husband's one line", was turned down: "như thế thì làm đc 10 video là hết nội dung rồi".)
  2. **Rumours may be used, a source need not be certain** (owner: "Đừng ép nguồn phải có dẫn chứng 100%, lời đồn
     v..v cũng đc"). What is unconfirmed is said in the caption's ※ note; Claude never makes one up (common rules 9
     and 10).
  3. **The first sentence is one simple sentence**: the name everyone knows and the tensest point of the story (an
     anger, a criticism, a shock). No second line that teases (owner, of 「それでもお二人は、その日の予定を、一つも
     変えませんでした。」: "Câu này ko hay"; then giving the hook himself: "Thượng hoàng và bà Michiko từng bị ném
     chai xăng khi đi thăm người dân trên đảo X. T thấy chỉ cần tn thôi"). A hook that opens on a line nobody can
     place, with the name at second 4 and the strong word last, does not hold (Claude's first hook,
     「石ぐらい投げられてもいい」。そう言って沖縄へ向かった皇太子に…).
  4. **The other side opens**: the anger of the people, the criticism; the video is then how the person answers it
     (owner: "có thể cho phần tức giận của ng dân lên làm hook, còn thái tử xoa dịu cơn giận dữ ấy").
  5. **Every sentence is something someone did or something someone said.** No sentence of the narrator that
     explains, concludes, or only carries the story from one scene to the next (owner, of 「そこへやって来たのが、
     即位して間もない天皇陛下です。」: "Sao cứ viết mấy câu vô thưởng vô phạt kiểu này? Nó mang ý nghĩa gì đối với
     m?"; of 「天皇は、立ったまま国民に声をかけるもの。それが、それまでの当たり前でした。」: "Sao m có thể viết
     những cái câu ngu xuẩn như thế đc, nó mang lại ý nghĩa gì?").
  6. **One thread told as a story, never a report**: the hard spot, the moment, what the person did in answer, what
     became of it years later; few figures and proper names (owner, of a draft that strung fifteen facts together:
     "M thử tự đọc và cảm nhận xem m đang viết cái cục cứt gì").
  7. **The last sentence is a picture**, not a conclusion (「沿道でお二人を待っていたのは、炎ではなく、歓迎の
     人波でした。」; 「能登の避難所で膝をついていたのは、息子の天皇陛下と、雅子さまでした。」).
  8. **Before a script is shown, read it as a Japanese viewer scrolling past** (owner: "Nếu m là người nhật, m cảm
     thấy hook như vậy có đủ để giữ chân m ko?"): a sentence that would not hold you is rewritten first, and the
     owner is told so plainly. The Vietnamese meaning shown to the owner reads as a story too: the owner judges
     the script by it.
  9. **61–65 s, measured, not guessed**: `tools/readings.py` on the final text before a number is given (owner:
     "Vẫn 64s à ?", of a figure Claude had added up in its head), 12–15 sentences. **No comma after every word in a
     `say`**: the stories of 26–28/11 had it, the voice turned slow and choppy, and only 9–10 sentences fitted in
     64 s (423–442 kana), where the three videos that drew views had 14–15 (663–765 kana in 81–93 s at speed 1.2,
     pauses 0.1 and 0.2).
- **What the look into the videos without views found** (29/11/2026; the owner had them taken apart one by one,
  "Làm lần lượt từ video đầu tiên, lúc nào xong t báo thì mới làm video thứ 2"; only the first, `2026-11-28-
  tennis-court`, was done before the script rules were rewritten): its hook told what everyone knows and gave the
  answer at once; the same sentence stood on screen for 8 s; a small picture in a dark box came right after the hook
  (seconds 13–16); the body was a summary year by year; the teaser of second 8 was paid at second 54. The three
  videos that drew views (Claude's guess from the note on hooks of 44–48 characters: `masako-rikon`,
  `masako-propose`, `showa-sokushitsu`, all in the `story` frame) opened on a hard spot and a real line.
- **What drew views** (common rule 30; owner, 2/12/2026, of `2026-12-01-showa-macarthur`, issue #126: "hay lắm, video
  mới nhất nó view rồi, kịch bản ổn"; no numbers yet). The first video made by the script rules of 29/11 that the owner
  reports with views. Its script is in `stories/` beside the two models. What it has:
  - **a story many viewers already know** (the Shōwa emperor's first meeting with MacArthur, 27/9/1945). Claude, reading
    the first draft as a viewer, proposed to drop it because the answer is known; the owner: "Ko cần, nhiều ng biết thì
    vẫn hay, chủ yếu là cách kể của m thôi". So a known story is not dropped for being known: the telling is rewritten.
  - **what the rewrite changed** (the first draft opened on 「敗戦の翌月、…」 with 命乞い last, read a translated memoir
    sentence of 10 s, and listed known facts in the middle): a short hook, the name first and the strong word at about
    second 3 (「昭和天皇が会いに来たとき、マッカーサーは、命乞いに来たのだと思っていました。」); the other side right
    after it (one American in three wanting him executed); one small physical detail (his hand trembling as MacArthur
    lit his cigarette); the real lines short and plain to the ear (the account of 藤田尚徳: 「責任はすべて私にある。私の
    一身は、どうなろうと構わない。私はあなたにお委せする」, then his plea for the people's food); MacArthur's change shown
    as an act (he had not come out to greet him, and saw him to the door); the less-known turn last (1977: 「男子の一言の
    ごときことは、守らねばならない」); the last sentence the photograph everyone knows. 14 sentences, 576 kana, estimated
    63.9 s, came out 64.7 s; the disputed points in the caption's ※ notes.
  - **the look**: `story`, old photographs; the hook picture cut from the Commons original to the emperor alone, his
    face large in the upper half (`stories/media/2026-12-01-showa-macarthur/hook-showa.jpg`), then MacArthur in the same
    room; 18 pictures in 65 s; the owner's flute. Its picks are in the library (`showa-macarthur-1945`, `macarthur`,
    `showa-tenno`, `postwar-1945`).
- **Less gripping than the MacArthur video** (owner, 2/12/2026, of `2026-12-02-showa-insuji`, issue #136, the Shōwa
  emperor at the orphans' temple 因通寺 in 1949: "khá ổn, nhưng chưa cuốn bằng video trc về thiên hoàng showa"). Its
  hook was the owner's own plain statement (「昭和天皇は、戦争孤児たちが引き取られた佐賀の寺を訪ね、涙を流しました。」,
  after Claude's teasing hook was found too long). Claude's reading, told to the owner, not a rule: the first line
  gave the outcome (he wept) with no danger and no other side; the threat (the men with banners, one with a dagger)
  came only at second 35; two stories in one video (the girl, then the slope), the peak in the middle; no little-known
  turn at the end and no anchoring real photograph (none of the girl). For such a story, open on the other side and
  the danger (the man with the dagger waiting) and tell the gentle scene as what broke him; keep one thread.
- **To start from**: a story with a love, couple or mother-and-child side leads with it in the first line (owner,
  17/11/2026: `masako-rikon` was the only video with views); one moment a video (a whole life is the `ts` kind's);
  the owner's model script of 24/11/2026 ("When the owner sends an original video").
- The seal: `皇室の物語` (`皇室の話題` for news of the day).

### 7H. Hậu trường Hoàng gia Nhật: palace winds, contrasts & poised defences (`皇室秘話`) — CHANNEL 7
**8/12/2026 — the videos of this kind are posted on account 1** (owner: "mấy video gần đây đều đăng ở đó chứ k phải đăng ở
kênh 7"), and from that day one made for account 1 is opened as channel 1 (`python tools/video_issue.py 1 …`, seal
`皇室秘話`, the table "kênh 1" of `DA-LAM.md`); see "8/12/2026: only channel 1 matters", near the top of this file. The
rules below are the writing rules of the kind, whichever account it is posted on.
**Updated 4/12/2026 (approved by owner with trial script)**: channel 7 tells **behind-the-scenes palace pressure,
contrasts between imperial branches, and poised `スカッと` defences/rescues** — pressure from 宮内庁 or weekly press,
contrasts in conduct at ceremonies/press conferences (Akishino/Kiko vs the Emperor's household), and quiet, dignified
interventions by Princesses Kikuko, Hisako, Hanako, Sayako or Empress Masako. (Pre-Reiwa historical episodes belong to
channel 1; pure Reiwa `神対応` and warm family moments were channel 13's kind until 8/12/2026, stopped since.)
- **Autonomous operation (owner, 4/12/2026: "ổn, chốt 3 kênh này")**: channel 7 **does not require the owner to download
  and send videos** (since 90% of rival 20-min palace-drama channels on YouTube only slide static photos behind huge
  text). Instead:
  1. Scan high-view topics from the reference channels (`それいけ皇室`, `皇室の輝き`, `みんなの皇室`, `日本を愛で包む`, `皇室栄華`)
     and cross-check facts in `宮内庁` press transcripts, `週刊文春`, `女性自身`, `婦人公論` and chamberlains' memoirs, building
     with crisp original press photographs (16–22 photos per 64 s).
  2. When the owner chooses to send a video with real ceremonial footage, cut `<= 5s` non-adjacent clips as below.
- **Must — the script (4-beat structure, approved 4/12/2026)**:
  1. **Hook (≤ 56 characters, 4 rows max)**: name the royal figure immediately + a concrete, visible anomaly or moment of
     pressure at a ceremony or press conference (the too-short mourning veil, a pointed reporter question, an out-of-place
     seating/gift). Never open with a nameless generality (「祝いの裏で起きた返り討ち…」).
  2. **Raise the isolation/stakes in sentences 2–3**: 1–2 sentences showing why the moment was tense (relentless weekly
     articles, strict court protocol, or public criticism even from within the family).
  3. **The poised turnaround (`スカッと` / rescue)**: the defender answers **without raising their voice** — through
     impeccable protocol or one calm, devastatingly clear real quote in `「」`.
  4. **Safe boundary & visual ending**: no vulgar abuse words (`大発狂`, `意地悪`) that risk strikes/defamation; place
     documented acts side by side so viewers see the contrast themselves, keep unconfirmed palace rumours to at most one
     objective sentence with a `※` note in the caption, and **end on a concrete present-day scene** (never *"あなたはどう思いますか？"*).
  5. **11–15 sentences, `pace`: `1.25 / 0.05 / 0.15`, measured at `63–64 s`** (`tools/readings.py`, rendered `61–65 s`).
- **Must — pictures, source-video cuts & pacing (owner, 4/12/2026)**:
  1. **Source-video cuts ≤ 5 s each, never two adjacent cuts back-to-back**: cut small clips of **at most 5 seconds**
     from the owner's source video (cropped clean of burnt-in captions, title boxes and logos). **Never place two
     consecutive 5 s cuts from adjacent moments of the source video right after each other** (that creates a 10 s
     continuous stretch of the original video and risks duplicate/reused-content detection) — break them up with external
     press photos (`wiki:`, `web:`, `page:`) or jump to a non-adjacent part. **Reusing the same cut or picture later in
     another scene is allowed** when it fits the story. Always verify the year of any photo shown in a source video (the
     first source mislabelled a 2024 photo as 2000).
  2. **No picture held too long; cut on the person named**: hook picture ≤ **5 s** (2 pictures if scene 1 > 5 s); body
     pictures/clips **3–4.5 s each** (16–22 visuals per 64 s; ≥ 2 visuals for any scene > 6 s, 3–4 visuals if > 10 s). In
     contrast scenes, **switch the face on screen immediately when the narration names the other person**.
  3. **Look, seal, voice, music**: alternate `"magazine"` (modern weekly-magazine look) and `"band"` (with `masthead` ≤ 9
     chars when source clips/photos are landscape); seal **`皇室秘話`**; voice `青山龍星` (`"voice": 2.4`); owner's flute
     (`owner-flute-1-long.mp3`, `"volume": 0.7`).
- **Approved model scripts**:
  - **4/12/2026** (2004 press conference — Princess Sayako's calm defence of Masako at the height of palace criticism;
    11 sentences, 640 kana, 63.8 s at 1.25; owner: "hay, ổn"):
    療養中の雅子さまに批判が集まっていた2004年、義理の妹・紀宮さまが会見で返した答えが空気を一変させました。世継ぎの重圧の
    中で雅子さまが公務を離れると、週刊誌は連日のように厳しい記事を書き立てます。さらに秋篠宮さままでが会見で東宮家のあり方
    に苦言を呈し、皇室の中の溝までが公の場で取り沙汰されました。そんな渦中で開かれた、たった一人の義理の妹、紀宮さまの誕生
    日会見。記者たちは、小姑にあたる内親王からも厳しい言葉が出るのではないかと、質問をぶつけます。しかし紀宮さまは、静かな
    声でこう答えました。「東宮妃殿下のお立場やご苦労は、私などには計り知れない重さがあると思います」。さらに公務を休んでい
    ることにも、「何もお気になさらず、ゆっくり休んでいただきたい」と、真っすぐにかばい続けたのです。実際、紀宮さまは報道
    陣の目を避けて東宮御所へ足を運び、幼い愛子さまの遊び相手になって雅子さまを支えていました。翌年に結婚して黒田清子さんと
    なった後も、両陛下は彼女のマンションを笑顔で訪ね、一緒に夕食を囲んでいます。令和の即位礼の日、伊勢神宮の祭主として白い
    装束で誰よりも深く祈りを捧げていたのは、あの日、姉を守り抜いた義理の妹でした。
  - **3/12/2026** (`stories/2026-12-03-veil-kikuko.json`, issue #160, 63.6 s at 1.25): the 2000 funeral of Empress Kōjun,
    Masako's short veil, Princess Kikuko (88) replacing it on the spot and defending her in 婦人公論 (22/1/2002).
  *(Channel 7 was the business channel until 3/12/2026; old issues keep `[7. Doanh nghiệp]`, new ones `[7. Hậu trường Hoàng gia Nhật]`.)*

### 9. Hidden & forgotten real Japan, 「…3選」 (`showa`) — CHANNEL 9
**Updated 4/12/2026 (owner: "ok đc")**: channel 9 (**Nhật Bản bị lãng quên**) drops ordinary Shōwa/bubble nostalgia lists (`83–198`
views, which viewers 40+ already remember) and focuses exclusively on **「…3選」 lists of real, documented things in Japan
that were hidden, erased or shockingly different from what people think** (`2026-12-03-maboroshi-minzoku` drew **4,046
views in 1 day**; market Shorts hit `459K–4.05M`).

- **Must — 4 proven `…3選` pillars & source radar**:
  1. **Hidden peoples, vanished classes & unusual historical trades** (`幻の民族3選`, special Edo/Meiji roles…).
  2. **Villages erased from the map & real forbidden places (`禁足地` / `立入禁止区域`)** (`地図から人が消えた場所3選`,
     submerged dam villages, copper-poisoned valleys, sacred no-entry forests/islands…).
  3. **Harsh documented rural/historical customs** (`かつて実在した過酷な風習3選` — prewar/feudal village rites and severe
     traditions; everyday postwar `1955–1989` Shōwa household items, school life, snacks and medicines belong exclusively to
     **channel 6 (`dagashi`)**).
  4. **Real Japanese history erased from textbooks or events that nearly destroyed Japan** (`教科書から消えた日本史3選`,
     `日本が滅亡しかけた出来事3選`…).
  - **Radar channels**: scan breakout `…3選` Shorts on `@不思議な探究者` (`UCvflSID4rcFXiS5CnQCJcDQ`), `サクトシ`
    (`UCbemdIKbFIOIbBfXM2X3Xuw`), `ノア【人類と地球の記録】` (`UCtwM593h51kB0HktuEgNK0A`), `歴史戦記`
    (`UCfkAta8jW51xNJprKljEsvw`), `なるほど地理` (`UCmzj8pO1YtKLmcmaMPf9wbQ`) and `ヒロの都市伝説`
    (`UCiYX_8_T7vdcIQ80ABxrlCA`). **Strict truth filter**: keep **only documented historical places, peoples and customs**
    (drop fabricated internet horror legends like Inunaki/Sugisawa); verify every figure in two sources, treat minorities
    with respect (Ainu, Ryukyu), and put scholarly disputes in a `※` note.

- **Must — the script (`63–64 s` at `1.25`)**:
  1. **Scene 1 = Title `「…3選。」` + a 1.5 s retention teaser for item #3**: read the title aloud at second 0, immediately
     followed by one short sentence teasing why the 3rd item is the most shocking (`「特に3つ目は、かつて東京の9倍もの人口密度
     がありました。」`) so viewers stay to the end.
  2. **Three items (`「1つ目。」`, `「2つ目。」`, `「3つ目。」`)**: each opened by a chapter card (`"value": "1"`, `"headline"` =
     short intriguing label without giving away the final name if withheld) + 2–3 crisp sentences with one striking figure,
     **holding the item's true name to its very last words** (`「…その村の名前は、徳山村。」`). Put the strongest item at #3.
  3. **Ending**: one quiet, resonant closing sentence; no greeting, no call to subscribe.

- **Must — editing & two-step image workflow (`"style": "showa"`)**:
  1. **Step 1 — Search real archival & site photographs first (`find`)**: run `wiki:`, `jps:` and Japanese `web:` searches
     first, because authentic Meiji/Taishō/Shōwa black-and-white photographs and real desolate site photos are what make
     viewers believe the story immediately.
  2. **Step 2 — AI fallback ONLY when a scene has no surviving photograph**: if a specific pre-camera custom or vanished
     detail returns no usable real photo during `pick`, report that exact scene and generate/supply 1–2 subdued archival-look
     AI images (adding `※ 一部の画像はAIで生成したイメージです` to the caption).
  3. **Pacing & settings**: `"style": "showa"` (full-bleed `1080×1920`, stacked yellow/red + white `3選` hook, chapter cards
     with deep `hit` sound, centered `74px` white gothic captions with `"keywords"` in yellow, no `kicker`), **18–24
     pictures per 64 s** (2.5–4 s per picture, matched to each phrase), `"fx": {"motion": true, "text": true, "enhance":
     true}`, `pace`: `1.25 / 0.05 / 0.15`, `"voice": 2.4`, gentle piano (`0.7`).

- **Approved model scripts**:
  - **4/12/2026** (3 real places in Japan where entire populations vanished from the map; 8 scenes, 15 lines, 619 kana,
    63.4 s at 1.25):
    日本に実在した、地図から人が消えた場所3選。特に3つ目は、かつて東京の9倍もの人口密度がありました。1つ目。明治時代、日本一
    の銅山から流れ出た有毒な煙で、周りの山の木が1本残らず枯れ果てた村がありました。田んぼも畑も作れなくなり、400年続いた村は
    1902年にすべて買い上げられて地図から姿を消します。いまも岩肌がむき出しの渓谷に墓石だけが残るその村は、栃木の松木村。2つ
    目。浜名湖の3倍もの水をためる日本最大のダムを造るため、1500人の住民が1000年受け継いだ土地を離れた岐阜の山奥の村です。
    1987年に学校も神社も深い水の底へ沈みましたが、渇水の夏だけ、昔の橋や石垣が湖の底から姿を現します。その村の名前は、徳山
    村。3つ目。長崎の海に浮かぶ小さな岩の島に、かつて5200人もの炭鉱の家族が肩を寄せ合って暮らしていました。日本初の鉄筋ア
    パートや映画館、学校まで並びましたが、1974年の閉山で全員が島を去り、無人島になりました。その島の名前は、端島、通称・軍艦
    島。かつてそこには、確かに人々の温かい暮らしがありました。
  - **3/12/2026** (`stories/2026-12-03-maboroshi-minzoku.json`, #157, 63.2 s — 4,046 views in 1 day).
- Its issues: `python tools/video_issue.py 9 …` (title `[9. Nhật Bản bị lãng quên] …`). The pre-4/12 goods rankings are stopped.

### The stopped kinds (4/12/2026, 8/12/2026, 9/12/2026 and 12/12/2026)
Their rules were taken out of this file (owner, 4/12/2026: "các kênh cũ k hiệu quả thì xoá đi"), and none of them is
made unless the owner brings it back. Their videos stay in `DA-LAM.md` (so that no story is told twice), their stories
in `stories/`, their frames in the engine.
- **Stopped on 12/12/2026**: channel 13's stories told in the first person as a long post, in the `xpost` frame
  (owner: "đổi nội dung cho kênh này ( k dùng ảnh AI nữa )"; channel 13 makes `ikimono` since). One video, #204
  `2026-12-11-sensei-500en`, and the trials `2026-12-09-thu-xpost-41nin`, `2026-12-09-thu-xpost-anh`. Its block:
  `git show c28bf82:CLAUDE.md`.
- **Stopped on 12/12/2026**: channel 14's harsh truths about money and people, 「…残酷な理由3選」, over Shōwa
  caricatures drawn by ChatGPT, in the `fushi` frame (owner, of those pictures: "đây cũng là tranh AI, chuyển sang chủ
  đề nào k cần tranh AI đc k"; channel 14 makes `meiga` since). One video, #202 `2026-12-11-yasashii-binbou`; the
  trial's pictures in `stories/media/fushi-mau/`. Its block: `git show a842780:CLAUDE.md`.
- **Stopped on 9/12/2026**: channel 14's 60-second situations under a clock, in the `countdown` frame (owner: "đẩy lên
  nhánh main thay cho luật cũ, xoá luật cũ đi đừng để chồng chéo"; channel 14 makes `fushi` since). No video of it was
  made, only the trial `2026-12-08-thu-countdown-shuden`. Its block: `git show fa15c68:CLAUDE.md`.
- **Stopped on 8/12/2026**, when the owner gave channels 2–14 new kinds (the first section of this file): the stars'
  families and life turns (was channel 3), the stars' moving moments (4), the Sengoku dialogue drama in the `sengoku`
  frame (5), the Shōwa memories in `dagashi` (6), the palace stories of block 7H as a channel of their own (7; the kind
  goes on under channel 1), the science and archaeology mysteries in `shinen` (8), baseball and athletes (10), everyday
  kindness in `omotenashi` (11), the Reiwa household (13), the life-or-death heroes in `mochi` (14). Their blocks, model
  scripts and lessons: `git show 548dab8:CLAUDE.md`.
- **Stopped on 4/12/2026**: everyday life in Edo (was channel 6), business people and empires (was 7, dropped 3/12),
  Japan's mysteries with AI pictures (was 8), the goods rankings (was 9), crimes (was 13), ghost stories and psychology
  (was 14), and the kinds that were never a channel (hidden rules, places, films, the economy explainer); frames
  `nazo`, `jiken`, `kami`, `goods`, `slide`, `square`. Their rules: `git show 9bc918d:CLAUDE.md`.

## Frame and voice by content (owner, 25/11/2026) — for every channel of this repo
Asked whether one frame for every video makes TikTok see "mass-produced content", the owner decided: "M tự đổi
luân phiên, xem nội dung hợp với khung nào thì làm với khung đó, voice thì có thể tùy biến nam nữ ở voicevox, hợp là
đc". (What was explained to the owner: the frame alone is not the main risk; a slideshow of still pictures with a
machine voice and press photos, barely changed, is what gets flagged as unoriginal; TikTok publishes no exact rule.)
- **The frame fits the story: no channel has a fixed frame** (common rule 21, owner 26/11/2026). It is chosen
  for each video by its pictures and its story; when two frames fit as well, take the one the channel's last
  video did not use, so that a channel does not look mass-produced. The five frames to choose from (owner, 25/11/2026: "M có thể tự làm vài khung nữa, t nghĩ
  khoảng 5 khung đổi liên thiên là ổn"; `"album"` and `"magazine"` made that day): `"story"` (old newspaper: Showa
  and old photographs, a story told in the past), `"full"` (the picture fills the screen: tall, sharp modern photos,
  a person's face), `"band"` (blurred picture behind a wide band: landscape press photos and TV stills, history),
  `"album"` (a family photo album: the picture as a print in a white mat on cream paper, the era written under it —
  love, couple, mother-and-child, a life looked back on), `"magazine"` (a clean white weekly-magazine page: the
  picture across the top, a red rule, a bold black headline — today's news, a statement, a controversy, a press
  conference). `"paper"` and `"history"` stay for their own uses. In `album` and `magazine` no text lies on the
  picture (the quote stands under it, like `band`), and no credits are printed (they are in `credits.txt`). The same story may not suit `full` if its pictures are small or wide: then `band` or
  `story`. Say in the issue which frame and why (one line).
- **One voice for every channel: 青山龍星, held by the machine since 27/11/2026** (owner, 26/11/2026: "quay hết về
  giọng nam cũ của kênh hoàng gia"; 27/11/2026: "Ép tất cả các kênh quay về giọng nhật cũ, k đổi lung tung nữa";
  common rule 21). A new story carries no `"speaker"` key; one that does still comes out in 青山龍星. What came before, so
  that nobody goes back to it: on 25/11/2026 the owner allowed the voice to change with the story ("voice thì có
  thể tùy biến nam nữ ở voicevox, hợp là đc") and chose もち子さん for the imperial-family and star videos from a
  sampler of 13 voices; on 26/11/2026, after two videos in it: "Giọng đ hay, quay về giọng cũ đi". 冥鳴ひまり and
  No.7 読み聞かせ were turned down too ("ko hay"), and the history videos tried 剣崎雌雄 (at speed 1.15: "đọc nhanh
  hơi bị cướp chữ, nghe nhiều chữ dính vào nhau") and 玄野武宏. None of these is used any more.
- **No other voice, not even in a trial** (owner, 27/11/2026: "k đổi lung tung nữa"): the voice step does not read
  `"speaker"` (of the story or of a scene; the stories of the voices tried on 25–26/11/2026 keep the key, which is
  not read: a story file changed is rendered again, so they were not edited), and no voice sampler or mp3 of voices
  is made any more. The render credits the voice as `VOICEVOX:青山龍星` on screen and in `credits.txt` (VOICEVOX
  asks for that credit; keep it in the video description). Another voice needs the owner to lift this rule first.
- The speed and the music of each kind: "The rules of each kind of video" above.

## The picture rules of the edit (owner, 19/11/2026: "hook 5s đầu phải là ảnh đẹp, rồi ảnh k bị mất mặt") — approved one by one
Each rule is a question a look at the picture answers with yes or no. A picture that fails one is not used as it
is: frame it again, pick another, or search again.

**The first picture (the hook, about the first 5 seconds)** — owner, 21/11/2026: "quá dài rồi, chỉ nên để 3 dòng
thôi, ảnh hook đầu không quá 5s"; changed on 25/11/2026, after the three videos of the channel with over 100k views
turned out to have hooks of 44–48 characters on 4 rows: "Cho phép kể hết ý chứ k ép xuống 3 dòng". The hook line
printed big (`"quote": true`) tells the whole idea: **at most 4 rows, so at most 56 characters**; a still longer
first sentence is split in two lines of the story, the first part the quote, the rest a normal line (the words stay
the same, also for a script the owner says to keep unchanged); and **the first picture
stays at most 5 seconds** (with `fx` the engine cuts to the scene's next picture after 5 s, so a first scene read
longer than that needs a second picture). `python -m news.custom` prints a `warning:` for both: settle it.
1. It is the best picture of the whole video: sharp, bright, not blurred, not grainy.
2. It shows the face of the main person clearly, or a place or a thing the Japanese audience recognises at once.
3. It matches the hook line: the right person, the story being told.
4. It is a photograph: not a newspaper page, a document, a collage with text or a picture with a logo.
5. The face is in the upper half of the frame, clear of the hook line printed on the foot of the picture.

**Faces (every scene)**
6. The whole face, forehead to chin, stays inside the frame for as long as the picture is shown, while it zooms or
   pans too.
7. The text on the picture (the headline of the scene, a quote, the captions) does not lie over a face.
8. In a picture of several people, the one being spoken of is the clearest; if not, frame that person or change
   the picture.
9. A scene about one person does not use a picture in which that person's face is very small.

**Every picture**
10. When no picture passes, search again (`web:`, `page:`, the owner's video); if there is still none, tell the
    owner which scene lacks one. A poor picture is never taken just to be done.

The owner turned down two more that were proposed, so they are **not** rules: "a picture is used only once in a
video, and two near-identical pictures are not put side by side", and "the last picture must be a fine one too".
A picture may be used again where it fits — **until 8/12/2026**: the owner's rule (b) of the first section of this
file now forbids a picture or a cut twice in one video.

**What the machine watches** (the preview `python -m news --story … --stills …` prints a `warning:` for each; settle
every one before the render): the first picture under 900 px on one side (under 640 px when `"fx": enhance`
enlarges it), looking soft (its sharpness under 12), or shown whole / marked flat (rules 1 and 4). **The picture
search says how crisp every found picture is** (26/11/2026): `"sharp"` in `index.json` and `s27` on the contact
sheet, about 5 (soft, blurred) to 60 and more (crisp, full of detail), under 12 soft; it counts edges, so a plain
studio portrait scores lower than a crowd: a hint to open the picture in full size, not a verdict. Then a face cut by the frame or leaving it during the move, with the `"focus"` that keeps it when there is one
(rule 6); a face under the headline or the hook line, or in the lower half of the first picture (rules 5 and 7).
The faces are found by `news/faces.py` (YuNet of OpenCV Zoo, the model is `news/face_yunet.onnx`); it needs
`pip install opencv-python-headless numpy`, and without it the preview says `note: faces not checked`: then look
at every face yourself. The machine does not see rules 2, 3, 8 and 9: those are for your eyes, at the review.

## The frames and tools of the new kinds of content (owner, 20–26/11/2026)
What each kind makes and must keep is in "The rules of each kind of video" above; this section describes the
frames, the narrator, the clips and the tools they use.
The owner makes more channels with this engine, in this repo (owner, 20/11/2026: "dựng trong repo này luôn"; the
code went to `main` on 21/11/2026: "cho lên nhánh chính luôn đi"). They differ from the imperial-family and star
videos by their frame and by the name in the seal:
- `"style": "history"`: a dark ink page; the picture (1080×1480, from the top of the frame) melts into the page at
  its foot, the `kicker` stands in a vermilion seal written downwards (keep it to 4–7 characters), the scene's
  `era` in gold at the top right, the headline on the melting foot, ivory captions on the dark page. The video
  comes out of black and goes back into it. The owner approved the look on the first trial (`otani-yoshitsugu`).
- `"style": "full"` (owner, 21/11/2026: "để ảnh full màn hình… không cần khoảng tối… để chữ ở giữa màn hình…
  đến ảnh rồi chữ chạy theo", approved on a 9-second trial; first video `uchida-yuki`): the picture fills the whole
  frame, nothing dark laid over it; the scene's `era` (else the `kicker`) in a red tag at the top left; the headline
  and a quote in white with a dark outline in the middle of the frame, a little under its centre, coming in row by
  row after the picture; the captions in pale gold under them, appearing only as the voice reads them. A quote that
  opens a scene stays there as the scene's headline while its next lines are spoken (a list video: the quote
  `"1. …"` opens each scene). Pick tall pictures at least about 1200 px high (a wide or small one is enlarged a
  lot and looks soft); every face stays above three fifths of the frame (the preview warns). No credits are printed
  on the picture (owner, 24/11/2026, of the small lines at the foot: "m ghi những cái gì ở góc cuối màn hình vậy"):
  the source, the voice (VOICEVOX:青山龍星), the music and the pictures are all in `credits.txt`, which the owner
  pastes in the video's description; say so when giving the links.
- `"style": "slide"` (owner, 27/11/2026, from a short he showed, "hợp làm kiểu video có số liệu nhiều"; trial
  `2026-11-27-nagashino`, issue #98, then "chốt 3 khung cho 3 loại nội dung"): the scene's picture blurred and dark
  behind; a light card (y 620–1510) with the `kicker` and a red rule at its head, the `era` on the right; on the right
  of the card the picture in a dark window with three dots (594×400); on the left the headline (first row black,
  the next red) and the scene's `"points"` — a list of 1–3 short strings (16 characters at most), numbered boxes
  01/02/03 that come in one after the other through the scene (`"points": ["織田・徳川 38,000", "武田 15,000"]`);
  the captions on a black pill at the foot of the card; above the card the `masthead` big in yellow (the hook in its
  place while it is read, smaller); a line of words running under the card. The foot of the screen stays empty for
  TikTok's own buttons and text. No text lies on the picture.
- `"style": "kami"` and `"style": "nazo"` (30/11/2026; their kinds stopped on 4/12/2026): the frames of the goods
  rankings and of Japan's mysteries, drawn after the shorts the owner sent; `tools/encode_test.py` encodes both.
- `"style": "bbs"`, `"2ch"` and `"countdown"` (8/12/2026; the first section of this file says what a story of each
  carries): the two board frames are drawn by `news/talk.py` (the page, the posts as cards, the board moving up for the
  newest post, the narrator's rows under it; `news/render.py` calls it where it draws the captions of the other frames),
  and `countdown` (its kind stopped on 9/12/2026) is the `sengoku` frame with a clock (`draw_clock`, `clock_plan` in
  `news/render.py`). `tools/encode_test.py` encodes all three. `"style": "xpost"` (9/12/2026, channel 13 until 12/12/2026) is drawn by `news/xpost.py`,
  which answers the same calls as `news/talk.py` (`board_frame()` in `news/render.py` picks the module); encoded too.
- `"style": "kiroku"` (9/12/2026, channel 6; "What the script side pushes" says what a story carries): the `nazo`
  frame underneath (`layout` "nazo", flag `kiroku`); `kiroku_layout`, `kiroku_title`, `kiroku_card`, `kiroku_grade`,
  `draw_kiroku_caption`, `draw_kiroku_quote` in `news/render.py`; a picture's `"note"` (`Photo.note`) is drawn by
  `Scene.render`, the card of a scene with a value too (`Scene.card`). `tools/encode_test.py` encodes it. Since the
  trial of 11/12/2026: the title card is two "title" parts that `Scene.render` takes off after `Scene.title_amount`
  says so; `Scene.lengths` starts a picture with the line its pick names (`Photo.line`, `Scene.line_moment`); the
  summary's rows are `kiroku_point_card` (their pictures: `kiroku_point_photos`) over `kiroku_backdrop`;
  `tools/kiroku_zu.py` draws the maps and figures, `tools/kiroku_high.py` sets a wide picture high in the frame.
  Since 12/12/2026 `"fx": {"window": true}` (kiroku only, with `"gentle"`): `Scene.framed` shoots each picture square
  and sets it in the window (`kiroku_window_plate`, the ground its own blurred copy; blended out of the full frame as
  the title card goes), `kiroku_top_title` draws the video's title at the top (the first scene's headline, set by
  `use_kiroku_top` in `scenes_for()` and `stills()`); the summary keeps `kiroku_backdrop`; `KIROKU_WINDOW*` hold the
  window and the heights of the label, the note and the captions. A story without `window` renders as before.
- `"style": "uchu"` (9/12/2026, channel 4; "What the script side pushes" says what a story carries): the `nazo` frame
  underneath (`layout` "nazo", flag `uchu`), no colour grade; `starfield`, `uchu_whole` (a whole picture over the sky,
  the lighter of the two, its edges feathered), `uchu_tag`, `uchu_label`, `uchu_layout` in `news/render.py`; a
  picture's `"note"` is drawn big at the top by `Scene.render`. `tools/space_pair.py` composes two planets on the same
  sky (cut out as discs), `tools/uchu_anim/` (Remotion) draws its animations (`README.md` there: `clips.py` gives
  every clip its length from the voice and renders it, `prep_earth.py` and `src/earth.ts` draw the Earth from the
  maps kept in the folder). `tools/encode_test.py` encodes it.
- `"style": "ikimono"` (12/12/2026, channel 13; its block in the first section says what a story carries): the `uchu`
  frame underneath (`layout` "nazo", flags `uchu` and `ikimono`): the tag, the big label of a picture's note, the
  captions and the hook of `uchu`, in green and yellow (`uchu_mark`), placed by `IKIMONO_*` in `news/render.py`;
  `Scene.framed` shoots every picture at 1080×720 (`IKIMONO_SHOT`) and `ikimono_plate` sets it in the rounded window
  over its blurred copy; `ikimono_page` is the page of a scene without a picture. `tools/ikimono_thuoc.py` draws the
  ruler. `tools/encode_test.py` encodes it.
- `"style": "fushi"` (9/12/2026, channel 14 until 12/12/2026; what a story carried: `git show a842780:CLAUDE.md`): the `nazo` frame
  underneath (`layout` "nazo", flag `fushi`), its own typeface (`fushi_face`, used by `font()` whatever the story's
  `fx`); `fushi_layout` and `fushi_cover` (the white page of the first scene, its picture in the band from
  `FUSHI_COVER_TOP`), `fushi_card`, `fushi_leak` and `draw_fushi_card` (a scene with a value: `Scene.fushi_card`),
  `draw_fushi_caption` in `news/render.py`; `encode` and `stills` draw no quote and no caption under the cover, and a
  value scene has the hit on the sound. `tools/encode_test.py` encodes it. Its kind stopped on 12/12/2026.
- `"style": "meiga"` (12/12/2026, channel 14; its block in the first section says what a story carries): the `uchu`
  frame underneath (`layout` "nazo", flags `uchu` and `meiga`): the tag, the captions and the hook of `uchu` in
  crimson and gold (`uchu_mark`), placed by `MEIGA_*` in `news/render.py`; `meiga_shade` darkens the top and the foot
  of a picture a little for the words, `meiga_label` is the big label of a note (a second part after 「｜」),
  `meiga_whole` a picture shown whole across the width on black, `meiga_wall` the page of a scene without a picture.
  Its pictures are clips of `tools/meiga_zoom.py` (the camera over the painting) and `tools/meiga_card.py` (the
  painter's card). `tools/encode_test.py` encodes it.
- `"style": "jidai"` — **the frame of every history video since 30/11/2026** (block 3, "Must — the frame and the
  pictures"; trial `2026-11-30-thu-jidai-takamatsu`, issue #112, owner: "ổn"): the title bar, the picture across the
  whole width, the headline and the hook on its darkened foot, big captions on the black under it. `tools/encode_test.py`
  encodes it with the other frames.
- `"style": "band"` — **the frame the history videos started from on 24/11/2026** (until 30/11/2026) (where to start, not a must,
  since 26/11/2026: common rule 21; owner, showing a short he liked:
  "lịch sử dựng dạng này đẹp hơn, vì mình toàn tìm đc ảnh ngang"; approved on a 30-second trial: "Dựng đi"): the
  scene's own picture, blurred and dark, fills the frame; at the top the `kicker` small between two gold rules and
  the story's `"masthead"` (a big title of at most 9 characters, e.g. `本能寺の変`) with a small red diamond under it;
  the scene's `era` in gold on the right above the picture; the picture in a wide band across the middle (1080×780,
  between two thin gold lines) — landscape pictures and drama stills fit it whole, a portrait or a scroll is shown
  `"fit": "contain"`; the headline in white and the pale gold captions under the band; the hook quote big and white
  under the band. No text lies on the picture, so a face is never under text; the rule left is that the face stays
  inside the band during the move. First video: `nobunaga-honnoji` (version 3).
- **The narrator ("host")** (owner, 26/11/2026, from a short he liked: "kiểu có 1 con nhân vật ở dưới, còn hình chạy
  ở trên"; trial approved: "Ổn"): a story in the `band` frame may carry `"host": {"name": "samurai", "poses": [one
  per scene]}`. The picture band moves up and becomes 16:9 (1080×608 from y 410), the headline and captions sit under
  it, and the narrator stands at the foot (640 px high, waist up): the scene's gesture for its first 2.2 s, then the
  calm pose with the mouth opening and closing while the voice speaks, a light sway. Poses: `neutral`, `talk` (the
  same with the mouth open), `point`, `cross`, `present`, `surprised`. The character was drawn by ChatGPT for the
  owner (an adult samurai in red and black armour, crescent helmet); `tools/host_cut.py` cut the six poses out of
  the green sheets into `stories/media/host/samurai/`. A new narrator: draw the same six poses on pure green, waist
  up, then `python tools/host_cut.py <name> <sheet>:<pose>,… …`. First video: `2026-11-26-hideyoshi`.
- **Every picture moves** (owner, 24/11/2026: "nhớ phải luôn cho ảnh chuyển động"): no `hold`; a tall picture in the
  band gets `push-in` with its `focus` on the face (a `rise` starts at its foot, with the face out of the band).
  Vary the cuts between scenes (`slide`, `zoom`, `flash`, `dip`, `hard`; owner: "có thể thêm hiệu ứng chuyển cảnh").
- **Clips** (owner: "có thể dùng video (đoạn ngắn)"): a search `video:<words>` finds videos on Wikimedia Commons
  with a free licence (or `video:<address of one video file>`), keeps up to 3 of them as `<k>-<n>.mp4` (30 s at
  most, no sound) and lays six moments of each on `sheet_<k>.jpg` with their time. A picture entry picks one like
  a picture, with `"start"` (seconds into the kept clip) and `"seconds"` (how long, 6 by default):
  `{"pick": "34-1", "start": 0.5, "seconds": 4, "tone": "sepia"}`. The clip plays at its own speed (slowed when
  shorter than its place) and closes in a little; `focus` says which part of it fills the frame. Commons has few
  clips that fit a story (tried on five stories: one or two each); the owner's own videos are the better source.
- `"cut": "flash"`: a burst of pale light on the cut (a blow, a betrayal, the turn of the story).
- `"voice": 2.4` (owner, 21/11/2026: "tăng voice to thêm 70%" → 1.7; 24/11/2026: "tăng voice to hơn 40%" → 2.4):
  how loud the finished sound is, 1 = the usual -16 LUFS (1.7 ≈ -12 LUFS, 2.4 ≈ -9 LUFS with a quicker limiter).
  The music does not come up with it. **Every new video of every kind carries `"voice": 2.4`** (owner, 26/11/2026: "có, tăng tiếng của
  mọi video"; until then the imperial-family and star videos were at 1).
- **Music**: the gentle piano or the owner's flute, by the kind ("The rules of each kind of video").
- **Nothing is built before the owner approves the script** (owner, 21/11/2026, angry that the picture search
  of `shingen-furinkazan` was started right after a rewrite was shown: "đã chốt kịch bản đâu mà dựng"). When the
  script is rewritten or its length changed, show it in the chat and wait for a clear yes (「ok」「dựng đi」「chốt」);
  no issue, no story file, no push and no search before that. An instruction about the script ("cuốn hơn",
  "61s thôi") is a request for a new draft, not a go-ahead.
- **The picture library** (owner, 22/11/2026: "Các lần tìm t thấy đc rất nhiều ảnh luôn, tại sao k lưu những ảnh
  đẹp nhất lại, lần sau chỉ cần quét trong kho là có sẵn"): every picture that passed the review of a video is kept
  in `stories/media/library/<subject>/` (one folder for a person, a couple, a family, a place or an event:
  `masako`, `naruhito`, `naruhito-masako`, `imperial-family`, `aiko`, `kumamoto-2026` …), with `<name>.credit.txt`
  and a line in the folder's `README.md` saying in Vietnamese what it shows; `stories/media/library/README.md`
  lists the subjects. **Before writing the searches of a new video**, run `python tools/library.py list` and
  `python tools/library.py sheet <subject>` for the people, places and events of the story, look at the sheets, and
  add a search `file:stories/media/library/<subject>/<name>.jpg` for every picture that fits (it is credited to its
  first source); search the web only for what the library lacks or to find better. **After the review passes**,
  keep the picks: `python tools/library.py add <find folder> <pick>=<subject>/<name>#<what it shows> …` (the same
  picture is never kept twice; names in lower-case ASCII, a year first when it carries the moment), and push them
  with the story.
- **The `renders` branch is heavy** (26/11/2026): its first `git fetch --depth 1` in a fresh session downloads about
  10 GB and takes about 10 minutes; start it in the background as soon as a story is pushed, and never run two
  fetches at once (the second fails on `shallow.lock`). A find stage with 22 `web:` searches took 13 minutes.
- **Hearing a video without captions** (26/11/2026): the cloud session can take down speech after all.
  `pip install sherpa-onnx numpy`, then `python tools/listen.py <video> [ja|vi|en] [window] [step]` (Whisper
  large-v3-turbo, fetched from a GitHub release, 560 MB; Hugging Face is refused by the network, GitHub is not).
  Over loud music a window can come back as a made-up line: run it twice (windows 20/15 and 13/9) and join.
- Before a render, check every pick against the title and page of its source in `index.json`, not only by eye: on
  the first videos a portrait found by `wiki:` was another man of the same battle, a print was another scene, and a
  web portrait came from the page of the shogun before (`tools/review_picks.py` prints the source beside each).

The owner is Vietnamese and not technical: answer in short, simple Vietnamese, no jargon. They write "tao" (I) and
"mày" (you); answer the same way, "tao" for yourself and "mày" for them. Their standing decisions
are in `maihaianh2911-bit/japan-video-factory` → `docs/HANDOVER.md` (AI pictures allowed since 29/11/2026, common rule 14; Claude looks at every
picture, quality is not traded for usage; a script the owner sends was translated faithfully and never cut or
rewritten until 19/11/2026: it may now be improved, common rule 7).

This repo makes vertical Japanese news shorts (1080×1920): news frame, VOICEVOX voice 青山龍星, captions timed to
the voice. The daily schedule is off (owner, 12/11/2026). Since 13/11/2026 it works like the owner's other channels:
one issue = one video (since 30/11/2026 opened by you in a chat with `tools/video_issue.py`, its title the exact
channel name: "The 14 channels after 30/11/2026"; `[Tin Nhật] …` before). The machine
steps run in `.github/workflows/news-video.yml` (results on the `renders` branch); Claude's steps at each label are
in `AGENT_JNEWS.md`. Unattended, the owner's Claude task "japan-video-factory" does them when GitHub calls it
(it also checks `jnews-*` issues, see `maihaianh2911-bit/japan-video-factory` → `AGENT_NIGHTLY.md`), or this
repo's own task when each repo has its own Claude seat (its prompt: "Làm theo AGENT_JNEWS.md của repo
maihaianh2911-bit/japan-news-video-factory."); either needs the secrets `CLAUDE_TASK_URL` and `CLAUDE_TASK_TOKEN` in this repo. There is no hourly run: a missed call waits for the
button "Gọi Claude ngay" (`wake.yml`) or a chat.

## When you were started by GitHub (a Claude task, nobody in the chat)
The prompt may be as short as "Làm việc đang chờ trong repo này" ("do the work waiting in this repo"), and GitHub
adds a line such as "Phiếu tin Nhật số 2: ảnh đã tìm xong, chờ chọn ảnh". Then: follow `AGENT_JNEWS.md` from §0 (its first check lists the `jnews-*` issues waiting for you). Nobody answers questions, so do not ask; comments go on the issues
(🤖, Vietnamese).

## When the owner pastes a script in a chat
1. Open the issue with `python tools/video_issue.py <channel number> "<Japanese title>" "<the idea in Vietnamese>"
   [--note "<the script as pasted, the owner's wishes>"]` (since 30/11/2026: the title starts with the exact channel
   name, "The 14 channels after 30/11/2026"; before, `[Tin Nhật] …` from the issue form).
2. The tool puts `jnews-busy` on it (keep it while you work), then do the steps of `AGENT_JNEWS.md` for that issue right away. Keep
   `jnews-busy` on while you work and wait in the chat: for an issue with a fresh `jnews-busy` (added less than
   2 hours ago) the workflow does not call the Claude task after a machine step and does not write "chưa gọi được
   Claude" on the issue. On a longer chat remove and add it again; remove it after the closing comment. While a
   machine step runs, say so in one line and wait; if the owner does not want to wait, stop right after one of
   your pushes (once the workflow has moved the step label, see "Claim" in `AGENT_JNEWS.md` §0) and remove
   `jnews-busy`: the Claude task continues from the labels when GitHub calls it after that step.
3. Give the owner the links to the video, the subtitles and `credits.txt`.

## When the owner sends an original video (every morning since 14/11/2026)
A scheduled task reminds the owner at about 8:00 (Vietnam time) to send the day's source video (someone else's
short). Its words are the content; our video retells it in our own words and frame (owner, 16/11/2026: "chỉnh
sửa nhẹ kịch bản, giữ khung nội dung nhưng làm cho hay hơn, cuốn hơn, có thể thêm bớt; đọc nhanh như video gốc;
kèm caption cho mỗi video"):
1. Read every caption burnt into the video: `ffmpeg -i <video> -vf "fps=1,crop=1080:500:0:700,scale=540:-1,
   drawtext=text='%{pts\:hms}':x=5:y=5:fontcolor=yellow:fontsize=24,tile=3x10" cap%02d.jpg` (move the crop to
   where the captions are) and look at the sheets. The narration starts at 0 s, so an opening title is spoken
   too.
2. Rewrite it in Japanese, lightly: the same story and facts in the same order of scenes, but our own sentences,
   more gripping. Open with one hook line printed big (`"quote": true`, e.g. 「夫の葬儀にさえ、参列を許されなかった
   妃がいる。」), keep the rhythm tight, end with a line that stays. You may cut repetition and add a few true,
   well-known details on the same subject (dates, ages, what became of a person); never make up an event or a
   quote of a real person and tell it as a fact (the telling may be dramatised, and a rumour is told plainly, its ※ note in the
   caption: common rules 9 and 10). Keep the quotes of the people as they are. Read it fast like the source:
   the pace of the kind (the table of "The rules of each kind of video": 1.25, 0.05, 0.15); estimate the length with `tools/readings.py` (common rule 23), not at about 6.5 kana-reading
   characters a second at speed 1.0 plus the pauses (common rules 2 and 3: 61–65 s). Tell the owner in the chat what you
   added. Example: `stories/2026-11-16-nobuko.json` and the four other stories of 16/11.
   How to write it (owner, 17/11/2026, after finding the scripts of that morning dull):
   - **The first line is the hook of common rules 12 and 12b** (one complete sentence a stranger understands:
     who, what happened, the one thing worth remembering; no length to aim at), so that the viewer
     remembers it and stays: 「離婚を申し出た雅子さまに、皇太子さまが返した答えは、『僕は、皇太子である前に、君の夫だ』。
     この話は、二人の愛の証として、長く語り継がれてきました。」, 「愛子さまは、母である皇后雅子さまと同じように、とても
     優しい方です。それがよく伝わるのが、…ある午餐会での出来事です。」 Then tell the story. The ending is free (owner,
     19/11/2026: "Tự do, miễn hay"; before: back to the opening, never a question): the line that ends this story
     best, by a new fact or turn, never by saying the opening again.
   - **A story, never an encyclopedia** (owner, 20/11/2026: "đừng viết như wikipedia… kịch bản mà không cuốn thì
     đừng viết còn hơn"). Tell it like a storyteller: a person, a moment, what they felt, what happened next, the
     turn. Every sentence pulls the viewer to the next one (tension, a question left open, a surprise). A date or a
     place only where it carries the drama (an age, a birthday, "25 years later"), a few in a whole script, never
     one per sentence; no report wording (「…でのことです」「医師の診断は…」「…と発表しました」「…と語られました」 as a
     list of events). Before showing a script, read it as a viewer scrolling past: if a sentence sounds like an
     encyclopedia entry, rewrite it; if the story itself is not gripping, say so and propose another story
     instead of sending a dull script.
   - **Every sentence says something new** (owner, 19/11/2026: "mỗi câu đều phải có ý nghĩa, không lặp đi lặp lại").
     No sentence repeats an idea already said: the body does not tell the hook again, the end does not sum up the
     hook, no filler such as 「だからこそ…わかったのでしょう」 or a line that only restates feelings. Before showing a
     script, read it sentence by sentence and cut or replace every sentence that adds no new fact or turn; if the
     script then falls under 61 s, add new true facts of the same story, never repetition.
   - **One flowing narration**: sentences linked by connectives (けれど, そんなある深夜, その言葉が本物だったことを…),
     the warm narrator's です/ます, no chopped fragments such as 「1993年。ハーバード、東大。」 or 「1993年6月、二人は結婚。」.
     **Show the owner a script the same way: one continuous text** (the Japanese in one piece, then its Vietnamese
     meaning in one piece), never cut into numbered scenes or bullet points (owner, 18/11/2026: "Kịch bản phải
     liền mạch, nói bao nhiêu lần rồi, đừng bao giờ chia đoạn ra như thế"). The scenes exist only for the pictures.
   - A story the sources do not confirm is told plainly, without hedging words; what is unconfirmed is said in
     the ※ note of the caption (common rule 10; until 24/11/2026 it was framed once in the narration).
   - Under 61 seconds: add scenes and feelings of the same story, never encyclopedic padding (number of trees,
     treaty years). Do not end every video with 「あなたはどう感じますか？」.
   - A source video too thin for a story (a few captions, no events): tell the owner before making it.
   - Owner, 17/11/2026: the love story (`masako-rikon`: a request for divorce, his answer, the proof, the two
     side by side in 2019) was the only video with views. When a source story has a love, couple or
     mother-and-child side, lead with it in the first line and build the story on it (true facts only). This is
     the rule of the imperial-family and star chats, not a common one (owner, 26/11/2026).
   - **The owner's model script** (24/11/2026, "học tập cách viết này", for the scripts Claude writes on its own
     as for the rest; it was about Takeuchi Yuko's widower): (1) the hook gives the time since the event, the
     person and the striking fact ("6 years since Takeuchi Yuko died, her husband Nakabayashi Taiki has not
     remarried"); (2) a teaser of something still going on that moves people ("what he keeps doing, as if keeping
     a promise to his wife, brings people to tears"); (3) the name again and the event in one plain line; (4) the
     decision or turn; (5) what people said on SNS, quoted in 「」 — only comments a press article reports, never
     made up; (6) a line that raises the stakes ("and his life after that refusal touched people even more"), then
     the payoff details. Short plain sentences, news-like but warm, about 65 seconds (owner, 24/11/2026: "video
     sau cũng chỉ làm 65s thôi"; `"pace": {"speed": 1.25, "line_pause": 0.05, "scene_pause": 0.15}`).
   Examples: `stories/2026-11-17-masako-rikon.json`, `stories/2026-11-17-aiko-kenya.json`.
3. Then as "When the owner pastes a script" above (the issue body holds the source words, the notes say they were
   rewritten), with the frame that fits the story and the voice 青山龍星 ("Frame and voice by content", 25/11/2026; `"story"` was used for every source video from 15/11 to 24/11) and a fitting `kicker` (e.g. `皇室の物語`
   for a story about the imperial family), a `wiki:` search for every person and place of the story, then `web:`
   searches (2–3 per scene, Japanese words; with a wish ` => …` where it helps), 2 pictures for a scene over
   6 seconds of words (1 is enough under that, common rule 17).
   **The pictures and the footage of a video the owner sends may be used, its voice and music too** (owner, 16/11/2026: "lấy cái nào
   đẹp"; 19/11/2026, for every repo: "nếu repo nào đc dựng bằng cách remix video hoặc tao có gửi video, có thể
   sử dụng hình ảnh/video trong video tao gửi"). The owner's video is a picture source like the searches:
   `python tools/video_frames.py <video> <story>` lays out one frame of every shot on a numbered sheet (look at
   it), `… --keep 3,7 [--crop x,y,w,h]` saves the chosen ones as `stories/media/<story>/v-<m>m<ss>s.jpg` and
   prints the `file:` searches to append (credited 元動画). Pick clean moments: a frame with the source's caption,
   logo or watermark over the picture is cropped clean (`--crop` also cuts an inset picture out of its blurred
   background) or left. Prefer a web copy of the same picture when it is larger. **Moving clips** (owner, 18/11/2026: "dùng nhiều đoạn video
   có công chúa trông rất đẹp"; the trial `2026-11-18-aiko-singapore` was delivered and the owner asked for more and
   shorter clips, "nên sử dụng nhiều đoạn video ngắn hơn"): a short clip of the source video (inside one shot, the
   burnt-in captions cropped away, no sound) is kept as `stories/media/<story>/<name>.mp4` and asked for the same
   way, `file:stories/media/<story>/<name>.mp4`; the find stage copies it as `<k>-1.mp4` beside a still of its middle
   (`<k>-1.jpg`, for the sheet and the review). Picked like a picture (`{"pick": "<k>-1", "focus": […], "move":
   "hold"}`, optional `"start": <seconds into the clip>`, so one shot can give several moments), it plays in the
   picture box and the move runs over it; never the depth effect, and never `"fit": "contain"` (a small band on a
   dark page: the owner called it a broken picture). A clip shorter than its time on screen holds its last frame (the
   render warns): cut clips a little longer than needed (`news/clips.py`). 2–3 seconds a piece, up to 4 pieces a
   scene; check every piece in the rendered video (a still of the middle hides a first second of someone's back).
   Keep each clip small (`-crf 20`, at most 1080 px high): they live in the repository. Footage of the TV channels is
   easily recognised by YouTube/TikTok: the owner knows (18/11/2026).
   Owner, 20/11/2026 (`2026-11-20-aiko-heiwa`): "viết kịch bản trc, chốt kịch bản mới làm video" (show the script,
   wait for the owner's yes, then make the video) and "chỉ dùng đoạn video nhỏ cắt từ video tao gửi nhé, k cần tìm
   ảnh ngoài" (that video: only clips of the source, no searches). The source's voice and music are
   allowed since 19/11/2026 as well (rule change 5: the risk was told, and the engine cannot do it yet).
   Names the voice may misread get a `say` in kana.
4. Write the posting caption (every video has one, owner 16/11/2026), see "Posting caption" below. Push it with
   the story.
5. Send the owner only the finished video file in the chat, and the links (owner, 26/11/2026: "chỉ gửi cái video
   lên thôi, mấy cái khác t lấy trong github": the caption, subtitles and `credits.txt` are taken from GitHub, not
   sent as files). Send only the finished videos: no previews, stills or progress pictures (owner,
   18/11/2026: "gửi video cuối cùng đã xong thôi, không cần gửi nhiều").

The workflow only runs for files on `main`: story files and their picks are pushed to `main` (the owner asked
for this way of working on 12/11/2026). If the session may only push to its own branch, say so in one line and
ask the owner to allow `main`.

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
