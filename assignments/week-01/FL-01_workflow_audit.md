# FL-01 — AI Workflow Audit and Tool Setup

- **Portal Card:** `FL-01` (Week 1 · Onboarding · 4h)
- **Author:** Shrimanta Satpati (`https://github.com/shrimantasatpati`)
- **Anthropic Academy Module 1:** `AI Fluency: Framework & Foundations` — **Completed & certificate uploaded** on FlyRank portal (`6/20` Anthropic certs completed overall; also uploaded: `Claude 101`, `Introduction to Claude Cowork`, `AI Capabilities and Limitations`, `Claude with Amazon Bedrock`, `Claude with Google Cloud's Vertex AI`).

---

## 1. Workflow Audit Table (14 Recurring Tasks)

Classification uses the four modes: **Just Me** (high stakes, personal voice, accountability), **Delegate** (low ambiguity, easy to verify), **Collaborate** (iterative judgment + drafts), **Automate** (repeatable multi-step pipeline with human review).

| # | Recurring Task | Freq | Est. Min/Run | Mode | Rationale |
|---:|---|---|---:|---|---|
| 1 | Finalizing stakeholder recommendations & risk sign-offs | Weekly | 45 | **Just Me** | Accountability and domain context cannot be outsourced; AI can pressure-test, not decide. |
| 2 | Choosing which portfolio case studies accurately reflect my work | Monthly | 30 | **Just Me** | Only I know what I personally built, shipped, and learned. |
| 3 | Recording demo videos & giving candid commentary on trade-offs | Per project | 40 | **Just Me** | Credibility requires my real voice walking through live systems. |
| 4 | Drafting weekly research/project status digests from raw notes | Weekly | 50 | **Automate** | Repeatable 4-step ingest → classify → synthesize → QA check (`FL-04`). |
| 5 | Triaging weekly tasks into `Just Me / Delegate / Collaborate / Automate` | Weekly | 30 | **Automate** | Structured Effort × Impact scoring with deterministic rules (`FL-07` Agent 2). |
| 6 | Checking job/internship JD keyword alignment against verified skills | Weekly | 25 | **Delegate** | Fast, verifiable extraction once my real skill list is locked (`FL-07` Agent 3). |
| 7 | Logging & following up on job/internship applications | Bi-weekly | 20 | **Automate** | Simple status transitions + due-date reminders (`FL-07` Agent 3). |
| 8 | Formatting technical READMEs, tables, and changelogs | Per repo | 35 | **Delegate** | Low-risk formatting; quick human diff catches inaccuracies. |
| 9 | Reading & summarizing ML/AI papers into study flashcards | Weekly | 60 | **Collaborate** | AI extracts structure & generates quiz questions; I verify math/claims (`FL-07` Agent 1). |
| 10 | Prompt iteration & evaluation rubric design | Weekly | 40 | **Collaborate** | Requires human judgment on what actually improves output quality (`FL-02`). |
| 11 | Feature ablation & leakage audit interpretation (ML projects) | Per study | 90 | **Collaborate** | Code checks catch leaks automatically; domain framing needs human skepticism. |
| 12 | Writing technical blog / portfolio copy in my own voice | Monthly | 60 | **Collaborate** | AI interviews and drafts beats; I cut generic fluff and verify every metric. |
| 13 | Checking HTML/CSS links, meta tags, and broken images | Per deploy | 20 | **Automate** | Deterministic script (`scripts/qa_audit.py`) beats manual clicking every time. |
| 14 | Sending client/recruiter outreach emails | Ad hoc | 15 | **Just Me** | Personal tone and relationship trust matter; AI only checks clarity. |

---

## 2. Three Target Tasks for `FL-02` – `FL-04`

| Target | Source Row | Task | Clear "Done / Success" Definition |
|---|---|---|---|
| **Task 1 (`FL-02` Prompting v2)** | #9 & #12 | Turn a completed technical repo/report into a crisp, honest 3-beat case study brief for hiring managers. | Output stays ≤ 220 words, uses only verified metrics from source notes (0 invented numbers), names 1 concrete limitation, and contains 0 cliché buzzwords. |
| **Task 2 (`FL-04` Automation)** | #4 & #5 | 4-step weekly digest & task-triage pipeline from raw markdown notes. | Processes 5 real/sample weekly batches deterministically, scores priorities, flags overdue follow-ups, emits QA checklist, and cuts manual prep from ~50 min to < 10 min review. |
| **Task 3 (`FL-06`/`FL-07` Agent)** | #5, #6, #7, #9 | Personal 3-Agent MCP Suite (Study Coach + Task Triage + Job Tracker). | Exposes working MCP tools/resources/prompts over stdio, passes 18/18 eval cases (6/agent), and enforces human-in-the-loop guardrails (no auto-sending emails/applications). |

---

## 3. Claude Project Custom Instructions (Copy-Paste Ready)

Paste this verbatim into your **Claude Project → Custom Instructions**:

```text
You are my AI Engineering & Portfolio Mentor for the FlyRank General AI Fluency track.
About me: Shrimanta Satpati — Data Scientist / AI Engineer (Contractor) @ Virgin Voyages, Ex-@KPMG Digital Lighthouse (India). Focus: Agentic AI, LLMs, ML, Gen AI.
GitHub: https://github.com/shrimantasatpati | Existing blog: https://shrimanta-satpati.github.io/

Core rules:
1. Never invent metrics, credentials, client names, or outcomes. If a fact is missing, ask me or mark it [NEEDS INPUT].
2. Distinguish clearly between observed/measured facts, directional patterns, and open hypotheses.
3. Keep prose direct, concrete, and free of hype words ("revolutionary", "synergy", "cutting-edge", "leveraging").
4. When reviewing prompts, case studies, or code, give 1 specific strength, 2 prioritized defects, and 1 actionable rewrite.
5. Always apply the 4-mode workflow check (Just Me / Delegate / Collaborate / Automate) before recommending automation.
```

---

## 4. Manual Verification Checklist (User Action Required)
- [ ] Accounts verified: Claude, ChatGPT, Gemini, Perplexity (free tiers OK)
- [ ] Claude Project created with the custom instructions above
- [ ] Attach/link **1 screenshot** of your configured Claude Project (`screenshots/fl01_claude_project.png` — not fabricated here)
- [x] `AI Fluency: Framework & Foundations` Module 1 (completed & certificate uploaded on portal)
