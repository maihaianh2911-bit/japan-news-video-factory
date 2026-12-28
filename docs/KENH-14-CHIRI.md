# Thiết kế Khóa Cứng Kênh 14 (`chiri` v4.0) — Bí Ẩn Bản Đồ 47 Tỉnh Thành, Nghịch Lý Eo Biển – Hạ Tầng & Tự Ái Vùng Miền (`@inochi_no_ketsudan`)

> [!IMPORTANT]
> **Trạng thái chốt (`27/12/2026` — `chiri` v4.0 Centered Safe-Zone, Zero Overlay Collision & Natural `1.15x` Cadence)**:
> 1. **Căn giữa hoàn hảo `CHIRI_SAFE_CX = 540` (`x = 172..908 < 920`)**: Xóa bỏ hoàn toàn trục lệch trái `cx = 486` và thẻ ảnh thực địa bị lệch gắt về `cx = 468` trên video `#392`. Toàn bộ `masthead` 2 dòng, ribbon nhãn ngắn `33px`, thẻ mặt cắt `cross_section` (`x = 174..906`), thẻ `inset_photo_card` (`cx = 540`), phụ đề `60px` và dòng `credit` đều nằm chính tâm màn hình `540px` mà vẫn né sạch cột icon phải TikTok (`< 912px`).
> 2. **Diệt tận gốc lỗi vòng tròn đỏ `danger_circle` đâm xuyên vào phụ đề đáy & bỏ quét xám Karaoke**: Khóa vùng an toàn của `danger_circle` trong `y = 445..1060` (tự động nối dây dẫn vàng xuống tọa độ địa lý nếu mục tiêu nằm thấp như sông Fujigawa trên `cover.jpg`), lược gọn ribbon chuyển cảnh chỉ giữ nhãn ngắn `<= 18` chữ thay vì dòng chữ nhỏ li ti 36 chữ, chuyển phụ đề sang VREW `_kagaku_v4_punch_chunks` `60px` Trắng + Vàng `#ffe618` nét 100% từ frame 0 và bỏ dấu `。` thừa cuối thẻ.
> 3. **Nhịp thuyết minh bản đồ tự nhiên `1.15x` + BGM `Presence Mix`**: Khóa nhịp `date >= 2026-12-29` ở **`pace.speed: 1.15` (`1.11–1.19`), `line_pause: 0.20` (`0.16–0.34`), `scene_pause: 0.34` (`0.26–0.48`)** và kích hoạt `use_style("chiri")` trong `_audio_cmd` để BGM `chiri-pulse-discovery.mp3` chạy đúng chuẩn `-30.0` LUFS Presence Mix.

---

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok Nhật đối chiếu | Link kênh / Tìm kiếm | Kỷ lục View / Save tiêu biểu | Bài học cốt lõi áp dụng vào Kênh 14 (`chiri` v4.0) |
| --- | --- | --- | --- |
| **`@nekosukizugi`** *(日本の地図・47都道府県の謎)* | https://www.tiktok.com/@nekosukizugi | `365.3K – 470.5K` views | Tô màu polygon tỉnh kẹo rực rỡ trên nền biển xanh cô-ban, cuốn cả 47 tỉnh thành vào 1 quy luật/trò chơi loại trừ để khán giả chờ xem tỉnh quê mình. |
| **`@moshimo_chizu`** *(もしも地図・地形断面ミステリー)* | https://www.tiktok.com/@moshimo_chizu | `240K – 299K` views | Dùng sơ đồ mặt cắt độ sâu đáy biển / độ cao núi (`cross_section` so với Tháp Tokyo `333m`) để giải thích trực quan vì sao eo biển hẹp `14km` không thể bắc cầu. |
| **`@naruhodo_chiri`** *(なるほど地理・県境とインフラ)* | https://www.tiktok.com/@naruhodo_chiri | `1.5M – 7.7M` views | Phụ đề cỡ lớn chính tâm `cx = 540` bật nét 100% Trắng/Vàng không quét xám mờ, nhịp đọc rõ ràng có khoảng nghỉ để khán giả kịp nhìn bản đồ. |
| **Cụm `#都道府県雑学` / `#地図ミステリー`** | https://www.tiktok.com/tag/%E9%83%BD%E9%81%93%E5%BA%9C%E7%9C%8C%E9%9B%91%E5%AD%A6 | `300K – 2M+` views | Kết bài bằng câu hỏi khơi mào tự hào/tranh luận vùng miền (`あなたの県では50Hz・60Hzどっちですか？`). |

