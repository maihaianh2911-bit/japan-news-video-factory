# KÊNH 11 — Du Lịch, Phương Tiện Siêu Kỹ Thuật & Nghịch Lý Thế Giới (`style: "tabi"` v4.0 Minimalist Aviation & Transit Cinema)

> [!IMPORTANT]
> **ĐẠI TU TỐI GIẢN v4.0 (`27/12/2026` — Gỡ Sạch 6 Tầng Rác HUD, Căn Tâm `cx = 540`, Bỏ Hộp Kính Karaoke & Nhịp Rõ `1.15x`)**:
> 1. **Gỡ sạch 6 tầng chữ chồng chéo:** Tắt hoàn toàn tem góc trái, tiêu đề `value` ghim đỉnh suốt 70 giây, nhãn đo phụ ở Cảnh 1 và dải chữ li ti `【現地データ】`; chỉ hiện **Biển Mở Màn 2 Tầng Xanh–Vàng căn tâm `cx = 540`** ở `cover.jpg` và **Cảnh 1 (`0..~4s`)**, từ Cảnh 2 nhường trọn màn hình cho cận cảnh máy bay, Shinkansen, siêu du thuyền & công trình ngầm.
> 2. **Bỏ hộp kính mờ lệch trái `cx = 486` & bỏ quét xám karaoke:** Phụ đề `MPLUS1p-Black` (`56–68px`, viền đen dày `12px`, xóa `。、`) nổi tự do đúng tâm **`cx = 540`** (`x < 910`), tự tô **Vàng Hàng Không `#ffd166`** cho thông số kỹ thuật (`400トン`, `時速270キロ`, `14気圧`) và **Đỏ Tín Hiệu `#ff4d4f`** cho từ cực hạn (`爆発`, `禁止`, `罰金`).
> 3. **Nhịp thuyết minh kỹ thuật rõ ràng + BGM `Presence Mix`:** Hạ tốc độ gấp `1.24x / 0.04s` xuống **`speed: 1.15, line_pause: 0.22, scene_pause: 0.36`**, nhạc nền khám phá rõ nét qua `Presence Mix` (`-30.0 LUFS`).

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok mẫu | Link trực tiếp | Kỷ lục View / Tương tác | Điểm cốt lõi học & đối chiếu |
| --- | --- | --- | --- |
| **`@koku_zatugaku`** | https://www.tiktok.com/@koku_zatugaku | `9,7M` · `9,1M` views (Bí mật kỹ thuật hàng không) | Cận cảnh chi tiết máy bay + con số vật lý cực đoan ngay giây `0.0s` + cú bẻ lái cơ chế tầng 2 ở giữa bài. |
| **`@MKITJP`** | https://www.tiktok.com/@mkitjp | `946K` (`東京湾アクアライン`) · `445K` (`ゼロ星ホテル`) | Công trình kỳ dị, cao tốc biến mất giữa biển, hậu trường sân bay & khách sạn lạ. |
| **`@kuruuzudaisuki`** | https://www.tiktok.com/@kuruuzudaisuki | `1,7M` views (Hậu trường siêu du thuyền) | Hệ thống vận hành ngầm dưới đáy tàu du lịch 6.000 khách. |
| **`@naruhodo_chiri`** | https://www.tiktok.com/@naruhodo_chiri | `7,7M` · `1,4M` views (Luật lạ & vùng cấm thế giới) | Nơi hộ chiếu Nhật bị cấm cửa, thị trấn Bắc Cực cấm chết & luật phạt quốc tế gây sốc. |

---

## 1. Nhận diện Kênh & Chuẩn Âm Thanh – Hình Ảnh (`0đ` 100%)

