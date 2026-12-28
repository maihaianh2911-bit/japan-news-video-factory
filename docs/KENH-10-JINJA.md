# Thiết kế Khóa Cứng Kênh 10 (`jinja` v3.0) — Thánh Địa Cấm Kỵ (`禁足地`), Bí Ẩn Thần Đạo & Phép Tắc Đền Chùa Nhật Bản (`日本の聖域と神社の裏知識`)

> [!CAUTION]
> **CẢNH BÁO TÀI KHOẢN TIKTOK CẦN ĐỔI TÊN NGAY LẬP TỨC**:
> Kết quả quét trực tiếp trên TikTok Nhật phát hiện tài khoản Kênh 10 **`@sports_meibamen`** hiện đang đứng **Top 1 & Top 2 tìm kiếm** từ khóa `神社 雑学 やってはいけない` (bài `#229` đạt `17.1%` full-watch), **NHƯNG tên hiển thị trên TikTok vẫn đang để là `野球とスポーツの名場面` (Những pha bóng chày & thể thao kinh điển)**!
> Chủ kênh cần đổi ngay Tên hiển thị & Bio trên điện thoại sang:
> - **Tên hiển thị chuẩn**: **`日本の聖域と神社の裏知識【1分解説】`** *(hoặc `神社と禁足地のミステリー`)*
> - **Bio chuẩn**: `一歩も入れない日本の禁足地・神社の裏知識・神様に愛される正しい作法を1分で解説⛩️✨ 保存して次のお参りに役立ててください`
> *(Giữ nguyên ID `@` nếu không muốn mất link cũ, chỉ cần đổi Tên hiển thị + Avatar cổng Torii gỗ bách để tỷ lệ Follow tăng gấp 3–5 lần!)*

> [!IMPORTANT]
> **ĐẠI TU TỐI GIẢN v4.0 (`27/12/2026` — Gỡ Rác 5 Tầng, Căn Tâm `cx = 540`, Bỏ Hộp Nâu Karaoke & Nhịp Trầm Linh Thiêng `1.13x`)**:
> 1. **Gỡ sạch 5 tầng chữ chen chúc:** Tắt hoàn toàn tem góc trái, tiêu đề `value` ghim đỉnh suốt 70 giây và dải chữ li ti `【正しい作法】`; chỉ hiện **Biển Mở Màn Thánh Địa Đỏ–Vàng căn tâm `cx = 540`** ở `cover.jpg` và **Cảnh 1 (`0..~4s`)**, từ Cảnh 2 nhường trọn màn hình cho rừng thiêng, cổng Torii & kiến trúc đại xã.
> 2. **Bỏ hộp kính nâu lệch trái `cx = 486` & bỏ quét xám karaoke:** Phụ đề `ShipporiMinchoB1-ExtraBold` (`56–66px`, viền gỗ bách đen `11px`, xóa `。、`) nổi tự do đúng tâm **`cx = 540`** (`x < 910`), tự tô **Vàng Thếp `#ffcf56`** cho niên đại/quy mô (`1300年`, `20年に一度`, `48メートル`) và **Đỏ Chu Sa `#f04438`** cho từ cấm kỵ (`禁足地`, `怨霊`, `封印`, `絶対`).
> 3. **Nhịp giọng linh thiêng rợn ngợp + BGM `Presence Mix`:** Hạ tốc độ gấp `1.22x` xuống **`speed: 1.13, line_pause: 0.25, scene_pause: 0.42`**, nhạc `owner-flute-1-long.mp3` / `kagaku-scifi-tension.mp3` rõ nét ở **`-30.6 LUFS`**.

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok mẫu | Link / Từ khóa đối chiếu | Kỷ lục View / Like | Điểm cốt lõi học & đối chiếu |
| --- | --- | --- | --- |
| **`@zoku.zoku8`** | https://www.tiktok.com/@zoku.zoku8 | `402,2K` views (`日本三大怨霊・菅原道真`) | Nhịp kể trầm linh thiêng, mở thẳng vào phong ấn oán linh & biến cố lịch sử thật, không liệt kê Wikipedia. |
| **Cụm hit `#日本の禁足地`** | https://www.tiktok.com/tag/%E7%A6%81%E8%B6%B3%E5%9C%B0 | `157,9K` likes (`八幡の藪知らず`) · `132,8K` likes · `75,1K` likes (`禁足地10選`) | Thánh địa cấm bước chân có thật tại Nhật (`沖ノ島`, `三輪山`, `心の御柱`), ăn đề xuất 365 ngày quanh năm (`0%` bài thời vụ 3 ngày Tết). |
| **`@sports_meibamen`** *(Kênh nhà Top 1 search)* | https://www.tiktok.com/@sports_meibamen | Top 1 & Top 2 tìm kiếm `神社 雑学 やってはいけない` (`17,1%` full-watch `#229`) | Nhắc đổi Tên hiển thị sang `日本の聖域と神社の裏知識【1分解説】` để chuyển đổi trọn tệp xem thành Follower. |

