# FL-09 — Documentation and Demo Video Script

- **Portal Card:** `FL-09` (Week 8 · Submit · 5h)
- **Full Documentation:** Root [README.md](../../README.md) (setup, architecture, 18-case eval table, limitations, AI transparency note).

---

## 3–5 Minute Narrated Live-Run Demo Script *(No Slides — Real Terminal & Browser)*

*(Record via OBS Studio / Loom / Screen Recorder, upload as **unlisted YouTube**, and paste URL onto `FL-09` + `CUSTOM-MQKONMK2-B549E9F4`.)*

| Timestamp | On Screen | What to Say / Show |
|---|---|---|
| `0:00–0:35` | `docs/index.html` live on GitHub Pages | State the 1-line proof statement, scroll past the 4 verified case studies, and show the FlyRank ML Capstone metrics (`P@50 = 0.900`, `P@500 = 0.982`, base `0.685`). |
| `0:35–1:25` | Live `#tool` Workflow Triage Calculator | Run `"Audit broken links"` (`Automate`) AND `"Send outreach email"` (shows locked `Just Me` gate with `0 min` auto-saved). Mention zero data leaves the browser. |
| `1:25–2:25` | Terminal: `python -m agents.cli demo` | Walk through all 3 agents live: Study Coach grounded quiz, Task Triage human gate, Job Tracker overdue `J001` + honest `'rust'` gap flag + human-reviewed draft email. |
| `2:25–3:20` | Terminal: `python -m agents.eval_harness` & `unittest` | Show **`18/18` evals passing** and **real subprocess stdio JSON-RPC round-trip** calling `agents/mcp_server.py`. |
| `3:20–4:00` | `agents/task_triage.py` & `workflows/weekly_digest.py` | **1 Design Decision on camera:** *"I put guardrails in Python code rather than trusting system prompts alone — there is literally no `send_email` tool."* |
| `4:00–4:30` | `README.md` Limitations section | **1 Honest Limitation on camera:** *"Local JSON storage is single-user and unencrypted; keyword rules can miss loosely phrased external comms, so human review stays mandatory."* |

- [ ] Record live video (3–5 min, no slides).
- [ ] Upload as unlisted YouTube video and paste link into `FL-09` and `CUSTOM-MQKONMK2-B549E9F4`.
