# Video đã làm — repo news

Trang này để **không dựng trùng một chuyện hai lần**. Video trên GitHub được xoá sau khi chủ kênh đã lưu về máy (lần đầu:
26/11/2026), nhưng danh sách này luôn được giữ. Trước khi viết kịch bản hoặc nhận một chuyện mới, Claude đọc bảng của
loại mình đang làm (và lướt các loại khác): chuyện đã có thì báo chủ kênh trước, không tự làm lại. Mỗi video mới thêm
một dòng ở cuối bảng của loại đó, cùng lúc đẩy kịch bản đi dựng (cột cuối là tên kịch bản, đặt giữa hai dấu `).

Cùng một người thì được làm tiếp, cùng một chuyện thì không.

Tiêu đề mỗi bảng ghi số kênh của nó: `python tools/video_issue.py --story stories/<tên>.json` so số kênh trong tên phiếu với bảng chứa kịch bản, và dừng lại nếu khác (đăng nhầm kênh).

**Từ 16/12/2026: Chốt chính thức đủ 14/14 kênh vận hành tại kho này** (`1..14`; `CLAUDE.md` phần đầu & `docs/KENH-NHAT.md` của `japan-video-factory`). Kênh **`3`** được mở lại cho chủ đề **Cơ thể người & Não bộ** (`style: "jintai"`) và kênh **`11`** được mở lại cho chủ đề **Du lịch – Phương tiện & Thế giới** (`style: "tabi"`). Toàn bộ bảng lịch sử cũ (kể cả `Sao Nhật A — trước là Kênh 3`, `Review phim B — trước là Kênh 11` và `DA-LAM.md` bên kho lưu trữ `japan-remix-video-factory`) đều được giữ nguyên để tra cứu chống trùng đề tài trước khi lên kịch bản mới.

## Các bảng kênh vận hành (cập nhật 16/12/2026)

### Kênh 2 — Khoa học Vũ trụ & Trái Đất (từ 14/12/2026) (4 video)

Vũ trụ, tàu thăm dò, hành tinh & giả định sinh tồn Vũ trụ – Trái Đất (`もしもの地球・宇宙の衝撃科学`), khung `kagaku`: video `.mp4` mô phỏng 30fps + `video:nasa:...` & ảnh 4K Public Domain (`nasa:...`, ESO) lộ 100% không khung che + dải thông số mảnh sát đáy. Đọc thêm bảng `Khoa học vũ trụ — trước là Kênh 4 (ĐÃ DỪNG)` bên dưới để không lặp đề tài.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/12/2026 | 昭和52年に旅立った「ボイジャー1号」が人類初の“1光日”の彼方で起こした奇跡 | Tàu Voyager 1 phóng năm Shōwa 52 chạm cột mốc 1 ngày ánh sáng (25,9 tỷ km), phục hồi tín hiệu kỳ diệu tháng 12/2026 và mang đĩa vàng ghi tiếng sáo Shakuhachi cùng lời chào tiếng Nhật bay mãi giữa vũ trụ | #225 | `2026-12-14-voyager-1koujitsu` |
| 15/12/2026 | 土星の氷の衛星「エンケラドゥス」から宇宙へ噴き出す“巨大な海の柱”と生命の証拠 | Vệ tinh băng Enceladus của Sao Thổ phun cột nước biển khổng lồ vào vũ trụ, nhóm ĐH Tokyo chứng minh mạch nước nóng >90°C dưới đáy biển và phát hiện phốt-pho nồng độ cao cho sự sống | #233 | `2026-12-15-enceladus-umi` |
| 16/12/2026 | もし月が地球に落ちてきたら…衝突する前に空の上で砕け散る“衝撃の結末” | Giả định Mặt Trăng rơi về Trái Đất: sóng thần 1.000m ập vào vịnh Tokyo 2 lần/ngày, núi lửa Phú Sĩ phun trào, Mặt Trăng vỡ vụn ngay trên không trung ở giới hạn Roche 18.000km (thấp hơn vệ tinh thời tiết Himawari) tạo vành đai như Sao Thổ kèm mưa thiên thạch hàng thế kỷ, và sự thật Mặt Trăng đang rời xa 3,8cm/năm bằng tốc độ mọc móng tay | #246 | `2026-12-16-tsuki-rakka-roche` |
| 16/12/2026 | もし太陽が突然消えたら…8分20秒後の東京を襲う“衝撃の結末” | Giả định Mặt Trời đột ngột biến mất: 8 phút 20 giây Mặt Trời ảo vẫn sáng trên bầu trời Tokyo, Trái Đất đứt dây lực hấp dẫn lao thẳng vào vũ trụ với tốc độ 30km/s, sau 1 năm vịnh Tokyo đóng băng ở -73°C, vài năm sau oxy và nitơ hóa tuyết ở -200°C nhưng sự sống vẫn tồn tại hàng trăm triệu năm quanh miệng phun thủy nhiệt đáy biển sâu | #248 | `2026-12-16-taiyou-shoumetsu-8pun` |
| 17/12/2026 | もし地球から「酸素」がたった5秒だけ消えたら…息を止めても東京の街が崩れ落ちる衝撃の結末 | Giả định sinh tồn Trái Đất: nếu oxy biến mất đúng 5 giây — nín thở vẫn không thoát vì bầu trời Tokyo sập tối đen giữa ban ngày, các tòa nhà bê tông hóa bụi trắng sụp đổ, áp suất tụt 21% làm buốt màng nhĩ, lớp vỏ Trái Đất chứa 46% oxy tan rã dưới chân, và sự thật hơn một nửa lượng oxy chúng ta thở do sinh vật phù du biển tạo ra | #260 | `2026-12-17-sanso-5byou-shoumetsu` |
| 18/12/2026 | もし地球から「海の水」がすべて消えたら…富士山より深い“1万1000メートルの大渓谷”が現れ人類が生き残れる日数 | Giả định toàn bộ nước biển biến mất khỏi Trái Đất: lộ ra đáy vực Mariana sâu 11.000m gấp gần 3 lần núi Phú Sĩ, mây mưa tắt hẳn sau vài ngày, rừng nhiệt đới bốc cháy và CO2 biến Trái Đất thành lò lửa như Sao Kim | #272 | `2026-12-18-umi-shoumetsu-11000m` |
| 19/12/2026 | もし地球の「磁場」が突然消えたら…東京の夜空にオーロラが輝く直後、人工衛星も電力網も焼き切れる太陽風の恐怖 | Giả định từ trường Trái Đất biến mất: cực quang rực sáng ngay trên bầu trời đêm Tokyo nhưng gió Mặt Trời tốc độ 400km/s bắn trực diện đánh sập vệ tinh GPS, lưới điện và thổi bay khí quyển như Sao Hỏa | #284 | `2026-12-19-jiba-shoumetsu-aurora-tokyo` |
| 20/12/2026 | 6年・52億キロの旅から地球へ帰還した日本の「はやぶさ2」…小惑星リュウグウの砂から見つかった“生命の設計図”の衝撃 | Kỳ tích tàu thăm dò Hayabusa2 của JAXA Nhật Bản: hành trình 5,2 tỷ km bắn đạn đồng tạo hố trên tiểu hành tinh Ryugu, mang 5,4g cát đen nguyên thủy về Trái Đất và phát hiện hơn 20 loại axit amin cùng phân tử RNA uracil | #296 | `2026-12-20-hayabusa2-ryugu-seimei` |
| 21/12/2026 | もし地球の「重力」がたった2倍になったら…体重120キロの世界で高層ビルが軋み、鳥も飛行機も空から落ちる衝撃の結末 | Giả định trọng lực Trái Đất tăng gấp đôi (2G): người 60kg nặng thành 120kg khiến tim quá tải, máy bay dân dụng và chim mất lực nâng rơi xuống, cây cổ thụ gãy gục và Mặt Trăng bị kéo sát quỹ đạo | #308 | `2026-12-21-juuryoku-2bai-chikyuu` |
| 22/12/2026 | もし直径1キロの小惑星が「東京湾」に落ちたら…衝突0.1秒後から日本を襲う衝撃のタイムライン | Giả định thiên thạch đường kính 1km lao xuống Vịnh Tokyo với tốc độ 20km/s (Kênh 2 v2.0 Full-Bleed 9:16): chớp nhiệt Mặt Trời thứ 2 ở 0.1 giây, nước Vịnh Tokyo bốc hơi thành hố 15km ở 3 giây, động đất M7.8 và sóng xung kích 300m/s ở 15-45 giây, sóng thần 100m và mưa đá lửa trên bầu trời núi Phú Sĩ ở 3-30 phút, mùa đông va chạm sau 1 tháng và phòng vệ hành tinh DART | #321 | `2026-12-22-shouwakusei-1km-tokyowan` |
| 20/12/2026 | もし富士山が現代に噴火したら…3時間後の東京を襲う「ガラスの灰」と都市麻痺の衝撃タイムライン | Giả định khoa học núi Phú Sĩ phun trào thời hiện đại: tro núi lửa thực chất là mảnh thủy tinh sắc nhọn theo gió Tây bay tới Tokyo sau 3 giờ, chỉ dày 0,5mm đã làm tê liệt đường sắt, mưa xuống làm chập lưới điện và tắc hệ thống lọc nước thủ đô | #334 | `2026-12-23-kenh02-fujisan-garasu-hai` |
| 20/12/2026 | もし真冬の東京を突然「マイナス50度」の極寒波が襲ったら…1時間後から始まる首都凍結の衝撃タイムライン | Giả định khoa học cực xoáy Bắc Cực tràn xuống làm nhiệt độ Tokyo tụt xuống -50°C: sau 1 giờ ray tàu và dây điện đóng băng tê liệt giao thông, sau 3 giờ hàng triệu ống nước chung cư nổ vỡ do băng nở 9% thể tích, sau 12 giờ lưới điện sập giữa đêm khiến nhà khung kính tụt xuống -20°C và quy tắc gom cả nhà vào 1 phòng nhỏ giữ nhiệt sống sót | #348 | `2026-12-24-kenh02-tokyo-minus50do` |
| 21/12/2026 | もし地球の「自転」がたった1秒だけピタッと止まったら…時速1400キロで東へ吹き飛ぶ東京の衝撃タイムライン | Giả định khoa học Trái Đất đột ngột dừng tự quay đúng 1 giây: mặt đất Tokyo đang quay về hướng Đông với vận tốc ~1.400 km/h (Mach 1.1) phanh gấp khiến vạn vật, tàu Shinkansen, khối khí quyển và nước biển Thái Bình Dương văng ngang siêu thanh, núi lửa phun trào dây chuyền và đại dương dồn về hai cực | #362 | `2026-12-25-kenh02-chikyuu-jiten-1byou-teishi-tokyo` |
| 26/12/2026 | もし観測史上最大の「巨大太陽フレア」が地球を直撃したら…8分後に始まる東京大停電と通信崩壊の衝撃タイムライン | Giả định siêu bão Mặt Trời cấp Carrington bắn trực diện vào Trái Đất hiện đại: 8 phút sau tia X làm đứt sóng vô tuyến hàng không, 1 giờ sau GPS lệch hàng chục mét, 18 giờ sau mây plasma đánh cháy máy biến áp cao thế khiến vùng thủ đô Tokyo mất điện diện rộng dưới bầu trời cực quang đỏ rực | #376 | `2026-12-26-kenh02-kyodai-taiyou-flare-tokyo-teiden` |
| 27/12/2026 | もし今「南海トラフ巨大地震」が発生したら…3分後の大津波と400キロ離れた東京の超高層ビルを揺さぶる衝撃タイムライン | Giả định khoa học siêu động đất Rãnh Nankai M9.1 tác động tới vùng thủ đô Tokyo cách tâm chấn 500km: sóng dao động chu kỳ dài 長周期地震動 cộng hưởng làm các tòa cao ốc 40–50 tầng và chung cư tháp ở Tokyo lắc ngang hàng mét suốt hơn 10 phút, thang máy kẹt diện rộng, hàng triệu người kẹt đường về nhà 帰宅困難者 và đứt gãy chuỗi cung ứng Thái Bình Dương | #390 | `2026-12-27-kenh02-nankai-trough-tokyo-choushuuki` |
| 28/12/2026 | 偶然にしては出来すぎている…NASAも完全には説明できない「月」に隠された3つの異常な一致 | 3 sự trùng hợp vật lý kỳ dị của Mặt Trăng khiến giới thiên văn kinh ngạc: đường kính nhỏ hơn Mặt Trời đúng 400 lần và ở gần Trái Đất hơn đúng 400 lần tạo nhật thực toàn phần khớp từng milimet, kích thước lớn bất thường khóa chặt một mặt về Trái Đất và chấn động tàu Apollo 12 làm Mặt Trăng ngân vang suốt 3 giờ | #404 | `2026-12-28-kenh02-tsuki-400bai-3tsu-no-nazo` |
| 29/12/2026 | 原爆の核をマイナスドライバー1本で支え、わずか0.1秒滑った禁断の実験「デーモン・コア」と7人を救った白いチョーク | Thí nghiệm hạt nhân tử thần Demon Core năm 1946 tại Los Alamos: nhà vật lý Louis Slotin dùng 1 chiếc tua-vít dẹt cầm tay trần đỡ vòm Beryllium trên lõi Plutonium 6,2kg, cú trượt 0,1 giây phát chớp xanh 21 Sievert không tiếng nổ và hành động cầm phấn trắng vẽ vị trí bàn chân cứu mạng 7 đồng nghiệp | #418 | `2026-12-29-kenh02-demon-core-driver-01byou` |

### Kênh 3 — Cơ thể người & Não bộ (từ 16/12/2026) (0 video)

3 trụ Phản xạ cơ thể kỳ lạ tự thử được ngay (`体の不思議チェック`), Bí ẩn Não bộ – Giấc ngủ – Giác quan (`脳と睡眠の謎`) & Giới hạn sinh học cơ thể người (`人体の衝撃科学`), khung `jintai` (`news/render.py` + `tools/kiroku_zu.py` `"kind": "jintai"`): Hook `0.0 s` 100% Video `.mp4` chuyển động + tiêu đề `MPLUS1p-Black` xanh ngọc sinh học `#4ff0c8` trên nền `jintai_shade` + sơ đồ lâm sàng `jintai_zu` khóa `1:1` + vòng ngắm sinh trắc `"jintai"` & thẻ `【人体データ】` (0% trùng thực phẩm siêu thị K9, 0% tâm lý giao tiếp K13, 0% động vật K4).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 20/12/2026 | 頭痛にも腰痛にも効く1粒の「痛み止め」…なぜ薬は体の“痛い場所”がわかるのか？人体の裏カラクリ | Giải mã cơ chế sinh học cơ thể người: viên thuốc giảm đau không hề biết chỗ nào đang đau mà đi khắp mạch máu toàn thân khóa enzyme tạo chất báo đau プロスタグランジン, đồng thời làm mỏng luôn lớp nhầy bảo vệ dạ dày nên bắt buộc phải uống sau ăn kèm nhiều nước | #333 | `2026-12-23-kenh03-itamidome-karakuri` |
| 20/12/2026 | なぜお風呂に長く入ると「指先だけ」がシワシワになるのか？ふやけたのではなく脳が命令した“滑り止めタイヤ”の秘密 | Giải mã sinh học cơ thể người: ngón tay nhăn nheo khi ngâm bồn tắm lâu không phải do da ngấm nước trương phồng (người bị tổn thương dây thần kinh bàn tay ngâm nước nóng bao lâu ngón tay vẫn phẳng lì), mà do hệ thần kinh giao cảm chủ động co mạch máu tạo rãnh thoát nước như gai lốp xe giúp cầm nắm vật ướt không trượt | #347 | `2026-12-24-kenh03-ofuro-yubisaki-shiwa` |
| 21/12/2026 | 寝入りばなに突然体が「ビクッ！」と跳ねて落ちる感覚の正体…脳が“死の危険”と勘違いした0.1秒の緊急指令 | Giải mã sinh lý giấc ngủ & não bộ (入眠時ジャーキング): hơn 70% người trưởng thành khỏe mạnh từng giật bắn mình lúc thiu thiu ngủ vì cơ bắp thả lỏng quá nhanh trong khi thân não (脳幹) còn nửa tỉnh tưởng cơ thể đang rơi từ trên cây/vách đá, lập tức phóng xung điện 0,1 giây kèm giấc mơ hụt chân cầu thang để giữ mạng | #361 | `2026-12-25-kenh03-neru-bikutto-ochiru-jerking` |
| 26/12/2026 | なぜ録音した「自分の声」を聞くとあんなに気持ち悪く感じるのか？頭蓋骨が作り出していた「2つの声」の衝撃カラクリ | Giải mã cơ chế thính giác khiến ai nghe giọng ghi âm của mình cũng thấy ngượng: bình thường ta nghe tổng hợp sóng âm không khí (気導音) cộng hưởng với rung động xương sọ (骨伝導) làm âm trầm dày hơn, còn micro chỉ thu sóng âm không khí vốn là giọng tự nhiên mà mọi người xung quanh vẫn nghe hằng ngày | #375 | `2026-12-26-kenh03-rokuga-jibun-koe-kimoi-kotsudendou` |
| 27/12/2026 | 寒くもないのに「感動する音楽」を聴くと鳥肌が立つのはなぜ？毛を失った人体の皮膚に残された“300万年前の防衛スイッチ” | Giải mã sinh học cơ thể người & não bộ: hiện tượng nổi da gà 鳥肌 khi nghe bản nhạc xúc động thực chất do cơ dựng lông 立毛筋 dài 1mm ở từng lỗ chân lông tự động co rút — di sản 3 triệu năm trước giúp tổ tiên giữ ấm và xù lông dọa thú dữ — nay vẫn nối dây với hệ thưởng não bộ phóng dopamine ở người có bó sợi thần kinh nối vùng thính giác với vùng cảm xúc dày đặc | #389 | `2026-12-27-kenh03-kandou-ongaku-torihada-ritsumoukin` |
| 28/12/2026 | 親指と小指をくっつけるだけで判明…日本人の「約15%」からすでに消えている謎の筋肉チェック | Bài tự kiểm tra sinh học 3 giây ngay trên cổ tay: chạm đầu ngón cái vào ngón út và gập nhẹ cổ tay để xem sợi gân cơ gan tay dài 長掌筋 từ thời tổ tiên leo cây đã tiến hóa biến mất ở khoảng 15% người Nhật nhưng lực nắm không giảm 1% nào và còn được y học dùng làm gân dự phòng phẫu thuật | #403 | `2026-12-28-kenh03-tekubi-choushoukin-15percent-shinka` |
| 29/12/2026 | 布団に入って3分で寝落ちするのは快眠ではなく脳の「気絶」…睡眠医学が警告する墜落睡眠と男女の睡眠負債 | Giải mã y học giấc ngủ & não bộ: vừa đặt lưng 3 phút đã ngất đi không phải ngủ ngon mà là hiện tượng 墜落睡眠 do chất gây ngủ Adenosine tràn ngưỡng trước khi thần kinh phó giao cảm kịp hạ nhịp tim, kèm nghịch lý não phụ nữ Nhật cần ngủ nhiều hơn nam 20 phút nhưng thực tế ngủ ít hơn 13 phút | #417 | `2026-12-29-kenh03-3pun-neochi-nou-kizetsu` |

#### Sao Nhật A — trước là Kênh 3 (ĐÃ DỪNG 14/12/2026, không ghi video mới vào đây) (2 video)

Chỉ giữ lại để tra chống trùng lịch sử.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 13/12/2026 | 梅宮辰夫と娘アンナ、父の墓前の結婚報告 | Umemiya Tatsuo cả đời phản đối người yêu của con gái ("Haga là cây cầu mục"), mất năm 2019 khi hai bố con chưa làm hòa; 2024 Anna ung thư vú giai đoạn 3, ra mộ bố ngày giỗ; 2025 cưới người chồng sau 10 ngày quen và dẫn anh ra mộ bố báo hỷ (kịch bản chủ kênh viết, ảnh tự tìm) | #211 | `2026-12-13-umemiya-anna` |
| 14/12/2026 | 岡江久美子さんが亡くなって6年、夫・大和田獏の今 | 6 năm sau khi Okae Kumiko mất vì Covid (4/2020): tin nhắn cuối "非常に不安だ", Owada Baku chỉ được nhìn mặt vợ qua lớp nhựa trong ("お前は、死んでもきれいだな"), ôm tro cốt vợ về nhà; 2023 nói "深い穴"; nay 75 tuổi đứng bếp thay vợ, đăng món ăn lên Instagram (kịch bản Claude viết, chủ kênh duyệt, ảnh tự tìm) | #215 | `2026-12-14-okae-owada` |

### Kênh 4 — Động vật & Sinh vật Biển sâu (từ 15/12/2026) (2 video)

Giải mã sự thật hài hước & sinh tồn của Động vật hoang dã & Sinh vật biển (`おもしろ動物・深海の裏生態`), giọng trầm `青山龍星` đọc văn nói bình dân (`実はコイツら…`) + câu cà khịa Kansai chữ Vàng, khung `yasei` (`news/yasei.py`): nền đen `#000000` + khung Video `1080×1020` ở giữa (`85–95%+` Video `.mp4` từ Commons/NOAA, Hook `0.0 s` 100% Video) + chữ tròn Trắng trên / Vàng dưới. Đọc thêm bảng `Sinh vật kỳ lạ — trước là Kênh 13 (ĐÃ DỪNG)` bên dưới để không lặp 2 loài đã dựng (`クマムシ` #208, `ウーパールーパー` #213).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 15/12/2026 | なんでラッコは寝る時わざわざ手を繋いで浮いてるん？あざと可愛い裏の必死すぎる生態 | Giải mã sự thật sinh tồn hài hước của rái cá biển (ラッコ): nắm tay và quấn rong biển để khỏi trôi mất, xoa má ép khí chống chết cóng với 800 triệu sợi lông, túi dưới nách cất đá riêng, ăn 25% cơ thể mỗi ngày và chỉ còn 2 cá thể ở thủy cung Toba | #245 | `2026-12-15-rakko-ura-seitai` |
| 16/12/2026 | なんでタコは心臓が3つもあって足が8本バラバラに動くん？ほぼ地球外生命体すぎる裏生態 | Giải mã sinh thái kỳ dị của bạch tuộc (タコ): 3 quả tim và máu xanh đồng, 2/3 hệ thần kinh nằm ở 8 xúc tu tự nếm và làm việc độc lập, chui lọt khe đồng 500 yên, ngụy trang màu sắc lẫn gai nhám trong 0,2 giây và bạch tuộc mẹ nhịn ăn thổi nước chăm trứng đến hết đời | #249 | `2026-12-16-tako-ura-seitai` |
| 17/12/2026 | なんでシャチは可愛い白黒模様やのにサメまで狩るん？海の最強王者がガチのマザコンすぎる裏生態 | Giải mã sinh thái ngược đời của cá voi sát thủ (シャチ): lật ngửa cá mập trắng lớn để săn mồi, phối hợp quẫy đuôi tạo sóng đánh trôi hải cẩu trên băng, ngủ nửa não mở một mắt, nhưng sống theo xã hội mẫu hệ nơi cá đực dài 8m nặng 6 tấn cả đời bơi bám đuôi mẹ được mẹ chia cá hồi cho ăn, và tụ hội mỗi mùa xuân ngoài khơi Shiretoko Hokkaido | #261 | `2026-12-17-shachi-ura-seitai` |
| 18/12/2026 | なんでペンギンはよちよち歩きで可愛い顔して仲間を氷の崖から押すん？南極の紳士が実は腹黒すぎる裏生態 | Giải mã sinh thái ngược đời của chim cánh cụt: chen chúc mép băng chờ con đầu tiên nhảy xuống thử xem có hải cẩu báo rình không, lén ăn cắp sỏi làm tổ ngay sau lưng hàng xóm và đôi chân thực chất dài ngoẵng đang ngồi xổm trong lớp mỡ | #273 | `2026-12-18-penguin-ura-seitai` |
| 19/12/2026 | なんでマンボウは「ジャンプした衝撃で死ぬ」ってデマまで広まったん？実は3億個の卵を産んで深海800mへ潜るタフすぎる裏生態 | Giải oan cho cá mặt trăng マンボウ: tin đồn yếu ớt nhảy đập nước chết là hoàn toàn sai, thực chất nặng hơn 2 tấn lặn sâu 800m dưới biển lạnh săn sứa, nhảy vọt lên không để rũ ký sinh trùng và đẻ tới 300 triệu trứng một lần | #285 | `2026-12-19-manbou-ura-seitai` |
| 20/12/2026 | なんでイルカは癒やし系の笑顔やのに一生眠らずに泳ぎ続けられるん？可愛い顔してフグを突っついて遊ぶヤバすぎる裏生態 | Giải mã sinh thái cá heo イルカ: tắt nghỉ từng nửa bán cầu não để vừa ngủ vừa ngoi lên thở suốt đời, chuyền nhau cá nóc để rỉa chút độc tố tetrodotoxin giải trí và gọi tên riêng của từng con bằng tiếng huýt sáo độc nhất | #297 | `2026-12-20-iruka-ura-seitai` |
| 21/12/2026 | なんでクラゲは脳みそも心臓もないのに5億年も絶滅せえへんの？死ぬ直前に赤ちゃんへ若返る「ベニクラゲ」の裏生態 | Giải mã sinh thái sứa クラゲ: 95% cơ thể là nước không não không tim vẫn tồn tại 500 triệu năm, đặc biệt loài sứa đỏ ベニクラゲ ở vùng biển Nhật Bản khi già yếu tự biến ngược tế bào về ấu trùng polyp để sống lại vòng đời mới | #309 | `2026-12-21-kurage-furoufushi-seitai` |
| 20/12/2026 | なんで日本のミツバチは最強のオオスズメバチを「毒針ゼロ」で撃退できるん？生死を分ける“47度のサウナ団子”が凄すぎる | Giải mã sinh thái ong mật bản địa Nhật Bản ニホンミツバチ đối đầu ong bắp cày khổng lồ オオスズメバチ: dụ ong trinh sát vào sâu trong tổ rồi 500 con bu kín rung cơ ngực tạo cầu nhiệt đúng 47°C — hơn giới hạn chết của ong bắp cày (46°C) đúng 1 độ và sát ngưỡng chịu đựng của chính ong mật (48°C) | #332 | `2026-12-23-kenh04-oosuzumebachi-47do` |
| 20/12/2026 | なんで日本のカラスはあんなに頭がキレるん？人間の顔を5年も覚えて信号待ちの車にクルミを割らせるヤバすぎる裏生態 | Giải mã trí thông minh đáng sợ của loài quạ Nhật Bản カラス: não tương đương trẻ 7 tuổi, đặt quả óc chó xuống đúng vệt bánh xe ô tô rồi đợi đèn đỏ bật lên mới đi bộ ra nhặt ăn, nhớ chính xác khuôn mặt người từng đuổi tổ suốt 5 năm truyền tin cho cả đàn và lấy móc áo kim loại uốn tổ chống bão | #346 | `2026-12-24-kenh04-karasu-atama-kireru` |
| 21/12/2026 | なんでナマケモノは1日20時間も木の上で寝てるくせに「トイレの時だけ」命がけで地面へ降りてくるん？体重の3割が減るヤバすぎる裏生態 | Giải mã sinh thái ngược đời của loài lười ナマケモノ: ở trên cây gần như bất tử nhưng cứ 1 tuần 1 lần lại bò xuống đất đi vệ sinh làm giảm tới 30% trọng lượng cơ thể (hơn một nửa số ca tử vong do báo đốm/đại bàng săn mồi xảy ra lúc này) để nuôi bướm đêm ナマケモノガ trồng rêu xanh ngụy trang kiêm lương khô trên lưng và bón phân trả ơn cây chủ | #360 | `2026-12-25-kenh04-namakemono-toire-inochigake` |
| 26/12/2026 | なんでハシビロコウは数時間も「置物みたいにピクリとも動かん」くせに、人間にだけ深々とお辞儀するん？見た目と違いすぎる裏生態 | Giải mã sinh thái ngược đời của chim mỏ giày ハシビロコウ: đứng bất động hàng giờ giữa đầm lầy rình cá phổi ハイギョ ngoi lên thở rồi lao bổ trong 0,2 giây (đôi khi đớp nhầm cả cành cây), nhưng gặp nhân viên chăm sóc lại cúi đầu chào và gõ mỏ クラッタリング cực kỳ lễ phép | #374 | `2026-12-26-kenh04-hashibirokou-ugokanai-ura-seitai` |
| 27/12/2026 | なんでコアラは1日22時間も木の上で寝てるん？猛毒のユーカリを食べるために「脳みそまでツルツルに省エネ化」したヤバすぎる裏生態 | Giải mã sinh thái sinh tồn khắc nghiệt của gấu túi Koala コアラ: ngủ tới 22 tiếng/ngày và não nhẵn lì để tiết kiệm năng lượng vì ăn lá bạch đàn ユーカリ chứa kịch độc xyanua, mang ruột tịt 盲腸 dài tới 2m trong cơ thể 70cm để lên men khử độc, con non phải ăn chất nhầy 'pap' từ mẹ để nhận vi khuẩn đường ruột và con đực mùa sinh sản gầm trầm như quái thú | #388 | `2026-12-27-kenh04-koala-22jikan-moudo-yukari-seitai` |
| 28/12/2026 | 優雅に見えるフラミンゴは生まれつき灰色やのに、子育てで「真っ赤なミルク」を吐き出して親まで白くなる衝撃の裏生態 | Giải mã sinh thái ngược đời của chim hồng hạc フラミンゴ: mới nở lông xám trắng chỉ nhờ ăn tảo đỏ mới nhuộm hồng cơ thể, cả chim bố lẫn chim mẹ tiết sữa diều màu đỏ tươi như máu nuôi con đến mức lông bố mẹ bạc trắng và khóa khớp cổ chân ngủ đứng 1 chân tốn 0 sức cơ | #402 | `2026-12-28-kenh04-flamingo-akai-milk-ura-seitai` |
| 29/12/2026 | 豆大福みたいで可愛い北海道のシマエナガ、体重8グラムの羽毛の下は親指サイズで空中体当たりまでする衝撃の裏生態 | Giải mã sinh thái ngược đời của chim sẻ ngô đuôi dài Hokkaido シマエナガ: nặng chỉ 8g bằng 8 đồng 1 yên xù lông gấp đôi ở -20°C nhưng mùa hè thon bằng ngón cái, săn sâu nhện ăn thịt, tông cánh không chiến giữ lãnh thổ, lót 2.000 chiếc lông vũ và thời thơ ấu mặt gấu trúc mè đen | #416 | `2026-12-29-kenh04-shimaenaga-8g-minus20do-seitai` |

#### 昭和の物語 — trước là Kênh 4 (ĐÃ DỪNG 15/12/2026, không ghi video mới vào đây) (2 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/12/2026 | 「骨にしてから世間に知らせろ」寅さん・渥美清が妻に託した最後の願い | Atsumi Kiyoshi (Tora-san) giấu bệnh ung thư đóng trọn tập 48, dặn vợ Masako hỏa táng thành tro cốt rồi mới báo tin sau 3 ngày, bia mộ ở Shinjuku chỉ khắc tên thật Tadokoro Yasuo | #218 | `2026-12-14-atsumi-kiyoshi` |
| 15/12/2026 | 48歳で全財産を失い、裏庭の小屋から世界中の食卓を変えた安藤百福の執念 | Andō Momofuku trắng tay ở tuổi 48, dựng căn chòi gỗ 3 tsubo sau vườn nhà ở Ikeda thức trắng 1 năm phát minh mì ăn liền Chicken Ramen từ chảo tempura của vợ, 61 tuổi tạo Cup Noodles và 95 tuổi làm mì vũ trụ | #234 | `2026-12-15-ando-momofuku` |

#### Khoa học vũ trụ — trước là Kênh 4 (ĐÃ DỪNG 14/12/2026, không ghi video mới vào đây) (3 video)

Bản thử đã làm (không lặp lại): `2026-12-11-thu-uchu-taiyo-nashi` (Trái Đất văng khỏi lực hút Mặt Trời).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 09/12/2026 | 地球そっくりの青い惑星に降る、溶けたガラスの雨（HD 189733b） | Hành tinh HD 189733b: xanh như Trái Đất nhìn từ xa, cách 64 năm ánh sáng, mưa thủy tinh nóng chảy bay ngang | #199 | `2026-12-09-hd189733b` |
| 13/12/2026 | もし宇宙服を着て木星に飛び込んだら | Nhảy vào sao Mộc trong bộ đồ phi hành gia: mây amoniac, sét, hydro kim loại lỏng | #207 | `2026-12-13-mokusei-dive` |
| 14/12/2026 | もし地球の回転が止まったら | Nếu Trái Đất ngừng quay: gió vượt tốc độ âm thanh, một ngày dài một năm, biển dồn về hai cực | #216 | `2026-12-14-jiten-teishi` |

### Kênh 5 — Quy luật ngầm Xã hội & Tiền bạc (từ 15/12/2026) (1 video)

Châm biếm phân hóa giàu nghèo, cơ chế thuế/tài sản & quy luật ngầm công sở Nhật (`社会の裏ルール`, theo mẫu `makotosan1.2`, bỏ đoạn bán khóa học cuối bài): tranh manga châm biếm 2D Nhật Bản (`日本風刺漫画・アニメ塗り`, bối cảnh & nhân vật Nhật 100%, khóa mẫu `stories/media/library/ura-style/`, cấm nét biếm họa phương Tây) full `9:16` + chữ Mincho trắng/đỏ/hộp đen phát sáng giữa ngực (`news/ura.py`, khung `ura`).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 16/12/2026 | なぜ真面目に残業する人ほど一生お金が残らないのか？会社も学校も絶対に教えない「給与と税金」の裏ルール | Châm biếm quy luật ngầm lương & thuế: người làm công tăng ca bị khấu trừ thuế/bảo hiểm xã hội ngay tại nguồn (xô thủng đáy), sự đối lập thứ tự trừ tiền giữa người làm công và người nắm tài sản, lý do trường học không dạy và tâm lý đám đông kéo chân nhau nơi công sở Nhật | #250 | `2026-12-16-ura-kyuyo-zeikin` |
| 17/12/2026 | なぜ真面目に「銀行預金」を続ける人ほど静かに貧しくなるのか？誰も教えないインフレとお金の裏ルール | Châm biếm quy luật ngầm tiền bạc & lạm phát tại Nhật: vì sao con số trong sổ tiết kiệm không giảm nhưng sức mua gạo, điện, thực phẩm âm thầm bốc hơi 2–3 phần, cơ chế lạm phát như sắc thuế vô hình bào mòn tiền mặt trong khi tài sản tăng giá theo vật giá, và tâm lý đám đông công sở giữ nhau đứng yên trong tiền mặt | #262 | `2026-12-17-ura-chokin-infure` |
| 18/12/2026 | なぜ「35年住宅ローンでマイホーム」を買う人ほど会社を辞められなくなるのか？誰も教えない“負債と資産”の裏ルール | Châm biếm quy luật ngầm mua nhà trả góp 35 năm tại Nhật: biến nhân viên mẫn cán thành con tin không dám nghỉ việc của công ty, nhầm lẫn tiêu sản mất giá vùng ven với tài sản sinh dòng tiền | #274 | `2026-12-18-ura-35nen-jutaku-loan` |
| 19/12/2026 | なぜ「ポイント還元・セール」に飛びつく人ほど一生お金が貯まらないのか？企業が絶対に明かさない“お得という名の消費トラップ” | Châm biếm bẫy tích điểm và giảm giá tại Nhật: chi thêm 3.000 yên mua món đồ không cần chỉ để gom 50 điểm sắp hết hạn, cách các tập đoàn thiết kế vòng lặp tiêu dùng khiến ví tiền người làm công luôn cạn | #286 | `2026-12-19-ura-point-sale-wana` |
| 20/12/2026 | なぜ「年金さえ払えば老後は安心」と信じた人ほど65歳で絶望するのか？国が小さくしか書かない“目減りする年金”の裏ルール | Châm biếm quy luật ngầm lương hưu Nhật Bản: cơ chế マクロ経済スライド kìm mức tăng lương hưu thấp hơn lạm phát cùng thuế và phí bảo hiểm trừ thẳng vào lương hưu, buộc người chỉ có 1 nguồn thu phải làm việc tới năm 75 tuổi | #298 | `2026-12-20-ura-nenkin-65sai-zetsubou` |
| 21/12/2026 | なぜ貧しい人ほど「50円安い卵」のために30分並び、豊かな人は「時間」をお金で買うのか？一生開く“時給思考”の裏ルール | Châm biếm khoảng cách tư duy thời gian và tiền bạc: đổi 30 phút cuộc đời lấy 50 yên khuyến mãi rồi kiệt sức không còn thời gian học hỏi, trong khi người giàu dùng tiền mua lại thời gian để nhân giá trị bản thân | #310 | `2026-12-21-ura-100en-tamago-jikan` |
| 20/12/2026 | なぜ退職金が入った瞬間に銀行から「特別金利5％」の電話がかかってくるのか？窓口が絶対に言わない“セット販売”の裏ルール | Châm biếm quy luật ngầm tài chính ngân hàng Nhật Bản: gói tiết kiệm hưu trí lãi 5%/năm thực chất chỉ áp dụng đúng 3 tháng đầu, đi kèm điều kiện mua quỹ đầu tư 投資信託 thu phí mua vào 3% và phí quản lý hằng năm khiến tiền mồ hôi 40 năm làm việc bị bào mòn ngay từ ngày ký | #331 | `2026-12-23-kenh05-taishokukin-5percent` |
| 20/12/2026 | なぜ車のディーラーは「月々1万円台で新車に乗れる残クレ」をあんなに笑顔で勧めるのか？5年後に待つ“金利と精算”の裏ルール | Châm biếm quy luật ngầm hợp đồng mua ô tô trả góp khấu trừ giá trị còn lại 残価設定ローン (残クレ) tại Nhật: khách tưởng chỉ trả lãi phần vay nhưng thực tế lãi suất 4–5%/năm tính trên toàn bộ giá xe bao gồm cả phần giá trị treo lại cuối kỳ, sau 5 năm bị khóa số km và phạt nặng từng vết xước buộc phải ký tiếp xe mới | #345 | `2026-12-24-kenh05-zankure-shinsha-wana` |
| 21/12/2026 | なぜカード会社はポイントを配ってまで「月々定額のリボ払い」を勧めるのか？残高が減らない“年率15％”の裏ルール | Châm biếm quy luật ngầm thẻ tín dụng trả góp định mức リボ払い tại Nhật: tặng 5.000 điểm dụ khách chuyển sang trả cố định 1 vạn yên/tháng làm tê liệt cảm giác tiêu tiền, nhưng với lãi suất thực ~15%/năm khi dư nợ chạm 50 vạn yên thì 6.250 yên biến thành phí lãi và gốc chỉ giảm 3.750 yên, kèm cảnh báo kiểm tra nút 自動リボ | #359 | `2026-12-25-kenh05-ribobarai-15percent-karakuri` |
| 26/12/2026 | なぜ駅前の「保険の無料相談窓口」は何度相談してもタダなのか？絶対に言わない「販売手数料最大90％」の裏ルール | Châm biếm quy luật ngầm quầy tư vấn bảo hiểm miễn phí tại Nhật: khách được tư vấn 0 yên nhưng công ty bảo hiểm trả hoa hồng tới 50–90% phí năm đầu cho đại lý khiến gói bảo hiểm tích lũy/ngoại tệ phí cao dễ được khuyên mua dù người Nhật đã có bảo hiểm công 高額療養費制度 cực mạnh | #373 | `2026-12-26-kenh05-hoken-muryou-soudan-tesuuryou-ura` |
| 27/12/2026 | なぜ会社の「ボーナス」は明細を開けた瞬間に約3割も消えているのか？基本給を抑えて賞与で払う“会社と社会保険料”の裏ルール | Châm biếm quy luật ngầm tiền thưởng ボーナス công sở Nhật Bản: mức thưởng danh nghĩa nhiều tháng lương bị trừ thẳng gần 30% phí bảo hiểm xã hội và thuế thu nhập tại nguồn, trong khi doanh nghiệp dùng thưởng thay vì tăng lương cơ bản 基本給 để giảm chi phí làm thêm giờ, giảm lương nghỉ việc 退職金 và dễ cắt giảm ngay khi kinh doanh đi xuống | #387 | `2026-12-27-kenh05-bonus-tedori-3wari-shakaihoken-ura` |
| 28/12/2026 | 客が1人も入っていないのに10年以上絶対に潰れない「街の小さな洋品店」の裏の収支表 | Bóc trần bảng thu chi ngầm của những tiệm quần áo cũ trước nhà ga không bóng khách suốt 10 năm vẫn không đóng cửa (クロメン｜裏マネー学): tòa nhà tự sở hữu trả hết nợ 40 năm tốn 0 yên tiền thuê, hợp đồng đồng phục trường học bệnh viện ngoài quầy thu 1.000 vạn yên/năm và cho thuê tầng 2–3 hưởng 80 vạn yên/tháng kèm ưu đãi thuế đất | #401 | `2026-12-28-kenh05-kyaku-zero-youhinten-10nen-tsuburenai` |
| 29/12/2026 | なぜ小さな会社の社長は新車ではなく「4年落ち」で1500万円のGクラスを買うのか？走る金庫の裏計算と帳簿1円の罠 | Bóc trần bài toán tài sản & thuế của giới chủ doanh nghiệp nhỏ Nhật Bản (クロメン｜裏マネー学): mua xe cũ trên 3 năm 10 tháng đầu năm tài chính để khấu trừ trọn 1.500 vạn yên giữ lại 500 vạn yên tiền thuế, bán lại 1.300 vạn yên như két sắt di động và đòn hóa giải bẫy sổ sách 1 yên thu thuế ngược 400 vạn yên | #415 | `2026-12-29-kenh05-shachou-4nenochi-gclass-1500man` |

#### Cổ tích & Truyền thuyết — trước là Kênh 5 (ĐÃ DỪNG 15/12/2026, không ghi video mới vào đây) (2 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/12/2026 | 「そなたの首をチョンと切るぞ」童謡『てるてる坊主』から消された3番の歌詞と本当の由来 | Lời 3 bị xóa khỏi sách giáo khoa của đồng dao Teru Teru Bōzu (1921), truyền thuyết nhà sư cầu nắng và lý do không được vẽ mặt búp bê cầu nắng từ đầu | #226 | `2026-12-14-teruteru-bozu-3ban` |
| 15/12/2026 | 「行きはよいよい帰りは怖い」童謡『通りゃんせ』に隠された江戸の関所と7歳の子どもの真実 | Bí ẩn câu hát 'Lúc đi dễ dàng, lúc về đáng sợ' trong đồng dao Tōryanse: đền Miyoshino nằm trong thành Kawagoe bị lính gác xét hỏi mật thám lượt về và nỗi đau cha mẹ nghèo gửi con 7 tuổi đi ở đợ | #235 | `2026-12-15-tooryanse-ura` |


### Kênh 6 — Hoài niệm Shōwa & Bong Bóng (trước 19/12/2026: Thế chiến 2)

Hồ sơ góc khuất Thế chiến 2 & Thời Shōwa (`1930–1975`), nhịp nhanh gọn `62–66 giây`, mở hình tư liệu ngay từ `0.0s` (không để bìa đen tĩnh 5 giây): phim tư liệu Public Domain (`video:` Commons / US National Archives) + bản đồ chiến sự (`tools/kiroku_zu.py`) + ảnh tư liệu thật, khung `kiroku`. Một sự kiện chỉ kể một lần.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 09/12/2026 | 西南戦争：なぜ英雄・西郷隆盛は賊軍の将となったのか | Chiến tranh Tây Nam 1877: Saigō Takamori cầm quân chống chính phủ Minh Trị | #198 | `2026-12-09-seinan-senso` |
| 11/12/2026 | 世界最大の戦艦は、なぜわずか2時間で沈んだのか | Thiết giáp hạm Yamato: đóng bí mật ở Kure, 7/4/1945 bị 380 máy bay Mỹ đánh chìm trong 2 giờ | #203 | `2026-12-11-senkan-yamato` |
| 13/12/2026 | 八甲田雪中行軍：なぜ199人が死に、もう一隊は全員生還したのか | Hành quân trên tuyết Hakkōda 1/1902: 199 người chết ở đội Aomori, đội Hirosaki về đủ cả | #210 | `2026-12-13-hakkoda-setchu` |
| 14/12/2026 | ミッドウェー海戦：日本海軍はなぜ1日で空母4隻を失ったのか | Trận Midway 6/1942: bức điện giả 'AF thiếu nước ngọt', Nhật mất 4 tàu sân bay trong một ngày | #212 | `2026-12-14-midway` |
| 14/12/2026 | 原爆投下の第一候補だった「京都」を、土壇場でリストから消させた男の正体 | Bộ trưởng Chiến tranh Mỹ Henry Stimson 3 lần bác bỏ danh sách mục tiêu và thuyết phục Tổng thống Truman gạch tên Kyoto khỏi mục tiêu ném bom nguyên tử số 1 chỉ 12 ngày trước Hiroshima | #220 | `2026-12-14-kyoto-genbaku-kaihi` |
| 15/12/2026 | 5200人を1人も死なせずに救出した太平洋戦争の奇跡「キスカ島撤退作戦」と木村昌福の決断 | Chiến dịch rút quân kỳ diệu khỏi đảo Kiska (7/1943): Chuẩn đô đốc Kimura Masatomi dám quay đầu chờ sương mù, cho lính vứt súng xuống biển đón trọn 5.183 người trong 55 phút không tốn 1 mạng trước 34.000 quân Đồng minh | #236 | `2026-12-15-kiska-kiseki` |
| 16/12/2026 | アメリカ軍が技術の漏洩を恐れてハワイ沖に沈めた…日本海軍の極秘・巨大潜水空母「伊400」の衝撃 | Tàu ngầm sân bay tối mật I-400 (伊400) dài 122m đi 1,5 vòng Trái Đất không tiếp dầu, mang 3 thủy phi cơ Seiran (晴嵐) dự định tập kích kênh đào Panama, khiến Hải quân Mỹ kinh ngạc trước thân tàu hình số 8 và lớp cao su hấp thụ radar rồi bí mật đánh chìm xuống đáy biển 700m ngoài khơi Hawaii năm 1946 để chặn Liên Xô | #251 | `2026-12-16-i400-sensuikubo` |
| 17/12/2026 | 「特攻」を禁じられた日本海軍最後の精鋭部隊…米軍を震撼させた局地戦闘機「紫電改」と松山上空の死闘 | Trung đoàn Không quân Hải quân 343 tại Matsuyama năm 1945 của Đại tá Genda Minoru tập hợp các phi công thiện chiến với mệnh lệnh cấm đánh cảm tử đặc công, lái tiêm kích cánh tự động Shiden-Kai (紫電改) đối đầu 160 máy bay Mỹ ngày 19/3/1945, và chiếc Shiden-Kai duy nhất trục vớt từ đáy biển Ehime năm 1978 | #263 | `2026-12-17-shidenkai-343ku` |
| 18/12/2026 | 激戦を16回も生き抜き「誰ひとり見捨てず」命を救い続けた奇跡の駆逐艦『雪風』…乗員が貫いた驚異の規律 | Hồ sơ Thế chiến 2: Khu trục hạm bất tử Yukikaze sống sót qua 16 trận hải chiến ác liệt nhất Thái Bình Dương nhờ kỷ luật bảo dưỡng từng con ốc, luôn quay lại vớt đồng đội giữa biển lửa và sau chiến tranh chở hơn 13.000 người Nhật hồi hương | #275 | `2026-12-18-yukikaze-kiseki-kuchikukan` |
| 19/12/2026 | 外務省の命令に背いて「6000人の命のビザ」を書き続けた外交官・杉原千畝…発車する列車の窓から手渡した最後の査証 | Hồ sơ Thế chiến 2: Lãnh sự Nhật tại Kaunas Lithuania Sugihara Chiune mùa hè 1940 bất chấp 3 bức điện cấm của Bộ Ngoại giao, thức trắng 29 ngày viết tay thị thực quá cảnh gãy cả bút cứu hơn 6.000 người tị nạn tới tận phút tàu lăn bánh | #287 | `2026-12-19-sugihara-chiune-6000visa` |
| 20/12/2026 | 氷点下25度の満州国境で「人道に国境はない」と決断した陸軍少将・樋口季一郎…2万人の難民を救い戦犯要求を退けた真実 | Hồ sơ Thế chiến 2: Tháng 3/1938 tại ga Otpor biên giới Mãn Châu lạnh -25°C, Thiếu tướng Higuchi Kiichirō bác bỏ kháng nghị của Đức Quốc xã mở đường tàu cứu 2 vạn người tị nạn Do Thái, để rồi năm 1946 chính cộng đồng Do Thái bảo vệ ông khỏi lệnh bắt của Liên Xô | #299 | `2026-12-20-higuchi-kiichiro-otpor` |
| 21/12/2026 | 機雷の海を3度も越えて3万人の命を運んだ病院船『氷川丸』…今も横浜の海に浮かぶ唯一の戦前貨客船の記憶 | Hồ sơ Thế chiến 2: Tàu khách Bắc Thái Bình Dương Hikawa Maru được cải tạo thành tàu bệnh viện sơn chữ thập xanh trắng, 3 lần chạm thủy lôi vẫn không chìm nhờ vỏ thép dày, cứu chữa và đưa gần 3 vạn thương binh cùng dân hồi hương về cảng và nay neo tại Yokohama | #311 | `2026-12-21-hikawamaru-byouinsen-3man` |
| 20/12/2026 | 家の廊下に1台だけあった昭和の「黒電話」…友達の家へかける時に誰もが緊張した“親の第一声”とダイヤルの記憶 | Hoài niệm đời sống gia đình thời Shōwa: chiếc điện thoại quay số màu đen 黒電話 đặt trên bàn phủ khăn ren ngoài hành lang không màn hình hiển thị số, cảm giác hồi hộp quay từng vòng số gọi tới nhà bạn sợ bố bạn nhấc máy và cuốn sổ danh bạ viết tay sờn góc của mẹ | #330 | `2026-12-23-kenh06-showa-kurodenwa` |
| 20/12/2026 | 窓を押し上げてホームで買った昭和の「冷凍みかんとポリ茶瓶のお茶」…青いボックス席に揺られた夏休みの帰省列車 | Hoài niệm chuyến tàu Quốc doanh 国鉄 mùa nghỉ hè thời Shōwa: hàng ghế nhung xanh đối diện ボックス席 có gạt tàn kim loại dưới bệ cửa, bóp hai chốt đồng kéo kính tàu lên mua vội túi lưới quýt đông đá 冷凍みかん và bình trà nhựa mờ có nắp làm chén uống ポリ茶瓶のお茶 giữa tiếng tàu ガタンゴトン | #344 | `2026-12-24-kenh06-kokutetsu-reitou-mikan` |
| 21/12/2026 | チャンネルをガチャガチャ回し映りが悪いと横を叩いた昭和の「ブラウン管テレビ」…家族全員がひとつの画面を囲んだ茶の間の記憶 | Hoài niệm phòng khách 茶の間 thời Shōwa: chiếc tivi bóng đèn hình ブラウン管テレビ 4 chân gỗ phủ khăn ren trắng bật lên phải chờ vài giây mới bừng sáng từ giữa màn hình, xoay núm ガチャガチャ tranh kênh bóng chày – hoạt hình làm tuột núm phải kẹp kìm xoay, vỗ nhẹ cạnh tivi trị nhiễu 砂嵐 và cả nhà quây quần bên bàn sưởi kotatsu bóc quýt cùng cười trước một màn hình | #358 | `2026-12-25-kenh06-showa-chanoma-braunkan-tv` |
| 26/12/2026 | 夕暮れの路地に「パーー、プーー」と響いた昭和の豆腐屋さんのラッパ…鍋やボウルを手に母と走った記憶 | Hoài niệm chiều hoàng hôn Nhật Bản thập niên Shōwa 40–50: tiếng kèn đồng hai âm パーー、プーー của bác bán đậu phụ đạp xe chở thùng nước lạnh qua ngõ nhỏ, đứa trẻ cầm chiếc nồi nhôm từ tay mẹ chạy ra mua bìa đậu phụ trắng mềm cắt ngay trên lòng bàn tay mang về nấu canh miso tối | #372 | `2026-12-26-kenh06-showa-yuugure-toufuya-rappa` |
| 27/12/2026 | 高い煙突が見えた昭和の「町の銭湯」…黄色いケロリン桶の音と湯上がりに腰へ手を当てて飲んだ“瓶のフルーツ牛乳”の記憶 | Hoài niệm nhà tắm công cộng 銭湯 chiều đông thời Shōwa: ống khói cao tỏa khói trắng lên trời chiều, rút thẻ gỗ ở tủ giày 下駄箱, trả tiền lẻ cho bà chủ ngồi bục cao 番台, tiếng chậu nhựa vàng ケロリン gõ vang dưới bức tranh tường vẽ núi Phú Sĩ và chai sữa hoa quả フルーツ牛乳 ướp lạnh cạy nắp giấy uống một hơi sau khi ngâm nước nóng | #386 | `2026-12-27-kenh06-showa-sentou-kerorin-fruits-gyuunyuu` |
| 28/12/2026 | 今じゃ考えられない！スマホがなかった時代の「昭和の修学旅行」ワクワクした記憶5選 | Hoài niệm 5 ký ức chuyến đi dã ngoại trường học 修学旅行 thời Shōwa khi chưa có điện thoại thông minh: máy ảnh dùng một lần 27 kiểu rửa ảnh mới biết mặt, hát karaoke trên xe buýt, cầm 3.000 yên mua kiếm gỗ và cờ tam giác ペナント, ném gối sau giờ tắt đèn và chụp ảnh tập thể trên bục gỗ | #400 | `2026-12-28-kenh06-showa-shuugaku-ryokou-natsukashii-5sen` |
| 29/12/2026 | 土曜日なのに朝から学校も会社もあった昭和の「半ドン」…4時間目のチャイムと母の焼きそば、1回20円のガチャガチャの記憶 | Hoài niệm buổi trưa thứ Bảy phép màu 半ドン thời Shōwa: tiếng chuông hết tiết 4 không ăn bán trú, quay túi giày chạy về ăn mì xào sốt bột của mẹ, ngân hàng đóng cửa sắt lúc 12 giờ trưa đến năm 1989 và buổi chiều cầm đồng 100 yên ra tiệm bánh kẹo quay gacha 20 yên | #414 | `2026-12-29-kenh06-showa-doyou-handon-kioku` |

### Kênh 7 — Mẹo Ô tô & Đời sống (đổi ngách 15–16/12/2026 chuẩn `@ensutoking`; tên cũ 14/12: Tiền bạc & Chế độ) (3 video)

Mẹo Ô tô / Bằng lái xe (`中型車8t`, số bằng lái, nút `A/C`, xe cảnh sát chìm, `ETC`), Tiền điện gia dụng & Luật mới / Cảnh báo lừa đảo sát sườn người Nhật (`news/okane.py`, khung `okane`): `0.0–4.8s` vật thật full `1080×1920` + vòng/mũi tên đỏ bám chặt chi tiết + chữ `MPLUS1p-Black` Đỏ/Vàng nổ đủ trong `1.0s` đầu → **nhảy thẳng vào `第3位` / `1つ目` ở giây `~4.8` (0 giây câu mồi)**; thân bài `1080×1350` đáy đen, `16–22` cảnh nhanh + phụ đề 3 màu Đỏ–Vàng–Trắng tại `y=1015`.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/12/2026 | 役所は教えてくれない…申請しないと1円ももらえない国のお金4選 | 4 khoản tiền nhà nước không tự đi nộp đơn là mất trắng 0 yên: 高年齢求職者給付金 (tối đa ~37 vạn), 葬祭費・埋葬料 (3–7 vạn), 介護住宅改修費助成 (tối đa 18 vạn, bắt buộc nộp trước khi thi công), 高額介護合算療養費 | #227 | `2026-12-14-shinsei-okane-4sen` |
| 15/12/2026 | 良かれと思ってやると大損…親が亡くなった直後に絶対やってはいけないNG手続き4選 | 4 thủ tục cấm kỵ ngay sau khi cha mẹ qua đời dễ mất tiền oan hoặc gánh nợ: tự rút tiền tài khoản bị tính là 単純承認 mất quyền từ chối thừa kế, bỏ quên 未支給年金 ở 年金事務所, vứt sớm giấy tờ bảo hiểm và quên hủy thẻ/thuê bao | #237 | `2026-12-15-oya-souzoku-ng4sen` |
| 16/12/2026 | 【警察は教えてくれない】良かれと思ってやると一発で反則金…ベテラン運転手ほどやりがちな“うっかり交通違反”3選 | 3 lỗi giao thông tài xế lâu năm dễ mất tiền phạt và bằng Vàng: bấm còi cảm ơn サンキュークラクション (3.000 yên), không dừng trước vạch qua đường có người chờ sau ký hiệu ダイヤマーク (9.000 yên + 2 điểm mất bằng Vàng), đè vạch liền vàng trước ngã tư chuyển làn (6.000 yên + 1 điểm), kèm mẹo nhận diện xe cảnh sát ngầm gương chiếu hậu đôi 2 tầng | #252 | `2026-12-16-okane-koutsuu-ng3sen` |
| 17/12/2026 | 【冬にやると大損】ガソリン代も修理代も吹っ飛ぶ…冬の車でやりがちなNG行動3選 | 3 sai lầm mùa đông trên ô tô tại Nhật: bật nút A/C suốt mùa đông khi sưởi tốn thêm 10% xăng, đổ nước sôi lên kính chắn gió đóng băng gây nứt kính tốn hơn 10 vạn yên, và nổ máy bật sưởi bỏ xe vào cửa hàng tiện lợi bị phạt 6.000 yên + 1 điểm kèm mẹo nhìn tam giác nắp bình xăng | #264 | `2026-12-17-okane-fuyu-kuruma-ng3sen` |
| 18/12/2026 | 【知らないとゴールド剥奪】運転免許証と免許更新で絶対にやってはいけない大損NG3選 | 3 sai lầm với bằng lái xe Nhật dễ mất bằng Vàng và tiền phạt: chuyển nhà quên cập nhật địa chỉ mặt sau bằng bị phạt tới 2 vạn yên và thất lạc bưu thiếp gia hạn mất bằng Vàng, để bằng hết hạn quá 6 tháng phải thi lại tạm thời, và dùng kính đổi màu không đủ độ khi đo thị lực, kèm bí mật chữ số thứ 12 cuối dãy số bằng lái | #276 | `2026-12-18-okane-menkyo-gold-ng3sen` |
| 19/12/2026 | 【冬にやると電気代が爆上がり】エアコン暖房で良かれと思ってやりがちな大損NG3選 | 3 sai lầm bật điều hòa sưởi mùa đông ở Nhật làm hóa đơn điện tăng vọt: tắt bật điều hòa liên tục khi ra ngoài dưới 30 phút thay vì để 自動運転, chỉnh cánh gió thổi ngang làm khí ấm treo trên trần trong khi chân lạnh buốt, và để lưới lọc bụi cùng cục nóng bị đồ đạc che kín, kèm mẹo giữ độ ẩm 50% | #288 | `2026-12-19-okane-fuyu-aircon-denki-ng3sen` |
| 20/12/2026 | 【ガソリンスタンドで大損】セルフ給油でうっかりやると危険で損するNG行動3選 | 3 sai lầm ở cây xăng tự bơm tại Nhật: cố bóp cò bơm nhồi thêm xăng 継ぎ足し給油 sau tiếng ngắt tự động làm tràn hỏng bộ lọc hơi xăng tốn 5 vạn yên, mùa đông quên chạm tay vào tấm khử tĩnh điện 静電気除去シート trước khi mở nắp bình, và chạy cạn đèn báo xăng thường xuyên hại bơm xăng, kèm mẹo tắt máy khi bơm | #300 | `2026-12-20-okane-gasoline-self-ng3sen` |
| 21/12/2026 | 【高速道路で一発反則金】ETCと高速運転でベテランほどやりがちな大損NG3選 | 3 sai lầm trên cao tốc Nhật dễ mất tiền phạt và gây tai nạn: thẻ ETC hết hạn hoặc quên cắm khiến thanh chắn không mở rồi tự ý lùi xe trên làn ETC, chạy lì trên làn vượt 追越車線 quá 2km bị xe cảnh sát chìm phạt 6.000 yên + 1 điểm lỗi 通行帯違反, và bỏ qua kiểm tra áp suất lốp trước khi lên cao tốc, kèm mẹo dùng điện thoại khẩn cấp SOS dọc cao tốc | #312 | `2026-12-21-okane-kousoku-etc-ng3sen` |
| 20/12/2026 | 【JAFを呼ぶ前に5秒で復活】車のスマートキーが突然「電池切れ」になった時、ドアを開けてエンジンをかける緊急ワザ | Mẹo ô tô sống còn tại Nhật: khi chìa khóa thông minh スマートキー hết sạch pin giữa đường, gạt chốt nhỏ rút chìa cơ kim loại mở ổ khóa ẩn dưới tay nắm cửa, đạp phanh áp thẳng mặt logo chìa khóa vào nút ENGINE START để chip từ nổ máy, kèm nút ẩn シフトロック解除 bên cần số | #329 | `2026-12-23-kenh07-smartkey-denchigire` |
| 20/12/2026 | 【押しっぱなしは危険】車のエアコン「内気循環」と「外気導入」の正しい使い分け…高速で眠くなる意外な原因 | Mẹo ô tô thực chiến tại Nhật: đóng cố định nút lấy gió trong 内気循環 suốt chuyến đi 1 giờ làm nồng độ CO2 trong cabin tăng vượt 3000ppm gây buồn ngủ mất tập trung trên cao tốc và làm kính mờ sương mùa mưa/đông; nguyên tắc chuẩn là luôn để 外気導入 lấy gió tươi và chỉ bật 内気循環 khi qua hầm khói, sau xe tải hoặc 10 phút đầu làm lạnh nhanh | #343 | `2026-12-24-kenh07-naiki-gaiki-aircon-button` |
| 21/12/2026 | 【冬にやると火災の危険】暖房家電と電源タップで絶対にやってはいけない大損NG行動3選…1500W超えと束ねコードの罠 | Cảnh báo an toàn điện gia dụng mùa đông tại Nhật theo thống kê NITE & Sở Cứu hỏa Tokyo: (3) bó gọn dây điện khi chạy sưởi/ấm siêu tốc làm om nhiệt chảy vỏ nhựa, (2) cắm chung quạt sưởi 1200W với ấm đun/lò vi sóng vượt trần 1500W của ổ cắm Nhật, và (1) bụi ẩm khe phích cắm sau tủ lạnh gây phóng lửa トラッキング cùng tuổi thọ ~5 năm của ổ nối dài | #357 | `2026-12-25-kenh07-fuyu-kaden-takoashi-hakkai-ng3sen` |
| 26/12/2026 | 【車検で言われるまま払うと3万円損】見積書から削っても車検に100％通る「不要な上乗せ項目」3選 | 3 khoản cộng thêm trên báo giá đăng kiểm ô tô 車検 tại Nhật không bắt buộc để đỗ đăng kiểm nhưng làm tốn thêm 2–3 vạn yên: cao su gạt mưa ワイパーゴム chưa rách, lọc gió điều hòa エアコンフィルター tự thay 3 phút sau hộp găng không cần dụng cụ và gói phụ gia nhiên liệu/rửa máy | #371 | `2026-12-26-kenh07-shaken-mitsumori-muda-cut-3sen` |
| 27/12/2026 | 【坂道の駐車でやると車を痛める】AT車を停める時「先にPへ入れてからサイドブレーキ」がNGな理由…発進時の“ガコン音”を防ぐ正しい順番 | Mẹo lái xe số tự động AT đỗ ngang dốc tại Nhật: về thẳng số P rồi nhả phanh chân trước khi kéo phanh tay khiến toàn bộ trọng lượng xe hơn 1 tấn đè gãy/kẹt chốt hãm パーキングポール trong hộp số gây tiếng giật mạnh ガコン！; quy trình chuẩn bảo vệ hộp số là giữ chặt phanh chân → kéo hết phanh tay (サイドブレーキ) → cuối cùng mới đẩy cần số về P | #385 | `2026-12-27-kenh07-at-sakamichi-parking-sidebrake-junban` |
| 28/12/2026 | 【高速道路で9割が見落とす】一般車にそっくりな「覆面パトカー」を後ろから見分ける特徴3選 | 3 dấu hiệu nhận diện xe cảnh sát giao thông chìm 覆面パトカー trên cao tốc Nhật Bản chuẩn thực tế: tin đồn nhìn ăng-ten cốp sau đã lỗi thời, cách chạy giữ đúng tốc độ giới hạn ở làn trái chờ xe vượt quá tốc độ bám đuôi 300m và đặc điểm quyết định là 2 đội viên mặc đồ xanh kèm gương chiếu hậu 2 tầng trong cabin | #399 | `2026-12-28-kenh07-kousoku-fukumen-patokaa-miwakekata-3sen` |
| 29/12/2026 | 財布の運転免許証に「中型車（8t）に限る」がある人、うっかり消すと20万円分の特権を失う理由と限定解除の罠 | Giải phẫu dòng chữ 中型車は中型車（8t）に限る trên bằng lái xe Nhật cấp trước 1/6/2007: đặc quyền tương đương 20 vạn yên lái xe dưới 8 tấn, bẫy xe tải 4 tấn gắn thùng lạnh vượt 8 tấn và rủi ro rớt kiểm tra thị lực chiều sâu 深視力検査 khi tự ý gỡ giới hạn | #413 | `2026-12-29-kenh07-menkyoshou-8t-kagiru-20man` |

### Kênh 8 — Giai thoại Edo – Chiến Quốc (từ 14/12/2026; mở rộng mạnh trụ Đời sống Edo `江戸の暮らし` từ 16/12/2026) (4 video)

Xoay vòng 2 trụ lớn: **① Đời sống dân thường, vật giá, ăn ở & nghề lạ thời Edo** (`江戸の暮らし` / `江戸の裏知識`: nhà trọ `裏長屋` 4,5 chiếu, thu mua chất thải `下肥買い`, quán vỉa hè `屋台`, cứu hỏa giật nhà `町火消し`, tiệm cho thuê `損料屋`, `銭湯`, `大奥`) và **② Hình phạt, luật ngầm & góc khuất thời Edo – Chiến Quốc** (`江戸秘録`): tranh khắc gỗ `浮世絵・絵巻` thật (`jps:`, `wiki:`), ảnh bảo tàng/phục dựng (`深川江戸資料館`), sơ đồ vật giá/mặt bằng/bản đồ `tools/kiroku_zu.py` (`kurashi` / `chizu` / `kazu`), thẻ `【江戸史料】`, và tranh AI cùng nét khắc gỗ/giấy washi bù cảnh thiếu; khung `edo`. Đọc thêm bảng `Đấu trí thời Sengoku (ĐÃ DỪNG)` và `Đời sống thời Edo (ĐÃ DỪNG)` bên dưới để không trùng 4 đề tài cũ (`#109` gánh rau, `#128` bệnh tê phù `江戸わずらい`, `#137` đàn ông độc thân Edo, `#149` lươn ngày Sửu). (Trước 14/12/2026 kênh 8 ở repo remix đã làm: `curie-tokkyo` #59, `hepburn-unicef` #60, `kodokushi-genba` #58 — đã dừng).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/12/2026 | 死刑を免れたはずの罪人が泣いて震えた、江戸の「島流し」の過酷すぎる真実 | Sự thật tàn khốc của hình phạt lưu đày ra đảo (島流し) thời Edo khiến tội nhân khóc xin xử tử: cắt đứt hộ tịch, không cấp lương thực, hải lưu Kuroshio giam cầm hơn 20 năm và những bia mộ tròn hướng về Edo trên đảo Hachijō-jima | #221 | `2026-12-14-edo-shimanagashi` |
| 15/12/2026 | なぜ男ではなく「江戸から出る女性」ばかりが髪の中まで調べられたのか？箱根関所の恐るべき真実 | Sự thật trạm kiểm soát Hakone thời Edo ('Nhập súng, xuất nữ'): chế độ con tin vợ con lãnh chúa, giấy thông hành 女手形 ghi từng nốt ruồi và bà giám thị 人見女 bắt xõa tóc xét hỏi phụ nữ rời Edo | #238 | `2026-12-15-edo-sekisho-deonna` |
| 16/12/2026 | なぜ江戸の火消しは「燃えている家」ではなく「隣の無傷の家」を次々とぶち壊したのか？町火消しの壮絶すぎる真実 | Sự thật bi tráng về lính cứu hỏa 町火消し thời Edo: dùng sào móc 鳶口 giật sập nhà lành lặn cuối chiều gió để cắt đường lửa (破壊消火), máy bơm 竜吐水 xịt nước lên áo bông 刺子半纏 nặng 30kg của đồng đội trên mái nhà, người cầm cờ 纏持ち nặng 20kg, bí ẩn bỏ 3 chữ ひ・へ・ら thay bằng 百・千・万 và hiện vật tại Bảo tàng Phòng cháy Yotsuya | #253 | `2026-12-16-edo-hikeshi-hakai` |
| 17/12/2026 | なぜ日本の温泉や銭湯は今も「入れ墨」を拒むのか？罪人の腕と額に墨を彫った江戸「入墨刑」の壮絶な真実 | Sự thật hình phạt xăm mực 入墨刑 thời Edo từ năm 1720 thời Tokugawa Yoshimune: khắc vòng mực đen quanh cánh tay trái ở Edo hoặc khắc từng nét thành chữ 犬 ngay trên trán tại phiên Hiroshima khi tái phạm, việc xăm tranh lớn đè lên khiến nhà tắm 銭湯 cấm cửa, và hiện vật lưu giữ tại Bảo tàng Đại học Meiji Tokyo | #265 | `2026-12-17-edo-irezumi-keibatsu` |
| 18/12/2026 | なぜ江戸の大名は戦もないのに次々と借金まみれになったのか？藩の予算の半分を吹き飛ばした「参勤交代」の裏の狙い | Sự thật chế độ Luân phiên chầu hầu 参勤交代 của Mạc phủ Tokugawa: buộc hơn 250 lãnh chúa dẫn đoàn tùy tùng hàng trăm tới hàng nghìn người đi bộ về Edo cách năm, ngốn 50–70% ngân khố phiên vào quán trọ 本陣 và nghi lễ để triệt tiêu toàn bộ tiềm lực quân sự nổi dậy | #277 | `2026-12-18-edo-sankin-koutai-hasan` |
| 19/12/2026 | 江戸から京都まで約500キロをたった「3日」で走破！？昼夜リレーで書状を運んだ江戸「飛脚」の超人すぎる真実 | Sự thật người đưa thư tốc hành 飛脚 thời Edo chạy 500km từ Nihonbashi tới Kyoto chỉ trong 3 ngày đêm: chạy tiếp sức qua các trạm bưu dịch 東海道五十三次 với cơm nắm muối mơ và草鞋, cước phí 1 chuyến thư khẩn đắt tương đương vài chục vạn yên hiện nay | #289 | `2026-12-19-edo-hikyaku-500km-3nichi` |
| 20/12/2026 | 妻からの離婚が許されなかった江戸時代…鎌倉「駆込寺・東慶寺」へ裸足で走った女性たちを救った命がけの掟 | Sự thật ngôi chùa ly hôn 東慶寺 ở Kamakura thời Edo: khi chỉ người chồng có quyền viết giấy bỏ vợ 三下り半, phụ nữ bị bạo hành chỉ cần ném kịp chiếc guốc hay trâm cài vào trong cổng chùa là nha dịch không được bắt, ở tu hành 24 tháng được chùa ban sắc lệnh ly hôn hợp pháp | #301 | `2026-12-20-edo-enkiridera-tokeiji` |
| 21/12/2026 | ゴミゼロの100万人都市・江戸を支えた驚きの職業…紙くずから「抜けた髪・ろうそくの垂れ」まで現金で買い取った究極の循環社会 | Sự thật xã hội tái chế triệt để của đô thị 1 triệu dân Edo: hàng chục nghề chuyên thu mua tro bếp, sáp nến chảy, ô giấy rách, tóc rụng làm tóc giả và cả chất thải nhà xí 下肥 được nông dân ngoại thành chở thuyền mua lại bằng bạc hoặc rau củ tươi | #313 | `2026-12-21-edo-recycle-100man-toshi` |
| 20/12/2026 | 江戸の裏長屋はなぜ家賃が激安だったのか？住民がトイレへ行くほど大家が大儲けした「下肥」マネーの驚くべき真実 | Đời sống kinh tế dân thường thời Edo: chủ nhà khu trọ 裏長屋 hạ tiền thuê phòng cực rẻ để thu hút đông người trọ vì nguồn thu khổng lồ nằm ở hợp đồng bán chất thải nhà vệ sinh chung 下肥 (trên 50 vạn yên/năm cho một khu 30 hộ) cho nông dân ngoại thành trồng củ cải Nerima | #328 | `2026-12-23-kenh08-edo-uranagaya-shimogoe` |
| 20/12/2026 | 西洋の医師が絶句した江戸時代の「木製の総入れ歯」…たくあんまで噛み切れた仏師の超絶技術 | Đỉnh cao kỹ nghệ đời sống thời Edo: sớm hơn phương Tây gần 200 năm, các nghệ nhân tạc tượng Phật 仏師 đã dùng gỗ hoàng dương ツゲ kháng khuẩn chế tác hàm răng giả nguyên hàm 木製の総入れ歯, lấy dấu vòm miệng bằng sáp ong và mực son đỏ tạo lực hút chân không 吸着義歯 giúp người già thời Edo nhai đứt cả củ cải muối たくあん | #342 | `2026-12-24-kenh08-edo-mokusei-ireba` |
| 21/12/2026 | なぜ江戸の裏長屋には家具がほとんど無かったのか？布団も鍋も「ふんどし」まで小銭で借りた“損料屋”の究極レンタル社会 | Đời sống dân thường đô thị Edo 1 triệu dân: căn phòng 裏長屋 4,5 chiếu gần như không sắm tủ hay chăn đệm dự phòng để gặp hỏa hoạn chỉ ôm 1 tay nải 風呂敷 chạy thoát, còn mọi vật dụng từ nồi bát (3–5 văn), chăn khách ngủ qua đêm (24 văn), áo lễ phục đến cả khố ふんどし đều thuê theo ngày từ cửa hiệu 損料屋 rồi trả về tu bổ tái sử dụng không rác thải | #356 | `2026-12-25-kenh08-edo-sonryouya-futon-fundoshi-rental` |
| 26/12/2026 | おにぎり並みに巨大で「立ち食い5秒」だった！？冷蔵庫のない江戸の屋台で爆誕した「握り寿司」と暖簾の真実 | Đời sống ẩm thực dân thường thời Edo: sushi nắm 江戸前握り寿司 mới ra đời ở quầy hàng rong 屋台 to gấp 2,5–3 lần hiện nay giá 8 văn (~200 yên) cho thợ thuyền ăn đứng, kỹ thuật ướp muối giấm đỏ・luộc chín・ngâm tương 漬け khi chưa có tủ lạnh, và tấm rèm 暖簾 càng bẩn vì khách lau tay càng chứng tỏ quán đông khách | #370 | `2026-12-26-kenh08-edo-yatai-dekai-nigirizushi` |
| 27/12/2026 | 肉食禁止の江戸で庶民がこっそり行列した「山くじら」の正体とは？ウサギを“鳥”と数えてまで肉を食べた江戸っ子の痛快な裏ワザ | Đời sống ẩm thực & tiếng lóng thời Edo: giữa lệnh cấm ăn thịt thú 4 chân, dân thường và cả võ sĩ xếp hàng đêm đông trước quán ももんじ屋 treo biển ẩn ngữ 「山くじら」 (cá voi núi = thịt lợn rừng nấu lẩu ぼたん鍋), 「桜」 (thịt ngựa), viện cớ 'ăn thuốc chống rét' 薬食い và gọi thỏ là chim nên tiếng Nhật hiện đại vẫn đếm thỏ bằng đơn vị 1羽・2羽 | #384 | `2026-12-27-kenh08-edo-yamakujira-nikushoku-ingo` |
| 28/12/2026 | おかずが殆どないのに1日30キロ歩けた…江戸の長屋で庶民が食べていた「リアルな朝ごはん」3選 | Đời sống ẩm thực khu nhà trọ 長屋 thời Edo: 3 món ăn sáng giản dị giúp thợ thủ công đi bộ làm việc 30km mỗi ngày — nấu 5 hợp gạo trắng một lần vào buổi sáng để phòng hỏa hoạn, mua nghêu しじみ 4 đồng xu (khoảng 100 yên) nấu canh tương miso bù muối khoáng và dưa củ cải muối 沢庵 kèm tương đậu Natto chống bệnh tê phù | #398 | `2026-12-28-kenh08-edo-nagaya-asagohan-30km-3sen` |
| 29/12/2026 | 窓ガラスも暖房もない江戸の極寒の冬…1個2文の炭団と和紙の寝具「紙衾」で氷点下の裏長屋を生き抜いた庶民の知恵 | 24 giờ sinh tồn qua đêm đông âm độ thời Tiểu Băng Hà ở khu trọ 裏長屋 4,5 chiếu thời Edo: luật cấm lửa lớn, viên than bột 炭団 2 văn vùi tro trắng, chăn giấy washi nhồi rơm 紙衾, bát mì đêm 夜鳴きそば 16 văn và nhà tắm sáng sớm 8 văn | #412 | `2026-12-29-kenh08-edo-uranagaya-gokkan-tadon` |

### Kênh 9 — Thực phẩm & Sức khỏe (từ 14/12/2026) (3 video)

Soi nhãn thực phẩm siêu thị, phụ gia & ăn đúng sống thọ tuổi 40+ (`食と健康の裏知識`), khung `shoku`: ~50% Video B-roll thực phẩm tươi sáng + ~50% ảnh hàng Nhật thật + dải `原材料チェック` sát đáy (nêu danh mục chung, không bêu tên thương hiệu).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/12/2026 | 健康にいいと思って買いがち…実はほぼ油と添加物で出来ているスーパーの食品4選 | 4 thực phẩm siêu thị tưởng lành mạnh nhưng chủ yếu là dầu thực vật/đường/phụ gia & cách đọc nhãn mặt sau: コーヒーフレッシュ (0% sữa), カニカマ giá rẻ, 準チョコレート, みりん風調味料 | #228 | `2026-12-14-super-shokuhin-4sen` |
| 15/12/2026 | 健康のために毎朝食べているのに…実は“糖分・塩分・添加物”が多すぎる要注意な朝食4選 | 4 món ăn sáng tưởng lành mạnh nhưng nhiều đường, muối và phụ gia cần lưu ý: granola tẩm đường/dầu thực vật, sữa chua uống có đường, xúc xích/giăm bông giá rẻ (nên chọn 無塩せき hoặc chần nước sôi) và ăn độc 1 chiếc bánh ngọt 菓子パン | #239 | `2026-12-15-choushoku-ng-4sen` |
| 16/12/2026 | 本物だと思って毎日使っているのに…実は“糖分や添加物”だらけの要注意な調味料4選 | 4 loại gia vị dùng nấu ăn mỗi ngày tưởng tốt nhưng nhiều đường và phụ gia (đếm ngược từ thứ 4 đến số 1): hạt nêm hóa học, tương miso pha cồn 酒精, nước tương giá rẻ pha dịch axit amin và sốt salad không dầu ノンオイルドレッシング chứa nhiều đường lỏng | #254 | `2026-12-16-shoku-choumiryou-4sen` |
| 17/12/2026 | 健康のために毎日飲んでいるのに…実は“角砂糖だらけ”の要注意な飲み物4選 | 4 loại đồ uống tưởng lành mạnh nhưng chứa nhiều đường lỏng và chất tạo ngọt (đếm ngược thứ 4 đến số 1): nước uống thể thao uống khi không đổ mồ hôi, nước ép rau củ pha trái cây mất chất xơ, cà phê lon ghi 微糖, và nước giấm hoa quả pha sẵn ghi 果糖ぶどう糖液糖 ở đầu nhãn | #266 | `2026-12-17-shoku-nomimono-4sen` |
| 18/12/2026 | 健康にいいと思って料理に使っているのに…実は“血管を老けさせる”要注意な油の摂り方4選 | 4 loại dầu và cách dùng dầu ăn cần soi kỹ nhãn 原材料チェック: bơ thực vật ファットスプレッド chứa chất béo chuyển hóa, dầu tinh luyện đóng chai nhựa trong đặt sát bếp nóng dễ oxy hóa, đồ chiên sẵn siêu thị để nguội nhiều giờ, và dầu mè/dầu ô-liu pha dầu hạt cải giá rẻ | #278 | `2026-12-18-shoku-abura-kessan-ng4sen` |
| 19/12/2026 | 小腹が空いた時に罪悪感ゼロで食べがち…実は“血糖値を急上昇させる”要注意な間食・おやつ4選 | 4 món ăn vặt tưởng lành mạnh nhưng làm đường huyết tăng vọt: trái cây sấy khô tẩm đường và dầu phủ bóng, bánh gạo せんべい phủ sốt tương ngọt tinh bột tinh chế, hạt hỗn hợp rang mật ong muối dầu thay vì 素焼きナッツ, và thạch trái cây chứa 果糖ぶどう糖液糖 | #290 | `2026-12-19-shoku-oyatsu-kettouchi-4sen` |
| 20/12/2026 | 良かれと思って冷蔵庫に入れているのに…実は“栄養が減って傷みやすくなる”NG保存の食材4選 | 4 thực phẩm bảo quản tủ lạnh sai cách làm giảm dinh dưỡng hoặc biến chất: khoai tây để ngăn mát lạnh sâu biến tinh bột thành đường khi chiên nhiệt cao, chuối nhiệt đới bị thâm đen lạnh, cà chua chưa chín mất hương vị và lycopene, và gừng tươi để trần bị khô mốc | #302 | `2026-12-20-shoku-reizouko-hozon-ng4sen` |
| 21/12/2026 | 冬の鍋料理で良かれと思ってやりがち…実は“塩分と糖質を取りすぎる”要注意な食べ方4選 | 4 thói quen ăn lẩu mùa đông tại Nhật khiến muối và đường vượt ngưỡng: húp cạn nước lẩu pha sẵn đóng túi chứa 8–10g muối rồi nấu cháo 雑炊, cho quá nhiều chả cá viên luyện 練り物 giàu muối và tinh bột, chấm đẫm sốt mè pha đường lỏng, và ăn thịt mỡ trước khi ăn rau nấm | #314 | `2026-12-21-shoku-fuyu-nabe-enbun-4sen` |
| 20/12/2026 | 炊きたての熱々ご飯に「納豆」をのせると栄養が消える！？生卵の白身とタレの順番で変わる本当の食べ方 | Khoa học ẩm thực căn bếp Nhật: enzyme quý ナットウキナーゼ trong Natto suy giảm trên 50°C và mất hoạt tính ở 70°C trong khi cơm mới xới nóng ~80°C; lòng trắng trứng sống cản hấp thu ビオチン nên chỉ cho lòng đỏ (lòng trắng thả vào canh miso nóng) và đảo 20 vòng trước khi cho gói sốt タレ | #327 | `2026-12-23-kenh09-natto-atsugohan` |
| 20/12/2026 | きのこを料理前に「水で洗う」と旨味も栄養も流れ出る！？冷凍するだけで旨味成分が3倍に増える黄金ワザ | Khoa học ẩm thực căn bếp Nhật: nấm trồng nhà sạch しめじ・えのき・しいたけ rửa dưới vòi nước làm trôi vitamin nhóm B tan trong nước và mất hương thơm; chỉ cần lau nhẹ rồi tách nhỏ cấp đông tươi 冷凍きのこ để tinh thể băng phá vỡ vách tế bào, thả thẳng không rã đông vào nồi sôi giúp nhân chất ngọt tự nhiên グアニル酸 lên gấp 3 lần | #341 | `2026-12-24-kenh09-kinoko-mizuarai-reitou` |
| 21/12/2026 | 体にいいと思って毎朝飲んでいるのに…実は栄養を逃して塩分だけ増える「お味噌汁」のNGな作り方4選 | Khoa học dinh dưỡng món canh tương 味噌汁 hằng ngày tại Nhật (đếm ngược 4→1): (4) ít cái húp toàn nước thiếu kali đào thải muối, (3) đun sôi lại nhiều lần bay hương lên men và cô đặc muối, (2) nêm hạt nêm chứa muối cộng nguyên lượng miso thường ngày, và (1) hòa miso ngay lúc nồi đang sôi sùng sục 100°C làm bất hoạt lợi khuẩn/enzyme thay vì tắt bếp chờ 50–60°C | #355 | `2026-12-25-kenh09-misoshiru-eiyou-shio-ng4sen` |
| 26/12/2026 | 健康のために食べているのにビタミンCが半分流れ出る…「ブロッコリー」のもったいないNGな洗い方・茹で方4選 | Khoa học dinh dưỡng chế biến bông cải xanh ブロッコリー (đếm ngược 4→1): (4) xả nước trên mặt bông bị lớp sáp tự nhiên đẩy trôi thay vì úp ngược ngâm lắc, (3) vứt bỏ phần thân giàu vitamin C và ngọt hơn bông, (2) ngâm nước lạnh sau khi luộc, và (1) luộc ngập nồi nước sôi làm mất ~50% vitamin C thay vì hấp chảo 3 thìa nước trong 3 phút | #369 | `2026-12-26-kenh09-broccoli-yuderu-eiyou-ng4sen` |
| 27/12/2026 | 綺麗にするつもりが食中毒の原因に…調理前の「鶏肉を水で洗う」が絶対NGな理由と、キッチンでやりがちな危険な扱い方4選 | Khoa học vệ sinh an toàn thực phẩm với thịt gà sống 鶏肉 tại bếp gia đình Nhật (đếm ngược 4→1): rã đông ở nhiệt độ phòng, dội thẳng nước sôi lên thớt vừa thái thịt sống làm protein đông cứng khóa vi khuẩn, chỉ nhìn màu vàng bên ngoài bỏ sót phần sống ở tâm, và số 1 là rửa thịt gà sống dưới vòi nước làm bắn tia nước chứa vi khuẩn カンピロバクター ra bán kính 50cm | #383 | `2026-12-27-kenh09-toriniku-mizuarai-campylobacter-ng4sen` |
| 28/12/2026 | 11万人の追跡調査で判明…お酒が好きなのに肝臓を壊さず長生きする人の意外な習慣3選 | Khoa học dinh dưỡng & trường thọ từ nghiên cứu theo dõi hơn 11 vạn người: 3 thói quen giúp người thích uống rượu vẫn bảo vệ gan và giảm mạnh rủi ro sức khỏe — không uống lúc bụng rỗng trước khi lót dạ đạm và chất xơ, uống xen kẽ nước lọc tỷ lệ 1:1 tránh mất nước máu đặc và cho gan nghỉ trọn 48 giờ liên tiếp mỗi tuần | #397 | `2026-12-28-kenh09-11mannin-osake-kanzou-nagaiki-3sen` |
| 29/12/2026 | 本物だと思って買っているのに裏面を見るとほぼ油や糖液…「／」で見抜くスーパーの要注意食品3選 | Mẹo đọc nhãn mặt sau thực phẩm siêu thị Nhật trong 3 giây theo Luật Hiển thị Thực phẩm (ô 名称 và dấu ／): phân biệt mật ong nguyên chất với mật ong pha đường, phô mai tự nhiên với thực phẩm dầu thực vật và mơ muối 20% với mơ muối tẩm đường phụ gia | #411 | `2026-12-29-kenh09-super-uramen-slash-3byou` |

### Kênh 10 — Đền chùa & Lễ nghi Nhật (từ 14/12/2026) (3 video)

Phép tắc đi lễ đền Thần đạo, tâm linh & phong tục truyền thống Nhật (`神社・風習と日本の禁忌`), khung `jinja`: ảnh 4K & Video B-roll đền chùa Nhật lộ 100% không khung che + chữ Mincho sơn son thếp vàng + dải quy tắc mảnh sát đáy.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/12/2026 | 良かれと思ってやりがち…実は神様に失礼になる神社参拝のNG行動4選 | 4 điều kiêng kỵ khi đi lễ đền Thần đạo: đi giữa lối 正中, ném đồng xu お賽銭 từ xa, ngậm trực tiếp gáo nước 手水舎 và chỉ cầu xin cá nhân mà không xưng tên cảm tạ trước | #229 | `2026-12-14-jinja-ng-sahou` |
| 15/12/2026 | 古いお守りをそのままにしていませんか？実は神様に失礼になる「お守り・御札」のNGな扱い方4選 | 4 điều kiêng kỵ thất lễ với Thần Phật khi giữ bùa hộ mệnh お守り và thẻ gỗ 御札 dịp cuối năm: vứt vào thùng rác thay vì nộp 古札納所, mở túi xem 御神体 bên trong, trả nhầm bùa đền Thần đạo sang chùa Phật giáo và đặt 御札 quay hướng Bắc hoặc thấp hơn tầm mắt | #240 | `2026-12-15-omamori-ng-4sen` |
| 16/12/2026 | 年末にうっかりやると歳神様に失礼…「正月飾り・鏡餅」のやってはいけないNG作法4選 | 4 điều đại kỵ thất lễ với Thần năm mới 歳神様 khi bày đồ trang trí Tết và bánh dày 鏡餅 cuối năm (đếm ngược từ thứ 4 đến số 1): vứt chung rác thay vì どんど焼き, dùng lại dây 注連縄 năm cũ, dùng dao cắt bánh 鏡餅 ngày 鏡開き và bày vội ngày 29/12 hoặc 31/12 thay vì trước 28/12 | #255 | `2026-12-16-jinja-shougatsu-ng4sen` |
| 17/12/2026 | 初詣でうっかりやると神様に失礼…運気を逃す「おみくじ・参拝」のNG作法4選 | 4 điều kiêng kỵ khi đi lễ đầu năm 初詣 (đếm ngược thứ 4 đến số 1): nhầm cách vỗ tay 二拝二拍手一拝 của đền Thần đạo với chắp tay im lặng ở chùa, rút lại quẻ おみくじ nhiều lần hoặc buộc vào cành cây sống, viết lời tiêu cực lên thẻ gỗ 絵馬, và uống rượu say xỉn bước qua cổng 鳥居 (酔い参り) | #267 | `2026-12-17-jinja-hatsumoude-ng4sen` |
| 18/12/2026 | 御朱印集めでうっかりやると神様に失礼…参拝前に絶対知っておきたい「御朱印」のNG作法4選 | 4 điều thất lễ khi xin ấn triện 御朱印 tại đền chùa Nhật Bản: chưa lễ bái chính điện đã đi thẳng vào quầy xin ấn như sưu tầm tem, đưa sổ ghi chép thường thay vì 御朱印帳, nói chuyện ồn ào hoặc chạm tay khi thần chức đang viết mực, và mua bán ấn triện trên mạng | #279 | `2026-12-18-jinja-goshuin-sahou-ng4sen` |
| 19/12/2026 | 自宅の神棚や御札でうっかりやると運気を下げる…神様に失礼な「家の祀り方」NG4選 | 4 kiêng kỵ khi thờ bàn thờ Thần đạo 神棚 trong nhà Nhật: đặt dưới trần phòng tầng trên có người đi lại mà không dán chữ 雲, đặt đối diện trực tiếp với bàn thờ Phật 仏壇 (対い合わせ), để lễ vật nước gạo muối khô bụi quên thay mùng 1 và 15, và thổi tắt lửa nến bằng hơi miệng | #291 | `2026-12-19-jinja-kamidana-ie-ng4sen` |
| 20/12/2026 | お賽銭で良かれと思ってやりがち…実は縁起が悪いとされる「硬貨と入れ方」のNG作法4選 | 4 điều kiêng kỵ về đồng tiền lễ お賽銭 ở đền Thần đạo: ném mạnh đồng xu từ xa vào hòm công đức thay vì thả nhẹ cung kính, vay tiền người đi cùng để khấn nguyện, hiểu sai cách ghép âm đồng 10円 (遠縁) hay 500円 so với đồng 5円 (ご縁), và vỗ tay khấn khi chưa kịp lắng tâm cảm tạ | #303 | `2026-12-20-jinja-osaisen-kouka-ng4sen` |
| 21/12/2026 | 神社に行ってはいけない時がある！？知らずにやると神様に失礼な「参拝の時間とタイミング」NG4選 | 4 thời điểm và hoàn cảnh kiêng kỵ khi vào đền Thần đạo: đi lễ vào chiều tối muộn sau 16h ngày thường (逢魔が時), bước qua cổng 鳥居 khi đang trong 50 ngày đại tang gia đình 忌中, mặc đồ quá hở hoặc đi chân trần không tất khi lên điện làm lễ 昇殿祈祷, và chĩa máy ảnh chụp thẳng chính diện vào lòng chính điện 本殿 | #315 | `2026-12-21-jinja-jikan-fukusou-ng4sen` |
| 20/12/2026 | お葬式の香典に「折り目のない新札」がタブーな本当の理由…お札の“顔の向き”に込められた日本人の心 | Nguồn gốc lễ nghi tang lễ Nhật Bản: tiền phúng điếu 香典 tuyệt đối không để nguyên tờ tiền mới cứng không nếp gấp vì mang hàm ý đã chuẩn bị sẵn cho điều bất hạnh (nếu chỉ có tiền mới thì gấp đúng 1 đường chính giữa), đồng thời đặt chân dung trên tờ tiền úp mặt xuống dưới thể hiện sự cúi đầu tiếc thương | #326 | `2026-12-23-kenh10-kouden-shinsatsu` |
| 20/12/2026 | なぜ伊勢神宮は「20年に一度」まだ使える社殿をすべて建て替えるのか？1300年続く“常若”と宮大工の驚くべき知恵 | Giải mã trí tuệ 1.300 năm của đại lễ 式年遷宮 tại Đại đền Ise 伊勢神宮: cứ đúng 20 năm lại dựng mới toàn bộ 65 công trình gỗ bách Hinoki không đinh sắt trên khu đất cạnh bên để giữ linh khí 常若 và truyền trọn kỹ thuật mộc cung đình 宮大工 từ thế hệ 40–60 tuổi sang lớp thợ 20 tuổi trước khi thất truyền, còn gỗ cũ được rước đi tu bổ hàng trăm ngôi đền khắp nước Nhật | #340 | `2026-12-24-kenh10-ise-shikinen-senguu-20nen` |
| 21/12/2026 | なぜ神社の狛犬は「右が口を開け、左が口を閉じている」のか？素通りしがちな“阿吽と頭の上のツノ”の秘密 | Giải mã bí mật đôi linh thú canh đền Thần đạo Nhật Bản: bên phải há miệng là 阿形 và bên trái ngậm miệng là 吽形 tượng trưng cho khởi đầu và kết thúc của vũ trụ (nguồn gốc thành ngữ 阿吽の呼吸); nguyên bản thời Heian bên phải là Sư tử 獅子 không sừng còn chỉ bên trái mới là 狛犬 có 1 chiếc sừng nhỏ trên đỉnh đầu, cùng sự khác biệt với cáo thần Inari và bò thần Tenmangū | #354 | `2026-12-25-kenh10-jinja-komainu-aun-himitsu` |
| 26/12/2026 | 大晦日の「除夜の鐘」はなぜ108回つき、最後の1回だけ年が明けてから鳴らすのか？意外と知らない年越しの秘密 | Chiều sâu văn hóa đêm Giao thừa Nhật Bản: con số 108 vừa tượng trưng 108 phiền não (六根×3×2×3) vừa bằng tổng 12 tháng + 24 tiết khí + 72 hậu của một năm trọn vẹn; truyền thống đánh 107 tiếng trong năm cũ khép lại muộn phiền và đánh tiếng thứ 108 sau 0h năm mới cùng phép tắc chắp tay tĩnh tâm | #368 | `2026-12-26-kenh10-joya-no-kane-108-oshougatsu-himitsu` |
| 27/12/2026 | お正月の「お年玉」は昔お金ではなかった！？神様の魂を分けた“お餅”の本当の由来と、意外と知らないポチ袋のお札の正しい折り方 | Chiều sâu văn hóa Tết Oshōgatsu Nhật Bản: tiền mừng tuổi お年玉 vốn không phải tiền mặt mà là bánh dày 鏡餅 mang linh hồn Thần Năm Mới 歳神様 (御歳魂) chia cho con cháu ăn trong bát canh 雑煮 để nhận sức sống năm mới, kèm nghi thức gấp tiền giấy 3 nếp mặt chân dung hướng vào trong và mở về phía phải khi đặt vào phong bao ポチ袋 | #382 | `2026-12-27-kenh10-otoshidama-omochi-pochibukuro-orikata` |
| 28/12/2026 | 撮影も閲覧も一切許されない…伊勢神宮の正殿の床下に1300年隠され続ける「心の御柱」の秘儀 | Bí ẩn cấm địa bậc nhất Thần đạo Nhật Bản dưới sàn chính điện Đại đền Ise 伊勢神宮: cây cột gỗ bách 心の御柱 quấn lụa ngũ sắc không hề đỡ một milimet sức nặng tòa nhà, chỉ được dựng trong bóng tối tuyệt đối lúc nửa đêm mỗi 20 năm và tiếp tục được nhà gỗ nhỏ bảo vệ suốt 20 năm trên nền điện cũ 古殿地 | #396 | `2026-12-28-kenh10-ise-jingu-shin-no-mihashira-kinsokuchi` |
| 29/12/2026 | 世界遺産なのに一般人は立ち入り禁止…小石ひとつ持ち帰れない禁足地「沖ノ島」と約8万点の国宝 | Cấm địa đảo thần Okinoshima (Munakata Taisha): toàn đảo là ngự thần thể cấm dân thường đặt chân, thần chức trầm mình xuống biển lạnh làm lễ Misogi mỗi sáng và 8 vạn Quốc bảo vàng ròng lộ thiên suốt hơn 1.000 năm | #410 | `2026-12-29-kenh10-okinoshima-kinsokuchi-8manten` |

### Kênh 11 — Du lịch – Phương tiện & Thế giới (hồi sinh từ 16/12/2026) (0 video)

Khóa 3 trụ đề tài xoay vòng cho tệp Nhật `35–75+`: **① Máy bay, Sân bay & Siêu du thuyền** + **② Khách sạn, Nhà ga & Công trình dịch chuyển kỳ dị** + **③ Vùng cấm Hộ chiếu Nhật & Luật lạ Du lịch Thế giới**, khung `tabi` (dấu `旅と乗り物の裏知識` / `世界の衝撃雑学` / `ホテルと空港の謎`): mở `0.0s` bắt buộc bằng Video `.mp4` 4K chuyển động + `>= 45%` Video B-roll + ảnh thật Commons + chữ `MPLUS1p-Black` trên nền `tabi_shade` + thẻ `【現地データ】` sát đáy & khoanh đỏ `"tabi"` tùy chọn.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 20/12/2026 | 新幹線の3人掛けで一番嫌われる「真ん中のB席」…実は普通席で“一番広い”って本当？座席選びの裏ワザ | Bí mật thiết kế tàu cao tốc Tokaido Shinkansen: trong hàng ghế 3 người của khoang phổ thông, ghế cửa sổ A và lối đi C rộng 44cm nhưng riêng ghế kẹp giữa B席 được thiết kế rộng 46cm (+2cm đệm ngồi), kết hợp mẹo chọn đoàn tàu N700S có ổ cắm trên mọi tay vịn và chọn hàng ghế giữa toa để êm nhất | #325 | `2026-12-23-kenh11-shinkansen-bseki-46cm` |
| 20/12/2026 | 飛行機の窓ガラスの下にある「小さな穴」は何のため？上空1万メートルで乗客を守る命の仕組みと“窓が丸い”本当の理由 | Bí mật kỹ thuật hàng không: chiếc lỗ nhỏ ブリードホール dưới mép cửa sổ 3 lớp kính máy bay giúp dồn toàn bộ chênh lệch áp suất ở độ cao 10.000m (-50°C) ra lớp kính ngoài cùng để giữ lớp kính giữa nguyên vẹn làm chốt chặn dự phòng cứu sinh và chống mờ sương, kèm lý do cửa sổ máy bay bắt buộc bo tròn 4 góc thay vì hình vuông | #339 | `2026-12-24-kenh11-hikouki-mado-chiisana-ana` |
| 21/12/2026 | なぜ日本の新幹線は異常なほど「鼻が15mも長い」のか？トンネルの爆発音を消した“カワセミのくちばし”の秘密 | Bí mật kỹ thuật tàu cao tốc Shinkansen Nhật Bản: khi tăng tốc vượt 270 km/h qua địa hình nhiều hầm núi, mũi tàu tròn tạo sóng nén khí gây tiếng nổ như đại bác トンネルドン ở cửa ra; kỹ sư trưởng quan sát chim bói cá カワセミ lao từ không khí xuống nước không bắn bọt đã mô phỏng tiết diện mỏ chim thành mũi tàu 500系 dài 15m xóa sạch tiếng nổ, giảm 30% sức cản gió và 15% điện năng | #353 | `2026-12-25-kenh11-shinkansen-hana-kawasemi-tunnel-boom` |
| 26/12/2026 | 時刻表に一切載らない黄色い新幹線「ドクターイエロー」…時速270キロで髪の毛ほどの歪みを見抜く日本の超技術 | Bí mật đoàn tàu kiểm định 923形 ドクターイエロー trên tuyến Tōkaidō – San'yō Shinkansen: sơn vàng nghệ để nổi bật trong đêm và giấu lịch chạy tránh ùn tắc sân ga, chạy đúng tốc độ khai thác 270 km/h cứ 10 ngày 1 lần dùng laser gầm tàu đo độ lún lệch đường ray tới 0,1mm bảo vệ hơn 60 năm không tai nạn chết người | #367 | `2026-12-26-kenh11-doctor-yellow-jikokuhyou-himitsu` |
| 27/12/2026 | 空港の滑走路に書かれた「謎の巨大な数字」は何の意味？場所が1ミリも動いていないのに数十年ごとに“数字が書き換えられる”衝撃の理由 | Bí mật hàng không tại các sân bay như Haneda: con số khổng lồ 「34」 hay 「16」 sơn trắng ở hai đầu đường băng không phải số thứ tự mà là góc phương vị la bàn từ (340° và 160° lệch nhau đúng 18 = 180°), và vì cực Bắc từ trường Trái Đất dịch chuyển mỗi năm nên định kỳ vài chục năm sân bay phải thi công sơn đổi lại số đường băng ngay trong đêm | #381 | `2026-12-27-kenh11-kuukou-kassouro-suuji-jiba-himitsu` |
| 28/12/2026 | 時速270キロで着陸する400トンの飛行機…タイヤが白煙を上げても絶対に爆発しない驚異の仕掛け | Bí mật kỹ thuật hàng không: vì sao máy bay nặng 400 tấn đáp xuống đường băng ở tốc độ 270 km/h bốc khói trắng mà lốp không bao giờ phát nổ — bơm 100% khí Nitơ áp suất 14 atm chống cháy, làn khói trắng là cao su ma sát xoay bánh trong 0,1 giây và chốt cầu chì nhiệt ヒューズプラグ tự chảy xì hơi an toàn ở 200°C | #395 | `2026-12-28-kenh11-hikouki-400ton-chakuriku-taiya-himitsu` |
| 29/12/2026 | 13メートル以上も海へ沈んだ関西国際空港は、なぜ全長1.7キロの床が傾かないのか？約900本の油圧ジャッキと36万トンの鉄鉱石 | Hậu trường siêu công trình Sân bay Quốc tế Kansai lún hơn 13m xuống đáy Vịnh Osaka: 2,2 triệu cọc cát, 900 trụ kích thủy lực chêm thép tấm giữ sàn 1,7km phẳng tuyệt đối và 36 vạn tấn quặng sắt dằn đáy hầm Bản quán | #409 | `2026-12-29-kenh11-kansai-kuukou-13m-chinka-900jack` |

### Kênh 12 — Tâm lý Vợ chồng & Gia đình (trước 19/12/2026: Truyện 2ch gia đình A)

Truyện bảng tin `2ch` gia đình – điều dưỡng cha mẹ già – thừa kế lật kèo (kênh ở lại beta), khung `2ch` (`news/talk.py`): **Kiểu 1 bắt buộc có nhân vật `いらすとや` ghép cảnh nhà Nhật đổi biểu cảm ở nửa trên + 1 hộp thoại chữ to ở nửa dưới + phân giọng nam/nữ `VOICEVOX` theo vai** (cấm dựng bảng toàn chữ cũ).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/12/2026 | 回復した義母が放った一言で家族の運命がひっくり返りました | Nàng dâu một mình chăm mẹ chồng liệt giường 8 năm bị mẹ chồng và chồng phủi ơn đuổi ra khỏi nhà, lật kèo vì căn nhà đang ở đứng tên bố đẻ nàng dâu | #222 | `2026-12-14-2ch-gibo-meigi` |
| 15/12/2026 | 父の葬儀直後に「長男の俺が実家と土地を全部継ぐ！介護した妹には仏壇だけやるｗ」と奪った兄の末路 | Truyện 2ch Kiểu 1 có tranh nhân vật & lồng tiếng nam nữ: vợ chồng anh cả bỏ mặc bố già 6 năm nhưng đòi chiếm trọn căn nhà cũ ở quê, em gái vui vẻ sang tên nhường luôn phí phá dỡ 450 vạn yên cùng thuế đất trống tăng gấp 6 lần còn mình nhận tiền bảo hiểm 2000 vạn yên | #241 | `2026-12-15-2ch-ani-furusato-souzoku` |
| 16/12/2026 | 定年退職の翌日に「退職金2400万円と年金は俺一人の金だ！専業主婦には1円もやらんｗ」と離婚届を突きつけた夫の末路 | Truyện 2ch Kiểu 1 có 14 tranh nhân vật & lồng tiếng nam nữ: chồng vừa nghỉ hưu cùng mẹ chồng đòi đuổi vợ nội trợ 32 năm ra đường tay trắng để ôm 2400 vạn yên cưới nhân tình trẻ, bị vợ phong tỏa tài khoản chia đôi 1200 vạn yên, chia lương hưu 3号分割 và đòi bồi thường ngoại tình 300 vạn yên | #256 | `2026-12-16-2ch-taishokukin-rikon` |
| 17/12/2026 | 新築マンションに勝手な合鍵で押し寄せ「長男が買った家は私たちの老後ハウスよｗ」と居座る義母と義姉の末路 | Truyện 2ch Kiểu 1 có 14 tranh nhân vật & lồng tiếng nam nữ: mẹ chồng và chị chồng tự đánh chìa khóa phụ xông vào chung cư mới đòi ở lì làm nhà dưỡng già và đuổi nàng dâu, bị nàng dâu lật kèo vì căn hộ là nhà công vụ công ty của nàng dâu, nàng dâu chuyển lên Sapporo trả nhà khiến ba mẹ con ôm hóa đơn 85 vạn yên | #268 | `2026-12-17-2ch-gibo-manshon-kagi` |
| 18/12/2026 | 弟の結婚式で「長女なんだから祝儀500万円と新婚旅行代を全部出せｗ」と親戚の前で請求書を突きつけた母と弟夫婦の末路 | Truyện 2ch Kiểu 1 có 14 tranh nhân vật & lồng tiếng nam nữ: mẹ đẻ thương con trai út bày tiệc cưới xa hoa rồi ép chị cả trả hóa đơn 500 vạn yên ngay trước họ hàng, chị cả rút hợp đồng vay tiền học đại học có chữ ký cùng sao kê trợ cấp 12 vạn/tháng cắt đứt chu cấp khiến ba người tái mặt | #280 | `2026-12-18-2ch-otouto-kekkon-500man` |
| 19/12/2026 | 私の独身時代の貯金カードを持ち出し「稼ぎの少ない嫁の金も俺の小遣いだｗ」と義実家に豪遊させたモラハラ夫の末路 | Truyện 2ch Kiểu 1 có 14 tranh nhân vật & lồng tiếng nam nữ: chồng gia trưởng và mẹ chồng lén lấy thẻ ngân hàng tài sản riêng trước hôn nhân của vợ đi đặt tiệc chiêu đãi họ hàng, vợ khóa thẻ nộp chứng cứ xâm phạm 特有財産 qua luật sư khiến chồng phải bán xe riêng đền đủ từng yên và nhận đơn ly hôn | #292 | `2026-12-19-2ch-otto-partdai-card-gouyuu` |
| 20/12/2026 | 庭の車を勝手に乗り回してぶつけた挙げ句「どうせ嫁の車だし廃車にして新車の頭金にしたわよｗ」と笑う義姉と義母の末路 | Truyện 2ch Kiểu 1 có 14 tranh nhân vật & lồng tiếng nam nữ: chị chồng tự lấy chiếc xe đỗ ở sân làm móp rồi đem gán cho gara người quen mà không biết đó là xe công vụ đứng tên công ty của anh ruột nàng dâu cho mượn, bị bộ phận pháp chế báo cảnh sát đòi bồi thường 380 vạn yên | #304 | `2026-12-20-2ch-gishi-kuruma-katte-baikyaku` |
| 21/12/2026 | 年末の温泉旅行で私の分だけ勝手にキャンセルし「嫁は家で大掃除とおせち30人分を作っておけｗ」と出発した夫と義母の末路 | Truyện 2ch Kiểu 1 có 14 tranh nhân vật & lồng tiếng nam nữ: khu nghỉ dưỡng suối nước nóng hạng sang đặt bằng suất phúc lợi công đoàn chính chủ của nàng dâu nhưng mẹ chồng gạch tên nàng dâu để nhét chị chồng vào, nàng dâu hủy suất chính chủ khiến cả nhà đến quầy lễ tân phải móc tiền mặt trả giá gốc 68 vạn yên | #316 | `2026-12-21-2ch-gibo-onsen-ryokou-oiteke` |
| 20/12/2026 | 義実家の帰り道、妻の心が静かに冷めていく「夫の無神経な一言」5選 | Tâm lý vợ chồng & gia đình Nhật Bản (chuẩn @kano_kotoba × giọng cảm xúc AivisSpeech まお): 5 câu nói vô tâm của người chồng trên xe từ nhà nội về (từ 「母さんの料理、勉強になっただろ？」 đến 「嫌なら今度から俺だけ行こうか？」) khiến người vợ cô độc lặng người, vì điều vợ cần chỉ là một câu 「今日は気疲れしただろ、ありがとう」 đứng về phía mình | #324 | `2026-12-23-kenh12-otto-hitokoto-aivis` |
| 20/12/2026 | 実家へ帰省した帰り際、「何もいらないから自分のために使いなさい」と笑う母が…車が見えなくなるまで路地に立ち続ける本当の気持ち | Tâm lý gia đình & tình mẹ con Nhật Bản (khung kotoba × giọng nữ cảm xúc AivisSpeech まお): người mẹ ở quê luôn xua tay không nhận tiền quà của con, nhét đầy cốp xe gạo rau nhà trồng và nói mẹ ở một mình khỏe lắm, nhưng khi xe lăn bánh nhìn qua gương chiếu hậu vẫn thấy dáng mẹ nhỏ bé đứng vẫy tay giữa ngõ cho tới tận khi xe rẽ khuất góc đường | #338 | `2026-12-24-kenh12-jikka-haha-miokuri-aivis` |
| 21/12/2026 | 夫婦の本当の姿は「妻が39度の熱で寝込んだ夜」に出る…一生恨まれる夫の一言と、一生大切にされる夫の行動 | Tâm lý vợ chồng & gia đình Nhật Bản (khung kotoba): bản chất hôn nhân bộc lộ rõ nhất vào đêm người vợ sốt cao 39°C nằm liệt giường — câu hỏi vô tâm 「俺の晩ご飯どうするの？」 cùng bồn bát đĩa chất đống sáng hôm sau trở thành vết băng giá 20 năm không tan, đối lập với người chồng ghé mua thạch mát, nước uống và đắp lại chăn nói 「家のことはいいから、何も気にせず寝てな」 | #352 | `2026-12-25-kenh12-tsuma-39do-netsu-otto-hitokoto` |
| 26/12/2026 | 娘が嫁ぐ前夜、ずっと無口だった父が玄関で「靴を磨きながら」最後にかけたたった一言 | Tâm lý gia đình Nhật Bản (khung kotoba × giọng nữ AivisSpeech まお): người cha cả đời kiệm lời ngày con gái báo tin lấy chồng chỉ nói 「そうか」, nhưng đêm cuối trước lễ cưới con gái bắt gặp lưng cha còng xuống dưới ánh đèn hiên 玄関 đánh bóng đôi giày cưới và nghẹn giọng dặn 「しんどい時は、いつでも帰ってきなさい。ここはずっと、お前の家だからな」 | #366 | `2026-12-26-kenh12-musume-kekkon-zenya-mukuchi-chichi` |
| 27/12/2026 | 定年退職の日、38年間一度も弱音を吐かなかった無口な夫が…玄関で革靴を脱ぎながら妻にだけ漏らした“たった一言” | Tâm lý gia đình Nhật Bản (khung kotoba × giọng nữ AivisSpeech まお): ngày nghỉ hưu 定年退職 sau 38 năm đi tàu điện sớm tối lặng lẽ nuôi gia đình không một lời than thở, người chồng ít nói ôm bó hoa nhỏ về mở cửa玄関, ngồi xuống bậc thềm tháo đôi giày da sờn gót và lần đầu tiên nghẹn ngào nói lời cảm ơn người vợ đã giữ ấm mái nhà suốt 38 năm | #380 | `2026-12-27-kenh12-teinen-38nen-mukuchi-otto-genkan` |
| 28/12/2026 | 言葉に騙されないで…本当に忙しい男性でも「本命の女性」にだけ無意識に見せる3つの行動サイン | Tâm lý học hành vi nam nữ hiện đại (khung kotoba · giọng nữ AivisSpeech まお): 3 dấu hiệu hành động vô thức giúp phân biệt người đàn ông thật sự bận rộn vẫn trân trọng người phụ nữ 本命 — khi từ chối luôn chủ động đưa ngay ngày hẹn thay thế, tranh thủ 15 phút di chuyển để nghe giọng và nhớ rõ lịch trình nhỏ lẫn sức khỏe của đối phương | #394 | `2026-12-28-kenh12-isogashii-otoko-honmei-3sign` |
| 29/12/2026 | 若い男より圧倒的に沼る…女性が本能で惹かれる「40代・50代男性の色気」TOP5 | Tâm lý học sức hút nam nữ hiện đại TOP 5 (giọng nữ AivisSpeech まお): 5 khí chất điềm tĩnh của đàn ông 40–50 tuổi khiến phụ nữ say đắm bản năng từ khoảng lặng 5 giây úp điện thoại đến cách rút lui trước chuyến tàu cuối | #408 | `2026-12-29-kenh12-40dai-50dai-dansei-iroke-top5` |

### Kênh 13 — Tâm lý người trưởng thành (từ 14/12/2026; nâng cấp chuẩn `@tosi_hitomote` ngày 15/12/2026) (3 video)

Tâm lý & câu nói cấm kỵ tuổi `35–75+` (vợ chồng, cha mẹ – con cái trưởng thành, bạn bè, tuổi trung niên): **bố cục 3 tầng thẻ trắng chữ Mincho + sân khấu `16:9` hoạt hình cắt giấy 2D trên vân giấy Washi với 25 ẩn dụ thị giác đổi liên tục theo từng câu + phụ đề trượt sáng** (`news/neon.py`), không câu mồi sau tiêu đề. (Hai bài tâm lý vẽ cũ không làm lại: `hitonome-sakkaku`, `uso-boro`).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/12/2026 | 夫婦で、言ってはいけない6つの言葉 | 6 câu nói cấm kỵ giữa vợ chồng tuổi trung niên & cao niên, bước ngoặt 気づいただろうか và vòng lặp kết về câu ありがとう | #223 | `2026-12-14-fuufu-6kotoba` |
| 15/12/2026 | 歳を重ねるほど、周りから人が離れていく6つの口癖 | 6 câu cửa miệng khiến người xung quanh âm thầm rời xa khi càng lớn tuổi (khoe khổ ngày xưa, nhân danh 'vì tốt cho con/em', than 'già rồi', đay nghiến 'đã bảo mà', mở lời bằng 'nhưng mà' và tự ti thử lòng), cùng cách lắng nghe bằng một cái gật đầu | #242 | `2026-12-15-hito-hanareru-6kuchiguse` |
| 16/12/2026 | 大人になった我が子に、親が言ってはいけない6つの言葉 | 6 câu nói xuất phát từ lòng thương của cha mẹ nhưng lại đẩy con cái trưởng thành ngại về nhà (giục kết hôn, kể công nuôi dưỡng, trách không nghe lời bố mẹ, so sánh với con người khác, can thiệp vì lo lắng và trói buộc bằng câu bố mẹ chẳng sống bao lâu), cùng lời nhắn ấm áp để nhà luôn là nơi con về nghỉ ngơi | #257 | `2026-12-16-otona-wagako-6kotoba` |
| 17/12/2026 | どんなに仲が良くても、一瞬で信頼を失う6つの一言 | 6 câu nói buột miệng vì ỷ lại sự thân thiết nhưng âm thầm phá vỡ lòng tin của người trưởng thành (rào trước không có ác ý, đem bí mật người khác ra kể, nhắc lỗi kiểu bề trên, chê người khác rảnh rỗi, đổ lỗi không biết đùa và cắt đứt đối thoại), cùng khoảng cách tôn trọng vừa đủ | #269 | `2026-12-17-shinrai-ushinau-6hitokoto` |
| 18/12/2026 | 真面目な人ほど、心が静かにすり減っていく6つの習慣 | 6 thói quen khiến người sống quá trách nhiệm âm thầm cạn kiệt năng lượng tuổi trung niên (ôm tâm trạng người khác, sợ từ chối, xin lỗi cả khi không sai, đêm nằm nghĩ lại lời ban ngày, tự gánh một mình và quên ghi nhận bản thân), cùng lời nhắn tự vỗ về cuối ngày | #281 | `2026-12-18-kokoro-suruheru-6shukan` |
| 19/12/2026 | 言葉は少ないのに、なぜか周りから大切にされる人の6つの特徴 | 6 phẩm chất của người kiệm lời nhưng luôn được kính trọng ở tuổi trưởng thành (không bàn tán người vắng mặt, giữ trọn lời hứa nhỏ, không khoe mình khi bạn đang khổ, nghe hết câu không cướp lời, giúp người không nhắc lại và giữ thái độ êm hòa) | #293 | `2026-12-19-kotoba-sukunai-taisetsu-6tokuchou` |
| 20/12/2026 | 50代から人生が驚くほど軽くなる、手放していい6つの見栄 | 6 sĩ diện buông xuống từ tuổi 50 giúp tâm hồn thanh thản (cố duy trì tiệc tùng gượng gạo, mua sắm vì ánh mắt hàng xóm, sợ thừa nhận mình không biết, đem con cháu ra so hơn thua, giữ mãi cơn giận 10 năm cũ và sợ ngồi một mình) | #305 | `2026-12-20-50dai-tebanasu-6mie` |
| 21/12/2026 | どんなにいい人に見えても、そっと距離を置いた方がいい人の6つのサイン | 6 dấu hiệu tinh tế của người nên lặng lẽ giữ khoảng cách an toàn (trước mặt khen ngọt sau lưng chê, luôn đóng vai nạn nhân, hách dịch với nhân viên phục vụ, giúp một chút bắt mang ơn cả đời, chỉ xuất hiện khi nhờ vả và lạnh nhạt khi thấy bạn hạnh phúc) | #318 | `2026-12-21-kyori-oku-6sign` |
| 20/12/2026 | 50代を過ぎてから人生が驚くほど穏やかになる人が、静かに手放している「無理な人付き合い」の習慣 | Tâm lý học & nghệ thuật sống độc lập tuổi 50+ (khung otona): người càng sống thanh thản sau tuổi 50 càng sớm buông bỏ những buổi tụ tập về nhà chỉ thấy kiệt sức, ngừng giữ quan hệ vì sợ bị nói xấu sau lưng và dành trọn thời gian hữu hạn cho 2–3 người thật sự trân trọng mình cùng sự tĩnh tại của riêng mình | #323 | `2026-12-23-kenh13-50dai-hitodukiai` |
| 20/12/2026 | 60代を迎えて「本当にいい人生だった」と穏やかに微笑む人が、50代のうちに静かにやめている5つの思い込み | Tâm lý học & nghệ thuật sống tuổi 50–60+ (khung otona): 5 định kiến những người sống thanh thản ở tuổi 60 đã sớm buông bỏ từ tuổi 50 — ngừng trì hoãn niềm vui chờ tới lúc rảnh hẳn, ngừng cố làm hài lòng tất cả họ hàng người quen, ngừng dằn vặt chuyện quá khứ, ngừng tiết kiệm bạc đãi sức khỏe hôm nay và biết trân trọng một buổi sáng bình thường không biến cố | #337 | `2026-12-24-kenh13-60dai-koukai-shinai-ikikata` |
| 21/12/2026 | 50代を過ぎて「ひとりで過ごす休日」が心地よくなった人は寂しいのではない…心理学が明かす“心が若く幸福度が高い人”の共通点 | Tâm lý học trưởng thành tuổi 50+ (khung otona): phân biệt rõ sự cô lập 孤立 với sự tĩnh tại chủ động 積極的な孤独 — người biết tận hưởng quán cà phê sáng, bảo tàng, hiệu sách theo nhịp chân riêng và nấu bữa cơm chu đáo cho riêng mình có nền tảng tự chủ cảm xúc vững vàng, không bị cuốn vào thị phi nhóm bạn gượng gạo nên thần kinh tự chủ ổn định và trẻ trung hơn | #351 | `2026-12-25-kenh13-50dai-hitori-jikan-wakai-riyuu` |
| 26/12/2026 | 50代を過ぎて気づく「本当に優しい人」と「ただ調子がいいだけの人」の決定的な違い | Tâm lý học đọc vị hành vi xã hội tuổi 50+ (khung otona): phân biệt người khéo miệng chiều lòng ngoài mặt nhưng biến mất khi bạn gặp khó với người thật sự tử tế — luôn lễ phép với nhân viên phục vụ khi không ai nhìn, không hùa theo nói xấu người vắng mặt, giữ lời hứa nhỏ và không làm người khác mất thể diện trước đám đông | #365 | `2026-12-26-kenh13-50dai-hontouni-yasashii-hito-kyoutsuuten` |
| 27/12/2026 | 50代を過ぎて自然と人が集まる人は「自分の機嫌」を他人に取らせない…いつも穏やかな大人が密かに守っている心の習慣 | Tâm lý học hành vi tuổi 50+ (khung otona): sự khác biệt giữa người trưởng thành tự làm chủ tâm trạng 「自分の機嫌を自分で取れる人」 và người trút bực dọc lên xung quanh, thói quen dừng 3 giây thở sâu trước khi phản ứng và xem gương mặt điềm tĩnh là phép lịch sự cao nhất giúp tuổi 50+ luôn được quý trọng mà không cô độc | #379 | `2026-12-27-kenh13-50dai-jibun-no-kigen-odayaka-shuukan` |
| 28/12/2026 | 定年後に一気に老け込んで孤立する人と、60代から人生が一番楽しくなる人の決定的な3つの違い | Tâm lý học tuổi 50–60+ & khảo sát đời sống sau nghỉ hưu (khung otona Washi 3 tầng): 3 khác biệt quyết định giữa người vừa rời công ty đã cô lập mất phương hướng với người bước sang tuổi 60 càng trẻ trung viên mãn — chuẩn bị sẵn 3 nơi chốn nhỏ không cần danh thiếp ngoài gia đình và công sở, tự tay làm việc nhà giữ nhịp sinh hoạt sáng và buông bỏ thói quen khoe chức vụ cũ | #393 | `2026-12-28-kenh13-teinen-koritsu-ibasho-3tsu-sa` |
| 29/12/2026 | 仲が良かった人ほど50代で突然壊れる本当の理由…静かに縁を断つ「ドアスラム」と30年続く腹六分の距離感 | Tâm lý học tuổi 50+: vì sao những mối quan hệ thân thiết nhất lại đột ngột đứt gãy trong im lặng (hiện tượng Door Slam ở cổng soát vé) và quy tắc giữ lễ nghĩa khoảng cách 6 phần 腹六分 bền vững 30 năm | #407 | `2026-12-29-kenh13-50dai-yuujin-doorslam-hararokubun` |

#### Sinh vật kỳ lạ & bài đăng dài — trước là Kênh 13 (ĐÃ DỪNG 14/12/2026, không ghi video mới vào đây) (3 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 11/12/2026 | 毎週月曜、僕から500円を奪い続けた鬼教師の話 | Thầy giáo thu 500 yên mỗi thứ Hai, lén gửi tiết kiệm 5.000 yên/tuần cho trò nghèo | #204 | `2026-12-11-sensei-500en` |
| 13/12/2026 | 30年以上凍っていた生き物が、目を覚まして卵を産んだ | Gấu nước クマムシ đông lạnh hơn 30 năm ở Nam Cực tỉnh lại đẻ trứng | #208 | `2026-12-13-kumamushi` |
| 14/12/2026 | 足をなくしても骨ごと生えてくるウーパールーパーの秘密 | Kỳ giông Mexico ウーパールーパー mọc lại chân, tim, mắt | #213 | `2026-12-14-uupa-ruupa` |

### Kênh 14 — Bí ẩn Bản đồ & Địa lý (từ 14/12/2026; nâng cấp Hướng 1 ngày 15/12/2026) (3 video)

Bản đồ sốc / sinh tồn thiên tai / nghịch lý địa lý Nhật Bản (`news/chiri.py`, khung `chiri`): **mở `0.0s` bắt buộc bằng bản đồ tô mảng màu tương phản rực viền trắng trên biển xanh cô-ban + vòng tâm chấn đỏ/con số lớn + cú `slam-zoom` `1.6s` đầu** (cấm mở `0.0s` bằng ảnh vệ tinh xám mờ, cấm câu mở *「日本の地図をよく見ると…」*).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/12/2026 | 和歌山県なのに和歌山と1ミリも接していない「日本唯一の飛び地の村」の謎 | Bí ẩn làng Kitayama (~400 dân) thuộc tỉnh Wakayama nhưng bị Mie và Nara bao vây 360° không chạm đất mẹ 1mm nào, chọn theo dòng sông Kumano thả bè gỗ suốt hơn 150 năm | #224 | `2026-12-14-kitayama-tobichi` |
| 15/12/2026 | すぐ目の前は四国なのに…なぜ「淡路島」は徳島県ではなく兵庫県になったのか？ | Bí ẩn bản đồ Nhật Bản: đảo Awaji cách Shikoku (Tokushima) chỉ 1,3 km và thuộc phiên Tokushima suốt thời Edo, nhưng vì xung đột đẫm máu Kōgo Jihen (1870) tại thành Sumoto nên năm 1876 chính phủ Minh Trị cắt sang tỉnh Hyōgo cách 3,6 km biển | #243 | `2026-12-15-awajishima-hyogo-naze` |
| 16/12/2026 | 南海トラフ地震からわずか「1分」で津波が到達する町…本州最南端・串本町が下した命の決断 | Bản đồ sinh tồn thiên tai Nhật Bản: thị trấn Kushimoto (串本町, cực Nam Honshu thuộc Wakayama) nơi sóng thần cao tới 17m ập vào dải đất trung tâm rộng chỉ 800m sau đúng 1 phút khi động đất Nankai Trough xảy ra, và quyết định dời toàn bộ tòa thị chính, bệnh viện công, sở cứu hỏa lên đồi cao trên 30m | #258 | `2026-12-16-kushimoto-tsunami-1pun` |
| 17/12/2026 | 県は「7つ」しかないのに…なぜ今も「九州」と呼ぶのか？地図に隠された9つの国の謎 | Bí ẩn bản đồ Nhật Bản: hòn đảo Kyushu chỉ có đúng 7 tỉnh nhưng mang tên Cửu Châu vì xưa kia chia thành 9 xứ cổ; lý do Fukuoka gộp 3 xứ, Hizen tách đôi thành Saga và Nagasaki, Satsuma gộp với Ōsumi thời Minh Trị, cùng dấu vết 9 xứ còn sống trên biển số xe và tên ga tàu hôm nay | #270 | `2026-12-17-kyushu-7ken-naze-9` |
| 18/12/2026 | 本州と九州の境目はたった「600メートル」…徒歩15分で海の底を歩いて県境を越えられる関門海峡の謎 | Bí ẩn bản đồ Nhật Bản: eo biển Kanmon ngăn cách Honshu (Yamaguchi) và Kyushu (Fukuoka) hẹp nhất chỉ 600m với dòng hải lưu xiết đổi chiều 4 lần/ngày, cùng đường hầm đi bộ 関門トンネル人道 dài 780m dưới đáy biển sâu 58m nơi người dân đi bộ 15 phút bước qua vạch ranh giới hai tỉnh | #282 | `2026-12-18-kanmon-kaikyou-600m-aruku` |
| 19/12/2026 | 海に1ミリも面していないのに「日本一多くの県」に囲まれた長野県…なんと8つの県と接する巨大内陸県の謎 | Bí ẩn bản đồ Nhật Bản: tỉnh Nagano không giáp biển nhưng có đường biên giới chạm tới 8 tỉnh khác (nhiều nhất toàn quốc: Niigata, Gunma, Saitama, Yamanashi, Shizuoka, Aichi, Gifu, Toyama), ôm trọn nóc nhà Alps Nhật Bản chia nước chảy về cả Thái Bình Dương lẫn Biển Nhật Bản | #294 | `2026-12-19-nagano-8ken-rinsetsu-naze` |
| 20/12/2026 | 飛行機ゼロで片道「24時間」かかるのに品川ナンバーの東京都！？東京駅から南へ1000キロ離れた小笠原諸島の謎 | Bí ẩn bản đồ Nhật Bản: quần đảo Ogasawara nằm cách ga Tokyo 1.000km về phía Nam Thái Bình Dương (xa hơn cả Tokyo tới Sapporo), không có sân bay dân dụng phải đi tàu thủy 24 giờ mỗi tuần 1 chuyến nhưng vẫn thuộc 東京都 và xe hơi đeo biển số 品川ナンバー | #306 | `2026-12-20-ogasawara-tokyo-1000km-24jikan` |
| 21/12/2026 | たった「3歩」で3つの県を一周できる！？山奥ではなく田んぼの真ん中にある日本唯一の平地「三県境」の謎 | Bí ẩn bản đồ Nhật Bản: trong hơn 40 điểm giao 3 tỉnh khắp nước Nhật hầu hết nằm trên đỉnh núi hiểm trở hay giữa lòng sông, chỉ duy nhất điểm giao Tochigi – Gunma – Saitama nằm ngay giữa cánh đồng bằng phẳng do công trình nắn dòng sông Watarase thời Minh Trị để lại, đi 3 bước qua 3 tỉnh | #320 | `2026-12-21-sankenzakai-heichi-3po` |
| 20/12/2026 | たった1歩で長野と群馬を往復！？本殿のど真ん中を「県境」が真っ二つに貫く熊野皇大神社の謎 | Bí ẩn bản đồ Nhật Bản tại đèo Usui độ cao 1.200m: đường ranh giới tỉnh Nagano (Karuizawa) và Gunma (Annaka) chạy xuyên chính giữa chính điện đền 熊野皇大神社 khiến 1 tòa nhà được đăng ký pháp lý thành 2 ngôi đền riêng với 2 thần chủ, 2 hòm công đức お賽銭箱 đặt sát nhau, kèm quy tắc đóng thuế cư trú theo vị trí cửa chính 玄関 | #322 | `2026-12-23-kenh14-kumano-koutai-kenzakai` |
| 20/12/2026 | 日本一巨大な「琵琶湖」は滋賀県にあるのに…なぜ水を一番多く飲んでいるのは京都や大阪なのか？地図が語る1450万人の命の水路 | Bí ẩn bản đồ & địa lý vùng Kansai: Hồ Biwa chiếm đúng 1/6 diện tích tỉnh Shiga nhận nước từ hơn 460 sông suối nhưng chỉ có duy nhất 1 con sông tự nhiên chảy thoát ra (瀬田川 → 宇治川 → 淀川) nuôi sống 1.450 vạn người Kyoto – Osaka, cùng công trình kênh đào xuyên núi 琵琶湖疏水 thời Minh Trị cứu cố đô Kyoto và câu đùa nổi tiếng 「琵琶湖の水、止めたろか」 | #336 | `2026-12-24-kenh14-biwako-kyoto-sosui-naze` |
| 21/12/2026 | 日本人が地図で一番迷う「鳥取県」と「島根県」…一瞬で一生間違えなくなる見分け方と“5年間だけ1つの県だった”歴史 | Bí ẩn bản đồ & lịch sử địa giới vùng San'in: quy tắc nhớ trọn đời bên phải giáp Hyōgo là Tottori (đồi cát Tottori & núi Daisen, chữ と) và bên trái trải dài 230km tới giáp Yamaguchi ôm quần đảo Oki (島) là Shimane (đền Izumo & thành Matsue, chữ し), cùng sự thật năm Minh Trị thứ 9 Tottori từng bị sáp nhập trọn vào Shimane suốt 5 năm trước khi tách lại năm Minh Trị 14 vì quá xa | #350 | `2026-12-25-kenh14-tottori-shimane-chizu-miwakekata` |
| 26/12/2026 | ほぼ神奈川県に食い込んでいるのに「東京都」！？市外局番まで神奈川と同じ「町田市」の県境ミステリー | Bí ẩn bản đồ vùng thủ đô: thành phố Machida (東京都町田市) nhô sâu như bán đảo vào giữa tỉnh Kanagawa ba bề giáp Yokohama – Kawasaki – Sagamihara và dùng chung mã vùng điện thoại với Sagamihara vì thực chất thuộc tỉnh Kanagawa tới năm Minh Trị 26 (1893) trước khi cả vùng Tama được chuyển về Tokyo để bảo vệ nguồn nước sông Tamagawa – Tamagawa Jōsui | #364 | `2026-12-26-kenh14-machidashi-tokyo-kanagawa-kenzakai` |
| 27/12/2026 | 日本一の「富士山」の山頂には…なんと県境が存在しない！？静岡と山梨の境界線が8合目で突然消えている地図ミステリーと“本当の持ち主” | Bí ẩn bản đồ Nhật Bản trên đỉnh núi Phú Sĩ 富士山: đường ranh giới giữa hai tỉnh Shizuoka và Yamanashi trên bản đồ chính thức của Viện Địa lý Quốc gia 国土地理院 đột ngột đứt đoạn ở trạm số 8 (độ cao ~3.360m) vì tranh chấp từ thời Minh Trị và sự thật toàn bộ vùng đỉnh từ trạm 8 trở lên là đất tư hữu của đền 富士山本宮浅間大社 do Tokugawa Ieyasu hiến tặng năm 1606 được Tối cao Pháp viện công nhận năm Shōwa 49 | #378 | `2026-12-27-kenh14-fujisan-sanchou-kenzakai-nai-nazo` |
| 28/12/2026 | 同じ日本なのに「川1本」を境目に電気が変わる…日本列島を50ヘルツと60ヘルツに真っ二つに割った地図の謎 | Bí ẩn bản đồ hạ tầng Nhật Bản: duy nhất một quốc gia phát triển bị chia đôi lưới điện thành Đông 50Hz và Tây 60Hz không phải theo ranh giới tỉnh mà cắt ngang ngay dòng sông Fujigawa tỉnh Shizuoka và sông Itoigawa tỉnh Niigata do cuộc chạy đua nhập máy phát điện Đức và Mỹ từ thời Minh Trị cách đây 130 năm | #392 | `2026-12-28-kenh14-nihon-50hz-60hz-fujigawa-chizu-nazo` |
| 29/12/2026 | 四国と九州はたった14キロなのに、なぜ橋も海底トンネルも1本も存在しないのか？水深460メートルの海釜と中央構造線の謎 | Eo biển Hōyo ngăn cách Shikoku và Kyushu chỉ rộng 14km nhưng không có nổi 1 cây cầu hay đường hầm vì hố đáy biển Kaifu sâu 460m nuốt trọn Tháp Tokyo, đứt gãy Chūō Kōzōsen và áp suất 30 atm | #406 | `2026-12-29-kenh14-houyo-kaikyou-14km-460m-chizu` |

#### Danh hoạ & sự thật tàn nhẫn — trước là Kênh 14 (ĐÃ DỪNG 14/12/2026, không ghi video mới vào đây) (3 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 11/12/2026 | 優しい人ほど一生貧乏な残酷な理由3選 | 3 lý do tàn nhẫn khiến người tốt mãi nghèo | #202 | `2026-12-11-yasashii-binbou` |
| 13/12/2026 | ダ・ヴィンチ「最後の晩餐」から、イエスの足が消えた理由 | Bữa tiệc ly của Leonardo: đôi chân Chúa mất năm 1652 khi tu sĩ khoét cửa | #209 | `2026-12-13-saigo-no-bansan` |
| 14/12/2026 | ムンク「叫び」の人は、実は叫んでいない | Tiếng thét của Munch: người bịt tai trước tiếng thét thiên nhiên, dòng bút chì 2021, vụ trộm 1994 | #217 | `2026-12-14-sakebi` |


## Hoàng gia Nhật & Thiên hoàng — kênh 1 (cập nhật tối 14/12/2026; trước là Hoàng gia Nhật / 昭和の物語) (63 video)

**Từ tối 14/12/2026**: Kênh 1 là kênh chủ lực RPM cao làm thuần **Hoàng gia Nhật (`Shōwa & Reiwa`) + Những cuộc đối đầu & quyết định lịch sử xoay quanh Thiên hoàng thời Thế chiến 2** (trước mắt **ưu tiên viết xoay quanh Thiên hoàng & Hoàng thất trước**, chỉ chọn chuyện có xung đột gắt / phản đòn / tình người mạnh; mảng `昭和の物語` dân sự đã bỏ hẳn để không trùng). Dấu `皇室の物語`, `皇室秘話`, `令和の皇室`, `皇室の話題`. Trước khi viết, đọc bảng này, bảng `Hậu trường Hoàng gia Nhật (ĐÃ DỪNG)` và bảng `Gia đình Thiên hoàng Reiwa (ĐÃ DỪNG)` bên dưới.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 14/11/2026 | 三笠宮家の三親王 壮絶なる生き様 | Cuộc đời ba hoàng tử nhà Mikasa | #2 | `2026-11-14-mikasa-sanshinno` |
| 15/11/2026 | 女子一人守れぬ者に国は守れるか | Thiên hoàng Chiêu Hòa và Hoàng hậu Nagako | #3 | `2026-11-15-showa-nagako` |
| 15/11/2026 | 女子一人守れぬ者に国は守れるか 昭和天皇と香淳皇后（物語版・試作） | — | — | `2026-11-15-showa-nagako-story` |
| 16/11/2026 | 三笠宮家の長女 近衛甯子さんの半生 | Cuộc đời bà Konoe Yasuko, con gái cả nhà Mikasa | #4 | `2026-11-16-konoe-yasuko` |
| 16/11/2026 | 三笠宮家に別れを告げた信子さま | Bà Nobuko rời nhà Mikasa | #5 | `2026-11-16-nobuko` |
| 16/11/2026 | 三笠宮家 子どもたちの波乱の人生 | Cuộc đời sóng gió của các con nhà Mikasa | #6 | `2026-11-16-mikasa-children` |
| 16/11/2026 | 「良子一人でよい」昭和天皇と香淳皇后 | Thiên hoàng Chiêu Hòa chỉ yêu Hoàng hậu Nagako | #8 | `2026-11-16-showa-ichizu` |
| 16/11/2026 | 昭和天皇 5人の娘たちの壮絶な人生 | Cuộc đời 5 người con gái của Thiên hoàng Chiêu Hòa | #9 | `2026-11-16-showa-daughters` |
| 17/11/2026 | 春の園遊会 久子さまの「1秒」 | Bà Hisako ở tiệc vườn mùa xuân 2024 | #13 | `2026-11-17-hisako-enyukai` |
| 17/11/2026 | ベルギー国王夫妻のコンサート 「一人にさせない」装い | Buổi hòa nhạc Bỉ 2016 | #14 | `2026-11-17-belgium-concert` |
| 17/11/2026 | ケニア大統領の午餐会 愛子さまの「ジャンボ」 | Công chúa Aiko dự tiệc với Tổng thống Kenya 2024 | #15 | `2026-11-17-aiko-kenya` |
| 17/11/2026 | 昭和天皇のお人柄 黒柳徹子さんとのご歓談 | Thiên hoàng Chiêu Hòa và bà Kuroyanagi Tetsuko | #16 | `2026-11-17-showa-kuroyanagi` |
| 17/11/2026 | 皇室の祝いの裏で起きた「空箱」の返り討ち | Chuyện hộp quà rỗng giữa bà Kiko và bà Hisako | #22 | `2026-11-17-hisako-hikidemono` |
| 17/11/2026 | 沈黙の裏にあった真実 愛子さまの笑顔 | Công chúa Aiko gầy sút năm 2016 và nụ cười trở lại | #23 | `2026-11-17-aiko-egao` |
| 17/11/2026 | 明治神宮参拝 紀子さまの歩み | Dáng đi của bà Kiko ở đền Meiji | #24 | `2026-11-17-kiko-aruki` |
| 17/11/2026 | 「僕は皇太子である前に君の夫だ」 | Bà Masako xin ly hôn và câu trả lời của Thái tử | #25 | `2026-11-17-masako-rikon` |
| 17/11/2026 | 「あなたも昔、学校行ってなかったんでしょ？」 | Công chúa Aiko và cậu bé ở Mie 2024 | #26 | `2026-11-17-aiko-mie` |
| 17/11/2026 | 新年一般参賀の毛皮と「半歩の距離」 | Áo lông ở lễ chúc Tết và bà Hanako | #27 | `2026-11-17-hanako-kegawa` |
| 18/11/2026 | 「良宮でよい」側室を拒んだ昭和天皇 | Thiên hoàng Showa từ chối lấy vợ lẽ | #28 | `2026-11-18-showa-sokushitsu` |
| 18/11/2026 | 6年越しのプロポーズ「僕が一生全力でお守りしますから」 | Thái tử cầu hôn bà Masako | #29 | `2026-11-18-masako-propose` |
| 18/11/2026 | 母の名のランから、自分の名のランへ 愛子さまシンガポールへ | Aiko sang Singapore: từ bông lan tên mẹ đến bông lan tên mình | #32 | — |
| 19/11/2026 | 「女子一人守れぬ者に国は守れるか」昭和天皇と香淳皇后 | Thái tử Hirohito chống nguyên lão để bảo vệ vị hôn thê | #33 | `2026-11-19-showa-konyaku` |
| 19/11/2026 | 41万袋のビスケット 戦時下の香淳皇后 | Hoàng hậu Kojun và chồng trong Thế chiến 2 | #34 | `2026-11-19-kojun-senso` |
| 19/11/2026 | 14歳の夏、新聞で知った婚約 李方子さま | kịch bản đã viết, chưa dựng | — | `2026-11-19-bangja` |
| 20/11/2026 | 声を失った皇后と、夫の感謝 美智子さま | Hoàng hậu Michiko mất giọng và lời cảm ơn của Thiên hoàng | #37 | `2026-11-20-michiko-koe` |
| 20/11/2026 | 皇族の身分を捨て赤十字職員と結婚 甯子内親王 | Công chúa Yasuko lấy nhân viên Chữ thập đỏ | #38 | `2026-11-20-yasuko-sekijuji` |
| 20/11/2026 | 昭和天皇 5人の娘たちの壮絶な人生 | 5 người con gái của Thiên hoàng Showa | #39 | `2026-11-20-showa-musume` |
| 20/11/2026 | 祖父から孫へ 愛子さまが受け継いだ平和への言葉 | Aiko ở Singapore ngày 2: lời về hòa bình nối từ ông đến cháu | #40 | — |
| 21/11/2026 | 悠仁さまの筑波大附属高校進学と愛子さまの選択 | Hoàng tử Hisahito vào trường chuyên bằng đường đặc biệt | #42 | `2026-11-21-hisahito-tsukuba` |
| 21/11/2026 | 「人格否定発言」妻を守った皇太子さま | Thái tử phá lệ, bảo vệ bà Masako trước báo chí năm 2004 | #43 | `2026-11-21-masako-jinkaku` |
| 21/11/2026 | 夏休みを捨てた天皇ご一家 | Gia đình Thiên hoàng bỏ kỳ nghỉ hè sau động đất Kumamoto | #54 | `2026-11-21-natsuyasumi` |
| 22/11/2026 | 伝説の花嫁姿と一生の約束 | Lời cầu hôn và trang phục cưới huyền thoại của bà Masako | #55 | `2026-11-22-masako-hanayome` |
| 23/11/2026 | 豪雨の中、動かなかった陛下 | Thiên hoàng đứng yên dưới mưa ở Thái Lan và tấm bia ở Campuchia | #56 | `2026-11-23-naruhito-thai-ame` |
| 24/11/2026 | 土砂降りでも動かなかった皇太子さま | Thái tử đứng dưới mưa ở Thái Lan và bia tưởng niệm ở Campuchia (bản 65 giây) | #57 | `2026-11-24-thai-ame` |
| 24/11/2026 | 陛下が愛子さまだけに伝えるもの | Điều Thiên hoàng chỉ truyền lại cho công chúa Aiko | #58 | `2026-11-24-aiko-kokoro` |
| 24/11/2026 | 親の手で育てられた初めての天皇 | Thiên hoàng Naruhito: từ cậu bé được mẹ tự nuôi đến lúc lên ngôi (làm như video tiểu sử trước khi chia kênh; chuyển sang đây 01/12/2026) | #66 | `2026-11-24-naruhito-oyamoto` |
| 24/11/2026 | 批判されても娘と学校へ通った雅子さま | Bà Masako đi học cùng Aiko suốt 19 tháng | #73 | `2026-11-24-masako-tsukisoi` |
| 24/11/2026 | 「生まれてきてくれてありがとう」と「生んでくれてありがとう」 | Lời cảm ơn của mẹ và câu đáp của Aiko 20 năm sau | #75 | `2026-11-24-arigatou` |
| 26/11/2026 | 「このまま時間が止まってくれたら」両陛下、思い出のオックスフォードへ | Thiên hoàng và Hoàng hậu trở lại Oxford, việc học dang dở của bà Masako trọn vẹn sau 34 năm | #83 | `2026-11-26-oxford-futari` |
| 26/11/2026 | 皇室を去る姉を抱きしめた佳子さま | Kako ôm chị Mako ngày rời Hoàng gia và câu viết "nổi loạn" 2 năm trước | #84 | `2026-11-26-kako-dakishime` |
| 27/11/2026 | 即位パレードで雅子さまが涙をぬぐった場所 | Hoàng hậu Masako lau nước mắt gần Bộ Ngoại giao trong lễ diễu hành đăng quang 2019 | #88 | `2026-11-27-masako-parade-namida` |
| 27/11/2026 | 秋篠宮さまのプロポーズは大学近くの交差点 | Hoàng tử Akishino cầu hôn bà Kiko ở ngã tư và câu trả lời "cho em suy nghĩ" | #94 | `2026-11-27-kiko-kosaten` |
| 27/11/2026 | 17歳の悠仁さまが書いたトンボの論文 | Hoàng tử Hisahito và bài nghiên cứu chuồn chuồn ở vườn Akasaka | #95 | `2026-11-27-hisahito-tombo` |
| 28/11/2026 | 軽井沢のテニスコートで上皇さまが敗れた相手 | Thái tử Akihito thua bà Michiko trên sân tennis Karuizawa và "giải nỗ lực", "bằng cảm ơn" sau 25 năm | #103 | `2026-11-28-tennis-court` |
| 28/11/2026 | 美智子さまに「ドンマーイン」と声をかけた娘 | Công chúa Sayako, cô con gái hay nói "đừng bận tâm" (ドンマーイン) với mẹ Michiko, và đêm cha mẹ đến nhà con gái trước khi công bố niên hiệu mới | #107 | `2026-11-28-sayako-donmain` |
| 29/11/2026 | 沖縄で火炎瓶を投げられた上皇さまが、その夜に送った言葉 | Năm 1975 vợ chồng Thái tử Akihito bị ném chai xăng ở tháp Himeyuri (Okinawa), lời ông gửi người dân đảo đêm đó, 11 lần trở lại và dòng người ra đón năm 2018 | #110 | `2026-11-29-okinawa-kaenbin` |
| 29/11/2026 | 「ひざまずく必要はない」と批判された両陛下 | Thiên hoàng Akihito và bà Michiko quỳ trước người gặp nạn từ Unzen 1991, bị chê "không cần quỳ", vẫn quỳ đến 2011; năm 2024 con trai và bà Masako quỳ ở Noto | #111 | `2026-11-29-hiza-hihan` |
| 01/12/2026 | 命乞いに来たと思われた昭和天皇が、マッカーサーに告げた言葉 | Thiên hoàng Chiêu Hòa gặp MacArthur 27/9/1945: bị nghĩ là đến xin tha mạng, nhận hết trách nhiệm, xin giúp dân; 32 năm sau vẫn giữ lời hứa không kể ("lời hứa của đàn ông") | #126 | `2026-12-01-showa-macarthur` |
| 02/12/2026 | 戦争孤児の寺で涙を流した昭和天皇 | Thiên hoàng Chiêu Hòa thăm chùa Intsū-ji nuôi trẻ mồ côi ở Saga (1949): bé gái cầm hai bài vị nói "con là con của Phật" khiến ông rơi nước mắt; dưới dốc, người đàn ông giấu dao gục khóc | #136 | `2026-12-02-showa-insuji` |
| 02/12/2026 | 終戦の声を奪おうとした反乱軍（宮城事件） | Đêm 14–15/8/1945 (sự kiện Kyūjō): sĩ quan trẻ giết sư đoàn trưởng, chiếm Hoàng cung để cướp đĩa ghi âm lời tuyên bố đầu hàng của Thiên hoàng Chiêu Hòa; thị thần Tokugawa giấu đĩa trong két giữa đống giấy tờ, bị một trung sĩ đánh ngất để cứu mạng; trưa 15/8 giọng nói vang khắp Nhật | #144 | `2026-12-02-kyujo-jiken` |
| 05/12/2026 | 二・二六事件「自ら近衛師団を率いる」と言った昭和天皇 | Biến cố 2.26 (1936): lần duy nhất Thiên hoàng Chiêu Hòa nổi giận bảo vệ Thị tùng trưởng Suzuki Kantarō, đòi tự dẫn Sư đoàn Cận vệ dẹp loạn; 9 năm sau cùng Thủ tướng Suzuki kết thúc chiến tranh | #171 | `2026-12-04-showa-226` |
| 07/12/2026 | 「自分だけ腹いっぱい食っている」と25万人に囲まれた昭和天皇の食卓 | Tháng 5/1946 (食糧メーデー), 25 vạn người đói vây Hoàng cung đòi xem bếp ăn của Thiên hoàng Chiêu Hòa: mâm cháo rau dại và bánh mì đen, lời từ chối gạo chợ đen, buổi phát thanh chưa từng có và 10 vạn người reo hò nửa năm sau | #184 | `2026-12-07-showa-shokuryo` |
| 09/12/2026 | 明治の決まりで皇位を継げない愛子さまと、男子優先を廃止したイギリス王室の決断 | Công chúa Aiko là con trưởng trực hệ của Thiên hoàng nhưng luật từ thời Minh Trị không cho kế vị; khoảng 9/10 người dân ủng hộ nữ Thiên hoàng; Anh có Nữ hoàng Elizabeth và năm 2013 bỏ hẳn luật ưu tiên con trai (kiểu tranh cãi hoàng gia, dấu 皇室秘話; dựng như #176) | #196 | `2026-12-09-aiko-koi-keisho` |
| 09/12/2026 | 日露戦争の英雄・乃木希典が明治天皇の前で泣き崩れた日 | Đại tướng Nogi Maresuke khóc trước Thiên hoàng Minh Trị sau trận Lữ Thuận (mất cả hai con trai), xin lấy thân tạ tội; Thiên hoàng bảo đợi đến khi trẫm mất, giao ông dạy cháu nội (Thiên hoàng Chiêu Hòa tương lai); 6 năm sau, đêm quốc tang 1912, vợ chồng Nogi đi theo Thiên hoàng (kịch bản chủ kênh gửi, dấu 皇室秘話; dựng như #176; chủ kênh cho dài 72 giây) | #197 | `2026-12-09-nogi-meiji` |
| 10/12/2026 | 愛子さまの欠席をめぐり宮内庁と学習院の主張が食い違った2010年 | Năm 2010 Aiko lớp 2 nghỉ học: Cung Nội Sảnh nói do bạn nam thô bạo, trường Gakushuin họp báo phủ nhận là bắt nạt; bà Masako đi học cùng con 1 năm 7 tháng giữa chỉ trích của báo tuần, gia đình Đông cung không phản bác; nay Aiko làm ở Chữ thập đỏ (kịch bản chủ kênh gửi, dấu 皇室秘話; dựng như #176; chuyện đã làm ở #73, chủ kênh cho làm lại với góc mới) | #200 | `2026-12-10-aiko-2010` |
| 11/12/2026 | 石原裕次郎の妻・まき子が最期まで隠し通した病名 | Ishihara Yujiro sống sót ca mổ phình động mạch năm 1981 (tỷ lệ sống 3%); 1984 bị ung thư gan, vợ Makiko giấu đến cuối, ông cũng hiểu mà tin theo; ngày 5/5/1987 bà xin chồng nhập viện, ông mặc pyjama ra đi không ngoảnh lại; 17/7/1987 mất ở tuổi 52 sau khi gật đầu 2 lần với lời vợ (kịch bản bên kịch bản gửi, video đầu tiên của 昭和の物語; chủ kênh cho dài 83 giây) | #201 | `2026-12-11-yujiro-makiko` |
| 11/12/2026 | 昭和天皇の聖断「私自身はいかになろうと、国民の生命を助けたい」 | Tháng 8/1945 trong hầm trú ẩn dưới Hoàng cung, hội nghị tối cao chia đôi 3–3; Thủ tướng Suzuki xin Thiên hoàng Chiêu Hòa phán quyết, ông lau nước mắt bằng găng tay trắng chọn kết thúc chiến tranh (10 và 14/8); tướng Anami: "kẻ nào không phục hãy bước qua xác ta"; trưa 15/8 lần đầu giọng Thiên hoàng vang trên radio (kịch bản bên viết kịch bản; khác #144 宮城事件; 82 giây, từ hôm nay không còn mức trần) | #205 | `2026-12-11-showa-seidan` |
| 13/12/2026 | 終戦2日後、11歳の皇太子を連れ去ろうとした陸軍参謀 | Ngày 17/8/1945, hai ngày sau khi Nhật đầu hàng, hai trung tá tham mưu lục quân đến khách sạn Nanma ở Okunikkō, nơi Thái tử Akihito 11 tuổi sơ tán, đòi đưa Thái tử đi lập làm Thiên hoàng mới để đánh tiếp; một thiếu tá Sư đoàn Cận vệ đứng chắn: nếu thua, Thái tử sẽ thành "kẻ cầm đầu phản nghịch" và không bao giờ lên ngôi được; họ rút lui (kịch bản bên viết kịch bản; khác #144 宮城事件 và #205 聖断; 84 giây) | #206 | `2026-12-13-akihito-nanma` |
| 14/12/2026 | 植木等の「スーダラ節」と、戦争中に投獄された僧侶の父 | Năm 1961 Ueki Hitoshi ngại hát "Sudara-bushi" ("biết vậy mà chẳng bỏ được"); người cha là sư Tetsujō, thời chiến dặn lính "hãy sống mà trở về", bị bắt theo Luật Trị an và ngồi tù gần 4 năm, khen câu hát thông với lời dạy của Thân Loan và bảo "chắc chắn sẽ nổi"; bài hát nổi khắp Nhật, Ueki mất năm 2007 ở tuổi 80 (làm trước khi chuyển `昭和の物語` sang Kênh 4) | #214 | `2026-12-14-ueki-sudara` |
| 14/12/2026 | 150年の前例を破り約3000万円のティアラ新調を辞退した愛子さまの決断 | Công chúa Aiko phá tiền lệ 150 năm, từ chối làm vương miện mới ~3.000 vạn yên tiền thuế giữa dịch Covid để đội lại vương miện của cô ruột Kuroda Sayako | #219 | `2026-12-14-aiko-tiara-jitai` |
| 14/12/2026 | 「天皇には二度と頭を下げない」と誓ったシベリア帰還兵が、昭和天皇の前で涙した日 | Lính và dân hồi hương từ Siberia trở về cảng Maizuru với lời thề không bao giờ cúi đầu trước Thiên hoàng, bật khóc khi Thiên hoàng Chiêu Hòa bỏ mũ cúi rạp đầu trước và chia sẻ nỗi đau cùng họ | #230 | `2026-12-14-showa-hikiage-namida` |
| 14/12/2026 | 「石を投げられる」と予想された原爆2年後の広島に、丸腰で入った昭和天皇 | Ngày 7/12/1947 (2 năm sau bom nguyên tử), trái với dự đoán của GHQ rằng dân Hiroshima sẽ phản đối, hơn 5 vạn người vây kín xe reo hò rơi nước mắt khi Thiên hoàng Chiêu Hòa vào thành phố không vũ khí bảo vệ và phát biểu cầu nguyện hòa bình | #231 | `2026-12-14-showa-hiroshima-junko` |
| 14/12/2026 | 「太平洋はもっと広いではないか」開戦前の御前会議で50年の沈黙を破った昭和天皇 | Tháng 9/1941 trước Thế chiến Thái Bình Dương, Thiên hoàng Chiêu Hòa nghiêm khắc chất vấn Tổng tham mưu trưởng Sugiyama Hajime rồi hôm sau phá lệ im lặng 50 năm tại Ngự tiền hội nghị ngâm thơ hòa bình của Thiên hoàng Minh Trị | #232 | `2026-12-14-showa-gozen-yomonoumi` |
| 16/12/2026 | 戦勝国が昭和天皇の起訴を迫ったとき、ワシントンを震え上がらせたマッカーサーの極秘電報 | Các nước thắng trận đòi đưa Thiên hoàng Chiêu Hòa ra tòa án quốc tế, Ngài dứt khoát từ chối đổ trách nhiệm cho cấp dưới, MacArthur gửi bức điện tối mật cảnh báo cần thêm 1 triệu quân Mỹ và Tōjō đính chính lời khai tại Phiên tòa Tokyo | #247 | `2026-12-16-showa-tokyo-saiban-100man` |
| 17/12/2026 | GHQが皇室財産の9割を没収したとき、側近の抗議を止めた昭和天皇の一言と新宿御苑の真実 | Tháng 11/1945 GHQ phong tỏa tài sản Hoàng thất và thu thuế tới 9 phần 10 gia sản Hoàng gia, Thiên hoàng Chiêu Hòa ngăn cận thần kháng nghị vì không thể để Hoàng thất giữ tài sản riêng khi người dân đói rét trên đống tro tàn, và mở cửa Ngự uyển Shinjuku Gyoen cùng Hoàng Cư Ngoại Uyển thành công viên cho toàn dân từ năm 1949 | #259 | `2026-12-17-showa-zaisan-shinjuku` |
| 18/12/2026 | 焼け落ちた宮殿の再建を13年間も拒み続けた昭和天皇…「国民に家が戻るまで文庫で暮らす」と貫いた防空壕生活の真実 | Tháng 5/1945 Hoàng cung Meiji cháy rụi, cận thần nhiều lần xin xây lại cung điện nhưng Thiên hoàng Chiêu Hòa bác bỏ suốt hơn 13 năm vì người dân còn chưa có nhà ở, cùng Hoàng hậu sống trong hầm thư viện ẩm thấp 御文庫 mái dột giữa Hoàng cung | #271 | `2026-12-18-showa-obunko-13nen` |
| 19/12/2026 | 「平民の娘など認めない」旧華族の猛反対で破談寸前だった美智子さま…父の拒絶を動かした皇太子さまの直談判 | Hậu trường cuộc chiến lễ đính hôn Hoàng thái tử Akihito và Shōda Michiko năm 1958: phe cựu quý tộc phản đối gay gắt, cha bà Michiko nhiều lần từ chối và đưa con gái sang châu Âu, trước khi cú điện thoại trực tiếp đầy quyết tâm của Hoàng thái tử phá vỡ bức tường 2.600 năm | #283 | `2026-12-19-michiko-konyaku-chokudanpan` |
| 20/12/2026 | 「危険ですから地上までで」側近が必死に止めたのに…地下380メートルの炭鉱の底まで降りて作業員の手を握った昭和天皇 | Chuyến tuần hạnh hậu chiến năm 1947–1949 xuống đáy hầm mỏ than sâu hàng trăm mét nóng trên 30°C: cận thần can ngăn vì nguy cơ sập hầm nhưng Thiên hoàng Chiêu Hòa đội mũ bảo hộ xuống tận vỉa than nắm bàn tay đen nhẻm than bụi của thợ mỏ tiếp sức phục hưng Nhật Bản | #295 | `2026-12-20-showa-tanko-chika-380m` |
| 21/12/2026 | 「特別扱いは一切いりません」日本赤十字社に入社した愛子さまが、公務と両立しながら一般職員と同じ机で働く舞台裏 | Hậu trường Công chúa Aiko làm việc tại Hội Chữ thập đỏ Nhật Bản từ tháng 4/2024: từ chối phòng riêng và biệt đãi, ngồi bàn làm việc chung ở Phòng Sự nghiệp Tình nguyện viên, tự nghe điện thoại xử lý hồ sơ đến tối rồi mới chuẩn bị cho công vụ Hoàng gia | #307 | `2026-12-21-aiko-sekijuji-ippan-tsukue` |
| 20/12/2026 | 終戦前夜、徹底抗戦を叫ぶ陸軍大臣に昭和天皇がかけた最後の言葉と阿南惟幾の決断 | Đêm 14/8/1945 trong hầm ngầm Hoàng cung: Bộ trưởng Lục quân Anami Korechika đứng giữa sức ép đảo chính của các sĩ quan trẻ và thánh quyết dừng chiến tranh của Thiên hoàng Chiêu Hòa, câu an ủi 「阿南、お前の気持ちはよくわかっている」 khiến ông rơi nước mắt ký chiếu thư chấm dứt chiến tranh để giữ trọn quân đội không làm loạn | #335 | `2026-12-23-kenh01-seidan-anami` |
| 20/12/2026 | 原爆で妻を失い「2畳の小屋」で寝たきりの永井隆博士…昭和天皇が靴を脱いで枕元でかけた言葉 | Tháng 5/1949 tại Nagasaki: Bác sĩ X-quang Nagai Takashi mất vợ trong vụ nổ bom nguyên tử và nằm liệt giường vì bệnh bạch cầu trong túp lều gỗ rộng chỉ 2 chiếu Như Kỷ Đường (如己堂) viết sách cứu trợ trẻ mồ côi; Thiên hoàng Chiêu Hòa đích thân cởi giày bước vào căn phòng 2 chiếu nắm tay cảm tạ ông và hỏi thăm hai con nhỏ | #349 | `2026-12-24-kenh01-showa-nagasaki-nyokido` |
| 21/12/2026 | 77歳で首相を固辞し続けた鈴木貫太郎に、昭和天皇が前例を破って口にされた「頼む」の一言 | Tháng 4/1945 giữa Tokyo đổ nát: cựu Thị tùng trưởng 77 tuổi Suzuki Kantarō kiên quyết từ chối ghế Thủ tướng vì nặng tai và giữ lời thề quân nhân không làm chính trị, nhưng Thiên hoàng Chiêu Hòa đã phá bỏ tiền lệ Hoàng cung nghiêng mình nói lời 「もう他に人はいない。頼むから曲げて承知してもらいたい」 khiến lão thần rơi nước mắt nhận mật mệnh đưa nước Nhật tới thánh quyết chấm dứt chiến tranh sau 4 tháng | #363 | `2026-12-25-kenh01-showa-suzuki-kantaro-saigo-tanomi` |
| 26/12/2026 | 敗戦直後の混乱で誰も引き受けなかった首相の座…67歳の吉田茂が背負った覚悟と昭和天皇が7年間寄せ続けた異例の信頼 | Tháng 5/1946 giữa khủng hoảng lương thực hậu chiến khi Hatoyama Ichirō bị loại khỏi công chức, nhà ngoại giao 67 tuổi Yoshida Shigeru nhận ghế Thủ tướng với câu nói thua chiến tranh chứ không thua ngoại giao, giữ trọn lòng thành thật khi nội tấu tại Hoàng cung và được Thiên hoàng Chiêu Hòa tin cậy suốt 7 năm đưa Nhật Bản khôi phục độc lập tại San Francisco | #377 | `2026-12-26-kenh01-showa-yoshida-shigeru-dokuritsu-shinrai` |
| 27/12/2026 | 占領下のGHQで「陛下からの贈り物を床に置けとは何事だ」とマッカーサーを英語で一喝した白洲次郎と昭和天皇の誇り | Tháng 12/1945 tại tổng hành dinh GHQ tòa nhà Dai-Ichi Seimei: Shirasu Jirō mang quà Giáng sinh của Thiên hoàng Chiêu Hòa tới tặng Tướng MacArthur, bị chỉ tay bảo đặt xuống sàn liền quát thẳng bằng tiếng Anh Cambridge chuẩn xác khiến Tư lệnh tối cao Đồng minh phải xin lỗi dọn bàn đón nhận, mở đầu danh hiệu 'người Nhật duy nhất không khuất phục' sát cánh cùng Thủ tướng Yoshida Shigeru tới Hiệp ước Hòa bình San Francisco | #391 | `2026-12-27-kenh01-showa-shirasu-jiro-ghq-ikatsu` |
| 28/12/2026 | 「全ての責任はこの田中角栄が背負う！」小学校卒の大蔵大臣を見下していた東大エリート官僚をたった3分で心服させた伝説の訓示 | Tháng 7/1962 tại Bộ Tài chính Nhật Bản: khi dàn quan chức tinh hoa tốt nghiệp Đại học Tokyo ngầm coi thường vị Bộ trưởng 44 tuổi chỉ tốt nghiệp tiểu học, Tanaka Kakuei chỉ dùng đúng bài phát biểu 3 phút khẳng định mình gánh trọn mọi trách nhiệm để thu phục hoàn toàn lòng người | #405 | `2026-12-28-kenh01-tanaka-kakuei-okurasho-3pun-kunji` |
| 29/12/2026 | 裏が「真っ白」な200円札で日本崩壊を1日で止めた高橋是清…わずか44日で大臣の椅子を去った潔い引き際 | Khủng hoảng tài chính Shōwa tháng 4/1927: lão thần 72 tuổi Takahashi Korekiyo nhận lời ra cứu nước với điều kiện chỉ làm 30–40 ngày, cho đóng cửa ngân hàng 72 giờ in xuyên đêm 5,11 triệu tờ tiền 200 yên mặt sau trắng trơn xếp cao chạm trần dập tắt bạo loạn rút tiền trong 1 ngày rồi rút lui đúng ngày thứ 44 | #419 | `2026-12-29-kenh01-urajiro-200yen-takahashi-44nichi` |

## Chuyện đời sao Nhật: gia đình sao đã mất, sao vượt biến cố (ĐÃ DỪNG 8/12/2026 — trước là kênh 3, không ghi video mới vào đây) (30 video)

Từ 4/12/2026: giới nghệ sĩ giải trí (ca sĩ, diễn viên, idol — không làm vận động viên): (a) ngôi sao đã mất & gia đình còn sống hiện nay, và (b) ngôi sao còn sống vượt biến cố lớn (`家族の物語` / `夫婦の物語` / `あの人の今`). Vận động viên thuộc kênh 10.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 16/11/2026 | 昭和の歌姫 美空ひばり | thử kênh nghệ sĩ Showa | #7 | `2026-11-16-misora-hibari` |
| 16/11/2026 | 美空ひばり 塩酸事件 | thử: tập 1 vụ tạt axit | #10 | `2026-11-16-hibari-ensan` |
| 16/11/2026 | 美空ひばり ただ一度の結婚 | thử: tập 2 hôn nhân | #11 | `2026-11-16-hibari-kekkon` |
| 16/11/2026 | 昭和の三人娘 | thử: tập 3 bộ ba | #12 | `2026-11-16-sannin-musume` |
| 17/11/2026 | 美空ひばりと母・喜美枝 | thử: tập 4 người mẹ | #17 | `2026-11-17-hibari-haha` |
| 17/11/2026 | 美空ひばり 紅白から消えた年 | thử: tập 5 năm 1973 | #18 | `2026-11-17-hibari-kohaku` |
| 17/11/2026 | 映画スター 美空ひばり | thử: tập 6 điện ảnh | #19 | `2026-11-17-hibari-eiga` |
| 17/11/2026 | 不死鳥コンサートの夜 | thử: tập 7 đêm 不死鳥 | #20 | `2026-11-17-hibari-fushicho` |
| 17/11/2026 | 川の流れのように | thử: tập 8 bài hát cuối | #21 | `2026-11-17-hibari-kawa` |
| 18/11/2026 | 木村拓哉と工藤静香の結婚 | Kimura bất chấp phản đối cưới Kudo Shizuka | #30 | `2026-11-18-kimura-kudo` |
| 18/11/2026 | 日本中から嫌われた妻を守り続けた木村拓哉 | Kimura bảo vệ vợ suốt 26 năm | #31 | `2026-11-18-kimura-mamoru` |
| 19/11/2026 | 山口百恵と三浦友和 結婚46周年 | kỷ niệm 46 năm ngày cưới Momoe và Tomokazu | #35 | `2026-11-19-momoe-tomokazu` |
| 20/11/2026 | 高倉健と江利チエミ | Takakura Ken không bao giờ tái hôn sau Eri Chiemi | #36 | `2026-11-20-ken-chiemi` |
| 20/11/2026 | 夏目雅子と伊集院静 | hôn nhân một năm, người chồng giấu bệnh vợ đến cuối | #41 | `2026-11-20-natsume-ijuin` |
| 21/11/2026 | SMAP生謝罪「公開処刑」と呼ばれた映像 | buổi xin lỗi trực tiếp của SMAP | #44 | `2026-11-21-smap-shazai` |
| 21/11/2026 | ベッキー LINE流出で転落 | Becky mất tất cả vì tin nhắn LINE bị lộ | #45 | `2026-11-21-becky-line` |
| 21/11/2026 | 内田有紀が“しない”5つのこと | 5 điều Uchida Yuki không làm để giữ gương mặt trẻ | #51 | `2026-11-21-uchida-yuki` |
| 24/11/2026 | 葬式なのに目立とうとした女性芸能人3人 | 3 nữ nghệ sĩ gây chú ý ở đám tang | #62 | `2026-11-24-soshiki-medatsu` |
| 24/11/2026 | りくりゅうの本当の関係 | Riku-Ryu từ chiến hữu đến đính hôn | #65 | `2026-11-24-rikuryu` |
| 24/11/2026 | 中尾彬の最期と池波志乃 | vợ kể giây phút cuối của Nakao Akira | #70 | `2026-11-24-nakao-ikenami` |
| 24/11/2026 | DAIGOと北川景子、結婚10年 | lời cầu hôn 3 chữ KSK | #71 | `2026-11-24-daigo-kitagawa` |
| 26/11/2026 | 佐々木希が離婚しなかった理由 | vì sao Sasaki Nozomi không ly hôn Watabe Ken | #79 | `2026-11-26-sasaki-watabe` |
| 26/11/2026 | 小林麻央さんが旅立って9年、團十郎が再婚しない理由 | 9 năm sau khi Kobayashi Mao mất, Danjuro vẫn chưa tái hôn vì con gái | #81 | `2026-11-26-danjuro-mao` |
| 27/11/2026 | 妻を失って2年、後を追うように旅立った野村克也 | Nomura Katsuya mất 2 năm sau vợ Sachiyo, lời cảm ơn chưa nói được | #91 | `2026-11-27-nomura-sachiyo` |
| 27/11/2026 | 乳がんから11年、北斗晶と佐々木健介 | 11 năm sau ung thư vú, Hokuto Akira vẫn cười bên chồng Kensuke | #92 | `2026-11-27-hokuto-kensuke` |
| 28/11/2026 | 坂本九と妻・柏木由紀子「上を向いて歩こう」 | Sakamoto Kyu, ca sĩ Nhật duy nhất số 1 ở Mỹ, và người vợ ở lại sau tai nạn JAL 123 | #101 | `2026-11-28-sakamoto-kyu` |
| 28/11/2026 | 人気絶頂で引退した安室奈美恵 | Amuro Namie giải nghệ ở đỉnh cao, đúng ngày ra mắt, chưa từng quay lại | #102 | `2026-11-28-amuro-namie` |
| 01/12/2026 | 勝手に出された離婚届を、裁判で無効にさせた樹木希林 | Kiki Kirin ra tòa hủy đơn ly hôn chồng Uchida Yuya tự nộp; câu trả lời với con gái, lá thư đọc ở tang lễ, rồi chung một ngôi mộ | #123 | `2026-11-30-kiki-uchida` |
| 01/12/2026 | 清原和博、逮捕から10年後の今 | Series mới: cuộc sống của Kiyohara 10 năm sau khi bị bắt — trầm cảm, con trai bỏ bóng chày rồi cầm lại gậy vì bố, home run trước mặt bố, Tokyo Dome gọi tên ông 2025 | #133 | `2026-12-01-kiyohara-10nen` |
| 02/12/2026 | 西城秀樹が亡くなって8年、妻と3人の子どもの今 | Series kênh 3: gia đình Saijo Hideki 8 năm sau khi ông mất — đột quỵ 2003, chống gậy hát YOUNG MAN, con trai 14 tuổi khiêng quan tài, 2025 mặc đồ của cha hát Blue Sky Blue | #141 | `2026-12-02-saijo-hideki-8nen` |
| 02/12/2026 | 中山美穂が亡くなって2年、妹と一人息子の今 | Series kênh 3: em gái Shinobu và con trai của Nakayama Miho 2 năm sau khi chị mất — con ở lại Paris năm 2014, Shinobu đưa chị về nhà và gọi cháu về sau 10 năm, cháu gọi dì "Bu-chan?" và nắm tay mẹ, dì gói onigiri cho cháu mang về, Obon 2026 nướng bánh táo của chị, cháu nhắn "ありがとう！" | #145 | `2026-12-02-nakayama-miho-2nen` |
| 05/12/2026 | 神田沙也加さんを亡くした松田聖子が62歳で果たした静かな一歩 | Matsuda Seiko mất con gái duy nhất Kanda Sayaka ở Sapporo (12/2021), rút Kōhaku rồi âm thầm học luật hàm thụ Đại học Chuo mỗi đêm suốt 4 năm, tốt nghiệp cử nhân luật ở tuổi 62 (2024) và hát tiếp ever since | #172 | `2026-12-05-seiko-sayaka` |

## Lịch sử, đấu trí thời Sengoku (ĐÃ DỪNG 8/12/2026 — trước là kênh 5, không ghi video mới vào đây) (24 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 20/11/2026 | 一杯の茶の恩 大谷吉継と石田三成 | Otani Yoshitsugu liều mạng vì ơn một chén trà | #46 | `2026-11-20-otani-yoshitsugu` |
| 21/11/2026 | いちばん情けない顔 徳川家康としかみ像 | Ieyasu cho vẽ lại khuôn mặt thảm hại nhất của mình | #47 | `2026-11-21-ieyasu-shikami` |
| 21/11/2026 | 犬公方の本当の狙い 徳川綱吉 | Tướng quân Tsunayoshi và đạo luật thương chó | #48 | `2026-11-21-tsunayoshi-inu` |
| 21/11/2026 | 手の内を旗に書いた男 武田信玄と風林火山 | Takeda Shingen viết binh pháp lên cờ cho địch đọc | #53 | `2026-11-21-shingen-furinkazan` |
| 24/11/2026 | 是非に及ばず 織田信長と本能寺の変 | Oda Nobunaga bị gia thần phản bội ở chùa Honnō-ji | #60 | `2026-11-24-nobunaga-honnoji` |
| 24/11/2026 | 日本一の兵 真田幸村と大坂夏の陣 | Sanada Yukimura khiến Ieyasu phải nghĩ đến cái chết | #61 | `2026-11-24-yukimura-osaka` |
| 24/11/2026 | 神君伊賀越え 家康、人生最大の危機 | Ieyasu vượt núi Iga sau vụ Honnō-ji | #68 | — |
| 24/11/2026 | 死に装束の独眼竜 伊達政宗 | Date Masamune mặc áo tang ra gặp Hideyoshi | #69 | — |
| 24/11/2026 | 関ヶ原の戦い わずか半日の天下分け目 | Sekigahara: trận lớn nhất kết thúc trong nửa ngày | #72 | `2026-11-24-sekigahara` |
| 24/11/2026 | 桶狭間の戦い 二千で二万五千を破った信長 | Okehazama: Nobunaga 27 tuổi, 2 nghìn quân đánh tan 2,5 vạn | #74 | `2026-11-24-okehazama` |
| 24/11/2026 | 甲斐の虎・武田信玄 戦果トップ3 | Top 3 chiến tích huy hoàng nhất của mãnh hổ xứ Kai Takeda Shingen | #77 | `2026-11-24-shingen-top3` |
| 26/11/2026 | 第六天魔王・織田信長 最も苦しんだ戦いトップ3 | Top 3 trận chiến khó khăn nhất của Oda Nobunaga | #80 | `2026-11-26-nobunaga-top3` |
| 26/11/2026 | 農民から天下人へ 豊臣秀吉 | Hideyoshi: từ con nhà nông lên ngôi thiên hạ | #82 | `2026-11-26-hideyoshi` |
| 27/11/2026 | 主君を討ち、神として祀られた男 明智光秀 | Mitsuhide: giết chủ, rồi được thờ như thần | #89 | `2026-11-27-mitsuhide` |
| 27/11/2026 | 耐えて天下を取った男 徳川家康 | Ieyasu: nhẫn nhịn mà lấy được thiên hạ | #90 | `2026-11-27-ieyasu` |
| 27/11/2026 | 長篠の戦い 八時間で一万人を失った最強騎馬隊 | Trận Nagashino: kỵ binh mạnh nhất mất 1 vạn người trong 8 giờ (thử khung slide) | #98 | `2026-11-27-nagashino` |
| 28/11/2026 | 厳島の戦い 四千で二万を破った毛利元就 | Trận Itsukushima: Mōri Motonari 4 nghìn quân đánh tan 2 vạn | #99 | `2026-11-28-itsukushima` |
| 28/11/2026 | 小田原征伐 二十二万で北条百年を終わらせた秀吉 | Hideyoshi vây Odawara: 22 vạn quân, 100 ngày, nhà Hōjō đầu hàng | #100 | `2026-11-28-odawara` |
| 30/11/2026 | 大坂城の堀を埋めさせた家康 | Ieyasu lấp hào, chiếm thành Osaka chưa đầy nửa năm sau hòa ước | #113 | `2026-11-30-osaka-horiume` |
| 30/11/2026 | 備中高松城の水攻め | Hideyoshi dìm thành Takamatsu, thành chủ Muneharu tự sát trên thuyền | #114 | `2026-11-30-takamatsu-mizuzeme` |
| 01/12/2026 | 第二次上田合戦 二千五百で三万八千を足止めした真田昌幸 | Sanada Masayuki 2.500 quân giữ chân 38.000 quân Hidetada, khiến ông trễ trận Sekigahara | #122 | `2026-11-30-ueda-gassen` |
| 02/12/2026 | 16人で稲葉山城を乗っ取った竹中半兵衛 | Takenaka Hanbei chiếm thành Inabayama chỉ với 16 người, rồi trả thành và vào núi ở ẩn | #138 | `2026-12-02-hanbei-inabayama` |
| 02/12/2026 | 「敵に塩を送る」謙信と信玄 | Câu "gửi muối cho kẻ thù" sinh ra từ chuyện Kenshin bán muối cho nước của kẻ thù Shingen khi Kai bị cắt muối; Shingen dặn con dựa vào Kenshin, Kenshin khóc khi Shingen mất; Matsumoto nay vẫn có chợ あめ市 | #147 | `2026-12-02-kenshin-shio` |
| 03/12/2026 | 明治5年、12月が2日で終わった年 | Video lịch sử thuần đầu tiên (Minh Trị): năm Minh Trị 5 — Thiên hoàng ăn thịt bò, 10 người áo trắng xông vào Hoàng cung, Ginza cháy thành phố gạch, ai cũng phải đi học, tàu hỏa 53 phút; rồi chính phủ đột ngột đổi lịch, tháng 12 chỉ có 2 ngày (bớt 2 tháng lương quan chức) | #158 | `2026-12-03-meiji5-koyomi` |
| 05/12/2026 | 敵の処刑道具を持ち帰ろうとした徳川家康を一喝した家臣 | Ieyasu định mang hai cái vạc sắt dùng luộc tội nhân của nhà Takeda về thành, gia thần "Oni Sakuza" Honda Shigetsugu ra lệnh đập vỡ ngay tại bãi sông Abe và can gián thẳng mặt; Ieyasu cúi đầu nhận lỗi | #174 | `2026-12-05-ieyasu-ookama` |

## Luật ngầm (1 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 21/11/2026 | 番付一枚の天国と地獄 大相撲 | Sumo: tụt một bậc là mất lương, mất phòng | #49 | `2026-11-21-sumo-banzuke` |

## Địa danh (1 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 21/11/2026 | 人より人形が多い村 徳島・名頃 | Làng Nagoro: 20 người sống giữa hơn 300 con búp bê | #50 | `2026-11-21-nagoro-kakashi` |

## Khoảnh khắc đẹp của sao Nhật, trước nữa là tiểu sử (ĐÃ DỪNG 8/12/2026 — trước là kênh 4, không ghi video mới vào đây) (3 video)

Chỉ người nổi tiếng, không làm hoàng gia (chủ kênh, 01/12/2026). Video Thiên hoàng Naruhito (#66, 24/11/2026) làm trước
khi chia kênh, nay nằm ở bảng Hoàng gia Nhật.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 01/12/2026 | 顔を食べさせるヒーローを描き続けた、やなせたかし | Yanase Takashi: từ cái đói thời chiến và người em tử trận đến Anpanman cho người đói ăn chính khuôn mặt mình | #131 | `2026-12-01-yanase-anpanman` |
| 02/12/2026 | あなたに褒められたくて 高倉健と母 | Takakura Ken cả đời đóng phim chỉ để được mẹ khen, mẹ chưa từng khen; không kịp đưa tang, cắn xương mẹ; cuối sách gọi mẹ | #140 | `2026-12-02-takakura-haha` |
| 02/12/2026 | 「売名ですか？」と聞かれた杉良太郎の答え | Sugi Ryotaro bị phóng viên hỏi có phải làm từ thiện để nổi tiếng không: "Tất nhiên là để nổi tiếng"; chuyện năm 15 tuổi các cụ chắp tay; 79 tuổi vẫn nấu cà ri ở Noto | #150 | `2026-12-02-sugi-baimei` |
| 05/12/2026 | 大御所・志村けんが浜田雅功にだけ頭を叩かせた本当の理由 | Huyền thoại hài Shimura Ken chỉ cho phép một mình đàn em Hamada Masatoshi (Downtown) đánh đầu mình: vì trước mọi buổi quay Hamada luôn một mình tới phòng nghỉ cúi đầu chào lễ phép | #173 | `2026-12-05-shimura-hamada` |
| 07/12/2026 | 会社を辞めようと悩む新人アナを救った明石家さんまの意外なひと言 | Nữ phát thanh viên tân binh Ichiki Rena định bỏ nghề năm đầu vì áp lực được Akashiya Sanma cứu bằng một câu nói bất ngờ; 8 năm sau dẫn cạnh Sanma tuổi 71 và đếm số lần ông quay về bục MC | #185 | `2026-12-07-sanma-ichiki` |

## Doanh nhân, chính trị gia (ĐÃ DỪNG 3/12/2026 — trước là kênh 7, không ghi video mới vào đây) (7 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 26/11/2026 | パナソニックの生みの親 松下幸之助 | Cha đẻ của đế chế Panasonic | #85 | `2026-11-26-panasonic-konosuke` |
| 27/11/2026 | ダイソーの生みの親 矢野博丈 | Cha đẻ của Daiso: ôm nợ bỏ trốn, đổi việc 9 lần, rồi bán đồng giá 100 yên | #93 | `2026-11-27-daiso-yano` |
| 28/11/2026 | 新幹線の生みの親 十河信二 | Cha đẻ của tàu Shinkansen: khai bớt ngân sách trước quốc hội, rồi ngồi nhà xem tàu lăn bánh | #104 | `2026-11-28-shinkansen-sogo` |
| 30/11/2026 | ホンダの生みの親 本田宗一郎 | Cha đẻ của Honda: bị Toyota trả hàng, động đất, bộ chặn cửa, rồi thắng F1 | #115 | `2026-11-30-honda-soichiro` |
| 30/11/2026 | トヨタ帝国の誕生 織機工場の片隅から世界一へ | Toyota từ góc xưởng dệt thành đế chế: ý "cắt bỏ mọi lãng phí", Kaizen, Just-In-Time, "xe không bao giờ hỏng" (kiểu viết 7B, theo video mẫu chủ kênh gửi) | #116 | `2026-11-30-toyota-teikoku` |
| 01/12/2026 | ソニー帝国の誕生 焼け跡の一室からハリウッドへ | Sony từ căn phòng trong tòa bách hóa sót lại sau bom đạn: chỉ làm thứ công ty lớn không đụng tới (transistor, Walkman), rồi mua cả Hollywood (kiểu viết 7B, không có video mẫu) | #130 | `2026-12-01-sony-teikoku` |
| 02/12/2026 | ヒュンダイ帝国の誕生 牛を盗んだ若者から世界の自動車メーカーへ | Cha đẻ Hyundai Chung Ju-yung trộm bò bỏ nhà đi, từ giao gạo thành đế chế; ván cược bảo hành 10 năm ở Mỹ năm 1999 (kiểu viết 7B, dịch giữ nguyên kịch bản video mẫu chủ kênh gửi) | #152 | `2026-12-02-hyundai-teikoku` |

## Thảm họa (2 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 24/11/2026 | 史上最悪の大災害 第10位 タイタニック号の沈没 | Titanic và người Nhật duy nhất sống sót | #67 | — |
| 24/11/2026 | 史上最悪の大災害 第9位 ニオス湖の悲劇 | Hồ Nyos: khí độc giết hơn 1.700 người trong một đêm | #76 | — |

## Chuyện thật ít người biết 3選 & Đồ dùng (ĐÃ DỪNG 14/12/2026 — trước là kênh 9, không ghi video mới vào đây) (18 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 21/11/2026 | セリアの神商品ランキング | Kênh đồ dùng: 4 món Seria (khung mới) | #52 | — |
| 24/11/2026 | 大阪の激うまお土産 8〜5位 | Kênh đồ dùng: quà bánh Osaka | #59 | `2026-11-24-osaka-okashi` |
| 24/11/2026 | トップ10！マジで便利なセリアの神商品(10〜6位) | Kênh đồ dùng: 5 món Seria tiện lợi | #63 | `2026-11-24-seria-10-6` |
| 24/11/2026 | トップ10！大流行してたのに一瞬で見なくなったもの(10〜6位) | Kênh đồ dùng: 5 món từng gây sốt | #64 | `2026-11-24-boom-10-6` |
| 25/11/2026 | トップ10！大流行してたのに一瞬で見なくなったもの パート2(5〜1位) | Món từng gây sốt rồi biến mất, phần 2 | #78 | `2026-11-25-boom-5-1` |
| 26/11/2026 | トップ4！1000円払っても買って損なし ダイソーの神商品 | Kênh đồ dùng: 4 món Daiso đáng mua | #86 | `2026-11-26-daiso-top4` |
| 26/11/2026 | トップ4！マジで便利なセリアの神商品 | Kênh đồ dùng: 4 món Seria tiện lợi (bản top 4) | #87 | `2026-11-26-seria-top4` |
| 27/11/2026 | トップ3！一度は行くべき食べ放題チェーン店 | Kênh đồ dùng: 3 chuỗi quán buffet nên đi một lần (ゆず庵, ワンカルビ, 牛角) | #96 | `2026-11-27-tabehoudai-top3` |
| 27/11/2026 | トップ3！芸能人がプロデュースして大コケした悲惨な飲食店 | 3 quán của người nổi tiếng thất bại thảm (濱家, かつみ・さゆり, 元木大介) | #97 | `2026-11-27-geinin-koke-top3` |
| 28/11/2026 | トップ3！期待して食べたらガッカリしたご当地グルメ | Kênh đồ dùng: 3 đặc sản địa phương ăn rồi thất vọng (Toyama Black, Goya Champuru, mì Ý sốt sệt) | #105 | `2026-11-28-gotouchi-top3` |
| 28/11/2026 | トップ3！いつの間にか消えた日本のチェーン店 | Kênh đồ dùng: 3 chuỗi cửa hàng biến mất (Kozo Sushi, Cowboy Kazoku, Glicoa) | #106 | `2026-11-28-kieta-chain-top3` |
| 2/12/2026 | 昭和に食べてた懐かしのアイス8選（5〜8） | Kênh đồ dùng, video tự làm mỗi sáng từ hộp video mẫu: 4 cây kem thời Showa (Delicious, Akagi Shigure, 3色トリノ, Lady Borden) | #134 | `2026-12-02-showa-ice-5-8` |
| 3/12/2026 | ガキの頃ばぁちゃん家で食ったなんか不味いお菓子8選（1〜4） | Kênh đồ dùng, video tự làm mỗi sáng từ hộp video mẫu: 4 món bánh kẹo 'dở' ở nhà bà (生姜せんべい, 一口マグロ, 動物ヨーチ, 甘食) | #146 | `2026-12-03-baachan-okashi-1-4` |
| 3/12/2026 | 今より、昭和の方が恵まれていたこと3選 | Kênh đồ dùng, dạng mới theo kênh @不思議な探究者 (khung `showa`, làm lại video mẫu bằng ảnh của mình): 3 cái thời Showa sướng hơn bây giờ (giá sinh hoạt rẻ, việc làm suốt đời, lương hưu và lãi tiết kiệm 8%) | #155 | `2026-12-03-showa-megumare` |
| 3/12/2026 | バブル時代には当たり前だった、今では信じられないこと3選 | Kênh đồ dùng, dạng mới (khung `showa`): 3 chuyện thời bong bóng (sinh viên được mời đi Hawaii, アッシー・メッシー・ミツグくん, lãi tiết kiệm 6,08%) | #156 | `2026-12-03-bubble-shinjirarenai` |
| 3/12/2026 | 日本に実在した、幻の民族3選 | Kênh đồ dùng, dạng mới (khung `showa`): 3 dân tộc 'biến mất' ở Nhật (Sanka, Ainu, Lưu Cầu) | #157 | `2026-12-03-maboroshi-minzoku` |
| 4/12/2026 | 想像の5倍便利 100円なのに凄いSeria神商品8選（1〜4） | Kênh đồ dùng, video tự làm mỗi sáng từ hộp video mẫu: 4 món Seria (túi エンボスキッチンパック, thanh chặn khe cửa, khăn microfiber, nắp silicone) | #161 | `2026-12-04-seria-souzou-1-4` |
| 05/12/2026 | 日本に実在した、地図から人が消えた場所3選 | Matsuki, Tokuyama và đảo Hashima sau khi người dân rời đi | #178 | `2026-12-05-chizu-kieta-3sen` |

## Kinh tế: giải thích chuyện tiền (1 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 29/11/2026 | なぜ円安は止まらないのか 4つの理由 | Vì sao đồng yên mất giá mãi: lãi suất, năng lượng, thâm hụt kỹ thuật số, NISA (video thử đầu tiên của kênh) | #108 | `2026-11-29-enyasu-naze` |

## Đời sống thời Edo (ĐÃ DỪNG 4/12/2026 — trước là kênh 6, không ghi video mới vào đây) (5 video)

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 29/11/2026 | 宵越しの銭は持てなかった 江戸の野菜売りの一日の家計 | Sổ chi tiêu một ngày của người gánh rau thời Edo theo 『文政年間漫録』: vốn 600–700 văn, gạo 200, miso 50, kẹo 12–13, còn 100–200 (video thử đầu tiên của kênh) | #109 | `2026-11-29-edo-yoigoshi` |
| 01/12/2026 | 白いご飯が生んだ病「江戸わずらい」 | Dân Edo ăn cơm trắng 5 hợp mỗi ngày nên mắc 'bệnh Edo' (tê phù), về quê thì khỏi; tướng quân Iemochi chết vì nó năm 21 tuổi, 30/31 răng sâu (kịch bản mẫu của kênh 6) | #128 | `2026-12-01-edo-wazurai` |
| 02/12/2026 | 嫁をもらえなかった江戸の男たち | Edo 300 năm trước: 32 vạn đàn ông, 18 vạn phụ nữ; người học việc chưa lên quản lý thì chưa được lấy vợ, phụ nữ được chọn chồng, đàn ông ăn quán vỉa hè, thuê cả khố | #137 | `2026-12-02-edo-dokushin` |
| 02/12/2026 | アレクサンドロス大王がうらやんだ男、ディオゲネス | Alexander Đại đế chỉ ghen tị với Diogenes sống trong cái chum: "tránh ra, che nắng của tôi", "nếu ta không phải Alexander, ta muốn làm Diogenes"; vứt cả cái chén, cầm đèn giữa ban ngày tìm người, bị bán làm nô lệ; hai người chết cùng ngày (video đầu dạng chuyện lịch sử thế giới + bài học, khung vuông) | #142 | `2026-12-02-diogenes` |
| 02/12/2026 | 土用の丑の日のうなぎは、客の来ない店から始まった | Tục ăn lươn ngày Sửu mùa hè bắt đầu từ một quán lươn ế khách: Hiraga Gennai bảo dán giấy 「本日、土用丑の日」, người Edo tin ăn món có chữ 'u' thì không bị ốm mùa hè; nhưng nghìn năm trước Ōtomo no Yakamochi đã làm thơ khuyên bạn gầy ăn lươn, 'đừng để nước cuốn trôi' | #149 | `2026-12-02-doyo-unagi` | (dựng lại 03/12/2026 ở khung `band`, zoom nhẹ)

## Bí ẩn Nhật Bản top 3 (ĐÃ DỪNG 4/12/2026 — trước là kênh 8, không ghi video mới vào đây) (4 video)

Kênh mới từ 30/11/2026 (khung `nazo`, `CLAUDE.md` block 10). Mỗi video thêm một dòng, ghi cả ba bí mật trong cột "Ý chính"
(một bí mật đã kể thì không kể lại ở video khác).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 01/12/2026 | 見てはいけない日本の秘密3選 | (1) kiếm Kusanagi: đến Thiên hoàng cũng không được nhìn, bị trộm năm 668, quẻ bói "lời nguyền của kiếm"; (2) cột thiêng 心御柱 dưới sàn đền Ise: lễ nửa đêm, không chống đỡ gì, túp lều trên đất cũ; (3) đảo Kudaka: không mang đá ra khỏi đảo, lễ Izaiho 12 năm một lần dừng từ 1978, 2026 lại là năm Ngọ | #132 | `2026-12-01-nazo-miteha` |
| 02/12/2026 | 触れてはいけない日本の秘密3選 | (1) gò mộ Masakado ở Ōtemachi: công ty kê bàn không quay lưng về gò mộ, sau động đất 1923 Bộ Tài chính phá gò thì bộ trưởng và quan chức lần lượt chết; (2) đảo Ōkunoshima: bị xoá khỏi bản đồ thời chiến, làm khí độc từ 1929, nay có hàng trăm con thỏ; (3) núi Miwa: chính ngọn núi là thần, chỉ người đeo băng trắng được leo, cấm chụp ảnh và ăn uống, đền Ōmiwa không có chính điện | #135 | `2026-12-02-nazo-fureteha` |
| 02/12/2026 | 破ってはいけない日本の掟3選 | (1) núi Ōmine: cổng 「女人結界」 cấm phụ nữ, tu đu người ra vách đá, Minh Trị ra lệnh bỏ năm 1872 nhưng núi vẫn giữ luật 1300 năm; (2) Miyajima: xưa cấm sinh con và chôn người trên đảo, nay vẫn không có mộ, người chết chôn ở bờ bên kia; (3) đền Izumo: tháng thần tụ về người dân sống lặng lẽ, chính điện tương truyền cao 48 m, năm 2000 đào được cột 3 thân tuyết tùng đường kính 3 m | #148 | `2026-12-02-nazo-yaburuna` |
| 03/12/2026 | 江戸時代に本当に記録された、ありえない出来事3選 | (1) Torakichi 7 tuổi thấy ông lão chui vào hũ bay lên trời, theo vào hũ thì tới núi thiên cẩu, Hirata Atsutane chép thành sách 仙境異聞; (2) Katsugorō 8 tuổi nói kiếp trước là Tōzō chết năm 6 tuổi ở làng bên, tìm ra Tōzō có thật, cậu tự đi đúng nhà và biết cái cây trước nhà là mới trồng, mộ Tōzō còn ở Hino; (3) thuyền rỗng うつろ舟 dạt vào bờ Ibaraki năm 1803, cửa kính, cô gái tóc đỏ ôm hộp, dân làng đẩy thuyền ra khơi, tháng 9/2026 công bố thêm bản ghi 沿海紀聞 (video thử cách làm mới: ~30 ảnh, 10 video AI) | #159 | `2026-12-03-nazo-kiroku` |

## Vụ án chấn động (ĐÃ DỪNG 4/12/2026 — trước là kênh 13, không ghi video mới vào đây) (4 video)

Kênh mới từ 30/11/2026 (khung `jiken`, `CLAUDE.md` block 11). Hai kịch bản mẫu đã duyệt, chưa dựng trọn video: 秋葉原通り魔事件,
京アニ放火殺人事件 (bản thử 12,7 giây: `2026-11-30-thu-jiken-kyoani`, phiếu #117).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 1/12/2026 | 秋葉原通り魔事件 「時間です」の23分後 | Katō Tomohiro lao xe tải vào phố đi bộ Akihabara rồi đâm người, 7 chết, 10 bị thương, chỉ để trả đũa những kẻ mạo danh hắn trên mạng | #127 | `2026-12-01-akihabara-torima` |
| 2/12/2026 | 座間9人殺害事件 「死にたい」若者を狙った男 | Shiraishi Takahiro dụ những người trẻ viết 'muốn chết' trên Twitter về phòng, giết 9 người trong 2 tháng chỉ vì tiền và dục vọng | #139 | `2026-12-02-zama-shiraishi` |
| 3/12/2026 | 医学部9浪 母親殺害事件 「モンスターを倒した」 | Kiryū Nozomi bị mẹ ép thi y khoa suốt 9 năm, bị đánh, bị tịch thu điện thoại, bị bắt từ chối việc y tá; đêm ấy cô giết mẹ rồi viết lên mạng 'đã hạ được con quái vật' (luật mới 3/12: kể đời hung thủ như con đường dẫn tới vụ án) | #151 | `2026-12-03-shiga-9ronin` |
| 3/12/2026 | 世田谷一家殺害事件　男はアイスを食べていた | Năm 2000 ở Setagaya, gã đàn ông giết cả nhà 4 người rồi ở lại ăn kem trong tủ lạnh; để lại nhiều dấu vết mà 25 năm vẫn chưa biết tên (video đầu tiên vẽ 2D bằng Remotion, vụ chưa bắt được hung thủ) | #154 | `2026-12-03-setagaya-ikka` |

## Tâm lý học / truyện kinh dị (ĐÃ DỪNG 4/12/2026 — trước là kênh 14, không ghi video mới vào đây) (3 video)

Kênh mới từ 30/11/2026 (`CLAUDE.md` block 12). Kịch bản mẫu 八尺様 đã duyệt, mới dựng thử 20,8 giây
(`2026-11-30-thu-kaidan-hasshaku`, phiếu #118). Từ 2/12/2026 kênh làm video tâm lý học, vẽ 2D bằng Remotion: kịch bản
nằm ở `doodle/stories/<tên>/story.json` và `doodle/remotion/src/` của `japan-remix-video-factory`, không ở `stories/`.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 1/12/2026 | 八尺様 「ぽぽぽ」と笑う、身長2メートル40センチの女 | Truyện ma mạng 2008: người đàn bà cao 2m4 đội mũ trắng cười 'ぽぽぽ' nhắm vào chàng trai về quê; cả nhà đưa cậu ra khỏi làng (hook và 4 câu thoại dùng tiếng gốc của phim) | #129 | `2026-12-01-hasshaku` |
| 2/12/2026 | 人の目が気になる人に起きている3つの錯覚 | Vì sao mình sợ ánh mắt người khác: hiệu ứng ánh đèn sân khấu, ảo giác trong suốt, sợ bị đánh giá thấp, kể qua một lần vấp lời trong cuộc họp | #143 | `2026-12-02-hitonome-sakkaku` (remix: `doodle/stories/hitonome-sakkaku`) |
| 3/12/2026 | 嘘をつく人に、自分でボロを出させる6つの方法 | 6 cách khiến người nói dối tự lộ sơ hở khi không có bằng chứng, quanh một tình huống: người yêu nói "hôm nay tăng ca" (rút từ video tiếng Việt chủ kênh gửi, 123 s) | #153 | `2026-12-03-uso-boro` (remix: `doodle/stories/uso-boro`) |

## Hậu trường Hoàng gia Nhật (ĐÃ DỪNG 8/12/2026 — trước là kênh 7, không ghi video mới vào đây; loại này làm tiếp ở kênh 1, ghi vào bảng kênh 1) (9 video)

Kênh 7 từ 3/12/2026 (`CLAUDE.md` block 7H): hoàng gia Nhật, kể lại từ video dài chủ kênh gửi. Chuyện đã làm ở bảng
"Hoàng gia Nhật" (kênh 1) thì không làm lại ở đây, và ngược lại.

**8/12/2026**: chủ kênh cho biết các video gần đây của bảng này (#176, #188–#194) đã đăng ở **kênh 1**, không phải kênh 7.
Từ ngày đó, video loại này làm cho kênh 1 thì mở phiếu kênh 1 và ghi vào bảng kênh 1 ở trên, không ghi thêm vào đây.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 03/12/2026 | 短すぎるベールの雅子さまを救った喜久子さま | Vụ khăn voan ngắn của bà Masako ở tang lễ Hoàng thái hậu Kōjun năm 2000; bà Kikuko (88 tuổi) thay khăn cho bà, rồi viết bênh bà khi Aiko ra đời (từ video 24 phút chủ kênh gửi) | #160 | `2026-12-03-veil-kikuko` |
| 05/12/2026 | 批判の渦中で雅子さまを守り抜いた紀宮さまの会見 | Sayako lên tiếng về Masako trong thời gian dưỡng bệnh | #176 | `2026-12-05-sayako-2004-kaiken` |
| 07/12/2026 | 批判の渦中にいた雅子さまを支えたエリザベス女王の招待 | Giữa tâm bão chỉ trích thời gian dưỡng bệnh, Nữ hoàng Anh Elizabeth II gửi thư mời bà Masako sang tĩnh dưỡng và là nguyên thủ đầu tiên gửi quốc thư mời thăm cấp Nhà nước thời Reiwa; lễ quốc tang 2022, chuyến thăm Anh 6/2024 và bó hoa cảm tạ tại nhà nguyện Windsor | #188 | `2026-12-07-elizabeth-masako` |
| 07/12/2026 | 11年間も海外公務から離れていた雅子さまを動かしたマキシマ王妃の電話 | Hoàng hậu Hà Lan Máxima đón bà Masako sang tĩnh dưỡng năm 2006, gọi điện thoại trực tiếp năm 2013 giúp bà trở lại công vụ quốc tế sau 11 năm, ôm chúc mừng ở lễ đăng quang 2019 và tái ngộ tại Hà Lan tháng 6/2026 | #189 | `2026-12-07-maxima-masako` |
| 07/12/2026 | 「美智子さまが雅子さまを叱った」という報道に宮内庁が出した異例の抗議文 | Tháng 1/2016 báo tuần bịa chuyện tối sinh nhật Thiên hoàng bà Michiko gọi riêng bà Masako sang phòng khác quở trách; bà Michiko phá vỡ sự im lặng nhiều năm, cả gia đình làm chứng và Cung Nội Sảnh đăng hai văn bản chính thức yêu cầu thu hồi bài báo để bảo vệ bà Masako | #190 | `2026-12-07-michiko-masako-2016` |
| 07/12/2026 | 批判の矢面に立ち続けて雅子さまの盾となった側近と遺された最後の手記 | Cựu Đại sứ Hà Lan, Đông cung Đại phu Komachi Kyōji đứng làm tấm khiên ở họp báo hằng tuần suốt 5 năm bảo vệ bà Masako trước báo tuần; mất tháng 2/2026 ở tuổi 80, để lại di bút đăng báo Mainichi ngay trước chuyến thăm Hà Lan tháng 6/2026 của bà Masako | #191 | `2026-12-07-komachi-masako` |
| 07/12/2026 | 宮中晩餐会の張りつめた席次で雅子さまと愛子さまを支えた信子さまの振る舞い | Tại Quốc yến tháng 3/2025, giữa bầu không khí căng thẳng không nhìn mặt hai con gái ruột ở bàn xa, Công nương Nobuko chủ động trò chuyện ấm áp xóa tan căng thẳng cho Công chúa Aiko ngay lần đầu dự tiệc trước ánh mắt an tâm của Hoàng hậu Masako; tháng 2/2026 cả gia đình Thiên hoàng mặc đồ đồng điệu tới triển lãm bonsai đáp lễ | #192 | `2026-12-07-nobuko-bansankai` |
| 07/12/2026 | 15年ぶりの赤十字大会で雅子さまを救った退場直前の予定外の行動 | Tháng 5/2018 bà Masako trở lại Đại hội Chữ thập đỏ toàn quốc sau 15 năm giữa ánh mắt hoài nghi của báo tuần; ngay trước lúc rời sân khấu bà Michiko bất ngờ dừng lại gọi bà Masako lên cạnh mình, đặt tay lên cánh tay giới thiệu Hoàng hậu kế tiếp trước hàng nghìn người; nay bà Masako đứng giữa sân khấu còn Công chúa Aiko làm nhân viên hỗ trợ phía hậu trường | #193 | `2026-12-07-sekijuji-baton` |
| 07/12/2026 | 療養中の雅子さまを抱えるご一家への宮内庁トップの苦言と記者を黙らせた会見の一言 | Tháng 2/2008 Chánh văn phòng Cung Nội Sảnh Haketa mở họp báo công khai trách gia đình Thái tử ít đưa Aiko vào cung giữa lúc bà Masako đang dưỡng bệnh; 8 ngày sau tại họp báo sinh nhật, Thái tử hai lần chặn đứng câu hỏi xoáy bằng câu nói "Đó là chuyện riêng trong gia đình" để bảo vệ bà Masako và bé Aiko 6 tuổi trước ngày nhập học | #194 | `2026-12-07-naruhito-2008-kaiken` |

## Ký ức Shōwa, 今ならありえない昭和の〇〇4選 (ĐÃ DỪNG 8/12/2026 — trước là kênh 6, không ghi video mới vào đây) (1 video)

Luật: `CLAUDE.md`, block "Lịch sử B … — CHANNEL 6" (ký ức trường lớp, tiệm kẹo, gia đình, tàu xe thời Shōwa `1955–1989` đối chiếu thời nay, dựng bộ tranh AI hoạt hình hoài niệm khung `dagashi`). Bảng "Đời sống thời Edo" phía trên là dạng cũ (đã dừng).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 05/12/2026 | 今なら一発アウトな、昭和の冬の学校4選 | Bốn ký ức mùa đông ở trường học thời Shōwa | #175 | `2026-12-05-showa-fuyu-gakko` |

## Bí ẩn khoa học và khảo cổ, 深淵のアーカイブ (ĐÃ DỪNG 8/12/2026 — trước là kênh 8, không ghi video mới vào đây) (1 video)

Luật: `CLAUDE.md`, block "Lịch sử C … — CHANNEL 8" (làm cả dạng `…3選` lẫn bài 1 câu chuyện sâu trong khung tràn viền `shinen`, bộ ảnh AI dọc `9:16` điện ảnh). Bảng "Bí ẩn Nhật Bản top 3" phía trên là dạng cũ trước 4/12/2026 (không làm trùng lại các đề tài đã đăng ở đó).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 05/12/2026 | 現代でも再現できない、日本の超絶技術3選 | Chén Yōhen Tenmoku, thép tamahagane và đồng hồ vạn niên | #177 | `2026-12-05-chozetsu-gijutsu-3sen` |

## Bóng chày và thể thao Nhật (ĐÃ DỪNG 8/12/2026 — trước là kênh 10, không ghi video mới vào đây) (1 video)

Luật: block "Người nổi tiếng C … — CHANNEL 10" (1 trận / 1 khoảnh khắc duy nhất từ radar YouTube 2 tuần, không lùi kể tiểu sử cũ). Bài `rikuryu` (#65) và `kiyohara-10nen` (#133) đã đăng ở bảng kênh 3 trước khi chia kênh, không làm lại.

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 05/12/2026 | 敵地4万人の大ブーイングを一瞬で黙らせた大谷翔平の振る舞い | Ohtani đáp trả tiếng la ó tại Toronto bằng cú home run | #179 | `2026-12-05-ohtani-booing` |
| 07/12/2026 | 前日に96球を投げた山本由伸がワールドシリーズ最終戦で見せた中0日の覚悟 | Yamamoto Yoshinobu vừa ném 96 quả hôm trước vẫn lên gò nghỉ 0 ngày ở ván 7 World Series 2025, đáp một chữ "Daijobu" với HLV Roberts rồi ném hết hiệp 11 đưa Dodgers vô địch và giành MVP | #186 | `2026-12-07-yamamoto-ws-rento` |

## Lòng tốt của người Nhật (ĐÃ DỪNG 8/12/2026 — trước là kênh 11, không ghi video mới vào đây) (0 video)

Luật: `CLAUDE.md`, block "Người nổi tiếng D … — CHANNEL 11" (1 khoảnh khắc đời thường thật của người dân Nhật làm khách nước ngoài xúc động, bộ ảnh AI đường phố Nhật khung `omotenashi`).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 05/12/2026 | 「これが本当の先進国なんだよ」日本の路線バスでイタリア人男性が見た光景 | Du khách Ý lặng người trên chuyến xe buýt thường ở Nhật: tài xế bước xuống đặt dốc, dìu và cố định xe lăn cho hành khách, xe đứng yên khoảng 3 phút mà không một hành khách nào thở dài hay sốt ruột; anh viết "sự trưởng thành và giàu có thật sự của xã hội hiện ra trong vài phút bình thường như thế" | #180 | `2026-12-05-italia-rosen-bus` |

## Gia đình Thiên hoàng Reiwa (ĐÃ DỪNG 8/12/2026 — trước là kênh 13, không ghi video mới vào đây) (0 video)

Luật: block "Hoàng gia 3 … — CHANNEL 13". Bảng "Vụ án chấn động" là dạng cũ (đã dừng).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 05/12/2026 | 救急車が迫った瞬間、天皇ご夫妻の車列が見せた予想外の対応 | Năm 2023, xe cứu thương hú còi phía sau đoàn xe hộ tống Thiên hoàng Naruhito và Hoàng hậu Masako: xe cảnh sát dẫn đầu rồi cả xe Ngự dụng gắn huy hiệu hoa cúc tấp vào lề dừng hẳn nhường đường; ý nguyện "ưu tiên tính mạng người dân hơn việc đi lại của chúng tôi" | #181 | `2026-12-05-heika-kyukyusha` |
| 07/12/2026 | 16か国の大使が見守る鴨場接待で起きたハプニングと愛子さまの神対応 | Tháng 12/2025 tại Saitama Kamoba, lần đầu Công chúa Aiko một mình đón đoàn ngoại giao 16 nước bằng tiếng Anh không cần phiên dịch: chú vịt trời không chịu bay, câu hỏi "Có sao không ạ?" hóa giải căng thẳng và sợi chỉ trắng cầu phúc từ Lào trên cổ tay trái | #187 | `2026-12-07-aiko-kamoba` |

## Người hùng giữa lằn sinh tử (ĐÃ DỪNG 8/12/2026 — trước là kênh 14, không ghi video mới vào đây) (1 video)

Luật: `CLAUDE.md`, block "Hoàng gia 4 … — CHANNEL 14" (chuyện thật 1 người dám đi ngược đám đông / đánh đổi tất cả để cứu mạng người, khung trang trắng ô vuông `mochi`). Bảng "Tâm lý học / truyện kinh dị" phía trên là dạng cũ (đã dừng).

| Ngày | Chuyện (tiếng Nhật) | Ý chính | Phiếu | Tên kịch bản |
| --- | --- | --- | --- | --- |
| 05/12/2026 | 「税金の無駄だ」と批判されながら15メートルの壁を造り抜いた村長 | Trưởng làng Fudai Wamura Kōtoku bị chê "phí tiền thuế" vẫn xây cổng chắn sóng 15,5 m; 11/3/2011 cổng chặn sóng thần, cả làng 3000 người bên trong không ai chết | #182 | `2026-12-05-fudai-15m-suimon` |

## Phim, truyện (0 video)

_Chưa có video nào._


## Bản thử, bản mẫu (không tính là video)

`2026-12-08-thu-bbs-3man`, `2026-12-08-thu-2ch-gibo`, `2026-12-08-thu-countdown-shuden` (bản thử 3 khung mới, 8/12/2026),
`2026-12-09-thu-xpost-41nin` (bản thử khung `xpost` của kênh 13, 9/12/2026, chữ của video mẫu chủ kênh gửi), `2026-12-09-thu-xpost-anh` (bản thử thứ hai, được chủ kênh chốt: chữ hiện theo giọng, mỗi câu một tranh nhảy ra), `2026-12-12-thu-ikimono-anh` (kênh 13, chỉ tìm ảnh 3 con vật, không dựng), `2026-12-12-thu-ikimono-guso` (bản thử khung `ikimono` của kênh 13, 16 giây, con ダイオウグソクムシ, được chủ kênh chốt), #1 日銀が利上げ, `2026-11-25-test-voice-himari`, `2026-11-25-test-voice-no7`, `2026-11-25-test-voice-samples`, `mau-boj`
