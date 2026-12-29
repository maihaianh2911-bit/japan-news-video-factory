# KÊNH 10 (`style: "misuteri"` — `Cinema v5.0`) — Bí Ẩn Lịch Sử Nhật Bản, Thánh Địa Cấm Bước Chân (`禁足地`), Cổ Vật (`オーパーツ`) & Lịch Sử Bị Phong Ấn (`@sports_meibamen` → `夜更かし歴史ミステリー`)

> [!IMPORTANT]
> **Trạng thái Khóa Cứng `Cinema v5.0` (`29/12/2026` — `KENH-10-MISUTERI` · Chuẩn 1:1 `@yofukashi_misuteri` `2.5M` Views · Điện Ảnh Tối `9:16` `+30%` `warpAffine` + Sương Đêm & Đốm Lửa Linh Hồn + `中央大見出し` Đỏ Huyết Kèm Furigana `ルビ`):**
> 1. **Đại tu 100% từ khung đền chùa/phép tắc cũ (`jinja`) sang Điện Ảnh Bí Ẩn Lịch Sử Đêm Khuya (`news/misuteri.py`)**:
>    - **`100%` Full-Bleed `9:16` (`1080×1920`) Dark-Cinema AI Visuals**: Bầu không khí u tịch huyền bí, góc tối vignette điện ảnh + hạt phim `35mm`, kết hợp **sương mù đa lớp trôi ngược chiều (`volumetric counter-drifting mist banks`)** và **đốm tàn lửa/linh quang vàng cổ & đỏ thẫm (`antique-gold & crimson spirit/ember motes`)** sống động ở 30fps.
>    - **Chuyển động Camera `+28% .. +34%` (`~+30%`) Mạnh Mẽ & Mượt Tuyệt Đối**: Dùng 1 lượt float32 `cv2.warpAffine(..., flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)` kết hợp pan chéo/dọc `11%..16%`, vận tốc mở ngay từ Frame 0 (`_motion_curve` `de/du = 1.35`), khóa `"fx": {"depth": false}` (`0` rách viền 2 lớp, `0` rung giật, `0` chớp biên cắt).
> 2. **Typography Đặc Trưng `@yofukashi_misuteri` (`0` Hộp Băng-rôn Đỉnh Che Tranh)**:
>    - **Đại Tiêu Đề Giữa Màn Hình (`中央大見出し` + Furigana `ルビ`)**: Khai báo qua `scenes[*].misuteri: {"lead": "...", "title": "...", "ruby": [["仁徳天皇陵", "にんとくてんのうりょう"]]}`. Chữ `ShipporiMinchoB1-ExtraBold` **Đỏ Huyết `#E11D24`** + dòng dẫn **Trắng Ngà `#F8FAFC`** chính tâm `cx = 540` (`y ~ 760..910`), viền đen dày `12–14px` + bóng tỏa tối sâu, chữ **Furigana `ルビ` trắng viền đen** đặt chuẩn xác phía trên từng cụm Hán tự khó đọc; tự mờ sạch sau Cảnh 1 hoặc chỉ bật lại khi lật mở cổ vật/từ khóa chấn động mới.
>    - **Phụ Đề Thuyết Minh Đáy (`cx = 540, y ~ 1250..1345`)**: `ShipporiMinchoB1-ExtraBold` `58–62px` viền đen `12px` (`0` hộp nền đục, `0` dấu `。、` thừa, nét `100%` ngay từ Frame 0 trong Safe-Zone `x = 120..920, y < 1460`), tự động tô **Vàng Cổ `#FFCF56`** cho niên đại/kích thước và **Đỏ Thẫm `#F04438`** cho từ khóa cấm địa/bí ẩn.
> 3. **LUẬT SẮT MỞ KỊCH BẢN `0.0s` — ĐẶT TÊN ĐẤT CẤM / CỔ VẬT LÊN NGAY VẾ ĐẦU (`Subject-First Hook`, Chốt `29/12/2026`):**
>    - **CẤM TUYỆT ĐỐI cấu trúc mệnh đề định ngữ rào trước `30+` chữ rồi mới nhả tên chủ thể ở cuối Câu 1**!
>      - ❌ **SAI (`BAD` — giấu tên chủ thể suốt 4 giây đầu):** `島そのものが神の体とされ、令和の今も上陸が禁じられている絶海の禁足地、沖ノ島。`
>    - **BẮT BUỘC xướng thẳng tên Vùng Đất Cấm / Cổ Vật / Bí Ẩn ngay trong vế đầu tiên (`0.0 – 1.8s`)**, khớp 1:1 với dòng chữ Đỏ Huyết `中央大見出し` đang nổ giữa màn hình, rồi lập tức bồi lý do vì sao nó đáng sợ / bị nhà nước phong tỏa / chưa thể giải mã:
>      - ✅ **CHUẨN (`GOOD` — khớp mắt nhìn & tai nghe ngay giây `0.0s`):** `絶海の禁足地『沖ノ島』――島そのものが神の体とされ、令和の今も一般人の上陸が固く禁じられている場所だ。`

