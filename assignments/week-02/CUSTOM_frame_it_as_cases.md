# Frame It as Cases: Work That Speaks for Itself (`CUSTOM-MQWZWF7R-9D0535B1`)

- **Portal Card:** `CUSTOM-MQWZWF7R-9D0535B1` (Week 2 · Foundations · 3h)
- **Voice Card (6 words):** **Calm, direct, measured, curious, honest, practical.** *(Add this line to your Claude Project custom instructions.)*

---

## Generic AI Line vs. Edited Line (Before / After)

- **Generic AI draft:** *"Leveraging cutting-edge machine learning algorithms, I unlocked transformative SEO growth opportunities across massive enterprise datasets."*
- **Edited (my voice):** *"On 102,917 unseen June 2026 pages (base decline rate 0.685), a 16-feature behavioral Random Forest blended 60/40 with a frozen rule hit P@50 = 0.900 and P@500 = 0.982 — ranked for human review, never auto-rewritten."*

---

## Four Verified 3-Beat Case Studies

*(Every fact below is verified directly from GitHub public repos or `flyrank-ml-internship/work/capstone_report.md`.)*

### 1. Search Ranking & Content Refresh Scoring (`FlyRank ML Capstone`)
- **Problem:** Content teams facing 100K+ indexed pages need to decide which visible pages (`imp_prev ≥ 100`) to review first — yet a naive `days_since_last_update ≥ 180` rule missed `99.84%` (`9,945 / 9,961`) of declining visible pages in the starter slice.
- **Decisions / Actions:** Audited `FlyRank/internship-warehouse` (`78.8M` daily rows), excluded `fact_content_query_90d` (target-window overlap) and post-cutoff snapshot dates (`73.7%` drift), built 3 strictly temporal cohorts, and ablated `44 → 16` portable behavioral features to stop trees memorizing client base rates.
- **Measured Outcome:** On the blind sealed June 2026 cohort (`n = 102,917`, `40` clients, base rate `0.685`), a `60/40` RF + frozen rule blend hit `ROC AUC = 0.668` (vs `0.614` baseline), `AP = 0.809`, `P@50 = 0.900`, `P@100 = 0.930`, and `P@500 = 0.982`. With a `max 10/client` fairness cap, Top-50 caught `46/50` (`0.920`) declining pages across 10 clients. *(Decision-support only; observational data.)*
- **Links:** [Repo](https://github.com/shrimantasatpati/flyrank-ml-internship) · [Live Paper](https://shrimantasatpati.github.io/flyrank-ml-internship/)

### 2. Personal 3-Agent MCP Suite (`FlyRank General AI Fluency`)
- **Problem:** Managing AI study notes, weekly task triage, and internship/job applications across scattered tabs wastes attention and encourages copying private notes into ad-hoc prompts.
- **Decisions / Actions:** Engineered a pure-Python stdlib **stdio JSON-RPC 2.0 MCP server** uniting three focused agents — **Study & Research Coach**, **Workflow & Task Triage**, and **Job & Internship Tracker** — with local JSON persistence (gitignored), human-in-the-loop guardrails, and an 18-case automated eval harness (`6` per agent).
- **Measured Outcome:** Zero external API keys or heavy dependencies required for deterministic core tools; passes unit tests and eval harness automatically in GitHub Actions CI. Ready to wire into Claude Desktop, Cursor, or VS Code via the included example MCP config. *(Limitation: local JSON storage is single-user; live LLM reasoning runs in the MCP host client.)*
- **Links:** [Repo](https://github.com/shrimantasatpati/flyrank-ai-fluency)

### 3. Autonomous CRM Data Analysis & Agentic Automation
- **Problem:** Analysts switching between dashboards, raw SQL tables, and email threads lose time answering routine CRM questions and triaging customer messages.
- **Decisions / Actions:** Built a FastAPI + Next.js application integrating multi-LLM support (Gemini/Groq) for natural-language-to-SQL querying, real-time workflows, and automated email intelligence *(public repository architecture)*.
- **Measured Outcome:** End-to-end full-stack reference implementation published openly on GitHub. *(Note: update with specific measured latency/eval metrics from your own benchmark logs whenever available.)*
- **Links:** [Repo](https://github.com/shrimantasatpati/CRM-Data-Analysis-and-Automation-with-Agentic-AI)

### 4. DocuGuard Enterprise — Dual-MCP PII Redaction
- **Problem:** Teams feeding raw enterprise documents into LLM workflows risk exposing personally identifiable information (PII) and internal secrets.
- **Decisions / Actions:** Designed a Dual-MCP multi-agent pipeline powered by Gemini 2.5 Flash to autonomously route and redact PII and corporate secrets before downstream processing.
- **Measured Outcome:** Complete reproducible notebook capstone published publicly on GitHub. *(Note: always pair automated redaction with human review in regulated environments.)*
- **Links:** [Repo](https://github.com/shrimantasatpati/DocuGuard-AI-Agents-Intensive-Vibe-Coding-Capstone-Project)

---

## Short Bio & CTA Copy

- **Bio (2 lines):** Shrimanta Satpati is a Data Scientist & AI Engineer (Contractor) at Virgin Voyages and former KPMG Digital Lighthouse (India) practitioner. He builds applied ML pipelines, Agentic AI workflows, and MCP tooling with transparent evaluation.
- **Primary CTA:** `Inspect the Case Studies` (scrolls to `#work`)
- **Secondary CTA:** `Email About a Role or Project` (scrolls to `#contact`)
