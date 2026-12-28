"""Find reusable photographs of the source institution and retain attribution."""
from dataclasses import dataclass
from hashlib import md5
from io import BytesIO
import json
import re
from urllib.parse import quote, urlencode

from lxml import html
from PIL import Image, ImageOps

from .sources import fetch

COMMONS = "commons.wikimedia.org"
UPLOAD = "upload.wikimedia.org"
CATEGORIES = {
    "日本銀行": "Bank of Japan Head Office",
    "経済産業省": "Ministry of Economy, Trade and Industry Main Building",
}
BOJ_FILENAME = "Bank_of_Japan_headquarters_in_Tokyo,_Japan.jpg"


@dataclass(frozen=True)
class Photo:
    image: Image.Image
    page: str
    title: str
    creator: str
    license: str
    license_url: str
    focus: tuple[float, float] = (0.5, 0.5)   # the point of the picture that stays in the frame
    fit: str = "cover"                        # "contain" shows the whole picture
    move: str = ""                            # a name of news/edits.py MOVES; "" = the automatic choice
    depth: bool = True                        # False: a flat picture (a document, a collage): no parallax with "fx"
    footage: object = None                    # Footage: the picture is a clip (image is then its middle frame)
    clip: object = None                       # a news.clips.Clip: a moving picture (image is its first frame)
    tone: str = "color"                       # the tone given to each frame of a clip ("sepia", "mono")
    role: str = ""                            # "product": the card of the product in the "goods" frame
    source: tuple = ()                        # the size of the file when "fx": enhance enlarged it (news/enhance.py)
    note: str = ""                            # "kiroku": what the picture shows, printed small at its left (熊本城（1874年）)
    line: int = 0                             # "xpost": the line of its scene the picture pops in with; "kiroku":
                                              # the line it comes in with when the pick names one (else -1)

    def credit(self):
        record = {key: getattr(self, key)
                  for key in ("page", "title", "creator", "license", "license_url")}
        record["edits"] = "Cropped and animated for the vertical frame"
        return record


class Footage:
    """The frames of a clip (a video file of the find folder), trimmed to its longest continuous shot (no accidental
    mid-clip jump cut or archive reel slate) and cut once by ffmpeg to fill `width` x `height` with gentle temporal
    denoising and crispness, 30 a second, loaded on demand."""
    RATE, ROOM = 30, 1.14

    def __init__(self, source, start, seconds, width, height, focus=(0.5, 0.5), tone=None, contain=False):
        import re
        import subprocess
        import tempfile
        self.folder = tempfile.TemporaryDirectory(prefix="clip-")
        self.tone, self.cache = tone, {}

        # Fast 160px scene-cut probe: if [start, start + seconds] crosses a real reel jump cut, keep the longest
        # continuous shot only when it still spans >= 78% of `seconds` (avoids mistaking asteroid/explosion flashes
        # for jump cuts and slowing a halved clip into half-speed stutter).
        if seconds >= 2.2:
            probe = subprocess.run(
                ["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{start:.2f}", "-t", f"{seconds:.2f}",
                 "-i", str(source), "-vf", "scale=160:-2,scdet=threshold=14", "-an", "-f", "null", "-"],
                capture_output=True, text=True, timeout=30,
            )
            if probe.returncode == 0 and "lavfi.scd.time:" in probe.stderr:
                cuts = sorted({
                    round(float(m.group(1)), 3)
                    for m in re.finditer(r"lavfi\.scd\.time:\s*([0-9]+(?:\.[0-9]+)?)", probe.stderr)
                    if 0.12 < float(m.group(1)) < seconds - 0.12
                })
                if cuts:
                    edges = [0.0, *cuts, float(seconds)]
                    best_a, best_b = max(zip(edges, edges[1:]), key=lambda pair: pair[1] - pair[0])
                    if best_b - best_a >= 1.8:
                        pad_a = 0.04 if best_a > 0.0 else 0.0
                        pad_b = 0.04 if best_b < seconds else 0.0
                        start = start + best_a + pad_a
                        seconds = max(1.6, (best_b - best_a) - pad_a - pad_b)

        wide, tall = round(width * self.ROOM / 2) * 2, round(height * self.ROOM / 2) * 2
        if contain:
            grade = (f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
                     f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=0x060a10,"
                     "hqdn3d=1.2:1.2:2.5:2.5,unsharp=3:3:0.45")
        else:
            grade = (f"scale={wide}:{tall}:force_original_aspect_ratio=increase,"
                     f"crop={wide}:{tall}:(iw-{wide})*{focus[0]:.3f}:(ih-{tall})*{focus[1]:.3f},"
                     "hqdn3d=1.2:1.2:2.5:2.5,unsharp=3:3:0.45")
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{start:.2f}", "-t",
                        f"{seconds:.2f}", "-i", str(source),
                        "-vf", f"framerate=fps={self.RATE}:interp_start=0:interp_end=255:scene=8.2,{grade}", "-q:v", "3",
                        f"{self.folder.name}/%05d.jpg"], check=True, timeout=600)
        from pathlib import Path
        self.files = sorted(Path(self.folder.name).glob("*.jpg"))
        if len(self.files) < self.RATE:
            raise ValueError(f"the clip {source} gives under a second from {start} s")
        self.seconds = len(self.files) / self.RATE

    def frame(self, number):
        number = min(len(self.files) - 1, max(0, number))
        if number not in self.cache:
            if len(self.cache) > 6:
                self.cache.pop(next(iter(self.cache)))
            with Image.open(self.files[number]) as picture:
                picture = picture.convert("RGB")
            self.cache[number] = self.tone(picture) if self.tone else picture
        return self.cache[number]

    def at(self, moment, place):
        """The frame `moment` seconds into its place of `place` seconds: RIFE AI optical-flow interpolated when slowed."""
        rate_scale = min(1.0, self.seconds / max(0.1, place))
        pos = max(0.0, moment) * rate_scale * self.RATE
        i0 = int(pos)
        frac = pos - i0
        f0 = self.frame(i0)
        if rate_scale < 0.96 and 0.08 < frac < 0.92 and i0 + 1 < len(self.files):
            from . import rife
            return rife.interpolate(f0, self.frame(i0 + 1), frac)
        return f0


