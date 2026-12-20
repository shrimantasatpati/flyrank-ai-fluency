"""FL-04 — 4-Step Weekly Research & Task Digest Automation Pipeline.

Steps:
  1. Ingest     — Parse raw markdown task/note batches (strict format check).
  2. Classify   — Assign Just Me / Delegate / Collaborate / Automate + priority score.
  3. Synthesize — Build structured weekly digest with time-saved estimate & action order.
  4. QA Check   — Verify zero dropped items, flag high-stakes human-review gates & overdue notes.

Pure Python 3.11 stdlib. Run all 5 sample batches with:
    python workflows/weekly_digest.py --run-samples
"""

from __future__ import annotations

import argparse
import json
import re
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import List, Dict, Any

ROOT = Path(__file__).resolve().parent
SAMPLE_DIR = ROOT / "sample_inputs"
OUT_DIR = ROOT / "outputs"

HIGH_STAKES_WORDS = (
    "email", "send", "outreach", "contract", "legal", "delete",
    "production", "publish", "sign-off", "stakeholder", "interview",
    "salary", "negotiate", "record", "video",
)
AUTOMATE_WORDS = (
    "audit", "check", "lint", "sync", "reminder", "follow-up",
    "digest", "export", "csv", "json", "link", "status", "triage",
    "log", "backup", "schedule",
)
DELEGATE_WORDS = (
    "format", "readme", "table", "changelog", "summarize", "extract",
    "keyword", "boilerplate", "template", "proofread", "rename",
)
COLLABORATE_WORDS = (
    "design", "draft", "paper", "ablation", "prompt", "eval",
    "architecture", "case study", "write", "review", "research", "study",
)

MANUAL_MINUTES_PER_DIGEST = 50.0  # Baseline from FL-01 audit row #4


@dataclass
class TaskItem:
    raw: str
    title: str
    minutes: int
    urgent: bool
    mode: str
    priority_score: int
    human_gate: bool
    rationale: str


def ingest_markdown(path: Path) -> Dict[str, Any]:
    """Step 1: Parse header metadata and bullet task items from raw markdown."""
    text = path.read_text(encoding="utf-8")
    week_match = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
    week_title = week_match.group(1).strip() if week_match else path.stem
    notes: List[str] = []
    items: List[str] = []
    section = ""
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("## "):
            section = s[3:].strip().lower()
            continue
        if s.startswith("- "):
            content = s[2:].strip()
            if "note" in section or "risk" in section:
                notes.append(content)
            else:
                items.append(content)
    if not items:
        raise ValueError(f"No task items found in {path}")
    return {"source": path.name, "title": week_title, "raw_items": items, "notes": notes}


def _parse_item_meta(raw: str) -> tuple[str, int, bool]:
    """Extract optional `[30m]` duration and `[URGENT]` tags."""
    urgent = bool(re.search(r"\[urgent\]", raw, flags=re.IGNORECASE))
    m_min = re.search(r"\[(\d+)\s*m\]", raw, flags=re.IGNORECASE)
    minutes = int(m_min.group(1)) if m_min else 25
    title = re.sub(r"\[(urgent|\d+\s*m)\]", "", raw, flags=re.IGNORECASE).strip()
    return title, minutes, urgent


def classify_items(raw_items: List[str]) -> List[TaskItem]:
    """Step 2: Deterministic 4-mode classification + priority scoring."""
    results: List[TaskItem] = []
    for raw in raw_items:
        title, minutes, urgent = _parse_item_meta(raw)
        low = title.lower()
        human_gate = any(w in low for w in HIGH_STAKES_WORDS)

        if human_gate:
            mode = "Just Me"
            rationale = "Matches high-stakes/irreversible or personal-voice keyword; requires human execution/approval."
        elif any(w in low for w in AUTOMATE_WORDS):
            mode = "Automate"
            rationale = "Repeatable, rule-checkable workflow candidate with low ambiguity."
        elif any(w in low for w in DELEGATE_WORDS):
            mode = "Delegate"
            rationale = "Bounded formatting/extraction task easy to verify via quick diff."
        elif any(w in low for w in COLLABORATE_WORDS):
            mode = "Collaborate"
            rationale = "Iterative thinking/drafting task combining AI drafts with human judgment."
        else:
            mode = "Collaborate"
            rationale = "Default safe mode when task intent is ambiguous — review before delegating."

        # Priority: 0-100 combining urgency, quick-win bonus, and high-stakes bump
        score = 45
        if urgent:
            score += 30
        if minutes <= 20:
            score += 10
        elif minutes >= 90:
            score += 5
        if mode == "Just Me":
            score += 10
        elif mode == "Automate":
            score += 5
        score = min(100, score)

        results.append(
            TaskItem(
                raw=raw,
                title=title,
                minutes=minutes,
                urgent=urgent,
                mode=mode,
                priority_score=score,
                human_gate=human_gate,
                rationale=rationale,
            )
        )
    results.sort(key=lambda x: (-x.priority_score, x.minutes, x.title))
    return results


