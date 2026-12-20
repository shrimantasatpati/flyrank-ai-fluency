# FL-02 — Prompting Fundamentals on Real Tasks v2

- **Portal Card:** `FL-02` (Week 2 · Foundations · 6h)
- **Target Task (from `FL-01`):** Turn verified source notes from `flyrank-ml-internship/work/capstone_report.md` into a concise 3-beat case study brief for hiring managers.
- **Success Rubric:** ≤ 220 words · 0 invented numbers · names 1 real limitation · 0 hype buzzwords · clear reader action.

> **Honesty note:** The prompt designs, structural criteria, and local rubric checks below are ready to run as-is. Live third-party responses from **claude.ai** and **chatgpt.com** are intentionally left as `[PASTE LIVE OUTPUT]` slots so nothing is fabricated — run Version 6 on both sites to capture your exact comparison and screenshot.

---

## 1. Six-Version Prompt Progression (1 Naive + 5 Named Techniques)

### V1 — Naive Baseline
- **Technique:** None (underspecified)
- **Prompt:** `Write a portfolio case study about my FlyRank ML capstone project.`
- **Expected failure mode:** Invents/guesses metrics, pads length to 400+ words, opens with generic fluff ("In today's fast-paced digital landscape..."), omits limitations.
- **Defect to fix next:** No reader, persona, or factual constraint.

### V2 — Role Assignment
- **Technique:** Role framing
- **Prompt:** `You are a senior staff ML engineer reviewing portfolio summaries for hiring clarity. Write a portfolio case study about my FlyRank ML capstone project.`
- **What improves:** Tone shifts away from marketing copy toward engineering vocabulary.
- **What still breaks:** Still lacks exact numbers, so it either speaks vaguely or fabricates metrics.

### V3 — Grounded Context Injection
- **Technique:** Context + strict grounding constraint
- **Prompt:** `... [V2 role] ... Use ONLY the facts below; if something is missing write [MISSING] and never invent metrics. Facts: 78.8M daily rows (FlyRank/internship-warehouse v20260703), sealed June 2026 holdout (n=102,917, 40 clients, base rate 0.685), dropped 28 static columns → 16 portable behavioral features, RF 7-client holdout AUC 0.519→0.711, 60/40 blend June P@50=0.900, P@500=0.982, AUC=0.668 vs baseline 0.614; fairness cap max 10/client gives 46/50 across 10 clients. Excluded fact_content_query_90d due to target overlap. Observational only — not causal proof.`
- **What improves:** Eliminates hallucinated metrics and forces honest base-rate pairing.
- **What still breaks:** Dense bullet dump; reader has to hunt for the decision and limitation.

### V4 — Few-Shot Example
- **Technique:** One concise style example (positive anchor)
- **Prompt:** `... [V3] ... Match this voice and density (do NOT copy its topic): "Problem: On-call engineers received 400+ noisy alerts/week. Action: Replaced threshold rules with rolling z-scores and deduplication on 60 days of history. Outcome: Alert volume dropped 62% with zero missed SEV-1s; limitation: misses slow leaks lasting >14 days."`
- **What improves:** Output snaps to crisp declarative sentences with zero filler adjectives.
- **What still breaks:** Word count and sections can still drift without an explicit output schema.

### V5 — Structured Output Schema
- **Technique:** Explicit format + word cap + banned-word list
- **Prompt:** `... [V4] ... Return strictly these 4 markdown headings, total ≤ 220 words: ### Problem, ### Decisions, ### Measured Outcome (always include base rate), ### Limitation & Link. Ban words: revolutionary, leverage, cutting-edge, seamless, synergy, game-changing, unlocked.`
- **What improves:** Directly drop-in ready for a portfolio card and verifiable automatically.
- **What still breaks:** Sometimes compresses *why* the ablation beat naive random splitting into jargon.

### V6 — Task Decomposition (Self-Audit Step)
- **Technique:** 2-step decompose (Draft → Fact & Rubric Check → Final)
- **Prompt:**
```text
Step 1: Draft the 4-section case study (Problem / Decisions / Measured Outcome / Limitation & Link) using ONLY the provided facts.
Step 2: Audit your draft against 4 checks:
  (a) Every number matches the source facts verbatim?
  (b) Base rate (0.685) appears next to June Precision@K?
  (c) Causal language avoided (uses "observed", "measured", "decision-support")?
  (d) Total words ≤ 220 and zero banned buzzwords?
Step 3: Output ONLY the audited final case study followed by a 1-line check summary (words, numbers verified, limitation present).
```

---

## 2. Reusable Stranger-Ready Template

```text
Role: Senior technical editor helping engineers write credible portfolio summaries.
Task: Turn the verified project notes inside <facts> into a 3-beat case study.
Rules:
1. Use ONLY facts inside <facts>. Mark missing info [MISSING]. Never invent metrics.
2. Pair every accuracy/Precision@K metric with its cohort base rate or baseline.
3. No causal claims from observational data; use "observed", "measured", "decision-support".
4. Max 220 words. Banned words: revolutionary, leverage, cutting-edge, seamless, synergy, game-changing, delve.
Style anchor: Short declarative sentences; name one concrete engineering trade-off and one real limitation.
Output format:
### Problem
### Decisions
### Measured Outcome
### Limitation & Link
Self-check: Before finalizing, verify word count, exact numbers, and limitation presence.

<facts>
[PASTE VERIFIED REPO/REPORT NOTES HERE]
</facts>
```

---

## 3. Claude vs. ChatGPT Comparison Log *(Manual Live Run Slot)*

Run **V6** identically in both tools and fill in after comparing:

| Dimension | Claude (`claude.ai`) | ChatGPT (`chatgpt.com`) | Notes |
|---|---|---|---|
| Word count (≤ 220?) | `[PASTE]` | `[PASTE]` | |
| Exact numbers preserved (0 hallucinations?) | `[PASS/FAIL]` | `[PASS/FAIL]` | |
| Base rate `0.685` included? | `[PASS/FAIL]` | `[PASS/FAIL]` | |
| Limitation concrete & specific? | `[PASS/FAIL]` | `[PASS/FAIL]` | |
| Buzzword count (target 0) | `[COUNT]` | `[COUNT]` | |
| Which output sounded most like me? | `[CHOICE]` | `[CHOICE]` | |

- [ ] Paste raw V1–V6 transcripts + 1 screenshot showing the Claude vs ChatGPT comparison before final portal submission.
