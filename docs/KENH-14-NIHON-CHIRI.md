# KÊNH 14 (`style: "chiri"`, `scope: "japan"` — `Cinema v5.0`) — Bí Ẩn Bản Đồ Vệ Tinh 47 Tỉnh Thành, Kéo Tỉnh Đè So Diện Tích Thật & Nghịch Lý Eo Biển Nhật Bản (`日本の地図ミステリー` · `@inochi_no_ketsudan`)

> [!IMPORTANT]
> **Trạng thái Khóa Cứng `Cinema v5.0` (`29/12/2026` — `KENH-14-NIHON-CHIRI` · Chuẩn 1:1 `@nekosukizugi` `522.4K` Views · Vệ Tinh Tối GSI + Kéo Tỉnh 3D `drag` Ở `1.5s` + Thẻ Kính Mờ `glass_cards` · `0%` Ảnh Vuông Wikipedia Che Bản Đồ):**
> 1. **Nâng cấp 100% lên Giao Diện Bản Đồ Vệ Tinh Đêm Sâu `@nekosukizugi` (`news/chiri.py`, `chiri.theme: "nekosuki"`)**:
>    - **Nền Vệ Tinh Tối GSI + Biển Đêm Sâu + Polygon Tỉnh Nổi Khối 3D Phát Sáng (`news/data/japan_prefs.json.gz`)**: Đường bờ biển và ranh giới 47 tỉnh thành (`県境線`) sắc nét ngay trong `0.1s`.
>    - **Kéo Tỉnh Đè Trực Tiếp So Diện Tích / Tách Ghép Vùng Ở Giây `1.5s` (`layers[*].drag` + `"zoom_curve": "hook_slam"`)**: Ví dụ kéo nguyên tỉnh Iwate (`15,275km²`) trượt đè nuốt trọn cả thủ đô Tokyo + Kanagawa + Saitama + Chiba (`1都3県 = 13,565km²`), khóa `"locked": true` qua các cảnh tiếp theo không bao giờ nhảy giật lùi!
>    - **`0%` Ảnh Chụp Vuông Wikipedia (`photo` Bị Cấm Cứng Trong `chiri_problems`)**: Xóa sổ hoàn toàn kiểu thẻ ảnh chữ nhật `inset_photo_card` cũ che khuất bản đồ; thay `100%` bằng **Thẻ kính mờ `glass_cards` + Đường tuyến `routes`/`arrows` + Mặt cắt địa hình `cross_section` (đối chiếu `東京タワー 333m`)**.
>    - **Tiêu đề Đỉnh 2 Dòng `masthead` Tự Ẩn Sau Cảnh 1**: Mở thoáng toàn bộ bản đồ từ Cảnh 2 trở đi; phụ đề `60px` Trắng + Vàng `#ffe618` căn chính tâm `CHIRI_SAFE_CX = 540` (`x = 172..908 < 920`) nét `100%` từ Frame 0 + Seamless Loop cuối video.
> 2. **Nhịp Câu Ngắn Gãy Gọn Chuẩn Thuyết Minh Bản Đồ**: Câu gọn sắc (mục tiêu `<= 32` chữ, trần cứng `<= 46` chữ, bắt buộc `>= 2` câu phanh nhịp `<= 25` chữ trước khi chuyển lớp bản đồ / bung `glass_cards` hoặc `cross_section`), giọng `VOICEVOX:青山龍星` `1.15x` + BGM `chiri-pulse-discovery.mp3`.

---

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok Nhật đối chiếu | Link kênh | Kỷ lục View / Save | Tinh hoa áp dụng vào Kênh 14 (`style: "chiri"`, `scope: "japan"`) |
| --- | --- | --- | --- |
| **`@nekosukizugi`** *(47都道府県サイズ比較・地図の謎)* | https://www.tiktok.com/@nekosukizugi | `365.3K – 522.4K` views | Kéo polygon tỉnh trượt đè so kích thước thật trên nền vệ tinh tối ngay giây `1.5`, ẩn tiêu đề trên sau Cảnh 1, thẻ `frosted-glass` sạch sang (`0%` ảnh Wikipedia). |
| **`@moshimo_chizu`** *(海峡・地形断面ミステリー)* | https://www.tiktok.com/@moshimo_chizu | `299K – 372.7K` views | Dùng sơ đồ mặt cắt độ sâu đáy biển / độ cao núi `cross_section` so trực tiếp với Tháp Tokyo `333m`. |
| **`@naruhodo_chiri`** *(県境とインフラの地理雑学)* | https://www.tiktok.com/@naruhodo_chiri | `1.5M – 7.7M` views | Cuốn toàn bộ khán giả 47 tỉnh thành (kể cả 8 tỉnh không giáp biển `海なし県`) vào bình luận quê quán mình ở cuối bài. |

