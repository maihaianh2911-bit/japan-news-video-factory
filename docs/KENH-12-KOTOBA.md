# KÊNH 12 (`style: "kotoba"` — `Cinema v5.1`) — Anime Màu Nước Tâm Lý Chữa Lành & Trang Sách Mở Nhanh (`心理の窓` · `@kazoku_kenko_1`)

> [!IMPORTANT]
> **Trạng thái Khóa Cứng `Cinema v5.1` (`31/12/2026` — `KENH-12-KOTOBA` · PA2 BKT-Safe `aivis:まお/おちつき` + Phụ Đề `62px` Có Nền Mờ Chống Chói + Cắt Sạch Nhấp Nháy Fade + Giảm Đen `暗転` + Không Bao Giờ Dài Lê Thê `79s`):**
> 1. **Giữ 1 Vỏ Nhận Diện Duy Nhất `kotoba` (Anime Màu Nước Dịu Sáng + Mincho Trắng Chính Tâm), Vá Toàn Bộ 4 Điểm Chết Từ Số Liệu Thực Chiến (`#438`)**:
>    - **Phụ đề Mincho `62px` (`stroke 5.8px`) + Gối Nền Mờ Mềm Lông Vũ (`localized feathered scrim`, `x = 132..916`)**: Chữ trắng tuyết `#FFFFFF` đọc sắc lẹm ngay trên cảnh bếp/phòng khách anime sáng rực mà vẫn giữ trọn nét thanh tao (không hộp đen thô cứng). **Khóa `fade_u = 1.0` tức thì** — diệt sạch hiện tượng chữ chớp mờ mỗi `1.3s`!
>    - **Mở Màn `0.0s` Nhanh Gọn Có Hạt Nắng Chuyển Động**:
>      - Dùng trang sách mở `kotoba_book_base.jpg` thì câu tiêu đề **khóa `<= 20` chữ (`<= 2.2s` tối đa)** kèm hạt nắng ấm bay ngay từ `0.0s` rồi cắt thẳng vào cảnh anime — **tuyệt đối không treo sách tĩnh `3.8–4.5s`**!
>      - Từ `2027-01-01`, v5.1 **cho phép mở thẳng `0.0s` bằng cảnh cận mặt anime giàu cảm xúc** (`direct anime opener`) để giữ nhịp dừng ngón tay tối đa khi không cần bìa sách.
>    - **Tiết Chế `暗転` Dip-to-Black & Nén Thời Lượng Vàng `60–66s`**: Giảm nhịp nhúng tối xuống `0.16s` chỉ ở chuyển cảnh lớn (`beat.cut != "hard"`), siết kịch bản gọn sắc **`400–480` chữ (`510–610` mora) = `60–66s`** chuẩn BKT (`0%` lê thê `79s`!).
>    - **Broadcast Audio `-14.5 LUFS` & Caption Sạch**: Giọng `aivis:まお/おちつき` chuẩn hóa `-14.5 LUFS`, BGM `kotoba-modern-rhodes.mp3` `-35.5 LUFS` cắt Vocal Pocket. Caption `4–6` hashtag + câu hỏi đồng cảm, **CẤM `credits.txt`**!

---

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok Nhật đối chiếu | Link kênh | Kỷ lục View / Save | Tinh hoa áp dụng vào Kênh 12 (`style: "kotoba"` `v5.0`) |
| --- | --- | --- | --- |
| **`@shinrinomado`** *(心理の窓 — 開いた本＋水彩アニメ物語)* | https://www.tiktok.com/@shinrinomado | `394K` views · **`43.5%` Save ratio** | Mở `0.0s` bằng trang sách mở chữ dọc zoom sâu `+24.5%` tới khi đọc hết câu tiêu đề; thân bài đa góc máy anime màu nước dịu sáng + chuyển cảnh `暗転` + chữ Mincho trắng nhỏ tinh tế chính giữa màn hình. |
| **`@true_minty`** *(家族・人間関係の気づき)* | https://www.tiktok.com/@true_minty | `118.8K – 993.9K` views | Không kể chuyện cổ tích ngụ ngôn động vật; vào thẳng tình huống thật trong gia đình/công sở Nhật Bản với những chi tiết thắt lòng nhưng chữa lành sâu sắc. |

---

## 1. Thông Số Kỹ Thuật Duy Nhất Của Kênh 12 (`news/kotoba.py` & `kotoba_book_problems`)

