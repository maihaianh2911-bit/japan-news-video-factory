# KÊNH 6 — Hoài Niệm Đời Sống Shōwa & Thời Bong Bóng `1955–1995` (`style: "showa_cinema"` v4.0)

> [!IMPORTANT]
> **ĐẠI TU TỐI GIẢN v4.0 (`27/12/2026` — Căn Tâm `cx = 540`, Tắt Tiêu Đề Đè Trán Sau Cảnh 1, Bỏ Hộp Kính & Nhịp Hoài Niệm `1.14x`)**:
> 1. **Gỡ bỏ tiêu đề đè lên trán nhân vật suốt 70 giây:** Biển tiêu đề `masthead` + niên đại căn đúng trục giữa **`cx = 540`** chỉ hiện trên `cover.jpg` và **Cảnh 1 (`0..~4,2s`)**, từ Cảnh 2 tắt sạch `100%` để giữ trọn khuôn mặt và không gian ấm áp Kodachrome `1955–1995`.
> 2. **Bỏ hộp kính mờ lệch trái `cx = 486` & sửa lỗi cắt rách chữ (`好きな子の` / `自分の`):** Phụ đề `ShipporiMinchoB1-ExtraBold` (`56–60px`, viền nâu đen `8.6px`, xóa `。、`) nổi tự do đúng tâm **`cx = 540`** (`x < 908`), tách trọn vế câu qua `_kagaku_v4_punch_chunks`.
> 3. **Nhịp giọng hoài niệm sâu lắng + BGM `Presence Mix`:** Hạ tốc độ gấp `1.22x / 0.05s` xuống **`speed: 1.14, line_pause: 0.24, scene_pause: 0.40`**, nhạc nền `bach-prelude-c-warm.mp3` / `owner-flute-1-long.mp3` rõ ấm ở **`-30.6 LUFS`**, và chặn ảnh đen trắng thời Minh Trị / tiền chiến.

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok mẫu | Link trực tiếp | Kỷ lục View / Tương tác | Điểm cốt lõi học & đối chiếu |
| --- | --- | --- | --- |
| **`@heisei_revengers`** | https://www.tiktok.com/@heisei_revengers | `534,3K` (`昭和の良かったこと`) · `479,2K` (`昭和のお葬式5選`) · `415,2K` (`喫煙OK`) · `305,8K` (`修学旅行7選`) | Cấu trúc `5選〜7選` ký ức giác quan dồn dập `10–12s/mục` kèm giá tiền/niên đại thật (`20円`, `半ドン`), khép bằng câu hỏi mở kích bình luận thế hệ `45–75+`. |
| **`@unknown_world5`** | https://www.tiktok.com/@unknown_world5 | `146K` likes (`今ではありえない昭和の常識`) | Đối lập cú sốc thế hệ giữa điều bình thường thời Shōwa vs thời Reiwa hiện nay. |
| **`@nandemo_zatsugaku`** | https://www.tiktok.com/@nandemo_zatsugaku | Top tìm kiếm `昭和レトロ 懐かしい` | Đồ vật gia đình, cửa hàng bánh kẹo `駄菓子屋`, đồ chơi và phố xá Shōwa ấm màu phim nhựa. |

---

## 1. Nhận Diện Kênh & Thông Số Phát Sóng (`>= 1 Phút` Creator Rewards)