---

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok Nhật đối chiếu | Link kênh | Kỷ lục View / Save | Tinh hoa áp dụng vào Kênh 10 (`style: "misuteri"` `v5.0`) |
| --- | --- | --- | --- |
| **`@yofukashi_misuteri`** *(夜更かしミステリー)* | https://www.tiktok.com/@yofukashi_misuteri | `94.7K – 2.5M` views | Chuẩn mẫu 1:1: Full-bleed `9:16` u tối điện ảnh, camera đẩy sâu `+30%`, `中央大見出し` Mincho Đỏ Huyết `#E11D24` có chữ `ルビ` trắng trên đỉnh Hán tự, phụ đề Mincho nổi sắc lạnh không hộp đen. |
| **`@zoku.zoku8`** *(日本の禁足地・歴史の闇)* | https://www.tiktok.com/@zoku.zoku8 | `402.2K` views · `157.9K` tim (`#禁足地`) | Xoáy vào các khu lăng mộ/rừng cấm có thật tại Nhật được nhà nước hoặc truyền thuyết phong ấn hàng trăm năm, cắt kết lạnh đầy dư âm (`ピーク切り`). |

---

## 1. Thông Số Kỹ Thuật & Ranh Giới Đề Tài (`news/misuteri.py` + `misuteri_problems`)

| Hạng mục | Chuẩn khóa cứng `Cinema v5.0` |
| --- | --- |
| **Khung & Con Dấu (`kicker`)** | `"style": "misuteri"` · `"kicker"` thuộc: **`歴史ミステリー`** · **`封印された歴史`** · **`古代のオーパーツ`** · **`聖域と禁足地`** |
| **Chuyển động & VFX** | `"fx": {"motion": true, "depth": false, "text": true, "face": true}` (`misuteri_problems` chặn cứng `fx.depth: true`). Bài `64–72s` bắt buộc **`>= 6` scenes** và **`>= 14` cú cắt `file:` AI `9:16` dark-cinema** (`18–22` shots khuyến nghị, `strictly zero text/kanji inside artwork`). |
| **Đại tiêu đề `misuteri`** | `scenes[0].misuteri` bắt buộc có `"title"` (Đỏ Huyết `#E11D24`) + `"lead"` (Trắng Ngà) + `"ruby": [["漢字", "よみ"], ...]`. Có thể điểm thêm `misuteri` ở 1–2 cảnh cao trào lật mở cổ vật giữa bài. |
| **Giọng đọc & Nhịp thở** | `VOICEVOX:青山龍星` · `"pace": {"speed": 1.12, "line_pause": 0.22, "scene_pause": 0.28}` (khung cho phép `speed: 1.06–1.20`) · `"voice": 2.4` · BGM `owner-flute-1-long.mp3` hoặc `kagaku-scifi-tension.mp3` (`"volume": 0.38–0.46`, cấm nhạc hài/Satie/Bach). |
| **Văn thể & Thời lượng** | **Câu 1 (`0.0s`) bắt buộc tuân thủ `Subject-First Hook`** (xướng tên cấm địa/cổ vật ngay `0.0–1.8s` đầu câu khớp `misuteri.title`, cấm mệnh đề bổ ngữ dài đẩy tên chủ thể xuống cuối câu!). Câu gọn đanh `<= 46` chữ, `100%` có `"say"` thuần kana chuẩn phát âm sử học/Thần đạo NHK, tổng **`>= 430` chữ & `>= 540` mora** (vùng ngọt `455–510` chữ = `64–72s`). **Tường lửa đề tài**: `0%` phép tắc lễ Tết 3 ngày / bao phong bì thông thường — tập trung `100%` vào **Bí ẩn lịch sử, Đất cấm `禁足地`, Cổ mộ `古墳`, Cổ vật `オーパーツ` & Thế kỷ trống `空白の4世紀`**. |

