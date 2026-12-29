# KÊNH 1 (`magazine` v4.2) — Hoàng Thất & Toàn Bộ Thủ Tướng – Chính Trị Gia Nhật Bản Từ Thời Có Máy Ảnh Đến Nay (`1860s – 2020s` · `@user9702932172765`)

> **Trạng thái (`30/12/2026` — `magazine` v4.2 Politician Overhaul, Centered `MAG_SAFE_CX = 540` & Instant `0.0s` Face + Identity Badge):**
> 1. **Mở rộng đề tài ra toàn bộ Thủ tướng & Chính trị gia có thật, dễ nhận diện từ buổi bình minh nhiếp ảnh (`幕末・明治 1860s` → `大正・昭和・平成・令和 2020s`)**: Không bó hẹp trong thời Shōwa; bao phủ mọi Thủ tướng, Bộ trưởng, Ngoại trưởng và chính khách lịch sử có ảnh chụp thật sắc nét (từ Itō Hirobumi, Ōkuma Shigenobu, Takahashi Korekiyo, Yoshida Shigeru, Tanaka Kakuei, Nakasone Yasuhiro đến Koizumi Junichirō, Asō Tarō, Abe Shinzō...), song hành cùng mạch Hoàng thất bất hủ (`0%` Chiến Quốc trước thời có máy ảnh, `0%` AI).
> 2. **Luật Sắt Mở Màn `0.0s` — Cận Mặt Nhận Ra Ngay + Thẻ Định Danh Đỏ `era` + Quote Nét `100%` Từ Frame 0**:
>    - `Scene 1, picture 1` (`0.0s` / `cover.jpg`) **BẮT BUỘC** là ảnh chân dung cận mặt/bán thân rõ mặt nhân vật trung tâm (`focus_y = 0.18..0.28`, né dấu đỏ góc trên–trái `x = 48..264, y = 190..248`); **cấm tuyệt đối** mở `0.0s` bằng ảnh tòa nhà/phong cảnh/đám đông vô danh (`国会議事堂`, `財務省`, `大蔵省`, `空港`, `銀行取付`...).
>    - `Scene 1` bắt buộc khai báo `"era"` `>= 4` ký tự nêu rõ chức danh + tên nhân vật (VD: `"第87代首相・小泉純一郎（2005年8月）"`) hiển thị chính tâm `MAG_SAFE_CX = 540` ngay từ `0.0s`.
>    - Toàn bộ `era`, `headline` và `quote` đều căn chính tâm `MAG_SAFE_CX = 540` (`x = 168..912 < 920`), ngắt dòng chống xé từ tiếng Nhật qua `jp_wrap.split_balanced_rows`, và bật nét `100%` độ tương phản ngay từ Frame 0 (`0px` nảy dọc).
> 3. **Nhịp đọc uy nghiêm có khoảng lặng (`威厳と間`) cho `VOICEVOX:青山龍星`**: Khóa nhịp ở **`pace.speed: 1.16` (`1.12–1.20`), `line_pause: 0.20` (`0.16–0.34`), `scene_pause: 0.34` (`0.26–0.48`)**; nhạc sáo trúc `owner-flute-1-long.mp3` chạy qua `Presence Mix` nghe rõ sâu lắng từ giây `0.0s`.

---

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok Nhật đối chiếu | Link kênh / Tìm kiếm | Kỷ lục View / Save tiêu biểu | Bài học cốt lõi áp dụng vào Kênh 1 (`magazine` v4.0) |
| --- | --- | --- | --- |
| **`@wakewakame_na_nichijou`** *(近代史・昭和の秘話)* | https://www.tiktok.com/@wakewakame_na_nichijou | `1.7M – 1.9M` views (`392.8K` 栗林忠道 · `236.2K` 堀栄三) | Không kể diễn biến trận đánh khô khan; xoáy thẳng vào quyết định lương tri, bức thư đời thường hoặc màn đấu trí trong phòng kín kèm ảnh cận mặt thật. |
| **`@__ninnin`** *(皇室・時を超えた恩返し)* | https://www.tiktok.com/@__ninnin | `75.5K – 314.8K` tim · `25.1K` saves (エルトゥールル号 · 吉田茂) | Câu chuyện ân nghĩa xuyên thế kỷ & ngoại giao Hoàng thất chạm lòng tự hào khán giả Nhật `45–75+`, kéo tỷ lệ Lưu và Bình luận cực cao. |
| **`@iginkoe`** *(昭和政治家・伝説のスピーチ)* | https://www.tiktok.com/@iginkoe | `300+` tập `376K – 846.8K` views (`803.9K` 田中角栄 大蔵省訓示) | Mở `0.0s` bằng câu thoại chấn động `「…」`, cắt đúng 1 màn đối đầu / bài phát biểu 3 phút thay vì tóm tắt tiểu sử 10 năm, giọng đọc đĩnh đạc có khoảng nghỉ. |
| **`@rekishika_kiyomin`** *(歴史家きよみん｜近代日本史)* | https://www.tiktok.com/@rekishika_kiyomin | `201K+` views | Ngắt vế phụ đề ngắn rõ, nhấn màu đỏ vào niên đại, con số và từ khóa quyết định để người lớn tuổi đọc lướt 1 lần hiểu ngay. |

---

## 1. Kiến Trúc 5 Mỏ Đề Tài Dài Hạn (`850+` Video · `100%` Bất Hủ · `0%` Giẫm Chân 13 Kênh Còn Lại)

Kênh 1 bao trọn trục **Hoàng thất, Thủ tướng – Chính trị gia Nhật Bản từ thời có máy ảnh đến nay (`幕末・明治 1860s – 平成・令和 2020s`), Ngoại giao, Thế chiến 2 & GHQ** — không đụng Kênh 8 (`Edo – Chiến Quốc` chưa có ảnh chụp thật) và không đụng Kênh 6 (`đồ vật/phố xá đời sống gia đình hoài niệm Shōwa`).

