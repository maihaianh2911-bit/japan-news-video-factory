# KÊNH 11 (`style: "chiri"`, `scope: "world"` — `Cinema v5.0`) — Bí Ẩn Bản Đồ Thế Giới, Ảo Giác Mercator (Kéo Nhật Bản Đè Châu Âu/Mỹ Tỷ Lệ Cầu Thật) & Eo Biển Địa Chính Trị (`世界の地図ミステリー`)

> [!IMPORTANT]
> **Trạng thái Khóa Cứng `Cinema v5.0` (`29/12/2026` — `KENH-11-SEKAI-CHIRI` · Chuẩn `@nekosukizugi` World Map · Kéo Polygon Tỷ Lệ Cầu Thật `Geodesic Equal-Area` + `250` Quốc Kỳ Offline `world_flags.zip` · `0%` Ảnh Vuông Wikipedia Che Bản Đồ):**
> 1. **Đại tu 100% từ khung tàu xe cũ (`tabi`) sang Bản Đồ Vệ Tinh Thế Giới Đêm Sâu (`news/chiri.py`, `chiri.scope: "world"`, `chiri.theme: "nekosuki"`)**:
>    - **Dữ liệu Vector & Quốc Kỳ Offline `100%` Chính Xác**: Tích hợp trực tiếp `news/data/world_countries.json.gz` (ranh giới toàn cầu Natural Earth 50m) + `news/data/world_flags.zip` (**250 quốc kỳ ISO chính chủ & cờ quốc tế `EU / UN`** gắn sắc nét ngay trên nhãn bản đồ `map_labels[*].flag` lẫn thẻ kính mờ `glass_cards[*].flag / flags / line_flags`) trên nền vệ tinh tối Esri + đại dương đêm sâu.
>    - **Kéo Quốc Gia Đè So Diện Tích Tỷ Lệ Mặt Cầu Thật (`Spherical Geodesic Equal-Area Drag`)**: Đập tan ảo giác bản đồ phẳng Mercator bằng hiệu ứng kéo polygon quần đảo Nhật Bản (`37.8万km²`, dài `3,000km`) trượt mượt đè lên châu Âu (từ London tới Rome), bờ Đông nước Mỹ hay châu Phi ở **đúng tỷ lệ diện tích cầu thật**, khóa `"locked": true` qua các cú cắt cảnh (`0.0px` giật lùi về Frame 0!).
>    - **`0%` Ảnh Chụp Vuông Wikipedia (`photo` Bị Cấm Cứng)**: Toàn bộ thông tin diện tích, khoảng cách, tuyến hàng hải và độ sâu eo biển hiển thị trực tiếp bằng **Polygon 3D phát sáng + Đường tuyến `routes`/`arrows` + Thẻ kính mờ `glass_cards` gắn Quốc kỳ + Mặt cắt `cross_section`**. Tiêu đề đỉnh 2 dòng `masthead` tự ẩn sạch sau Cảnh 1 để nhường `100%` màn hình cho bản đồ thế giới.
> 2. **Nhịp Câu Ngắn Gãy Gọn Chuẩn Giải Mã Bản Đồ (`<= 32` Chữ Mục Tiêu · Trần Cứng `<= 46` Chữ)**:
>    - Ưu tiên các câu ngắn đanh `14 – 32` chữ (`>= 2` câu phanh nhịp `<= 25` chữ trước khi kéo polygon hoặc bật `glass_cards`), giọng `VOICEVOX:青山龍星` `1.15x` + BGM `chiri-pulse-discovery.mp3` (`Presence Mix`).

---

## 📌 Kênh TikTok Viral Đối Chiếu (Lưu Để Rà Lại)

| Kênh TikTok Nhật đối chiếu | Link kênh | Kỷ lục View / Save | Tinh hoa áp dụng vào Kênh 11 (`style: "chiri"`, `scope: "world"`) |
| --- | --- | --- | --- |
| **`@nekosukizugi`** *(世界地図と日本の本当のサイズ)* | https://www.tiktok.com/@nekosukizugi | `522.4K` views | Nền vệ tinh đêm tối + kéo polygon Nhật Bản / quốc gia trượt trực tiếp đè lên lục địa khác ở giây `1.5`, ẩn tiêu đề đỉnh sau Cảnh 1, thẻ kính mờ `frosted-glass` sạch sang. |
| **`@naruhodo_chiri`** *(世界の海峡・国境ミステリー)* | https://www.tiktok.com/@naruhodo_chiri | `1.5M – 7.7M` views | Giải mã các eo biển yết hầu (`ホルムズ・マラッカ・パナマ・スエズ`) và biên giới kỳ dị bằng con số km/km² trực diện + quốc kỳ nhận diện trong `0.1s`. |
| **`@moshimo_chizu`** *(断面図と地理パラドックス)* | https://www.tiktok.com/@moshimo_chizu | `372.7K` views | Mặt cắt độ sâu `cross_section` giải thích vì sao eo biển chỉ rộng `14km` giữa hai lục địa vẫn không có một cây cầu nào. |

