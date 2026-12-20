# Show It / Tell the Story (`CUSTOM-MQKONMK2-B549E9F4`)

- **Portal Card:** `CUSTOM-MQKONMK2-B549E9F4` (Week 8 · Submit · 60 min)
- **Covers:** Assignment 8.1 (`FL-09` README + demo video script) AND Assignment 8.2 (`FL-10` complete index + retrospective + hours log + live site + build-in-public post).

---

## 1. Master Repo & Deliverable Index
- **Live Portfolio Website:** `https://shrimantasatpati.github.io/flyrank-ai-fluency/`
- **GitHub Repository:** `https://github.com/shrimantasatpati/flyrank-ai-fluency`
- **Root README (architecture, evals, AI transparency):** `README.md`
- **FL-04 Automation Workflow (5/5 batches QA=PASS):** `workflows/weekly_digest.py` · `workflows/outputs/batch_run_summary.json`
- **FL-06 / FL-07 Unified 3-Agent stdio MCP Server:** `agents/mcp_server.py` · `agents/eval_harness.py` (`18/18` pass)
- **Site QA & Secret Audit:** `scripts/qa_audit.py` · `workflows/outputs/qa_audit_report.json`
- **Full 28-Card Portal Pack:** `submission/PORTAL_SUBMISSION_PACK.md`
- **ML Track Companion Capstone:** `https://shrimantasatpati.github.io/flyrank-ml-internship/`

---

## 2. Retrospective (~560 words)

Working through the FlyRank General AI Fluency track alongside the Machine Learning track shifted how I think about AI engineering: reliable systems come less from clever prompts and more from **knowing where deterministic code and human judgment belong**.

Early in Week 1, auditing 14 recurring tasks exposed how often I reached for an LLM out of habit when a simple script or checklist was safer and faster. Separating tasks into **Just Me**, **Delegate**, **Collaborate**, and **Automate** immediately clarified boundaries. Sending external outreach, deleting production artifacts, signing off on recommendations, and recording demo commentary belong strictly under `Just Me`. Formatting READMEs, checking HTML links, and auditing JD keywords are bounded tasks where AI or scripts save real time without sacrificing accountability.

In Week 2, iterating through the Prompt Ladder reminded me that *more* instructions can hurt as easily as help. Adding a "witty Silicon Valley founder" persona (Step 4) dropped authenticity and erased concrete technical proof in favor of slogans. Reverting to a calm voice card and strict grounding rules (`FL-02`) produced summaries I would actually send to a hiring manager. Pairing every metric with its cohort base rate (`0.685` on the sealed June 2026 ML holdout) became a permanent habit.

Weeks 4 and 5 turned those habits into working software. Rather than jumping straight to an autonomous agent, I shipped `FL-04` first as a deterministic 4-step pipeline (`workflows/weekly_digest.py`) — ingest, classify, synthesize, QA check — running five synthetic weekly batches in under a millisecond each with zero dropped tasks. Only after seeing what needed dynamic tool invocation did I build `agents/mcp_server.py`, a pure-Python stdlib stdio JSON-RPC 2.0 server uniting three practical assistants: **Study & Research Coach**, **Workflow & Task Triage**, and **Job & Internship Tracker**. The most valuable design lesson was enforcing guardrails in code instead of relying on polite prompt instructions: missing topics return `grounded: false`, invalid SM-2 scores raise errors, irreversible tasks lock to `Just Me`, and there is literally no `send_email` tool wired into the server. Running an 18-case evaluation harness plus a real subprocess stdio round-trip test in GitHub Actions CI gives concrete proof every time I push.

On the portfolio side (`PF-04` and Weeks 6–7), keeping the stack calm and minimal — semantic HTML, four CSS color tokens, lightweight SVG diagrams showing real metrics, and zero build dependencies — made the site fast, readable, and easy to audit. My own QA script even caught a real `innerHTML` hygiene defect and comment-scanning false positive before shipping.

What still remains genuinely mine to finish? Recording the raw live demos (`FL-07` and `FL-09`), gathering honest peer crit feedback (`Survive the Crit`), capturing phone and Claude Desktop screenshots, posting publicly, and keeping the portfolio alive each month via the `.ics` reminder. Those human steps matter precisely because no AI tool can substitute for your real voice, real devices, and real accountability.

---

## 3. Portal Hours Log Reference (Est. Workload Summary)

| Week | Cards Covered | Est. Hours |
|---|---|---:|
| Week 1 | `FL-01` (4h), Sitemap (3h), Proof Statement (2h) | 9h |
| Week 2 | `FL-02` (6h), Cases (3h), Prompt Ladder (2h) | 11h |
| Week 3 | Identity Kit (2h), Images (2h), Through-Line (2h), Consistency (1.5h) | 7.5h |
| Week 4 | `FL-04` (7h), `FL-05` (5h), Stack (2h), Empty-but-Live (2h) | 16h |
| Week 5 | `FL-06` (4h), `FL-07` (10h), `PF-04` (6h), Explain-It (1h) | 21h |
| Week 6 | Dynamic Feature (4h), Phone Check (4h), Survive the Crit (1h) | 9h |
| Week 7 | Break Your Site (2h), Plant Your Flag (20h max card budget) | 22h |
| Week 8 + Cap | `FL-09` (5h), Show It (1h), Keep Building (1h), `fl-cap` (12h), Send the Link (4h) | 23h |

*(Log actual time honestly in the portal rather than copying max card estimates verbatim.)*

---

## 4. Build-in-Public Post Draft *(Manual Publish — LinkedIn / X)*

> Over the past few weeks in the FlyRank AI Internship I shipped two public, reproducible engineering repos:
>
> 1. **Search Ranking & Refresh Scoring (`ML Track Capstone`)** — Leakage-audited panel of 78.8M daily rows. Ablating 28 static metadata columns down to 16 portable behavioral signals lifted unseen 7-client holdout AUC from 0.519 → 0.711; on a sealed June 2026 holdout (n=102,917, base 0.685), a 60/40 blend hit P@50 = 0.900 and P@500 = 0.982. Paper: https://shrimantasatpati.github.io/flyrank-ml-internship/
> 2. **Unified 3-Agent stdio MCP Server (`General AI Fluency`)** — Pure Python 3.11 stdlib uniting Study Coach (SM-2 flashcards), Workflow Triage (hard human gates), and Job Tracker (honest JD gap audit), with 18/18 evals passing in CI. Portfolio & code: https://shrimantasatpati.github.io/flyrank-ai-fluency/
>
> Biggest takeaway: put safety and validation guardrails in **code**, not just prompt text — and keep humans owning external actions. #AI #MachineLearning #MCP #AgenticAI

- [ ] Review & publish manually on LinkedIn/X; record live demo video (`FL-09_documentation_and_demo_script.md`).