---

## 2. Mẫu JSON Kịch Bản Chuẩn `Cinema v5.0` (`style: "misuteri"`)

```json
{
  "stage": "render",
  "issue": 510,
  "date": "2026-12-31",
  "title": "ピラミッドを超える世界最大級の巨大墓なのに国が調査を禁じる禁足地「仁徳天皇陵」と空白の4世紀",
  "source": "宮内庁 陵墓管理資料・堺市博物館 大山古墳（全長486m）解説および明治5年石室崩落記録",
  "style": "misuteri",
  "kicker": "歴史ミステリー",
  "keywords": ["禁足地", "仁徳天皇陵", "黄金の甲冑", "完全封鎖", "空白の4世紀", "486メートル"],
  "pace": { "speed": 1.12, "line_pause": 0.22, "scene_pause": 0.28 },
  "voice": 2.4,
  "fx": { "motion": true, "depth": false, "text": true, "face": true, "enhance": true },
  "searches": [
    "music:file:stories/media/music/owner-flute-1-long.mp3",
    "file:stories/media/2026-12-31-kenh10-nintoku/shot_00.jpg",
    "file:stories/media/2026-12-31-kenh10-nintoku/shot_01.jpg"
  ],
  "music": { "pick": "1-1", "volume": 0.44 },
  "scenes": [
    {
      "misuteri": {
        "lead": "国が調査を禁じる禁足地",
        "title": "仁徳天皇陵",
        "ruby": [["仁徳天皇陵", "にんとくてんのうりょう"]]
      },
      "photo": [
        { "pick": "2-1", "move": "push-in", "depth": false, "focus": [0.5, 0.48] }
      ],
      "lines": [
        {
          "text": "国の禁足地『仁徳天皇陵』――ピラミッドを超える世界最大級の巨大墓でありながら、今も立ち入りと発掘が固く禁じられている。",
          "say": "くにのきんそくち、にんとくてんのうりょう。ピラミッドをこえるせかいさいだいきゅうのきょだいばかでありながら、いまもたちいりとはっくつがかたくきんじられている。"
        }
      ]
    },
    {
      "misuteri": {
        "lead": "明治5年・崩落した石室の記録",
        "title": "黄金の甲冑",
        "ruby": [["黄金", "おうごん"], ["甲冑", "かっちゅう"]]
      },
      "photo": [
        { "pick": "3-1", "move": "pan-right", "depth": false, "focus": [0.5, 0.50] }
      ],
      "lines": [
        {
          "text": "全長486メートル、明治5年に崩れた石室から黄金の甲冑が見つかりました。",
          "say": "ぜんちょうよんひゃくはちじゅうろくメートル、めいじごねんにくずれたせきしつからおうごんのかっちゅうがみつかりました。"
        }
      ]
    }
  ]
}
```

