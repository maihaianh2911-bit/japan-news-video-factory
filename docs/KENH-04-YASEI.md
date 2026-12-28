# KÊNH 4 — Động Vật Hoang Dã & Quái Vật Biển Sâu Cà Khịa Kansai (`style: "yasei"` v4.0)

> [!IMPORTANT]
> **ĐẠI TU v4.0 (`27/12/2026` — Chuẩn Căn Tâm `cx = 540`, Nhịp Hài Có Khoảng Nghỉ `間` & `Presence Mix` BGM)**: Sửa triệt để 5 lỗi mất view của bản cũ (`#402`):
> 1. **Đưa toàn bộ chữ Trắng trên & Vàng Kansai dưới về đúng tâm `cx = 540.0`** (`YASEI_MAX_W = 700`, `x < 916` vẫn né sạch nút Like/Share bên phải, chấm dứt lỗi lệch trái `cx = 486`), tăng viền đen sticker lên `9px` và xóa sạch dấu `。、` thừa cuối dòng.
> 2. **Sửa lỗi cắt mất đầu con vật & ảnh bìa cụt chữ:** Khóa trọng tâm crop an toàn vùng đầu (`fy = 0.34`) và dựng `cover.jpg` đủ **2 tầng (Câu dẫn nghịch lý Trắng trên + Câu chốt Vàng Kansai dưới)**.
> 3. **Nhịp đọc hài có khoảng nghỉ đắt giá (`間` — *ma*):** Hạ tốc độ bắn liên thanh `1.25x / 0.04s` xuống nhịp tự nhiên **`speed: 1.16, line_pause: 0.20, scene_pause: 0.34`** + thêm nhịp lấy hơi `0.16s` trước câu Vàng Kansai và `0.22s` sau câu đốp trong `news/voice.py`.
> 4. **Nhạc nền `Presence Mix` rõ nét (`-29.8 LUFS`):** Đưa `style.yasei` vào bộ trộn `Presence Mix` để nhạc hài `fluffing-a-duck.mp3` và nhạc biển sâu `kagaku-scifi-tension.mp3` nghe rõ ngay từ `0.0s`.
> 5. **Chống cắt lặp 1 bãi nước & siết câu Vàng Kansai ngắn đanh `<= 28` chữ:** Cấm trùng `pick` (`max 1 lần/pick`), cấm rút quá `3` cảnh từ cùng `1` câu tìm kiếm, cấm đệm `ちなみに…` và đuôi văn sách giáo khoa bảo tàng (`〜ためとされています`).

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok mẫu | Link trực tiếp | Kỷ lục View / Tương tác | Điểm cốt lõi học & đối chiếu |
| --- | --- | --- | --- |
| **`@animal_lovers2310`** (`動物ふしぎ発見`) | https://www.tiktok.com/@animal_lovers2310 | `8,3M` · `8,2M` · `4,5M` · `4,2M` · `4,0M` views (`68,4K` followers / `6,7M` likes) | Nền đen `#000000` + cửa sổ video động vật thật chính giữa + **Setup Trắng căn tâm phía trên / Đốp chát Vàng Kansai căn tâm phía dưới** (`〜くせに` → `〜やん！/〜やろ！`). |
| **`@animal.okiri`** | https://www.tiktok.com/@animal.okiri | `6,8M` · `6,0M` · `5,8M` · `5,1M` views | `VOICEVOX:青山龍星` thuyết minh vũ khí sinh học & sinh vật biển khổng lồ với con số kích thước/lực cắn cực đoan. |
| **`@gok.animal`** | https://www.tiktok.com/@gok.animal | `2,3M` · `1,8M` views | Tư liệu ROV quái vật biển sâu `300〜4000m` tương phản kích thước khổng lồ vs đặc điểm sinh học kỳ quặc. |

---

## 1. Nhận Diện Kênh & Lưu Ý Tài Khoản TikTok