---

## 1. Thông Số Kỹ Thuật Khóa Cứng (`news/chiri.py` + `chiri_problems`)

| Hạng mục | Chuẩn khóa cứng `Cinema v5.0` |
| --- | --- |
| **Khung & Khai báo `chiri`** | `"style": "chiri"` · `"kicker"`: **`世界の地図ミステリー`** hoặc **`地政学ミステリー`** · `"chiri": {"scope": "world", "theme": "nekosuki", "canvases": {..., "source": "esri"}, "polygons": {...}}` · `"fx": {"motion": true, "depth": false, "text": true, "enhance": true}`. |
| **Quốc kỳ `250` nước (`world_flags.zip`)** | Hỗ trợ mọi mã ISO-2 / ISO-3 hoặc tên Nhật tự động (`"flag": "JP"`, `"flags": ["JP", "GB"]`, `"line_flags": ["DE", "GB"]`) trên cả `map_labels` (nhãn ghim trên lãnh thổ nền) lẫn `glass_cards` (thẻ kính mờ so sánh số liệu). |
| **Cấm `photo` & Khóa `masthead`** | **`0` phần tử `"photo"`** trong mọi scene (`chiri_problems` chặn cứng mọi popup ảnh vuông che bản đồ). `"masthead"` bắt buộc đúng **2 dòng, mỗi dòng `<= 17` chữ** (`x < 908`), tự tắt sau Cảnh 1. |
| **Kéo Polygon (`drag`) không giật** | Cảnh 1 kéo từ vị trí A sang vị trí B (`"span": [0.08, 0.86]`); các cảnh tiếp theo giữ nguyên vị trí đã đè bằng `"drag": {"from": [lon0, lat0], "to": [lon1, lat1], "rotate": deg, "locked": true, "span": [0.0, 0.0], "ghost": false}`. |
| **Kịch bản, Giọng đọc & BGM** | `>= 7` cảnh (`100%` cảnh có `map`), `>= 14` câu gọn (mục tiêu `<= 32` chữ, trần cứng `<= 46` chữ, `>= 2` câu phanh `<= 25` chữ), `>= 3` số liệu địa lý thật, tổng **`440 – 530` chữ (`550 – 670` mora `"say"` thuần kana) = `63 – 72s`**. `VOICEVOX:青山龍星` `speed: 1.15` (`line_pause: 0.18–0.20, scene_pause: 0.24–0.34`) + BGM `chiri-pulse-discovery.mp3` (`volume: 0.26–0.28`). |

---

## 2. Mẫu JSON Kịch Bản Chuẩn `Cinema v5.0` (`style: "chiri"`, `scope: "world"`)

