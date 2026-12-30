# KÊNH 8 (`Long-01` · `style: "rekishi"`, `theme: "nihonshi"` — `Cinema v5.0`) — Phim Tài Liệu Lịch Sử Nhật Bản Khổ Ngang `16:9` (`8分でわかる日本史` · `1920×1080` · `7.5 – 8.5 Phút`)

> [!IMPORTANT]
> **Trạng thái Khóa Cứng `Cinema v5.0` (`29/12/2026` — `KENH-LONG-01-NIHONSHI` · Phim Tài Liệu `16:9` `1920×1080 @ 30fps` · Bảng Màu Mực Tàu – Chu Sa – Vàng Cổ · `1` Cú Trượt Camera `+30%` Liền Mạch/Ảnh + Bản Đồ Chiến Địa Nổi 3D GSI DEM Kèm Cờ Quốc Gia/Phe Phái `JP / MAKOTO / KINKI` + Phụ Đề Furigana `ルビ` + Bìa Dọc `9:16` Chân Dung Cận Mặt):**
> 1. **Định dạng Điện Ảnh Khổ Ngang `16:9` (`1920×1080 @ 30fps`, Thời lượng vàng `7.5 – 8.5 phút`)**:
>    - Tối ưu đồng thời cho **TikTok Long-Form Landscape Fullscreen (`16:9` nút xoay ngang chuẩn phim tài liệu Nhật)** và **YouTube Documentary**, tự động xuất song song **Bìa dọc `9:16` (`1080×1920` `cover_9x16.png` — bắt buộc cận mặt nhân vật lịch sử nhận ra ngay kiểu poster Netflix History)** và **Thumbnail ngang `16:9` (`1920×1080` `cover_16x9.png`)**.
> 2. **Bảng Màu & Ngôn Ngữ Thị Giác `theme: "nihonshi"` (`news/rekishi.py`)**:
>    - **Palette**: Nền Đen Mực Tàu `Deep Sumi-Black #0B0A0A` · Điểm nhấn Đỏ Chu Sa `Vermilion #D63826` · Vàng Cổ `Antique Gold #D8B15B` · Chữ Trắng Ngà `Warm Ivory #F7F3EA` · Series Eyebrow: **`8分でわかる日本史`**.
>    - **1 Cú Trượt Camera `+30%` Liền Mạch Không Gãy Cho Mỗi Bức Ảnh (`1 Unbroken Bold +30% Camera Glide per Photo`)**: Đã khóa bỏ hoàn toàn `angle_stage` double-zoom giữa chừng và bóng mờ ghost crossfade; mỗi bức ảnh cổ/tranh Nishiki-e/tư liệu thật chạy đúng **1 cú trượt float32 `cv2.warpAffine` (`+30%..+45%` zoom/pan) mượt liền mạch từ đầu tới cuối shot** kèm bụi sáng/tàn lửa lịch sử tinh tế.
>    - **`2 – 3` Bản Đồ Địa Hình Chiến Địa 3D Nổi Khối (`立体地形図`, `rekishi.kind: "map"`, `region: "japan"`)**: Dựng trực tiếp từ dữ liệu độ cao số **GSI DEM (`国土地理院 数値標高モデル`)** + đổ bóng đồi núi đa hướng Lambertian + nghiêng phối cảnh sa bàn 3D sống động (`zoom_from/to`, `tilt_from/to`) + mũi tên tiến quân phát sáng + **huy hiệu cờ quốc gia & cờ phe phái lịch sử (`JP`, `MAKOTO` 誠の旗, `KINKI` 錦の御旗, `US`, `RU`, `GB`...)** trên cả dấu niên đại góc trên–phải (`stamp_flag`) lẫn thẻ chiến thuật kính mờ (`callouts[*].flag / flags`).
>    - **Phụ Đề Shippori Mincho Có Chữ Furigana `ルビ` Trên Đỉnh**: Đặt trong thanh kính tối điện ảnh dưới đáy (`100%` độ tương phản tức thì, `0px` nảy dọc, giữ liền mạch qua nhịp thở ngắn giữa hai câu).
> 3. **Giọng Đọc Người Thật & Cấu Trúc 5 Hồi Chuẩn NHK Taiga / `歴史秘話ヒストリア`**:
>    - **`aivis:阿井田 茂/Calm` (Mẫu 1)** — giọng nam trung niên trầm ấm truyền cảm nhịp phóng sự **`~360 chữ/phút`** (`pace: {"speed": 1.10, "line_pause": 0.28, "scene_pause": 0.08}`), tổng **`2,700 – 3,100` chữ = `7.5 – 8.5 phút`**.

