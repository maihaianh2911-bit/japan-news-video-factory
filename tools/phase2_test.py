"""Regression tests for Phase 2 visual & video-editing upgrades:
1. `news.visuals.Footage` `scdet` mid-clip hard-cut trimming & clean temporal-spatial extraction;
2. `news.okane` live `0.26s` callout circle sweep & arrow slide-in vs static `stills` frame;
3. `news.talk` Channel 12 (`2ch` Kiểu 1) `"strong": true` climax impact zoom, perimeter speed-lines, and card slam;
4. `news.ocr_guard` + `tools/review_picks.py` `.mp4` mid-frame thumbnail extraction & watermark/brand-logo OCR warnings.
"""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from news import ocr_guard, okane, render, talk  # noqa: E402
from datetime import date  # noqa: E402
from news.sources import Release  # noqa: E402
from news.story import Beat  # noqa: E402
from news.visuals import Footage, Photo  # noqa: E402


def _cjk_font(size=42):
    try:
        path = subprocess.run(
            ["fc-match", "-f", "%{file}", "Noto Sans CJK JP:style=Bold"],
            capture_output=True, text=True, check=False,
        ).stdout.strip()
        if path:
            return ImageFont.truetype(path, size)
    except Exception:
        pass
    for local_font in (ROOT / "fonts" / "MPLUS1p-Black.ttf", ROOT / "fonts" / "NotoSerifJP-wght.ttf"):
        if local_font.is_file():
            return ImageFont.truetype(str(local_font), size)
    return ImageFont.load_default(size)