| Hạng mục | Chuẩn khóa cứng `yasei` v3.0 | Cơ sở thực chiến TikTok Nhật |
| --- | --- | --- |
| **Tên kênh đề xuất** | **深海と野生のウラ図鑑【1分ツッコミ】** | Đánh trúng 2 ngách cắn view khủng nhất: `深海モンスター` + `おもしろ動物ツッコミ`. |
| **Con dấu (`kicker`)** | `深海モンスター図鑑` · `野生と深海の謎` · `生き物の衝撃科学` | Khóa bắt buộc trong `tools/video_issue.py` & `news/custom.py` từ `2026-12-28`. |
| **Giọng đọc & Nhịp cà khịa** | `VOICEVOX:青山龍星` · `speed: 1.15–1.18` (`line_pause: 0.20`, `scene_pause: 0.34`, `"voice": 2.4`) + **nhịp khựng lấy hơi `0.16s` trước câu `"yellow": true` & `0.22s` sau câu đốp (`intonationScale = 1.18`)** | Đủ khoảng nghỉ hài (`間`) để câu cà khịa Kansai bật tiếng cười mà không bị bắn liên thanh nghẹt thở! |
| **Nhạc nền (BGM)** | Bài thú hài hước: `fluffing-a-duck.mp3` (`volume: 0.22–0.26`) · Bài quái vật biển sâu: `kagaku-scifi-tension.mp3` (`0.26`) | Bàn trộn `Presence Mix` (`-29.8 LUFS`) giữ nhạc rõ nét từ `0.0s`; cấm nhạc cổ điển/sáo trúc chậm. |
| **Hashtags chuẩn** | `#動物雑学 #深海生物 #生き物 #雑学 #面白い` | Cấm `#shorts` và cấm hashtag con dấu rác. |

> [!CAUTION]
> **Lưu ý vận hành tài khoản `@koshitsu_kioku` (`52.8K` follower Tây Ban Nha `#humor` cũ):** Hiện tên hiển thị trên TikTok vẫn đang để tên cũ `スターの心に残る瞬間` khiến thuật toán phân phối sai tệp (`~120–149` view). Khi đăng loạt bài `yasei` v3.0 mới, cần đổi ngay Tên hiển thị + Bio sang tiếng Nhật chuẩn bảng trên (hoặc đăng song song lên 1 nick TikTok Nhật sạch mới để cắn FYP Nhật tức thì).

---

## 2. Ba (3) Trụ Cột Đề Tài Triệu View (`550+` Loài, `100%` Sẵn Video Thật `0đ`)

1. **Trụ 1 (`40%` — Con dấu `深海モンスター図鑑`) — Quái Vật Biển Sâu `300〜4000m` (`@gok.animal` `1.8M` & `@animal.okiri` `5.1M`):**
   - Sẵn kho video ROV 4K Public Domain miễn phí `100%` của **NOAA Ocean Exploration**, **MBARI / Wikimedia Commons**, **Internet Archive**: sứa khổng lồ `10m`, cá đầu trong suốt `デメニギス`, cá mập yêu tinh phóng hàm `ミツクリザメ`, mực khổng lồ `ダイオウイカ`, cá voi nhà táng lặn `2000m`...
2. **Trụ 2 (`35%` — Con dấu `野生と深海の謎`) — Thú/Chim Mặt Ngáo Hoặc Đáng Yêu Nhưng Tính Cách Ngược Đời (`@animal_lovers2310` `8.2M`):**
   - Công thức `ギャップ萌え × ツッコミ`: chim tuyết `シマエナガ` mặt thiên thần nhưng tính côn đồ; cáo Tây Tạng `チベットスナギツネ` mặt vô hồn như sống kiếp thứ 3; `マーモット` đứng thẳng hét như ông chú; `ウォンバット` ị phân hình vuông...
3. **Trụ 3 (`25%` — Con dấu `生き物の衝撃科学`) — Vũ Khí Sinh Học & Cơ Chế Sinh Tồn Phi Vật Lý (`@animal.okiri` `6.0M`):**
   - Tôm tích `モンハナシャコ` đấm vỡ kính bể cá; tôm súng `テッポウエビ` bắn bọt plasma `4700℃`; thú mỏ vịt `カモノハシ` đẻ trứng + phát điện + cựa độc; lươn điện `800V` không tự giật mình...

---

## 3. Năm (5) Luật Sắt Kịch Bản `Setup → Cà Khịa Kansai` Theo `@animal_lovers2310` `8.3M` (`yasei_problems` v3.0 — Khóa Tự Động)

1. **Luật #1 — Hook `0.0s` Bắt Buộc Cấu Trúc Tương Phản (`〜くせに` / `〜かわいいが` / `実は〜` / `なんで〜？`, `<= 46 chữ`):**
   - *Nguyên văn `8.3M` & `8.2M` view:* `マンボウは体重2トンと車並みにデカいくせに…` / `シマエナガは豆大福みたいでかわいいが…`
   - **Cấm cứng** mở bài phẳng kiểu từ điển bách khoa (`水深3000mに棲む大型のクラゲです`, `ご存じでしょうか`).
2. **Luật #2 — Bắt Buộc `>= 2` Con Số Kích Thước / Áp Suất / Tốc Độ Cực Đoan (`YASEI_SCALE_RE`):**
   - Mỗi kịch bản phải gài tối thiểu `2` con số vật lý thật (`体重2トン`, `全長10メートル`, `水深3000m`, `300気圧`, `時速80km`) ở câu Trắng trên đỉnh để làm bàn đạp cho câu Vàng dưới đáy.