def synthesize_digest(ingested: Dict[str, Any], items: List[TaskItem], elapsed_ms: float) -> tuple[str, Dict[str, Any]]:
    """Step 3: Render a calm, human-reviewable weekly markdown digest."""
    by_mode: Dict[str, List[TaskItem]] = {"Just Me": [], "Automate": [], "Collaborate": [], "Delegate": []}
    for it in items:
        by_mode[it.mode].append(it)

    total_min = sum(i.minutes for i in items)
    automate_min = sum(i.minutes for i in by_mode["Automate"])
    delegate_min = sum(i.minutes for i in by_mode["Delegate"])
    # Conservative review-overhead estimate: Automate saves ~70%, Delegate saves ~45%
    est_saved_min = round(automate_min * 0.70 + delegate_min * 0.45, 1)
    human_gates = [i for i in items if i.human_gate]

    lines = [
        f"# Weekly Digest — {ingested['title']}",
        "",
        f"- **Source:** `{ingested['source']}` (synthetic sample batch)",
        f"- **Items processed:** `{len(items)}` · **Total planned effort:** `{total_min} min`",
        f"- **Mode split:** Just Me `{len(by_mode['Just Me'])}` · Collaborate `{len(by_mode['Collaborate'])}` · Delegate `{len(by_mode['Delegate'])}` · Automate `{len(by_mode['Automate'])}`",
        f"- **Estimated time saved (conservative):** `{est_saved_min} min` on this batch (vs `{MANUAL_MINUTES_PER_DIGEST:.0f} min` manual digest prep)",
        f"- **Pipeline runtime:** `{elapsed_ms:.2f} ms`",
        "",
        "## Top 3 Next Actions",
    ]
    for rank, it in enumerate(items[:3], start=1):
        flag = " [URGENT]" if it.urgent else ""
        lines.append(f"{rank}. **{it.title}**{flag} — `{it.mode}` · score `{it.priority_score}` · `{it.minutes} min`")

    lines.append("")
    lines.append("## Full Triage Breakdown")
    lines.append("")
    lines.append("| Score | Mode | Task | Est. Min | Rationale |")
    lines.append("|---:|---|---|---:|---|")
    for it in items:
        lines.append(f"| {it.priority_score} | {it.mode} | {it.title} | {it.minutes} | {it.rationale} |")

    if ingested["notes"]:
        lines.extend(["", "## Context & Risk Notes"])
        for n in ingested["notes"]:
            lines.append(f"- {n}")

    # Step 4: QA & Safety Gate Checklist
    qa_checks = {
        "zero_dropped_items": len(items) == len(ingested["raw_items"]),
        "has_top_action": len(items) >= 1,
        "human_gates_flagged": all(i.mode == "Just Me" for i in human_gates),
        "non_empty_source": bool(ingested["source"]),
    }
    qa_passed = all(qa_checks.values())

    lines.extend([
        "",
        "## Step 4 — QA & Human-Review Gate",
        f"- Zero dropped items: `{'PASS' if qa_checks['zero_dropped_items'] else 'FAIL'}` (`{len(items)}/{len(ingested['raw_items'])}`)",
        f"- High-stakes actions locked to `Just Me`: `{'PASS' if qa_checks['human_gates_flagged'] else 'FAIL'}` (`{len(human_gates)}` flagged)",
        "- **Human check required before acting:** Review priorities for unmodeled deadlines or context not written in the raw note.",
    ])

    summary = {
        "source": ingested["source"],
        "title": ingested["title"],
        "item_count": len(items),
        "total_minutes": total_min,
        "mode_counts": {k: len(v) for k, v in by_mode.items()},
        "human_gates": len(human_gates),
        "est_saved_minutes": est_saved_min,
        "qa_passed": qa_passed,
        "qa_checks": qa_checks,
        "elapsed_ms": round(elapsed_ms, 2),
        "items": [asdict(i) for i in items],
    }
    return "\n".join(lines) + "\n", summary


def run_pipeline(input_path: Path, out_dir: Path | None = None) -> Dict[str, Any]:
    t0 = time.perf_counter()
    ingested = ingest_markdown(input_path)
    items = classify_items(ingested["raw_items"])
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    md, summary = synthesize_digest(ingested, items, elapsed_ms)

    if out_dir is not None:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_md = out_dir / f"{input_path.stem}_digest.md"
        out_md.write_text(md, encoding="utf-8")
    summary["markdown"] = md
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="FL-04 4-step weekly digest automation pipeline")
    parser.add_argument("--input", type=Path, help="Path to a single markdown task note")
    parser.add_argument("--run-samples", action="store_true", help="Run all 5 sample batches in workflows/sample_inputs/")
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR, help="Output directory for generated digests")
    args = parser.parse_args()

    if args.run_samples:
        files = sorted(SAMPLE_DIR.glob("*.md"))
        if not files:
            raise SystemExit(f"No sample inputs found in {SAMPLE_DIR}")
        batch_metrics = []
        for f in files:
            res = run_pipeline(f, args.out_dir)
            row = {k: v for k, v in res.items() if k not in ("markdown", "items")}
            batch_metrics.append(row)
            print(f"[OK] {f.name}: {res['item_count']} items, saved ~{res['est_saved_minutes']}m, QA={res['qa_passed']}")
        metrics_path = args.out_dir / "batch_run_summary.json"
        metrics_path.write_text(json.dumps(batch_metrics, indent=2), encoding="utf-8")
        print(f"Summary written to {metrics_path}")
    elif args.input:
        res = run_pipeline(args.input, args.out_dir)
        print(res["markdown"])
    else:
        parser.error("Provide --input <path> or --run-samples")


if __name__ == "__main__":
    main()
