# Đặc Tả Kênh 12 (`style: "kotoba"`) — Điện Ảnh Kể Chuyện Tâm Lý Gia Đình, Vợ Chồng & Quan Hệ Người Lớn Nhật Bản (`@kazoku_kenko_1`)

> [!IMPORTANT]
> **Trạng thái chốt chính thức (`29/12/2026` — Đã xóa toàn bộ luật/công cụ Poster `TOP5` & hộp chữ dưới `y=1075` cũ, chỉ giữ chuẩn Sách Mở + Anime Màu Nước Đa Góc Máy theo `@shinrinomado`)**:
> 1. **Mở màn Trang Sách Mở `縦書き` (`Scene 1`, `0.0s – ~3.2s` & `cover.jpg`)**: In liền tiêu đề chữ dọc mực tàu mảnh (`#25211e`) + khung mảnh xanh đá + mascot mèo góc trái lên phôi sách cố định `stories/media/assets/kotoba_book_base.jpg`, **zoom đẩy mượt `+24.5%` từ bàn gỗ sát vào đầy trang sách** trong suốt thời gian giọng `aivis:まお/おちつき` đọc trọn vẹn câu tiêu đề in trên sách (`0` phụ đề ngang đè lên trang sách, khóa đồng bộ `100%` lưới Profile kênh).
> 2. **Thân bài Đa Góc Máy Anime Màu Nước Sáng Tràn Khung `9:16` (`Scenes 2..N`, `>= 18` shots/bài)**: Không phủ màn sương đen `_cinema_shade`, chuyển động camera mạnh **`+21.5% – +24.5%`** (`push-in`, `punch-in`, `pull-back`, `pan-right`, `pan-left`), cắt gắt `0.08s` giữa các góc trong cùng một cảnh và chuyển cảnh tâm lý tương phản bằng **`0.46s` `暗転` (Dip-to-Black)**.
> 3. **Phụ đề Trắng Tuyết Chính Tâm (`cx = 540, cy = 960`)**: `100%` chữ trắng thuần `#FFFFFF` `ShipporiMinchoB1-ExtraBold` `50px` viền than mảnh sắc `3.8px` (`0%` tô đỏ/vàng kiểu tạp kỹ), tự động tách câu dài thành từng nhịp thở ngắn `6 – 12` chữ đổi mỗi `~1.3s – 1.6s` giữ nguyên dấu `、` `。` `「」`.
> 4. **Luật chống Flop BKT (`63s – 69s`)**: Cấm `100%` mở đầu bằng ngụ ngôn động vật/cổ tích trẻ con (`ある街のパン屋に猫が…`, `ある牧場に子羊が…`) và cấm bôi dài `90s – 120s`; vào thẳng cảnh đời thực trong gia đình/công sở Nhật Bản, tổng **`400 – 520` chữ (`510 – 650` mora `"say"` thuần kana)**.

---

## 1. Thông Số Kỹ Thuật Duy Nhất Của Kênh 12 (`news/kotoba.py` & `kotoba_book_problems`)

| Hạng mục | Chuẩn khóa cứng |
| --- | --- |
| **Tài khoản & Khung** | `@kazoku_kenko_1` · `"style": "kotoba"` · `"kicker": "心理の窓"` |
| **Giọng đọc & Nhịp thở** | `"speaker": "aivis:まお/おちつき"` · `"pace": {"speed": 1.15, "line_pause": 0.20, "scene_pause": 0.34}` · `"voice": 2.4` |
| **Nhạc nền (`Presence Mix`)** | `"music:file:stories/media/music/kotoba-modern-rhodes.mp3"` (`"volume": 0.25 – 0.26`) — cấm nhạc hài/sáo hoặc cổ điển buồn ngủ (`fluffing-a-duck`, `owner-flute`, `bach-prelude`, `satie`). |
| **Scene 1 — Hook Trang Sách Mở** | • `"masthead"`: `2 – 4` cột ngắn cách nhau bởi `\n` (`<= 13` chữ/cột).<br>• `scenes[0].lines`: **Đúng `1` câu đọc nguyên văn chữ in trên trang sách** (`_norm_book_text(lines[0]) == _norm_book_text(masthead)`).<br>• `scenes[0].photo`: `[{"pick": "2-1", "move": "push-in", "depth": false}]` trỏ tới `file:stories/media/assets/kotoba_book_base.jpg` (`cover.jpg` tự trích ở `t = 0.04s` rộng `1.00x`, video zoom liền chữ `+24.5%` tới hết câu đọc). |
| **Scenes 2..N — Storyboard Đa Góc** | • `100%` `file:` tranh anime màu nước Nhật Bản sáng rõ tràn `100%` khung dọc `1080×1920` (`"depth": false`, `"focus": [0.5, 0.5]`, `0%` chữ/logo/biển hiệu trong tranh).<br>• Tối thiểu **`>= 7` scenes** và **`>= 18` cú cắt góc máy** cho bài `63 – 69s` (mỗi cảnh ghép `2 – 3` góc liên hoàn: *Toàn cảnh thiết lập → Trung cảnh tương tác → Cận cảnh ánh mắt / đôi tay* với hướng camera đổi chiều `push-in` / `pan-right` / `punch-in` / `pull-back`). |
| **Thời lượng vàng BKT `1分以上`** | **`63s – 69s`** (`>= 16` câu ngắn `<= 34` chữ/câu · tổng **`400 – 520` chữ** · **`510 – 650` mora `"say"` thuần kana** · có `>= 1` câu thoại/tiếng lòng `「…」`). |
| **Caption & Hashtag** | Không tiết lộ câu chốt cuối bài; kết đoạn mở bằng câu hỏi gợi bình luận (`？` / `👇`) + `#夫婦 #家族心理 #人間関係 #心理学 #本音`. |