| Hạng mục | Chuẩn khóa cứng `v3.0` | Lý do & Đối chiếu TikTok/Shorts Nhật |
| --- | --- | --- |
| **Tên kênh chuẩn** | **旅と乗り物の裏知識【世界の謎】** | Bao trọn Hàng không + Shinkansen + Du thuyền + Sân bay/Khách sạn + Luật lạ Thế giới. |
| **Bộ 4 Con dấu (`"kicker"`)** | `旅と乗り物の裏知識` · `ホテルと空港の謎` · `鉄道と新幹線の謎` · `世界の衝撃雑学` | Khóa cứng trong `tools/video_issue.py` & `TABI_SEALS`. |
| **Giọng đọc & Tốc độ** | `VOICEVOX:青山龍星` · `pace.speed: 1.14–1.17` (`line_pause: 0.22`, `scene_pause: 0.36`) · `"voice": 2.4` (`-9.3 dB`) | `100%` `"say"` thuần kana, BGM `Presence Mix` `-30.0 LUFS`, nhịp cắt nhanh `~3.8s/cảnh`. |
| **Khung Safe-Zone `v4.0`** | Trục chính giữa **`cx = 540`** (`x = 175..905 < 920`, `y = 198..1420 < 1480`) | Biển mở màn 2 tầng chỉ hiện Cảnh 1; thân bài chỉ còn phụ đề nổi tự do `MPLUS1p-Black` `cx = 540` không hộp kính mờ. |
| **Tỷ lệ Hình ảnh (`Nhóm B`)** | Frame `0.0s` = Video `.mp4` 4K chuyển động + **`>= 35%` `file:` AI `9:16` mặt cắt kỹ thuật tàu/máy bay** + **`>= 45%` Video `.mp4` thật** (`>= 15` cú cắt) | Cấm mở bài bằng ảnh tĩnh; cấm nhạc piano đám tang `satie-gymnopedie`. |
| **Hashtag chuẩn** | `#雑学 #旅行 #飛行機 #新幹線 #海外` | Cấm `#shorts` và cấm biến tên con dấu `#旅と乗り物の裏知識` / `#現地データ` thành hashtag rác. |

---

## 2. Kiến Trúc 3 Trụ Cột & Tường Lửa Chống Đụng Hàng (`650+` Đề Tài)

- **Trụ 1 (`40%` · Dấu `旅と乗り物の裏知識` / `鉄道と新幹線の謎`)**: Cơ chế vật lý/an toàn sinh tử của Máy bay thương mại, Tàu cao tốc Shinkansen, Siêu du thuyền 6.000 khách (`@koku_zatugaku` `9.7M`, `@kuruuzudaisuki` `1.7M`).
- **Trụ 2 (`35%` · Dấu `ホテルと空港の謎`)**: Cao tốc biến mất giữa biển, Sân bay xây trên đảo nhân tạo chống lún, Khách sạn 0 phòng tường gạch, Bí mật hậu trường khách sạn 5 sao & chống thất lạc hành lý sân bay (`@MKITJP` `946K`).
- **Trụ 3 (`25%` · Dấu `世界の衝撃雑学`)**: Nơi hộ chiếu số 1 thế giới của Nhật cũng bị cấm cửa, thị trấn Bắc Cực cấm chết, luật phạt hàng trăm ngàn Yên ở nước ngoài với thói quen bình thường của người Nhật (`@naruhodo_chiri` `7.7M`).

> [!WARNING]
> **Tường Lửa Chặn Tự Động Trong `tabi_problems`**:
> - **0% Ô tô cá nhân / Bằng lái xe / Xăng điện (`TABI_OKANE_OVERLAP`)** → thuộc độc quyền **Kênh 7 (`okane`)**.
> - **0% Giải đố ranh giới 47 tỉnh thành nội địa Nhật (`TABI_CHIRI_OVERLAP`)** → thuộc độc quyền **Kênh 14 (`chiri`)**.
> - **0% Slide ảnh đẹp suối nước nóng kiểu brochure du lịch (`日本の美しい絶景を` / `ぜひ訪れてみてください`)**.

---

## 3. Năm Luật Kịch Bản Triệu View Khóa Tự Động Trong `tabi_problems` (`v3.0`)

