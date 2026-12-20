# FL-06 — Design Your Personal Agent (Unified 3-Agent MCP Suite)

- **Portal Card:** `FL-06` (Week 5 · Build · 4h)
- **Scope Chosen:** All 3 requested personal agents unified under **one** local-first Python MCP server (`agents/mcp_server.py`).

---

## 1. Agent Suite Architecture & Roles

| Agent | Module | Job Done | Cadence | Primary Data |
|---|---|---|---|---|
| **1. Study & Research Coach** | `agents/study_coach.py` | Tracks papers, schedules SM-2 spaced-repetition flashcards, and builds grounded recall quizzes. | Daily / Weekly | `agents/data/study_coach.json` (gitignored) |
| **2. Workflow & Task Triage** | `agents/task_triage.py` | Classifies tasks into `Just Me / Delegate / Collaborate / Automate`, scores Effort×Impact, estimates saved min, emits daily plan. | Weekly / Daily | `agents/data/task_triage.json` (gitignored) |
| **3. Job & Internship Tracker** | `agents/job_tracker.py` | Tracks application pipeline (`saved → applied → screening → interview → offer/closed`), flags overdue follow-ups, audits JD skill fit honestly, drafts follow-up emails. | Bi-weekly | `agents/data/job_tracker.json` (gitignored) |

---

## 2. Platform Choice & Justification

- **Chosen Platform:** **Pure Python 3.11 stdlib MCP Server (stdio JSON-RPC 2.0) + CLI** connected to any MCP-compatible host (Claude Desktop, Cursor, VS Code, Antigravity).
- **Why chosen over hosted no-code builders:**
  1. `$0/mo` cost, zero API keys required for deterministic tools.
  2. Works offline in `< 40 MB` RAM — verifiable via `unittest` and GitHub Actions CI.
  3. Local-first privacy: personal job tracker and study notes live in gitignored `agents/data/`.
  4. Portable: the exact same tool server plugs into Claude Desktop *or* Cursor *or* standalone CLI demos.

---

## 3. Hard Guardrails (Enforced in Code, Not Just Prompt Text)

1. **No fabricated citations / quizzes (`study_coach.py`):** If no saved paper/card matches a requested topic, `build_quiz()` returns `grounded: false` and refuses to invent facts.
2. **SM-2 input validation (`study_coach.py`):** Rejects non-integer or out-of-range quality scores outside `0..5`.
3. **Human-gate lock (`task_triage.py`):** Any task involving `email`, `send`, `delete`, `production`, `contract`, `legal`, `salary`, `negotiate`, `sign-off`, `video`, `record`, or `publish` is strictly locked to `Just Me` (`human_approval_required: true`, `est_saved_minutes: 0.0`).
4. **No auto-apply / auto-send (`job_tracker.py`):** Zero network/SMTP tools exist. `draft_followup_note()` always returns `requires_human_review: true` and `sent: false`, and `add_application()` sets `auto_submit_allowed: false`.
5. **Honest JD fit (`job_tracker.py`):** Separates `matched_verified_skills` from `unverified_or_gap_terms` so users never bluff missing skills on resumes.

---

## 4. Draft System Instructions (For MCP Host Client)

```text
You are connected to my local `flyrank-ai-fluency-agents` MCP server (12 tools, 3 resources, 3 prompts).
Rules:
- Read the relevant resource (`ai-fluency://study/summary`, `ai-fluency://triage/plan`, or `ai-fluency://jobs/pipeline`) before giving status updates.
- Never invent papers, citations, metrics, or skills not returned by a tool.
- Respect every `human_approval_required=true` lock — draft text for review only; never claim you sent an email or submitted an application.
- For Study quizzes, ask one question at a time and wait for my answer before revealing `reference_answer`.
```

---

## 5. Evaluation Plan (18 Cases — 6 per Agent, Implemented in `agents/eval_harness.py`)

- **Study Coach (`S1`–`S6`):** tag filter, atomic paper persist, SM-2 pass (`interval=6`), SM-2 fail reset (`reps=0`), invalid quality rejection (`7`), missing-topic anti-hallucination refusal.
- **Task Triage (`T1`–`T6`):** email locked to `Just Me`, prod delete locked (`0.0m` auto-save), link audit → `Automate`, README table → `Delegate`, invalid impact (`9`) rejection, priority descending order.
- **Job Tracker (`J1`–`J6`):** overdue follow-up detection (`J001`), verified skill match (`python`, `fastapi`, `mcp`), honest gap flag (`rust`), draft follow-up never auto-sent, invalid status rejection, MCP exposes all `12` tools / `3` resources / `3` prompts.
