# KÊNH 9 — Soi Nhãn Mặt Sau Siêu Thị, Thực Phẩm "Giả" & Khoa Học Trường Thọ 40–75+ (`style: "shoku"` v4.0 Minimalist Food Cinema)

> [!IMPORTANT]
> **ĐẠI TU TỐI GIẢN v4.0 (`27/12/2026` — Gỡ Rác 5 Tầng, Căn Tâm `cx = 540`, Bỏ Hộp Nâu Karaoke & Nhịp Rõ `1.15x`)**:
> 1. **Gỡ sạch 5 tầng chữ chen chúc:** Tắt hoàn toàn tem góc trái, tiêu đề `value` ghim đỉnh suốt 70 giây và dải chữ li ti `【原材料チェック】`; chỉ hiện **Biển Mở Màn 2 Tầng Đỏ–Vàng căn tâm `cx = 540`** trên `cover.jpg` và **Cảnh 1 (`0..~4s`)**, từ Cảnh 2 nhường trọn màn hình cho cận cảnh món ăn & nhãn thành phần mặt sau.
> 2. **Bỏ hộp kính nâu lệch trái `cx = 486`, bỏ quét xám karaoke & gộp cụm dẫn ngắn (`そして3つ目が、`):** Phụ đề tròn đậm `MPLUSRounded1c-ExtraBold` (`58–70px`, viền đen dày `12px`, xóa `。、`) nổi tự do đúng tâm **`cx = 540`** (`x < 910`), tự tô **Vàng Hổ Phách `#ffc53d`** cho số liệu/vạch `／` và **Đỏ San Hô `#ff4d4f`** cho chất phụ gia/cảnh báo.
> 3. **Nhịp đọc rõ ràng cho tệp `40–75+` + BGM `Presence Mix`:** Hạ tốc độ gấp `1.24x / 0.04s` xuống **`speed: 1.15, line_pause: 0.22, scene_pause: 0.36`** và nâng nhạc nền rõ nét qua `Presence Mix` (`-30.0 LUFS`).

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok mẫu | Link / Nguồn đối chiếu | Kỷ lục View / Save | Điểm cốt lõi học & đối chiếu |
| --- | --- | --- | --- |
| **`@cutodenhoiiii`** | https://www.tiktok.com/@cutodenhoiiii | `994,1K` views (**`7.002` lượt lưu** — `酒飲みでも長生きする人の共通点5つ`) | Nghiên cứu đoàn hệ `10〜11万人` phá vỡ ngộ nhận ăn uống – tuổi thọ (`死亡リスク4割減`), kích thích tệp `40–75+` bấm Lưu cực mạnh. |
| **`Nurse chacha` / `みきみき`** | Từ khóa TikTok: `スーパー 裏面 偽物食品` / `食品添加物 スラッシュ` | Top hits `9.173+` likes dòng soi nhãn mặt sau | Lật mặt sau bao bì siêu thị (`／`スラッシュ, `乳等を主要原料とする食品`, `無塩せき`), tuyệt đối không nêu tên thương hiệu (`0%` brand name). |

---

## 1. Nhận diện Kênh & Chuẩn Âm Thanh – Hình Ảnh (`0đ` 100%)

| Hạng mục | Chuẩn khóa cứng `v3.0` | Lý do & Đối chiếu TikTok Nhật |
| --- | --- | --- |
| **Tên kênh chuẩn** | **食と健康の裏知識【原材料チェック】** | Gắn thẳng hành động "lật mặt sau soi nhãn" (`原材料チェック`) kích thích tỷ lệ Save cực cao ở tệp 35–75+. |
| **Con dấu (`"kicker"`)** | `食と健康の裏知識` | Khóa cứng trong `tools/video_issue.py` (`SEALS["食と健康の裏知識"] = {9}`). |
| **Giọng đọc & Tốc độ** | `VOICEVOX:青山龍星` · `pace.speed: 1.14–1.17` (`line_pause: 0.22`, `scene_pause: 0.36`) · `"voice": 2.4` (`-9.3 dB`) | Nhịp đọc đĩnh đạc rõ ràng cho khán giả `40–75+` + BGM `Presence Mix` `-30.0 LUFS`, `100%` `"say"` thuần kana. |
| **Khung Safe-Zone `v4.0`** | Trục chính giữa **`cx = 540`** (`x = 175..905 < 920`, `y = 198..1420 < 1480`) | Biển Hook 2 tầng chỉ hiện Cảnh 1; thân bài chỉ còn phụ đề nổi tự do `MPLUSRounded1c-ExtraBold` `cx = 540` không hộp kính mờ. |
| **Tỷ lệ Hình ảnh (`Nhóm B`)** | Frame `0.0s` = Video `.mp4` B-roll chuyển động + **`>= 45%` `file:` AI/clip căn bếp & mặt sau nhãn Nhật `9:16`** + ảnh món Nhật thật (`>= 15` cú cắt) | Cấm ảnh bếp Tây Âu/Mỹ, cấm lộ logo/tên thương hiệu thật (`SHOKU_BRAND_TABOO`). |
| **Hashtag chuẩn** | `#食と健康 #食品添加物 #スーパー #健康雑学 #長寿` | Cấm `#shorts` và cấm biến tên dấu `#食と健康の裏知識` / `#原材料チェック` thành hashtag rác. |

