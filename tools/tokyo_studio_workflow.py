"""Tokyo Studio v6.0 — Reusable Multi-Agent Workflow (`tools/tokyo_studio_workflow.py`).

Executed via the Antigravity `run_workflow` tool. Reads a zero-leakage jobs JSON prepared by
`tools/jp_panel_kit.py prepare-blind-jobs` and fans out completely isolated Japanese Audience
Persona agents + Director 黒田誠 in parallel with incremental disk checkpointing so partial
progress is never lost even on long multimodal batches.

Args:
  jobs_path (str, required): Absolute path to jobs JSON prepared by jp_panel_kit.py.
  out_path (str, required): Absolute path where structured verdicts JSON will be written.
  persona_model (str, optional): Model tier for Japanese audience personas (default: "inherit").
  director_model (str, optional): Model tier for Director Kuroda (default: "inherit").
  max_seconds (int, optional): Wall-clock safety cap in seconds (default: 1200).
  per_agent_seconds (int, optional): Per-agent wall-clock cap in seconds (default: 420).
"""
import json
from pathlib import Path

jobs_path = Path(args["jobs_path"])
out_path = Path(args["out_path"])
persona_model = args.get("persona_model", "inherit")
director_model = args.get("director_model", "inherit")
max_seconds = int(args.get("max_seconds", 1200))
per_agent_seconds = int(args.get("per_agent_seconds", 420))

doc = json.loads(jobs_path.read_text(encoding="utf-8"))
jobs = doc["jobs"]
objective = doc.get("objective", {})

log(f"Loaded {len(jobs)} isolated blind jobs across {len(objective)} candidates.")

raw = {}
errors = []


def flush_checkpoint():
    payload = {
        "jobs_path": str(jobs_path),
        "objective": objective,
        "raw": raw,
        "errors": errors,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


async def run_single_judge(job):
    model_tier = director_model if job["kind"] == "director" else persona_model
    cid = job["candidate_id"]
    pid = job["persona_id"]
    prompt = (
        job["prompt"]
        + "\n\n【実行上の注意】read_file の呼び出しは並列実行して時間を短縮し、確認完了後は必ず `finish` ツールに厳密な JSON を渡して完了せよ。"
    )
    for attempt in range(2):
        try:
            res = await with_budget(
                lambda: agent(
                    prompt=prompt,
                    schema=job["schema"],
                    role=job["role"] if attempt == 0 else f"{job['role']} (Retry)",
                    model=model_tier,
                ),
                max_seconds=per_agent_seconds,
            )
            bucket = raw.setdefault(cid, {"personas": [], "director": None})
            if job["kind"] == "director":
                bucket["director"] = res
            else:
                bucket["personas"].append(res)
            flush_checkpoint()
            return {"ok": True, "candidate_id": cid, "persona_id": pid}
        except BudgetExceeded:
            if attempt == 0:
                log(f"WARN {job['role']} timed out at {per_agent_seconds}s, retrying once...")
                continue
            errors.append({"candidate_id": cid, "persona_id": pid, "error": f"timeout>{per_agent_seconds}s"})
            flush_checkpoint()
            return {"ok": False, "candidate_id": cid, "persona_id": pid, "error": "timeout"}
        except Exception as exc:
            log(f"WARN {job['role']} attempt {attempt + 1} failed: {exc}")
            if attempt == 1:
                errors.append({"candidate_id": cid, "persona_id": pid, "error": str(exc)})
                flush_checkpoint()
                return {"ok": False, "candidate_id": cid, "persona_id": pid, "error": str(exc)}


async def execute_all(scope):
    phase("Tokyo Studio v6.0 — Parallel Blind Multimodal Panel & Director Audit")
    outcomes = await parallel(jobs, run_single_judge)
    log("Total workflow tokens:", tokens_used(scope))
    return outcomes


all_outcomes = await with_budget(
    execute_all,
    max_agents=len(jobs) * 2 + 4,
    max_seconds=max_seconds,
)

flush_checkpoint()
ok_count = sum(1 for o in all_outcomes if o["ok"])
log(f"Completed {ok_count}/{len(jobs)} isolated blind audits -> {out_path}")
print(json.dumps({"completed": ok_count, "total": len(jobs), "errors": len(errors), "out_path": str(out_path)}))