---

## 1. Nhận diện Kênh & Chuẩn Kỹ Thuật (`0đ` 100%)

| Hạng mục | Chuẩn khóa cứng `v4.0` | Lý do & Đối chiếu TikTok Nhật |
| --- | --- | --- |
| **Tài khoản & Khung** | `@inochi_no_ketsudan` · `"style": "chiri"` (`Nhóm C: Bản đồ vệ tinh GSI + Ảnh thực địa Nhật 100%`) | Biển xanh cô-ban `#073666` + polygon tỉnh kẹo màu rực rỡ viền trắng + `hook_slam` `1.6s`. |
| **Safe-Zone Chính Tâm `cx = 540`** | Trục **`CHIRI_SAFE_CX = 540`** (`x = 172..908 < 920`, `y = 186..1464 < 1480`) | Toàn bộ `masthead` 2 dòng, ribbon nhãn ngắn `y = 402`, `cross_section`, `danger_circle` (khóa `y <= 1060` + dây dẫn tọa độ), `inset_photo_card`, phụ đề `60px` và `credit` đều chính tâm & né sạch UI TikTok. |
| **Mặt cắt Địa hình (`断面図`)** | `scenes[*].map.cross_section` (`points: [[km, depth_m], ...]`, `marker: {"depth": -333, "label": "東京タワー"}`) | Vũ khí trực quan hóa độ sâu eo biển / độ cao đèo núi ăn `240K–299K` view của `@moshimo_chizu`. |
| **Giọng đọc & BGM (`Presence Mix`)** | `VOICEVOX:青山龍星` · **`pace.speed: 1.15` (`1.11–1.19`)** · **`line_pause: 0.20` · `scene_pause: 0.34`** · BGM `chiri-pulse-discovery.mp3` (`volume: 0.22–0.28`) | Nhịp đọc vừa đủ để mắt khán giả kịp đọc bản đồ; cấm cứng nhạc cổ điển `bach-prelude` / `satie-*`; 100% `"say"` thuần kana. |
| **Tường lửa Chống Đụng Hàng** | `0%` thảm họa vũ trụ/sóng thần thuần túy (thuộc K2 `kagaku`), `0%` cơ khí tàu/máy bay (thuộc K11 `tabi`) | Mọi bài K14 đều giải mã bằng **Bản đồ vệ tinh, Ranh giới tỉnh, Địa hình đáy biển/núi & Lịch sử phân chia lãnh thổ**. |

---

## 2. Ba Trụ Cột Đề Tài Ăn Lớn (`320K – 470K` Views — Bỏ Bẫy `飛び地` Thôn Nhỏ Lẻ Tẻ)

1. **Trụ 1 (`40%` — Đỉnh `470.5K` `@nekosukizugi`) — Quy Luật & Trò Chơi Quét Toàn Bộ 47 Tỉnh Thành (`47都道府県オール巻き込み謎`)**:
   - Mọi khán giả Nhật từ Hokkaido đến Okinawa đều bị ghim mắt chờ xem tỉnh quê mình xuất hiện ở đâu (*Ghép cặp 47 tỉnh ai lẻ loi cuối cùng? Tỉnh duy nhất không có..., Bỏ hết đường ranh giới tỉnh xem ai nhận ra...*).