---

## 1. Thông Số Kỹ Thuật Khóa Cứng (`news/chiri.py` + `chiri_problems`)

| Hạng mục | Chuẩn khóa cứng `Cinema v5.0` |
| --- | --- |
| **Tài khoản & Khung** | `@inochi_no_ketsudan` · `"style": "chiri"` · `"kicker": "日本の地図ミステリー"` · `"chiri": {"theme": "nekosuki", "canvases": {..., "source": "gsi"}, "polygons": {...}}` · `"fx": {"motion": true, "depth": false, "text": true, "enhance": true}`. |
| **Cấm `photo` & Khóa `masthead`** | **`0` phần tử `"photo"`** trong mọi scene. `"masthead"` bắt buộc đúng **2 dòng, mỗi dòng `<= 17` chữ** (`x < 908`), tự tắt sau Cảnh 1. Không dùng ký tự emoji thô (`⚡/⚠`) trong nhãn bản đồ để tránh ô vuông tofu. |
| **Kịch bản, Giọng đọc & BGM** | `>= 7` cảnh (`100%` cảnh có `map` sống), `>= 14` câu gọn (mục tiêu `<= 32` chữ, trần cứng `<= 46` chữ, `>= 2` câu phanh `<= 25` chữ), `>= 3` số liệu địa lý thật, `100%` `"say"` thuần kana chuẩn địa danh NHK (`伊方町→いかたちょう`, `海釜→かいふ`, `豊予海峡→ほうよかいきょう`), tổng **`440 – 530` chữ (`550 – 670` mora) = `63 – 72s`**. `VOICEVOX:青山龍星` `speed: 1.15` (`line_pause: 0.18–0.20, scene_pause: 0.24–0.34`) + BGM `chiri-pulse-discovery.mp3` (`volume: 0.25–0.28`). |
| **Tường lửa Chống Đụng K11** | Kênh 14 độc quyền **Bản đồ Nội địa 47 Tỉnh thành, Eo biển, Đèo núi & Hạ tầng Nhật Bản** (`0%` bản đồ các nước Âu/Mỹ/Phi thuộc Kênh 11 `KENH-11-SEKAI-CHIRI`). Câu kết mở rộng cho cả 47 tỉnh thành (bao gồm 8 tỉnh nội lục `海なし県`). |

---

## 2. Mẫu JSON Kịch Bản Chuẩn `Cinema v5.0` (`style: "chiri"`, `scope: "japan"`)

