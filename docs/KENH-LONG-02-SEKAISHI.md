# KÊNH 6 (`Long-02` · `style: "rekishi"`, `theme: "sekaishi"` — `Cinema v5.0`) — Phim Tài Liệu Lịch Sử Thế Giới, Chiến Tranh Hiện Đại & Sự Sụp Đổ Của Các Đế Chế Khổ Ngang `16:9` (`8分でわかる世界史` · `1920×1080` · `7.5 – 8.5 Phút`)

> [!IMPORTANT]
> **Trạng thái Khóa Cứng `Cinema v5.0` (`30/12/2026` — `KENH-LONG-02-SEKAISHI` · Phim Tài Liệu `16:9` `1920×1080 @ 30fps` · Bảng Màu Xanh Đêm Đại Dương – Đồng Hổ Phách · Kho Tư Liệu NARA / Public Domain + Bản Đồ Địa Hình 3D Toàn Cầu Gắn `250` Quốc Kỳ ISO + Giọng Nam Phóng Sự `aivis:Shinjou Tomoharu/ノーマル` Chuẩn *NHK 映像の世紀*):**
> 1. **Định dạng Điện Ảnh Khổ Ngang `16:9` (`1920×1080 @ 30fps`, Thời lượng vàng `7.5 – 8.5 phút`)**:
>    - Tối ưu cho **TikTok Long-Form Landscape Fullscreen (`16:9`)** và **YouTube World History Documentary**, tự động xuất song song **Bìa dọc `9:16` (`1080×1920` `cover_9x16.png` — bắt buộc chân dung cận mặt nhân vật/chỉ huy lịch sử nhận ra ngay)** và **Thumbnail ngang `16:9` (`1920×1080` `cover_16x9.png`)**.
> 2. **Bảng Màu & Ngôn Ngữ Thị Giác `theme: "sekaishi"` (`news/rekishi.py`)**:
>    - **Palette**: Nền Xanh Đêm Sâu `Deep Midnight-Navy #07101D` · Điểm nhấn Đồng Hổ Phách `Amber-Bronze #DF9B38` · Vàng Đồng `Antique Gold #E6B85C` · Chữ Bạc Băng `Crisp Ice-Silver #EDF2F7` · Series Eyebrow: **`8分でわかる世界史`**.
>    - **Kho Ảnh Lưu Trữ Độ Phân Giải Cao (`US NARA / Signal Corps / Library of Congress / Imperial War Museum / Wikimedia Public Domain`)**: Mỗi bức ảnh chạy đúng **1 cú trượt float32 `cv2.warpAffine` (`+30%..+45%` zoom/pan) liền mạch không đứt quãng** (`0` double-zoom, `0` ghost crossfade).
>    - **`2 – 3` Bản Đồ Địa Hình Nổi 3D Toàn Cầu (`立体地形図`, `rekishi.kind: "map"`, `region: "global"`) + `250` Quốc Kỳ Offline (`world_flags.zip`)**: Sa bàn độ cao DEM toàn cầu nghiêng phối cảnh 3D + mũi tên đổ bộ/bao vây + **huy hiệu 250 quốc kỳ ISO sắc nét (`US`, `KR`, `KP`, `CN`, `RU`, `DE`, `GB`, `FR`, `VN`, `IT`, `TR`, `UN`, `EU`...)** tự động hiển thị trên dấu niên đại góc trên–phải (`stamp_flag`) và thẻ chiến thuật kính mờ (`callouts[*].flag / flags`).
>    - **Phụ Đề Shippori Mincho Kèm Furigana `ルビ`** trong thanh kính tối điện ảnh dưới đáy (`100%` độ tương phản từ Frame 0).
> 3. **Giọng Đọc Nam Phóng Sự Người Thật Phong Cách *NHK 映像の世紀*, Luật Sắt Mở Màn `0.0s` 1 Câu Nghịch Lý Trực Diện & Kịch Bản 5 Hồi**:
>    - `"speaker": "aivis:Shinjou Tomoharu/ノーマル"` (Mẫu 2) ở nhịp đọc tài liệu sắc gọn **`~355 chữ/phút`** (`pace: {"speed": 1.10, "line_pause": 0.28, "scene_pause": 0.08}`), tổng **`2,650 – 3,050` chữ = `7.5 – 8.5 phút`**.
>    - **LUẬT SẮT MỞ KỊCH BẢN `0.0s` — `1-SENTENCE DIRECT PARADOX-QUESTION HOOK` (Chốt trực tiếp từ Chủ kênh `29/12/2026`):**
>      - **CẤM TUYỆT ĐỐI** rào đón 2–3 câu giới thiệu công trạng/lịch sử đế chế dài dòng rồi tận giây `0:14s` mới hé lộ sự sụp đổ!
>      - **BẮT BUỘC Câu 1 (`0.0s`) phải bắn thẳng câu hỏi nghịch lý cốt lõi trong ĐÚNG 1 HƠI THỞ NGẮN ĐANH**, xướng ngay tên đế chế / cuộc chiến cùng tuổi thọ ngắn ngủi gây sốc hoặc mâu thuẫn chí mạng của nó; và ngay **Câu 2** lập tức bồi cú tương phản quy mô cực đại:
>        - ✅ **Câu 1 (`0.0s` — Chuẩn Chủ kênh khóa cứng):** `「なぜ中国史上初の統一王朝『秦』は、わずか15年で滅び去ったのか。」` (*"Vì sao triều đại thống nhất đầu tiên của Trung Quốc — nhà Tần — lại chỉ tồn tại được 15 năm?"*)
>        - ✅ **Câu 2 (Cú bồi tương phản ngay lập tức):** `「100万の大軍と鉄の法律で全土を支配した最強の帝国を内側から打ち砕いたのは、他国の王ではなく、泥にまみれたたった900人の農民だった。」`