2. **Trụ 2 (`35%` — Đỉnh `240K – 365.3K` `@nekosukizugi` & `@moshimo_chizu`) — Nghịch Lý Eo Biển Không Cầu, Sân Bay Xa Trung Tâm & Địa Hình Ngầm (`海峡・インフラの地図パラドックス`)**:
   - Dùng mặt cắt `cross_section` giải mã vì sao hai bờ chỉ cách nhau `14km` mà không thể bắc cầu hay đào hầm (hố sâu đáy biển `460m` nuốt chửng cả Tháp Tokyo `333m`), vì sao sân bay mang tên tỉnh này lại nằm ở tỉnh khác.
3. **Trụ 3 (`25%` — Đỉnh `290K+`) — Tự Ái Vùng Miền & Ranh Giới Lịch Sử Giữa Các Đại Đô Thị Đông Dân (`広域県境・地域アイデンティティの謎`)**:
   - Đánh vào các vùng hàng triệu dân (`首都圏・関西・東海・九州`), kích thích hàng trăm bình luận tranh luận quê quán.

---

## 3. Năm Luật Kịch Bản Triệu View Khóa Tự Động Trong `chiri_problems` (`v3.0`)

1. **Luật 1 — Hook Bản Đồ `0.0s` Nổ Con Số / Nghịch Lý (`<= 46` chữ + `hook_slam` + `impact/marks/arrows`)**: Cấm câu dẫn chậm `日本の地図をよく見ると…`, cấm giữ ảnh chụp ở `line: 0`, bắt buộc `masthead` 2 dòng `<= 32` chữ và cấm lặp lại bẫy `飛び地` thôn nhỏ hẹp đã làm (`北山村の飛び地 / 田んぼの三県境`).
2. **Luật 2 — Khóa Thời Lượng `>= 1 Phút` & Giữ Chữ Phụ Đề Cỡ Đại `54px`**: Bắt buộc **`>= 7` cảnh (`>= 60%` cảnh có `map` sống), `>= 15` câu `<= 46` chữ** (xóa sổ câu dài `68–80` chữ làm co chữ phụ đề), tổng **`>= 490` chữ & `>= 620` mora `"say"` thuần kana** (`68–76s` @ `speed: 1.18–1.26`).
3. **Luật 3 — Neo Dữ Liệu Địa Lý Thực Chứng (`>= 3` con số thật)**: Phải có ít nhất 3 thông số khoảng cách/độ sâu/diện tích/số tỉnh (`14キロ`, `水深460メートル`, `47都道府県`, `40キロ`...).
4. **Luật 4 — Cấm Tuyệt Đối Đuôi Trữ Tình Tập Làm Văn AI & Nhạc Bach Buồn Ngủ**: Chặn cứng `刻まれているのです / 証なのかもしれません / 誇り高く守り続けて / 静かに伝えているのです` và chặn nhạc `bach-prelude / satie-*`.
5. **Luật 5 — Mồi Bình Luận Quê Quán / Tỉnh Thành Ở Cả Câu Cuối Lẫn `caption.txt`**: Bắt buộc châm ngòi thảo luận địa phương ở 2 câu cuối kịch bản và trong `caption.txt` (`あなたの県では…？ / あなたの地元にも…？ / どちら派ですか？`).

---

## 4. Ngân Hàng 30 Đề Tài Cover Viral Mới (`0%` Trùng 13 Bài Đã Làm Trong `DA-LAM.md`)