---

## 1. Nhận diện Kênh & Chuẩn Âm Thanh – Hình Ảnh (`0đ` 100%)

| Hạng mục | Chuẩn khóa cứng `v3.0` | Lý do & Đối chiếu TikTok Nhật |
| --- | --- | --- |
| **Bộ 5 Con dấu (`"kicker"`)** | `聖域と禁足地` · `神社の裏知識` · `日本の禁忌` · `神社の作法` · `冠婚葬祭の作法` | Khóa cứng trong `tools/video_issue.py` & `JINJA_SEALS`. |
| **Giọng đọc & Từ điển NHK** | `VOICEVOX:青山龍星` · `pace.speed: 1.12–1.15` (`line_pause: 0.25`, `scene_pause: 0.42`) · `"voice": 2.4` (`-9.3 dB`) | Bắt buộc `"say"` thuần kana + kiểm tra tự động `JINJA_NHK_READINGS` (`手水舎→ちょうずや`, `御神体→ごしんたい`, `注連縄→しめなわ`, `祝詞→のりと`...). |
| **BGM bắt buộc** | `owner-flute-1-long.mp3` (sáo trúc Nhật) hoặc `kagaku-scifi-tension.mp3` (`Presence Mix` `-30.6 LUFS` vào thẳng piano tối ở `7.8s`) | Cấm cứng piano đám tang phương Tây `satie-gymnopedie` và nhạc hài `fluffing-a-duck`. |
| **Khung Safe-Zone `v4.0`** | Trục chính giữa **`cx = 540`** (`x = 175..905 < 920`, `y = 198..1415 < 1480`) | Biển mở màn chỉ hiện Cảnh 1; thân bài chỉ còn phụ đề `ShipporiMinchoB1-ExtraBold` nổi tự do `cx = 540` không hộp kính nâu. |
| **Tỷ lệ Hình ảnh (`Nhóm B`)** | Frame `0.0s` = Video `.mp4` 4K đền chùa/rừng thiêng + **`>= 35%` `file:` AI `9:16` thánh địa/nghi lễ** + ảnh thật đúng ngôi đền đang kể (`>= 15` cú cắt) | `pick_metadata_problems` chặn tự động lỗi lấy cổng đỏ `伏見稲荷` đắp vào bài `伊勢神宮 / 出雲大社`. |
| **Hashtag chuẩn** | `#神社 #禁足地 #日本の歴史 #神道 #雑学` | Cấm `#shorts` và cấm hashtag tên con dấu (`#神社の作法`, `#聖域と禁足地`). |

---

## 2. Kiến Trúc 3 Trụ Cột 365 Ngày (`650+` Đề Tài — `0%` Đụng K1 Hoàng Gia Chính Trị & K8 Edo Đời Thường)

- **Trụ 1 (`45%` · Dấu `聖域と禁足地` / `日本の禁忌`) — Thánh Địa Cấm Bước Chân Có Thật Tại Nhật (`日本の禁足地`)**: Khu rừng nhỏ giữa phố Chiba ngàn năm không ai dám bước vào (`八幡の藪知らず`), hòn đảo cả hòn là Ngự thần thể cấm phụ nữ & cấm đem 1 viên sỏi về (`宗像大社・沖ノ島`), ngọn núi không chính điện cấm quay phim chụp ảnh (`大神神社・三輪山`), vùng cấm chỉ Thiên hoàng hoặc Đại cung tư mới được tới (`伊勢神宮・心の御柱`).
- **Trụ 2 (`30%` · Dấu `神社の裏知識`) — Phong Ấn Tam Đại Oán Linh & Bí Mật Kiến Trúc Đền Chùa**: Vì sao vị thần học vấn `菅原道真` thực chất là Oán linh đáng sợ nhất lịch sử Nhật Bản; vì sao `出雲大社` vỗ tay 4 nhịp (`四拍手`) và từng cao `48メートル`; vì sao dây `注連縄` quay ngược chiều; vì sao đền Inari thờ Cáo trắng thay vì thần nông nghiệp.
- **Trụ 3 (`25%` · Dấu `神社の作法` / `冠婚葬祭の作法`) — Phép Tắc Thần Đạo & Quan Hôn Tang Tế Quanh Năm**: Ý nghĩa 2 loại phong bì `御霊前` vs `御仏前`, quy tắc cầu nguyện tại đền lớn không được xin chuyện cá nhân (`伊勢神宮の正宮`), khi nào tuyệt đối không nên vỗ tay tạo tiếng ở đền/chùa.