---

## 2. Kiến Trúc 3 Trụ Cột Bất Hủ (`600+` Đề Tài — `0%` Đụng Kênh 3 `jintai` & `0%` Tên Hãng)

- **Trụ 1 (`45%`) — Lật Mặt Sau Bao Bì Siêu Thị & Thực Phẩm "Giả" Hợp Pháp (`スーパー裏面表示・偽物食品の見分け方`)**: Quy tắc dấu gạch chéo `「／（スラッシュ）」`, phô mai giả (`プロセスチーズ` vs `ナチュラルチーズ` vs `乳等を主要原料とする食品`), đậu phụ giả, kim chi không lên men, mật ong pha siro, thịt nguội `無塩せき`, cá hộp nước vs dầu.
- **Trụ 2 (`35%`) — Nghiên Cứu Đoàn Hệ 10 Vạn Người & Thói Quen Trường Thọ Ngược Đời (`10万人追跡・長生きする人の食習慣`)**: Người uống rượu vẫn sống thọ nhờ 3 thói quen bảo vệ gan, người ăn cơm trắng không tăng đường huyết nhờ thứ tự gắp đũa, cà phê đen & trà xanh giảm bao nhiêu `%` nguy cơ mạch máu.
- **Trụ 3 (`20%`) — Cặp Đôi Thực Phẩm Triệt Tiêu Dinh Dưỡng / Sinh Độc Chất Trong Bếp Nhật (`食べ合わせ・調理の落とし穴`)**: Đun sôi làm mất chất vs tăng gấp 3 lần hấp thu, bảo quản sai sinh độc tố tự nhiên (`ソラニン`, `ヒスタミン`), sai lầm rã đông & hâm nóng.

> [!CAUTION]
> **Tường lửa Pháp lý & Chống Sập View**:
> 1. **CẤM 100% TÊN THƯƠNG HIỆU (`SHOKU_BRAND_TABOO`)**: Tuyệt đối không viết tên hãng (`スジャータ`, `伊藤ハム`, `日本ハム`, `明治ブルガリア`, `カルビー`, `フルグラ`, `味の素`, `キッコーマン`...) trong kịch bản, tiêu đề, caption hay tranh AI — chỉ nêu danh mục chung (`コーヒーフレッシュ`, `プロセスチーズ`, `無塩せきベーコン`).
> 2. **0% Đụng Kênh 3 (`jintai`)**: Kênh 3 làm cơ thể/giấc ngủ/não bộ không gắn thực phẩm; Kênh 9 luôn neo vào **món ăn / nhãn thành phần / căn bếp Nhật**.

---

## 3. Năm Luật Kịch Bản Triệu View Khóa Tự Động Trong `shoku_problems` (`v3.0`)

