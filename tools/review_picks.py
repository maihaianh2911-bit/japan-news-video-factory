"""The picture review (owner, 18/11/2026: "đọc lại hình ảnh đã chọn xem đã phù hợp với nội dung cần thể hiện chưa,
chưa thì chọn lại, duyệt lại, khi nào ổn mới lấy").

Every chosen picture on one row: the frame as it will be seen (from the stills preview), the whole picture as found
(or a mid-clip frame extracted from `.mp4` / `file:` video picks), the words spoken while it is on screen (a scene's
pictures share its time evenly, so the words are its share of the scene's text), automatic OCR warnings (stock
watermarks, Channel 9 food brand logos, foreign signage), and where it comes from (title and site in the find index).

Usage:
    python -m news --story stories/<name>.json --pictures <find folder> --stills <stills>
    python tools/review_picks.py stories/<name>.json <find folder> <stills> [<out folder>]
Writes <out>/review-<page>.jpg (six rows a page) and <out>/review.md (one line a picture, with an empty verdict).
"""
import io
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from news import custom, ocr_guard  # noqa: E402

ROW, STILL_W, WHOLE_W, WIDTH = 520, 292, 420, 1700
IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp")
VIDEO_EXTS = (".mp4", ".webm", ".mov", ".mkv", ".m4v")


def cjk_font(size):
    for local_font in (
        ROOT / "fonts" / "MPLUSRounded1c-ExtraBold.ttf",
        ROOT / "fonts" / "MPLUS1p-Black.ttf",
        ROOT / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf",
        Path("C:/Windows/Fonts/YuGothB.ttc"),
        Path("C:/Windows/Fonts/msgothic.ttc"),
    ):
        if local_font.is_file():
            try:
                return ImageFont.truetype(str(local_font), size)
            except Exception:
                continue
    for name in ("Noto Sans CJK JP:style=Bold", "Noto Sans CJK JP", "Noto Serif CJK JP"):
        try:
            path = subprocess.run(["fc-match", "-f", "%{file}", name], capture_output=True, text=True).stdout
            if path and "CJK" in path:
                return ImageFont.truetype(path, size)
        except OSError:
            break
    return ImageFont.load_default(size)


def pictures_of(scene):
    photo = scene.get("photo")
    entries = photo if isinstance(photo, list) else [photo] if photo else []
    return [{"pick": entry} if isinstance(entry, str) else entry for entry in entries]


def line_text(line):
    return line if isinstance(line, str) else line["text"]


def sources(find):
    found = {}
    index_file = find / "index.json"
    if not index_file.exists():
        return found
    for group in json.loads(index_file.read_text(encoding="utf-8")):
        for result in group.get("results", []):
            fname = result.get("file", "")
            name = Path(fname).stem
            found[name] = {
                "title": result.get("title") or "",
                "page": result.get("page") or result.get("source") or "",
                "query": group.get("query", ""),
                "file": fname,
            }
    return found


def file_queries(data):
    """Map search IDs (`f1`, `v1`, ...) whose query is `file:<path>` to their local repository path."""
    mapping = {}
    for item in data.get("searches") or []:
        if not isinstance(item, dict):
            continue
        sid = str(item.get("id") or "").strip()
        q = str(item.get("query") or "").strip()
        if sid and q.startswith("file:"):
            rel = q[5:].strip()
            for candidate in (ROOT / rel, Path(rel)):
                if candidate.exists():
                    mapping[sid] = candidate
                    break
    return mapping


def resolve_media(pick_id, entry, find, source, local_files):
    """Locate `(path, is_video)` for `pick_id` across `<find>/`, `index.json`, or `file:` local media."""
    candidates = []
    if pick_id.startswith("file:"):
        rel = pick_id[5:].strip()
        candidates.extend([ROOT / rel, Path(rel)])
    if pick_id in local_files:
        candidates.append(local_files[pick_id])
    if source.get("file"):
        candidates.append(find / source["file"])
    for ext in (*IMAGE_EXTS, *VIDEO_EXTS):
        candidates.append(find / f"{pick_id}{ext}")

    for path in candidates:
        if path.is_file():
            return path, path.suffix.lower() in VIDEO_EXTS
    return find / f"{pick_id}.jpg", False


def extract_video_mid_frame(video_path, entry):
    """Decode a representative mid-clip RGB `PIL.Image` from `video_path` via `ffmpeg`."""
    start = float(entry.get("start") or 0.0)
    dur = 0.0
    try:
        probe = subprocess.run(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                str(video_path),
            ],
            capture_output=True,
            text=True,
            timeout=10,
        )
        dur = float((probe.stdout or "").strip() or 0.0)
    except Exception:
        dur = 0.0
    mid = start + (min(max(dur - start, 0.0) * 0.5, 2.0) if dur > start else 0.5)
    for seek in (mid, 0.0):
        try:
            proc = subprocess.run(
                [
                    "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error",
                    "-ss", f"{max(0.0, seek):.2f}",
                    "-i", str(video_path),
                    "-frames:v", "1",
                    "-f", "image2pipe", "-vcodec", "png", "-",
                ],
                capture_output=True,
                timeout=15,
            )
            if proc.returncode == 0 and proc.stdout:
                return Image.open(io.BytesIO(proc.stdout)).convert("RGB")
        except Exception:
            continue
    return None