---

## 1. Thông Số Kỹ Thuật Khóa Cứng (`news/rekishi.py` — `theme: "sekaishi"`)

| Hạng mục | Chuẩn khóa cứng `Cinema v5.0` |
| --- | --- |
| **Style, Theme & Giọng đọc** | `"style": "rekishi"` · `"speaker": "aivis:Shinjou Tomoharu/ノーマル"` (mặc định Mẫu 2) · `"rekishi": {"theme": "sekaishi", "series": "8分でわかる世界史", ...}` |
| **Khung hình & Bìa `9:16` / `16:9`** | Video `1920×1080` (`16:9 @ 30fps`) · Tự xuất `cover_9x16.png` (`1080×1920` — **bắt buộc cận mặt nhân vật lịch sử thật** như MacArthur, Napoleon, Churchill, Gorbachev, Tần Thủy Hoàng...) & `cover_16x9.png`. |
| **Quốc kỳ `250` nước trên 3D Map** | Gắn trực tiếp mã ISO-2 (`"stamp_flag": ["KP", "KR", "US"]`, `"callouts": [{"flag": "US", ...}, {"flags": ["KR", "KP"], ...}]`) từ gói `news/data/world_flags.zip` offline 100%. |
| **Phụ đề Furigana (`ruby`)** | Mọi dòng `lines` có `"text"`, `"ruby"` (chú âm đầy đủ tên địa danh chiến trường, nhân vật, thuật ngữ quân sự như `仁川上陸作戦[いんちょんじょうりくさくせん]`, `北緯[ほくい]38度線[さんじゅうはちどせん]`) và `"say"` thuần kana. |
| **Nhịp độ & Thời lượng `7.5–8.5m`** | `pace: {"speed": 1.10, "line_pause": 0.28, "scene_pause": 0.08}` (`~355 chars/min`) · Tổng **`2,650 – 3,050` chữ** theo **Hook + 5 Chương (`第一章` → `第五章`)** · `45 – 65` bức ảnh tư liệu NARA/Commons + `2 – 3` bản đồ 3D DEM toàn cầu. |

---

## 2. Cấu Trúc Kịch Bản Tài Liệu Thế Giới 5 Hồi (`2,650 – 3,050` Chữ = `7.5 – 8.5 Phút`)