| Hạng mục | Chuẩn khóa cứng `showa_cinema` v3.0 | Cơ sở thực chiến TikTok Nhật |
| --- | --- | --- |
| **Tài khoản & Tên đề xuất** | `@anohi_showa12` · **あの日見た昭和の記憶【1分レトロ】** | Bám thẳng từ khóa kích thích bình luận thế hệ `40–75+` mạnh nhất: `昭和レトロ`, `懐かしい`, `今じゃ考えられない`. |
| **Con dấu (`kicker`)** | `昭和レトロ` · `昭和の常識` · `昭和の学校` · `バブル時代` | Khóa bắt buộc trong `tools/video_issue.py` & `news/custom.py` từ `2026-12-28` (ngừng vĩnh viễn khung chiến tranh `kiroku` cũ). |
| **Tiêu đề đỉnh (`masthead`)** | `1–2` dòng gọn (`1–28` chữ không tính `\n`), kèm nhãn niên đại `scenes[*].era` (`<= 14` chữ) | Cả con dấu, nhãn `era` lẫn `masthead` đều thu gọn vào `x = 46..888 < 920` (không còn tràn sang `x = 1036` như bản cũ). |
| **Giọng đọc & Nhạc nền** | `VOICEVOX:青山龍星` · `speed: 1.13–1.16` (`line_pause: 0.24`, `scene_pause: 0.40`, `"voice": 2.4`) + BGM `bach-prelude-c-warm.mp3` hoặc `owner-flute-1-long.mp3` (`Presence Mix` `-30.6 LUFS`) | Cấm tua gấp `1.22x / 0.05s`, cấm nhạc vịt hài `fluffing-a-duck` và nhạc đám tang `satie-gymnopedie`. |
| **Hashtags chuẩn** | `#昭和 #昭和レトロ #懐かしい #昭和あるある #雑学` *(hoặc `#バブル時代`)* | Cấm `#shorts` và cấm biến tên con dấu thành hashtag. |

---

## 2. Bốn (4) Trụ Cột Đề Tài Bất Hủ `1955–1995` (`600+` Bài, `0%` Đụng WW2 Kênh 1)

1. **Trụ 1 (`35%` — Con dấu `昭和の常識`) — "Những Điều Thời Shōwa Là Bình Thường Nhưng Thời Reiwa Không Thể Tin Nổi":**
   - Ngày thứ Bảy làm nửa buổi `半ドン`, hút thuốc lá ngay trên tàu điện/máy bay/phòng chờ bệnh viện, bấm vé tàu thủ công liên thanh ở cửa ga `改札鋏`, bảng phấn nhắn tin `伝言板` ở nhà ga trước thời điện thoại di động...
2. **Trụ 2 (`25%` — Con dấu `昭和レトロ`) — Đồ Vật Gia Đình, Cửa Hàng Bánh Kẹo `駄菓子屋` & Phố Xá Đã Biến Mất:**
   - Công viên giải trí trên sân thượng trung tâm thương mại `デパート屋上遊園地`, máy gachapon `20円`, heo đất đốt nhang muỗi `蚊取り豚`, nồi cơm/phích nước hoa hồng `花柄魔法瓶`, máy giặt 2 lồng vắt tay...
3. **Trụ 3 (`20%` — Con dấu `昭和の学校`) — Trường Học, Bữa Trưa `給食` & Kỳ Nghỉ Hè Thời Shōwa:**
   - Sữa hộp giấy tam giác `三角牛乳` & bánh mì `揚げパン`/`鯨の竜田揚げ`, vòi rửa mắt ngược & vòi xịt khử trùng bể bơi trường học, thẻ đóng dấu tập thể dục buổi sáng `ラジオ体操`, ném gối & mua cờ tam giác `ペナント` khi đi `修学旅行`...
4. **Trụ 4 (`20%` — Con dấu `バブル時代`) — Những Huyền Thoại Điên Rồ Thời Kinh Tế Bong Bóng (`1986–1991`):**
   - Vẫy tờ `1万円札` bắt taxi lúc nửa đêm ở Ginza, công ty bao trọn chuyến du lịch Hawaii & khóa sinh viên mới tuyển trong khách sạn hạng sang `内定拘束`, thưởng Tết dày đến mức túi áo vest dựng đứng...

---

## 3. Năm (5) Luật Sắt Kịch Bản Theo Nguyên Văn `@heisei_revengers` `534.3K` (`showa_cinema_problems` v3.0 — Khóa Tự Động)