---

## 1. Thông Số Kỹ Thuật Khóa Cứng (`news/rekishi.py` — `theme: "nihonshi"`)

| Hạng mục | Chuẩn khóa cứng `Cinema v5.0` |
| --- | --- |
| **Style & Theme** | `"style": "rekishi"` · `"speaker": "aivis:阿井田 茂/Calm"` (mặc định Mẫu 1) · `"rekishi": {"theme": "nihonshi", "series": "8分でわかる日本史", ...}` |
| **Khung hình & Bìa tự động** | Video `1920×1080` (`16:9 @ 30fps`) · Tự xuất `cover_9x16.png` (`1080×1920` — **bắt buộc trỏ vào ảnh chân dung cận mặt con người** qua `cover_9x16.scene_index / photo_index / focus / zoom`) & `cover_16x9.png` (`1920×1080`). |
| **3 Loại Scene (`rekishi.kind`)** | 1. **`"hook"`** (`0.0s – ~7s`): Chân dung/tư liệu mở màn + đại tiêu đề nghịch lý (`hook_headline`, `hook_highlights`, `hook_sub`).<br>2. **`"archive"`**: Mở bằng thẻ chương `1.5–1.8s` (`chapter`: `"第一章".."第五章"`, `chapter_title`, `chapter_sub` kèm tiếng chuông âm hưởng nhẹ) → chuỗi ảnh tư liệu thật/Nishiki-e (`1` cú trượt `+30%` liền mạch/ảnh) + dấu niên đại góc phải `stamp` kèm cờ `stamp_flag` + `credit`.<br>3. **`"map"`** (`2 – 3` cảnh/bài): Sa bàn địa hình 3D GSI DEM (`region: "japan"`, `box: [lon1, lat1, lon2, lat2]`, `routes`, `arrows`, `lines`, `pulses`, `callouts` gắn `flag`/`flags`). |
| **Phụ đề Furigana (`ruby`)** | Mỗi dòng `lines` khai báo `"text"`, `"ruby"` (cú pháp `"新選組[しんせんぐみ]は..."` — tự fallback qua từ điển `AUTO_RUBY_DICT` nếu lược bớt) và `"say"` thuần kana. |
| **Nhịp độ & Thời lượng `7.5–8.5m`** | `pace: {"speed": 1.10, "line_pause": 0.28, "scene_pause": 0.08}` (`~360 chars/min`) · Tổng **`2,700 – 3,100` chữ** chia làm **Hook + 5 Chương (`第一章` → `第五章`)** · `45 – 65` bức ảnh tư liệu/bản vẽ lịch sử độ phân giải cao + `2 – 3` bản đồ 3D DEM. |

---

## 2. Cấu Trúc Kịch Bản Tài Liệu 5 Hồi (`2,700 – 3,100` Chữ = `7.5 – 8.5 Phút`)

1. **導入 (`Hook`, `0:00 – 0:25`, `~140` chữ)**: Nổ ngay câu hỏi nghịch lý lịch sử lớn nhất (*"Vì sao đội kiếm khách mạnh nhất Bakumatsu lại tan rã chỉ sau 6 năm?"*, *"Vì sao Hải quân Nhật biết trước sẽ thua Mỹ sau 2 năm vẫn bước vào Trân Châu Cảng?"*) trên chân dung thật của nhân vật trung tâm.
2. **第一章 — 時代背景と台頭 (`0:25 – 2:05`, `~560` chữ)**: Bối cảnh khủng hoảng của thời đại và sự trỗi dậy của nhân vật/lực lượng chính qua những chi tiết đời thực sắc nét.
3. **第二章 — 絶頂と転換点 (`2:05 – 3:50`, `~600` chữ + `立体地図 #1`)**: Đỉnh cao quyền lực và biến cố bước ngoặt đầu tiên — bung **Bản đồ 3D GSI DEM số 1** giải thích trực quan địa hình hẻm núi, eo biển hoặc thế bao vây chiến lược.
4. **第三章 — 崩壊の歯車・新旧激突 (`3:50 – 5:35`, `~620` chữ + `立体地図 #2`)**: Xung đột giữa hai thời đại (kiếm thuật vs đại bác Armstrong; kỵ binh Takeda vs súng hỏa mai Oda; chiến thuật tàu sân bay vs radar công nghiệp) trên **Bản đồ 3D GSI DEM số 2**.
5. **第四章 — 運命の最終決戦 (`5:35 – 7:05`, `~540` chữ)**: Khoảnh khắc định mệnh cuối cùng, lời nói/bức thư thật để lại trong sử liệu (không hư cấu ủy mị, giữ đúng khí chất sử học NHK).
6. **第五章 — 歴史が遺したもの (`7:05 – 8:05`, `~420` chữ)**: Hệ quả lịch sử định hình nước Nhật hiện đại và dư âm khép lại bộ phim.

