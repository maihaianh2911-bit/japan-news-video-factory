# KÊNH 13 (`style: "otona"` — `Cinema v5.0`) — Điện Ảnh Tả Thực 35mm Gia Đình, Vợ Chồng Lâu Năm & Cha Mẹ – Con Cái Trưởng Thành Nhật Bản (`大人の家族と人生の知恵` · `@reiwa_gokazoku`)

> [!IMPORTANT]
> **Trạng thái Khóa Cứng `Cinema v5.0` (`29/12/2026` — `KENH-13-OTONA-KAZOKU` · Điện Ảnh Tả Thực `35mm` Gia Đình & Cha Mẹ – Con Cái Nhật Bản · Camera `warpAffine` Mượt `0` Lắc `breath`, `0` Giật Phụ Đề):**
> 1. **Định vị Đề Tài Chạm Trái Tim Tệp `40–75+` (`実家・親子・熟年夫婦・家族の転機`)**:
>    - Khác hẳn Kênh 12 (`kotoba` — trang sách mở + anime màu nước chữa lành tâm lý cá nhân/công sở), Kênh 13 là **Điện Ảnh Nhiếp Ảnh Tả Thực 35mm (`Leica 50mm f/1.4 · Kodak Portra 400 · v3.2-deplastic`)** chuyên sâu về **Con cái trưởng thành về thăm cha mẹ già (`帰省・実家`), Tình nghĩa không lời của vợ chồng lâu năm (`熟年夫婦の絆`), Bước ngoặt gia đình khi con ra riêng / cha mẹ nghỉ hưu & Khoảng cách ấm áp tuổi `50+`** (`0%` hẹn hò yêu đương trẻ con `恋愛心理 / モテテク`).
> 2. **Chuyển Động Camera Mượt Tuyệt Đối & Giao Diện Washi 3 Pha Tinh Tế (`news/kotoba.py`)**:
>    - **Zero `breath` wobble · Zero cut blink · Zero subtitle bounce**: Chuyển toàn bộ khung hình `9:16` sang nội suy 1 lượt `cv2.warpAffine` mượt êm như máy quay điện ảnh trên dolly, tắt hoàn toàn hiệu ứng lắc `handheld_breath` và khóa cứng tọa độ phụ đề Mincho (`0.0px` nảy dọc).
>    - **3 Pha Thẻ Giấy Washi Trắng Ngà Chính Tâm `cx = 540` (`x = 172..908 < 920`)**:
>      - **Cảnh 1 & `cover.jpg`**: Thẻ Washi Đỉnh `masthead` (`1–28` chữ, `y = 194..388`) tự mờ sạch sau Cảnh 1 để nhường trọn không gian cho ánh sáng ngôi nhà Nhật.
>      - **Thân bài (`Scenes 2..N`)**: Phụ đề nổi `ShipporiMinchoB1-ExtraBold` `58px` viền đen sâu `#0a0d14` + điểm nhấn Vàng Văn Học `#f4c87a`.
>      - **Cảnh Kết**: Pill Washi Chốt Hạ Đáy `kicker` (`6–26` chữ tại `y = 1374`) đồng bộ 1:1 với câu đúc kết sắc gọn cuối bài (`ピーク切り`) kích thích lượt bấm **Save (`保存`)** tối đa.

---

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok Nhật đối chiếu | Link kênh | Kỷ lục View / Save | Tinh hoa áp dụng vào Kênh 13 (`style: "otona"` `v5.0`) |
| --- | --- | --- | --- |
| **`@true_minty`** *(実家・親子・家族の共通点)* | https://www.tiktok.com/@true_minty | `993.9K` views · `118.8K` views (`よく帰ってくる実家`) | Khai thác chính xác những khoảnh khắc đời thường ở bậc thềm `玄関`, bàn ăn quê nhà và dáng lưng cha mẹ già khiến cả thế hệ con cái lẫn cha mẹ `50–70+` cùng bình luận. |
| **`@de.lyogolyogo1`** *(50代からの人生と家族の分岐点)* | https://www.tiktok.com/@de.lyogolyogo1 | `571K` views | Đối chiếu 2 kiểu gia đình / 2 cách ứng xử sau `10年後` kèm dữ liệu khảo sát xã hội học Nhật Bản. |
| **`@50sai_torisetsu`** *(50代・60代の知恵と距離感)* | https://www.tiktok.com/@50sai_torisetsu | **`43.7%` Save ratio** | Kết bài bằng châm ngôn đối xứng ngắn đanh khớp với Pill Washi dưới đáy để người xem lưu lại đọc nhiều lần. |