3. **Luật #3 — Kiểm Định Cà Khịa Kansai Thật Trên Dòng `"yellow": true` (`>= 5` Dòng Vàng, `>= 4` Dòng Mang Khẩu Ngữ Kansai, `<= 38 Chữ`):**
   - Bị chặn tự động nếu gắn `"yellow": true` lên câu thuyết minh bình thường hoặc viết câu vàng dài lê thê `> 38` chữ! Tối thiểu **`>= 4` câu `"yellow": true`** bắt buộc mang đúng khẩu ngữ đốp chát Kansai (`〜やん！`, `〜やろ！`, `〜へん！`, `〜すぎ！`, `なんで〜！？`, `バグっとる`, `わ！`).
4. **Luật #4 — Nhịp `Setup Trắng (2 câu) → Đốp Vàng Kansai (1 câu)` (`15–18` câu, `>= 490` chữ & `>= 620` mora = `68–76s`):**
   - `news/voice.py` tự động nâng `speedScale ×1.05` & `intonationScale = 1.18` trên từng câu `"yellow": true` tạo độ bật hài hước đúng chất Osaka.
5. **Luật #5 — Cắt Phụt Vòng Lặp Bằng Câu `"yellow": true` & Cấm Kết Bài Bảo Vệ Môi Trường SGK:**
   - Câu cuối cùng bắt buộc là `"yellow": true` và **cấm cứng** các câu giáo điều tụt mood (`自然を大切に`, `環境を守り`, `いかがでしたか`).

---

## 4. Kiến Trúc Khung Hình Safe-Zone `news/yasei.py` v4.1 (`1080×1920 @ 30fps` — Chống Mờ Nhoè HD)

- **Nền đen Cinema `#000000` + Cửa sổ Video Động vật `1080×880` (`y = 382..1262`, phóng nét `LANCZOS`):**
  - Toàn bộ mặt và chuyển động của con vật hiển thị trọn vẹn ở chính giữa màn hình (`fy = 0.34`), **0% chữ đè lên người con vật**. Thẻ đồ họa phẳng `file:*.png` tự động khóa `fit: "contain", depth: false`.
- **2 vùng chữ khóa cứng 100% chính tâm TikTok Safe-Zone (`YASEI_SAFE_CX = 540.0`, `YASEI_MAX_W = 700`, `x < 916`):**
  - **Vùng Trắng trên (`TOP_TEXT_Y = 278`, `y = 184..376`):** Font `MPLUSRounded1c-ExtraBold` `60–72px` viền đen dày `9px`, `100% 常体` tỉnh bơ, tự động tô **Xanh Cyan `#3df5ff`** cho mọi con số/đơn vị và **Đỏ `#ff5e5e`** cho từ nguy hiểm.
  - **Vùng Vàng Kansai dưới (`BOT_TEXT_Y = 1368`, kẹp cứng `y <= 1464 < 1480` kể cả khi nảy `1.035x`):** Font `MPLUSRounded1c-ExtraBold` `60–72px` màu Vàng `#ffe600` viền đen dày `9px`, nổ trọn 1 phát đốp `1–2` dòng (`<= 13` chữ giữ nguyên 1 dòng, không nuốt dấu `、` hay ngắt lẻ chữ `の`), nằm hoàn toàn phía trên vùng caption TikTok (`y >= 1480`).
- **Luật Video Thật Nét Căng HD (`0%` Nhoè Bóng Ma `framerate` · `0%` Clip Rác `360p/480p`):**
  - `news/find.py` dùng `fps=30 -crf 18 -preset fast` (tắt hẳn bộ trộn bóng ma `interp_start=0:interp_end=255` trên cánh chim/thú chạy nhanh) và loại bỏ toàn bộ clip `< 700p` `.ia.mp4` mờ nhoè trên `archive.org` / Commons khi có nguồn HD.
  - Bắt buộc `>= 14` cú cắt, Hook `0.0s` là video chuyển động thật, `>= 75%` thời lượng là video `.mp4` thật, và **tối thiểu `>= 8` nguồn `video:` thật** (`max 1 lần/pick`, `max 3 clips/search`).

---

## 5. Ngân Hàng 30 Đề Tài Cover Triệu View (`0%` Trùng 15 Loài Đã Làm Trong `DA-LAM.md`)