| # | Trụ | `masthead` 2 dòng gợi ý | Góc Nghịch Lý Bản Đồ & Đồ Họa `cross_section` / `impact` |
| :---: | :---: | --- | --- |
| 1 | Trụ 2 | `四国と九州はたった「14キロ」\nなぜ橋もトンネルもない？` | `cross_section` eo biển Hōyo sâu `460m` (sâu hơn chiều cao Tháp Tokyo `333m`!) + đứt gãy địa chất |
| 2 | Trụ 1 | `47都道府県で隣同士ペアを作ると\n最後に「1県だけ余る」のはどこ？` | Tô màu ghép cặp lần lượt từ Bắc xuống Nam trên bản đồ 47 tỉnh đến cú twist tỉnh lẻ loi cuối cùng |
| 3 | Trụ 2 | `札幌市の中に空港があるのに\nなぜ「40キロ先の新千歳」を使う？` | Bản đồ Okadama Airport giữa khu dân cư + hướng gió tuyết & đường băng `3000m` kép |
| 4 | Trụ 3 | `なぜ日本は川1本を境目に\n電気の周波数が「50Hzと60Hz」に割れた？` | Đường ranh giới sông Fujigawa (Shizuoka) & Itoigawa (Niigata) chia đôi nước Nhật từ thời Meiji |
| 5 | Trụ 3 | `ほぼ東京に食い込んでいるのに埼玉県！？\n「新座・和光・戸田」の県境ミステリー` | Đường sông Arakawa đổi dòng để lại những mũi đất Saitama/Tokyo cài răng lược |
| 6 | Trụ 1 | `47都道府県で唯一「海に面してるのに\n離島が1つもない県」はどこ？` | Loại trừ dần các tỉnh ven biển trên bản đồ Nhật Bản để tìm ra đáp án bất ngờ |
| 7 | Trụ 2 | `東京湾の入口はたった「7キロ」なのに\nなぜ千葉と神奈川に橋を架けないのか？` | `cross_section` rãnh ngầm Tokyo Canyon sâu `500m+` ở eo biển Uraga + `1日500隻` tàu siêu trọng |
| 8 | Trụ 3 | `山梨県は東京のすぐ隣なのに\nなぜ「日本一山に囲まれた要塞」なのか？` | `cross_section` 3 đỉnh núi cao nhất Nhật Bản (`富士山 3776m・北岳 3193m・間ノ岳 3190m`) vây kín 4 phía |
| 9 | Trụ 1 | `日本の面積の「真ん中（重心）」を測ると\n実は陸の上ですらない衝撃の場所` | 30 thị trấn tự nhận là "Rốn của Nhật Bản" vs tọa độ trọng tâm thật nằm ngoài khơi biển Nhật Bản |
| 10 | Trụ 2 | `名前は「東京国際空港」ではなく\nなぜ千葉にあるのに「東京ディズニー・成田」？` | Bản đồ vùng đô thị Tokyo – Chiba (Urayasu lấn biển & lịch sử định danh thương hiệu首都圏) |
| 11 | Trụ 3 | `広島県と愛媛県は海を隔てているのに\n実は「陸続きの県境」が実在する謎` | Đảo瓢箪島 (Hyōtanjima) trên biển nội địa Seto bị đường ranh giới tỉnh cắt đôi ngay giữa đảo |
| 12 | Trụ 2 | `本州と北海道の間「津軽海峡」は\nなぜ橋ではなく53キロの海底トンネルなのか？` | `cross_section` độ sâu `140m` + dòng hải lưu Tsugaru chảy xiết + bão tuyết mùa đông |
| 13 | Trụ 1 | `県名と県庁所在地が違う「18道府県」\nなぜ栃木県だけ宇都宮になったのか？` | Tô sáng 18 tỉnh trên bản đồ toàn quốc + cuộc chuyển thủ phủ lịch sử Meiji |
| 14 | Trụ 3 | `兵庫県はなぜ日本海と瀬戸内海の\n「2つの海と5つの旧国」を持つ巨大県なのか？` | Ghép 5 xứ cổ (`摂津・播磨・但馬・丹波・淡路`) thành "Nhật Bản thu nhỏ" để quản lý cảng Kobe |
| 15 | Trụ 2 | `伊勢湾の入口はたった「16キロ」なのに\n愛知と三重を結ぶ橋がない意外な理由` | Đường tàu biển quốc tế vào cảng Nagoya + tuyến phà Ise-wan và địa hình bán đảo Atsumi |
| 16 | Trụ 1 | `47都道府県から「県境の線」を全部消すと\n日本人が絶対に見分けられない境界ワースト3` | Xóa trắng ranh giới vùng Kanto / Tokai trên bản đồ vệ tinh để giải mã sông chia tỉnh |
| 17 | Trụ 3 | `大阪府は昔「日本で一番小さい都道府県」だった…\n香川県に抜かれた1988年の逆転劇` | Công trình lấn biển sân bay Kansai (`+10km²`) giúp Osaka vượt qua diện tích Kagawa! |
| 18 | Trụ 2 | `なぜ新幹線は「日本のへそ」京都から大阪まで\nたった14分で異常なほど真っ直ぐ走るのか？` | Bản đồ hành lang đồng bằng Yodo & đường ray song song Hankyu / JR |
| 19 | Trụ 3 | `千葉県はほぼ「島」だった！？\n利根川と江戸川に360度囲まれた衝撃の地図` | Tô sáng vòng nước khép kín từ vịnh Tokyo → sông Edogawa → sông Tonegawa → Thái Bình Dương |
| 20 | Trụ 1 | `日本で一番「隣り合う市町村が多い自治体」と\nたった1つとしか接しない半島の謎` | So sánh hình học bản đồ cực đoan giữa đô thị trung tâm và bán đảo khép kín |
| 21 | Trụ 3 | `なぜ「東北」ではなく新潟は中部地方で\n三重県は東海なのか近畿なのか論争` | Bản đồ chồng lấn 4 hệ phân vùng (khí tượng, điện lực, sách giáo khoa, mã bưu điện) |
| 22 | Trụ 2 | `琵琶湖の面積は滋賀県の「6分の1」…\nもし琵琶湖の水が全部消えたら現れる地形` | `cross_section` đáy hồ Biwa sâu `104m` (thấp hơn cả mực nước biển ở điểm sâu nhất!) |
| 23 | Trụ 3 | `北海道が「1つの道」のまま分割されなかった理由…\n実は明治時代に「3県」に分かれていた16年間` | Bản đồ `函館県・札幌県・根室県` (`1882–1886`) ít người Nhật biết |
| 24 | Trụ 2 | `明石海峡大橋はあるのに、なぜ淡路島から\n和歌山へ渡る「紀淡海峡」には橋がないのか？` | `cross_section` đảo Tomogashima & độ sâu eo biển Kitan + vòng khép kín vịnh Osaka |
| 25 | Trụ 1 | `北海道の20分の1の面積なのに\n長崎県の海岸線が「4183キロ」ある謎` | Phép đo fractal bờ biển ria + `971` hòn đảo của Nagasaki (`4,183km` — đứng số 1 nếu tính ngoài Bắc Phương Lãnh Thổ, ngang ngửa Hokkaido `4,447km`!) |
| 26 | Trụ 3 | `なぜ福岡市のど真ん中・博多駅のわずか2キロ横に\n国際空港が存在できるのか？` | Bản đồ sân bay Fukuoka nằm lọt giữa trung tâm thành phố & giới hạn chiều cao tòa nhà toàn đô thị |
| 27 | Trụ 3 | `静岡県が東西に「155キロ」も長すぎる理由…\n浜松・静岡・伊豆で文化も言葉も別世界な地図` | 3 xứ cổ (`遠江・駿河・伊豆`) + 3 con sông lớn chia cắt hành lang Tokaido |
| 28 | Trụ 1 | `地図で見ると「同じ緯度」なのに気候が真逆…\n新潟の大雪と東京の快晴を分ける2000mの壁` | `cross_section` dãy núi Echigo/Mikuni chặn khối mây ẩm biển Nhật Bản |
| 29 | Trụ 2 | `瀬戸大橋としまなみ海道と明石海峡…\n本州と四国になぜ「3本も」巨大な橋を架けたのか？` | Bản đồ 3 tuyến Honshu–Shikoku và cuộc chiến ngân sách lịch sử của 4 tỉnh Shikoku |
| 30 | Trụ 3 | `沖縄本島から東京より台湾の方が「半分以下」の距離…\n日本最西端・与那国島から見える水平線の秘密` | Bản đồ khoảng cách thực tế: Yonaguni → Đài Loan chỉ `111km` vs Yonaguni → Naha `509km`! |

