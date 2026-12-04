"""Make a small or soft picture larger and sharper by hand, before it goes into a story (owner, 03/12/2026, of the
British-royal channel: "chọn ảnh đẹp vào, sử dụng làm nét v...vv nữa, ảnh cũ hơi xấu"; 04/12/2026: "gán các công cụ
edit, tìm ảnh, làm nét v..v..v cho tất cả các kênh").

The render already sharpens every small picture of a story with "fx": {"enhance": true} (news/enhance.py: the
shorter side under 1100 px is enlarged to about 1600). This tool is for the picture that needs more, or that must be
looked at before and after: the hook picture, an old photograph that is soft, a picture to keep in the library.

    python tools/upscale.py <in.jpg> stories/media/<story>/s-<k>-<n>.jpg [--long 2400] [--credit "<site / author>"]

It enlarges four times with the model kept in the repository (news/upscale_x4.onnx, Real-ESRGAN general x4v3, BSD
3-Clause), blends back 40 % of a plain sharpened enlargement so that skin keeps its grain, brings the longer side to
--long (2400 by default), and writes <out>.credit.txt when --credit is given (news/find.py credits a `file:` picture
with its first line). Then append `file:stories/media/<story>/s-<k>-<n>.jpg` to the story's searches (one more push at
stage find) and pick it, with "enhance": false in its picture entry. Look at the face before and after: a face that
turns waxy is not used. Needs numpy and onnxruntime (bash tools/setup_session.sh). A few seconds a picture.
"""
from pathlib import Path
import sys

from PIL import Image, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from news import enhance   # noqa: E402

BLEND = 0.4   # the share of the plain enlargement in the result (the model alone smooths faces too much)


def main(argv):
    long_side, credit = 2400, None
    if "--long" in argv:
        i = argv.index("--long"); long_side = int(argv[i + 1]); del argv[i:i + 2]
    if "--credit" in argv:
        i = argv.index("--credit"); credit = argv[i + 1]; del argv[i:i + 2]
    if len(argv) != 2:
        sys.exit(__doc__)
    src, dst = Path(argv[0]), Path(argv[1])
    image = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    big = enhance.four_times(image)
    plain = image.resize(big.size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2))
    big = Image.blend(big, plain, BLEND)
    scale = long_side / max(big.size)
    if scale < 1:
        big = big.resize((round(big.width * scale), round(big.height * scale)), Image.LANCZOS)
    big = big.filter(ImageFilter.UnsharpMask(radius=1.0, percent=40, threshold=2))
    dst.parent.mkdir(parents=True, exist_ok=True)
    big.save(dst, quality=93)
    if credit:
        dst.with_suffix(".credit.txt").write_text(credit + "\n", encoding="utf-8")
    print(f"{src}: {image.size} -> {big.size}, sharpness {enhance.sharp(image):.0f} -> {enhance.sharp(big):.0f}")


if __name__ == "__main__":
    main(sys.argv[1:])