---

## 3. Ngân Hàng 30 Chủ Đề Bí Ẩn Lịch Sử, `禁足地`, `オーパーツ` & Lịch Sử Bị Phong Ấn Đã Kiểm Chứng

### Nhóm A — Thánh Địa Cấm Bước Chân & Đảo/Rừng Phong Ấn Giữa Đời Thực (`禁足地` · `8` bài)
1. **市役所のすぐ隣にあるのに300年以上誰も入れない「八幡の藪知らず」（千葉県市川市）**: Khu rừng trúc chỉ rộng `18m × 18m` nằm ngay giữa phố đông đúc cạnh Tòa thị chính nhưng suốt 300 năm không một ai dám bước chân vào (`「足を踏み入れれば二度と出られない」`) và câu đố mộ Taira no Masakado.
2. **島そのものが国宝…見聞きしたことを一切口外してはならない絶海の禁足地「沖ノ島」（福岡県）**: Hòn đảo ngoài khơi biển Genkai cấm phụ nữ hoàn toàn, nam giới phải lột sạch y phục tắm biển tẩy trần (`禊`) và tuân thủ luật im lặng `「不言様（おいわずさま）」` nơi phát lộ `8万点` báu vật vàng ròng và kính Ba Tư.
3. **ピラミッドを超える全長486mなのに国が発掘を禁じ続ける「仁徳天皇陵」（大阪府堺市）**: Vụ sạt lở buồng đá năm `明治5年` lộ ra bộ giáp mũ miện mạ vàng và thanh đao thủy tinh Ba Tư trước khi bị phong tỏa vĩnh viễn.
4. **伊勢神宮の地下に20年間誰の目にも触れず埋められ続ける最大の秘儀「心の御柱（しんのみはしら）」**: Nghi thức `式年遷宮` nửa đêm tắt sạch mọi ánh đèn ở Ise Jingū và cây cột thiêng không được phép nhìn thấy suốt `1300年`.
5. **山そのものが神の体…かつて写真撮影すら禁じられた最古の聖山「大神神社・三輪山」（奈良県）**: Ngôi đền cổ nhất Nhật Bản không có chính điện (`本殿なし`), nơi khách lên núi phải đeo dải lụa trắng và bị cấm mang máy ảnh hay kể lại những gì nhìn thấy.
6. **高層ビル群のど真ん中で絶対に動かせない「将門塚」とGHQブルドーザー横転事件（東京都大手町）**: Khu mộ cổ nằm kẹp giữa đất vàng đắt nhất Tokyo nơi từ Bộ Tài chính tiền chiến đến xe ủi GHQ hễ định san phẳng đều gặp tai ương kỳ lạ.
7. **出雲大社の本殿はかつて「高さ48メートル」の空中神殿だったのか？2000年に地中から出た3本束の巨大杉柱**: Truyền thuyết bậc thang gỗ vươn tới mây xanh bị giới sử học coi là hoang đường suốt nhiều thế kỷ cho tới khi 3 thân gỗ tuyết tùng khổng lồ đường kính `1.4m` phát lộ dưới lòng đất năm 2000!
8. **淡路島の真ん中にポツンと残る立入禁止の森「おのころ島伝承・不知哉川と禁足の塚」**: Những gò đất cổ giữa ruộng lúa mà ngay cả chủ đất cũng truyền đời không bao giờ chạm lưỡi cuốc vào.