| Hạng mục | Chuẩn khóa cứng `Cinema v5.0` |
| --- | --- |
| **Tài khoản & Khung** | `@kazoku_kenko_1` · `"style": "kotoba"` · `"kicker": "心理の窓"` · `1080×1920 @ 30fps` |
| **Giọng đọc & Nhạc nền** | `"speaker": "aivis:まお/おちつき"` (bắt buộc khai báo tường minh!) · `"pace": {"speed": 1.15, "line_pause": 0.20, "scene_pause": 0.34}` · `"voice": 2.4` · BGM `"music:file:stories/media/music/kotoba-modern-rhodes.mp3"` (`"volume": 0.25–0.26`). |
| **Scene 1 — Mở Màn Nhanh `<= 2.2s`** | Lựa chọn A (Sách mở nhanh): `kotoba_book_base.jpg` (`depth: false`, hạt nắng bay từ `0.0s`) + tiêu đề **`<= 20` chữ (`<= 2.2s`)** khớp `masthead`. Lựa chọn B (v5.1 từ `2027-01-01`): mở thẳng `0.0s` bằng cảnh cận anime `9:16` giàu cảm xúc (không cần `kotoba_book_base.jpg`). |
| **Scenes 2..N — Storyboard Anime** | Tối thiểu **`>= 6–7` scenes** và **`>= 18` cú cắt góc máy `file:` anime màu nước `9:16`** (`"depth": false`, `"focus": [0.5, 0.5]`, `0%` chữ trong tranh). Phụ đề `62px` có gối nền mờ mềm `x = 132..916`, chuyển vế tức thì `0` chớp fade. |
| **Kịch bản & Thời lượng vàng** | **`60s – 66s`** chuẩn BKT (`>= 14–16` câu ngắn `<= 34` chữ/câu · tổng **`390 – 480` chữ** · **`500 – 610` mora `"say"` thuần kana** · `>= 1` câu thoại/tiếng lòng `「…」` · `0%` ngụ ngôn động vật · `0%` share-bait). Caption `4–6` hashtag + câu hỏi cuối, **CẤM `credits.txt`**. |

---

## 2. Mẫu JSON Kịch Bản Chuẩn `Cinema v5.0` (`style: "kotoba"`)

```json
{
  "stage": "render",
  "issue": 512,
  "date": "2026-12-31",
  "title": "優しい人ほど、ある日突然いなくなる本当の理由",
  "source": "対人心理学・感情抑制とバーンアウト（ドアスラム現象）に関する臨床知見",
  "style": "kotoba",
  "kicker": "心理の窓",
  "speaker": "aivis:まお/おちつき",
  "masthead": "優しい人ほど\nある日突然いなくなる\n本当の理由",
  "pace": { "speed": 1.15, "line_pause": 0.20, "scene_pause": 0.34 },
  "voice": 2.4,
  "fx": { "motion": true, "depth": false, "text": true, "enhance": true },
  "searches": [
    "music:file:stories/media/music/kotoba-modern-rhodes.mp3",
    "file:stories/media/assets/kotoba_book_base.jpg",
    "file:stories/media/2026-12-31-kenh12-yasashii-hito/shot_01.jpg",
    "file:stories/media/2026-12-31-kenh12-yasashii-hito/shot_02.jpg"
  ],
  "music": { "pick": "1-1", "volume": 0.25 },
  "scenes": [
    {
      "lines": [
        {
          "text": "優しい人ほど、ある日突然いなくなる本当の理由。",
          "say": "やさしいひとほど、あるひとつぜんいなくなるほんとうのりゆう。"
        }
      ],
      "photo": [
        { "pick": "2-1", "move": "push-in", "depth": false }
      ]
    },
    {
      "lines": [
        {
          "text": "いつも笑顔で「大丈夫だよ」と言う人が、職場にいませんか。",
          "say": "いつもえがおで、だいじょうぶだよ、というひとが、しょくばにいませんか。"
        },
        {
          "text": "周囲はつい、その人の優しさに甘え続けてしまいます。",
          "say": "しゅういはつい、そのひとのやさしさにあまえつづけてしまいます。"
        }
      ],
      "photo": [
        { "pick": "3-1", "move": "push-in", "depth": false, "line": 0 },
        { "pick": "4-1", "move": "pan-right", "depth": false, "line": 1 }
      ]
    }
  ]
}
```