---

## 3. Mẫu JSON Kịch Bản Chuẩn `Cinema v5.0` (`style: "rekishi"`, `theme: "nihonshi"`)

```json
{
  "stage": "render",
  "style": "rekishi",
  "speaker": "",
  "title": "新選組 — 最強の剣客集団は、なぜたった6年で散ったのか（1863–1869）",
  "masthead": "新選組",
  "kicker": "幕末日本史",
  "date": "2026-12-31",
  "source": "国立国会図書館デジタルコレクション・箱館戦争史料",
  "voice": 2.4,
  "pace": { "speed": 1.14, "line_pause": 0.28, "scene_pause": 0.08 },
  "fx": { "face": true },
  "keywords": ["新選組", "土方歳三", "近藤勇", "鳥羽・伏見", "最新大砲"],
  "rekishi": {
    "theme": "nihonshi",
    "series": "8分でわかる日本史",
    "topic": "新選組",
    "years": "1863–1869",
    "hook_headline": "最強の剣客集団は、\nなぜたった6年で散ったのか",
    "hook_highlights": ["最強の剣客集団", "なぜたった6年"],
    "hook_sub": "副長・土方歳三（1868年・箱館にて撮影）",
    "cover_9x16": {
      "scene_index": 0,
      "photo_index": 0,
      "focus": [0.50, 0.29],
      "zoom": 1.08,
      "series": "8分でわかる日本史",
      "years": "1863 – 1869",
      "kicker": "幕末最強の剣客集団",
      "title": "新選組",
      "hook": "最強の剣客集団は、\nなぜ「たった6年」で散ったのか",
      "highlights": ["「たった6年」", "最強の剣客集団"],
      "portrait_label": "副長・土方歳三（箱館戦争時の古写真）"
    }
  },
  "searches": [
    "jps:土方歳三",
    "jps:近藤勇",
    "wiki:鳥羽・伏見の戦い",
    "music:file:stories/media/music/satie-gnossienne-1.ogg"
  ],
  "music": { "pick": "4-1", "volume": 0.24 },
  "scenes": [
    {
      "label": "導入",
      "headline": "最強の剣客集団は、\nなぜたった6年で散ったのか",
      "era": "1863–1869",
      "rekishi": {
        "kind": "hook",
        "hook_layout": "left",
        "hook_headline": "最強の剣客集団は、\nなぜたった6年で散ったのか",
        "hook_highlights": ["最強の剣客集団", "なぜたった6年"],
        "hook_sub": "副長・土方歳三（1868年・箱館にて撮影）"
      },
      "photo": [{ "pick": "1-1", "focus": [0.50, 0.28], "move": "push-in" }],
      "lines": [
        {
          "text": "幕末最強の剣客集団・新選組は、なぜたった6年で散ったのか。",
          "ruby": "幕末最強[ばくまつさいきょう]の剣客集団[けんかくしゅうだん]・新選組[しんせんぐみ]は、なぜたった6年[ろくねん]で散[ち]ったのか。",
          "say": "ばくまつさいきょうのけんかくしゅうだん、しんせんぐみは、なぜたったろくねんでちったのか。"
        }
      ]
    },
    {
      "label": "立体地図",
      "headline": "京都盆地から鳥羽・伏見へ",
      "era": "1868年1月（慶応4年）鳥羽・伏見",
      "rekishi": {
        "kind": "map",
        "stamp": "1868年1月（慶応4年）鳥羽・伏見",
        "stamp_flag": ["MAKOTO", "KINKI"],
        "credit": "立体地形図：国土地理院 数値標高モデル（DEM）",
        "map": {
          "title": "京都盆地〜鳥羽・伏見の隘路",
          "region": "japan",
          "box": [135.56, 34.84, 135.92, 35.06],
          "zoom_from": 1.00,
          "zoom_to": 1.44,
          "pan_from": [0.54, 0.40],
          "pan_to": [0.46, 0.60],
          "tilt_from": 0.045,
          "tilt_to": 0.135,
          "routes": [
            { "path": [[135.768, 35.012], [135.758, 34.975], [135.748, 34.941]], "color": "#D63826", "width": 9, "span": [0.04, 0.62] }
          ],
          "callouts": [
            { "at": [135.769, 35.011], "flag": "MAKOTO", "title": "池田屋・京都御所", "sub": "1864年 市内白兵戦の舞台", "color": "#D8B15B", "offset": [210, 18] },
            { "at": [135.748, 34.936], "flag": "KINKI", "title": "鳥羽・伏見の戦場", "sub": "薩長軍の最新洋式砲・錦の御旗", "color": "#D63826", "offset": [220, -24] }
          ]
        }
      },
      "photo": [{ "pick": "3-1" }],
      "lines": [
        {
          "text": "三川に挟まれた一本道で最新大砲に阻まれ、最強の剣は銃弾に散ったのだ。",
          "ruby": "三川[さんせん]に挟[はさ]まれた一本道[いっぽんみち]で最新大砲[さいしんたいほう]に阻[はば]まれ、最強[さいきょう]の剣[けん]は銃弾[じゅうだん]に散[ち]ったのだ。",
          "say": "さんせんにはさまれたいっぽんみちでさいしんたいほうにはばまれ、さいきょうのけんはじゅうだんにちったのだ。"
        }
      ]
    }
  ]
}
```

