# FlyRank General AI Fluency — Portfolio, Automation & 3-Agent MCP Suite

- **Author:** Shrimanta Satpati ([GitHub](https://github.com/shrimantasatpati) · [Blog](https://shrimanta-satpati.github.io/) · [Hugging Face](https://huggingface.co/shrimantasatpati))
- **Live Portfolio Website:** https://shrimantasatpati.github.io/flyrank-ai-fluency/
- **Companion ML Capstone Paper:** https://shrimantasatpati.github.io/flyrank-ml-internship/
- **Portal Submission Pack (All 28 Cards):** [submission/PORTAL_SUBMISSION_PACK.md](submission/PORTAL_SUBMISSION_PACK.md)

This repository holds all **28 General AI Fluency track** deliverables organized cleanly alongside three runnable Python engineering systems (pure Python 3.11 stdlib — zero API keys or heavy dependencies required):

1. **Live Static Portfolio Website (`docs/`)** — Responsive HTML/CSS/JS deployed on GitHub Pages (`main /docs`), featuring verified 3-beat case studies, custom data/architecture SVGs, an interactive client-side **Workflow Triage & ROI Calculator**, and a validated contact form.
2. **FL-04 4-Step Weekly Digest Workflow (`workflows/weekly_digest.py`)** — Deterministic `Ingest → Classify → Synthesize → QA Check` pipeline tested across 5 synthetic batches (`30` items, `0` dropped, `5/5 QA=PASS`).
3. **FL-06 / FL-07 Unified 3-Agent stdio MCP Server (`agents/`)** — One standards-compliant JSON-RPC 2.0 MCP server exposing **12 tools, 3 resources, and 3 prompts** across:
   - **Study & Research Coach** (`study_coach.py`) — paper notes, SM-2 spaced repetition, grounded recall quizzes
   - **Workflow & Task Triage** (`task_triage.py`) — 4-mode classifier, Effort×Impact scoring, hard `Just Me` human gates
   - **Job & Internship Tracker** (`job_tracker.py`) — pipeline CRUD, overdue follow-ups, honest JD keyword-fit audit, human-reviewed follow-up drafts

---

## Quickstart (Runs in < 5 Seconds)

```bash
# 1. Run FL-04 workflow across all 5 synthetic sample batches
python workflows/weekly_digest.py --run-samples

# 2. Run the 3-agent interactive showcase CLI
python -m agents.cli demo

# 3. Run the 18-case agent evaluation harness (6 cases/agent)
python -m agents.eval_harness

# 4. Run unit + live stdio MCP JSON-RPC integration tests
python -m unittest discover -s tests -v

# 5. Run portfolio link, SEO/meta, a11y, asset-size & secret audit
python scripts/qa_audit.py
```

To wire the MCP server into **Claude Desktop**, **Cursor**, or **VS Code**, copy [agents/claude_desktop_config.example.json](agents/claude_desktop_config.example.json) into your host client's MCP config (updating `cwd` to your local clone path).

---

## Verified Results & Limitations

| Check | Result | Receipt |
|---|---|---|
| FL-04 Automation (`5` synthetic batches) | `30/30` items processed, `0` dropped, `5/5 QA=PASS`, `~192.4m` est. saved | [batch_run_summary.json](workflows/outputs/batch_run_summary.json) |
| 3-Agent Eval Harness (`6` cases × `3` agents) | `18/18` passed (`100.0%`) | [eval_report.json](workflows/outputs/eval_report.json) |
| Unit + Live MCP Stdio Integration Tests | `5/5` passed | [tests/test_suite.py](tests/test_suite.py) |
| Portfolio QA & Secret Audit | Run in CI on every push | [qa_audit_report.json](workflows/outputs/qa_audit_report.json) |

**Known Limitations:**
- Local agent state (`agents/data/*.json`, gitignored) is single-user and unencrypted at rest.
- No SMTP / auto-send / auto-apply tools exist by design — external emails and irreversible actions always require human execution.
- Keyword-based task classification defaults ambiguous phrasing safely to `Collaborate`; human review catches unmodeled deadlines or nuance.
- Sample batches in `workflows/sample_inputs/` and seed fixtures in `agents/fixtures/` are clearly labeled synthetic demos (zero private client/employer data).

---

## Complete 28-Card Portal Index

| Week | Cards | Location |
|---|---|---|
| **Week 1** | `FL-01`, `CUSTOM-MQWZHD18-5B447868`, `CUSTOM-MQWZGZCD-45C6C6BE` | [assignments/week-01/](assignments/week-01/) |
| **Week 2** | `FL-02`, `CUSTOM-MRBSNHWC-B3701520`, `CUSTOM-MQWZWF7R-9D0535B1` | [assignments/week-02/](assignments/week-02/) |
| **Week 3** | `CUSTOM-MQWZZ5MU-01C90211`, `CUSTOM-MQX00WJN-0CE9EDFA`, `CUSTOM-MQWZXUQU-B5F087BE`, `CUSTOM-MQX033TI-DE712A19` | [assignments/week-03/](assignments/week-03/) |
| **Week 4** | `CUSTOM-MQX06U8B-9AAA4FBA`, `CUSTOM-MQX07T4U-1F9328FE`, `FL-04`, `FL-05` | [assignments/week-04/](assignments/week-04/) |
| **Week 5** | `CUSTOM-MQX0CE9V-B5BB265F`, `FL-06`, `FL-07`, `PF-04` | [assignments/week-05/](assignments/week-05/) |
| **Week 6** | `CUSTOM-MQX0KCLI-2775152F`, `CUSTOM-MQX0F1Q7-8C275C69`, `CUSTOM-MQX0GQO7-2D98A882` | [assignments/week-06/](assignments/week-06/) |
| **Week 7** | `CUSTOM-MQX0LDQC-0D807C09`, `CUSTOM-MQX0P6DW-02B21A98` | [assignments/week-07/](assignments/week-07/) |
| **Week 8 & Capstones** | `FL-09`, `CUSTOM-MQKONMK2-B549E9F4`, `CUSTOM-MQX0Q5QE-6FE1938E`, `fl-cap`, `CUSTOM-MQX0QS1O-B788D1AA` | [assignments/week-08/](assignments/week-08/) |

---

## AI Transparency Note

Drafts, HTML/SVG layout, and Python scaffolding were created with AI pair programming. Every external fact, repository description, metric, test result, and limitation was verified against source receipts (`api.github.com`, `flyrank-ml-internship/work/capstone_report.md`, and automated CI outputs). Manual human-only items (live recordings, external-app screenshots, peer feedback, phone check, calendar import, LinkedIn/CV updates) are intentionally left as explicit checklists rather than fabricated.