### Nhóm B — Cổ Vật Vượt Thời Đại (`オーパーツ`) & Cự Thạch Bí Ẩn Tại Nhật Bản (`8` bài)
9. **重さ500トン超の巨石が宙に浮いて見える兵庫県のオーパーツ「石の宝殿（生石神社）」**: Khối đá nguyên khối khổng lồ nặng `500トン` được đục gọt vuông vức lơ lửng trên mặt nước từ trước khi có ghi chép sử sách mà không ai biết ai tạc bằng công cụ gì.
10. **日本書紀にも記された霧島連峰の山頂に突き刺さる謎の金属剣「天の逆鉾（あまのさかほこ）」**: Thanh kích đồng ba chạc cắm ngược trên đỉnh Takachiho-no-mine suốt hơn một thiên niên kỷ và giai thoại Sakamoto Ryōma từng nhổ thử lên xem.
11. **奈良県・明日香村の竹林に眠る全長11m・重さ800トンの謎の彫刻巨石「益田岩船」**: Khối đá hoa cương khổng lồ khoét hai lỗ vuông chính xác đến từng milimet trên đỉnh đồi Asuka — đài thiên văn cổ đại hay quan tài đá bỏ dở?
12. **縄文時代（1万年以上前）なのになぜ宇宙服のような姿なのか？「遮光器土偶」に隠された真実**: Đôi mắt kính chắn tuyết khổng lồ và hoa văn hình học đối xứng trên tượng đất nung Jōmon khiến giới khảo cổ thế giới kinh ngạc.
13. **海底に沈んだ古代都市か自然の造形か…沖縄「与那国島・海底地形」の直角階段と巨石テラス**: Bậc đá vuông góc cao `25m` dưới đáy biển Yonaguni với rãnh thoát nước và con đường lát phẳng như thành quách cổ.
14. **なぜ1300年前の奈良・正倉院に「ペルシャの瑠璃碗」とローマ帝国のガラスが眠っているのか？**: Kho báu hoàng gia bằng gỗ tuyết tùng không một chiếc đinh sắt nhưng bảo quản nguyên vẹn báu vật Con đường Tơ lụa từ Ba Tư cách `8,000km` suốt `13世紀`.
15. **現代の刀匠でも完全再現できない国宝「七支刀（しちしとう）」と石上神宮に封印された61文字の金象嵌**: Thanh kiếm 7 nhánh kỳ dị rèn từ thế kỷ 4 được giấu kín trong đền Isonokami suốt hơn 1.500 năm tới thời Minh Trị mới lộ dòng chữ vàng `「泰和四年」`.
16. **飛鳥時代の日本に「水時計」と噴水石造技術があった…斉明天皇と「酒船石遺跡・亀形石造物」の謎**: Hệ thống dẫn nước ngầm bằng đá chạm khắc hình rùa tinh xảo được đào lên năm 2000 chứng minh kỹ thuật thủy lực siêu việt thế kỷ 7.