1. **Luật #1 — `0.0s` Hook Chạm Trúng Nút Ký Ức Hoặc Cú Sốc Thế Hệ (`SHOWA_HOOK_TRIGGERS`):** Câu mở đầu + `masthead` bắt buộc bật ngay tín hiệu hoài niệm (`もう一度味わいたい！`, `今じゃ考えられない！`, `今ではありえない`, `昭和の〜`, `覚えていますか？`).
2. **Luật #2 — Nhịp `5選〜7選` Ký Ức Giác Quan Dồn Dập `~10–12s/mục` (`>= 6` Cảnh / `>= 15` Câu `<= 46 Chữ`):** Đúng cấu trúc giữ chân `>= 1 phút` (`01:05–01:33`) của `@heisei_revengers` (`534.3K`, `479.2K`, `305.8K`): cứ mỗi `10–12 giây` chuyển sang 1 mảnh ký ức giác quan mới (tiếng chuông tiết 4, mùi mì xào sốt, tiếng quạt điện & nhang muỗi, hộp phấn bảng).
3. **Luật #3 — Bắt Buộc `>= 2` Mốc Giá Tiền / Niên Đại / Con Số Thật (`SHOWA_ANCHOR_RE`):** Phải gài tối thiểu `2` con số Shōwa cụ thể (`1回20円`, `100円玉`, `利子8%`, `4時間目`, `昭和50年代`) để engine tự động tô **Vàng Hổ Phách `#ffd966`** trên thẻ phụ đề.
4. **Luật #4 — Cấm Chèn Từ Nguyên SGK & Số Liệu Thống Kê Khô Khan (`SHOWA_DRY_ETYMOLOGY`) + Tường Lửa `0%` WW2:** Bị chặn tự động nếu chèn `語源は…`, `語源をたどると`, `統計によると`, `調査データによると` làm tụt cảm xúc hoài niệm, hoặc đụng từ khóa quân sự WW2 (thuộc Kênh 1).
5. **Luật #5 — Khóa Thời Lượng `>= 490` Chữ & `>= 620` Mora (`67–76s`) + Câu Hỏi Gợi Kỷ Niệm Thế Hệ Cuối Bài:** Bắt buộc khép bằng câu hỏi mở (`〜ありましたか？`, `覚えていますか？`, `何でしたか？`) để khán giả `45–75+` thi nhau kể kỷ niệm dưới phần bình luận.

---

## 4. Kiến Trúc Hình Ảnh & Engine `news/kotoba.py` (`showa_cinema` v3.0 Safe-Zone)

- **Tỷ lệ Visuals (`Nhóm B — >= 65% Tranh AI 9:16 Màu Phim Kodachrome 1975`):**
  - Hook `0.0s` + `>= 65%` cảnh là tranh AI `9:16` tả thực ấm áp màu phim nhựa Kodachrome (`_grade_frame` ấm vàng + hạt phim 35mm hữu cơ + nắng `komorebi` 30fps, `0%` chữ viết trong tranh), đan xen `2–4` ảnh đồ vật/tàu điện Nhật Bản thật sạch watermark.
- **Khóa cứng `100%` TikTok Safe-Zone (`SHOWA_SAFE_CX = 486`, `x <= 888 < 920`, `y = 192..1447 < 1480`):**
  - Con dấu đỏ viền vàng tại `(46, 192)` + nhãn niên đại `era` đặt gọn bên trong `x <= 892` + tiêu đề `masthead` 2 dòng Trắng/Vàng căn trục `cx = 486`.
  - Hộp phụ đề kính mờ tại `y_center = 1366` (`x = 102..870 < 920`, hạ khỏi mặt bàn `ちゃぶ台` trung tâm và giữ khoảng cách an toàn `< 1480`), bật nét tức thì `100%` (`0%` karaoke xám mờ), tự động tô **Vàng Hổ Phách `#ffd966`** cho niên đại/giá tiền/lời thoại `「…」` và tô **Đỏ Son `#ff5c5c`** cho cụm từ nhấn mạnh (`今じゃ考えられない`, `第1位`...).

---

## 5. Ngân Hàng 30 Đề Tài Cover Viral Bất Hủ (`0%` Trùng 5 Bài Cũ `#330, #344, #358, #372, #386` & `0%` WW2)

> Đã loại trừ hoàn toàn 5 bài Shōwa đã làm: `#330` điện thoại đen quay số `黒電話`, `#344` quýt đông đá & bình trà nhựa trên tàu `国鉄`, `#358` tivi bóng đèn hình `ブラウン管テレビ`, `#372` tiếng kèn bác bán đậu phụ, `#386` nhà tắm công cộng `銭湯` chậu `ケロリン`.

