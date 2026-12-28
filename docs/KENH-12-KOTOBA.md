# Thiết kế Khóa Cứng Kênh 12 (`kotoba` v4.0) — Sức Hút Nam Nữ Trưởng Thành, Vũ Khí Tâm Lý Ứng Dụng & Tiếng Lòng Thầm Kín (`@kazoku_kenko_1`)

> [!IMPORTANT]
> **Trạng thái chốt (`27/12/2026` — `kotoba` v4.0 Centered Safe-Zone & Natural Emotional `間`)**:
> 1. **Căn giữa hoàn hảo `cx = 540.0` (`x = 172..908 < 920`)**: Xóa bỏ hoàn toàn trục lệch trái `cx = 486` khiến Poster bìa và hộp phụ đề `#394` bị méo hẳn về mép trái màn hình. Cả Poster 3 tầng `0.0s` (`y_center = 975`), tem đỏ nghiêng `【悪用厳禁】` lẫn hộp phụ đề kính mờ tối giản (`y_center = 1075`) đều nằm chính tâm `540px` mà vẫn né sạch cột nút bấm phải TikTok (`< 910px`).
> 2. **Phụ đề VREW 1–2 dòng cỡ đại `58–64px` + Lược dấu `。` cuối thẻ**: Chuyển `kotoba` sang bộ ngắt vế thông minh `_kagaku_v4_punch_chunks` + tự ngắt câu thoại dài `> 14` chữ thành 2 dòng cân đối (dứt điểm lỗi câu thoại 18 chữ ép co chữ xuống `42px` hoặc dòng lẻ 3 chữ `それは`), đồng thời bỏ dấu chấm `。` thừa cuối thẻ chuẩn `@kano_kotoba`.
> 3. **Trả lại nhịp thở cảm xúc `間` cho giọng nữ `aivis:まお/おちつき` + BGM Presence Mix**: Khóa nhịp `date >= 2026-12-29` ở **`pace.speed: 1.15` (`1.10–1.19`), `line_pause: 0.20` (`0.15–0.34`), `scene_pause: 0.34` (`0.24–0.50`)** thay cho nhịp súng máy nghẹt thở `1.20x / 0.05s / 0.12s` cũ; BGM Rhodes `kotoba-modern-rhodes.mp3` chạy qua Presence Mix nghe rõ êm tai từ giây `0.0s`.

---

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok Nhật đối chiếu | Link kênh / Tìm kiếm | Kỷ lục View / Save tiêu biểu | Bài học cốt lõi áp dụng vào Kênh 12 (`kotoba` v4.0) |
| --- | --- | --- | --- |
| **`@kano_kotoba`** *(かの｜大人の言葉と本音)* | https://www.tiktok.com/@kano_kotoba | `553K – 922K` views (`808.6K` bài Sức hút đàn ông trưởng thành `TOP5`) | Poster 3 tầng không khung nền ở `0.0s` (Trắng + Đỏ/Vàng + Badge lớn chính tâm `cx = 540`), hộp phụ đề tối giản ngang tầm mắt dưới `y = 1075` tô Đỏ `#ff3b3b` & Vàng `#ffd43b` ngay trong câu, không che gương mặt nhân vật. |
| **`@true_minty`** *(大人の本音・恋愛心理)* | https://www.tiktok.com/@true_minty | `993.9K` views | Giải mã `3–5` tầng ẩn ý thật đằng sau 1 câu nói đời thường (`「忙しい」「大丈夫」「なんでもいい」`) kèm trích dẫn tiếng lòng trực tiếp `「…」`. |
| **`@renai.karte`** *(恋愛カルテ｜悪用厳禁の心理術)* | https://www.tiktok.com/@renai.karte | `608.8K` views · `9,783` saves | Gắn tem đỏ nghiêng `【悪用厳禁】` / `【保存版】` ở `0.0s`, trao kỹ thuật tâm lý ứng dụng dùng được ngay (`ツァイガルニク効果`, `単純接触効果`, `特別扱い`). |
| **Cụm `#大人の色気` / `#恋愛心理学`** | https://www.tiktok.com/tag/%E6%81%8B%E6%84%9B%E5%BF%83%E7%90%86%E5%AD%A6 | `500K – 1.4M+` views | Giọng đọc điềm tĩnh có khoảng nghỉ cảm xúc (`間` `0.20–0.34s`), kết bài bằng câu hỏi đếm số mục trúng tim đen (`何個当てはまった？👇`). |