> Đã loại trừ tuyệt đối 15 loài đã đăng/dựng thử: `#208` クマムシ, `#213` ウーパールーパー, `#245` ラッコ, `#249` タコ, `#261` シャチ, `#273` ペンギン, `#285` マンボウ, `#297` イルカ, `#309` ベニクラゲ, `#332` ニホンミツバチ, `#346` カラス, `#360` ナマケモノ, `#374` ハシビロコウ, `#388` コアラ, và mẫu thử ダイオウグソクムシ.

### Trụ 1 — Quái Vật Biển Sâu & Đại Dương (`深海モンスター図鑑` — Sẵn Video ROV NOAA / MBARI / Commons)
1. **スティギオメデューサ・ギガンテア (`@gok.animal` `1.8M` cover)**: Sứa khổng lồ `10m` như tấm áo choàng đen dưới đáy `3000m`, 120 năm mới gặp 100 lần, không có gai độc mà ôm con mồi cho ngạt thở rồi đẻ con qua đường miệng!
2. **ダイオウイカ (`@animal.okiri` `5.1M` cover)**: Mực khổng lồ dài tới `13〜18m` có nhãn cầu to bằng quả bóng chuyền `30cm` chỉ để soi bóng cá voi nhà táng trong bóng tối `1000m`.
3. **デメニギス (Barreleye fish)**: Cá biển sâu có cái đầu trong suốt như buồng lái máy bay chiến đấu — 2 lỗ trước mõm chỉ là mũi, còn đôi mắt xanh lục thật sự nằm... bên trong hộp sọ nhìn xuyên lên trời!
4. **ミツクリザメ (Goblin shark)**: Cá mập yêu tinh sống ở vịnh Tokyo/Suruga — bình thường mặt lờ đờ nhưng khi đớp mồi thì cả bộ hàm phóng vọt ra ngoài như súng bắn móc với tốc độ `0.16 giây`!
5. **ラブカ (Frilled shark)**: Hóa thạch sống `3億5000万年前` mang 300 chiếc răng đinh ba cong ngược vào trong và mang thai suốt... `3 năm rưỡi` mới đẻ!
6. **メンダコ (Flapjack octopus)**: Idol dễ thương nhất biển sâu có đôi tai vẫy như thú nhồi bông nhưng cơ thể mềm đến mức đưa lên mặt nước là nhũn ra và không phun nổi mực!
7. **チョウチンアンコウの衝撃の結婚**: Con đực bé bằng ngón tay cắn chặt vào bụng con cái to gấp chục lần rồi... tan chảy mạch máu hợp nhất thành một bộ phận trên người vợ suốt đời!
8. **モンハナシャコ (Peacock mantis shrimp)**: Tôm tích bảy sắc cầu vồng tung cú đấm tốc độ `80km/h` tạo sóng xung kích làm sôi nước tại chỗ, đập vỡ cả kính bể cá nên thủy cung không dám nhốt chung!
9. **ブロブフィッシュ (ニュウドウカジカ)**: Dưới đáy `1000m` áp suất cao thì dáng cá bình thường, bị kéo lên mặt đất giảm áp mới phình thành "khuôn mặt ông chú buồn bã nhất thế giới"!
10. **マッコウクジラ (Sperm whale)**: Nín thở `90 phút` lặn thẳng xuống `2000m` săn mực khổng lồ, đầu chứa hàng tấn dầu sáp điều chỉnh độ nổi và ngủ theo tư thế... dựng đứng thẳng tắp giữa biển!
11. **シロナガスクジラ (`@gok.animal` `2.3M` cover)**: Quả tim nặng `180kg` bằng chiếc xe hơi mini, mạch máu to đến mức trẻ con chui lọt nhưng cổ họng chỉ to bằng... quả bưởi!
12. **オウムガイ (Nautilus)**: Tàu ngầm sống `4億年` không đổi thiết kế, bơi giật lùi bằng phản lực nước nên hoàn toàn không nhìn thấy phía sau có đá hay không!