---

## 3. Ngân Hàng 30 Chủ Đề Tâm Lý Chữa Lành & Trang Sách Mở Bất Hủ (`0%` Ngụ Ngôn Động Vật · `0%` TOP5 Rác)

### Nhóm A — Tiếng Lòng Đằng Sau Sự Im Lặng & Chữa Lành Người Quá Tử Tế (`8` bài)
1. **`優しい人ほど\nある日突然いなくなる\n本当の理由`**: Người luôn cười nói `「大丈夫」` không phải không biết đau, mà đang âm thầm trừ điểm trong im lặng cho tới ngày khép cửa rời đi không một lời báo trước.
2. **`頼み事を断れない人が\n心の中で抱えている\n小さなSOS`**: Vì sao người hay nhận phần thiệt về mình lại thấy tội lỗi mỗi khi nói chữ `「無理です」` và cách đặt lại ranh giới dịu dàng mà không làm tổn thương ai.
3. **`「大丈夫」が口癖の人ほど\n本当は一番\n助けを求めている`**: Giải mã cơ chế phòng vệ của những người sợ làm phiền người khác từ thuở nhỏ (`迷惑をかけたくない心理`).
4. **`真面目で責任感が強い人ほど\n職場で損をしてしまう\n残酷な仕組み`**: Câu chuyện hai nhân viên cùng phòng — vì sao công việc cứ dồn mãi về phía người không bao giờ than vãn và nghệ thuật "chừa lại 20% khoảng thở".
5. **`なぜか人に舐められやすい人が\n無意識にやっている\n優しさの使い間違い`**: Sự khác biệt giữa "tử tế có ranh giới" và "tự hạ thấp bản thân trước khi đối phương kịp nhờ".
6. **`一人で抱え込んで泣く人が\n今夜から手放していい\n3つの思い込み`**: Gỡ bỏ gánh nặng `「ちゃんとしなきゃ」「期待に応えなきゃ」` khiến người trưởng thành kiệt sức.
7. **`傷つきやすい繊細な人が\n実は持っている\n誰にも真似できない才能`**: Khả năng đọc được sự thay đổi nhỏ nhất trong giọng nói và bầu không khí (`HSP気質`) khi được đặt đúng môi trường sẽ trở thành món quà quý giá như thế nào.
8. **`「私が我慢すれば丸く収まる」と\n笑い続けた人が\n最後に失うもの`**: Khi sự nhẫn nhịn một chiều làm hỏng cả mối quan hệ lẫn lòng tự trọng của chính mình.

### Nhóm B — Tâm Lý Vợ Chồng & Sự Tinh Tế Trong Căn Nhà Nhật (`8` bài)
9. **`ケンカしない夫婦ほど\nある日突然別れる\n本当の理由`**: Đối chiếu gia đình A hay cãi vặt nhưng còn tin đối phương sẽ lắng nghe vs gia đình B im phăng phắc vì người vợ đã hoàn tất "cuộc chuyển nhà trong tim".
10. **`妻が何も言わなくなった時\n心の中では何が\n終わっているのか`**: Sự nguy hiểm của nụ cười xã giao lịch sự trên bàn ăn khi cơn giận đã chuyển thành sự vô cảm (`無関心`).
11. **`夫が仕事帰りに駐車場の車内で\n10分間だけ動かない\n本当の心理`**: Khoảng đệm chuyển vai (`役割の切り替え`) giữa áp lực công sở và cánh cửa gia đình mà ít người vợ/chồng nói ra thành lời.
12. **`何十年経っても仲がいい夫婦が\n毎日欠かさない\nたった一言の習慣`**: Không phải quà đắt tiền ngày kỷ niệm, mà là hai chữ `「ありがとう」` trước những việc đương nhiên như bữa cơm tối và đôi giày đặt ngay ngắn.
13. **`言葉を飲み込み続けた夫婦に\n子どもが巣立った朝\n訪れる静かな結末`**: Hiện tượng trống rỗng sau khi con cái trưởng thành rời nhà và điều giữ hai người ở lại bên nhau.
14. **`「手伝おうか？」の一言が\n一番相手を疲れさせる\nすれ違いの正体`**: Tâm lý "người khách trong chính ngôi nhà mình" vs sự sẻ chia không cần chờ nhắc việc.
15. **`話し合いができる夫婦と\n言い負かし合いになる夫婦の\n決定的な違い`**: Khi mục tiêu cuộc trò chuyện trượt từ "hiểu nỗi buồn của nhau" sang "chứng minh ai đúng ai sai".
16. **`忙しい時ほど本性が出る\n本当に大切にしてくれる人の\n小さなサイン`**: Cách một người đối xử với bạn khi họ đang mệt mỏi và thiếu thời gian mới là thước đo thật nhất của tình cảm.