---

## 1. Nhận diện Kênh & Chuẩn Kỹ Thuật (`0đ` 100%)

| Hạng mục | Chuẩn khóa cứng `v4.0` | Lý do & Đối chiếu TikTok Nhật |
| --- | --- | --- |
| **Tài khoản & Khung** | `@kazoku_kenko_1` · `"style": "kotoba"` (`Nhóm A: 100% file: AI 9:16`) | Khóa đồng nhất 1 nhân vật/cặp đôi Nhật `32–48 tuổi` hiện đại (`v3.2-deplastic`). |
| **Giọng đọc & Nhịp thở** | `"speaker": "aivis:まお/おちつき"` · **`pace.speed: 1.15` (`1.10–1.19`)** · **`line_pause: 0.20` · `scene_pause: 0.34`** · `"voice": 2.4` | Dứt điểm nhịp đọc gấp gáp `0.05s` không kịp thấm cảm xúc; giữ khoảng lặng `間` tinh tế chuẩn `@kano_kotoba`. |
| **BGM chuẩn (`Presence Mix`)** | `kotoba-modern-rhodes.mp3` (sức hút/bản năng/tình cảm) hoặc `kagaku-scifi-tension.mp3` (cho bài `【悪用厳禁】` / `NG`) ở `volume: 0.24–0.28` | Cấm cứng nhạc cổ điển buồn ngủ `bach-prelude`, `satie-*`, `owner-flute`. |
| **Safe-Zone Chính Tâm `cx = 540`** | Trục **`cx = 540.0`** (`x = 172..908 < 920`, `y_center = 1075`, Poster `0.0s` tại `y_center = 975`) | Cân đối tuyệt đối giữa màn hình, chữ Gothic `MPLUS1p-Black` `58–64px` 1–2 dòng bỏ dấu `。` thừa + tô Đỏ `#ff3b3b` / Vàng `#ffd43b`. |
| **Tường lửa chống đụng K13** | Độc quyền **Nam ⇄ Nữ, Sức hút phái mạnh/phái đẹp, Hẹn hò & Vợ chồng `32–55 tuổi`** | `0%` bạn bè công sở / nghỉ hưu cô độc tuổi 50+ (thuộc Kênh 13 `otona`). |

---

## 2. Ma Trận 4 Khuôn Xoay Vòng Đã Cân Bằng Lại (`75%` Hấp Dẫn & Vũ Khí Tâm Lý / `25%` Phản Tỉnh NG)

1. **Khuôn 1 (`30%` — Đỉnh `808.6K` `@kano_kotoba`) — Sức Hút & Khí Chất Đàn Ông / Phụ Nữ Trưởng Thành `35–55 Tuổi` (`モテる大人の特徴 TOP5`)**: Giải mã vì sao người có "khoảng lặng & sự điềm tĩnh (`余裕`)" khiến người khác phái say mê theo cơ chế hormone não bộ (`PEA`, `ドーパミン`, `ハロー効果`).
2. **Khuôn 2 (`25%` — Đỉnh `608.8K` / `9,783` saves `@renai.karte`) — Vũ Khí Tâm Lý Chủ Động Dùng Được Ngay (`【悪用厳禁】使える恋愛・夫婦テクニック 4選 / TOP5`)**: Gắn tem đỏ nghiêng `【悪用厳禁】` ở `0.0s`, trao kỹ thuật giao tiếp dựa trên thí nghiệm tâm lý thật (`単純接触効果`, `ツァイガルニク効果`, `特別扱い`).
3. **Khuôn 3 (`25%` — Đỉnh `993.9K` `@true_minty`) — Giải Mã 3–5 Tầng Ẩn Ý Sau 1 Câu Nói / Cử Chỉ Hàng Ngày (`何気ない一言の裏にある本音`)**: Bóc lớp vỏ ngôn từ đời thường (`「なんでもいい」「大丈夫」「忙しい」`) ra 3–5 tầng tâm lý thật.
4. **Khuôn 4 (`20%` — Tối đa 4 bài làm 1 bài) — Phản Tỉnh Vết Rạn Ngầm Vợ Chồng (`一瞬で冷める言動 TOP5`)**: Chạm đúng câu nói vô tình giết chết tự tôn của vợ/chồng kèm lối thoát chữa lành cuối bài.