---

## 2. Bốn Nhóm Đề Tài Chủ Lực (`0%` Ngụ Ngôn Động Vật · `0%` Self-Help Rỗng)

1. **Đối chiếu 2 gia đình / 2 cặp vợ chồng `Nhà A vs Nhà B` (`家庭と夫婦の決定的な違い` — chủ lực Viral & Comment)**:
   - Mở bằng 1 nghịch lý ngược trực giác trong căn nhà Nhật (*"Vợ chồng không cãi nhau mới dễ ly hôn đột ngột"*, *"Căn nhà trưởng thành không muốn quay về đều giống nhau ở tiếng chìa khóa cửa"*), đối chiếu 2 gia đình sát vách bằng chi tiết đời thường rồi giải mã cơ chế tâm lý.
   - *Đề tài mẫu*:
     - `ケンカしない夫婦ほど\nある日突然別れる\n本当の理由`
     - `大人になっても\n帰りたくなる実家の\nたった1つの共通点`
     - `子どもが本音を話す家と\n心を閉ざす家の\n決定的な違い`
2. **Giải mã sự im lặng & tín hiệu hạ nhiệt ngầm trong quan hệ (`言葉と沈黙の裏の本音` — chủ lực Save)**:
   - *Đề tài mẫu*:
     - `優しい人ほど\nある日突然いなくなる\n本当の理由`
     - `妻が「大丈夫」と笑う時\n心の中で起きていること`
     - `夫が車の中で5分間\n家に入らない本当の理由`
3. **Đọc vị lòng người & tự vệ tâm lý cho người tử tế (`人間関係の防衛心理`)**:
   - *Đề tài mẫu*:
     - `「あの人が悪口言ってたよ」と\n教えてくる人の\n本当の心理`
     - `一番真面目な人ほど\n職場で損をする\n残酷な理由`
4. **Phẩm chất & khoảng cách của người trưởng thành được yêu quý lâu dài (`大人の距離感と信頼`)**:
   - *Đề tài mẫu*:
     - `なぜか一緒にいると\n心が休まる人の\nたった1つの共通点`
     - `本当に賢い大人が\n絶対に口にしない言葉`

---

## 3. Kịch Bản Chuẩn Mẫu (`19` Câu · `501` Chữ ≈ `67,5 Giây`)

- **`masthead` (In dọc trên trang sách mở Scene 1)**: `ケンカしない夫婦ほど\nある日突然別れる\n本当の理由`
- **`speaker`**: `"aivis:まお/おちつき"` (`speed: 1.15`, `line_pause: 0.20`, `scene_pause: 0.34`, BGM `kotoba-modern-rhodes.mp3`)
- **Lời đọc từng cảnh**:
  1. *(Scene 1 — Trang sách mở zoom `+24.5%`)* `ケンカしない夫婦ほど、ある日突然別れる本当の理由。`
  2. *(Scene 2 — Toàn cảnh phòng ăn chiều tà)* `「うちはケンカしないから円満」と思う人ほど危険です。`
  3. `突然別れを切り出される家には、ある共通点があります。`
  4. *(Scene 3 — Gia đình A rộn ràng)* `隣のAさん夫婦は、小さなことでよく言い合いをします。`
  5. `「また靴下を裏返しのまま出してる」と妻が怒ります。`
  6. `夫も「今やろうと思ってたよ」と返し、食卓は賑やかです。`
  7. `文句を言うのは「言えば伝わる」と信じている証拠です。`
  8. *(Scene 4 — `暗転` → Bàn ăn im lặng nhà B + Cận mặt chồng nhìn điện thoại)* `一方でBさんの家には、怒鳴り声が一切ありませんでした。`
  9. `夫がスマホを見ながら生返事をしても、妻は黙っています。`
  10. *(Scene 5 — `暗転` → Bồn rửa bát + Cận mắt vợ thở dài)* `ただ静かに皿を下げ、台所で小さく息を吐くだけです。`
  11. `頼んで嫌な顔をされるのがつらくて、全部一人で片づけます。`
  12. *(Scene 6 — Nụ cười xã giao nguội lạnh)* `やがて妻は愚痴一つ言わず、穏やかに微笑むようになりました。`
  13. `夫はそれを「妻が丸くなった」「円満だ」と勘違いします。`
  14. *(Scene 7 — Giải mã cơ chế tâm lý)* `しかし心理学で一番危険なサインは、怒りではなく無関心です。`
  15. `「何を言っても無駄」と脳が悟った瞬間、人は黙ります。`
  16. `静かなのは仲が良いからではなく、心の引っ越しを終えたからです。`
  17. *(Scene 8 — Chi tiết chiếc phong bì trắng & cú chốt lạnh)* `そして子どもが巣立った朝、食卓に白い封筒を置いて去ります。`
  18. `相手がまだ文句をぶつけてくるうちは、関係は直せます。`
  19. `本当に怖いのは口論ではなく、テレビの音だけが響く優しい沈黙です。`
