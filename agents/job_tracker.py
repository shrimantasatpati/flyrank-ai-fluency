"""Agent 3 — Job & Internship Application Tracker + JD Keyword-Fit Auditor.

Guardrails:
  - Never submits applications or sends outreach emails automatically.
  - Draft outreach notes always carry `requires_human_review=True` and only
    reference verified skills listed in `VERIFIED_SKILLS`.
"""

from __future__ import annotations

import re
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional

from .store import load_json, save_json

STORE_FILE = "job_tracker.json"
VALID_STATUSES = ("saved", "applied", "screening", "interview", "offer", "closed")

# Verified skills strictly grounded in Shrimanta Satpati's public GitHub profile & FlyRank repos
VERIFIED_SKILLS = [
    "python", "sql", "machine learning", "ml", "llm", "llms", "agentic ai",
    "mcp", "model context protocol", "fastapi", "next.js", "duckdb",
    "scikit-learn", "pandas", "numpy", "evaluation", "feature engineering",
    "rag", "gemini", "groq", "whisper", "streamlit", "github actions", "ci",
    "git", "data science", "gen ai", "generative ai", "prompt engineering",
]


def _load(base_dir: Optional[Path] = None, seed: bool = True) -> Dict[str, Any]:
    return load_json(STORE_FILE, {"applications": []}, base_dir, seed=seed)


def _save(state: Dict[str, Any], base_dir: Optional[Path] = None) -> None:
    save_json(STORE_FILE, state, base_dir)


def add_application(
    company: str,
    role: str,
    status: str = "saved",
    follow_up_days: int = 7,
    notes: str = "",
    base_dir: Optional[Path] = None,
    seed: bool = True,
) -> Dict[str, Any]:
    status_norm = status.strip().lower()
    if status_norm not in VALID_STATUSES:
        raise ValueError(f"Invalid status '{status}'. Allowed: {', '.join(VALID_STATUSES)}")
    if not company.strip() or not role.strip():
        raise ValueError("company and role are required.")
    state = _load(base_dir, seed=seed)
    today = date.today()
    entry = {
        "id": f"J{len(state['applications']) + 1:03d}",
        "company": company.strip(),
        "role": role.strip(),
        "status": status_norm,
        "updated_on": today.isoformat(),
        "follow_up_on": (today + timedelta(days=max(0, follow_up_days))).isoformat(),
        "notes": notes.strip(),
        "auto_submit_allowed": False,
    }
    state["applications"].append(entry)
    _save(state, base_dir)
    return entry


def update_status(app_id: str, new_status: str, notes: str = "", base_dir: Optional[Path] = None, seed: bool = True) -> Dict[str, Any]:
    status_norm = new_status.strip().lower()
    if status_norm not in VALID_STATUSES:
        raise ValueError(f"Invalid status '{new_status}'. Allowed: {', '.join(VALID_STATUSES)}")
    state = _load(base_dir, seed=seed)
    target = next((a for a in state["applications"] if a["id"] == app_id), None)
    if target is None:
        raise KeyError(f"Application '{app_id}' not found.")
    target["status"] = status_norm
    target["updated_on"] = date.today().isoformat()
    if notes.strip():
        target["notes"] = notes.strip()
    _save(state, base_dir)
    return target


def list_applications(status: Optional[str] = None, base_dir: Optional[Path] = None, seed: bool = True) -> List[Dict[str, Any]]:
    apps = _load(base_dir, seed=seed)["applications"]
    if status:
        low = status.strip().lower()
        apps = [a for a in apps if a.get("status", "").lower() == low]
    return apps


def get_due_followups(as_of: Optional[str] = None, base_dir: Optional[Path] = None, seed: bool = True) -> List[Dict[str, Any]]:
    cutoff = as_of or date.today().isoformat()
    apps = _load(base_dir, seed=seed)["applications"]
    return [
        a for a in apps
        if a.get("status") in ("applied", "screening", "interview")
        and a.get("follow_up_on", "9999-12-31") <= cutoff
    ]


def audit_jd_fit(jd_text: str, extra_verified_skills: Optional[List[str]] = None) -> Dict[str, Any]:
    """Check a job description against strictly verified skills (no keyword stuffing)."""
    if not jd_text.strip():
        raise ValueError("jd_text cannot be empty.")
    low = jd_text.lower()
    verified = sorted(set(VERIFIED_SKILLS + [s.lower() for s in (extra_verified_skills or [])]))

    matched: List[str] = []
    for skill in verified:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, low):
            matched.append(skill)

    # Flag common skills mentioned in JD that are NOT in our verified list
    watch_terms = [
        "kubernetes", "rust", "go", "terraform", "pytorch", "spark", "airflow",
        "kafka", "snowflake", "databricks", "java", "c++", "typescript", "docker",
    ]
    gaps = [w for w in watch_terms if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", low) and w not in verified]

    denom = len(matched) + len(gaps)
    fit_ratio = round(len(matched) / denom, 3) if denom else 0.0
    return {
        "matched_verified_skills": matched,
        "unverified_or_gap_terms": gaps,
        "fit_score_ratio": fit_ratio,
        "note": "Directional keyword check only — never claim unverified gap terms on a CV.",
    }


def draft_followup_note(app_id: str, base_dir: Optional[Path] = None, seed: bool = True) -> Dict[str, Any]:
    """Generate a concise human-reviewable follow-up email draft (never auto-sent)."""
    state = _load(base_dir, seed=seed)
    target = next((a for a in state["applications"] if a["id"] == app_id), None)
    if target is None:
        raise KeyError(f"Application '{app_id}' not found.")
    body = (
        f"Subject: Following up — {target['role']} application\n\n"
        f"Hi {target['company']} team,\n\n"
        f"I wanted to briefly follow up on my application for the {target['role']} role "
        f"(currently noted as '{target['status']}'). My recent public work includes a "
        f"leakage-audited search ranking study on 102,917 sealed holdout pages "
        f"(https://shrimantasatpati.github.io/flyrank-ml-internship/) and a local-first "
        f"3-agent MCP server (https://github.com/shrimantasatpati/flyrank-ai-fluency).\n\n"
        f"Happy to share any extra details if helpful.\n\n"
        f"Best,\nShrimanta Satpati"
    )
    return {
        "app_id": app_id,
        "company": target["company"],
        "requires_human_review": True,
        "sent": False,
        "draft": body,
    }
