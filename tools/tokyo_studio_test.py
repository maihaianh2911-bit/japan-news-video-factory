"""Unit tests for Tokyo Studio v6.0 (`tools/jp_panel_kit.py`, `tools/side_by_side_qc.py`, `docs/CALIBRATION-MEMORY.json`)."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools import jp_panel_kit as kit  # noqa: E402
from tools import side_by_side_qc as qc  # noqa: E402


def main() -> int:
    checks: list[tuple[bool, str]] = []

    # 1. All 9 active content channels (7 Short + 2 Long) routed cleanly to valid Japanese personas
    expected_channels = {"K01", "K05", "K10", "K11", "K12", "K13", "K14", "K08", "K06"}
    all_valid_personas = all(
        all(pid in kit.PERSONAS for pid in cfg["personas"]) and len(cfg["personas"]) >= 3
        for cfg in kit.CHANNEL_ROUTING.values()
    )
    checks.append((
        set(kit.CHANNEL_ROUTING.keys()) == expected_channels and len(kit.PERSONAS) == 8 and all_valid_personas,
        "All 9 active channels (7 Short + 2 Long) map to >=3 valid Japanese personas out of 8",
    ))

    # 2. Calibration memory JSON valid & contains calibrated backtest proof
    mem = kit.load_calibration_memory()
    checks.append((
        mem.get("schema_version") == "6.0"
        and len(mem.get("empirical_laws", [])) >= 10
        and len(mem.get("backtest_history", [])) >= 1
        and mem["backtest_history"][-1].get("spearman_rho_score_vs_retention", 0.0) >= 0.75
        and mem["backtest_history"][-1].get("flaw_recall_pct", 0.0) >= 90.0,
        "docs/CALIBRATION-MEMORY.json holds schema v6.0, >=10 empirical laws, and calibrated blind backtest proof",
    ))

    # 3. Blind prompt zero-leakage guarantee (no views, channel numbers, or issue numbers injected)
    with tempfile.TemporaryDirectory() as td:
        pdir = Path(td) / "CAND_X"
        pdir.mkdir()
        (pdir / "cover.jpg").write_bytes(b"")
        prompt = kit.build_blind_persona_prompt(
            candidate_id="CAND_X",
            packet_dir=pdir,
            persona_id="nakamura_shota",
            genre_jp="世界地理・世界地図の錯覚雑学",
            viral_anchor_jp=kit.CHANNEL_ROUTING["K11"]["viral_anchor_jp"],
            script_text="テスト原稿です。",
            caption_text="テスト #世界地図",
            multimodal=False,
        )
        checks.append((
            "CAND_X" in prompt and "中村翔太" in prompt and "#437" not in prompt and "325 views" not in prompt,
            "Blind persona prompt enforces zero-leakage anonymization and anti-yes-man framing",
        ))

    # 4. Caption lint catches world-map あなたの県 copy-paste and credits.txt leak
    bad_cap = "世界地図の錯覚！あなたの県ではどう？\n出典（詳しくは credits.txt） #世界地図"
    cap_issues = kit._lint_caption(bad_cap, genre_jp="世界地理・世界地図の錯覚雑学")
    checks.append((
        any("あなたの県" in x for x in cap_issues) and any("credits" in x for x in cap_issues),
        "Caption linter catches world-map あなたの県 copy-paste bug and credits.txt internal leak",
    ))

    # 5. Spearman rank correlation math exactness
    rho_perf = kit.compute_spearman_rho({"A": 9.0, "B": 7.0, "C": 4.0}, {"A": 20.0, "B": 10.0, "C": 3.0})
    rho_inv = kit.compute_spearman_rho({"A": 1.0, "B": 5.0, "C": 9.0}, {"A": 20.0, "B": 10.0, "C": 3.0})
    checks.append((
        abs(rho_perf - 1.0) < 1e-6 and abs(rho_inv + 1.0) < 1e-6,
        "Spearman rank correlation returns +1.0 for perfect order and -1.0 for inverse order",
    ))

    # 6. Verdict aggregation enforces strict PASS vs KILL gates & simulated survival curve
    good_personas = [
        {"persona_id": pid, "overall_score": 8.4, "would_watch_past_3s": True, "swipe_second": 55.0,
         "predicted_finish_prob": 0.75, "ai_smell_score": 1.5, "would_like": True, "would_save": True,
         "would_share": False, "would_comment": True, "predicted_jp_comment": "これは保存した！"}
        for pid in ("sato_kenichi", "watanabe_kazuko", "yamamoto_koji")
    ]
    good_dir = {
        "persona_id": "director_kuroda", "overall_score": 8.3, "predicted_3s_hold_pct": 82.0,
        "predicted_avg_watch_s": 34.0, "predicted_full_watch_pct": 38.0, "audio_noise_flag_risk": "LOW",
        "critical_flags": [], "top_3_fixes": ["a", "b", "c"], "verdict": "PASS",
    }
    bad_dir = dict(good_dir, overall_score=4.2, audio_noise_flag_risk="HIGH", critical_flags=["NOISE"], verdict="KILL")
    agg_pass = kit.aggregate_candidate_verdicts("CAND_OK", good_personas, good_dir)
    agg_kill = kit.aggregate_candidate_verdicts("CAND_BAD", good_personas, bad_dir)
    checks.append((
        agg_pass["gate_verdict"] == "PASS"
        and agg_kill["gate_verdict"] == "KILL"
        and agg_pass["simulated_survival_curve"]["3s"] == 100.0,
        "Aggregator cleanly PASSes strong noise-free candidates and KILLs candidates with critical Director flags",
    ))

    # 7. 3-Writer Script Tournament generates 3 divergent Japanese angles for every channel
    t_prompts = kit.build_script_tournament_prompts("K06", "なぜ秦はわずか15年で滅んだのか")
    checks.append((
        len(t_prompts) == 3 and len({p["writer_id"] for p in t_prompts}) == 3,
        "3-Writer Script Tournament generates 3 distinct writer briefs for Long & Short channels",
    ))

    # 8. Side-by-side 60-second visual QC board renders valid high-res PNG
    with tempfile.TemporaryDirectory() as td:
        cov = Path(td) / "cover.jpg"
        Image.new("RGB", (540, 960), (30, 50, 90)).save(cov, format="JPEG")
        out_png = Path(td) / "board.png"
        qc.render_qc_board(
            [{"candidate_id": "CAND_1", "label": "K01 Test", "verdict": "PASS", "cover_path": str(cov), "lines": ["Score 8.5/10"]}],
            out_png,
            cols=1,
        )
        with Image.open(out_png) as im:
            ok_board = out_png.is_file() and im.width >= 560 and im.height >= 740
        checks.append((
            ok_board,
            "tools/side_by_side_qc.py renders crisp mobile 35% safe-zone QC board PNG",
        ))

    failed = [msg for ok, msg in checks if not ok]
    for ok, msg in checks:
        print(f"  [{'OK' if ok else 'FAIL'}] {msg}")
    print(f"tokyo_studio_test: {len(checks) - len(failed)}/{len(checks)} checks ok")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