---

## 3. Năm Luật Kịch Bản Triệu View Khóa Tự Động Trong `kotoba_v2_problems` (`v3.0`)

1. **Luật 1 — Poster Hook `0.0s` `masthead` (`2–4` dòng `<= 13` chữ/dòng + `TOP5 / 4選 / 3段階`) & Nhá Hàng Đỉnh Điểm Ở Scene 1**: Dòng đầu có thể gắn tem `【悪用厳禁】` / `【保存版】`, dòng cuối là `TOP5 / 5選 / 4選`; Scene 1 bắt buộc treo mồi tò mò vào mục cuối (`特に第1位は…` / `特に4つ目は…`).
2. **Luật 2 — Khóa Thời Lượng `>= 1 Phút` Với Nhịp Thẻ Cực Ngắn**: Bắt buộc **`>= 6` cảnh, `>= 18` câu `<= 32` chữ**, tổng **`>= 420` chữ & `>= 560` mora `"say"` thuần kana** (`63–72s` ở `aivis:まお/おちつき` `1.20x`).
3. **Luật 3 — Cấu Trúc Đếm Ngược / Phân Tầng Linh Hoạt (`TOP5` / `①→④ 4選` / `1つ目→3つ目`) & Cấm Tản Văn Ông Bà Già U70**: Chặn cứng `定年退職の日 / 38年間 / 老後の夫婦 / 遺言 / お墓`.
4. **Luật 4 — Thoại Nội Tâm Trực Tiếp `「…」` (`>= 2` câu) + Mỏ Neo Tâm Lý / Hormone Não Bộ**: Bắt buộc có ít nhất 2 câu thoại/tiếng lòng trong ngoặc `「…」` và từ khóa cơ chế tâm lý (`本音 / 心理 / 脳 / ドーパミン / PEA / 効果 / 本能 / 余裕`).
5. **Luật 5 — Caption Giấu Đáp Án + Xoay Vòng 3 Kiểu Câu Hỏi Tương Tác**: Cấm tóm tắt lộ kết quả trong `caption.txt`; bắt buộc kết đoạn đầu bằng câu hỏi kích bình luận (`？ / 👇 / いくつ / どれ / コメント`).

---

## 4. Ngân Hàng 30 Đề Tài Cover Viral Mới (`0%` Trùng Bài Đã Làm Trong `DA-LAM.md`)