---

## 5. Kịch Bản Mẫu Vàng Đã Chốt (`v4.1` — Công Thức `@nekosukizugi` `470,5K` × `@naruhodo_chiri` `1,5M` Quét Toàn Bộ `47都道府県`)

> **Nâng cấp `v4.1` (`date >= 2026-12-30` — `7` cảnh / `16` câu / `498` chữ / `643` mora ≈ `70,1s` ở `1.15x`, sửa dứt điểm lỗi `tunnel` `-300m` tràn khỏi thẻ `cross_section`, xóa ô vuông tofu `☒`, tách va chạm nhãn `ref_pier` / `東京タワー 333m`, tự co chữ trong `danger_circle`, khóa từ điển phát âm địa danh NHK & nhịp phanh `<= 25` chữ trước khi đổi lớp bản đồ)**:
> - Thay vì chỉ liệt kê rời rạc vài tỉnh khác tên thủ phủ dễ gây cãi vã `18 hay 19 tỉnh`, bản `V2` chốt chính xác **`19道県` (tính cả `北海道・札幌市`, trừ `東京都`)**, rồi tung cú lật bản đồ cực mạnh khiến cả nước Nhật phải dừng lại soi: **tại sao `九州7県` trùng tên `100%` tuyệt đối, trong khi `東北・中部・四国` lại lệch hàng loạt** — bóc tách trọn vẹn 3 tầng lịch sử (`郡名ルール` thời `廃藩置県` · dấu vết các phiên đối lập thời `戊辰戦争` · cuộc dời tỉnh lỵ `25km` của `栃木→宇都宮` và bến cảng mở cửa `神奈川・兵庫`).