---

## 3. Năm Luật Kịch Bản Triệu View Khóa Tự Động Trong `jinja_problems` (`v3.0`)

1. **Luật 1 — Hook `0.0s` Chạm Thẳng Cấm Kỵ / Phong Ấn (`<= 44` chữ, `"quote": true`)**: Câu 1 bắt buộc chứa từ khóa kích thích kính畏 (`禁足地 / 実は / 二度と / 怨霊 / 封印 / 天皇すら / 失礼 / 絶対 / 開かず / NG`), cấm mở bài Wikipedia khô khan hay rào đón `初詣やお参りで良かれと思って…`. Bài `…選` bắt buộc đếm ngược **`第4位/第3位 → 第1位`**.
2. **Luật 2 — Khóa Thời Lượng `>= 1 Phút` + Từ Điển Phát Âm Thần Đạo NHK**: Bắt buộc **`>= 6` cảnh, `>= 15` câu `<= 46` chữ**, tổng **`>= 490` chữ & `>= 620` mora `"say"` thuần kana**, `100%` khớp từ điển `JINJA_NHK_READINGS`, thẻ đỉnh `value <= 15` chữ không có `｜`, và **`>= 2` cảnh mang thẻ đáy `【正しい作法】` (`"evidence"`)**.
3. **Luật 3 — Cấm Tuyệt Đối Đề Tài Thời Vụ 3 Ngày Tết (`JINJA_SEASONAL_NEWYEAR_BANNED`)**: Chặn cứng `お年玉 / ポチ袋 / 鏡餅 / 除夜の鐘 / 温かいお正月をお迎え` để 100% video trên kênh đều ăn đề xuất xuyên suốt 12 tháng.
4. **Luật 4 — Neo Số Liệu Lịch Sử/Kích Thước (`>= 2` con số) & Chống Giọng SGK (`<= 70%` đuôi `〜ました/〜でした`)**: Phải có ít nhất 2 mốc niên đại/quy mô cụ thể (`1300年`, `20年に一度`, `高さ48メートル`, `直径18メートル`...) và đan xen nhịp kể kịch tính thay vì liệt kê SGK.
5. **Luật 5 — Kết Bài Gợi Kính Úy & Tranh Luận Bình Luận**: 2 câu cuối bắt buộc hỏi trực tiếp trải nghiệm/quan điểm khán giả (`あなたは知っていましたか？ / 近くを通ったことはありますか？`).

---

## 4. Ngân Hàng 30 Đề Tài Cover Viral Mới (`0%` Trùng 11 Bài Đã Làm Trong `DA-LAM.md`)