---

## 1. Thông Số Kỹ Thuật Khóa Cứng (`news/kotoba.py` + `kotoba_problems`)

| Hạng mục | Chuẩn khóa cứng `Cinema v5.0` |
| --- | --- |
| **Tài khoản & Khung** | `@reiwa_gokazoku` · `"style": "otona"` · `1080×1920 @ 30fps` · `100%` `file:` ảnh tả thực `35mm` gia đình Nhật `9:16` (`>= 15` cú cắt mượt `push-in`, `pull-back`, `pan-right`, `pan-left`; **cấm** `punch-in` và **cấm** `cut: "zoom" / "flash"`). |
| **Thẻ Washi `masthead` & `kicker`** | `"masthead"`: `1–2` dòng (`1–28` ký tự không tính `\n`) · `"kicker"`: `6–26` ký tự châm ngôn đúc kết hiện trên Pill Washi đáy. |
| **Giọng đọc & Nhạc nền** | `VOICEVOX:青山龍星` · `"pace": {"speed": 1.13, "line_pause": 0.24, "scene_pause": 0.40}` (khung cho phép `speed: 1.09–1.18`) · `"voice": 2.4` · BGM `stories/media/music/kotoba-modern-rhodes.mp3` hoặc `bach-prelude-c-warm.mp3` (`"volume": 0.24–0.28`, trần cứng `<= 0.34`). |
| **Văn thể & Thời lượng** | `>= 6` scenes, `>= 14–16` câu ngắn `<= 38` chữ, **thống nhất `100%` một văn thể (`文体統一`: toàn bộ `常体` hoặc toàn bộ `です・ます`, cấm trộn lẫn)**, tổng **`435 – 525` chữ (`545 – 655` mora `"say"` thuần kana) = `64 – 72 giây`**. Câu cuối khép bằng mệnh đề khẳng định sắc nét (`ピーク切り`), câu hỏi thảo luận đặt ở `caption.txt`. |

---

## 2. Mẫu JSON Kịch Bản Chuẩn `Cinema v5.0` (`style: "otona"`)

```json
{
  "stage": "render",
  "issue": 513,
  "date": "2026-12-31",
  "title": "お盆や正月だけでなく、子どもが大人になっても「ふらっと帰ってくる実家」の決定的な共通点",
  "source": "家族社会学・成人親子関係と帰省頻度に関する意識調査",
  "style": "otona",
  "masthead": "子どもが大人になっても\n「よく帰ってくる実家」の共通点",
  "kicker": "親の「機嫌の安定」が一番の帰省理由",
  "keywords": ["1つ目", "機嫌", "詮索", "玄関"],
  "pace": { "speed": 1.13, "line_pause": 0.24, "scene_pause": 0.40 },
  "voice": 2.4,
  "fx": { "motion": true, "depth": false, "text": true, "enhance": true },
  "searches": [
    "music:file:stories/media/music/kotoba-modern-rhodes.mp3",
    "file:stories/media/2026-12-31-kenh13-jikka-kikyo/shot_00.jpg",
    "file:stories/media/2026-12-31-kenh13-jikka-kikyo/shot_01.jpg"
  ],
  "music": { "pick": "1-1", "volume": 0.25 },
  "scenes": [
    {
      "lines": [
        {
          "text": "大人になっても子どもがふらっと帰ってくる実家には、ある共通点がある。",
          "say": "おとなになってもこどもがふらっとかえってくるじっかには、あるきょうつうてんがある。"
        }
      ],
      "photo": [
        { "pick": "2-1", "move": "push-in", "depth": false, "focus": [0.50, 0.44] }
      ]
    },
    {
      "lines": [
        {
          "text": "豪華な食事より、「ただいま」と笑える穏やかな空気こそが一番の帰省理由なのだ。",
          "say": "ごうかなしょくじより、ただいまとわらえるおだやかなくうきこそがいちばんのきせいりゆうなのだ。",
          "yellow": true
        }
      ],
      "photo": [
        { "pick": "3-1", "move": "pull-back", "depth": false, "focus": [0.50, 0.36] }
      ]
    }
  ]
}
```

---

## 3. Ngân Hàng 30 Chủ Đề Điện Ảnh Gia Đình, Cha Mẹ – Con Cái & Vợ Chồng Tuổi Trưởng Thành Sâu Sắc Nhất