---

## 4. Ngân Hàng 30 Chủ Đề Bước Ngoặt Lớn Của Lịch Sử Nhật Bản (`Sengoku · Bakumatsu · Meiji · Shōwa`)

### Nhóm A — Bakumatsu & Minh Trị Duy Tân (`幕末・明治維新` — Kho Ảnh Chụp Cổ & Chiến Địa 3D Cực Mạnh · `9` bài)
1. **新選組（1863–1869）— 最強の剣客集団は、なぜたった6年で散ったのか**: Từ đêm Ikedaya ở Kyoto tới hẻm sông Toba–Fushimi (`MAKOTO` vs `KINKI`) và pháo đài ngôi sao Goryōkaku ở Hakodate nơi Hijikata Toshizō ngã xuống.
2. **坂本龍馬と薩長同盟（1866–1867）— 殺し合った犬猿の2藩をなぜ一介の脱藩浪士が結べたのか**: Mạng lưới thương mại vũ khí Kameyama Shachū nối Nagasaki – Shimonoseki – Kagoshima và bí ẩn đêm Ōmiya.
3. **戊辰戦争と会津藩の悲劇（1868）— なぜ最も忠義を尽くした藩が「朝敵」にされたのか**: Bản đồ 3D đèo Bonari tiến vào lòng chảo Aizu–Wakamatsu và cuộc phòng thủ thành Tsuruga suốt 1 tháng ròng.
4. **西南戦争と西郷隆盛（1877）— 明治を作った最大の功労者は、なぜ政府に銃を向けたのか**: 17 ngày tử chiến đồi Tabaruzaka dưới mưa đạn và con đường rút lui cuối cùng về núi Shiroyama ở Kagoshima.
5. **黒船来航と日米和親条約（1853–1854）— たった4隻の蒸気船になぜ260年の徳川幕府が震え上がったのか**: Bản đồ 3D cửa vịnh Edo (Uraga) nơi đại bác Paixhans của Đề đốc Perry khóa chặt đường lương thực đường biển nuôi 1 triệu dân Edo.
6. **大政奉還と江戸無血開城（1867–1868）— 100万都市・江戸はなぜ戦火から奇跡的に救われたのか**: Cuộc đàm phán sinh tử giữa Katsu Kaishū và Saigō Takamori ngay trước giờ lệnh tổng công kích phát hỏa.
7. **日露戦争・日本海海戦（1904–1905）— 地球を半周してきたバルチック艦隊は、なぜ対馬海峡で壊滅したのか**: Sa bàn 3D eo biển Tsushima và cú bẻ lái chữ T (`丁字戦法`) liều mạng ngay trước họng pháo hạm đội Nga của Đô đốc Tōgō Heihachirō.
8. **旅順攻囲戦と203高地（1904）— なぜ難攻不落の近代要塞に数万の兵が突撃し続けたのか**: Địa hình đồi 203m nhìn thẳng xuống cảng Lữ Thuận và bước ngoặt khi Tướng Kodama Gentarō trực tiếp ra mặt trận đổi mục tiêu pháo `28cm`.
9. **廃藩置県という無血クーデター（1871）— 300人の大名が一夜にして領地と軍隊を奪われた日**: Vì sao các lãnh chúa Samurai nắm binh quyền suốt hàng thế kỷ lại không kịp nổi dậy khi Chính phủ Minh Trị triệu tập tại Hoàng cung.