```json
{
  "stage": "render",
  "issue": 511,
  "date": "2026-12-31",
  "title": "世界地図の錯覚！小さく見える日本列島をヨーロッパに重ねるとロンドンからローマまで丸ごと飲み込む衝撃サイズ",
  "source": "国土地理院・Natural Earth 地球球面面積統計（日本 37.8万km²・全長約3,000km ／ ドイツ 35.7万km² ／ 英国 24.2万km²）",
  "style": "chiri",
  "kicker": "世界の地図ミステリー",
  "masthead": "世界地図では小さく見える日本\nヨーロッパに重ねると？",
  "keywords": ["日本", "ヨーロッパ", "ロンドン", "ローマ", "3000キロ", "37万8000平方キロ"],
  "pace": { "speed": 1.15, "line_pause": 0.18, "scene_pause": 0.28 },
  "voice": 2.4,
  "fx": { "motion": true, "depth": false, "text": true, "enhance": true },
  "searches": [
    "music:file:stories/media/music/chiri-pulse-discovery.mp3"
  ],
  "music": { "pick": "1-1", "volume": 0.28 },
  "chiri": {
    "scope": "world",
    "theme": "nekosuki",
    "canvases": {
      "europe": { "box": [-20.0, 20.0, 40.0, 67.0], "z": 6, "source": "esri" }
    },
    "polygons": {
      "japan": { "country": "JPN", "bbox": [127.0, 26.0, 146.2, 45.8], "color": "#f43f5e" },
      "germany": { "country": "DEU", "color": "#38bdf8" },
      "uk": { "country": "GBR", "bbox": [-9.0, 49.5, 2.5, 61.2], "color": "#38bdf8" }
    }
  },
  "scenes": [
    {
      "map": {
        "canvas": "europe",
        "from": [12.5, 46.8, 2950.0],
        "to": [6.8, 47.2, 2450.0],
        "zoom_curve": "smooth",
        "map_labels": [
          { "at": [-3.2, 55.1], "flag": "GB", "text": "イギリス" },
          { "at": [0.4, 46.4], "flag": "FR", "text": "フランス" },
          { "at": [11.0, 51.8], "flag": "DE", "text": "ドイツ" },
          { "at": [15.0, 41.0], "flag": "IT", "text": "イタリア" }
        ],
        "layers": [
          {
            "poly": "japan",
            "fill": 200,
            "drag": {
              "from": [20.5, 45.6],
              "to": [6.8, 47.2],
              "src_ref": [137.5, 37.2],
              "rotate": -67.0,
              "span": [0.08, 0.86],
              "ghost": false
            }
          }
        ]
      },
      "lines": [
        {
          "text": "世界地図で小さく見える日本を、ヨーロッパに重ねてみましょう。",
          "say": "せかいちずでちいさくみえるにほんを、ヨーロッパにかさねてみましょう。"
        }
      ]
    },
    {
      "map": {
        "canvas": "europe",
        "from": [6.8, 47.2, 2450.0],
        "to": [6.0, 48.2, 1960.0],
        "layers": [
          { "poly": "germany", "fill": 162 },
          { "poly": "uk", "fill": 152 },
          {
            "poly": "japan",
            "fill": 188,
            "drag": { "from": [137.5, 37.2], "to": [6.8, 47.2], "rotate": -67.0, "locked": true, "span": [0.0, 0.0], "ghost": false }
          }
        ],
        "glass_cards": [
          {
            "at": [10.4, 51.3],
            "offset": [116, -170],
            "accent": "#38bdf8",
            "flags": ["DE", "GB"],
            "title": "欧州の大国と比較",
            "lines": ["ドイツ 35.7万km²", "英国 24.2万km²"]
          },
          {
            "at": [7.2, 46.6],
            "offset": [-120, 188],
            "accent": "#f43f5e",
            "flag": "JP",
            "title": "日本の面積 37.8万km²",
            "lines": ["ドイツや英国より広い"],
            "fade_in": 0.14
          }
        ]
      },
      "lines": [
        {
          "text": "全長は約3000キロ。実はドイツやイギリスより広い大国なのです。",
          "say": "ぜんちょうはやくさんぜんキロ。じつはドイツやイギリスよりひろいたいこくなのです。"
        }
      ]
    }
  ]
}
```

---

## 3. Ngân Hàng 30 Chủ Đề Ảo Giác Bản Đồ Thế Giới (Mercator True-Size), Eo Biển Sinh Tử & Biên Giới Kỳ Dị