1. **導入 (`Hook`, `0:00 – 0:25`, `~140` chữ — Khóa cứng `1-Sentence Direct Paradox-Question` ở `0.0s`)**:
   - **Câu 1 (`0.0s`)**: Nổ thẳng câu hỏi nghịch lý cốt lõi trong **1 hơi thở duy nhất** nêu tên Đế chế / Cuộc chiến + sự sụp đổ/mâu thuẫn gây sốc (cấm rào đón 2–3 câu giới thiệu tới `0:14s` mới vào đề!). Ví dụ chuẩn: `なぜ中国史上初の統一王朝『秦』は、わずか15年で滅び去ったのか。`
   - **Câu 2 (`~0:05s`)**: Bồi ngay cú tương phản sức mạnh đối cực: `100万の大軍と鉄の法律で全土を支配した最強の帝国を内側から打ち砕いたのは、他国の王ではなく、泥にまみれたたった900人の農民だった。`
2. **第一章 — 火種と開戦前夜 (`0:25 – 2:05`, `~550` chữ)**: Khoảng trống quyền lực, đường biên giới bị kẻ vội trên bàn hội nghị cường quốc và ngòi nổ dẫn tới xung đột.
3. **第二章 — 電撃の崩壊と絶体絶命 (`2:05 – 3:50`, `~590` chữ + `立体地図 #1`)**: Cú sụp đổ chóng vánh giai đoạn đầu trên **Bản đồ 3D Toàn cầu số 1** kèm quốc kỳ các bên tham chiến (`stamp_flag` + `callouts`).
4. **第三章 — 大逆転の賭けと連鎖介入 (`3:50 – 5:35`, `~610` chữ + `立体地図 #2`)**: Đòn phản công chiến lược (đổ bộ Inchon, bao vây Stalingrad, vượt dãy Alps, Điện Biên Phủ) và sự can dự của siêu cường thứ ba làm cục diện lật ngược trên **Bản đồ 3D Toàn cầu số 2**.
5. **第四章 — 泥沼の消耗戦と指導者の誤算 (`5:35 – 7:05`, `~530` chữ)**: Cái giá của sự kiêu ngạo chiến lược, mùa đông khắc nghiệt, đứt gãy hậu cần và bàn đàm phán bế tắc.
6. **第五章 — 現代世界に残る傷跡 (`7:05 – 8:05`, `~410` chữ)**: Đường biên giới, thể chế hoặc bài học địa chính trị vẫn còn chi phối thế giới và Đông Á đến tận ngày nay.

---

## 3. Mẫu JSON Kịch Bản Chuẩn `Cinema v5.0` (`style: "rekishi"`, `theme: "sekaishi"`)

