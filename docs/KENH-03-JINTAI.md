# Thiết kế Kênh 3 — Cơ thể người & Não bộ (`style: "jintai"`)

> [!IMPORTANT]
> **Kênh 3** đã được kích hoạt chính thức trở lại, hoàn thiện **đủ 14/14 kênh vận hành (`FOCUS = {1..14}`, `RETIRED = set()`)** tại kho trung tâm ``japan-news-video-factory``. Toàn bộ chuỗi mở phiếu (``video_issue.py``), bộ khóa chống trùng & kiểm duyệt kịch bản (``jintai_problems``), sơ đồ lâm sàng động (``jintai_zu``), khung dựng y sinh (``render.py``) và `105/105` bài kiểm thử (``video_issue_test.py``) đã thông suốt 100%.

---

## 1. Nhận diện Kênh Tiếng Nhật (TikTok / YouTube Shorts)

| Hạng mục | Thiết kế đề xuất | Lý do chọn theo dữ liệu thực chiến Nhật |
| --- | --- | --- |
| **Tên kênh chính (Khuyên dùng)** | **人体と脳のウラ科学【1分雑学】** | Ghim trực diện 2 từ khóa cắn đề xuất mạnh nhất mảng sinh học người Nhật (`人体` + `脳`) kèm lực hút hậu trường `ウラ科学`. |
| **Tên thay thế ngắn gọn** | **体の不思議チェック** / **人体と睡眠の謎** | Khớp trực tiếp tâm lý *“xem xong nhìn xuống bàn tay thử ngay”* của tệp khán giả Nhật `35–75+`. |
| **Bio chuẩn (TikTok & Shorts)** | `お風呂で指がシワになる理由から、脳・睡眠・限界反応の不思議まで1分で解説🧬🧠`<br>`思わず自分の体で試したくなる人体の裏科学を毎日配信！` | Tuyên ngôn rõ giá trị 1 phút, tách biệt 100% khỏi kênh dinh dưỡng/siêu thị (K9) và kênh tâm lý giao tiếp (K13). |
| **Giọng đọc & Âm lượng** | `VOICEVOX:青山龍星` · `speed: 1.22–1.24` · `"voice": 2.4` (`-9.3 dB`) | Chất giọng nam trầm chuẩn thuyết minh *NHK スペシャル「人体」*, giữ chân cao trên định dạng `> 61s` (TikTok Creator Rewards). |
| **Bộ 4 Hashtag cố định** | `#雑学 #人体 #科学 #豆知識` *(+ 1–2 tag chủ đề bài như `#体の不思議`, `#脳科学`, `#睡眠`)* | Cấm `#shorts` và cấm biến tên con dấu khung hình (`#体の不思議チェック`, `#人体の衝撃科学`, `#人体データ`) thành hashtag rác. |

---

## 2. Kiến trúc 3 Trụ cột & Tường lửa Chống Đụng Hàng 13 Kênh Còn Lại

```mermaid
flowchart TD
    CH3["Kênh 3: 人体と脳のウラ科学 (style: jintai)"]
    P1["Trụ 1 (40%): 体の不思議チェック - Phản xạ kỳ lạ tự thử ngay trên tay và mắt"]
    P2["Trụ 2 (35%): 脳と睡眠の謎 - Bí ẩn Não bộ, Giấc ngủ, Ký ức và Giác quan"]
    P3["Trụ 3 (25%): 人体の衝撃科学 - Giới hạn sinh học và Cơ chế tự vệ sống còn"]
    CH3 --> P1
    CH3 --> P2
    CH3 --> P3
```