### Nhóm A — Ảo Giác Mercator & Kéo Polygon So Diện Tích Cầu Thật (`True-Size Drag` · `10` bài)
1. **世界地図では小さく見える日本をヨーロッパに重ねると？（ロンドン〜ローマ3000km縦断）**: Kéo quần đảo Nhật Bản đặt lên châu Âu — Hokkaido ở Anh, Honshu cắt ngang Pháp và dãy Alps, Kyushu chạm tận Rome (`37.8万km²` rộng hơn cả Đức `35.7万km²` và Anh `24.2万km²`).
2. **日本列島をアメリカ東海岸に重ねるとニューヨークからフロリダ先端まで丸ごと届く衝撃**: Đặt Wakkanai tại biên giới Canada/Maine thì Okinawa vươn quá cả Miami xuống vùng biển Cuba!
3. **世界地図でアフリカ並みに見える「グリーンランド」、赤道に引きずり下ろすと実は14分の1しかない**: Cú sốc phóng đại vĩ độ cao lớn nhất của phép chiếu Mercator (`グリーンランド 216万km²` vs `アフリカ大陸 3,037万km²`, bé hơn cả 1 nước CHDC Congo!).
4. **ロシアは本当にアフリカより広いのか？赤道に重ねると見えてくる「横長大国の本当の大きさ」**: Trên bản đồ tường lớp học Nga trông gấp đôi châu Phi, nhưng kéo xuống xích đạo thì diện tích Nga (`1,710万km²`) chỉ bằng hơn một nửa châu Phi.
5. **実は「チリ」をヨーロッパに重ねるとノルウェー北端からアフリカ・サハラ砂漠まで突き抜ける（全長4,300km）**: Quốc gia hẹp ngang trung bình chỉ `175km` nhưng dài hơn cả bề ngang lục địa châu Âu!
6. **インドネシアをアメリカ本土に重ねるとサンフランシスコからニューヨークのさらに先まで超える（東西5,100km）**: Người Nhật tưởng Indonesia là cụm đảo nhỏ Đông Nam Á, nhưng kéo lên Bắc Mỹ mới thấy sải cánh rộng hơn cả Hợp chúng quốc Hoa Kỳ.
7. **ブラジル1国だけで「アメリカ本土48州」より広いって本当？南米の怪物サイズ検証**: Kéo Brazil (`851万km²`) đè lên lục địa Mỹ trừ Alaska để thấy quy mô khổng lồ của rừng Amazon.
8. **日本の排他的経済水域（EEZ 447万km²）を地図に塗ると「世界第6位の海洋大国」になる真実**: Diện tích đất liền đứng thứ 61 thế giới, nhưng bật biên giới biển `EEZ` lên rồi kéo đè lên toàn bộ Liên minh châu Âu `EU` (`423万km²`) thì vùng biển Nhật Bản còn rộng hơn cả EU!
9. **イギリス（24.2万km²）を日本に重ねると「本州1つ（22.8万km²）」とほぼ同じサイズだった**: So sánh đối xứng hai đảo quốc từng định hình lịch sử thế giới về diện tích, vĩ độ (London nằm cao hơn cả cực Bắc Wakkanai của Hokkaido!) và dòng hải lưu ấm.
10. **オーストラリアをヨーロッパに重ねるとリスボンからモスクワまで大陸が丸ごと消える（769万km²）**: Vì nằm trơ trọi ở Nam bán cầu nên trông như một hòn đảo, nhưng kéo lên Bắc bán cầu mới thấy ngang ngửa cả châu Âu.

### Nhóm B — Các Eo Biển Yết Hầu Cầm Mạch Máu Dầu Mỏ & Thương Mại Toàn Cầu (`10` bài)
11. **日本の石油タンカーの8割が通る「ホルムズ海峡」…実は航行できる幅がたった3キロしかない理由**: Bề rộng eo biển `33km` nhưng luồng nước sâu cho siêu tàu dầu đi qua chỉ gồm 2 làn rộng `3km` nằm sát hải phận Iran và Oman!
12. **ヨーロッパとアフリカは「たった14キロ」しか離れていないのに、なぜジブラルタル海峡に橋が1本もないのか？**: Dùng `cross_section` phơi bày độ sâu `900m` (gấp gần 3 lần Tháp Tokyo `333m`!) + hai dòng hải lưu ngược chiều tầng mặt và tầng đáy.
13. **アメリカとロシアは実は「わずか3.8キロ」の隣国だった！昨日と明日が並ぶベーリング海峡・ダイオミード諸島**: Hai hòn đảo thuộc Mỹ và Nga nhìn thấy nhau bằng mắt thường nhưng chênh nhau đúng `21時間` qua Đường đổi ngày quốc tế!
14. **もし「マラッカ海峡」が封鎖されたら日本まで何千キロ遠回りになるのか？最狭部2.8kmのシーレーン**: Vẽ trực tiếp đường vòng qua eo biển Sunda/Lombok dài thêm `1,600km` và tác động tức thì tới giá xăng điện tại Nhật.
15. **大西洋と太平洋をつなぐ「パナマ運河」はなぜ海面を掘らず、船をエレベーターのように標高26mの山上湖へ持ち上げるのか？**: Mặt cắt `cross_section` hồ Gatun cao `26m` trên mực nước biển và nghịch lý đầu Thái Bình Dương lại nằm ở **phía Đông** của đầu Đại Tây Dương!
16. **スエズ運河（幅わずか200m）で日本の大型船1隻が座礁しただけで世界貿易が1日1兆円止まった地図の急所**: Phóng từ bản đồ Á–Âu vào điểm thắt cổ chai không có âu thuyền nối Biển Đỏ với Địa Trung Hải, so với hành trình vòng mũi Hảo Vọng thêm `9,000km`.
17. **黒海の出口をたった幅700メートルで握るトルコ「ボスポラス海峡」の地政学パワー**: Thành phố duy nhất trên thế giới nằm vắt ngang 2 châu lục Á–Âu (Istanbul) và chiếc khóa chặn toàn bộ hạm đội Biển Đen.
18. **北極の氷が溶けると日本〜ヨーロッパ航路が「4割短縮」される？北極海航路の衝撃ルート比較**: So sánh tuyến truyền thống qua Malacca – Suez (`21,000km`) với tuyến Bắc Băng Dương (`12,800km`) biến Hokkaido thành cửa ngõ châu Âu.
19. **紅海の出口「バブ・エル・マンデブ海峡（涙の門）」幅26kmが封鎖されるとスエズ運河が無意味になる理由**: Hai nút thắt đầu–cuối của Biển Đỏ kẹp chặt tuyến vận tải Á–Âu như thế nào.
20. **南米最南端「ドレーク海峡」になぜ船乗りたちがパナマ運河ができるまで命を落としたのか（幅800kmの暴風圏）**: Vĩ độ `60° Nam` không có bất kỳ lục địa nào chắn gió vòng quanh địa cầu tạo ra sóng cao `15m`.