1. **Luật 1 — Hook `0.0s` Lật Ngộ Nhận / Cú Sốc Nhãn Mặt Sau (`<= 44` chữ, `"quote": true`)**: Câu 1 bắt buộc chứa từ khóa lật nhận thức (`実は / 〜ではなく / 本物 / 偽物 / 裏面 / 原材料 / スラッシュ / 共通点 / ワースト / NG`), cấm rào đón `健康や手軽さのために… / 皆さんはスーパーで…`. Bài `…選` bắt buộc đếm ngược **`第4位/第3位 → 第1位`**.
2. **Luật 2 — Khóa Thời Lượng Kiếm Tiền `>= 1 Phút` & Nhịp Thở Ngắn**: Bắt buộc **`>= 6` cảnh, `>= 15` câu thoại `<= 46` chữ**, tổng **`>= 490` chữ & `>= 620` mora `"say"` thuần kana** (`67–76s` ở `speed: 1.24x`), thẻ đỉnh `value <= 15` chữ 1 dòng không có `｜`, và **`>= 2` cảnh mang thẻ đáy `【原材料チェック】` (`"evidence"`)**.
3. **Luật 3 — Neo Số Liệu Định Lượng & Cơ Chế Nhãn Mặt Sau (`>= 2` con số thật)**: Bắt buộc có ít nhất 2 con số định lượng (`11万人`, `4割減`, `50%`, `30g`, `角砂糖7個`...) + từ khóa nhãn/cơ chế (`原材料`, `裏面`, `スラッシュ`, `添加物`, `肝臓`, `血糖値`...).
4. **Luật 4 — Cấm Văn Cô Giáo Gia Chính (`< 3` câu `〜てください / 〜ましょう`) & Cấm Kết Sáo Rỗng**: Chặn cứng lối dạy nấu ăn bề trên lặp `〜てください` từ 3 câu trở lên và chặn cứng câu kết `美味しく楽しんでください / バランスの良い食事を / 健康な毎日を送りましょう`.
5. **Luật 5 — Kết Bài Kích Lưu & Kiểm Chứng Ngay Trong Tủ Lạnh / Siêu Thị**: 2 câu cuối bắt buộc cài lệnh kiểm tra thực tế hoặc câu hỏi bình luận (`今夜冷蔵庫の裏面を見て… / 次の買い物でチェック… / あなたはどちらを選んでいますか？`).

---

## 4. Ngân Hàng 30 Đề Tài Cover Viral Mới (`0%` Trùng 11 Bài Đã Làm Trong `DA-LAM.md`)

