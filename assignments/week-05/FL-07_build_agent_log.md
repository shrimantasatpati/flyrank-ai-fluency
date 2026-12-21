# FL-07 — Build the Agent (Build Log & Live Run Evidence)

- **Portal Card:** `FL-07` (Week 5 · Build · 10h)
- **Live Server:** `agents/mcp_server.py` (12 tools, 3 resources, 3 prompts)
- **CLI Runner:** `agents/cli.py`
- **Eval Receipt:** `workflows/outputs/eval_report.json` (**`18/18` passed — `100.0%`**)
- **Live Run Transcripts:** [cli_demo_transcript.txt](../../workflows/outputs/cli_demo_transcript.txt) · [mcp_live_transcript.json](../../workflows/outputs/mcp_live_transcript.json)
- **Claude Desktop Config Template:** `agents/claude_desktop_config.example.json`

---

## 1. Build Log

1. Built `agents/store.py` for atomic local JSON persistence (`agents/data/` gitignored; auto-seeds from public-safe `agents/fixtures/`).
2. Implemented all 3 agents cleanly (`study_coach.py`, `task_triage.py`, `job_tracker.py`) in pure Python 3.11 stdlib (zero heavy RAM footprint).
3. Implemented `agents/mcp_server.py` speaking newline-delimited JSON-RPC 2.0 over stdin/stdout strictly per MCP stdio spec (stderr reserved for diagnostics; stdout strictly clean JSON-RPC).
4. Built `agents/cli.py` supporting `demo`, `study`, `triage`, and `jobs` subcommands.
5. Built `agents/eval_harness.py` (18 hermetic cases using temp dirs so fixtures stay spotless) + `tests/test_suite.py` including a **real subprocess stdio JSON-RPC round-trip test**.
6. Verified locally: `5/5` unittest tests passed in `0.219s`; `18/18` eval cases passed (`100.0%`).

---

## 2. How to Run Live (Takes < 5 Seconds)

```bash
# Quick end-to-end showcase of all 3 agents
python -m agents.cli demo

# Run all 18 eval cases (regenerates workflows/outputs/eval_report.json)
python -m agents.eval_harness

# Run unit + live stdio MCP JSON-RPC integration tests
python -m unittest discover -s tests -v
```

---

## 3. Ready-to-Record ~2-Minute Video Script *(Manual User Step)*

*(FL-07 asks for a raw, unedited ~2-min screen capture of a live end-to-end run.)*

- `0:00–0:20` — Show `agents/` tree and explain: *"One pure-Python MCP server uniting three agents: Study Coach, Task Triage, and Job Tracker."*
- `0:20–0:50` — Run `python -m agents.cli demo` live; point to (a) grounded MCP quiz, (b) `Record 2-min demo video` locked to `Just Me`, (c) overdue `J001` follow-up + honest `'rust'` gap flag.
- `0:50–1:30` — Run `python -m agents.eval_harness` and `python -m unittest discover -s tests -v` showing `18/18` evals and live stdio JSON-RPC test passing.
- `1:30–2:00` — Show `agents/claude_desktop_config.example.json` and note 1 limitation: *"Local JSON is single-user, and no auto-send email tool exists by design."*
- [ ] Save recording and paste unlisted link on the `FL-07` portal submission card.