### Nhóm B — Chiến Quốc Tam Anh Kiệt & Các Trận Đánh Định Đoạt Thiên Hạ (`戦国時代` · `9` bài)
10. **本能寺の変（1582）— 天下統一まであと一歩の織田信長を、なぜ最側近・明智光秀は討ったのか**: Bản đồ 3D hành quân đêm từ thành Kameyama vượt đèo Oinosaka đánh úp Kyoto khi Nobunaga chỉ có hơn 100 cận vệ.
11. **関ヶ原の戦い（1600）— 西軍有利の包囲網は、なぜ「たった6時間」で徳川家康の大逆転に終わったのか**: Sa bàn 3D lòng chảo Sekigahara với quân Mōri bất động trên núi Nangūsan và phát pháo hỏi tội lên núi Matsuo của Kobayakawa Hideaki!
12. **桶狭間の戦い（1560）— 2万5000の今川義元本陣を、わずか2000の織田信長はどうやって奇襲したのか**: Địa hình đồi trũng và cơn mưa giông che khuất tiếng bước chân quân Oda.
13. **長篠の戦い（1575）— 武田の最強騎馬隊を壊滅させたのは「3000挺の鉄砲」だけではなかった真実**: Bản đồ 3D con suối Rengogawa, hàng rào chống ngựa `馬防柵` và thế trận công sự dã chiến hiện đại đầu tiên của Nhật Bản.
14. **中国大返しと山崎の戦い（1582）— 200キロ先で戦っていた羽柴秀吉は、なぜ10日で光秀を討てたのか**: Kiệt tác hậu cần dự trữ lương thảo dọc đường Sanyōdō giúp 2 vạn quân chạy maratông vũ trang về Kyoto.
15. **大坂冬の陣・夏の陣と真田丸（1614–1615）— 徳川20万の大軍を翻弄した真田信繁（幸村）の要塞設計**: Địa hình gò cao phía Nam thành Osaka và pháo đài bán nguyệt `真田丸` hút quân Tokugawa vào bẫy hỏa lực 3 phía.
16. **川中島の戦い（1561）— 武田信玄の「啄木鳥戦法」を上杉謙信はどうやって霧の中で見破ったのか**: Sa bàn 3D núi Saijōsan và khúc sông Chikumagawa trong buổi sáng sương mù dày đặc lần thứ 4 tại Kawanakajima.
17. **豊臣秀吉の小田原征伐（1590）— 上杉謙信も武田信玄も落とせなかった難攻不落の巨大城郭はなぜ開城したのか**: Chiến tranh kinh tế bao vây `22万` quân và tòa thành一夜城 Ishigakiyama xuất hiện ngay trước mắt nhà Hōjō.
18. **元寇・文永と弘安の役（1274・1281）— 世界最強のモンゴル帝国大艦隊を止めたのは本当に「神風」だけだったのか**: Bản đồ 3D vịnh Hakata, bức tường đá防塁 dài `20km` chặn kỵ binh Mông Cổ lên bờ và các cuộc tập kích thuyền nhỏ ban đêm của Samurai Kyushu.