| # | Trụ | Tiêu đề & Góc Hook `0.0s` (Chuẩn `@cutodenhoiiii` · `Nurse chacha` · `#228`) | Điểm Neo `【原材料チェック】` |
| :---: | :---: | --- | --- |
| 1 | Trụ 1 | スーパーの裏面表示で「／（スラッシュ）」より後ろが多い食品ワースト3選 | Quy tắc luật JAS: trước `／` là nguyên liệu, sau `／` toàn bộ là phụ gia |
| 2 | Trụ 2 | 11万人の追跡研究で判明…お酒が好きでも肝臓を壊さず長生きする人の意外な習慣3選 | Không uống bụng rỗng + nước lọc 1:1 + nghỉ gan 48h giảm `4割` rủi ro |
| 3 | Trụ 1 | 本物のチーズだと思って買っている…裏面に「乳等を主要原料とする食品」と書かれた偽物チーズの見分け方 | `ナチュラルチーズ` vs dầu thực vật + chất nhũ hóa (`リン酸塩`) |
| 4 | Trụ 1 | 発酵食品だと思って毎日食べているのに…実は「発酵していない」スーパーのキムチの見分け方 | Dấu `熟成発酵` & `乳酸菌` vs dịch ngâm chua ngọt pha phụ gia |
| 5 | Trụ 1 | 大豆100%だと思って買っている…凝固剤と消泡剤だらけの「フェイク豆腐」と本物の豆腐の1秒判別法 | Mặt sau chỉ đúng `大豆（国産）、にがり（塩化マグネシウム）` 2 thành phần |
| 6 | Trụ 1 | 純粋はちみつだと思って舐めている…実は水あめと果糖ぶどう糖液糖が混ざった「加糖はちみつ」の裏面表示 | Phân biệt `純粋はちみつ` với `精製はちみつ / 加糖はちみつ` |
| 7 | Trụ 1 | ハムやベーコンの裏にある「無塩せき」の本当の意味…ピンク色の発色剤（亜硝酸Na）を避ける選び方 | `無塩せき` = không chất giữ màu `亜硝酸Na` (vẫn có muối!) |
| 8 | Trụ 1 | 同じサバ缶でも裏面の「たった3文字」で栄養が大違い…水煮・味噌煮・味付け缶の賢い選び方 | Hàm lượng `EPA・DHA` + lượng đường/muối ẩn trong `味噌煮` |
| 9 | Trụ 2 | 8万人の追跡調査で判明…毎日「白米」をしっかり食べても血糖値が乱れない人の食べ順ルール3選 | Chất xơ/đạm vào trước `5分` + cơm để nguội nhẹ tăng `レジスタントスターチ` |
| 10 | Trụ 1 | そば粉より小麦粉の方が多い！？スーパーの「干しそば」で本物のそばを見抜く原材料1番目の法則 | Luật ghi giảm dần khối lượng: `小麦粉、そば粉` (<50%) vs `そば粉、小麦粉` |
| 11 | Trụ 2 | 10万人のデータで判明…毎日コーヒーを飲んで血管が若返る人と逆に胃と睡眠を壊す人の決定的な差3選 | Ngưỡng vàng `1日3杯` trước `14時`, không pha siro/kem dầu thực vật |
| 12 | Trụ 1 | 100%果汁ジュースの裏面に隠された「濃縮還元」と「ストレート」の決定的な違い | Bay hơi hương tự nhiên khi cô đặc nhiệt + thêm `香料` |
| 13 | Trụ 3 | 一緒に食べると栄養がゼロになるどころか負担が増える…和食の意外な「NG食べ合わせ」ワースト3選 | Rau chân vịt sống × canxi (`シュウ酸`), cá nướng cháy × đồ muối mặn |
| 14 | Trụ 1 | 本わさびだと思って刺身につけている…裏面を見ると「西洋わさびと着色料」が主役のチューブ調味料の真実 | Phân biệt `本わさび使用` (<50%) và `本わさび入り` (>=50%) |
| 15 | Trụ 2 | 9万人の追跡研究で判明…緑茶を毎日飲んでも長生きする人と鉄分不足になる人の飲み方の違い3選 | `カテキン` tốt cho mạch máu nhưng `タンニン` ngay sát bữa ăn cản sắt |
| 16 | Trụ 1 | 「カロリーゼロ」「糖類ゼロ」なのに太る理由…裏面表示の『100mlあたり0.5g未満』という法律のカラクリ | Luật tiêu chuẩn dinh dưỡng cho phép `<0.5g/100ml` vẫn in `ゼロ` |
| 17 | Trụ 3 | 煮込み料理を一晩鍋のまま常温放置すると危険な理由…100℃で沸騰させても死なない「ウェルシュ菌」の恐怖 | Bào tử chịu nhiệt `100℃` sinh sôi ở `40〜50℃` trong cà ri/hầm |
| 18 | Trụ 1 | 梅干しだと思って毎日1粒食べている…実は塩分と甘味料漬けの「調味梅干」と昔ながらの梅干しの見分け方 | Mặt sau chỉ `梅、食塩、しそ` vs `果糖ぶどう糖液糖／酒精、甘味料` |
| 19 | Trụ 1 | カット野菜は本当に栄養ゼロなのか？次亜塩素酸ナトリウム洗浄の真実と失われる水溶性ビタミン | Rửa khử trùng hợp pháp nhưng `ビタミンC・カリウム` giảm `30〜50%` |
| 20 | Trụ 2 | 70歳を過ぎても筋肉と血管が若い人が「夕食」で絶対に欠かさない安価な和食材3選 | Đậu nành lên men `納豆キナーゼ` buổi tối + cá xanh + rong biển |
| 21 | Trụ 1 | パンの裏面にある「マーガリン・ショートニング」と「バター」の決定的な違いと選び方 | Cấu trúc chất béo chuyển hóa & dầu tinh luyện giá rẻ |
| 22 | Trụ 3 | サバやマグロの切り身を室温で解凍すると唇がピリピリする…加熱しても消えない「ヒスタミン食中毒」の罠 | Histamine một khi đã sinh ra thì chiên/nướng `100℃` cũng không phân hủy |
| 23 | Trụ 1 | 漬物の裏面が添加物だらけになる理由…「浅漬けの素」と昔ながらの「ぬか漬け・発酵漬物」の決定的な差 | Lên men axit lactic thật vs ngâm `アミノ酸等・酸味料・保存料` |
| 24 | Trụ 2 | 毎日卵を2個食べるとコレステロールが上がるは昔の誤解？最新栄養学が明かした本当に控えるべき脂質3選 | Bộ Y tế Nhật bỏ trần cholesterol ăn vào từ `2015年`; chất béo bão hòa mới là thủ phạm |
| 25 | Trụ 1 | めんつゆ1本で何でも作ると塩分と果糖を摂りすぎる理由…裏面1番目に書かれた「果糖ぶどう糖液糖」の罠 | Nhiều chai `めんつゆ` đứng đầu bảng thành phần là đường lỏng chứ không phải nước tương |
| 26 | Trụ 3 | じゃがいもの皮の「薄い緑色」と小さな芽を甘く見てはいけない…茹でても分解されない天然毒素ソラニン | `ソラニン・チャコニン` phân hủy ở `>200℃`, luộc `100℃` gần như giữ nguyên |
| 27 | Trụ 1 | とろけるスライスチーズと普通のスライスチーズ、裏面にある「安定剤・乳化剤」の意外な違い | Tỷ lệ phô mai nguyên liệu và chất nhũ hóa tạo độ chảy |
| 28 | Trụ 2 | 6万人調査でわかった「早食い」の人が通常の2倍太りやすい血糖値スパイクの仕組みと一口30回の科学 | Hormon no `レプチン` cần `15〜20分` mới truyền tín hiệu lên não |
| 29 | Trụ 1 | 練り物（ちくわ・かまぼこ）の裏面でチェックすべき「リン酸塩」とカルシウム吸収の意外な関係 | `リン` dư thừa cản trở hấp thu canxi ở tuổi `50+` |
| 30 | Trụ 3 | 炊飯器の「24時間保温」でご飯が黄ばんで栄養が落ちる理由と、炊きたて冷凍が血糖値にも優しい科学的根拠 | Lạnh hóa tinh bột tạo `レジスタントスターチ` nuôi lợi khuẩn đường ruột |