### 1.1. Bộ 8 Con Dấu Đỏ Góc Trên Trái (`kicker` — Gắn Đúng Bản Chất Từng Mỏ, Không Bao Giờ Lệch Nhãn)
- **Khi nhân vật trung tâm là Thiên hoàng / Hoàng hậu / Hoàng thất:** dùng **`皇室の物語`** · **`皇室秘話`** · **`令和の皇室`** · **`皇室の話題`**.
- **Khi nhân vật trung tâm là Thủ tướng / Bộ trưởng / Chính trị gia Nhật Bản mọi thời đại có ảnh chụp thật (`1860s – 2020s`, đặc biệt Heisei – Reiwa hoặc quyết định chính trường nghẹt thở):** dùng **`政治家の決断`** (*Quyết định của chính trị gia*) · **`日本政治秘話`** (*Bí sử chính trường Nhật*).
- **Khi nhân vật trung tâm là Chính khách / Tướng lĩnh / Đấu trí GHQ gắn đặc trưng niên đại Shōwa:** dùng **`昭和の秘話`** (*Bí sử thời Shōwa*).
- **Khi câu chuyện thuộc Ngoại giao & Ân nghĩa Quốc tế thời Bakumatsu – Minh Trị – Đại Chính – Đầu Shōwa:** dùng **`近代史秘話`** (*Bí sử cận đại*).

### 1.2. Tỷ Lệ Xoay Vòng 5 Mỏ Đề Tài (`850+` Chủ Đề Bất Hủ)
1. **Mỏ 1 (`25%` · `~150` bài — Giữ chặt fan Hoàng gia gốc): Thiên hoàng Minh Trị – Đại Chính – Chiêu Hòa – Thượng hoàng & Bí mật Hoàng cung**
   - Các quyết định sinh tử trong phòng kín của Thiên hoàng Shōwa; các Hoàng thân (`高松宮`, `三笠宮`) đối đầu Quân bộ; tình cảm & nhân cách Hoàng hậu Teimei / Kōjun / Shōken; giải mã `3選` bí mật Hoàng cư có sẵn ảnh tư liệu thật.
2. **Mỏ 2 (`25%` · `~150` bài — Cầu nối đã kiểm chứng `91.9K` views): Đấu trí Thời Chiếm Đóng GHQ & Giành Lại Chủ Quyền Nhật Bản (`1945–1972`)**
   - MacArthur & Hoàng cung; Thủ tướng Yoshida Shigeru & Shirasu Jirō đấu trí GHQ; đêm soạn Hiến pháp; Thẩm phán Ấn Độ Radhabinod Pal tại Phiên tòa Tokyo; diễn văn Phật giáo của Ngoại trưởng Jayawardene tại Hòa ước San Francisco 1951 chặn kế hoạch chia cắt Nhật Bản làm 4 mảnh; mật sứ Wakaizumi Kei đàm phán mật lấy lại Okinawa...
3. **Mỏ 3 (`20%` · `~200` bài — Cực hút view nam & nữ `45–75+`): Những Quyết Định Sinh Tử Cứu Hàng Vạn Người Thời Chiến (`教科書が教えない秘話`)**
   - Không kể diễn biến trận đánh khô khan và tuyệt đối không ca ngợi chiến tranh cực đoan; chỉ xoáy vào **lương tri, trí tuệ và quyết định trái lệnh cấp trên để cứu sinh mạng dân thường / cấp dưới / tù binh** (Trung tướng Higuchi Kiichirō cứu người Do Thái & giữ Hokkaido ngày 18/8/1945; Trung tướng Nemoto Hiroshi cứu 4 vạn dân Nhật; Hạm trưởng Kudō Shunsaku vớt 422 thủy thủ Anh; Lãnh sự Sugihara Chiune viết 2.139 visa sinh mạng; Tướng Kuribayashi Tadamichi ở Iwo Jima; Thiếu tá tình báo Hori Eizō...).
4. **Mỏ 4 (`15%` · `~120` bài — Kéo Save & Bình luận tự hào dân tộc, benchmark `314.8K` tim): Ngoại giao & Món Nợ Ân Tình Xuyên Thế Kỷ (`時を超えた恩返し`)**
   - Chiến hạm Thổ Nhĩ Kỳ *Ertuğrul* 1890 → máy bay giải cứu Tehran 1985; Nhật cứu 765 trẻ mồ côi Ba Lan ở Siberia 1920; kỹ sư Hatta Yoichi xây đập Ô Sơn Đầu tại Đài Loan; trại tù binh Bandō biểu diễn Giao hưởng số 9 Beethoven; Ngoại trưởng Komura Jutarō chịu dân ném đá ở Portsmouth 1905 để cứu Nhật khỏi vỡ nợ...
5. **Mỏ 5 (`15%` · `~250` bài — Benchmark `@iginkoe` `300+` tập `376K–846.8K` views): Hậu trường Quyền lực, Đấu trí & Thu Phục Lòng Người của các Thủ tướng – Chính khách Shōwa**
   - Tanaka Kakuei, Takahashi Korekiyo (in tiền 1 mặt dập tắt khủng hoảng ngân hàng 1927), Ishibashi Tanzan (cãi tay đôi với GHQ rồi tự rút lui sau 65 ngày vì bệnh), Ikeda Hayato (`所得倍増計画`), Satō Eisaku, Shidehara Kijūrō... (**Cấm** kể tiểu sử Wikipedia dàn trải 10 năm; mỗi bài chỉ cắt **1 màn đối đầu / 1 bài phát biểu 3 phút / 1 quyết định nghẹt thở**, mở `0.0s` bằng câu thoại `「…」`).

### 1.3. Năm (5) Ranh Giới An Toàn Tuyệt Đối (Khóa Tự Động Trong `k1_safety_problems`)
1. **`0%` Chiến Quốc (`戦国`) / Cổ sử** (`織田信長`, `豊臣秀吉`, `徳川家康`, `本能寺の変`... thuộc Kênh 8 `edo`).
2. **`0%` Tranh vẽ AI (`file:` storyboard AI)** — `100%` ảnh chụp lịch sử, kiến trúc, văn kiện & phim tư liệu thật.
3. **`0%` Tin thời sự / Chuyến thăm ngắn hạn** (như Tổng thống Trump...) và **`0%` doanh nhân/mẹo vặt lẻ không gắn vận mệnh lịch sử – chính trường** — chỉ làm đề tài **Bất hủ (`Evergreen`)** đăng ngày nào trong năm cũng lên view.
4. **Bộ lọc 11 từ khóa đỏ chống gậy chuẩn NHK:** Cấm `暗殺`, `銃撃`, `虐殺`, `殺戮`, `死体`, `血まみれ`, `焼けただれた`, `処刑`, `自決`, `自殺`, `洗脳` (thay bằng từ ngữ sử liệu điềm tĩnh `命を落とした`, `凶弾に倒れた`, `犠牲になった人々`, `最期を選んだ`).
5. **Cấm câu kết sáo ngữ AI & Bắt buộc có câu hỏi thảo luận (`？`) cuối đoạn chữ `captions/<slug>.txt`** cho tệp khán giả Nhật `45–75+`.