### Nhóm C — Biên Giới Kỳ Dị, Vùng Lãnh Thổ Nghịch Lý & Ảo Giác Phương Hướng (`10` bài)
21. **フランスと一番長い国境を接している国はドイツでもスペインでもなく「ブラジル（730km）」という地図のバグ**: Vùng lãnh thổ hải ngoại Guyane thuộc Pháp (`フランス領ギアナ` dùng đồng Euro, thuộc EU!) nằm ngay tại Nam Mỹ.
22. **なぜアフリカとアメリカの国境は「定規で引いたような真っ直ぐな直線」だらけなのか？**: Phóng vệ tinh thấy sông núi bị cắt ngang không thương tiếc từ Hội nghị Berlin 1884 và vĩ tuyến `49° Bắc` Mỹ–Canada dài `2,000km`.
23. **日本とヨーロッパの間には「たった1国（ロシアまたはノルウェー経由）」しか挟まっていない陸上地図の驚き**: Từ biên giới Bắc Triều Tiên tới biên giới Na Uy ở Bắc Âu chỉ đi qua duy nhất lãnh thổ 1 quốc gia là Nga!
24. **ベルギーとオランダの街を真っ二つに引き裂く世界一複雑な飛び地「バールレ」…家の中の玄関で国が変わる理由**: Đường biên giới chạy xuyên qua quán cà phê và phòng khách, quy định quốc tịch ngôi nhà bằng vị trí cánh cửa chính.
25. **なぜカナダの人口の半分以上は「アメリカのシアトルやミネソタより南」に住んでいるのか？**: Kéo vĩ tuyến `49° Bắc` cắt qua bán đảo Ontario cực Nam (`緯度42°`, ngang với tỉnh Aomori/Hakodate của Nhật!) nơi Toronto và Ottawa tọa lạc.
26. **東京からニューヨークへ飛ぶ飛行機が太平洋の真ん中ではなく「アラスカ上空」を通る大圏航路の秘密**: Trên bản đồ phẳng đường vòng lên cực Bắc trông cong vèo, nhưng trên mặt cầu Trái Đất đó lại là đường thẳng ngắn nhất tiết kiệm `2,000km`!
27. **国の中に「もう1つの独立国」が丸ごと入っている世界の3カ国（バチカン・サンマリノ・レソト）**: Vì sao vương quốc trên mây Lesotho (`標高1,400m+`) nằm lọt thỏm `360度` bên trong Nam Phi mà không bị sáp nhập?
28. **ロシアの本土から切り離されてポーランドとリトアニアの真ん中に浮かぶ軍事飛び地「カリーニングラード」**: Mảnh đất từng là Königsberg của Phổ nằm kẹp giữa lòng NATO bên bờ biển Baltic không nối liền một mét đất nào với Moscow.
29. **アラスカはなぜロシアではなくアメリカの領土なのか？たった「11億円（720万ドル）」で売られた世紀の買い物**: Nhìn từ bản đồ Bắc Thái Bình Dương nếu Nga vẫn giữ Alaska thì Mỹ bị kẹp từ hai phía như thế nào, và mỏ vàng/dầu mỏ gấp hàng nghìn lần giá mua năm 1867.
30. **実は「南米大陸のほぼ全体」はアメリカのニューヨークより東側にあるという経度の錯覚**: Kẻ thẳng đường kinh tuyến `74° Tây` từ New York xuống phía Nam — nó đi sát bờ biển Thái Bình Dương của Peru/Chile, nghĩa là gần như cả Nam Mỹ nằm lệch hẳn về phía Đông Bắc Mỹ!