def text_field(metadata, key):
    value = metadata.get(key, {}).get("value", "")
    return html.fragment_fromstring(value, create_parent="div").text_content().strip() if value else ""


def load_photo(url, page, title, creator, license_name, license_url):
    data = fetch(url, {UPLOAD, "thumb.wikimedia.org"}, limit=9_000_000, timeout=12)
    with Image.open(BytesIO(data)) as original:
        if original.format not in ("JPEG", "PNG", "WEBP") or original.width * original.height > 30_000_000:
            raise ValueError("Unsupported photograph")
        image = ImageOps.exif_transpose(original).convert("RGB")
    if min(image.size) < 540:
        raise ValueError("Photograph resolution is too low")
    return Photo(image, page, title, creator, license_name, license_url)


def candidates(category):
    params = urlencode({
        "action": "query", "format": "json", "generator": "categorymembers",
        "gcmtitle": f"Category:{category}", "gcmtype": "file", "gcmlimit": 45,
        "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata",
        "iiextmetadatafilter": "LicenseShortName|LicenseUrl|Artist|ImageDescription",
        "iiurlwidth": 1600,
    })
    data = json.loads(fetch(f"https://{COMMONS}/w/api.php?{params}", {COMMONS}, timeout=12))
    results = []
    for page in data.get("query", {}).get("pages", {}).values():
        info = (page.get("imageinfo") or [{}])[0]
        metadata = info.get("extmetadata", {})
        license_name = text_field(metadata, "LicenseShortName")
        creator = text_field(metadata, "Artist")
        description = text_field(metadata, "ImageDescription")
        title = page.get("title", "").removeprefix("File:")
        license_url = text_field(metadata, "LicenseUrl")
        if info.get("mime") != "image/jpeg" or min(info.get("width", 0), info.get("height", 0)) < 600:
            continue
        if license_name not in ("Public domain", "CC0", "CC BY 4.0", "CC BY 3.0", "CC BY 2.0"):
            continue
        if license_name.startswith("CC BY") and (not creator or not license_url.startswith("https://creativecommons.org/")):
            continue
        if not re.search(r"bank of japan|日本銀行|経済産業省|ministry of economy", title + " " + description, re.I):
            continue
        if re.search(r"interior|floor plan|model|stamp|logo|vault|parking|entrance|postcard|nippon ginkko|館内|模型|金庫|駐車",
                     title + " " + description, re.I):
            continue
        if re.search(r"building \(\d+\)", title, re.I):
            continue
        exterior = bool(re.search(r"headquarters|head office|main building|本店|本館|庁舎", title, re.I))
        results.append((int(not exterior) + abs(info["width"] / info["height"] - 1.5),
                        info.get("thumburl") or info["url"], info["descriptionurl"], title,
                        creator or "Wikimedia Commons contributor", license_name, license_url))
    return sorted(results)


def find_photos(publisher, count):
    category = CATEGORIES.get(publisher)
    if category is None or not count:
        return []
    photos = []
    try:
        for _, *photo in candidates(category)[:4]:
            try:
                candidate = load_photo(*photo)
                if candidate.page not in {item.page for item in photos}:
                    photos.append(candidate)
            except (OSError, ValueError) as error:
                print(f"Skipping Commons image: {error}")
            if len(photos) == count:
                return photos
    except (OSError, ValueError) as error:
        print(f"Commons category unavailable: {error}")
    if publisher == "日本銀行" and len(photos) < count and not any(BOJ_FILENAME in p.page for p in photos):
        digest = md5(BOJ_FILENAME.encode(), usedforsecurity=False).hexdigest()
        filename = quote(BOJ_FILENAME, safe=",")
        try:
            photos.append(load_photo(
                f"https://{UPLOAD}/wikipedia/commons/{digest[0]}/{digest[:2]}/{filename}",
                f"https://{COMMONS}/wiki/File:{filename}", BOJ_FILENAME.replace("_", " "),
                "Wikimedia Commons contributor", "Public domain", "",
            ))
        except (OSError, ValueError) as error:
            print(f"Commons reference photo unavailable: {error}")
    return photos