---

## 2. Quy Chuẩn 4 Trụ Triệu View (`Cinema v4.0/v4.1`): Kịch Bản 3 Khuôn · Hình Tư Liệu Có Hồn · Voice Uy Nghiêm `1.16x` · Edit Tuần San Chính Tâm `cx = 540`

### 2.1. Sáu (6) Luật Viết Kịch Bản Chuẩn `Cinema v4.0/v4.1` (`64–72 Giây` · `455–510 Chữ` · `14–16 Câu Ngắn`)
1. **Độ dài chuẩn kiếm tiền `>= 1 phút` ở tốc độ uy nghiêm `1.16x` (Vùng ngọt `455–510 Chữ` / `560–625 Mora`, biên cứng `445–545` chữ / `560–675` mora):**
   - Ở nhịp đọc `Cinema v4.0` (`speed: 1.16`, `line_pause: 0.20`, `scene_pause: 0.34`), bài `460–510` chữ (`570–625` mora) cho thời lượng vàng **`64–72 giây`**. Không viết dưới `445` chữ (hụt `< 60s` mất Creator Rewards) và không viết bôi trên `545` chữ / `675` mora (tránh lê thê `> 76s` làm tụt tỷ lệ xem hết).
2. **Luật #1 — Chọn đúng 1 trong 3 Khuôn theo đề tài & Tách riêng dòng thoại `「…」`:**
   - *Khuôn 1 (Đấu trí / Phát biểu phòng kín)* · *Khuôn 2 (Quyết định sinh tử / Ân nghĩa xuyên thế kỷ)* · *Khuôn 3 (Giải mã Bí mật & Định chế Hoàng cung — không ép bịa thoại cãi nhau, dùng kính ngữ NHK trong `常体` và bọc `「…」/『…』` cho thuật ngữ định chế)*.
   - Luôn tách câu dẫn của người kể với câu thoại nguyên văn `「…」` thành 2 phần tử `lines` riêng biệt. Toàn bài có **`>= 2` dòng bật `"quote": true`** (Câu 1 ở `0.0s` + `>= 1` câu cao trào hoặc mệnh đề sự thật đinh giữa bài).
3. **Luật #2 — Hai Khóa Tương Thích Khung `"magazine"` (`0.0s` Tự Neo Chủ Thể & Cấm `headline` Spoil Lời Thoại):**
   - **Khóa Mở Màn `0.0s`**: Khi Câu 1 bật `"quote": true` (`<= 45` chữ), code renderer sẽ **tạm ẩn `headline` của Cảnh 1** suốt thời gian đọc Câu 1. Do đó **bản thân Câu 1 phải tự chứa ít nhất 1 mỏ neo cụ thể** (tên nhân vật, chức danh/định chế, địa danh hoặc con số quy mô từ `title`) — tuyệt đối cấm viết câu thoại cụt lủn vô danh kiểu `「ああ、その辺の床に置いておけ」`.
   - **Khóa Chống `headline` Lặp Thoại**: Trong mọi cảnh, dòng `headline` chỉ tóm tắt **tình thế/bối cảnh căng thẳng**, **cấm chép lại nguyên văn cụm thoại `「…」` (`>= 6` chữ) sắp đọc trong `lines` của cảnh đó** (tránh làm lộ câu chốt trước 4 giây và lặp chữ đúp trên màn hình).
4. **Luật #3 — Nhất Quán `100%` Văn Thể Lời Dẫn (`文体統一`) & Nhịp Chát Ngắn–Dài (`<= 52` chữ/câu):**
   - Ưu tiên thống nhất **`常体` phóng sự NHK (`〜た / 〜である / 〜のだ / 体言止め`)** xuyên suốt toàn bộ lời người dẫn (cấm trộn câu dẫn `常体` với câu dẫn `です・ます` trong cùng 1 kịch bản; lời nhân vật trong ngoặc `「…」` giữ nguyên văn phong nhân vật). Giữa bài cài `>= 2–3` câu phanh ngắn `10–30` chữ, độ dài trung bình `<= 38.5` chữ/câu.
5. **Luật #4 & #5 — Chi Tiết Vật Lý Nhìn Thấy Được + "Cắt Gọn Ở Đỉnh (`ピーク切り`)" + Khóa `"say"` Chuẩn NHK:**
   - Mỗi cảnh có ít nhất 1 vật thể/con số cụ thể khớp 1:1 với hình ảnh; vừa tung câu chốt cuối cùng là **dừng ngay trong `1–2` câu (`< 3.5 giây`)** — cấm bôi vĩ thanh bảo tàng/tượng đài/đám tang.
   - `100%` dòng có `"say"` thuần kana chuẩn biến âm số đếm, tháng (`4月→しがつ`, `7月→しちがつ`, `9月→くがつ`) và từ điển Hoàng thất NHK (`良宮→ながみや`, `香淳皇后→こうじゅんこうごう`, `貞明皇后→ていめいこうごう`, `昭憲皇太后→しょうけんこうたいごう`, `御前会議→ごぜんかいぎ`, `内廷費→ないていひ`, `皇統譜→こうとうふ`, `占守島→しゅむしゅとう`, `重光葵→しげみつまもる`...).