### Nhóm C — Lịch Sử Bị Xóa Sổ, Thế Kỷ Trống (`空白の4世紀`) & Những Nhân Vật Bị Phong Ấn (`8` bài)
17. **日本の歴史書から150年間が丸ごと消えている「空白の4世紀」に何が起きたのか？**: Vì sao sử liệu Trung Hoa ngừng nhắc tới Yamatai sau năm 266 và khi xuất hiện trở lại vào thế kỷ 5 thì toàn bộ các đại vương đều đã đổi tên?
18. **卑弥呼の墓は奈良の「箸墓古墳」なのか？全長280mの日本最古級巨大前方後円墳が語る邪馬台国の真実**: Phép đo niên đại carbon-14 khớp kinh ngạc với năm mất của Nữ vương Himiko (`248年頃`) và cánh cổng khóa chặt của Cơ quan Nội chính Hoàng gia.
19. **教科書から消えかけた「聖徳太子はいなかった説」の真相と法隆寺に仕掛けられた怨霊封印の柱**: Vì sao chính giữa cổng chùa Hōryū-ji lại dựng một cây cột chắn ngang lối đi và bức tượng Kannon bị đóng đinh quang hoàn vào sau đầu?
20. **明治政府が密かに抹消した「もう一人の南北朝天皇」と熊沢天皇事件の衝撃**: Hồ sơ dòng máu Nam Triều ẩn mình suốt 500 năm bước ra ánh sáng ngay trước mặt GHQ năm 1946 làm rung chuyển nước Nhật hậu chiến.
21. **本能寺の変で織田信長の「遺体」がどこにも見つからなかった本当の理由**: Ngôi chùa bị vây kín bởi `13,000` quân Akechi Mitsuhide nhưng không tìm thấy dù chỉ một mảnh xương của Nobunaga — đường hầm bí mật hay phi tang trong tro lửa?
22. **徳川家康は関ヶ原の前に死んでいた？「影武者・世良田二郎三郎」入れ替わり説と日光東照宮の墓の謎**: Sự thay đổi đột ngột về chữ ký hoa áp (`花押`) và tính cách của Ieyasu sau năm 1600 cùng ngôi mộ thật nằm ở Kunōzan hay Nikkō?
23. **日本三大怨霊・菅原道真を封じるために平安京に張り巡らされた「魔方陣と結界」の地図**: Khi sét đánh thẳng vào cung điện Seiryōden giết chết các quan đại thần hãm hại Michizane, triều đình Heian đã dựng mạng lưới đền Kitano Tenmangū trấn yểm như thế nào.
24. **地図から消された毒ガスの島「大久野島」…今はウサギの楽園と呼ばれる瀬戸内海の極秘軍事史**: Hòn đảo bị xóa trắng hoàn toàn trên bản đồ chính thức của Nhật Bản suốt thời chiến và những phế tích gạch đỏ còn sót lại giữa biển nội địa Seto.

### Nhóm D — Truyền Thuyết Cổ Sử Có Thật & Hồ Sơ Chưa Lời Giải Tại Nhật (`6` bài)
25. **江戸時代の茨城に漂着した円盤型の鉄船「虚舟（うつろぶね）」…3つの古文書が一致して描いた謎の文字**: Ba cuốn sử liệu Edo độc lập năm `享和3年（1803年）` cùng vẽ lại chiếc thuyền tròn bằng sắt có cửa kính pha lê và bảng ký hiệu hình học chưa ai giải mã được.
26. **青森県になぜ「キリストの墓」とヘブライ語に似た盆踊り唄『ナニャドヤラ』が残っているのか？**: Ngôi làng Shingō vùng Tōhoku với phong tục vẽ chữ thập lên trán trẻ sơ sinh và bài hát cổ không thể dịch bằng tiếng Nhật hiện đại.
27. **剣山（徳島県）の地下に眠ると噂された「失われたアーク」と昭和の極秘発掘調査の記録**: Vì sao ngọn núi linh thiêng ở Shikoku lại có lễ rước kiệu thần đạo giống hệt mô tả trong Cựu Ước và các đường hầm đá vôi bị niêm phong?
28. **かぐや姫『竹取物語』に登場する5人の貴公子は全員「実在した藤原不比等らの権力者」だった**: Giải mã mật mã chính trị ẩn sau truyện cổ tích xưa nhất Nhật Bản — 5 món bảo vật giả dối chính là bản cáo trạng nhắm vào gia tộc nắm quyền triều đình Nara!
29. **童謡『かごめかごめ』の「鶴と亀が統べった・後ろの正面だあれ」に隠された徳川埋蔵金と日光東照宮の暗号**: Vị trí tượng Hạc và Rùa bằng đồng trước mộ Tokugawa Ieyasu ở Nikkō và cái bóng đổ đúng vào thời khắc bình minh.
30. **平家の落人伝説が残る秘境・徳島「祖谷（いや）のかずら橋」…追っ手を切り落とすために作られた吊り橋の真実**: Những ngôi làng ẩn sâu giữa vách núi sương mù Shikoku giữ nguyên phương ngữ Heian và cây cầu dây leo sẵn sàng chặt đứt khi quân Genji truy kích.