def check_footage_scdet(td: Path):
    """Concatenate 1.3s pure red + 2.9s pure blue; `Footage` must isolate the 2.9s blue continuous shot (0 red frames)."""
    mp4 = td / "cut.mp4"
    subprocess.run(
        [
            "ffmpeg", "-v", "error", "-y",
            "-f", "lavfi", "-i", "color=c=red:s=320x240:r=25:d=1.3",
            "-f", "lavfi", "-i", "color=c=blue:s=320x240:r=25:d=2.9",
            "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(mp4),
        ],
        check=True,
    )
    ft = Footage(mp4, 0.0, 3.8, 320, 240)
    for probe_t in (0.05, 1.0, 2.0):
        fr = ft.at(probe_t, 3.8)
        r, _, b = fr.getpixel((fr.width // 2, fr.height // 2))
        assert b > 170 and r < 60, f"scdet leaked pre-cut red shot at t={probe_t}: RGB={(r, b)}"
    return mp4


def check_okane_animated_callouts():
    """Verify early sweep arc, completed full ellipse, and static still reference all render cleanly and distinctly."""
    base = Image.new("RGB", (1080, 1350), (30, 35, 42))
    circle = (0.5, 0.5, 0.16, 0.14)
    arrow = (0.18, 0.28, 0.41, 0.44)
    early = okane._draw_callouts(base, circle, arrow, t_local=0.07, pulse_ok=True)
    settled = okane._draw_callouts(base, circle, arrow, t_local=0.45, pulse_ok=False)
    still = okane._draw_callouts(base, circle, arrow, t_local=None, pulse_ok=False)
    assert early.tobytes() != base.tobytes()
    assert early.tobytes() != settled.tobytes(), "callout sweep at 0.07s should be a partial arc vs full circle at 0.45s"
    assert settled.tobytes() == still.tobytes(), "settled non-pulsing callout should match static still reference"


def check_talk_strong_climax():
    """Verify Channel 12 (`2ch` Kiểu 1) renders both normal and `strong=True` climax cards & speed-lines cleanly."""
    render.use_style("2ch")
    pic = Photo(Image.new("RGB", (960, 720), (84, 102, 128)), "", "test", "author", "CC0", "")
    beat = Beat(
        label="逆転",
        headline="最後の切り札",
        lines=("「そんな約束はしていません！」", "「録音データを再生します！」"),
        posts=(
            ("義母", None, None, "激怒", False),
            ("スレ主", None, None, "大逆転", True),
        ),
    )
    rel = Release(
        url="",
        title="テスト",
        published=date(2026, 12, 16),
        publisher="",
        paragraphs=(),
        style="2ch",
        kicker="2chスカッと",
        masthead="遺産を独り占めしようとした義母の末路",
        extra={"cast": {"スレ主": "#1565c0", "義母": "#ad1457"}, "clock": None},
    )
    talk.setup(rel, {0: [pic]})
    talk.prepare_stills([beat], rel)
    scene = render.Scene(0, beat, rel, [pic], False, 0.0, 4.0)
    f_normal = scene.render(0.4)
    talk.draw(f_normal, 0.4, caption="そんな約束は", age=0.1, line=beat.lines[0], whole=True, line_start=0.0)
    f_climax = scene.render(1.08)
    talk.draw(f_climax, 1.08, caption="録音データを", age=0.08, line=beat.lines[1], whole=True, line_start=1.0)
    assert f_normal.size == (1080, 1920) and f_climax.size == (1080, 1920)
    assert f_normal.tobytes() != f_climax.tobytes()


def check_review_picks_video_and_ocr(td: Path, mp4: Path):
    """Verify `tools/review_picks.py` extracts `.mp4` mid-frame thumbnails and flags OCR watermarks/brands when `rapidocr` is present."""
    find_dir, stills_dir, out_dir = td / "find", td / "stills", td / "out"
    find_dir.mkdir()
    stills_dir.mkdir()
    out_dir.mkdir()

    branded = Image.new("RGB", (920, 660), "white")
    draw = ImageDraw.Draw(branded)
    draw.text((60, 140), "PIXTA  ヤクルト  味の素", font=_cjk_font(44), fill="black")
    branded.save(find_dir / "w1.jpg", quality=92)
    (find_dir / "v1.mp4").write_bytes(mp4.read_bytes())
    (find_dir / "index.json").write_text(
        json.dumps([
            {"query": "food", "results": [{"file": "w1.jpg", "title": "Sample photo", "page": "https://example.com"}]},
            {"query": "clip", "results": [{"file": "v1.mp4", "title": "Sample video", "page": "https://example.com"}]},
        ]),
        encoding="utf-8",
    )
    story_json = td / "story.json"
    story_json.write_text(
        json.dumps(
            {
                "style": "shoku",
                "scenes": [
                    {
                        "label": "Hook",
                        "headline": "食品チェック",
                        "lines": ["毎日飲んでいるあの飲料の原材料を確認しましょう。"],
                        "photo": [{"pick": "w1"}, {"pick": "v1"}],
                    }
                ],
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    subprocess.run(
        [sys.executable, str(ROOT / "tools/review_picks.py"), str(story_json), str(find_dir), str(stills_dir), str(out_dir)],
        check=True,
    )
    sheet = Image.open(out_dir / "review-1.jpg")
    # Row 2 (y = 520..1040), WHOLE column (x = 322..742) must contain the extracted blue video frame, not pure white!
    px_r, _, px_b = sheet.getpixel((450, 650))
    assert px_b > 150 and px_r < 80, f"expected extracted blue video mid-frame in review-1.jpg, got RGB={(px_r, px_b)}"

    md = (out_dir / "review.md").read_text(encoding="utf-8")
    if ocr_guard._engine() is not None:
        assert "OCR WATERMARK (PIXTA)" in md, f"expected PIXTA OCR warning in review.md:\n{md}"
        assert "OCR BRAND TABOO" in md, f"expected SHOKU_BRAND_TABOO OCR warning in review.md:\n{md}"


def main():
    with tempfile.TemporaryDirectory(prefix="phase2-test-") as td_str:
        td = Path(td_str)
        mp4 = check_footage_scdet(td)
        check_okane_animated_callouts()
        check_talk_strong_climax()
        check_review_picks_video_and_ocr(td, mp4)
    print("phase2_test: all 4 Phase 2 video-editing & OCR checks passed.")


if __name__ == "__main__":
    main()