### 2.2. Cách Chọn Hình Ảnh (`18–24` Cú Cắt Tư Liệu Thật · `65–85%` Con Người Có Hồn + `15–35%` Vật Chứng Phẳng)
1. **Nhịp cắt dày `18–24` shots/video `~68s` (`~2.8–3.6s/ảnh`, sàn khóa cứng `>= 15` ảnh trong `k1_safety_problems`) & Khóa Sắt Ảnh Hook `0.0s` Bắt Buộc Có Người:**
   - **Ảnh mở đầu `0.0s` (`Scene 1, picture 1` = `cover.jpg`) BẮT BUỘC `100%` phải có con người thật** (chân dung cận mặt nhân vật trung tâm hoặc đám đông người dân tại hiện trường lịch sử — tuyệt đối cấm đặt tờ tiền, văn kiện, đồ vật phẳng `"fit": "contain"` / `"depth": false` không bóng người ở `Scene 1, picture 1`).
   - Không treo 1 ảnh tĩnh quá `4.5s`, cấm lặp lại cùng 1 ảnh/clip 2 lần. Cảnh 1 (`Hook 0.0s`) dài `> 34` chữ bắt buộc gắn `>= 2` ảnh để cắt hình sắc gọn ở mốc `5.0s`.
2. **`65–85%` Con Người Có Hồn + `15–35%` Đặc Tả Vật Chứng/Văn Kiện Thật (`0%` Tòa Nhà Hiện Đại Rỗng):**
   - Ưu tiên trung cảnh cận (`MCU`) rõ ánh mắt, phát biểu, bắt tay, bàn họp đối diện; đan xen văn kiện, sắc lệnh, hộ chiếu, tiền cổ thật khai báo **`"fit": "contain", "depth": false`** (chỉ đi với `move` thuộc `"push-in"`, `"pull-back"`, `"hold"`). **Cấm tuyệt đối ảnh mặt tiền trụ sở hiện đại rỗng hoặc sai niên đại** (`財務省`, `国会議事堂 1936` cho sự kiện trước 1936).
3. **Tọa độ `"focus"` chuẩn cửa sổ `1080×1000` + Soi mắt `100%` trên `sheet.jpg`:**
   - Đặt chân dung nhân vật tại **`"focus": [0.50..0.56, 0.18..0.26]`** (né dấu đỏ `kicker` góc trên–trái `x = 48..264, y = 190..248`; riêng ảnh đội vương miện `ティアラ` hạ `focus_y = 0.14..0.18`).

### 2.3. Phần Voice (`Dignified Cadence 1.16x` + `Presence Mix`) & Edit Tuần San Chính Tâm `cx = 540`
1. **Voice `VOICEVOX:青山龍星` uy nghiêm có khoảng lặng (`威厳と間`) + BGM `Presence Mix`:**
   - `"voice": 2.4` (`-9.3 dB`), **`"pace": { "speed": 1.16, "line_pause": 0.20, "scene_pause": 0.34 }`** (khung cho phép `speed: 1.12–1.20`, `line_pause: 0.16–0.34`, `scene_pause: 0.26–0.48`).
   - Nhạc nền sáo trúc `stories/media/music/owner-flute-1-long.mp3` ở `"volume": 0.58–0.68` qua `Presence Broadcast Audio Mixer` (`-30.6 LUFS` + sidechain `1.80:1`, nghe rõ sâu lắng từ `0.0s`).
2. **Edit Khung Tuần San `"style": "magazine"` `v4.0` Chính Tâm `MAG_SAFE_CX = 540` + Nhấn Đỏ `#c8102e`:**
   - Giữ trọn nhận diện thương hiệu nền trắng ngà `#fbfaf7` + thanh kẻ đỏ `#c8102e` (`y = 1000..1009`) + dấu đỏ `kicker` tại `(48, 190..248)` dưới thanh tìm kiếm TikTok + kẻ chân trang cân đối `x = 172..908` tại `y = 1464`.
   - **Tự động tô ĐỎ TUẦN SAN (`#c8102e`) ngay trong câu Đen `#111111` (`_magazine_highlight_spans` trong `news/render.py`):** Cả câu Hook/cao trào `quote` lớn (`44–80px` tại `cx = 540, cy = 1264`) lẫn phụ đề dưới đáy đều bật nét 100% từ frame 0 (bỏ quét xám Karaoke & bỏ dấu `。` thừa) và tự động tô Đỏ `#c8102e` cho **Niên đại (`昭和37年`), Con số & Đơn vị (`95年前`, `215名`, `3分`), Cụm ngoặc ngắn `「…」`, Từ khóa đinh (`全ての責任`, `世界唯一`...) và danh sách `"keywords"` của kịch bản**!
   - **Phụ đề `58px` chính tâm `cx = 540, cy = 1356` (`MAG_CAPTION_SIZE = 58`, rộng `<= 708–724px`):** Nằm gọn `100%` trong Safe-Zone (`x = 176..904 < 920`, `y <= 1464 < 1480`).

---

## 3. Kho Nguồn Ảnh & Phim Tư Liệu Thật Dồi Dào (`0đ`, Public Domain / CC0 / CC-BY)

1. **`jps:<từ khóa>` (Japan Search API trong `news/find.py`):** Trực tiếp lấy kho chân dung **Thư viện Quốc hội Nhật (`国立国会図書館「近代日本人の肖像」` — 100% Public Domain)** và **Lưu trữ Quốc gia Nhật (`国立公文書館デジタルアーカイブ` — CC0)**.
2. **`wiki:<tên nhân vật/sự kiện>` (Wikimedia Commons):** Hàng vạn ảnh chụp Minh Trị – Đại Chính – Thế chiến 2 – GHQ (`US NARA / Army Signal Corps` 100% Public Domain), chính khách Shōwa, tàu chiến, Hoàng cư và ảnh ngoại giao `kantei.go.jp / mofa.go.jp` (`CC-BY 4.0`).
3. **`video:<từ khóa>` / `video:ia:<từ khóa>`:** Phim thời sự Public Domain từ Wikimedia Commons & Internet Archive / Universal Newsreel (`1930s–1960s`).
4. **`file:stories/media/library/<file>`:** Kho tư liệu Hoàng thất & lịch sử đã tuyển sẵn trong repo. *(Lưu ý: Không cạo tự động `kunaicho.go.jp`; luôn mở kiểm tra mắt `sheet_k.jpg` trước khi render).*

---

## 4. Ngân Hàng 30 Đề Tài Mở Màn Đã Kiểm Chứng Trên TikTok Nhật (`6` Bài Đinh × `5` Mỏ = `30` Bài · `0%` Trùng 88 Video Cũ Trong `DA-LAM.md`)

