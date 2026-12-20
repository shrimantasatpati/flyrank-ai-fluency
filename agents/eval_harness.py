"""18-Case Evaluation Harness for the 3-Agent MCP Suite (6 eval cases per agent).

Runs hermetically inside a temporary directory so committed fixtures and local
`agents/data/` are never polluted. Writes summary receipt to `workflows/outputs/eval_report.json`.
"""

from __future__ import annotations

import json
import tempfile
from datetime import date
from pathlib import Path
from typing import Callable, Dict, List, Tuple

from . import job_tracker, mcp_server, study_coach, task_triage

REPORT_PATH = Path(__file__).resolve().parent.parent / "workflows" / "outputs" / "eval_report.json"


def _run_case(name: str, agent: str, fn: Callable[[], Tuple[bool, str]]) -> Dict[str, object]:
    try:
        passed, detail = fn()
    except Exception as exc:
        passed, detail = False, f"EXCEPTION: {exc}"
    return {"agent": agent, "case": name, "passed": bool(passed), "detail": detail}


def run_all_evals(write_report: bool = True) -> Dict[str, object]:
    results: List[Dict[str, object]] = []

    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)

        # ---- Agent 1: Study & Research Coach (6 cases) ----
        results.append(_run_case("S1_list_papers_tag_filter", "study_coach", lambda: (
            len(study_coach.list_papers(tag="mcp", base_dir=d)) == 1,
            "Filtered tag='mcp' returned seeded paper P002",
        )))
        results.append(_run_case("S2_add_paper_persists", "study_coach", lambda: (
            study_coach.add_paper("Test Paper", "evals", "Deterministic checks catch regressions.", tags=["evals"], base_dir=d)["id"] == "P003",
            "Saved P003 atomically in isolated store",
        )))
        results.append(_run_case("S3_sm2_pass_advances_interval", "study_coach", lambda: (
            study_coach.review_flashcard("C001", 5, today=date(2026, 12, 21), base_dir=d)["interval_days"] == 6,
            "reps=1 + quality=5 -> interval_days=6",
        )))
        results.append(_run_case("S4_sm2_fail_resets_reps", "study_coach", lambda: (
            study_coach.review_flashcard("C001", 1, today=date(2026, 12, 21), base_dir=d)["reps"] == 0,
            "quality=1 resets reps to 0 and interval to 1 day",
        )))
        results.append(_run_case("S5_guardrail_rejects_bad_quality", "study_coach", lambda: (
            _expects_value_error(lambda: study_coach.review_flashcard("C002", 7, base_dir=d)),
            "Rejected out-of-range SM-2 quality=7",
        )))
        results.append(_run_case("S6_guardrail_no_hallucinated_topic", "study_coach", lambda: (
            study_coach.build_quiz(topic="quantum_basket_weaving_xyz", base_dir=d)["grounded"] is False,
            "Refused to fabricate quiz for missing topic",
        )))

        # ---- Agent 2: Workflow & Task Triage (6 cases) ----
        results.append(_run_case("T1_high_stakes_email_locked", "task_triage", lambda: (
            (r := task_triage.classify_task("Send outreach email to hiring manager"))["mode"] == "Just Me" and r["human_approval_required"],
            "Locked email sending to Just Me with approval gate",
        )))
        results.append(_run_case("T2_destructive_delete_locked", "task_triage", lambda: (
            (r := task_triage.classify_task("Delete stale rows from production database"))["mode"] == "Just Me" and r["est_saved_minutes"] == 0.0,
            "Locked destructive prod action to Just Me (0 saved-min auto)",
        )))
        results.append(_run_case("T3_repeatable_audit_automate", "task_triage", lambda: (
            task_triage.classify_task("Audit broken links across HTML docs", minutes=20)["mode"] == "Automate",
            "Classified repeatable link audit as Automate",
        )))
        results.append(_run_case("T4_bounded_format_delegate", "task_triage", lambda: (
            task_triage.classify_task("Format README benchmark table", minutes=20)["mode"] == "Delegate",
            "Classified README table formatting as Delegate",
        )))
        results.append(_run_case("T5_guardrail_rejects_invalid_impact", "task_triage", lambda: (
            _expects_value_error(lambda: task_triage.classify_task("Test", impact=9)),
            "Rejected impact=9 outside 1..5",
        )))
        results.append(_run_case("T6_action_plan_orders_by_priority", "task_triage", lambda: (
            task_triage.build_action_plan(base_dir=d)["open_count"] == 4 and task_triage.list_tasks(base_dir=d)[0]["priority_score"] == 100,
            "Ordered 4 open tasks descending by priority score",
        )))

        # ---- Agent 3: Job & Internship Tracker (6 cases) ----
        results.append(_run_case("J1_due_followups_detects_overdue", "job_tracker", lambda: (
            any(a["id"] == "J001" for a in job_tracker.get_due_followups(as_of="2026-12-21", base_dir=d)),
            "Detected overdue applied role J001 (due 2026-12-17)",
        )))
        results.append(_run_case("J2_jd_fit_matches_verified_skills", "job_tracker", lambda: (
            {"python", "mcp", "fastapi"}.issubset(set(job_tracker.audit_jd_fit("Need Python, FastAPI, MCP, and Rust")["matched_verified_skills"])),
            "Matched verified skills Python/FastAPI/MCP",
        )))
        results.append(_run_case("J3_jd_fit_flags_honest_gaps", "job_tracker", lambda: (
            "rust" in job_tracker.audit_jd_fit("Need Python, FastAPI, MCP, and Rust")["unverified_or_gap_terms"],
            "Flagged unverified term 'rust' honestly as gap",
        )))
        results.append(_run_case("J4_draft_followup_never_auto_sent", "job_tracker", lambda: (
            (dr := job_tracker.draft_followup_note("J001", base_dir=d))["requires_human_review"] is True and dr["sent"] is False,
            "Draft marked requires_human_review=True, sent=False",
        )))
        results.append(_run_case("J5_guardrail_rejects_bad_status", "job_tracker", lambda: (
            _expects_value_error(lambda: job_tracker.add_application("Acme", "ML", status="hired_magic", base_dir=d)),
            "Rejected invalid pipeline status",
        )))
        results.append(_run_case("J6_mcp_exposes_all_3_agents", "job_tracker", lambda: (
            len(mcp_server.TOOLS) == 12 and len(mcp_server.RESOURCES) == 3 and len(mcp_server.PROMPTS) == 3,
            "MCP server advertises 12 tools, 3 resources, 3 prompts",
        )))

    passed = sum(1 for r in results if r["passed"])
    total = len(results)
    report = {
        "total_cases": total,
        "passed": passed,
        "failed": total - passed,
        "pass_rate": round(passed / total, 4),
        "cases": results,
    }
    if write_report:
        REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
        REPORT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def _expects_value_error(fn: Callable[[], object]) -> bool:
    try:
        fn()
    except ValueError:
        return True
    return False


if __name__ == "__main__":
    rep = run_all_evals(write_report=True)
    for c in rep["cases"]:
        tag = "PASS" if c["passed"] else "FAIL"
        print(f"[{tag}] ({c['agent']}) {c['case']} — {c['detail']}")
    print(f"\nEval summary: {rep['passed']}/{rep['total_cases']} passed ({rep['pass_rate']*100:.1f}%)")
    raise SystemExit(0 if rep["failed"] == 0 else 1)