### Trụ 2 — Thú & Chim Đáng Yêu / Mặt Ngáo Nhưng Tính Cách Ngược Đời (`野生と深海の謎` — `@animal_lovers2310` `4.0M–8.2M`)
13. **シマエナガ (`8.2M` cover)**: "Nàng tiên tuyết Hokkaido" trắng tròn như cục bông gòn nhưng thực chất cực kỳ máu chiến, đánh nhau giành lãnh thổ và cướp tổ không trượt phát nào!
14. **チベットスナギツネ (`4.5M` cover)**: Khuôn mặt vuông mắt híp vô hồn như "nhân viên công sở sống sang kiếp thứ 3", nhưng đôi tai lớn định vị tiếng chuột dưới lòng đất chuẩn từng centimet!
15. **フクロテナガザル (`4.2M` cover)**: Vượn đen bơm túi cổ họng phồng to như quả bóng bay bằng cả cái đầu rồi hét vang xa `2〜3km` mỗi sáng chỉ để tuyên bố chủ quyền vợ chồng!
16. **マーモット (`4.0M` cover)**: Sóc đất béo tròn trên núi Alps đứng thẳng bằng 2 chân như ông chú trung niên, hễ thấy đại bàng là hú tiếng còi báo động chói tai khắp thung lũng!
17. **オカピ (`5.8M` cover)**: Mông vằn như ngựa vằn nhưng thực chất là họ hàng ruột duy nhất của hươu cao cổ, lưỡi dài `30cm` tự liếm sạch được cả... lỗ tai và mí mắt của chính mình!
18. **ウォンバット (Wombat)**: Thú túi chân ngắn hiền lành nhưng mỗi đêm sản xuất `80〜100 viên` phân hình khối lập phương vuông vức để xếp chồng đánh dấu lãnh thổ không bị lăn!
19. **カピバラの意外な身体能力**: Ngâm suối nước nóng lim dim cả ngày tưởng chậm chạp, nhưng lúc bị dồn chạy nước rút đạt `時速50km` ngang ngựa đua và lặn dưới nước `5 phút`!
20. **ラーテル (Honey badger)**: Lửng mật bé bằng con chó nhỏ nhưng được Guinness công nhận "con vật liều mạng nhất thế giới" — da dày lỏng lẻo bị rắn hổ mang cắn chỉ ngủ giấc 2 tiếng rồi dậy ăn tiếp con rắn!
21. **クオッカ (Quokka)**: "Loài thú cười hạnh phúc nhất thế giới" ở Úc — giải mã tin đồn ném con chạy thoát thân (thực chất cơ túi thả lỏng khi nhảy trốn làm con rơi ra đánh lạc hướng kẻ săn mồi)!
22. **フラミンゴが赤い本当の理由**: Mới nở lông trắng xám hoàn toàn; sở dĩ đỏ hồng là do ăn tảo và giáp xác nhiều sắc tố đến mức... cả sữa mề nuôi con cũng màu đỏ tươi như máu!

### Trụ 3 — Vũ Khí Sinh Học & Cơ Chế Sinh Tồn Phi Vật Lý (`生き物の衝撃科学` — `@animal.okiri` `5.6M–6.8M`)
23. **メガロドン (`6.0M` cover)**: Cá mập cổ đại dài `15〜18m` lực cắn `18 tấn` nghiền nát xương cá voi nhưng lại tuyệt chủng vì máu ấm ngốn quá nhiều calo khi biển lạnh đi!
24. **カモノハシ (Platypus)**: Sinh vật "ghép nhầmパーツ" đến mức nhà khoa học Anh tưởng đồ giả khâu lại: thú có vú nhưng đẻ trứng, không có dạ dày, mỏ dò sóng điện và chân sau có cựa độc cực đau!
25. **テッポウエビ (Pistol shrimp)**: Con tôm dài `5cm` búng càng bắn luồng nước tạo bọt khí chân không nổ ở nhiệt độ tức thời `4700℃` (gần bằng bề mặt Mặt Trời) làm cá nhỏ bất tỉnh tại chỗ!
26. **ハダカデバネズミ (Naked mole-rat)**: Chuột trụi lông sống dưới lòng đất `30 năm` hầu như không lão hóa, cực hiếm mắc ung thư, chịu được `18 phút` không oxy và sống theo chế độ Nữ hoàng như kiến!
27. **デンキウナギ (Electric eel)**: Phóng điện cao thế tới `800ボルト` hạ gục cả cá sấu nhưng bản thân không bị giật nhờ lớp mỡ cách điện bọc quanh nội tạng!
28. **キリンの血圧と逆流防止システム**: Tim phải bơm máu cao `2m` lên não nên huyết áp cao gấp đôi con người, nhưng cúi đầu uống nước không bị vỡ mạch máu nhờ mạng lưới van giảm áp kỳ diệu ở cổ!
29. **カメレオンが色を変える本当の理由**: Không phải đổi màu để ngụy trang theo tường như phim hoạt hình, mà đổi màu theo... tâm trạng (giận dữ, tán tỉnh, sợ hãi) và điều chỉnh hấp thụ nhiệt!
30. **アフリカゾウの「足の裏メール」**: Đôi tai khổng lồ là dàn tản nhiệt hàng trăm mạch máu, còn đệm mỡ dưới lòng bàn chân thu nhận sóng hạ âm truyền qua mặt đất từ đàn voi cách xa `10km`!