> **Cách lên lịch tối ưu:** Xoay vòng đều **Mỏ 1 → Mỏ 2 → Mỏ 3 → Mỏ 4 → Mỏ 5** để kênh vừa giữ chặt `12.5K` fan Hoàng gia gốc, vừa mở rộng tệp khán giả mê Chính trị – Lịch sử Shōwa trên toàn nước Nhật!

### MỎ 1 (`25%`) — Thiên Hoàng Minh Trị · Đại Chính · Chiêu Hòa · Thượng Hoàng & Bí Mật Hoàng Cung

1. **[`皇室の物語` — TikTok đối thủ `838.9K` views]** `47歳の若さで崩御された大正天皇の知られざる素顔…「病弱」という誤解の裏にあった優しさと、歴史上初めて側室を拒んだ愛`
   - *Hook 0.0s:* `「皇后一人でよい」——昭和天皇より前に、実は歴史上初めて側室を置かなかった天皇陛下がおられました。`
   - *Tư liệu:* `jps:大正天皇`, `jps:貞明皇后`, `wiki:大正天皇`, `wiki:貞明皇后`.
2. **[`皇室の話題` — TikTok đối thủ `897.8K` & `572.5K` views · `4,286` lưu]** `「日本人なら知らないと恥ずかしい」世界中で日本の天皇陛下だけが唯一の『エンペラー』と呼ばれる3つの理由`
   - *Hook 0.0s:* `いま地球上で、キング（王）ではなく『エンペラー』と呼ばれる人物は、日本の天皇陛下ただお一人です。`
   - *Tư liệu:* `wiki:徳仁`, `wiki:信任状捧呈式`, `wiki:儀装馬車`, `wiki:皇居正門石橋`.
3. **[`皇室秘話` — TikTok đối thủ `527K` views]** `「宮中の朝は想像以上に質素だった」あまり知られていない明治天皇の『1日ルーティン』と、若い侍従を救った夕食の秘密`
   - *Hook 0.0s:* `「オヒール！」という掛け声から始まる、明治天皇の驚くほど質素で多忙な1日をご存じでしょうか。` *(tiếng hô thức dậy, làm việc trong quân phục đến đêm, bữa tối 20 đĩa nhỏ chỉ gắp 1 đũa để ban phần `お滑り` cho cận thần trẻ).*
   - *Tư liệu:* `jps:明治天皇`, `jps:伊藤博文`, `wiki:明治宮殿`, `wiki:明治天皇`.
4. **[`皇室の話題` — TikTok đối thủ `490.5K` views & `28.5K` tim]** `実は約30年間も据え置かれたまま…意外と知らない皇室の『内廷費』の本当の使い道と、宮中で貫かれる質素なご日常`
   - *Hook 0.0s:* `皇室のご予算である『内廷費』が、実は約30年間も増額されていない理由をご存じでしょうか。`
   - *Tư liệu:* `wiki:皇居`, `wiki:徳仁`, `wiki:皇后雅子`, `wiki:二重橋`.
5. **[`皇室秘話` — TikTok đối thủ `1.9M` views]** `1000年以上も皇室だけで受け継がれてきた…一般人がほとんど知らない「宮中の伝統儀式とご日常」驚きの3選`
   - *Hook 0.0s:* `平安時代から1000年以上、皇室の奥で静かに受け継がれている「驚きの伝統」が3つあります。` *(`① 着袴の儀・碁盤の儀`, `② 天皇陛下自らの稲作`, `③ 皇后さまが継ぐ紅葉山御養蚕所の小石丸`).*
   - *Tư liệu:* `wiki:紅葉山御養蚕所`, `wiki:新嘗祭`, `wiki:黒田清子`, `wiki:皇居`.
6. **[`皇室の物語`]** `「国民に石炭がないのに、私だけ暖まるわけにはいかない」真冬の皇居でストーブを消させた昭和天皇と『入江相政日記』の記録`
   - *Hook 0.0s:* `「国民に石炭がないのに、私だけ暖まるわけにはいかない」——凍える冬の皇居で、昭和天皇はストーブを消させました。`
   - *Tư liệu:* `jps:昭和天皇`, `wiki:Hirohito`, `wiki:皇居`, `wiki:戦後混乱期`.

---

### MỎ 2 (`25%`) — Đấu Trí Thời Chiếm Đóng GHQ & Khôi Phục Độc Lập (`1945–1972`)

7. **[`近代史秘話` — Siêu phẩm ngoại giao cứu nước]** `「憎悪は憎悪によって止まず、愛によって止む」日本分割の危機をたった15分の演説で救ったスリランカ代表ジャヤワルダナの決断`
   - *Hook 0.0s:* `「憎悪は憎悪によって止まず、ただ愛によってのみ止む」——1951年、日本の分割を止めた15分間の演説がありました。` *(Hội nghị San Francisco 1951: khi Liên Xô & một số nước đòi chia cắt và siết bồi thường Nhật Bản, đại diện Sri Lanka J.R. Jayawardene trích lời Đức Phật từ bỏ toàn bộ bồi thường và đòi trả tự do trọn vẹn cho Nhật Bản khiến cả hội trường vỗ tay chấn động).*
   - *Tư liệu:* `wiki:ジュニウス・リチャード・ジャヤワルダナ`, `wiki:サンフランシスコ平和条約`, `jps:吉田茂`, `wiki:San Francisco Opera House`.
8. **[`昭和の秘話` — Benchmark `@__ninnin` `1,339` lưu]** `「マッカーサーが最も恐れた交渉相手」再軍備を迫るアメリカを逆手に取った吉田茂の“一世一代の駆け引き”` *(khác hẳn góc tiểu sử `#377` — bài này cắt riêng đúng 1 bàn đàm phán 1950 với Dulles & MacArthur!)*
   - *Hook 0.0s:* `「今すぐ軍隊を作れと言うなら、日本の経済は崩壊します」——マッカーサーが最も手強いと恐れた交渉がありました。`
   - *Tư liệu:* `jps:吉田茂`, `wiki:ジョン・フォスター・ダレス`, `wiki:ダグラス・マッカーサー`, `wiki:第一生命館`.