### Trụ 1 — "Thời Nay Không Thể Tin Nổi" (`昭和の常識` — Benchmark `@heisei_revengers` `415K–534K` & `@unknown_world5` `146K likes`)
1. **土曜の昼に学校も会社も終わった魔法の「半ドン」あるある5選 (`534K` cover)**: Chuông tiết 4 vừa reo là lao khỏi cổng trường, mùi mì xào sốt mẹ nấu trưa thứ Bảy, xem hài trưa với cốc trà lúa mạch, quayガチャ `20円` và khu phố chiều thứ Bảy nhộn nhịp.
2. **駅のホームに響いた職人技「改札鋏（かいさつきょう）」のリズム**: Trước thời thẻ Suica, nhân viên nhà ga gõ kìm sắt liên thanh tạo nhịp trống và mỗi ga có một hình vết cắt bí mật riêng để chống gian lận vé.
3. **スマホのない時代にすれ違いを救った駅の「伝言板」とチョークの暗号**: Chiếc bảng đen ở cửa ga Shinjuku/Shibuya ghi `「先に行きます」「喫茶店で待つ」` và chữ `XYZ` huyền thoại thời City Hunter.
4. **電車も飛行機も病院の待合室まで「喫煙OK」だった昭和の空気 (`415K` cover)**: Hộp gạt tàn gắn ngay trên tay vịn ghế tàu tốc hành và máy bay — chuyện thật 100% khiến thanh niên thời Reiwa sững sờ.
5. **今じゃ考えられない昭和の「町内のお葬式と自宅通夜」 (`479K` cover)**: Cả xóm dựng rạp đen trắng ngay trước ngõ, các bà nội trợ đeo tạp dề trắng nấu cỗ suốt đêm trong bếp nhà hàng xóm.
6. **デパートの紙袋がステータスだった日曜の「家族でお出かけ」**: Mặc quần áo đẹp nhất đi tàu lên bách hóa trung tâm, ăn cơm cờ nhỏ `お子様ランチ` ở nhà hàng tầng trên cùng.
7. **お札の肖像といえば誰もが「聖徳太子の1万円札」と「伊藤博文の1000円札」だった時代**: Kích thước tờ 1 vạn yên xưa to và nặng uy quyền như thế nào trong phong bao thưởng Tết tiền mặt dựng đứng.
8. **写真屋さんにフィルムを出して「現像が上がるまで何が写っているか分からない」ワクワク感**: 24 kiểu phim phải cân nhắc từng cú bấm, hồi hộp mở phong bì xem có ai nhắm mắt hay dính ngón tay che ống kính không.

### Trụ 2 — Đồ Vật Gia Đình & Góc Phố Đã Biến Mất (`昭和レトロ` — Benchmark `@nandemo_zatsugaku`)
9. **デパートの屋上にあった夢の国「屋上遊園地」と100円パンダカー**: Vòng đu quay nhỏ nhìn ra bầu trời thành phố, trò lái gấu trúc chạy quanh sân xi-măng và máy làm bỏng ngô nóng hổi.
10. **昭和のガチャガチャは「1回20円」から始まった (`255.8K` cover)**: Cục tẩy cao su `キン消し`/siêu xe xếp trước cửa tiệm tạp hóa khiến lũ trẻ dốc sạch tiền tiêu vặt.
11. **どの家の台所にも必ずあった「花柄の魔法瓶ポット」と「花柄炊飯器」**: Họa tiết hoa cam–đỏ phủ kín căn bếp Nhật thập niên Shōwa 45–55 ấm áp đến lạ kỳ.
12. **駄菓子屋の店先にあった「10円玉を弾く新幹線ゲーム」**: Búng đồng 10 yên né lỗ thủng từ Hakata về Tokyo để trúng phiếu đổi bim bim `うまい棒`.
13. **夏の縁側に煙がゆらゆら立ち上った「蚊取り豚」と風鈴の昼下がり**: Mùi nhang muỗi xanh vòng xoắn ốc hòa cùng tiếng chuông gió thủy tinh và dưa hấu ngâm chậu nước giếng lạnh.
14. **手動ハンドルでローラーに挟んで水を絞った「二槽式洗濯機」**: Chuyển quần áo ướt sũng từ lồng giặt sang lồng vắt kêu ù ù rung cả sàn nhà tắm.
15. **カセットテープの「爪折り」と鉛筆でクルクル巻き戻した放課後**: Canh đài FM thu bài hát yêu thích không để lẫn giọng MC, dán chữ `レタリング` lên gáy hộp băng nhựa.
16. **氷屋さんがノコギリで切り出して配達した「氷で冷やす木製冷蔵庫」と旗のかき氷**: Khoang trên đặt tảng đá lạnh trong vắt, khoang dưới ướp mát dưa chuột và chai nước ngọt `ラムネ` bi thủy tinh.

