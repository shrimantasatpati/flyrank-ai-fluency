# FL-05 — Agent Concepts and MCP Basics

- **Portal Card:** `FL-05` (Week 4 · Build core · 5h)
- **Live Local MCP Server Built:** `agents/mcp_server.py` (stdio JSON-RPC 2.0)

---

## Explainer: Workflows vs. Agents, MCP Primitives, and Upgrading `FL-04` (~700 words)

A common mistake when building with LLMs is calling every scripted prompt an "agent." In practice, **workflows** and **agents** sit on a spectrum of control. A **workflow** follows a predetermined sequence of steps written by a human: Step 1 ingests a file, Step 2 classifies each item using fixed rules, Step 3 drafts a summary, and Step 4 runs a QA check. My `FL-04` pipeline (`workflows/weekly_digest.py`) is intentionally a workflow. Every run executes the same four stages in under a millisecond, never drops a task, and locks high-stakes actions like sending emails or deleting production data to `Just Me`. Workflows shine when the steps are known in advance because they are predictable, cheap, and easy to audit.

An **agent** differs in one crucial way: the language model itself decides *which* tools to call, in *what* order, and *when* to stop, based on feedback from each step. Rather than following a fixed script from start to finish, an agent inspects a user's open-ended goal — for example, *"I have 45 minutes before an interview; quiz me on the paper I saved last week, check if any applications need follow-up, and draft a calm note for the overdue one"* — and dynamically invokes multiple capabilities, reading intermediate results before choosing its next move. That flexibility comes with real costs: higher latency, non-deterministic paths, token spend, and a wider blast radius if a tool can send emails or mutate data without human approval.

The **Model Context Protocol (MCP)** solves the messy integration problem between LLM hosts (Claude Desktop, Cursor, IDEs) and external tools or data. Instead of writing bespoke glue code for every model vendor, a developer ships one MCP server exposing **three standard primitives**:

1. **Tools** — Executable functions with typed JSON Schemas that let a model take an action or run a computation (for example, `study_review_card`, `triage_classify_task`, or `jobs_audit_jd_fit` in `agents/mcp_server.py`).
2. **Resources** — Read-only, URI-addressed context snapshots the host can pull cleanly into the prompt (for example, `ai-fluency://study/summary`, `ai-fluency://triage/plan`, and `ai-fluency://jobs/pipeline`).
3. **Prompts** — Reusable, parameterized prompt templates surfaced directly to the user (`study-quiz-session`, `weekly-triage-review`, `jd-fit-audit`) so reliable workflows can be invoked consistently.

What would it take to upgrade my `FL-04` deterministic digest workflow into a full agentic system? First, expose its functions as MCP tools (`triage_classify_task`, `triage_action_plan`) alongside memory and calendar/email read connectors so the model can gather scattered context on demand. Second, add explicit **stop conditions and evaluation harnesses**: my `eval_harness.py` verifies 18 concrete behaviors including refusing to fabricate quizzes for unknown topics and refusing invalid SM-2 scores. Third, enforce **hard tool-level guardrails** rather than trusting system prompts alone — `jobs_draft_followup` returns `requires_human_review: true` and `sent: false` because there is literally no `send_email` tool wired into the server. Finally, keep deterministic code inside the tools themselves for arithmetic, scheduling, and JSON persistence so the LLM focuses on reasoning and plain-English explanation while code guarantees correctness.

---

## Verified Live MCP Tool-Call Evidence (`tests/test_suite.py` & `workflows/outputs/mcp_live_transcript.json`)

Full verbatim stdio JSON-RPC 2.0 transcript saved in [mcp_live_transcript.json](../../workflows/outputs/mcp_live_transcript.json). Summary of verified calls:
1. `initialize` → returned server `flyrank-ai-fluency-agents v1.0.0`, capabilities `tools`, `resources`, `prompts`
2. `tools/list` → `12` tools; `resources/list` → `3` resources; `prompts/list` → `3` prompts
3. `tools/call` (`study_build_quiz`, `topic="mcp"`) → grounded 2-question quiz from `C002` + `P002`
4. `tools/call` (`triage_classify_task`, `"Send recruiter outreach email"`) → `mode: "Just Me"`, `human_approval_required: true`
5. `tools/call` (`jobs_audit_jd_fit`, `"Python, FastAPI, MCP, LLM evaluation, and Rust"`) → matched verified skills; flagged `rust` honestly as gap
6. `resources/read` (`ai-fluency://study/summary`) → returned saved library counts (`tests/test_suite.py`)

## Manual Screenshot Slot (User Action)
- [ ] Add `agents/claude_desktop_config.example.json` to your Claude Desktop config, run 3 natural-language tasks invoking the MCP tools, and save **screenshots** (`screenshots/fl05_mcp_calls.png`).