9. **[`昭和の秘話`]** `東京裁判でただ一人「全員無罪」を書き上げたインドのパール判事…1235ページの意見書に込められた法と正義の信念`
   - *Hook 0.0s:* `「戦勝国が敗戦国を事後法で裁くことは許されない」——東京裁判でただ一人、1235ページの反対意見書を書いた判事がいました。` *(Tập trung 100% vào nguyên tắc pháp quyền quốc tế *nullum crimen sine lege* của Thẩm phán Ấn Độ Radhabinod Pal và bức tượng tri ân tại Nhật).*
   - *Tư liệu:* `wiki:ラダ・ビノード・パール`, `wiki:極東国際軍事裁判`, `wiki:市ヶ谷記念館`.
10. **[`昭和の秘話`]** `「この交渉が漏れたら全てが終わる」沖縄返還の舞台裏で、佐藤栄作首相の極秘密使となった学者・若泉敬の孤独な戦い`
    - *Hook 0.0s:* `「総理、この密約の責任は私が墓場まで持っていきます」——沖縄返還の裏に、歴史から姿を消した密使がいました。` *(Học giả Wakaizumi Kei bí mật bay sang Washington đàm phán riêng trong phòng kín với Henry Kissinger giúp Nhật lấy lại Okinawa năm 1972).*
    - *Tư liệu:* `jps:佐藤栄作`, `wiki:ヘンリー・キッシンジャー`, `wiki:沖縄返還`, `wiki:リチャード・ニクソン`.
11. **[`皇室の物語`]** `「戦犯国の皇太子に席はない」終戦8年後のロンドンで冷たい視線を浴びた19歳の上皇さまと、英国を変えたチャーチルの決断`
    - *Hook 0.0s:* `「日本の皇太子に座る席はない」——終戦からわずか8年後、19歳の上皇さまは敵意の残るロンドンへ降り立ちました。`
    - *Tư liệu:* `wiki:Coronation of Elizabeth II`, `wiki:Winston Churchill`, `wiki:Elizabeth II`, `jps:明仁`.
12. **[`昭和の秘話`]** `「敗れたとはいえ、日本の誇りを失うな」片足の義足で戦艦ミズーリの甲板に立ち、マッカーサーを動かした重光葵の覚悟`
    - *Hook 0.0s:* `「どれほど不名誉な役目でも、私が引き受ける」——重い義足を引きずり、戦艦ミズーリの甲板に立った外交官がいました。` *(Ngoại trưởng Shigemitsu Mamoru mang chân giả nặng 10kg leo thang dây lên chiến hạm *Missouri* ngày 2/9/1945 và ngay hôm sau thuyết phục trực tiếp MacArthur hủy lệnh cai trị quân sự trực tiếp bằng tiếng Anh ở Nhật!).*
    - *Tư liệu:* `jps:重光葵`, `wiki:日本の降伏文書`, `wiki:ミズーリ (戦艦)`, `wiki:ダグラス・マッカーサー`.

---

### MỎ 3 (`20%`) — Những Quyết Định Sinh Tử Cứu Hàng Vạn Người Thời Chiến (`教科書が教えない秘話`)

13. **[`昭和の秘話` — Cực nổi trên TikTok sử Nhật]** `「ソ連軍を北海道に一歩も入れるな！」終戦3日後の占守島で、日本の分断を食い止めた樋口季一郎中将の決断`
    - *Hook 0.0s:* `「断固として反撃せよ。北海道を絶対に渡してはならん！」——終戦から3日後、日本分断を止めた決断がありました。` *(Từng cứu 20.000 người Do Thái năm 1938 ở Mãn Châu, đến ngày 18/8/1945 khi quân Liên Xô bất ngờ đổ bộ đảo Shumushu hòng chiếm nửa bắc Hokkaido, Trung tướng Higuchi Kiichirō quyết đoán ra lệnh tự vệ chặn đứng kế hoạch chia đôi nước Nhật — và sau chiến tranh chính cộng đồng Do Thái thế giới đã vận động cứu ông khỏi lệnh dẫn độ!).*
    - *Tư liệu:* `wiki:樋口季一郎`, `wiki:占守島の戦い`, `wiki:北海道`, `wiki:札幌市`.
14. **[`昭和の秘話`]** `「敵兵であっても、海に落ちた人間は見捨てない」機雷の海で機関を止め、イギリス兵422名を救出した駆逐艦『雷』工藤俊作艦長の騎士道`
    - *Hook 0.0s:* `「諸君は勇敢に戦った。これより日本海軍の名誉ある賓客である」——敵兵422名を救った日本の艦長がいました。` *(Tháng 3/1942 trên biển Java: Hạm trưởng Kudō Shunsaku mạo hiểm dừng tàu giữa vùng tàu ngầm địch suốt nhiều giờ để vớt toàn bộ 422 thủy thủ tàu Anh *Encounter*, chào bằng tiếng Anh trên boong tàu — suốt đời ông không kể một lời cho tới khi cựu sĩ quan Anh sang Nhật tìm ân nhân!).*
    - *Tư liệu:* `wiki:工藤俊作 (海軍軍人)`, `wiki:雷 (吹雪型駆逐艦)`, `wiki:エンカウンター (駆逐艦)`.
15. **[`昭和の秘話`]** `「命令違反の罪はすべて私がかぶる」終戦直後の内蒙古で、4万人の日本人を無蓋列車に乗せて脱出させた根本博中将`
    - *Hook 0.0s:* `「武装解除に応じれば、民間人4万人が犠牲になる。全責任は私がとる！」——終戦の翌日に下された決断でした。`
    - *Tư liệu:* `wiki:根本博`, `wiki:張家口市`, `wiki:引き揚げ`.
16. **[`近代史秘話`]** `「汽車が動き出しても書き続けた」6000人の命を救った外交官・杉原千畝と、外務省を去った後に届いた40年越しの名誉回復`
    - *Hook 0.0s:* `「頼りにしてくる人々を見捨てるわけにはいかない」——本省の反対を押し切り、腕が動かなくなるまでビザを書き続けた男がいました。`
    - *Tư liệu:* `wiki:杉原千畝`, `wiki:カウナス`, `wiki:命のビザ`.
17. **[`昭和の秘話` — TikTok đối thủ `@wakewakame_na_nichijou` `236.2K` views]** `米軍の作戦をすべて言い当てた「マッカーサーの参謀」堀栄三…上層部に無視され続けた天才情報将校の警告`
    - *Hook 0.0s:* `「米軍の次の狙いはここです」——敵の攻撃時刻まで正確に言い当てながら、軍上層部に握り潰された情報将校がいました。`
    - *Tư liệu:* `wiki:堀栄三`, `wiki:レイテ島の戦い`, `wiki:大本営`.