- **Trụ 1 (`40%` — Con dấu `体の不思議チェック`)**: Những hiện tượng trên cơ thể ai ở Nhật cũng gặp mỗi ngày hoặc nhìn xuống cổ tay/ngón tay kiểm tra được ngay lập tức *(benchmark faceless thực tế trên YouTube Nhật: `@eggtomato` đạt `3,7M` & `3,1M` view với đặc điểm cơ thể hiếm gặp tại Nhật)*.
- **Trụ 2 (`35%` — Con dấu `脳と睡眠の謎`)**: Giải mã não bộ hai bán cầu, hệ rửa độc não khi ngủ sâu, bóng đè, mất trí nhớ trước 3 tuổi, lệch giọng nói qua xương sọ *(benchmark faceless thực tế: `@wqta-manabiya` đạt `8,6M` view mảng giấc ngủ; `@yukkuri_suugaku` đạt `4,7M` view với `分離脳`; `@zot.toshidensetsu` đạt `4,8M` view với thí nghiệm mất ngủ)*.
- **Trụ 3 (`25%` — Con dấu `人体の衝撃科学`)**: Cực hạn chịu đựng của cơ thể người, thứ tự các giác quan tắt dần, phản xạ lặn khi mặt chạm nước lạnh, cơn sốt `38,5℃` *(benchmark faceless thực tế: `@毎日1分健康雑学` 14,1K sub đang lên đều đặn `579K – 2,0M` view)*.

> [!WARNING]
> **5 Tường Lửa Chống Trùng & An Toàn Chính Sách (Khóa tự động trong ``jintai_problems``)**:
> 1. **0% Thực phẩm siêu thị / Phụ gia / Nhãn nguyên liệu** (`スーパー`, `原材料`, `食品添加物`, `菓子パン`, `コーヒーフレッシュ`...) → thuộc độc quyền **Kênh 9 (`shoku`)**.
> 2. **0% Tâm lý giao tiếp xã hội / Câu nói cấm kỵ vợ chồng – con cái** → thuộc độc quyền **Kênh 13 (`neon`)**.
> 3. **0% Sinh vật hoang dã / Biển sâu** → thuộc **Kênh 4 (`yasei`)**; **0% Thiên văn / Hành tinh** → thuộc **Kênh 2 (`kagaku`)**.
> 4. **0% Tuyên bố chữa bách bệnh / Bài thuốc thần kỳ** (`ガンが消える`, `絶対に治る`, `認知症が完治`...) & **0% ảnh phẫu thuật tử thi phản cảm** → bảo vệ tuyệt đối RPM & an toàn chính sách Y tế TikTok/YouTube Nhật.
> 5. **0% Nhạc piano Satie u ám (`satie-gymnopedie`, `satie-gnossienne`)** → dùng nhạc nhịp chảy ấm `bach-prelude-c-warm.mp3`.

---

## 3. Giải phẫu Khung hình `jintai` & Video Mẫu Đã Kết Xuất (`66,83s`)

- **File video `.mp4` mẫu hoàn chỉnh**: ``2026-12-16-thu-jintai-yubi-shiwa-shinkei.mp4`` *(bản lưu trong Artifact: ``kenh3_jintai_sample.mp4``)*
- **Kịch bản & Caption mẫu**: ``2026-12-16-thu-jintai-yubi-shiwa-shinkei.json`` · ``2026-12-16-thu-jintai-yubi-shiwa-shinkei.txt``
- **Thông số kỹ thuật đo thực tế trên file `.mp4` đã xuất**:
  - Thời lượng: **`66,83s`** (`2.005` frames · `1080×1920 @ 30fps` · bitrate `3,22 Mbps`).
  - Âm lượng phát sóng (`volumedetect`): **`-9,2 dB`** (`max_volume: 0.0 dB`, đồng bộ chuẩn `-9,3 dB` trên cả 14 kênh).
  - Nhịp cắt hình: **`18` cảnh cắt nhanh** (~`3,7s/cảnh`), gồm **`9` đoạn video `.mp4` chuyển động (`50,0%` — bao gồm 2 sơ đồ lâm sàng động `jintai_zu` khóa `1:1`)** + **`9` ảnh giải phẫu/thực nghiệm Commons sắc nét**, kèm **2 vòng ngắm sinh trắc kép (`draw_jintai_callout`)** và thẻ y khoa **`【人体データ】`** sát đáy.

---

## 4. Công thức Kịch bản 4 Nhịp (`62–68s`) & 15 Đề tài Mở màn Cắn View

