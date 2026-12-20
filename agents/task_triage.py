"""Agent 2 — Workflow & Task Triage Assistant (4-Mode Classifier + Effort×Impact).

Guardrails:
  - Irreversible or high-stakes actions (sending emails, deleting production data,
    legal/contract sign-off, salary negotiation, recording personal video) are
    ALWAYS locked to `Just Me` with `human_approval_required=True`.
"""

from __future__ import annotations

from datetime import date
from pathlib import Path
from typing import Any, Dict, List, Optional

from .store import load_json, save_json

STORE_FILE = "task_triage.json"

LOCKED_JUST_ME_TERMS = (
    "email", "send", "delete", "drop table", "production", "contract",
    "legal", "salary", "negotiate", "sign-off", "stakeholder", "video",
    "record", "publish", "transfer", "password", "token",
)
AUTOMATE_TERMS = ("audit", "check", "sync", "reminder", "digest", "export", "csv", "json", "link", "status", "log", "schedule")
DELEGATE_TERMS = ("format", "readme", "table", "changelog", "extract", "keyword", "template", "proofread", "rename")


def _load(base_dir: Optional[Path] = None, seed: bool = True) -> Dict[str, Any]:
    return load_json(STORE_FILE, {"tasks": []}, base_dir, seed=seed)


def _save(state: Dict[str, Any], base_dir: Optional[Path] = None) -> None:
    save_json(STORE_FILE, state, base_dir)


def classify_task(title: str, minutes: int = 30, impact: int = 3, effort: int = 2) -> Dict[str, Any]:
    """Classify a single task into Just Me / Delegate / Collaborate / Automate."""
    if not title.strip():
        raise ValueError("Task title cannot be empty.")
    if not (1 <= impact <= 5) or not (1 <= effort <= 5):
        raise ValueError("impact and effort must be integers between 1 and 5.")
    if minutes <= 0:
        raise ValueError("minutes must be positive.")

    low = title.lower()
    locked = any(term in low for term in LOCKED_JUST_ME_TERMS)
    if locked:
        mode = "Just Me"
        rationale = "High-stakes, irreversible, or personal-voice task — locked to human execution/approval."
        save_factor = 0.0
    elif any(term in low for term in AUTOMATE_TERMS):
        mode = "Automate"
        rationale = "Repeatable, rule-verifiable task suitable for scripts or scheduled workflows."
        save_factor = 0.70
    elif any(term in low for term in DELEGATE_TERMS):
        mode = "Delegate"
        rationale = "Bounded formatting or extraction task easy to check quickly via diff."
        save_factor = 0.45
    else:
        mode = "Collaborate"
        rationale = "Needs iterative thinking; draft with AI and keep final judgment human."
        save_factor = 0.25

    # Effort×Impact priority score (0..100)
    priority_score = min(100, max(10, round((impact * 18) + ((6 - effort) * 4) + (10 if locked else 0))))
    est_saved_min = round(minutes * save_factor, 1)

    return {
        "title": title.strip(),
        "minutes": minutes,
        "impact": impact,
        "effort": effort,
        "mode": mode,
        "human_approval_required": locked,
        "priority_score": priority_score,
        "est_saved_minutes": est_saved_min,
        "rationale": rationale,
    }


def add_task(
    title: str,
    minutes: int = 30,
    impact: int = 3,
    effort: int = 2,
    base_dir: Optional[Path] = None,
    seed: bool = True,
) -> Dict[str, Any]:
    state = _load(base_dir, seed=seed)
    classified = classify_task(title, minutes=minutes, impact=impact, effort=effort)
    task = {
        "id": f"T{len(state['tasks']) + 1:03d}",
        "status": "open",
        "created_on": date.today().isoformat(),
        **classified,
    }
    state["tasks"].append(task)
    _save(state, base_dir)
    return task


def list_tasks(status: Optional[str] = "open", base_dir: Optional[Path] = None, seed: bool = True) -> List[Dict[str, Any]]:
    tasks = _load(base_dir, seed=seed)["tasks"]
    if status:
        low = status.strip().lower()
        tasks = [t for t in tasks if t.get("status", "open").lower() == low]
    return sorted(tasks, key=lambda t: (-t["priority_score"], t["minutes"]))


def complete_task(task_id: str, base_dir: Optional[Path] = None, seed: bool = True) -> Dict[str, Any]:
    state = _load(base_dir, seed=seed)
    target = next((t for t in state["tasks"] if t["id"] == task_id), None)
    if target is None:
        raise KeyError(f"Task '{task_id}' not found.")
    target["status"] = "done"
    target["completed_on"] = date.today().isoformat()
    _save(state, base_dir)
    return target


def build_action_plan(base_dir: Optional[Path] = None, seed: bool = True) -> Dict[str, Any]:
    open_tasks = list_tasks(status="open", base_dir=base_dir, seed=seed)
    mode_counts = {"Just Me": 0, "Collaborate": 0, "Delegate": 0, "Automate": 0}
    for t in open_tasks:
        mode_counts[t["mode"]] = mode_counts.get(t["mode"], 0) + 1
    total_min = sum(t["minutes"] for t in open_tasks)
    saved_min = round(sum(t["est_saved_minutes"] for t in open_tasks), 1)
    lines = ["# Daily Triage Action Plan", ""]
    for idx, t in enumerate(open_tasks[:5], start=1):
        gate = " [HUMAN GATE]" if t["human_approval_required"] else ""
        lines.append(f"{idx}. **{t['title']}**{gate} (`{t['mode']}`, score `{t['priority_score']}`, `{t['minutes']}m`)")
    return {
        "open_count": len(open_tasks),
        "total_minutes": total_min,
        "est_saved_minutes": saved_min,
        "mode_counts": mode_counts,
        "markdown": "\n".join(lines),
    }
