"""Extract full-resolution 1080x1920 rendered outputs from `origin/renders` for deterministic + subagent QA.

Uses native `git clone --filter=blob:none --no-checkout --depth 1 --branch renders` + `git sparse-checkout set --no-cone`
so Git fetches ALL full-resolution `1080x1920` stills (`stills/shot-*.jpg`, `stills/scene-*.jpg`), `cover.jpg`,
`subtitles.srt`, `credits.txt`, `caption.txt`, `sources.json`, `status.json`, and `find/index.json` in ONE single
packfile transfer (~8s total, zero Windows pipe deadlock), then runs `tools/post_render_gate.py`.

Usage:
  python tools/extract_renders_fullres.py --prefix 2026-12-29- --out <audit_dir> [--with-mp4]
"""
from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def _run_git(cwd: Path, *args: str, timeout: int = 180) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(cwd), *args],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=timeout,
    )


def extract_stories_sparse(stories_filter: list[str], dest: Path, with_mp4: bool = False) -> dict[str, int]:
    """Sparse-checkout target rendered stories from `origin` (`renders` branch) in one packfile fetch."""
    remote_url = _run_git(ROOT, "remote", "get-url", "origin", timeout=20).stdout.strip()
    counts: dict[str, int] = {}

    with tempfile.TemporaryDirectory(prefix="renders-audit-") as tmp_root:
        wt = Path(tmp_root) / "wt"
        _run_git(
            Path(tmp_root),
            "clone", "-q", "--filter=blob:none", "--no-checkout", "--no-tags",
            "--depth", "1", "--single-branch", "--branch", "renders",
            remote_url, str(wt),
            timeout=120,
        )
        top_names = [ln.strip() for ln in _run_git(wt, "ls-tree", "--name-only", "HEAD", timeout=30).stdout.splitlines() if ln.strip()]
        matched = sorted(
            name for name in top_names
            if any(name == tok or name.startswith(tok) for tok in stories_filter)
        )
        if not matched:
            return {}

        patterns: list[str] = []
        for st in matched:
            patterns.extend([
                f"/{st}/cover.jpg",
                f"/{st}/subtitles.srt",
                f"/{st}/credits.txt",
                f"/{st}/caption.txt",
                f"/{st}/sources.json",
                f"/{st}/status.json",
                f"/{st}/script-ja.txt",
                f"/{st}/find/index.json",
                f"/{st}/stills/*.jpg",
                f"/{st}/stills/*.md",
            ])
            if with_mp4:
                patterns.append(f"/{st}/video.mp4")

        _run_git(wt, "sparse-checkout", "init", "--no-cone", timeout=30)
        sp_file = wt / ".git" / "info" / "sparse-checkout"
        sp_file.write_text("\n".join(patterns) + "\n", encoding="utf-8")
        _run_git(wt, "checkout", "-q", "renders", timeout=240)

        dest.mkdir(parents=True, exist_ok=True)
        for st in matched:
            src_dir = wt / st
            dst_dir = dest / st
            if dst_dir.exists():
                shutil.rmtree(dst_dir)
            cnt = 0
            if src_dir.is_dir():
                for fp in src_dir.rglob("*"):
                    if fp.is_file():
                        rel = fp.relative_to(src_dir)
                        out_p = dst_dir / rel
                        out_p.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(fp, out_p)
                        cnt += 1
            counts[st] = cnt
    return counts


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prefix", default="2026-12-29-", help="Story folder prefix on renders (or comma-separated story names)")
    ap.add_argument("--out", type=Path, required=True, help="Output directory for full-res extracted renders")
    ap.add_argument("--fetch", action="store_true", help="Accepted for CLI compatibility (clone always pulls live tip of renders)")
    ap.add_argument("--with-mp4", action="store_true", help="Also extract full video.mp4 blobs")
    args = ap.parse_args()

    tokens = [t.strip() for t in args.prefix.split(",") if t.strip()]
    counts = extract_stories_sparse(tokens, args.out, with_mp4=args.with_mp4)
    if not counts:
        print(f"No stories matched {args.prefix!r} on origin/renders", file=sys.stderr)
        return 1

    for st, cnt in sorted(counts.items()):
        print(f"Extracted {st}: {cnt} full-res audit files")

    gate_cmd = [
        sys.executable,
        str(ROOT / "tools" / "post_render_gate.py"),
        "--renders-dir", str(args.out),
        "--stories-dir", str(ROOT / "stories"),
        "--report", str(args.out / "post_render_report.json"),
    ]
    res = subprocess.run(gate_cmd, cwd=str(ROOT))
    return res.returncode


if __name__ == "__main__":
    raise SystemExit(main())