### Nhóm A — Cha Mẹ Già & Con Cái Trưởng Thành (`実家・帰省・親子の距離感` · `10` bài)
1. **子どもが大人になっても「ふらっと帰ってくる実家」の3つの共通点**: Không hỏi dồn chuyện lương bổng/kết hôn, không ép mang quá nhiều đồ về, và quan trọng nhất là tâm trạng của cha mẹ luôn bình ổn ấm áp.
2. **逆に子どもが「お盆と正月すら帰りたくなくなる実家」の無意識の口癖**: Những câu nói xuất phát từ lo lắng (`「まだ結婚しないの？」「隣の〇〇ちゃんは…」`) nhưng biến bậc cửa `玄関` quê nhà thành phòng thẩm vấn.
3. **親の年齢と「あと何回会えるか」を計算した瞬間に涙が止まらなくなる残り時間の算数**: Nếu mỗi năm chỉ về quê `2回` vào dịp Obon và Tết, còn cha mẹ đã `75歳`, thì tổng thời gian thực sự ngồi ăn cơm cùng nhau chỉ còn chưa đầy `10日間`!
4. **独立した我が子から信頼され続ける親が絶対に守っている「口を出さずに見守る距離」**: Chuyển vai từ "người chỉ đường" sang "bến cảng yên tĩnh chỉ lên tiếng khi con thực sự hỏi ý kiến".
5. **実家の冷蔵庫がパンパンになっていたら要注意…高齢の親が出している静かなサイン3選**: Những hộp đồ ăn giống hệt nhau mua trùng trong tủ lạnh và bóng đèn hành lang chưa thay — tín hiệu đầu tiên người con về thăm nhà cần tinh ý nhận ra.
6. **親孝行とは高価な旅行ではなく「親の昔の話を初めて聞くように最後まで聴くこと」だった**: Vì sao người lớn tuổi lặp lại chuyện thời trẻ và niềm hạnh phúc trong ánh mắt họ khi con cái gật đầu lắng nghe không cắt ngang.
7. **母が「何もいらないよ」と言いながら玄関先までいつまでも見送りに出てくる背中の本音**: Khoảnh khắc chiếc xe rẽ khỏi đầu ngõ nhìn qua gương chiếu hậu thấy dáng mẹ đứng vẫy tay nhỏ dần.
8. **親が元気なうちに家族で話しておくと「残された兄弟が絶対に揉めない」3つの約束**: Không phải để tính toán tài sản, mà để hiểu đúng nguyện vọng chăm sóc y tế, sổ sách ngân hàng và kỷ vật của cha mẹ.
9. **兄弟姉妹が大人になってからも仲が良い家にあった「親の絶対に比較しない教育」**: Hậu quả kéo dài 40 năm của câu nói `「お兄ちゃんはできたのに」` vs ngôi nhà công nhận nét riêng của từng đứa con.
10. **娘・息子が結婚した後に「いい関係を築ける親」が引き算している3つの遠慮**: Biết lùi nửa bước trước gia đình nhỏ của con để trở thành người cha/mẹ được cả dâu lẫn rể quý trọng thật lòng.