```json
{
  "stage": "render",
  "style": "rekishi",
  "speaker": "aivis:まお/おちつき",
  "title": "朝鮮戦争 — なぜ同じ民族が北緯38度線で引き裂かれ、今も休戦のままなのか（1950–1953）",
  "masthead": "朝鮮戦争",
  "kicker": "現代戦アーカイブ",
  "date": "2026-12-31",
  "source": "米国立公文書館（NARA）・国連軍歴史記録アーカイブ",
  "voice": 2.4,
  "pace": { "speed": 1.29, "line_pause": 0.28, "scene_pause": 0.08 },
  "fx": { "face": true },
  "keywords": ["北緯38度線", "仁川", "奇襲上陸", "釜山", "休戦"],
  "rekishi": {
    "theme": "sekaishi",
    "series": "8分でわかる世界史",
    "topic": "朝鮮戦争",
    "years": "1950–1953",
    "hook_headline": "なぜ同じ民族が北緯38度線で裂かれ、\n今も「休戦」のままなのか",
    "hook_highlights": ["北緯38度線", "今も「休戦」"],
    "hook_sub": "1950年9月 仁川上陸作戦を視察するマッカーサー元帥（NARA所蔵）",
    "cover_9x16": {
      "scene_index": 0,
      "photo_index": 0,
      "focus": [0.47, 0.32],
      "zoom": 1.12,
      "series": "8分でわかる世界史",
      "years": "1950 – 1953",
      "kicker": "北緯38度線の悲劇",
      "title": "朝鮮戦争",
      "hook": "なぜ同じ民族が引き裂かれ、\n今も「休戦」のままなのか",
      "highlights": ["「休戦」", "同じ民族"],
      "portrait_label": "仁川上陸作戦を指揮するマッカーサー（NARA所蔵）"
    }
  },
  "searches": [
    "wiki:Douglas MacArthur Inchon 1950",
    "wiki:Korean War Seoul 1950 NARA",
    "music:file:stories/media/music/satie-gnossienne-1.ogg"
  ],
  "music": { "pick": "3-1", "volume": 0.24 },
  "scenes": [
    {
      "label": "導入",
      "headline": "なぜ同じ民族が北緯38度線で裂かれ、\n今も「休戦」のままなのか",
      "era": "1950–1953",
      "rekishi": {
        "kind": "hook",
        "hook_layout": "left",
        "hook_headline": "なぜ同じ民族が北緯38度線で裂かれ、\n今も「休戦」のままなのか",
        "hook_highlights": ["北緯38度線", "今も「休戦」"],
        "hook_sub": "1950年9月 仁川上陸作戦を指揮するマッカーサー（NARA所蔵）"
      },
      "photo": [{ "pick": "1-1", "focus": [0.48, 0.32], "move": "push-in" }],
      "lines": [
        {
          "text": "なぜ同じ民族が北緯38度線で裂かれ、今も休戦のままなのか。",
          "ruby": "なぜ同[おな]じ民族[みんぞく]が北緯[ほくい]38度線[さんじゅうはちどせん]で裂[さ]かれ、今[いま]も休戦[きゅうせん]のままなのか。",
          "say": "なぜおなじみんぞくがほくいさんじゅうはちどせんでさかれ、いまもきゅうせんのままなのか。"
        }
      ]
    },
    {
      "label": "立体地図",
      "headline": "朝鮮半島・仁川上陸作戦",
      "era": "1950年9月15日 仁川",
      "rekishi": {
        "kind": "map",
        "stamp": "1950年9月15日 朝鮮半島・仁川",
        "stamp_flag": ["KP", "KR", "US"],
        "credit": "立体地形図：地球地図全球版標高（DEM）・衛星地形データ",
        "map": {
          "title": "朝鮮半島・北緯38度線と仁川上陸作戦",
          "region": "global",
          "box": [121.6, 33.9, 134.0, 39.7],
          "zoom_from": 1.00,
          "zoom_to": 1.45,
          "pan_from": [0.54, 0.55],
          "pan_to": [0.43, 0.42],
          "tilt_from": 0.045,
          "tilt_to": 0.135,
          "arrows": [
            { "from": [124.05, 35.65], "to": [126.62, 37.45], "color": "#FBBF24", "bend": -68.0, "width": 10, "span": [0.16, 0.62] }
          ],
          "callouts": [
            { "at": [126.98, 37.56], "flags": ["KR", "KP"], "title": "ソウル", "sub": "開戦3日で陥落・9月末に奪還", "color": "#EF4444", "offset": [215, -54] },
            { "at": [126.63, 37.46], "flag": "US", "title": "仁川（インチョン）上陸作戦", "sub": "敵背後を断つ成功率5000分の1の奇襲", "color": "#DF9B38", "offset": [-290, -108] }
          ]
        }
      },
      "photo": [{ "pick": "2-1" }],
      "lines": [
        {
          "text": "9月15日、難所・仁川への奇襲上陸で半島の腰を断ち、戦局を一変させた。",
          "ruby": "9月[くがつ]15日[じゅうごにち]、難所[なんしょ]・仁川[いんちょん]への奇襲上陸[きしゅうじょうりく]で半島[はんとう]の腰[こし]を断[た]ち、戦局[せんきょく]を一変[いっぺん]させた。",
          "say": "くがつじゅうごにち、なんしょ、いんちょんへのきしゅうじょうりくではんとうのこしをたち、せんきょくをいっぺんさせた。"
        }
      ]
    }
  ]
}
```

---

## 4. Ngân Hàng 30 Chủ Đề Chiến Tranh Hiện Đại, Chiến Tranh Lạnh & Sự Sụp Đổ Của Các Đế Chế Thế Giới Đã Kiểm Chứng