1. **Luật 1 — Hook `0.0s` Nổ Thẳng Con Số / Nghịch Lý Vật Lý (`<= 44` chữ, `"quote": true`)**: Câu 1 bắt buộc chứa con số kỹ thuật hoặc từ khóa nghịch lý (`数字 / なぜ / 消える / 爆発 / 秘密 / 禁止 / ゼロ / 裏側`), cấm rào đón `旅行に行くときに…`. Bài `…選` bắt buộc đếm ngược **`第4位/第3位 → 第1位`**.
2. **Luật 2 — Diệt Tận Gốc Kịch Bản 4 Cảnh Chậm & Khóa `>= 1 Phút`**: Bắt buộc **`>= 6` cảnh, `>= 15` câu `<= 46` chữ**, tổng **`>= 490` chữ & `>= 620` mora `"say"` thuần kana** (`68–76s` @ `1.24x`), mỗi cảnh đều có `value <= 15` chữ 1 dòng không có `｜`, và **`>= 2` cảnh mang thẻ đáy `【現地データ】` (`"evidence"`)**.
3. **Luật 3 — Neo Thông Số Kỹ Thuật/Thực Địa (`>= 2` con số thật + `tabi.circle/tag`)**: Bắt buộc có ít nhất 2 thông số đo đạc (`時速270キロ`, `400トン`, `水深60メートル`, `窒素100%`, `罰金10万円`...) để khớp với thẻ `【現地データ】` và khoanh đỏ `scenes[*].tabi`.
4. **Luật 4 — Cú Bẻ Lái Tầng 2 Ở Giữa Bài (`中盤の驚き`)**: Các câu giữa bài (`lines[4:-2]`) bắt buộc cài cú lật tầng 2 (`実は / さらに / しかも / きっかけは / かつて / もし`) — ví dụ từ lốp máy bay bơm Nitơ → bẻ sang nút chì cầu chì nhiệt tự xì hơi ở `200℃` để cứu cả máy bay khỏi nổ.
5. **Luật 5 — Kết Bài Kiểm Chứng Chuyến Đi Tiếp Theo (Cấm Kết Brochure Du Lịch)**: Chặn cứng `ぜひ訪れてみてください / 素敵な旅を楽しんで`; 2 câu cuối bắt buộc cài điểm chạm kiểm chứng lần tới đi tàu/máy bay/sân bay hoặc câu hỏi thảo luận (`次に乗る時は… / 探してみてください / あなたは気づいていましたか？`).

---

## 4. Ngân Hàng 30 Đề Tài Cover Viral Mới (`0%` Trùng 4 Bài Đã Làm Trong `DA-LAM.md`)