### Công thức 4 nhịp giữ chân tệp Nhật `35–75+`
1. **`0.0s – 4.5s` (Hook Bẻ gãy Ngộ nhận + Video `.mp4` thật)**: Đập vỡ ngay niềm tin sai lầm quen thuộc (`"quote": true`, `<= 46` chữ, tuyệt đối cấm `人間の体には…` hay `ご存じでしょうか`).
2. **`4.5s – 25s` (Bằng chứng Lâm sàng / Giải phẫu bất ngờ + Vòng ngắm `scenes[*].jintai`)**: Đưa ca phát hiện y học có thật hoặc động tác tự kiểm tra trên cơ thể kèm sơ đồ `jintai_zu` để vượt qua điểm gãy giây `22`.
3. **`25s – 50s` (Ví von Đời thường + Số liệu Thực nghiệm)**: Quy đổi cơ chế sinh học phức tạp sang hình ảnh đời thường ai cũng hiểu ngay *(rãnh lốp đi mưa `+12%`, xe rửa đường ban đêm trong não, ống truyền âm qua xương sọ...)*. Với bài `…選`, bắt buộc đếm ngược `第4位/第3位 → 第1位`.
4. **`50s – 66s` (Lý giải Tiến hóa tầng 2 + Ứng dụng Y khoa hiện tại)**: Giải đáp câu hỏi *“vậy sao cơ thể không giữ trạng thái đó mãi?”* và chốt bằng một kiểm tra thực tế ở bệnh viện hoặc mẹo tự test ngay tại chỗ.

### 15 Đề tài Mở màn Sẵn Nguồn Video/Giải phẫu Commons & `jintai_zu`