```json
{
  "stage": "render",
  "issue": 514,
  "date": "2026-12-31",
  "title": "岩手県の広さは実は「1都3県」よりデカい！？東京・神奈川・埼玉・千葉が丸ごと入る衝撃のサイズ感",
  "source": "国土地理院 全国都道府県市区町村別面積調（岩手県 15,275km² ・ 1都3県合計 13,565km²）",
  "style": "chiri",
  "kicker": "日本の地図ミステリー",
  "masthead": "岩手県の広さは\n「1都3県」よりデカい？",
  "keywords": ["岩手県", "1都3県", "15,275", "3700万人"],
  "pace": { "speed": 1.15, "line_pause": 0.18, "scene_pause": 0.28 },
  "voice": 2.4,
  "fx": { "motion": true, "depth": false, "text": true, "enhance": true },
  "searches": [
    "music:file:stories/media/music/chiri-pulse-discovery.mp3"
  ],
  "music": { "pick": "1-1", "volume": 0.25 },
  "chiri": {
    "theme": "nekosuki",
    "canvases": {
      "east_japan": { "box": [137.8, 34.4, 143.0, 41.2], "z": 7, "source": "gsi" }
    },
    "polygons": {
      "iwate": { "pref": "岩手県", "color": "#f26b50" },
      "kanto4": { "prefs": ["東京都", "神奈川県", "埼玉県", "千葉県"], "color": "#3598eb" }
    }
  },
  "scenes": [
    {
      "map": {
        "canvas": "east_japan",
        "from": [140.4, 37.8, 540.0],
        "to": [139.85, 36.15, 310.0],
        "zoom_curve": "hook_slam",
        "layers": [
          { "poly": "kanto4", "fill": 182 },
          {
            "poly": "iwate",
            "fill": 196,
            "drag": { "from": [141.35, 39.6], "to": [139.82, 35.72], "span": [0.22, 0.78], "ghost": true }
          }
        ]
      },
      "lines": [
        {
          "text": "岩手県って、実は1都3県を合わせたより広いんです。",
          "say": "いわてけんって、じつはいっとさんけんをあわせたよりひろいんです。"
        }
      ]
    },
    {
      "map": {
        "canvas": "east_japan",
        "from": [139.85, 36.15, 310.0],
        "to": [139.82, 35.85, 235.0],
        "layers": [
          { "poly": "kanto4", "fill": 180 },
          {
            "poly": "iwate",
            "fill": 184,
            "drag": { "from": [141.35, 39.6], "to": [139.82, 35.72], "locked": true, "span": [0.0, 0.0], "ghost": false }
          }
        ],
        "glass_cards": [
          { "at": [139.78, 36.12], "offset": [-110, -210], "accent": "#f26b50", "title": "岩手県（たった1県）", "lines": ["15,275 km²"] },
          { "at": [139.95, 35.38], "offset": [95, 195], "accent": "#3598eb", "title": "1都3県の合計", "lines": ["13,565 km²"], "fade_in": 0.18 }
        ]
      },
      "lines": [
        {
          "text": "3700万人が暮らす首都圏4つが、丸ごと1県に収まります。",
          "say": "さんぜんななひゃくまんにんがくらすしゅとけんよっつが、まるごといっけんにおさまります。"
        }
      ]
    }
  ]
}
```

---

## 3. Ngân Hàng 30 Chủ Đề Kéo Tỉnh So Kích Thước Thật, Eo Biển Không Cầu & Bí Ẩn 47 Tỉnh Thành Nhật Bản

### Nhóm A — Kéo Polygon Tỉnh Đè So Diện Tích Thật Chuẩn `@nekosukizugi` (`True-Area Prefecture Drag` · `10` bài)
1. **岩手県の広さは「1都3県（東京・神奈川・埼玉・千葉）」を全部合わせたよりデカい！（15,275km² vs 13,565km²）**: Kéo nguyên tỉnh Iwate đè kín vùng thủ đô `3,700万人` sinh sống mà vẫn còn dư mép!
2. **北海道（83,424km²）を本州・九州に重ねると「九州7県＋四国4県」を丸ごと飲み込んでまだ余る怪物サイズ**: Kéo Hokkaido trượt xuống Tây Nhật Bản nuốt trọn cả Kyushu (`36,782km²`) lẫn Shikoku (`18,803km²`) và thêm nửa vùng Chūgoku.
3. **本州で2番目に広い「福島県（13,784km²）」を関西に重ねると大阪・京都・奈良・兵庫南部がすっぽり消える**: Vì sao dự báo thời tiết Fukushima phải chia thành 3 miền khí hậu khác hẳn nhau (`会津・中通り・浜通り`).
4. **長野県（13,561km²）を関東に重ねると「東京都6個分」＆隣接する県が日本最多の「8県」もある要塞地形**: Tô sáng 8 tỉnh vây quanh Nagano trên bản đồ vệ tinh.
5. **実は「岐阜県＋長野県」の2県だけで四国4県すべてを合わせた面積より遥かに広い内陸モンスター比較**: Kéo Shikoku đặt chồng lên vùng Chūbu để thấy độ khổng lồ của nóc nhà Nhật Bản.
6. **日本一小さい「香川県（1,877km²）」は北海道の「44分の1」…北海道の中に香川県が44個並ぶ衝撃**: Xếp polygon Kagawa lọt thỏm bên trong riêng một mình thị trấn/huyện ở Hokkaido (`足寄町` hay khu vực Tokachi).
7. **大阪府はかつて「日本一小さい都道府県」だった！1994年に関西空港の埋め立てで香川県を逆転した地図の奇跡**: Phóng sát vịnh Osaka soi phần đảo nhân tạo lấn biển giúp diện tích Osaka vượt qua Kagawa vài chục `km²`!
8. **東京都の本当の端っこは「南鳥島・沖ノ鳥島」…東京都の南北の長さは実は北海道〜沖縄より長い約2,000km**: Thu phóng bản đồ từ Shinjuku ra tận quần đảo Ogasawara và cực Đông/cực Nam Nhật Bản đều mang biển số `品川` của Tokyo!
9. **鹿児島県は南北「約600キロ」もあり、県庁から最南端・与論島までは「東京〜大阪」より遠い**: Kéo chiều dài tỉnh Kagoshima đặt lên tuyến Tokaido Shinkansen từ ga Tokyo vượt qua cả Shin-Osaka tới tận Okayama!
10. **面積は北海道の20分の1なのに「長崎県の海岸線（4,183km）」が北海道に匹敵する971島のリアス式迷宮**: So sánh chu vi bờ biển gấp khúc đáng kinh ngạc của Nagasaki với đường thẳng Tokyo–Bangkok.