### Nhóm C — Gia Đình, Cha Mẹ & Vết Thương / Hơi Ấm Tuổi Trưởng Thành (`7` bài)
17. **`大人になっても\nふと帰りたくなる実家の\nたった1つの共通点`**: Không phải mâm cỗ sang trọng, mà là bầu không khí người mẹ không phán xét, không tra hỏi và luôn giữ tâm trạng bình ổn.
18. **`子どもが本音を話す家と\n「別に」と心を閉ざす家の\n決定的な違い`**: Phản ứng đầu tiên trong `3秒` của cha mẹ khi con kể chuyện thất bại quyết định việc đứa trẻ có còn mở lòng suốt 20 năm sau hay không.
19. **`親に褒められようと\nいい子を演じ続けた大人が\n生きづらくなる理由`**: Những đứa trẻ ngoan không bao giờ đòi hỏi khi lớn lên vẫn không biết mình thực sự thích gì.
20. **`いつも不機嫌で家族を支配する人に\n振り回されなくなる\n心の境界線`**: Tâm lý học Adler về việc tách bạch "tâm trạng của người kia" khỏi "trách nhiệm của bản thân" (`課題の分離`).
21. **`過干渉な親から贈られる\n「あなたのため」という言葉の\n重い正体`**: Phân biệt tình thương tôn trọng quyền tự quyết của con và nỗi lo âu muốn kiểm soát cuộc đời con cái.
22. **`実家に帰るとなぜか\nどっと疲れてしまう人が\n罪悪感を持たなくていい理由`**: Khoảng cách vừa đủ giúp cả cha mẹ và con cái trưởng thành giữ được sự dịu dàng dành cho nhau.
23. **`歳をとった親の背中が\n急に小さく見えた日に\n後悔しないための接し方`**: Ba điều giản dị người con có thể làm trước khi những cuộc điện thoại về quê trở thành kỷ niệm.

### Nhóm D — Đọc Vị Lòng Người & Khoảng Cách Bình Yên Nơi Công Sở / Bạn Bè (`7` bài)
24. **`「あの人が悪口言ってたよ」と\nわざわざ教えてくる人の\n隠された心理`**: Kẻ mang mũi tên lời đồn tới bắn vào tim bạn dưới vỏ bọc "lo cho bạn" thực chất muốn thấy bạn tổn thương.
25. **`なぜか一緒にいると\n心がふっと軽くなる人の\n静かな共通点`**: Ba điều người trưởng thành ấm áp không bao giờ làm: không phủ nhận câu đầu tiên, không giục giã và không tò mò đời tư.
26. **`本当に賢くて強い大人が\n絶対に口にしない\n3つの言葉`**: Càng đi qua nhiều sóng gió, người ta càng ít kể lể nỗi khổ của mình và càng nói năng dịu dàng hơn.
27. **`会った後にどっと疲れる人から\n角を立てずに離れる\n優しい距離の取り方`**: Tín hiệu cơ thể báo động trước cả lý trí khi ở cạnh "người hút cạn năng lượng" (`エナジーバンパイア`).
28. **`他人の幸せを素直に喜べない夜に\n自分の心を守る\n静かな処方箋`**: Không tự trách mình ích kỷ — hiểu rằng đố kỵ chỉ là tấm gương chỉ ra điều bản thân đang khao khát nhưng chưa dám bước tới.
29. **`誰からも嫌われたくない人が\n人間関係で一番\n疲れてしまう理由`**: Quy luật `2:6:2` trong tâm lý học giúp bạn ngừng đốt 100% năng lượng vì 20% người vốn dĩ không cùng tần số.
30. **`40代から人生が穏やかに晴れる人が\n静かに手放した\nたった1つの執着`**: Ngừng sống theo thước đo "trong mắt người ngoài trông có hạnh phúc không" để quay về cảm giác ấm áp thật sự trong lòng mình.