| # | Trụ | Con dấu | Tiêu đề & Góc Hook `0.0s` (Chuẩn `#禁足地` `157.9K` tim & `@zoku.zoku8` `402K`) |
| :---: | :---: | :---: | --- |
| 1 | Trụ 1 | `聖域と禁足地` | 一歩入れば二度と出られない…街のど真ん中に実在する日本の開かずの「禁足地」3選（八幡の藪知らず・三輪山・沖ノ島） |
| 2 | Trụ 2 | `神社の裏知識` | 学問の神様の本当の姿は「日本最大の怨霊」だった…清涼殿落雷事件と太宰府天満宮1100年の封印 |
| 3 | Trụ 1 | `聖域と禁足地` | 天皇陛下すら立ち入らない聖域…伊勢神宮の床下に20年間封印され続ける「心の御柱」の謎 |
| 4 | Trụ 1 | `聖域と禁足地` | 島から小石1つ持ち帰ることすら許されない…世界遺産なのに一般人上陸禁止の神の島「沖ノ島」 |
| 5 | Trụ 1 | `聖域と禁足地` | 本殿が存在しない日本最古の神社…撮影も飲食も一切禁止される奈良「大神神社・三輪山」の掟 |
| 6 | Trụ 2 | `神社の裏知識` | なぜ出雲大社だけ「二礼四拍手一礼」なのか？かつて高さ48メートルの巨大空中神殿が存在した証拠 |
| 7 | Trụ 1 | `聖域と禁足地` | 1000年間「開かずの土」と呼ばれた禁足地を掘ったら本当に神宝が出土した…奈良・石上神宮の衝撃実話 |
| 8 | Trụ 2 | `日本の禁忌` | 関東のど真ん中になぜ首塚が残るのか…GHQのブルドーザーすら横転した「平将門の首塚」1000年の禁忌 |
| 9 | Trụ 2 | `神社の裏知識` | お稲荷さんのキツネは神様ではない！？全国3万社の稲荷神社で絶対に誤解してはいけない本当の御祭神 |
| 10 | Trụ 3 | `神社の作法` | 伊勢神宮の一番奥「正宮」で個人の願い事をしてはいけない理由…9割の参拝客が知らない正しい祈り方 |
| 11 | Trụ 1 | `聖域と禁足地` | 弘法大師は今も生きている…1200年間1日2回の食事が運ばれ続ける高野山・奥之院「御廟」の聖域 |
| 12 | Trụ 2 | `神社の裏知識` | なぜ神社の「注連縄（しめなわ）」は右太と左太が逆転しているのか？出雲大社と一般神社の隠された境界線 |
| 13 | Trụ 2 | `日本の禁忌` | 日本三大怨霊の中で最も恐れられた天皇…血で写経を書いた「崇徳天皇」と白峯神宮の鎮魂秘話 |
| 14 | Trụ 1 | `聖域と禁足地` | 沖縄最高の聖地「斎場御嶽（せーふぁうたき）」の奥に隠された、かつて男子禁制だった神の島・久高島の掟 |
| 15 | Trụ 3 | `冠婚葬祭の作法` | 葬儀で「御霊前」と「御仏前」を間違えると大変な失礼に…大人が絶対に知っておくべき香典袋の境界線 |
| 16 | Trụ 2 | `神社の裏知識` | なぜ伊勢神宮は20年ごとに数百億円かけて社殿をすべて建て替えるのか？「式年遷宮」1300年の本当の理由 |
| 17 | Trụ 1 | `聖域と禁足地` | 霧島連峰の山頂に突き刺さる謎の青銅の剣…坂本龍馬も抜いたとされる天孫降臨の聖域「天逆鉾」の謎 |
| 18 | Trụ 2 | `神社の裏知識` | 縁切り神社として恐れられる京都「安井金比羅宮」…お札だらけの巨石をくぐる前に知るべき本当の覚悟 |
| 19 | Trụ 3 | `神社の作法` | お寺で「柏手（かしわで）」をパンパン叩くのはNG！神社とお寺で全く違う参拝作法3つの決定的な違い |
| 20 | Trụ 1 | `聖域と禁足地` | 琵琶湖に浮かぶ無人島になぜ2000年前から神が宿るのか…周囲2キロすべてが聖域の「竹生島・沖の白石」 |
| 21 | Trụ 2 | `神社の裏知識` | 神社の鳥居はなぜ「赤い鳥居」と「白木・石の鳥居」に分かれているのか？色に隠された魔除けの意味 |
| 22 | Trụ 2 | `神社の裏知識` | 10月の「神無月」に全国の神様が出雲へ集まる間、地元に残って留守番をしている「留守神様」の正体 |
| 23 | Trụ 3 | `冠婚葬祭の作法` | 結婚式のご祝儀で「2万円」が割れる数でも許される現代の例外と、絶対に避けるべきお札と袋のマナー3選 |
| 24 | Trụ 1 | `聖域と禁足地` | 諏訪湖に突如現れる氷の道「御神渡り」と、かつて少年を御柱に縛った諏訪大社ミシャグジ信仰の深淵 |
| 25 | Trụ 2 | `神社の裏知識` | 神社で引いた「凶」のおみくじは木に結ぶべきか持ち帰るべきか？神職が教えるおみくじの本当の意味 |
| 26 | Trụ 1 | `聖域と禁足地` | 熊野古道の終着点にそびえる高さ133メートルの巨岩…社殿を持たない自然崇拝の極致「那智の滝・神倉神社」 |
| 27 | Trụ 2 | `神社の裏知識` | なぜ神社の参道の真ん中「正中」を歩いてはいけないのか？石畳の色と角度に隠された神様の通り道 |
| 28 | Trụ 3 | `神社の作法` | 厄年のお祓いはいつ行くのが正解？「数え年」と「満年齢」を勘違いして1年遅れる人が続出する理由 |
| 29 | Trụ 2 | `神社の裏知識` | 東京・神田明神の参拝者が成田山へ行かないという1000年の言い伝え…平将門信仰の驚くべき裏歴史 |
| 30 | Trụ 1 | `聖域と禁足地` | 淡路島に眠る日本誕生の聖地「おのころ島」と、地図上で伊勢・出雲・富士山が一直線に並ぶ太陽の道 |

