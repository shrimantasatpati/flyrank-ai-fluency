"""Agent 1 — Study & Research Coach (ML/AI Papers, SM-2 Flashcards & Quiz Prep).

Guardrails:
  - Only answers/quizzes from records stored in the local library; never invents
    citations, DOIs, or page numbers for unknown papers.
  - Rejects quality scores outside [0, 5] for SM-2 spaced repetition.
"""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional

from .store import load_json, save_json

STORE_FILE = "study_coach.json"
DEFAULT_STATE: Dict[str, Any] = {"papers": [], "cards": [], "sessions": []}


def _load(base_dir: Optional[Path] = None, seed: bool = True) -> Dict[str, Any]:
    return load_json(STORE_FILE, {"papers": [], "cards": [], "sessions": []}, base_dir, seed=seed)


def _save(state: Dict[str, Any], base_dir: Optional[Path] = None) -> None:
    save_json(STORE_FILE, state, base_dir)


def list_papers(tag: Optional[str] = None, base_dir: Optional[Path] = None, seed: bool = True) -> List[Dict[str, Any]]:
    papers = _load(base_dir, seed=seed)["papers"]
    if tag:
        low = tag.strip().lower()
        papers = [p for p in papers if any(low == t.lower() for t in p.get("tags", []))]
    return papers


def add_paper(
    title: str,
    topic: str,
    key_takeaway: str,
    source_url: str = "",
    tags: Optional[List[str]] = None,
    base_dir: Optional[Path] = None,
    seed: bool = True,
) -> Dict[str, Any]:
    title = title.strip()
    if not title or not key_takeaway.strip():
        raise ValueError("Paper title and key_takeaway are required.")
    state = _load(base_dir, seed=seed)
    paper_id = f"P{len(state['papers']) + 1:03d}"
    entry = {
        "id": paper_id,
        "title": title,
        "topic": topic.strip() or "general",
        "key_takeaway": key_takeaway.strip(),
        "source_url": source_url.strip(),
        "tags": [t.strip().lower() for t in (tags or []) if t.strip()],
        "added_on": date.today().isoformat(),
    }
    state["papers"].append(entry)
    _save(state, base_dir)
    return entry


def add_flashcard(
    question: str,
    answer: str,
    topic: str = "general",
    base_dir: Optional[Path] = None,
    seed: bool = True,
) -> Dict[str, Any]:
    if not question.strip() or not answer.strip():
        raise ValueError("Both question and answer are required.")
    state = _load(base_dir, seed=seed)
    card_id = f"C{len(state['cards']) + 1:03d}"
    card = {
        "id": card_id,
        "topic": topic.strip() or "general",
        "question": question.strip(),
        "answer": answer.strip(),
        "reps": 0,
        "interval_days": 0,
        "ease": 2.5,
        "due": date.today().isoformat(),
    }
    state["cards"].append(card)
    _save(state, base_dir)
    return card


def get_due_flashcards(as_of: Optional[str] = None, base_dir: Optional[Path] = None, seed: bool = True) -> List[Dict[str, Any]]:
    cutoff = as_of or date.today().isoformat()
    cards = _load(base_dir, seed=seed)["cards"]
    return [c for c in cards if c.get("due", "1970-01-01") <= cutoff]


def review_flashcard(
    card_id: str,
    quality: int,
    today: Optional[date] = None,
    base_dir: Optional[Path] = None,
    seed: bool = True,
) -> Dict[str, Any]:
    """Update SM-2 scheduling for a flashcard (quality integer 0..5)."""
    if not isinstance(quality, int) or isinstance(quality, bool) or not (0 <= quality <= 5):
        raise ValueError("SM-2 quality score must be an integer between 0 and 5.")
    state = _load(base_dir, seed=seed)
    target = next((c for c in state["cards"] if c["id"] == card_id), None)
    if target is None:
        raise KeyError(f"Flashcard '{card_id}' not found.")

    ref_date = today or date.today()
    ease = float(target.get("ease", 2.5))
    reps = int(target.get("reps", 0))
    interval = int(target.get("interval_days", 0))

    if quality < 3:
        reps = 0
        interval = 1
    else:
        if reps == 0:
            interval = 1
        elif reps == 1:
            interval = 6
        else:
            interval = max(1, round(interval * ease))
        reps += 1

    ease = max(1.3, round(ease + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)), 3))
    target["reps"] = reps
    target["interval_days"] = interval
    target["ease"] = ease
    target["due"] = (ref_date + timedelta(days=interval)).isoformat()

    state["sessions"].append({
        "date": ref_date.isoformat(),
        "card_id": card_id,
        "quality": quality,
        "next_due": target["due"],
    })
    _save(state, base_dir)
    return target


def build_quiz(topic: Optional[str] = None, limit: int = 3, base_dir: Optional[Path] = None, seed: bool = True) -> Dict[str, Any]:
    """Generate recall questions grounded strictly in saved library notes."""
    state = _load(base_dir, seed=seed)
    if topic:
        low = topic.strip().lower()
        cards = [c for c in state["cards"] if low in c["topic"].lower() or low in c["question"].lower()]
        papers = [p for p in state["papers"] if low in p["topic"].lower() or low in " ".join(p.get("tags", [])).lower() or low in p["title"].lower()]
    else:
        cards = state["cards"]
        papers = state["papers"]

    if not cards and not papers:
        return {
            "grounded": False,
            "message": f"No saved study notes or papers found for topic '{topic}'. Add notes first — I will not invent citations or facts.",
            "questions": [],
        }

    questions: List[Dict[str, str]] = []
    for c in cards[:limit]:
        questions.append({
            "source_id": c["id"],
            "topic": c["topic"],
            "prompt": c["question"],
            "reference_answer": c["answer"],
        })
    for p in papers:
        if len(questions) >= limit:
            break
        questions.append({
            "source_id": p["id"],
            "topic": p["topic"],
            "prompt": f"From '{p['title']}', what is the main takeaway and one limitation to keep in mind?",
            "reference_answer": p["key_takeaway"],
        })
    return {"grounded": True, "count": len(questions), "questions": questions}


def get_summary(base_dir: Optional[Path] = None, seed: bool = True) -> Dict[str, Any]:
    state = _load(base_dir, seed=seed)
    today_iso = date.today().isoformat()
    due_count = sum(1 for c in state["cards"] if c.get("due", "1970-01-01") <= today_iso)
    return {
        "papers_saved": len(state["papers"]),
        "flashcards_total": len(state["cards"]),
        "flashcards_due_today": due_count,
        "review_sessions_logged": len(state["sessions"]),
    }
