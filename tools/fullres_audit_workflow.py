"""Dynamic `run_workflow` script: 14 Independent Adversarial Inspector Agents (`1 agent = 1 video` at full `1080x1920`).

Run via the `run_workflow` tool:
  run_workflow(
      ScriptPath="C:/Users/Administrator/.gemini/antigravity/scratch/github/japan-news-video-factory/tools/fullres_audit_workflow.py",
      Args={"audit_dir": "<path_from_extract_renders_fullres>", "repo_dir": "C:/Users/Administrator/.gemini/antigravity/scratch/github/japan-news-video-factory"},
      Description="Independent 14-subagent full-resolution 1080x1920 post-render audit",
  )

Each agent receives ONLY 1 channel's video outputs (`cover.jpg`, ALL `1080x1920` `stills/shot-*.jpg` or `scene-*.jpg`,
`subtitles.srt`, `credits.txt`, `stories/<story>.json`, and `docs/BO-LUAT-HINH-ANH-14-KENH-V4.md`) so there is zero
thumbnail compression and zero confirmation bias. Any video with `passed == False` is returned in `failed_stories`
for immediate fix -> re-render -> re-audit until `0` issues remain.
"""
import json
from pathlib import Path

repo_dir = Path(args.get("repo_dir") or (WORKSPACES[0] if WORKSPACES else "."))
audit_dir = Path(args["audit_dir"])
filter_stories = set(args.get("stories") or [])

story_dirs = sorted(
    p for p in audit_dir.iterdir()
    if p.is_dir() and (not filter_stories or p.name in filter_stories)
)
log(f"Launching {len(story_dirs)} independent full-resolution 1080x1920 Inspector Agents from {audit_dir}")

RESULT_SCHEMA = {
    "type": "object",
    "properties": {
        "story": {"type": "string"},
        "passed": {"type": "boolean"},
        "checked_frames": {"type": "integer"},
        "issues": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "category": {
                        "type": "string",
                        "enum": ["era_or_species", "character_anchor", "callout_target", "subtitle_or_credit", "safezone_or_contrast", "hook_or_script"],
                    },
                    "detail": {"type": "string"},
                    "fix": {"type": "string"},
                },
                "required": ["target", "category", "detail", "fix"],
            },
        },
        "summary": {"type": "string"},
    },
    "required": ["story", "passed", "checked_frames", "issues", "summary"],
}


def _build_inspector_prompt(sdir: Path) -> str:
    story_name = sdir.name
    story_json = repo_dir / "stories" / f"{story_name}.json"
    rules_md = repo_dir / "docs" / "BO-LUAT-HINH-ANH-14-KENH-V4.md"
    stills_dir = sdir / "stills"
    stills = sorted([*stills_dir.glob("shot-*.jpg"), *stills_dir.glob("scene-*.jpg")]) if stills_dir.is_dir() else []
    still_list = "\n".join(f"  - {p.as_posix()}" for p in stills)
    return f"""You are an adversarial, zero-tolerance Japanese TikTok Post-Render QA Inspector assigned exclusively to ONE rendered video: `{story_name}`.
Do NOT skim `sheet.jpg` alone — you MUST inspect the full-resolution `1080x1920` images and text files directly using `read_file`:

1. Story JSON & TTS (`text` vs `say`): `{story_json.as_posix()}`
2. Channel Visual & Anti-Regression Law: `{rules_md.as_posix()}`
3. Rendered SRT Subtitles: `{(sdir / 'subtitles.srt').as_posix()}`
4. Rendered Credits & Metadata: `{(sdir / 'credits.txt').as_posix()}` and `{(sdir / 'find' / 'index.json').as_posix()}`
5. Full-Res `1080x1920` Cover: `{(sdir / 'cover.jpg').as_posix()}`
6. Every Full-Res `1080x1920` Rendered Still ({len(stills)} frames):
{still_list}

Check ALL 5 mandatory criteria across every frame and every SRT block:
A. Era / Species / Food / Brand Authenticity:
   - Zero anachronisms (e.g., modern 2010s+ crossing-guard safety vests or modern cars in Shōwa nostalgia; Edo woodblock prints in Shōwa stories).
   - Zero wrong animal subspecies (e.g., Hokkaido `シマエナガ` must have a 100% pure snow-white head with zero black crown stripes; crisp fur/feathers, not blurry crops).
   - Zero foreign supermarket brand packaging (e.g., `BIO-EMMENTALER`) or hot-vs-cold dish mismatches (`夜鳴きそば` vs cold `ざるそば`), and zero garbled AI pseudo-kanji text.
B. Character Anchor & Opening 0.0s Hook:
   - Opening 0.0s frame (`cover.jpg` & first shot) on biographical/human stories MUST feature the human protagonist/person (never an inanimate banknote/prop alone).
   - Character age, face, hair, and wardrobe must stay consistent across Scenes 1..6 (e.g., a 40s-50s gentleman story must never drop to a 20s youth in middle/late shots).
C. Callout / Diagram Accuracy:
   - Any red circle/arrow (`okane.circle`, `jintai.circle`, `tabi.circle`) must enclose the exact target text/switch named in the spoken line, and diagram labels (e.g., `chiri` Tokyo Tower `333m` vs `頭上にまだ海127m！`) must never collide.
D. Safe-Zone, Headroom & Subtitle Contrast (`1080x1920`):
   - Top banners (`ura`, `showa_cinema`, `otona`, `chiri`) must not slice across character foreheads/eyes; `kotoba` faces & hand props must stay in Upper-Third `y = 200..780` clear of the lower caption box.
   - All subtitles must have crisp contrast (no bare white text disappearing into white shirts/backgrounds) and stay inside TikTok Safe-Zone (`x < 920`, `180 <= y < 1480`).
E. Broadcast Japanese Subtitle Wrapping & Credits:
   - Zero broken numbers/units/dates (`5％前後`, `2t車`, `1兆5200億円`, `2017年3月以降`), zero leading `・` or kinsoku marks on Row 2, zero detached `すら/さえ/だけ/しか/なのに`, zero orphan 1-2 char rows, zero fake `(CC)` on `イメージ画像`.

Only report genuine defects visible in the rendered files (`passed: false` if >= 1 real defect exists, `passed: true` with `issues: []` only when 100% clean). Call `finish` with the required JSON object."""


phase("Independent 1080x1920 Per-Video Inspection")
verdicts = await parallel(
    story_dirs,
    lambda sdir: agent(
        _build_inspector_prompt(sdir),
        schema=RESULT_SCHEMA,
        role=f"QA {sdir.name[11:24]}",
        type_name="research",
    ),
)

failed = [v for v in verdicts if not v["passed"]]
for v in verdicts:
    tag = "PASS" if v["passed"] else "FAIL"
    log(f"[{tag}] {v['story']} ({v['checked_frames']} frames) — {v['summary']}")
    for iss in v["issues"]:
        log(f"   * [{iss['category']}] {iss['target']}: {iss['detail']} -> FIX: {iss['fix']}")

report_path = audit_dir / "fullres_subagent_audit.json"
print(json.dumps({
    "total": len(verdicts),
    "passed_count": len(verdicts) - len(failed),
    "failed_count": len(failed),
    "failed_stories": [v["story"] for v in failed],
    "verdicts": verdicts,
}, ensure_ascii=False, indent=2))