| # | Khuôn | `masthead` Poster `0.0s` gợi ý | Chủ đề & Cơ chế Tâm lý / Não bộ đính kèm |
| :---: | :---: | --- | --- |
| 1 | Khuôn 1 | `若い子より圧倒的に沼る\n40代50代男性の色気\nTOP5` | Sự điềm tĩnh không vội vàng kích hoạt `ドーパミン` & cảm giác an toàn bản năng |
| 2 | Khuôn 2 | `【悪用厳禁】\n相手が勝手に意識する\n心理テク4選` | Hiệu ứng `ツァイガルニク` (ngắt cuộc trò chuyện đúng lúc vui nhất) |
| 3 | Khuôn 3 | `妻が「大丈夫」と言う時\n心の中に隠した本音\nTOP5` | Từ tiếng thở dài cầu cứu đến trạng thái đóng cửa kỳ vọng (`サイレント失望`) |
| 4 | Khuôn 4 | `夫が一瞬で冷める\n妻の何気ない一言\nTOP5` | Hạ thấp chồng trước mặt con cái (`「パパみたいになっちゃダメ」`) |
| 5 | Khuôn 1 | `なぜかずっと愛される\n大人の女性の余裕\nTOP5` | Biết nhận sự giúp đỡ bằng câu `「ありがとう、助かる」` thay vì `「すみません」` |
| 6 | Khuôn 2 | `【保存版】\n夫婦の会話が劇的に増える\n魔法の質問4選` | Quy tắc phản hồi `オウム返し＋感情の言語化` làm não tiết `オキシトシン` |
| 7 | Khuôn 3 | `男性が本命の女性だけに\n無意識で出すサイン\nTOP5` | Nhớ chi tiết nhỏ cách đây 3 tháng & giọng trầm xuống `1トーン` |
| 8 | Khuôn 1 | `同性からも異性からも\n一目置かれる大人の男\nTOP5` | Không khoe quá khứ, lắng nghe `7割`, mùi hương & cổ áo phẳng phiu (`ハロー効果`) |
| 9 | Khuôn 2 | `【悪用厳禁】\n一度離れた相手の心を\n引き戻す行動4選` | Hiệu ứng `希少性の原理` — ngừng đuổi theo để khôi phục giá trị bản thân |
| 10 | Khuôn 4 | `妻が一生忘れない\n夫の無神経な言動\nTOP5` | Bênh người ngoài/mẹ ruột bằng câu `「悪気はないんだから」` khi vợ tổn thương |
| 11 | Khuôn 1 | `結婚して10年経っても\n夫が惚れ直す妻の瞬間\nTOP5` | Khoảnh khắc bất ngờ khen tự tôn người đàn ông ở nơi chỉ có 2 người |
| 12 | Khuôn 3 | `男が急に黙り込む時\n頭の中で起きている事\nTOP5` | Không phải hết yêu mà là cơ chế não đơn nhiệm (`シングルタスク`) đang tự xử lý áp lực |
| 13 | Khuôn 2 | `【保存版】\n初対面で「また会いたい」と\n思わせる会話術4選` | Hiệu ứng `ネームコーリング` (gọi tên nhẹ nhàng) + câu khen gián tiếp qua người thứ 3 |
| 14 | Khuôn 1 | `本能レベルで惹かれる\n「聞き上手」な大人の秘密\nTOP5` | Tuyệt đối không cướp lời bằng chữ `「でも」「私なんて」` |
| 15 | Khuôn 3 | `女性が「なんでもいい」と\n答える時の本当の意味\n4選` | Muốn được thấy sự quan tâm chọn lọc 2 phương án thay vì bị hỏi trống không |
| 16 | Khuôn 4 | `実は相手が限界な時に\n出している危険サイン\nTOP5` | Khi người hay cằn nhằn bỗng nhiên mỉm cười lịch sự và không còn đòi hỏi gì nữa |
| 17 | Khuôn 1 | `年齢を重ねるほど\n圧倒的にモテる人の習慣\nTOP5` | Chăm chút đôi giày, hàm răng, tư thế lưng và giữ khoảng cách riêng tư tinh tế |
| 18 | Khuôn 2 | `【悪用厳禁】\n特別扱いされていると\n錯覚させる言葉4選` | Cụm từ khóa bí mật chung `「〇〇さんにしか言えないんだけど」` (`秘密の共有効果`) |
| 19 | Khuôn 3 | `LINEの返信スピードで\n見抜ける相手の本気度\nTOP5` | Độ dài và câu hỏi mở ở cuối tin nhắn quan trọng gấp 5 lần tốc độ trả lời |
| 20 | Khuôn 1 | `一緒にいるだけで癒やされる\n大人の女性の共通点\nTOP5` | Biểu cảm ổn định không bắt đối phương phải đoán tâm trạng (`感情の安定性`) |
| 21 | Khuôn 4 | `一気に恋愛対象から外れる\n残念なおじさんの行動\nTOP5` | Kể công thời trẻ, chê nhân viên phục vụ, đứng quá sát vùng an toàn `45cm` |
| 22 | Khuôn 2 | `【保存版】\n喧嘩になりそうな空気を\n3秒で変える返し方4選` | Hạ tốc độ nói xuống `0.8倍` + thừa nhận cảm xúc trước khi bàn đúng sai |
| 23 | Khuôn 3 | `男性が弱音を吐いた時に\n本当に求めている言葉\nTOP5` | Không cần lời khuyên giải pháp, chỉ cần câu công nhận `「そこまで頑張ってたんだね」` |
| 24 | Khuôn 1 | `なぜか手放したくなくなる\nパートナーの共通点\nTOP5` | Có thế giới riêng cuốn hút khiến nửa kia luôn thấy mới mẻ (`適度な自立`) |
| 25 | Khuôn 2 | `【悪用厳禁】\n目が合った瞬間に\nドキッとさせる視線テク4選` | Nhìn thêm `1.5秒` rồi mỉm cười thu ánh mắt ngang thay vì cúi gằm xuống đất |
| 26 | Khuôn 3 | `「忙しい」が口癖の人が\n隠している本当の心理\nTOP5` | Ưu tiên trong lòng đã thay đổi hoặc nỗi sợ bị đánh giá là người không quan trọng |
| 27 | Khuôn 4 | `夫婦仲が静かに冷え切る\n寝室と食卓のNG習慣\nTOP5` | Nhìn màn hình điện thoại suốt bữa tối (`ファビング現象` làm giảm `40%` hài lòng hôn nhân) |
| 28 | Khuôn 1 | `若い頃より40代から\n急に魅力が増す人の特徴\nTOP5` | Biết tự trào nhẹ nhàng về khuyết điểm của mình (`自己開示の余裕`) |
| 29 | Khuôn 2 | `【保存版】\nパートナーが自ら動きたくなる\n魔法の頼み方4選` | Nhờ cụ thể 1 việc nhỏ kèm lý do dựa vào thế mạnh đối phương (`ラベリング効果`) |
| 30 | Khuôn 3 | `本当にあなたを大切に思う人が\n絶対にしない行動\nTOP5` | Không bao giờ đem điểm yếu bạn tâm sự riêng ra làm trò đùa trước mặt người khác |