### Nhóm C — Thời Đại Shōwa, Thái Bình Dương & Tái Thiết Nhật Bản (`昭和・太平洋戦争〜戦後` · `8` bài)
19. **真珠湾攻撃と山本五十六（1941）—「半年や1年は暴れてみせる」反対し続けた連合艦隊司令長官の苦悩と誤算**: Bản đồ 3D hải trình tuyệt mật qua Bắc Thái Bình Dương mùa đông và bi kịch khi các tàu sân bay Mỹ không có mặt tại cảng ngày 8/12.
20. **ミッドウェー海戦（1942）— 主力空母4隻が「わずか運命の5分間」で炎上した太平洋最大の転換点**: Sai lầm trinh sát, mật mã `AF` bị giải mã và quyết định tháo lắp ngư lôi – bom trên sàn tàu Akagi.
21. **インパール作戦（1944）— 標高2000mのアラカン山脈で補給を無視した史上最悪の作戦はなぜ止まらなかったのか**: Sa bàn 3D dãy núi biên giới Miến Điện – Ấn Độ mùa mưa và bài học xương máu về tổ chức chỉ huy.
22. **硫黄島の戦いと栗林忠道（1945）— 5日で落ちると言われた絶海の小島で、なぜ地下20kmの要塞戦が36日間続いたのか**: Chiến thuật cấm xung phong tự sát vô ích để bảo toàn sinh mạng binh sĩ tới phút chót và những bức thư gửi về gia đình ở Tokyo.
23. **1945年8月14日・日本のいちばん長い日 — 終戦の玉音放送を巡る御前会議と皇居占拠事件の24時間**: Đêm nghẹt thở từ phòng hầm chống bom Hoàng cung tới đài phát thanh NHK trước 12 giờ trưa ngày 15/8/1945.
24. **占守島の戦い（1945年8月18日）— 終戦3日後に突如侵攻したソ連軍から「北海道分断」を食い止めた最後の防衛戦**: Bản đồ 3D cực Bắc quần đảo Kuril sát Kamchatka và quyết định phản công giữ nguyên vẹn Hokkaido của Tướng Higuchi Kiichirō.
25. **昭和金融恐慌と世界恐慌（1927–1931）— 銀行取り付け騒ぎと金解禁の失敗はどうやって日本を軍国化の道へ押し出したのか**: Mạch kinh tế – chính trị nối liền sự sụp đổ của dân chủ Taishō với biến cố Mãn Châu 1931.
26. **戦後復興と東海道新幹線（1945–1964）— 焼け野原の敗戦国は、なぜたった19年で「夢の超特急」を走らせることができたのか**: Kỹ thuật trưởng thành từ kỹ sư máy bay/tàu chiến thời chiến chuyển sang xây dựng kỳ tích kinh tế hòa bình (Sogō Shinji & Shima Hideo).

### Nhóm D — Cổ Trung Đại Định Hình Cội Nguồn Nước Nhật (`源平・鎌倉・江戸転換期` · `4` bài)
27. **源平合戦・一の谷から壇ノ浦へ（1184–1185）— なぜ平家の巨大水軍は源義経の奇策と潮流の前に滅びたのか**: Sa bàn 3D vách đá Hiyodorigoe và dòng hải lưu đổi chiều ở eo biển Kanmon (`壇ノ浦`).
28. **応仁の乱（1467–1477）— なぜ将軍家の跡継ぎ争いに日本中の大名が巻き込まれ、京都が11年間燃え続けたのか**: Cuộc chiến không ai muốn tiếp tục nhưng không phe nào rút lui được đã mở màn thời đại Chiến Quốc như thế nào.
29. **島原の乱（1637–1638）— 幕府軍12万を3ヶ月釘付けにした原城3万7000人の籠城と「鎖国」完成の瞬間**: Bản đồ 3D bán đảo Shimabara với thành cổ Hara-jō ba mặt giáp vách biển dựng đứng.
30. **忠臣蔵・赤穂事件の真実（1701–1703）— なぜ大石内蔵助は1年9ヶ月も遊興を装い、雪の吉良邸討ち入りを成功させたのか**: Hồ sơ tài chính thật của phiên Akō, cuộc chiến thông tin đánh lạc hướng mật thám Uesugi và phán quyết lịch sử của Mạc phủ.