| # | Trụ | Con dấu | Tiêu đề & Góc Hook `0.0s` (Chuẩn `@koku_zatugaku` · `@MKITJP` · `@naruhodo_chiri`) |
| :---: | :---: | :---: | --- |
| 1 | Trụ 1 | `旅と乗り物の裏知識` | 時速270キロで着陸する400トンの飛行機…タイヤが白煙を上げても絶対に爆発しない驚異の仕掛け |
| 2 | Trụ 2 | `ホテルと空港の謎` | 海の上で高速道路が突然消える…東京湾アクアラインの真ん中に浮かぶ「風の塔」と海底トンネルの裏側 |
| 3 | Trụ 1 | `旅と乗り物の裏知識` | 座席表には一切存在しない「天井裏の隠し部屋」…14時間フライトのCAとパイロットが眠るクルーレストの内部 |
| 4 | Trụ 1 | `旅と乗り物の裏知識` | 乗客6000人の豪華客船は海の上で毎日200万リットルの真水をどう作っているのか？船底の知られざる裏施設 |
| 5 | Trụ 2 | `ホテルと空港の謎` | 30年間で11メートル以上も海へ沈んだ関西国際空港…それでも滑走路が一度も水没しない「900本のジャッキ」の秘密 |
| 6 | Trụ 2 | `ホテルと空港の謎` | 空港の無料USBポートにスマホを直接挿してはいけない理由と、航空職員が実践するロストバゲージ防止策3選 |
| 7 | Trụ 1 | `鉄道と新幹線の謎` | 時速320キロで走る東北新幹線が「震度6強」の大地震でも数秒で自動停止する…海底地震計とユレダスの超技術 |
| 8 | Trụ 3 | `世界の衝撃雑学` | 世界最強の日本パスポートでも絶対に上陸できない…インド洋に浮かぶ完全隔離の島「北センチネル島」の掟 |
| 9 | Trụ 3 | `世界の衝撃雑学` | 日本の感覚でやると即罰金10万円以上…海外旅行で日本人がうっかり違反しがちな世界の衝撃ルール4選 |
| 10 | Trụ 2 | `ホテルと空港の謎` | 壁も屋根も一切ないのに1泊5万円で予約殺到…スイスアルプスの山頂にベッドだけ置かれた「ゼロ星ホテル」の正体 |
| 11 | Trụ 1 | `旅と乗り物の裏知識` | なぜ飛行機の座席は世界中ほとんど「青色」で、上空1万メートルの機内食は味が1.3倍濃く作られているのか？ |
| 12 | Trụ 1 | `鉄道と新幹線の謎` | 青函トンネルはなぜ海面下240メートルを53キロも貫けたのか？竜飛海底駅に隠された緊急避難システムの全貌 |
| 13 | Trụ 3 | `世界の衝撃雑学` | 法律で「街の中で死ぬこと」が禁止され、外出時に銃の携帯が義務付けられた北極圏の街ロングイェールビーン |
| 14 | Trụ 2 | `ホテルと空港の謎` | 高級ホテルのベッドの足元に必ず敷いてある「細長い布」の本当の役割と、1人部屋に枕が4つ置かれる理由 |
| 15 | Trụ 1 | `旅と乗り物の裏知識` | 飛行機の翼の先端が「上にピンと折れ曲がっている」本当の理由…年間数億円の燃料を救うウイングレットの科学 |
| 16 | Trụ 2 | `ホテルと空港の謎` | 海水浴客の頭上わずか10メートルをジャンボ機がかすめる…世界一スリリングなセントマーチン島空港の着陸映像 |
| 17 | Trụ 1 | `鉄道と新幹線の謎` | 新幹線の運転席にはなぜ「自動車のようなハンドル」が存在しないのか？ミリ単位で駅に止める職人技とATCの秘密 |
| 18 | Trụ 3 | `世界の衝撃雑学` | 空港も独自の通貨も軍隊も持たないのに国民所得が世界トップクラス…アルプスの小国リヒテンシュタインの謎 |
| 19 | Trụ 1 | `旅と乗り物の裏知識` | 上空1万メートルで飛行機のトイレを流すと排泄物はどこへ消えるのか？時速300キロの真空吸引システム |
| 20 | Trụ 2 | `ホテルと空港の謎` | なぜ空港の手荷物検査でパソコンと液体だけカバンから出させられるのか？X線CT検査機の透過カラーの仕組み |
| 21 | Trụ 1 | `鉄道と新幹線の謎` | 東海道新幹線の平均遅延が「年間わずか数十秒」に収まる理由…東京駅の折り返し清掃「7分間の奇跡」の裏側 |
| 22 | Trụ 3 | `世界の衝撃雑学` | 街のカフェの真ん中に「白い十字架の国境線」が引かれている…1軒の家が2つの国にまたがる町バールレ＝ナッサウ |
| 23 | Trụ 1 | `旅と乗り物の裏知識` | パイロットと副操縦士がフライト中に「絶対に同じメニューの食事を食べない」航空業界の鉄の掟 |
| 24 | Trụ 2 | `ホテルと空港の謎` | 地下70メートル、ビル22階分の階段を10分登らないと地上に出られない日本一深いモグラ駅「土合駅」の秘密 |
| 25 | Trụ 1 | `旅と乗り物の裏知識` | 豪華客船にはなぜ「海面より下の窓なし客室」でも閉所恐怖症にならない仕掛けがあるのか？バーチャルバルコニーの進化 |
| 26 | Trụ 3 | `世界の衝撃雑学` | 1日あたり約1万5千円の滞在税を払わないと入国できない幸福の国ブータンと、日本人がビザなしで入れない国4選 |
| 27 | Trụ 1 | `旅と乗り物の裏知識` | 飛行機に落雷が直撃しても乗客が感電しない理由…年間1機に1回は雷に打たれるジュラルミン機体の放電構造 |
| 28 | Trụ 2 | `ホテルと空港の謎` | スーツケースに「古いバーコードシール」を貼ったまま預けると別の国へ誤配送される…空港仕分けレーンの裏側 |
| 29 | Trụ 1 | `鉄道と新幹線の謎` | なぜ新幹線の線路には「踏切」が日本中にたった1つも存在しないのか？ミニ新幹線との法律上の決定的な違い |
| 30 | Trụ 3 | `世界の衝撃雑学` | 50年間砂漠の真ん中で燃え続ける「地獄の門」…トルクメニスタンの巨大クレーターが消えない科学的な理由 |