### Nhóm B — Tình Nghĩa Không Lời Của Vợ Chồng Lâu Năm (`熟年夫婦・定年後の絆` · `10` bài)
11. **定年後に「第二の幸せ」が始まる夫婦と「家庭内別居」になる夫婦を分けた50代の習慣**: Bắt đầu từ việc người chồng tự pha cà phê, tự có thế giới riêng ngoài công việc và tôn trọng nhịp sinh hoạt ban ngày của vợ.
12. **30年連れ添っても空気のように温かい夫婦が守っている「別々の部屋・同じお茶の時間」**: Không cần dính lấy nhau 24 giờ — giữ khoảng không gian riêng tư nhưng mỗi chiều cùng ngồi uống trà `15分` mới là bí quyết bền lâu nhất.
13. **熟年離婚を切り出される夫が最後まで気づかなかった「妻の10年越しの静かな諦め」**: Không phải vì một trận cãi vã lớn sau ngày nghỉ hưu, mà vì hàng nghìn lần người vợ nói khi đang ốm nhưng chỉ nhận lại câu `「じゃあ飯はどうするの？」`.
14. **歳を重ねるほど「やっぱりこの人と結婚してよかった」と思える相手の3つの誠実さ**: Lúc ốm đau ở bệnh viện, lúc gia đình hai bên có biến cố và cách nói lời cảm ơn trước bữa cơm bình dị mỗi tối.
15. **夫婦の会話が減った時に一番効くのは特別な話題ではなく「今日スーパーで見た小さな出来事」**: Nghiên cứu tâm lý gia đình về những lời bắt chuyện nhỏ nhặt (`呼びかけへの応答`) giữ sợi dây gắn kết bền chặt qua tuổi 60.
16. **子どもが全員巣立った夜の静かな食卓で、夫婦をもう一度つなぎ直す「労いの言葉」**: Khép lại 25 năm làm "bố và mẹ" để học cách gọi lại tên nhau như hai người bạn đồng hành.
17. **お金が特別多くなくても老後を穏やかに笑って暮らす夫婦が揃えている「金銭感覚の温度」**: Cùng thấy ngon trước bữa cơm nhà giản dị và không ai tiêu xài sĩ diện với người ngoài.
18. **「ごめん」が言えないプライドを手放した瞬間から、家庭の空気は驚くほど柔らかくなる**: Vì sao hai chữ xin lỗi ngắn gọn lại khó nói nhất với người thân nhất và sức mạnh hóa giải 10 năm căng thẳng của nó.
19. **配偶者に先立たれた後に立ち直れる人と孤立する人を分けた「日常の家事と地域の挨拶」**: Thực tế xã hội học Nhật Bản về tầm quan trọng của việc tự nấu ăn và giữ `3` mối liên kết nhẹ nhàng ngoài gia đình.
20. **何十年経っても相手を「名前」や優しい声で呼ぶ家に流れる穏やかな空気の秘密**: Cách xưng hô trong nhà phản chiếu trực tiếp sự tôn trọng dành cho nhau khi tóc đã bạc.

### Nhóm C — Bước Ngoặt Tuổi `50–60+`, Dọn Dẹp Đời Sống & Ranh Giới Họ Hàng (`人生後半の知恵` · `10` bài)
21. **50代から「親戚付き合い・近所付き合い」で心を守り抜く「腹七分目の距離感」**: Không quá lạnh nhạt nhưng tuyệt đối không bước sâu vào chuyện tiền bạc và nội bộ nhà người khác (`挨拶＋笑顔の一言`).
22. **実家の片づけ（生前整理）がうまくいく家族が絶対に言わないNGワード「これ捨てていい？」**: Đổi từ câu ép vứt bỏ gây phản kháng sang câu hỏi tôn trọng ký ức `「一番大事に残したいものはどれ？」`.
23. **50代で「名刺のいらない居場所」を3つ持っていた人が定年後に一番輝く理由**: Khảo sát thực tế về cú sốc mất vai trò sau ngày trả thẻ nhân viên và cách gieo mầm sở thích độc lập từ tuổi 50.
24. **老後に子どもへ一番感謝される親が遺したものは大金ではなく「整理された1冊のノート」だった**: Ghi gọn ngân hàng, bảo hiểm, mật khẩu và danh sách vài người bạn cần báo tin — món quà yêu thương thiết thực nhất.
25. **「昔の自慢話」と「若い頃への説教」を封印した50代・60代の周りに自然と若い人が集まる理由**: Khi sự từng trải biến thành lòng bao dung biết lắng nghe thay vì áp đặt kinh nghiệm cũ.
26. **孫に会うたびに歓迎される祖父母が守っている「口は出さず、笑顔と少しの応援だけ渡す美学」**: Tôn trọng hoàn toàn cách nuôi dạy con thời Reiwa của vợ chồng con cái.
27. **50代で見栄のための出費（広すぎる家・使わない贈答・義理の飲み会）を手放すと人生が3倍軽くなる**: Thu gọn kích thước sinh hoạt (`ダウンサイジング`) để đổi lấy sự tự do về thời gian và tâm trí.
28. **家族の中でも守るべき「踏み込まない礼儀」…親しき仲ほど境界線が優しさになる理由**: Điện thoại để trên bàn không tự ý nhìn, phòng riêng gõ cửa, quyết định của người lớn không áp đặt.
29. **一人の時間を機嫌よく楽しめる大人だけが、家族にも一番優しくなれる「自立した孤独」の力**: Phân biệt rõ `孤立` (cô lập lệ thuộc) và `孤独` (sự tĩnh tại tự chủ không đổ gánh nặng cảm xúc lên người thân).
30. **人生の後半で最後に残るのは「どれだけ持っていたか」ではなく「食卓で誰と何回笑ったか」**: Đúc kết ấm áp chạm thẳng trái tim khán giả Nhật Bản nhìn lại hành trình gia đình.