### Nhóm A — Chiến Tranh Hiện Đại & Chiến Tranh Lạnh Châu Á (`現代戦・アジア冷戦史` — Tệp Khán Giả Nhật Cực Quan Tâm · `9` bài)
1. **朝鮮戦争（1950–1953）— なぜ同じ民族が北緯38度線で引き裂かれ、70年以上も「休戦」のままなのか**: Từ vành đai Pusan, cú đổ bộ Inchon (`成功率5000分の1`) của MacArthur tới sự vượt sông Áp Lục của quân Chí nguyện Trung Quốc và bàn đình chiến Bàn Môn Điếm (`KP / KR / US / CN`).
2. **ベトナム戦争（1955–1975）— 世界最強の超大国アメリカは、なぜ20年戦ってサイゴンから撤退したのか**: Bản đồ 3D đường mòn Hồ Chí Minh xuyên rừng Trường Sơn, địa đạo Củ Chi, Tết Mậu Thân 1968 và chiếc trực thăng cuối cùng trên nóc tòa nhà ở Sài Gòn (`US / VN`).
3. **満州国の誕生と崩壊（1932–1945）— わずか13年で消滅した「幻の五族協和国家」とラストエンペラー溥儀の運命**: Bản đồ 3D vùng Đông Bắc Á kẹp giữa Liên Xô – Trung Hoa – Nhật Bản và chiến dịch bão táp tháng 8/1945 (`CN / RU / JP`).
4. **国共内戦と台湾海峡の分断（1945–1949）— 400万の軍隊と米国支援を持った蒋介石は、なぜ毛沢東に敗れて台湾へ渡ったのか**: Siêu lạm phát đồng Kim viên quyển làm sụp đổ hậu phương Quốc Dân Đảng và 3 chiến dịch lớn định đoạt đại lục (`CN / TW`).
5. **アヘン戦争と清朝の没落（1840–1842）— 世界最大の経済大国だった眠れる獅子・清は、なぜ英国艦隊の前に膝を屈したのか**: Tam giác thương mại Trà – Bạc – Thuốc phiện của Anh và tàu chiến sắt hơi nước *Nemesis* ngược dòng Đại Vận Hà cắt đứt huyết mạch Bắc Kinh (`GB / CN`).
6. **中越戦争とディエンビエンフーの戦い（1954 / 1979）— フランス軍が絶対に破られないと信じた盆地要塞はなぜ陥落したのか**: Sa bàn 3D lòng chảo Điện Biên Phủ khi pháo binh Việt Minh được kéo bằng sức người lên sườn núi bao quanh sân bay (`FR / VN`).
7. **ソ連のアフガニスタン侵攻（1979–1989）— 超大国ソ連を内部崩壊へと追い込んだ「10年間の山の泥沼」**: Địa hình dãy Hindu Kush cao `4,000m`, tên lửa vác vai Stinger và vết thương tài chính dẫn thẳng tới sự tan rã của Liên Xô (`RU / AF / US`).
8. **印パ分離独立とカシミール紛争（1947〜現在）— たった5週間で引かれた「ラドクリフ線」はなぜ1400万人の大移動と核対立を生んだのか**: Một luật sư Anh chưa từng đặt chân tới Ấn Độ được giao vẽ biên giới chia cắt một tiểu lục địa trong 36 ngày (`IN / PK / GB`).
9. **カンボジア・ポル・ポト政権の狂気（1975–1979）— なぜ貨幣も学校も都市も廃止し、自国民の4分の1が命を落としたのか**: Phóng sự lịch sử tỉnh táo chuẩn tư liệu Liên Hợp Quốc giải mã thảm kịch cực đoan nhất Đông Nam Á thế kỷ 20 (`KH / VN`).

