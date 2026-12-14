# 2026-12-14-sakebi — kênh 14, #217 (名画の秘密: 「叫び」)

Kịch bản Claude tự viết, chủ kênh duyệt ("ok dung di", 14/12/2026), 90 giây, khung `meiga`.

## Ảnh gốc
- `sakebi.jpg`: tranh 「叫び」 của Munch, bản 1893 ở Bảo tàng Quốc gia Na Uy (Commons, bản 1920 px máy tìm về). Không
  dùng tệp Google Art Project: đó nhiều khả năng là bản 1910 của Bảo tàng Munch. Bản to dùng để quay, `sakebi-big.jpg`
  (4351×5400), không giữ trong kho: làm lại bằng
  `python3 -I tools/upscale.py stories/media/2026-12-14-sakebi/sakebi.jpg stories/media/2026-12-14-sakebi/sakebi-big.jpg --long 5400`.
  `sakebi-pad-big.jpg` là bản to ấy thêm 1400 px màu tối (16, 14, 12) bên dưới (4351×6800), để chữ ký ở sát mép dưới
  lên được giữa khung, không nằm dưới phụ đề.
- `litho-1895.jpg`: bản in đá 「叫び」 năm 1895 (Bảo tàng Metropolitan, CC0), dưới tranh có dòng chữ tay của Munch
  「Ich fühlte das grosse Geschrei durch die Natur」. `litho-pad-big.jpg`: bản to (`--long 3840`), cắt bỏ viền xanh của
  bản quét (40 px mỗi bên, trên và dưới), thêm 1600 px màu tối bên dưới (2880×5350).
- `munch-1889.jpg`: ảnh chụp Munch khoảng 1889 (Thư viện Quốc gia Na Uy, CC BY 2.0). `munch-card.jpg`: ảnh ấy trong khung
  gỗ cũ trên nền bức tranh mờ, nhãn 「1893」 (`python tools/meiga_card.py <sakebi.jpg> <munch-1889.jpg> 1893 <ra.jpg>`).
- `jigazo-1895.jpg` (「Chân dung tự hoạ với điếu thuốc」 1895, bản to `--long 5400`), `byoki.jpg` (「Đứa trẻ ốm」
  1885–86), `byoshitsu.jpg` (「Cái chết trong phòng bệnh」 1893), `medal-1994.jpg` (huy chương Lillehammer 1994, CC0),
  `bijutsukan.jpg` (toà nhà cũ của Bảo tàng Quốc gia ở Oslo, tuyết, 2018, CC BY-SA 4.0): bản to `<tên>-big.jpg` làm lại
  bằng `tools/upscale.py … --long 3840` (`bijutsukan`: `--long 3200`).
- Mỗi ảnh có `<tên>.credit.txt` (tác giả, giấy phép, tên tệp trên Commons).

## Các đoạn máy quay (`tools/meiga_zoom.py`, công thức ở `<tên>.zoom.txt`)
Toạ độ trên 「叫び」 (phần của chiều ngang, chiều cao): mặt người x 0.47–0.60, y 0.50–0.655, miệng (0.53, 0.605); hai tay
y 0.56–0.70; hai người bạn x 0.02–0.10, y 0.33–0.53; vịnh hẹp y 0.27–0.50; trời y 0–0.28; dòng chữ bút chì ở góc trái
trên (bản 1920 px không thấy được: đoạn 12 và 14 làm sáng góc ấy, hộp [0, 0, 0.32, 0.12]); chữ ký x 0.048–0.156,
y 0.97–0.985 (trên bản có nền tối: y ≈ 0.776); dải mép tấm bìa x 0.94–1.0 (tránh). Khung đầy màn hình khi bề rộng
≤ 0.698 (chiều cao khung = 1,4324 × bề rộng).

| Đoạn | Câu đọc | Hình |
| --- | --- | --- |
| `01-zentai` | 両手で顔をはさみ | cả bức tranh trên nền đen, trong 2 giây tiến vào khuôn mặt |
| `02-kuchi` | 口を開けた…叫んでいません | sát khuôn mặt, xuống cái miệng há |
| `03-munch` | ムンク 1893年 | khung ảnh Munch, nhãn 1893 |
| `04-michi` | 丘の道 | từ chân cầu đi lên con đường tới vịnh và hai người bạn |
| `05-sora` | 血のように赤く | bầu trời đỏ, lia ngang |
| `06-yujin` | 友人たちは…立ちつくしました | từ hai người bạn theo lan can xuống người đứng một mình |
| `07-nikki` | 自然をつらぬく叫び | bản in đá 1895: từ khuôn mặt xuống dòng chữ tay dưới tranh |
| `08-mimi` | 耳をふさいで | hai tay ép hai bên đầu, đầu sáng lên, xung quanh tối đi |
| `09-byoki` | 母と姉を | 「Đứa trẻ ốm」: Sophie và người ngồi cúi đầu |
| `10-shi` | 黒い天使 | 「Cái chết trong phòng bệnh」: cả nhà quanh giường |
| `11-hidariue` | この絵の左上 | từ cả bức tranh lên góc trái trên |
| `12-moji` | 鉛筆の小さな文字 / 狂人にしか描けない | sát góc ấy, góc sáng lên, xung quanh tối đi |
| `13-kyaku` | 客のいたずら書き | từ góc trời kéo xuống thấy lại người trong tranh |
| `14-sekigai` | 2021年 赤外線 | kéo ra cả bức tranh, tối dần, chỉ góc trái trên còn sáng |
| `15-sain` | 本人の筆跡 | chữ ký 「E. Munch 1893」 |
| `16-jigazo` | 1895年 オスロ | bức tự hoạ 1895, tiến vào nửa người trên |
| `17-jigazo-kao` | 医学生が | sát khuôn mặt Munch |
| `18-kakikomi` | 自分の手で | từ khuôn mặt hạ xuống bàn tay cầm điếu thuốc |
| `19-medal` | リレハンメル 1994年 | huy chương, tiến vào chiếc huy chương vàng |
| `20-nusumu` | 50秒で盗み出しました | bức tranh lùi ra nền đen, nhỏ dần, tối đi |
| `21-bijutsukan` | 手薄な警備に感謝する | toà nhà cũ của bảo tàng, các ô cửa sổ |
| `22-mukizu` | 無傷のまま | từ thân người kéo ra cả bức tranh |
| `23-owari` | 今も | kéo ra cả bức tranh trên nền đen |

Đoạn nối tiếp nhau trên cùng một chỗ của tranh (01→02, 11→12→13→14, 16→17→18, 22→23) bắt đầu đúng ở khung hình
đoạn trước dừng, và **gần hơn (hẹp hơn)** đúng phần khung hình tự phóng to ảnh trước (`news/render.py`, `named_photo`):
bề rộng đầu = bề rộng cuối đoạn trước × (1 + g₂·1,15·0,25/t₂) / (1 + g₁·(1 + 0,21/t₁)), g = 0,03·t kẹp trong
0,08–0,15, t₁, t₂ là thời gian trên màn hình của hai ảnh (`README.md` của #209). Công thức và bảng thời gian của từng
đoạn: `python tools/uchu_anim/clips.py stories/2026-12-14-sakebi.json` (cần chạy máy đọc).