### Trụ 3 — Trường Học, Bữa Trưa `給食` & Kỳ Nghỉ Hè Shōwa (`昭和の学校` — Benchmark `@heisei_revengers` `287K–305K`)
17. **今じゃ考えられない「昭和の学校の健康診断」5選 (`287K` cover)**: Xếp hàng dài trong phòng thể chất, miếng dán xét nghiệm, ghế xoay khám tai mũi họng và chiếc cân đòn tạ sắt trượt.
18. **昭和の修学旅行といえば「枕投げ・ペナント・木刀のお土産」 (`305.8K` cover)**: Tại sao nam sinh nào đi Kyoto/Nikkō về cũng vác thanh kiếm gỗ khắc chữ vàng và treo cờ tam giác lên tường phòng?
19. **朝の公園へ眠い目をこすって走った夏休みの「ラジオ体操スタンプカード」 (`164K` cover)**: Tấm thẻ đeo cổ đóng đủ dấu suốt tháng 8 để ngày cuối cùng đổi hộp bút chì và túi bánh kẹo.
20. **昭和の給食で争奪戦になった「揚げパン・鯨の竜田揚げ・三角牛乳」**: Cách uống sữa hộp giấy tứ diện tam giác và màn oẳn tù tì nảy lửa giành chiếc bánh mì chiên bột đường dư cuối khay.
21. **学校のプールにあった「上向き洗眼水道」と「地獄の腰洗い槽」**: Hai nghi thức bất di bất dịch ở mọi bể bơi tiểu học thời Shōwa mà nay các trường đã bỏ hẳn.
22. **冬の教室の真ん中で赤く燃えていた「だるまストーブ・石油ストーブ」とアルミ弁当保温**: Xếp hộp cơm nhôm quanh lò sưởi trong lớp học để đến trưa mở nắp ra cơm nóng thơm lừng cả phòng.
23. **運動会が「家族総出で重箱のお弁当を広げる町の一大イベント」だった時代**: Trải chiếu nhựa từ sáng sớm dưới tán cây sân trường, cả ông bà cô chú cùng ăn trứng cuộn và cơm nắm.

### Trụ 4 — Huyền Thoại Thời Kinh Tế Bong Bóng `1986–1991` (`バブル時代`)
24. **深夜の銀座で「1万円札を振らないとタクシーが止まらなかった」バブルの夜**: Cảnh dòng người xếp hàng vẫy 2–3 tờ 1 vạn yên trên phố đêm Tokyo năm 1989 và phiếu taxi công ty ký không giới hạn.
25. **就職活動で学生がハワイや高級ホテルへ隔離された「バブル内定拘束」の伝説**: Sinh viên chỉ đi phỏng vấn cũng nhận tiền xe phong bì dày, được công ty mời ăn bít-tết và giữ chân không cho sang hãng đối thủ.
26. **ポケットの中で「ボーナス袋が立った」！？現金手渡しだったバブル期の賞与と忘年会**: Phong bì tiền mặt dày niekoľko centimet kèm bốc thăm trúng tivi màn hình lớn và vé du lịch nước ngoài cuối năm.
27. **金箔入りコーヒーから1杯数千円のティラミスまで…日本中が熱狂したバブルグルメ**: Cơn sốt `イタ飯` (ẩm thực Ý), tiramisu cháy hàng khắp Tokyo và những món ăn rắc vàng lá thật.
28. **冬になると日本中の若者がマイカーにスキー板を積んで走った「昭和末期スキーブーム」**: Ga tàu đêm chật kín người ôm ván trượt, khu nghỉ dưỡng sáng đèn suốt 24 giờ không ngủ.
29. **山手線の内側だけで「アメリカ全土が買える」と言われたバブル地価の狂乱**: 1 tsubo đất Ginza chạm hàng chục triệu yên và những tòa nhà lát đá cẩm thạch nhập nguyên khối từ châu Âu.
30. **肩パッド入りのスーツと太眉・ソバージュ…バブル時代の金曜夜の街が放っていた異常なエネルギー**: Vì sao những ai từng sống qua 5 năm rực rỡ ấy vẫn nói "cả nước Nhật lúc đó như một lễ hội không bao giờ tắt đèn"?