### Nhóm B — Thế Chiến II Chiến Trường Châu Âu, Bắc Phi & Khủng Hoảng Chiến Tranh Lạnh (`第二次大戦・冷戦危機` · `9` bài)
10. **独ソ戦・スターリングラード攻防戦（1942–1943）— 無敵を誇ったドイツ第6軍30万は、なぜ氷点下30度の廃墟で包囲壊滅したのか**: Sa bàn 3D khúc quanh sông Volga và Chiến dịch Sao Thiên Vương (`天王星作戦`) khép gọng kìm của Hồng quân Liên Xô (`DE / RU`).
11. **ノルマンディー上陸作戦（1944年6月6日 D-Day）— ドイツ軍に「カレー上陸」と信じ込ませた史上最大の欺瞞作戦フォーティテュード**: Bản đồ 3D eo biển Manche, "tập đoàn quân ma" bằng xe tăng bơm hơi của Tướng Patton và 5 bãi biển đổ bộ (`US / GB / FR / DE`).
12. **ダンケルク大撤退とバトル・オブ・ブリテン（1940）— 33万の兵士を救った800隻の民間漁船とチャーチルの決断**: Vì sao lệnh dừng xe tăng 48 giờ của Hitler trước bờ biển Dunkirk đã đánh mất cơ hội buộc nước Anh đầu hàng (`GB / FR / DE`).
13. **フランス陥落・マジノ線の悲劇（1940）— 世界最強の地下要塞を築いたフランスは、なぜ「わずか6週間」で降伏したのか**: Bản đồ 3D rừng rậm Ardennes mà Bộ Tổng tham mưu Pháp tin rằng xe tăng không thể đi qua (`FR / BE / DE`).
14. **ベルリンの壁・建設から崩壊まで（1961–1989）— 一夜にして街を裂いた155kmの壁は、なぜ「広報官のたった一言の勘違い」で崩れたのか**: Đêm 9/11/1989 khi Günter Schabowski đọc nhầm giấy ghi chú `「今すぐ、直ちにです」` trực tiếp trên truyền hình làm hàng vạn dân Đông Berlin tràn qua trạm gác (`DE / RU / US`).
15. **キューバ・ミサイル危機の13日間（1962年10月）— 人類が核戦争のボタンから「あと1歩」まで迫り、ソ連潜水艦の副長ただ一人が世界を救った夜**: Bản đồ 3D vòng phong tỏa hải quân Mỹ quanh Cuba và quyết định từ chối phóng ngư lôi hạt nhân của Vasili Arkhipov (`US / CU / RU`).
16. **湾岸戦争「砂漠の嵐」作戦（1991）— 世界第4位の地上軍と言われたイラク軍は、なぜ多国籍軍のハイテク戦と左フック機動で100時間で崩壊したのか**: Sa bàn 3D sa mạc biên giới Kuwait – Iraq và cú vòng bọc sườn bằng định vị vệ tinh GPS đầu tiên trong lịch sử quân sự (`US / IQ / KW`).
17. **フォークランド紛争（1982）— 地球の裏側1万3000キロへ艦隊を送ったサッチャー首相と近代対艦ミサイル戦の衝撃**: Hải trình xuyên Đại Tây Dương xuống sát Nam Cực và quả tên lửa Exocet đánh chìm khu trục hạm *HMS Sheffield* (`GB / AR`).
18. **第一次世界大戦・サラエボの銃声と塹壕地獄（1914–1918）— 1人の皇太子の暗殺が、なぜヨーロッパ4大帝国すべてを滅ぼす世界大戦へ連鎖したのか**: Chuỗi đồng minh tự động kích hoạt trong 37 ngày cuốn Nga – Đức – Pháp – Áo-Hung – Anh vào biển lửa Verdun & Somme (`AT / RS / DE / FR / GB / RU`).