### Nhóm B — Nghịch Lý Eo Biển Không Cầu, Hầm Ngầm & Hạ Tầng Lệch Tỉnh (`cross_section` · `10` bài)
11. **四国と九州は最短「たった14キロ」なのに、なぜ豊予海峡に橋も海底トンネルも1本もないのか？**: `cross_section` khe biển sâu `460m` (nuốt trọn Tháp Tokyo `333m`) do dòng chảy xiết `海釜（かいふ）` khoét rỗng + đứt gãy địa chất `中央構造線`.
12. **東京湾の入口「浦賀水道」はわずか7キロなのに、なぜ千葉と神奈川を直接つなぐ橋を架けないのか？**: `cross_section` hẻm vực ngầm `東京海底谷` sâu `500m+` ngay cửa vịnh + luồng `1日500隻` siêu tàu biển quốc tế không cột trụ nào chắn được.
13. **伊勢湾の入口はたった16キロなのに、なぜ愛知県と三重県（鳥羽）を結ぶ橋が存在しないのか？**: Đối chiếu tuyến phà `伊勢湾フェリー`, luồng tàu cảng Nagoya và vòng đường bộ qua Kuwana.
14. **明石海峡大橋はあるのに、淡路島の南端から和歌山へ渡る「紀淡海峡（11km）」で橋が途切れている理由**: Vòng khép kín giao thông vịnh Osaka bị bỏ ngỏ vì độ sâu đảo Tomogashima và bài toán ngân sách sau thời Bong Bóng.
15. **本州と北海道の間「津軽海峡」はなぜ橋ではなく水深140mの地下を掘る「53.85km青函トンネル」になったのか？**: `cross_section` độ sâu `140m` + hải lưu Tsugaru + bão băng mùa đông khiến mọi phương án cầu treo đều bất khả thi.
16. **なぜ本州と四国の間だけ「明石・瀬戸大橋・しまなみ海道」と巨大な橋を3本も架けたのか？**: Bản đồ cuộc chiến vận động hành lang lịch sử giữa 3 tuyến `神戸〜鳴門` · `児島〜坂出` · `尾道〜今治`.
17. **札幌市のすぐ中に空港（丘珠空港）があるのに、なぜみんな40キロ離れた「新千歳空港」を使うのか？**: So sánh chiều dài đường băng `1,500m` giữa khu dân cư vs đường băng kép `3,000m` chống bão tuyết tại Chitose.
18. **なぜ福岡市のど真ん中・博多駅から地下鉄で「たった5分（約2km）」の場所に巨大国際空港があるのか？**: Bản đồ sân bay Fukuoka nằm sát trung tâm thương mại và luật khống chế chiều cao toàn bộ cao ốc thành phố Fukuoka.
19. **名前は「東京」なのに千葉県にある施設だらけ…なぜ成田空港もディズニーも千葉に集まったのか？**: Bản đồ lấn biển vịnh Tokyo ở Urayasu và địa hình cao nguyên Shimōsa bằng phẳng cho sân bay quốc tế.
20. **琵琶湖は滋賀県の面積の「6分の1」…もし琵琶湖の水を抜いたら最深部（水深104m）は海面より低い！**: `cross_section` mặt nước hồ Biwa ở độ cao `+85m` nhưng đáy sâu `104m` ăn thủng xuống `-19m` dưới mực nước biển!