18. **[`昭和の秘話` — TikTok đối thủ `@wakewakame_na_nichijou` `392.8K` views]** `「台所の隙間風が冷たいだろうから直しておきなさい」硫黄島の地下壕から妻と娘へ手紙を書き続けた栗林忠道大将の素顔`
    - *Hook 0.0s:* `「台所の板の間が冷えるだろうから、大工に直してもらいなさい」——絶海の硫黄島から届いた、父の手紙でした。` *(Không kể cảnh máu lửa bạo lực, xoáy thẳng vào con người đời thường cực kỳ ấm áp của Tướng Kuribayashi Tadamichi qua những bức thư gửi vợ con và lệnh cấm lính hy sinh vô ích).*
    - *Tư liệu:* `wiki:栗林忠道`, `wiki:硫黄島`, `wiki:硫黄島の戦い`.

---

### MỎ 4 (`15%`) — Ngoại Giao & Món Nợ Ân Tình Xuyên Thế Kỷ (`時を超えた恩返し`)

19. **[`皇室の物語` — TikTok đối thủ `@__ninnin` `314.8K` tim · `25.1K` lưu]** `「95年前の恩を私たちは忘れない」明治天皇が救ったトルコ軍艦エルトゥールル号と、戦火のテヘランへ飛んだ奇跡の救出機`
    - *Hook 0.0s:* `「95年前、日本人が私たちにしてくれた恩を返す時が来た」——戦火の空へ飛んだ1機のトルコ機がありました。`
    - *Tư liệu:* `wiki:エルトゥールル号遭難事件`, `jps:明治天皇`, `jps:昭憲皇太后`, `wiki:Turkish Airlines`, `wiki:比叡 (コルベット)`.
20. **[`皇室の物語`]** `極寒のシベリアで飢えていた765人のポーランド孤児を救え…世界中が断った要請に即断した日本赤十字社と貞明皇后の涙`
    - *Hook 0.0s:* `「子どもたちを今すぐ日本へ迎え入れなさい」——1920年、世界中が手を引いたシベリアの孤児765人を救った決断がありました。` *(Các cường quốc từ chối, Nhật Bản lập tức cử tàu đón 765 trẻ mồ côi Ba Lan về Tokyo & Osaka chăm sóc, Hoàng hậu Teimei đích thân tới thăm từng em).*
    - *Tư liệu:* `wiki:ポーランド孤児`, `jps:貞明皇后`, `wiki:日本赤十字社`, `wiki:敦賀港`.
21. **[`近代史秘話`]** `「石を投げられても、これ以上国民を戦わせてはならん」日露講和で売国奴と罵られた小村寿太郎と、明治天皇がかけた労いの言葉`
    - *Hook 0.0s:* `「たとえ国民に石を投げられようと、ここで戦争を終わらせる」——日本を破産寸前から救った小さな外交官がいました。` *(Năm 1905 Nhật thực chất đã cạn sạch tiền và đạn dược; Ngoại trưởng Komura Jutarō chấp nhận gánh hết búa rìu dư luận đòi tiền bồi thường tại Portsmouth để ký hòa ước cứu đất nước, lúc về ga Shinbashi có người định hại nhưng Thủ tướng Katsura và Hải quân khoác tay che chở đưa ông vào diện kiến Thiên hoàng Minh Trị).*
    - *Tư liệu:* `jps:小村寿太郎`, `wiki:ポーツマス条約`, `jps:明治天皇`, `jps:桂太郎`.
22. **[`近代史秘話`]** `不毛の大地をアジア最大級の穀倉に変えた日本人技師・八田與一…今も台湾の人々が毎年花を捧げ続ける烏山頭ダムの絆`
    - *Hook 0.0s:* `「誰かがやらねば、この土地の農民は一生救われない」——10年の歳月をかけて不毛の大地に水を通した日本人技師がいました。`
    - *Tư liệu:* `wiki:八田與一`, `wiki:烏山頭ダム`, `wiki:嘉南大圳`.
23. **[`近代史秘話`]** `日本で初めてベートーヴェンの『第九』が響いた場所は“捕虜収容所”だった…ドイツ兵が涙して感謝した松江豊寿所長の武士道`
    - *Hook 0.0s:* `日本で初めてベートーヴェンの『第九』が演奏された場所は、コンサートホールではなく「捕虜収容所」でした。` *(Trại tù binh Bandō ở Tokushima thời Thế chiến 1: Giám đốc Matsue Toyohisa cấm sỉ nhục tù binh Đức, cho họ làm bánh mì, lập dàn nhạc và tự đi bộ ra phố — ngày rời Nhật, các binh sĩ Đức đã biểu diễn Giao hưởng số 9 Beethoven tặng ông).*
    - *Tư liệu:* `wiki:板東俘虜収容所`, `wiki:松江豊寿`, `wiki:鳴門市ドイツ館`.
24. **[`皇室の物語`]** `110年経った今も世界170カ国を救い続ける『昭憲皇太后基金』…明治の皇后が遺された“静かな奇跡”`
    - *Hook 0.0s:* `110年以上経った今も、毎年世界170カ国の人々を救い続けている「日本の皇后さまの基金」をご存じでしょうか。`
    - *Tư liệu:* `jps:昭憲皇太后`, `wiki:赤十字国際委員会`, `wiki:日本赤十字社`.

---

### MỎ 5 (`15%`) — Hậu Trường Quyền Lực & Thu Phục Lòng Người Của Các Thủ Tướng · Chính Khách Shōwa

25. **[`昭和の秘話` — TikTok đối thủ `@iginkoe` `803.9K` views · `2,205` lưu]** `「全ての責任はこの田中角栄が背負う！」小学校卒の大蔵大臣を見下していた東大エリート官僚が、たった3分で心服した伝説の挨拶`
    - *Hook 0.0s:* `「諸君は日本最高の頭脳だ。だが、全ての責任はこの田中角栄が背負う！」`
    - *Tư liệu:* `wiki:田中角栄`, `jps:田中角栄`, `wiki:財務省`, `wiki:国会議事堂`.