---

## 5. Kịch Bản Mẫu Vàng Đã Chốt (`v4.1` — Công Thức Phanh Nhịp `体言止め` × Giải Phẫu Nghịch Lý Vi Sinh Căn Bếp Nhật)

> **Nâng cấp `v4.1` (`date >= 2026-12-30` — `489` chữ / `614` mora ≈ `70,1s` ở `1.15x`, chặn thương hiệu ẩn `タッパー / ジップロック` → `保存容器 / 保存袋`, gỡ ép `裏面表示` cho bài độc tố bếp/đoàn hệ, khóa `>= 3` câu phanh `<= 25` chữ `体言止め` & cấm giọng giáo huấn `〜選びましょう`)**:
> - Vượt hẳn các clip y tế bề mặt chỉ dọa *"vi khuẩn Welchii không chết ở 100°C, hãy chia ra hộp nhựa"*, bản `V2` giải mã đúng **nghịch lý vật lý – sinh học khiến hàng triệu bà nội trợ Nhật sững sờ chia sẻ vào nhóm gia đình**: **Chính lần đun sôi sùng sục `100℃` đầu tiên đã đuổi sạch oxy hòa tan khỏi đáy nồi cà ri đặc và đánh thức lớp vỏ giáp `芽胞`**, để khi nồi dày nguội chậm qua dải **`45℃`** trên bếp suốt đêm, vi khuẩn nhân đôi **mỗi `10 phút` một lần** lên hàng triệu con mà **không hề có mùi chua hay đổi vị**!

- **`masthead`**: `冬の作り置き要注意チェック\n100℃で死なないカレーの菌` (`kicker: "食と健康の裏知識"`)
- **15 câu chuẩn**:
  1. `[QUOTE]` `「しっかり沸騰させたから安心」が大間違いな、一晩置いたカレーの食中毒リスク。`
  2. `原因は、肉や土の野菜に潜む「ウェルシュ菌」。`
  3. `この菌は熱を感じると「芽胞」という硬い殻を作り、100℃で1時間煮ても死にません。`
  4. `他の菌が熱で全滅するため、鍋の中はこの菌だけの独占状態になります。`
  5. `しかも皮肉なことに、最初の沸騰が増殖のスイッチになるのです。`
  6. `グツグツ煮込むことでカレーの中の酸素が追い出され、鍋の底が無酸素に変わります。`
  7. `一番危険な温度帯は、冷めかけの「45℃前後」。`
  8. `深い鍋のままコンロに置くと、このぬるい温度が何時間も続いてしまいます。`
  9. `殻を破った菌はわずか10分に1回の猛スピードで分裂し、一晩で数百万個に激増します。`
  10. `恐ろしいのは、腐敗臭も酸味も一切出ないこと。`
  11. `翌日に温め直しても、再び殻にこもるだけで生き残り、腸の中で毒素を出します。`
  12. `鉄則は、鍋のまま放置せず「1時間以内の急冷」。`
  13. `浅い保存容器に小分けして保冷剤の上に置き、20℃以下まで一気に下げて冷蔵庫へ入れます。`
  14. `暖房が効いた冬のキッチンも室温は20℃を超え、夏と同じくらい危険です。`
  15. `今夜カレーやシチューを作ったら、鍋のまま置かず浅い保存容器と冷蔵庫を確かめてください。`