### Nhóm C — Bí Ẩn Ranh Giới 47 Tỉnh Thành, Quy Luật Loại Trừ & Vách Ngăn Lịch Sử (`10` bài)
21. **県名と県庁所在地が違う「19道県」を地図で塗ると、なぜ「九州7県だけゼロ（全員一致）」なのか？**: Giải mã quy tắc đặt tên theo `郡名` thời `廃藩置県` 1871 và dấu ấn các phiên thắng–thua trong Chiến tranh Boshin!
22. **なぜ日本は富士川と糸魚川を境目に、同じ国の中で電気の周波数が「50Hzと60Hz」に真っ二つなのか？**: Bản đồ ranh giới năng lượng độc nhất thế giới bắt nguồn từ máy phát điện Đức (Tokyo) vs máy phát điện Mỹ (Osaka) thời Minh Trị.
23. **ほぼ東京に食い込んでいるのに埼玉県（和光・新座）、ほぼ神奈川なのに東京都（町田）のギザギザ県境の謎**: Dòng sông cổ đổi dòng và cuộc sáp nhập nguồn nước Tama thời Minh Trị vẽ nên biên giới cài răng lược vùng Kanto.
24. **千葉県は実はほぼ「巨大な島」だった！？東京湾・江戸川・利根川に360度ぐるりと水で囲まれた衝撃の地図**: Tô sáng đường nước khép kín `100%` bao quanh toàn bộ tỉnh Chiba từ sau công trình nắn dòng sông Tonegawa thời Edo!
25. **広島県と愛媛県は海を隔てているのに、瀬戸内海の小島「瓢箪島」のど真ん中に陸続きの県境が引かれている謎**: Hòn đảo nhỏ như quả bầu bị chia nửa Bắc thuộc Hiroshima, nửa Nam thuộc Ehime.
26. **47都道府県で海に面している39都道府県のうち、唯一「離島が1つも存在しない県」はどこ？**: Trò chơi loại trừ trực tiếp từng tỉnh ven biển trên bản đồ vệ tinh cho tới đáp án duy nhất!
27. **兵庫県が「日本の縮図」と呼ばれる理由…日本海と瀬戸内海の2つの海に面し「旧5カ国」を合体させた巨大県**: Tô 5 màu rõ nét 5 xứ cổ (`摂津・播磨・但馬・丹波・淡路`) được ghép lại để nuôi siêu cảng quốc tế Kobe.
28. **北海道が実は明治時代に「函館県・札幌県・根室県」の3県に分割されていた知られざる4年間（1882–1886）**: Phục dựng đường ranh giới 3 tỉnh cổ trên bản đồ vệ tinh Hokkaido và lý do phải gộp lại thành `北海道庁`.
29. **沖縄・与那国島から東京までは約2,000kmあるのに、隣の台湾までは「たった111km」しか離れていない国境の現実**: Kéo vòng tròn bán kính `111km` (ngang khoảng cách Tokyo – Atami!) từ cực Tây Nhật Bản chạm thẳng bờ biển Đài Loan.
30. **同じ緯度なのに「新潟の豪雪」と「東京のカラッとした冬晴れ」を真っ二つに分ける標高2,000m越後山脈の壁**: `cross_section` luồng gió mùa Tây Bắc hút hơi ẩm biển Nhật Bản trút sạch tuyết lên sườn núi trước khi tràn xuống đồng bằng Kanto khô ráo.