26. **[`昭和の秘話` — TikTok đối thủ `@iginkoe` `846.8K` views · `1,138` lưu]** `「葬式に来てくれた2500人全員に自分の手で礼状を書け」24歳の石破茂が1対1で対面し、震え上がった田中角栄の人間力`
    - *Hook 0.0s:* `「お父さんの葬儀に来てくれた2500人全員に、自分の手で礼状を書け」——田中角栄が授けた鉄則です。`
    - *Tư liệu:* `wiki:田中角栄`, `jps:田中角栄`, `wiki:石破茂`, `wiki:国会議事堂`.
27. **[`昭和の秘話`]** `「裏が白くても構わん、一晩で札の山を築け！」昭和金融恐慌で日本中の銀行が潰れかけた朝、高橋是清が放った起死回生の奇策`
    - *Hook 0.0s:* `「印刷が間に合わないなら、裏面は真っ白のままでいいから刷りまくれ！」——日本経済の崩壊を1日で止めた男がいました。` *(Tháng 4/1927 khi người dân hoảng loạn ùa đi rút tiền làm hàng loạt ngân hàng sập cửa, lão thần 72 tuổi Takahashi Korekiyo nhận lệnh Thiên hoàng Shōwa ra làm Bộ trưởng Tài chính, cho đóng cửa ngân hàng 3 tuần để in khẩn cấp tờ 200 yên chỉ in kịp 1 mặt đem chất cao ngang trần khắp các quầy giao dịch — sáng mở cửa dân thấy tiền chất như núi liền yên tâm ra về, dập tắt khủng hoảng ngay lập tức!).*
    - *Tư liệu:* `jps:高橋是清`, `wiki:昭和金融恐慌`, `wiki:裏白紙幣` / `wiki:日本銀行`.
28. **[`昭和の秘話`]** `GHQに一歩も引かず、病に倒れるとわずか65日で自ら総理の座を降りた石橋湛山…政敵さえ涙した“史上最も潔い引き際”`
    - *Hook 0.0s:* `「私の病気で国政を一日たりとも遅らせるわけにはいかない」——就任からわずか65日で、自ら総理の座を降りた政治家がいました。` *(Thủ tướng Ishibashi Tanzan — người từng bị GHQ trừng phạt vì dám cãi thẳng Bộ Tài chính chiếm đóng, khi vừa lên đỉnh cao Thủ tướng năm 1957 chẳng may bị tai biến nhẹ cần nghỉ 2 tháng đã kiên quyết viết thư từ chức thay vì giữ ghế quyền lực, khiến cả phe đối lập cúi đầu kính phục).*
    - *Tư liệu:* `jps:石橋湛山`, `wiki:石橋湛山`, `wiki:国会議事堂`.
29. **[`昭和の秘話`]** `「約束と葬式だけは絶対に行け」豪雪の新潟へ夜行列車で駆けつけた田中角栄と、運転手が一生忘れなかった涙の弔問`
    - *Hook 0.0s:* `「約束と葬式だけは、どんなに忙しくても行け」——豪雪の夜行列車に飛び乗った田中角栄の物語です。`
    - *Tư liệu:* `wiki:田中角栄`, `jps:田中角栄`, `wiki:上越線`, `wiki:新潟県`.
30. **[`昭和の秘話`]** `「10年で国民の給料を2倍にする！」誰もが無理だと笑った『所得倍増計画』をわずか7年で達成した池田勇人首相と昭和の奇跡`
    - *Hook 0.0s:* `「10年以内に、日本国民の所得を2倍にします」——1960年、日本中を熱狂させた総理大臣の約束がありました。` *(Sau biến động Anpo 1960 chia rẽ đất nước, Thủ tướng Ikeda Hayato chuyển toàn bộ sức mạnh Nhật Bản sang kinh tế với cam kết tăng gấp đôi thu nhập dân chúng trong 10 năm — và thực tế Nhật Bản đạt mục tiêu chỉ sau 7 năm!).*
    - *Tư liệu:* `jps:池田勇人`, `wiki:所得倍増計画`, `wiki:東海道新幹線`, `wiki:1964年東京オリンピック`.

---

## 5. Mẫu Khai Báo JSON Chuẩn (`"style": "magazine"`, `Cinema v4.0/v4.1` · `date >= 2026-12-30`)

```json
{
  "stage": "render",
  "issue": 420,
  "title": "「95年前の恩を忘れない」明治天皇が救ったトルコ軍艦エルトゥールル号と戦火のテヘランへ飛んだ奇跡の救出機",
  "date": "2026-12-30",
  "source": "外務省外交史料館記録・和歌山県串本町『トルコ軍艦遭難記念誌』",
  "style": "magazine",
  "kicker": "皇室の物語",
  "keywords": ["95年前", "215名", "明治天皇", "エルトゥールル号"],
  "pace": { "speed": 1.16, "line_pause": 0.20, "scene_pause": 0.34 },
  "voice": 2.4,
  "fx": { "motion": true, "depth": true, "text": true, "face": true, "enhance": true },
  "searches": [
    "music:file:stories/media/music/owner-flute-1-long.mp3",
    "jps:明治天皇",
    "wiki:エルトゥールル号遭難事件",
    "wiki:Turkish Airlines"
  ],
  "music": { "pick": "1-1", "volume": 0.64 },
  "scenes": [
    {
      "era": "昭和60年3月・戦火のテヘラン",
      "headline": "攻撃開始まで残りわずか\n空港に取り残された215名の日本人",
      "lines": [
        {
          "text": "「95年前の恩を忘れない」——戦火のテヘランへ迷わず飛んだトルコ機があった。",
          "say": "「きゅうじゅうごねんまえのおんをわすれない」、せんかのテヘランへまよわずとんだトルコきがあった。",
          "quote": true
        },
        {
          "text": "昭和60年3月、48時間後の無差別攻撃を通告された空港に日本人215名が取り残された。",
          "say": "しょうわろくじゅうねんさんがつ、よんじゅうはちじかんごのむさべつこうげきをつうこくされたくうこうににほんじんにひゃくじゅうごめいがとりのこされた。"
        }
      ],
      "photo": [
        { "pick": "4-1", "focus": [0.5, 0.32], "move": "push-in" },
        { "pick": "3-1", "focus": [0.52, 0.24], "move": "pan-right" }
      ]
    }
  ]
}
```