### Nhóm C — Sự Sụp Đổ Của Các Siêu Đế Chế Trong Lịch Sử Nhân Loại (`帝国崩壊史` · `12` bài)
19. **ソビエト連邦の崩壊（1991年12月25日）— アメリカと世界を二分した超大国は、なぜ一発のミサイルも撃たれずに内側から消滅したのか**: Từ thảm họa Chernobyl, giá dầu sụt giảm, cải tổ Perestroika của Gorbachev tới buổi tối lá cờ búa liềm hạ xuống trên điện Kremlin (`RU / UA / US`).
20. **秦の始皇帝とわずか15年の帝国崩壊（紀元前221–206）— 500年の戦乱を終わらせた中華初の統一帝国は、なぜ始皇帝の死後たった3年で滅びたのか**: Sa bàn 3D Hàm Dương – Vạn Lý Trường Thành, bức thư giả mạo của Triệu Cao và cuộc nổi dậy của 900 người lính đồn trú bị trễ hạn vì mưa lớn (Trần Thắng – Ngô Quảng).
21. **ナポレオンのロシア遠征（1812）— ヨーロッパを制覇した60万の大軍「グラン・ダルメ」は、なぜモスクワに入ったのにわずか数千人で逃げ帰ったのか**: Bản đồ 3D chiều sâu chiến lược `1,000km` từ sông Niemen tới Moscow bị đốt trụi và "Tướng Mùa Đông" âm `35℃` (`FR / RU`).
22. **ローマ帝国の滅亡（395–476）— 1000年続いた地中海最強の帝国は、なぜゲルマン人の大移動と通貨インフレで内側から崩れたのか**: Sự pha loãng hàm lượng bạc trong đồng Denarius, lính đánh thuê nắm quân đội và sự chia cắt Đông – Tây Rome (`IT / TR`).
23. **コンスタンティノープル陥落（1453）— 1000年間一度も破られなかった三重城壁を、21歳のメフメト2世は「山を越える70隻の軍艦」でどう落としたのか**: Sa bàn 3D vịnh Sừng Vàng (`金角湾`) bị chắn xích sắt và con đường gỗ bôi mỡ kéo chiến hạm Ottoman vượt qua đồi Galata trong một đêm (`TR / GR`).
24. **モンゴル帝国の拡大と分裂（1206–1368）— 人類史上最大の陸地帝国を築いたチンギス・ハンの一族は、なぜ後継者争いで4つに割れたのか**: Hệ thống trạm dịch mã `ジャムチ`, chiến thuật kỵ cung giả thua và quy luật chia gia sản thảo nguyên làm tan rã đế quốc từ bên trong (`MN / CN / RU`).
25. **オスマン帝国の600年と解体（1299–1922）— 3大陸を支配したイスラム超大国は、なぜ第一次世界大戦とサイクス・ピコ協定で現代中東の火種になったのか**: Bản đồ 3D Trung Đông bị Anh và Pháp dùng thước kẻ chia cắt sau khi Đế chế Ottoman sụp đổ (`TR / GB / FR / SA / IQ`).
26. **スペイン「太陽の沈まぬ帝国」の没落（16〜17世紀）— 新大陸から莫大な銀を運び込んだ世界最強国は、なぜ4度も国家破産し無敵艦隊を失ったのか**: Nghịch lý kinh tế: núi bạc Potosí chảy về càng nhiều thì lạm phát càng giết chết sản xuất trong nước và trận hải chiến Calais 1588 (`ES / GB`).
27. **大英帝国はなぜ「戦勝国」だったのに覇権を失ったのか？（1914–1956 スエズ動揺）**: Nắm 1/4 diện tích Trái Đất, thắng cả Thế chiến I lẫn Thế chiến II nhưng kiệt quệ tài chính trước Mỹ và cú giáng cuối cùng tại kênh đào Suez 1956 (`GB / US / EG`).
28. **フランス革命と断頭台の連鎖（1789–1794）— 自由と平等を掲げた市民革命は、なぜロベスピエールの恐怖政治へと暴走しナポレオンを生んだのか**: Khủng hoảng nợ công từ việc viện trợ Cách mạng Mỹ, bánh mì tăng giá gấp đôi và vòng xoáy thanh trừng tại Paris (`FR`).
29. **三国志・赤壁から三国帰晋へ（208–280）— なぜ諸葛孔明の5度の北伐は実らず、最後に笑ったのは魏でも蜀でも呉でもなく「司馬一族」だったのか**: Sa bàn 3D đường sạn đạo Tần Lĩnh (`蜀道`) khiến hậu cần Thục Hán luôn cạn trước khi tới Trường An và cuộc đảo chính Lăng Cao Bình năm 249 (`CN`).
30. **アステカ・インカ帝国の突然の滅亡（1519–1533）— 数百万の人口を持つ巨大文明は、なぜわずか数百人のスペイン遠征隊に敗れたのか**: Sự kết hợp định mệnh của thép Toledo, ngựa chiến, liên minh các bộ tộc thù địch bản địa và cơn đại dịch đậu mùa đến từ Cựu Lục Địa (`ES / MX / PE`).