def wrapped(text, font, width):
    rows, row = [], ""
    for char in text:
        if char == "\n" or font.getlength(row + char) > width:
            rows.append(row)
            row = "" if char == "\n" else char
        else:
            row += char
    return rows + ([row] if row else [])


def fitted(image, width, height):
    image = image.convert("RGB")
    image.thumbnail((width, height))
    return image


def main():
    story, find, stills = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    out = Path(sys.argv[4]) if len(sys.argv) > 4 else stills
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads(story.read_text(encoding="utf-8"))
    style_name = str(data.get("style") or "")
    found = sources(find)
    local_files = file_queries(data)
    big, small = cjk_font(30), cjk_font(22)
    rows = []
    notes = ["| Cảnh | Ảnh | Lời đọc lúc ảnh hiện | Nguồn / Cảnh báo OCR | Đạt? |", "|---|---|---|---|---|"]
    for index, scene in enumerate(data["scenes"]):
        picks = pictures_of(scene)
        words = "".join(line_text(line) for line in scene["lines"])
        for number, entry in enumerate(picks):
            share = words[len(words) * number // len(picks): len(words) * (number + 1) // len(picks)]
            still = stills / (f"scene-{index + 1:02}-{number + 1}.jpg" if len(picks) > 1 else f"scene-{index + 1:02}.jpg")
            source = found.get(entry["pick"], {})
            media_path, is_video = resolve_media(entry["pick"], entry, find, source, local_files)
            picture = None
            warnings = []
            if is_video and media_path.exists():
                picture = extract_video_mid_frame(media_path, entry)
                if picture is not None:
                    size = f"VIDEO {picture.width}x{picture.height}"
                else:
                    size = f"VIDEO ({media_path.name})"
            elif media_path.exists():
                picture = Image.open(media_path)
                size = f"{picture.width}x{picture.height}"
                if min(picture.width, picture.height) < 480 or max(picture.width, picture.height) < 640:
                    warnings.append(f"⚠ LOW-RES ({size}): dễ vỡ hạt khi phóng 1080x1920!")
            else:
                size = "missing (or video clip — check start/mid/end frames!)"

            src_blob = f"{source.get('title', '')} {source.get('page', '')}".lower()
            for wm in ("pixta", "shutterstock", "istock", "getty", "123rf", "alamy", "depositphotos"):
                if wm in src_blob:
                    warnings.append(f"⚠ STOCK WATERMARK RISK ({wm})")
            for m_prob in custom.pick_metadata_problems(data, source, entry["pick"], index + 1):
                warnings.append(f"⚠ MISMATCH ({m_prob.split(': ', 1)[-1]})")
            if picture is not None:
                warnings.extend(ocr_guard.scan_image_warnings(picture, style=style_name))

            rows.append((index, number, entry, share, still, picture, size, warnings, source))
            warn_note = f" **{' / '.join(warnings)}**" if warnings else ""
            notes.append(
                f"| {index + 1} {scene.get('label', '')} | {entry['pick']} {entry.get('move', '')} | {share} | "
                f"{source.get('title', '')[:60]}{warn_note} | [ ] |"
            )

    pages = [rows[start:start + 6] for start in range(0, len(rows), 6)]
    for page_number, page in enumerate(pages, 1):
        sheet = Image.new("RGB", (WIDTH, ROW * len(page)), "white")
        draw = ImageDraw.Draw(sheet)
        for row_index, (index, number, entry, share, still, picture, size, warnings, source) in enumerate(page):
            top = row_index * ROW
            if still.exists():
                sheet.paste(fitted(Image.open(still), STILL_W, ROW - 20), (10, top + 10))
            if picture is not None:
                sheet.paste(fitted(picture, WHOLE_W, ROW - 20), (STILL_W + 30, top + 10))
            x, y = STILL_W + WHOLE_W + 60, top + 14
            scene = data["scenes"][index]
            draw.text((x, y), f"Cảnh {index + 1} · ảnh {number + 1} · {entry['pick']} ({size}) · {entry.get('move', '')}"
                      f"{' · ' + entry['tone'] if entry.get('tone') else ''}", font=small, fill="#555")
            y += 36
            if warnings:
                for w_line in wrapped("  ".join(warnings), small, WIDTH - x - 20)[:2]:
                    draw.text((x, y), w_line, font=small, fill="#d00000")
                    y += 30
                y += 4
            draw.text((x, y), f"{scene.get('era', '')}  {scene.get('headline', '').replace(chr(10), ' ')}",
                      font=small, fill="#a33")
            y += 38
            for text_row in wrapped(f"「{share}」", big, WIDTH - x - 20)[:6]:
                draw.text((x, y), text_row, font=big, fill="black")
                y += 42
            y += 8
            for text_row in wrapped(f"{source.get('title', '')}  —  {source.get('page', '')}", small, WIDTH - x - 20)[:3]:
                draw.text((x, y), text_row, font=small, fill="#246")
                y += 28
            draw.line((0, top + ROW - 1, WIDTH, top + ROW - 1), fill="#ccc", width=2)
        sheet.save(out / f"review-{page_number}.jpg", quality=85)
    (out / "review.md").write_text("\n".join(notes) + "\n", encoding="utf-8")
    print(f"{len(rows)} pictures, {len(pages)} pages: {out}/review-1.jpg … review.md")


if __name__ == "__main__":
    main()
