"""Unified CLI for the 3-Agent Personal Assistant Suite (FL-07).

Examples:
    python -m agents.cli demo
    python -m agents.cli study due
    python -m agents.cli triage plan
    python -m agents.cli jobs audit "Looking for Python, FastAPI, MCP, LLM, and Rust"
"""

from __future__ import annotations

import argparse
import json

from . import job_tracker, study_coach, task_triage


def run_demo() -> None:
    print("=== [1/3] Study & Research Coach ===")
    print(json.dumps(study_coach.get_summary(), indent=2))
    print(json.dumps(study_coach.build_quiz(topic="mcp", limit=2), indent=2))

    print("\n=== [2/3] Workflow & Task Triage ===")
    print(task_triage.build_action_plan()["markdown"])

    print("\n=== [3/3] Job & Internship Tracker ===")
    print("Due follow-ups:", json.dumps(job_tracker.get_due_followups(), indent=2))
    sample_jd = "Seeking an Applied AI Engineer with Python, FastAPI, MCP, LLM evaluation, and Rust."
    print("Sample JD audit:", json.dumps(job_tracker.audit_jd_fit(sample_jd), indent=2))
    print("Draft follow-up (human review required):")
    print(job_tracker.draft_followup_note("J001")["draft"])


def main() -> None:
    parser = argparse.ArgumentParser(description="FlyRank AI Fluency — 3-Agent Personal Assistant CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("demo", help="Run a clean read-only showcase of all 3 agents")

    p_study = sub.add_parser("study", help="Study & Research Coach")
    s_sub = p_study.add_subparsers(dest="action", required=True)
    s_sub.add_parser("summary")
    s_sub.add_parser("due")
    s_quiz = s_sub.add_parser("quiz")
    s_quiz.add_argument("--topic", default=None)
    s_quiz.add_argument("--limit", type=int, default=3)

    p_triage = sub.add_parser("triage", help="Workflow & Task Triage")
    t_sub = p_triage.add_subparsers(dest="action", required=True)
    t_sub.add_parser("plan")
    t_cls = t_sub.add_parser("classify")
    t_cls.add_argument("title")
    t_cls.add_argument("--minutes", type=int, default=30)
    t_cls.add_argument("--impact", type=int, default=3)
    t_cls.add_argument("--effort", type=int, default=2)

    p_jobs = sub.add_parser("jobs", help="Job & Internship Tracker")
    j_sub = p_jobs.add_subparsers(dest="action", required=True)
    j_sub.add_parser("list")
    j_sub.add_parser("due")
    j_audit = j_sub.add_parser("audit")
    j_audit.add_argument("jd_text")
    j_draft = j_sub.add_parser("draft")
    j_draft.add_argument("app_id")

    args = parser.parse_args()
    if args.cmd == "demo":
        run_demo()
    elif args.cmd == "study":
        if args.action == "summary":
            print(json.dumps(study_coach.get_summary(), indent=2))
        elif args.action == "due":
            print(json.dumps(study_coach.get_due_flashcards(), indent=2))
        elif args.action == "quiz":
            print(json.dumps(study_coach.build_quiz(topic=args.topic, limit=args.limit), indent=2))
    elif args.cmd == "triage":
        if args.action == "plan":
            print(task_triage.build_action_plan()["markdown"])
        elif args.action == "classify":
            print(json.dumps(task_triage.classify_task(args.title, args.minutes, args.impact, args.effort), indent=2))
    elif args.cmd == "jobs":
        if args.action == "list":
            print(json.dumps(job_tracker.list_applications(), indent=2))
        elif args.action == "due":
            print(json.dumps(job_tracker.get_due_followups(), indent=2))
        elif args.action == "audit":
            print(json.dumps(job_tracker.audit_jd_fit(args.jd_text), indent=2))
        elif args.action == "draft":
            print(json.dumps(job_tracker.draft_followup_note(args.app_id), indent=2))


if __name__ == "__main__":
    main()