| # | Trụ cột | Con dấu (`kicker`) | Đề tài & Câu Hook `0.0s` gợi ý | Nguồn Video / Ảnh 4K Commons & `jintai_zu` |
| --- | --- | --- | --- | --- |
| 1 | Trụ 1 | `体の不思議チェック` | *(Đã dựng mẫu)* Vì sao chỉ đầu ngón tay & chân nhăn nheo trong bồn tắm? (`正中神経` + rãnh lốp đi mưa `+12%`) | `Wrinkly fingers`, `Median-Nerve.jpg`, `Tastsinn der Finger.webm`, 2 clip `jintai_zu` |
| 2 | Trụ 1 | `体の不思議チェック` | Chạm ngón út vào ngón cái rồi gập nhẹ cổ tay: Vì sao 14% người Nhật đã biến mất sợi gân `長掌筋` này? (Dấu tích leo cây đang thoái hóa + dùng làm gân dự phòng phẫu thuật) | `wiki:長掌筋` (`Palmaris longus tendon` có ảnh chụp cổ tay có gân vs không gân cực nét trên Commons!) |
| 3 | Trụ 1 | `体の不思議チェック` | Vì sao đang thiu thiu ngủ bỗng giật bắn người như rơi xuống vực? (`ジャーキング` — não nhầm cơ bắp thả lỏng nhanh với việc đang rơi khỏi cành cây) | Video EEG sóng não giấc ngủ + cơ chế thần kinh vận động + sơ đồ `jintai_zu` |
| 4 | Trụ 1 | `体の不思議チェック` | Những đốm sợi trong suốt trôi lơ lửng khi nhìn lên bầu trời sáng (`飛蚊症`) thực chất là bóng của sợi collagen đằng sau thủy tinh thể — khi nào là bình thường, khi nào cần đi khám ngay? | `wiki:飛蚊症` (`Floaters` mô phỏng thị giác cực nét trên Commons + mặt cắt nhãn cầu 3D) |
| 5 | Trụ 1 | `体の不思議チェック` | Mắt người nào cũng có một “lỗ thủng mù hoàn toàn” (`盲点`) ngay giữa tầm nhìn nhưng não tự vẽ đè hình giả lên để che giấu suốt cả đời | `wiki:盲点` + bài test điểm mù trực tiếp trên màn hình điện thoại cho khán giả thử ngay! |
| 6 | Trụ 2 | `脳と睡眠の謎` | Thí nghiệm `分離脳` chấn động y học: Khi dây nối 2 bán cầu não bị cắt, tay trái và tay phải của cùng 1 người lại đưa ra 2 quyết định trái ngược nhau | `wiki:脳梁` (`Corpus callosum` MRI 3D + sơ đồ `jintai_zu` thị trường mắt trái/phải) |
| 7 | Trụ 2 | `脳と睡眠の謎` | Vì sao chỉ khi ngủ sâu, dịch não tủy mới tràn vào “rửa sạch rác độc `アミロイドβ`” trong não gấp 10–20 lần lúc thức? (`グリンパティック系`) | Video MRI dịch não tủy chuyển động (`CSF flow MRI video` trên Commons!) + `jintai_zu` |
| 8 | Trụ 2 | `脳と睡眠の謎` | Vì sao nghe giọng nói ghi âm của chính mình ai cũng thấy ngượng và lạ hoắc? (Sự chênh lệch tần số trầm của dẫn truyền xương sọ `骨伝導` vs dẫn truyền không khí) | `wiki:骨伝導`, cấu trúc ốc tai 3D + biểu đồ tần số `jintai_zu` |
| 9 | Trụ 2 | `脳と睡眠の謎` | Sự thật khoa học đằng sau hiện tượng bóng đè (`金縛り`): Cơ thể đang khóa cơ an toàn trong giấc ngủ REM nhưng vỏ não tỉnh dậy sớm hơn 2 phút | Điện não đồ giấc ngủ REM (`wiki:レム睡眠`) + sơ đồ lệch pha thức tỉnh `jintai_zu` |
| 10 | Trụ 2 | `脳と睡眠の謎` | Vì sao gần như không ai nhớ được ký ức trước năm 3 tuổi? (`幼児期健忘` — vùng hải mã `海馬` bùng nổ neuron mới ghi đè lên mạch ký ức cũ) | `wiki:海馬` (3D rotating hippocampus animation trên Commons!) + `jintai_zu` |
| 11 | Trụ 3 | `人体の衝撃科学` | Đếm ngược 4 đặc điểm cơ thể hiếm gặp nhất tại Nhật Bản (`第4位 → 第1位`: lỗ nhỏ bẩm sinh trước vành tai `先天性耳瘻孔`, gân cổ tay, xương sườn phụ, nhóm máu Rh-) | Ảnh thật `Preauricular sinus` trên Commons + tỷ lệ thống kê dân số Nhật trên `jintai_zu` |
| 12 | Trụ 3 | `人体の衝撃科学` | Chỉ cần úp mặt vào nước lạnh 15°C, nhịp tim người lập tức giảm tới 25% trong vài giây: “Công tắc thợ lặn cổ đại” (`潜水反射`) cứu mạng con người dưới nước | `wiki:潜水反射` (`Mammalian diving reflex`) + video ECG nhịp tim & dây thần kinh sinh ba |
| 13 | Trụ 3 | `人体の衝撃科学` | Vì sao khi bị cảm, cơ thể tự đẩy nhiệt độ lên đúng `38.5℃`? (Không phải virus đốt nóng cơ thể, mà vùng dưới đồi `視床下部` cố tình tăng nhiệt để khóa tốc độ nhân đôi của virus và nhân 3 sức mạnh bạch cầu!) | Video hiển vi bạch cầu săn vi khuẩn (`Neutrophil chasing bacteria` nổi tiếng trên Commons!) + `jintai_zu` |
| 14 | Trụ 3 | `人体の衝撃科学` | Khi con người lâm vào trạng thái nguy kịch cuối đời, giác quan nào tắt đầu tiên và giác quan nào vẫn nghe thấy giọng người thân đến giây cuối cùng? (Nghiên cứu EEG ĐH UBC 2020: **Thính giác**) | Điện não đồ thính giác vỏ não + cấu trúc tai trong Commons + `jintai_zu` |
| 15 | Trụ 3 | `人体の衝撃科学` | Dạ dày chứa axit clohydric đủ mạnh làm mòn kim loại mỏng (`pH 1〜2`), vậy tại sao nó không tự tiêu hóa thủng chính thành dạ dày của bạn? (Lớp chất nhầy kiềm tái tạo mỗi 3 ngày) | Ảnh nội soi/mô học niêm mạc dạ dày sạch trên Commons + sơ đồ `pH` `jintai_zu` |