- **`masthead` (2 dòng `<= 17` chữ/dòng)**: `県名と県庁所在地が違う「19道県」\nなぜ九州だけゼロなのか？`
- **16 câu chuẩn (`100% です・ます` + `>= 2` câu phanh nhịp `<= 25` chữ, `503` chữ / `643` mora ≈ `69,8s`)**:
  1. `47都道府県で県名と県庁所在地が違うのは、北海道を含め19道県あります。`
  2. `ところが日本地図を色分けすると、九州の7県だけは1つ残らず全員一致しています。`
  3. `なぜ地域でここまで偏ったのでしょうか。`
  4. `カギは明治4年の廃藩置県にあります。`
  5. `複数の藩を合併した県で1つの城下町を県名にすると、他の旧藩が猛反発しました。`
  6. `そこで明治政府は町の名ではなく、県庁がある「郡の名前」を県名に採用したのです。`
  7. `名古屋城は愛知郡にあったため愛知県、金沢の周辺は石川郡から石川県になりました。`
  8. `さらに地図で見逃せないのが、戊辰戦争との関係です。`
  9. `新政府と戦った仙台藩は宮城郡から宮城県へ、盛岡藩も岩手郡から岩手県に変わりました。`
  10. `一方、薩摩の鹿児島や肥前の佐賀など九州7県は城下町名が県名になりました。`
  11. `もちろん戦争と無関係な「引っ越し組」もあります。`
  12. `栃木県は最初の11年間、栃木町に県庁があり、後に北の宇都宮へ移りました。`
  13. `神奈川の横浜や兵庫の神戸は、開港場に近い宿場や港の名が残った例です。`
  14. `たった1枚の日本地図に、明治の合併と引っ越しの歴史がそのまま残っています。`
  15. `一致する28都府県と、名前の違う19道県。`
  16. `あなたの地元は一致する側と違う側のどちらに入っていますか？`