---

## 6. Kịch Bản Mẫu Vàng Đã Chốt (`v4.1` — Công Thức Đánh Thức 5 Giác Quan Vi Mô `@heisei_revengers` `415K–534K` × `@unknown_world5`)

> **Công thức vượt hẳn bài liệt kê hoài niệm bề mặt (`516` chữ / `632` mora ≈ `71,2s` ở `1.14x`, `0` câu dẫn MC thừa ở Cảnh 1, hạ phụ đề `y_center = 1366` né mặt bàn `ちゃぶ台`)**:
> - Cảnh 1 chỉ dùng **1 câu Hook `< 4.0s`** để Biển Tiêu Đề Đỉnh tắt gọn ngay khi Cảnh 2 vào thẳng **`1つ目は`** (cấm câu MC *"hãy cùng điểm lại 4 khung cảnh..."*).
> - Mỗi mục không kể tên đồ vật suông mà gắn **1 chi tiết giác quan vi mô** (tiếng kìm thép `カチカチッ` gõ không khí giữ nhịp, chiếc gạt tàn inox xoay ra ở tay vịn ghế `ボックス席`, bụi phấn trắng & chữ `先に行きます` trên `伝言板`, bình trà nhựa cam nắp chén `80円のポリ茶瓶` nóng ấm qua cửa sổ tàu mở chốt sắt).
> - Khép bài bằng **câu hỏi phản xạ ký ức `0.5 giây`** (món ăn vặt mua ở quầy `キヨスク` sân ga trước khi lên tàu).

- **`masthead`**: `今では考えられない\n昭和の「駅と電車」4選` (`kicker: "昭和の常識"`, `era: "昭和45〜60年代"`)
- **15 câu chuẩn**:
  1. `今では絶対に考えられない、昭和の「駅と電車」の懐かしい光景を4つ覚えていますか？`
  2. `1つ目は、駅の改札に一日中響いていた「改札鋏」のリズミカルな金属音です。`
  3. `駅員さんが分厚い硬券を受け取り、目にも留まらぬ速さでパチンと切り込みを入れました。`
  4. `切符がない瞬間もハサミをカチカチ鳴らして、リズムを保つ職人技に見惚れたものです。`
  5. `2つ目は、電車の座席の肘掛けに当たり前のようについていた「小さな灰皿」です。`
  6. `ボックス席で大人たちがタバコに火をつけ、窓から差し込む西日に白い煙が揺れていました。`
  7. `3つ目は、スマホのない時代に待ち合わせを救った改札横の「伝言板」です。`
  8. `黒い板に短い白チョークで、「先に行きます」「喫茶店で待つ」と必死に書き残しました。`
  9. `自分の名前を見つけた瞬間の、胸がホッと温かくなる感覚は忘れられません。`
  10. `そして4つ目が、電車の重い窓をガチャンと持ち上げてホームから買う駅弁とお茶です。`
  11. `網棚の下で飲んだ、「80円のポリ茶瓶」の温かさ。`
  12. `発車のベルが鳴る中、窓越しにお釣りを受け取るスリルも旅の醍醐味でした。`
  13. `自動改札とスマホで便利になった今、あの人間味あふれる駅の音はもう聴けません。`
  14. `不器用でも温かかった、昭和ならではの鉄道の記憶。`
  15. `昭和の駅の売店で、電車に乗る前につい買ってしまった定番のおやつは何でしたか？`