---

## 5. Kịch Bản Mẫu Vàng Đã Chốt (`v4.1` — Công Thức `@naruhodo_chiri` `7.7M` × `@koku_zatugaku` `9.7M` Cú Lật Nguyên Nhân Lịch Sử & Kiểm Tra Hành Lý)

> **Nâng cấp `v4.1` (`date >= 2026-12-30` — `494` chữ / `624` mora ≈ `70,3s` ở `1.15x`, khóa Cảnh 1 đúng `1` câu `[QUOTE]` `<= 42` chữ để Biển Xanh–Vàng tắt gọn ở `~4.0s`, căn tâm nhãn `tabi.tag` `cx = 540` không cắt chữ, khóa `"depth": false` trên ảnh tĩnh gắn khoanh đỏ & trần nở mora `<= 535` chữ)**:
> - Khác hẳn các clip liệt kê luật lạ nước ngoài kiểu câu view rẻ tiền (*"Singapore ăn kẹo cao su bị bắt!"* không rõ đầu đuôi), bản `V2` đi đúng cấu trúc triệu view: **chọn 3 món đồ du khách Nhật rất dễ bỏ vào vali (`迷彩柄の帽子` · `チューインガム` · `加熱式・電子タバコ`) → gắn mức phạt quy đổi tiền Yên thật (`30万円` · `10万円以上` · `最大50万円・拘束`) → cài cú lật nguyên nhân kỹ thuật/pháp lý thật (`1992年` kẹo cao su làm liệt cảm biến cửa tàu điện ngầm `MRT`, Thái Lan phạt ngay cả khi tắt nguồn cất trong túi xách) → chốt hành động soi lại vali trước khi kéo khóa**.

- **`masthead`**: `海外空港の手荷物要注意\n日本の常識で罰金になる3選` (`kicker: "世界の衝撃雑学"`)
- **14 câu chuẩn**:
  1. `[QUOTE]` `日本では普通の持ち物なのに、海外の空港で罰金や逮捕になる物が3つあります。`
  2. `第3位は、カリブ海の島国へ行く時の「迷彩柄の服や帽子」です。`
  3. `バルバドスなどでは軍人以外の着用が法律で禁じられ、子どものカバンでも対象になります。`
  4. `なりすまし防止のため空港で即没収され、最大30万円ほどの罰金が科されます。`
  5. `第2位は、シンガポールへの「チューインガムの持ち込み」です。`
  6. `道に捨てるだけでなく、スーツケースに入れて持ち込むこと自体が原則禁止です。`
  7. `実はきっかけは1992年、地下鉄のドアセンサーにガムが貼られ運行が止まった事件でした。`
  8. `違反すると10万円以上の高額な罰金になるケースがあります。`
  9. `そして第1位が、日本人に人気のタイでの「電子タバコと加熱式タバコ」です。`
  10. `「街で吸わなければ大丈夫」と思う人が多いですが、実はカバンにあるだけで違法です。`
  11. `タイでは持ち込み自体が厳禁で、最大50万円ほどの罰金や拘束の対象になります。`
  12. `実際に日本人旅行者が空港や街頭で摘発される被害が相次いでいます。`
  13. `日本の空港売店で買えても、到着した瞬間にその国の法律が適用されます。`
  14. `次の海外旅行でスーツケースを閉じる前に、迷彩柄や電子タバコがないか必ず確認してください。`