---

## 5. Kịch Bản Mẫu Vàng Đã Chốt (`v4.1` — Công Thức `@true_minty` `993.9K` × `@kano_kotoba` `808.6K` Hạ Nhiệt Cảm Xúc `TOP5` & Cắt Lạnh Sau `第1位`)

> **Nâng cấp `v4.1` (`date >= 2026-12-30` — `478` chữ / `602` mora ≈ `68,8s` ở giọng nữ `aivis:まお/おちつき` `1.15x`, bảo vệ màu Vàng `#ffd43b` cho `第5位..第2位` không bị `keywords` nhuộm Đỏ nhầm, chuẩn hóa `体言止め` cho dòng xướng hạng + `です・ます` cho lời giải mã, gỡ ép từ `ドーパミン` máy móc & cắt lạnh `<= 2` câu ngay sau `第1位`)**:
> - Vượt hẳn các bài tâm lý liệt kê ngang hàng (*"5 là mệt, 4 là buồn, 3 là muốn giúp..."*) hay kết bài giảng đạo `内面を磨いていきましょう`, bản `V2` dựng thang **Hạ nhiệt cảm xúc 5 nấc (`Thermal Decay`)**: từ sự nhường nhịn ấm áp ở `第5位` → nỗi sợ bị chê phiền ở `第4位` → tín hiệu cầu cứu cuối cùng ở `第3位` → sự buông xuôi lặng lẽ ở `第2位` → đến khoảnh khắc **`心のシャッターが完全に閉じた` ở `第1位`** (nụ cười không chạm tới đáy mắt), rồi đóng sập bằng 2 câu nghịch lý lạnh khiến cả nam lẫn nữ phải xem lại từ đầu.

- **`masthead`**: `女性が「大丈夫」と言う時\n心の中に隠した本音\nTOP5` (`speaker: "aivis:まお/おちつき"`)
- **17 câu cực ngắn chuẩn (`<= 32` chữ/câu)**:
  1. `女性の「大丈夫」を言葉通りに信じる男は、ある日突然振られます。`
  2. `第5位、場の空気を壊したくない気遣い。`
  3. `「ここで不機嫌になったら悪い」と、自分の感情に蓋をしています。`
  4. `第4位、面倒な女だと思われたくない防衛心。`
  5. `本当は甘えたいのに、重いと嫌われるのが怖くて強がっています。`
  6. `第3位、言わなくても異変に気づいてほしいサイン。`
  7. `「本当に大丈夫？」ともう一度だけ聞いてほしい期待があります。`
  8. `ここで「そっか」とスマホに戻ると、心の温度が一気に下がります。`
  9. `第2位、説明しても無駄だという静かな諦め。`
  10. `過去に本音を話しても「考えすぎ」と流された記憶が言葉を止めます。`
  11. `怒っているのではなく、あなたへの期待を手放し始めた段階です。`
  12. `そして第1位、心のシャッターが完全に閉じた合図。`
  13. `目が笑っていない「大丈夫、気にしないで」は許しではありません。`
  14. `「もうこの人に何を言っても無駄」と、別れの準備を終えた通告です。`
  15. `連絡も減り、あなたの前で一切わがままを言わなくなります。`
  16. `女性がまだ怒ったり文句を言ったりするうちは、関係は修復できます。`
  17. `一番怖いのは涙ではなく、何も求めなくなった笑顔の「大丈夫」です。`
