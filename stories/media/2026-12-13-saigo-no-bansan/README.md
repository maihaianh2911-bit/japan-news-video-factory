# 2026-12-13-saigo-no-bansan — kênh 14, #209 (名画の秘密: 「最後の晩餐」)

Kịch bản Claude tự viết theo lời chủ kênh ("tự viết đi, xong dựng luôn", 13/12/2026), 87 giây, khung `meiga`.

## Ảnh gốc
- `bansan.jpg`: tranh 「最後の晩餐」 của Leonardo (Commons, bản 1920 px máy tìm về; bản gốc 5076 px). Bản to dùng để quay,
  `bansan-big.jpg`, không giữ trong kho (4 MB): làm lại bằng
  `python3 -I tools/upscale.py stories/media/2026-12-13-saigo-no-bansan/bansan.jpg stories/media/2026-12-13-saigo-no-bansan/bansan-big.jpg --long 5400`.
- `leonardo.jpg`: bức vẽ phấn đỏ ở Turin, được coi là chân dung tự hoạ của Leonardo. `leonardo-card.jpg`: bức đó trong
  khung gỗ cổ, nhãn 「1498」 (`python tools/meiga_card.py <bansan.jpg> <leonardo.jpg> 1498 <ra.jpg>`).
- `shokudo.jpg` (nhà ăn tu viện nhìn dọc, không người), `kabe-2024.jpg` (bức tường năm 2024, thấy rõ ô cửa khoét năm
  1652 dưới tranh): ảnh thật trên Commons. Bản to `<tên>-big.jpg` làm lại bằng `tools/upscale.py … --long 3840`.
- Ảnh năm 1943 (máy tìm `web:` về, ảnh đen trắng chụp ở Ý thời chiến): `bakugeki-1943.jpg` (nhà ăn sau trận bom, mái sập,
  bức bích hoạ Đóng đinh của Montorfano ở tường đối diện còn đứng; trang của bảo tàng Cenacolo Vinciano),
  `sunabukuro-1943.jpg` (bức 「最後の晩餐」 sau giàn giáo và bao cát, vòm trần còn nguyên; storicang.it),
  `zanpeki-1943.jpg` (sau trận bom: bức tường có giàn giáo che còn đứng giữa đống đổ nát; artonauti.it). Bản to
  `<tên>-big.jpg` làm lại bằng `tools/upscale.py … --long 3200`.
- Mỗi ảnh có `<tên>.credit.txt` (tác giả, giấy phép, tên tệp trên Commons).

## Các đoạn máy quay (`tools/meiga_zoom.py`, công thức ở `<tên>.zoom.txt`)
Toạ độ trên tranh (phần của chiều ngang, chiều cao): mặt Chúa (0.502, 0.48); thái dương bên phải của Chúa (bên trái người
xem), chỗ lỗ đinh (0.491, 0.469); hai tay Chúa (0.44, 0.66) và (0.56, 0.65); mặt Giuđa (0.303, 0.52), tay nắm túi
(0.311, 0.64); mặt Phêrô (0.329, 0.505), dao (0.224–0.248, 0.622); mặt Gioan (0.35, 0.50); ô cửa x 0.37–0.63, đỉnh vòm
y 0.735.

| Đoạn | Câu đọc | Hình |
| --- | --- | --- |
| `01-zentai` | 足 (mở đầu) | cả bức tranh trên nền đen, trong 2 giây tiến vào giữa bàn |
| `02-ashimoto-b` | 足 | từ Chúa hạ xuống ô cửa dưới bàn, chỗ lẽ ra là chân |
| `03-leonardo` | レオナルド | khung chân dung Leonardo, nhãn 1498 |
| `04-shokudo` | 食堂の壁 | nhà ăn tu viện, máy tiến về bức tranh cuối phòng |
| `05-iesu` | 告げる | mặt Chúa |
| `06-hanno` | 驚き | lia từ nhóm Phêrô–Giuđa–Gioan sang nhóm Tôma–Giacôbê–Philípphê |
| `07-hidari`, `08-migi` | 十二人の弟子 | nhóm ba người bên trái, nhóm ba người bên phải |
| `09-yuda` | ユダ | mặt Giuđa trong bóng tối, sáng hơn chút, xung quanh tối đi |
| `10-yuda-te-b` | 袋を握る手 | từ mặt Giuđa hạ xuống bàn tay |
| `11-fukuro-hikari-b` | 銀貨 | bàn tay nắm túi, sáng lên, xung quanh tối đi |
| `12-naifu-pan-b` | ナイフ | từ cái túi lên mặt Phêrô, rồi lia xuống con dao |
| `13-petero-zenshin-b` | 剣を抜く | từ con dao kéo ra thấy cả dáng Phêrô |
| `14-kugi` | 釘の穴 | thái dương Chúa sáng, xung quanh tối đi |
| `15-sen-hiku-b` | 線を集めた | từ thái dương kéo ra cả căn phòng: đường trần, tường dồn về mặt Chúa |
| `16-hagare` | はがれ始める | lớp màu bong trên áo Chúa |
| `17-kabe` | 乾いた壁 | khăn bàn bên trái lốm đốm chỗ màu đã rơi |
| `18-tobira` | 1652年 扉 | ảnh bức tường năm 2024: ô cửa dưới tranh |
| `19-ana` | 足が消えた | lia dưới gầm bàn từ chân các môn đồ sang ô cửa trống |
| `20-bakugeki` | 1943年8月 爆撃 | ảnh nhà ăn sau trận bom, mái đã sập |
| `21-sunabukuro` | 砂袋で守られていた | ảnh bức tranh sau giàn giáo, máy hạ xuống lớp bao cát |
| `21-zanpeki` | 壁だけは残った | ảnh bức tường được che, còn đứng giữa đống đổ nát |
| `22-firippo`, `23-tomasu-pan-b` | 修復 21年 | Giacôbê và Philípphê; lia sang Tôma giơ ngón tay |
| `24-ryote` | 両手を広げて | hai tay Chúa dang ra, ô cửa bên dưới |
| `25-zentai-owari-b` | 終わり | kéo ra cả bức tranh trên nền đen |

Mỗi đoạn bắt đầu đúng ở khung hình đoạn trước dừng khi hai đoạn quay cùng một chỗ trên tranh (09→10→11→12→13, 14→15,
22→23, 24→25, 01→02): khi đoạn sau hiện dần lên đoạn trước (0,5 giây), hai khung hình lệch cỡ nhau thì hiện bóng đôi,
lần dựng đầu thấy một vòng sáng như hào quang quanh đầu Chúa (1:16) và hình đôi ở bàn tay Giuđa (0:32). Khung hình còn tự
phóng to 8–15 % mỗi ảnh "hold" theo thời gian nó đứng (`news/render.py`, `named_photo`), nên đoạn sau bắt đầu gần hơn
(hẹp hơn) đúng chừng ấy (đuôi `-b`): bề rộng đầu = bề rộng cuối đoạn trước × (1 + 0,03·t₂·1,15·0,25/t₂) / (1 + 0,03·t₁·(1 + 0,21/t₁)),
t₁, t₂ là thời gian trên màn hình của hai ảnh (hệ số 0,03·t kẹp trong 0,08–0,15). Bản dựng lần hai, chỉ khớp khung hình mà
chưa tính phần phóng to này, vẫn còn vòng sáng.