---

## 5. Kịch Bản Mẫu Vàng Đã Chốt (`v4.1` — Phân Luồng Kép `100% 常体` Thánh Địa × `100% です・ます` Phép Tắc Trưởng Thành)

> **Nâng cấp `v4.1` (`date >= 2026-12-30` — khóa tự động 2 nhánh văn thể tách bạch: Nhánh `聖域と禁足地` `100% 常体 + ピーク切り` như bài `#1010` `八幡の藪知らず`; Nhánh `冠婚葬祭の作法` `100% です・ます` chuẩn mực như bản mẫu `V2` dưới đây `486` chữ / `608` mora ≈ `70,4s` ở `1.13x`; mở rộng từ điển `JINJA_NHK_READINGS` `お札 → おふだ/おさつ, 一木一草一石, 不言様, 薄墨, 袱紗` & chặn từ vựng dọa ma rẻ tiền `心霊スポット/ヤバい`)**:
> - Vượt hẳn các clip dạy lễ nghi sơ sài chỉ nói *"Trước 49 ngày ghi `御霊前`, sau 49 ngày ghi `御仏前`"* (dễ bị khán giả Phật giáo và Thần đạo Nhật bắt lỗi nặng dưới comment!), bản `V2` chỉ rõ **2 ngoại lệ sống còn mà người trưởng thành Nhật nào cũng sợ làm sai**: **(1) `浄土真宗` dạy vãng sinh thành Phật ngay khi mất nên dùng `御仏前` ngay từ đêm lễ viếng `通夜`; (2) Tang lễ Thần đạo `神葬祭` tuyệt đối cấm `御仏前` và cấm cả phong bì in chìm hoa sen `蓮の花`**, kèm quy tắc chuyển mực **`薄墨` → `濃墨`**, chiều đặt tiền **`お札（おさつ）`** và mở khăn **`袱紗` chiều trái `左開き`**.

- **`masthead`**: `冠婚葬祭の作法\n「御霊前」と「御仏前」の境界` (`kicker: "冠婚葬祭の作法"`)
- **14 câu chuẩn (`100% です・ます` — Nhánh 2 Phép tắc)**:
  1. `[QUOTE]` `お葬式で「御霊前」と「御仏前」を間違えると、ご遺族に大変な失礼になります。`
  2. `基本の境目は、亡くなってから49日目の「四十九日」です。`
  3. `多くの仏教では、この日までは霊として留まり、法要を終えて仏様になると考えます。`
  4. `そのため通夜や葬儀では「御霊前」、四十九日の後は「御仏前」を使うのが基本です。`
  5. `ただし、ここには大人が一番間違えやすい「2つの例外」があります。`
  6. `1つ目の浄土真宗では、亡くなった瞬間に仏様になる教えのため、通夜から「御仏前」です。`
  7. `2つ目の神式の葬儀「神葬祭」では、そもそも仏様にならないため御仏前は絶対NGです。`
  8. `神道では「御霊前」か「御玉串料」を選び、蓮の花が描かれた袋も避けてください。`
  9. `蓮の花は仏教だけの象徴だからです。`
  10. `さらに筆ペンにも明確な決まりがあります。`
  11. `四十九日までは悲しみの涙を表す「薄墨」で書き、それ以降の法要では濃い墨に戻します。`
  12. `中に入れるお札は肖像画を伏せて下向きに揃え、濃い紫の袱紗に左開きで包みます。`
  13. `宗派が事前にわからない場合は、白無地の袋と3種類の短冊が入ったセットが安心です。`
  14. `いざという日に慌てないよう、自宅の引き出しにある香典袋と筆ペンの色を確かめておきましょう。`
