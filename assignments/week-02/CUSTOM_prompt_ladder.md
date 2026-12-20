# The Prompt Ladder (`CUSTOM-MRBSNHWC-B3701520`)

- **Portal Card:** `CUSTOM-MRBSNHWC-B3701520` (Week 2 · Foundations · 2h)
- **Task:** Draft a 60-second portfolio hero headline + proof subheadline that earns a click from a technical hiring manager.
- **Rule:** Add **exactly one layer** per iteration; include 4 notes per step (what changed, what got better, what didn't help/got worse, score 1–5) — including at least one honest *"didn't help / made worse"*.

---

## Ladder Overview

| Step | Single Layer Added | Prompt Delta | Clarity (1–5) | Authenticity (1–5) | Verdict |
|---|---|---|---:|---:|---|
| **0 — Baseline** | *(Weak baseline)* | `"Write a headline for my AI portfolio."` | 1 | 1 | Generic ("Empowering Innovation with AI") |
| **1 — Goal** | Audience & outcome | `+ "Goal: get a technical hiring manager to click View Case Studies in 10 seconds."` | 2 | 2 | Clearer action, still vague on *what* I build |
| **2 — Grounded Facts** | Verified scope | `+ "I build Agentic AI, MCP tool suites, and leakage-audited ML pipelines (Python, FastAPI, Next.js). Ex-KPMG, Virgin Voyages contractor."` | 4 | 4 | Huge jump — real stack & roles replace fluff |
| **3 — Constraint** | Length & banned words | `+ "Max 10-word headline, max 28-word subhead. No buzzwords (innovative, cutting-edge, passionate, unlock)."` | 4.5 | 4.5 | Crisp, scannable on mobile |
| **4 — Persona + Tone** | **Negative test / too clever!** | `+ "Sound like a witty Silicon Valley startup founder pitching investors."` | **3** | **2** | **WORSE — hurt credibility!** Swapped concrete engineering facts for cute slogans a hiring manager distrusts. |
| **5 — Positive Anchor** | Voice card (calm, factual) | `Replaced Step 4 tone with: "Calm, direct staff-engineer tone. Lead with what I ship and how I measure it. Give 3 options and recommend 1."` | **5** | **5** | Winner — honest, sharp, mobile-ready |

---

## Detailed Notes (4 Notes per Step)

### Step 0 — Weak Baseline
- **What changed:** Bare request, zero context.
- **What improved:** Fast starting draft.
- **What didn't help / failed:** Unusable cliché; could belong to anyone on LinkedIn.
- **Keep/Drop:** Drop.

### Step 1 — Goal Layer Only
- **What changed:** Added target reader (hiring manager) and 10-second click goal.
- **What improved:** Shifted from abstract motto toward a concrete promise.
- **What didn't help:** Still had no facts, so it guessed vague phrases like "scalable AI solutions."
- **Keep/Drop:** Keep.

### Step 2 — Grounded Facts Layer Only
- **What changed:** Injected verified domain focus and roles.
- **What improved:** Specificity jumped immediately; real keywords replaced filler.
- **What didn't help:** Subhead ballooned to ~48 words (wraps awkwardly on a phone).
- **Keep/Drop:** Keep.

### Step 3 — Length & Banned-Word Constraint Layer Only
- **What changed:** Capped headline (10 words) and subhead (28 words), banned hype words.
- **What improved:** Readable in one glance above the fold on mobile.
- **What didn't help:** Slightly robotic rhythm until tone was calibrated.
- **Keep/Drop:** Keep.

### Step 4 — Founder-Pitch Tone Layer *(HONEST "MADE WORSE" STEP)*
- **What changed:** Asked for "witty Silicon Valley founder" energy.
- **What improved:** Punchier verb choices.
- **What got worse:** Dropped technical substance (`MCP`, `blind holdouts`) in favor of clever slogans ("Turning messy data into unfair advantages"). Felt salesy and untrustworthy for an ML/AI engineering role.
- **Keep/Drop:** **Reverted completely.**

### Step 5 — Calm Engineer Voice Anchor (Final)
- **What changed:** Replaced Step 4 with calm, evidence-first voice anchor + asked for 3 options and 1 pick.
- **What improved:** Best blend of human warmth, factual rigor, and instant clarity.
- **What didn't help:** Still requires me to keep linked case studies equally honest.
- **Keep/Drop:** **Shipped to `docs/index.html`.**

---

## Final Reusable Prompt (Stranger-Ready)

```text
Write a portfolio hero (headline ≤ 10 words + subheadline ≤ 28 words) so a [TARGET READER] wants to [PRIMARY ACTION] within 10 seconds.
Use ONLY these verified facts: [FACTS].
Tone: calm, direct, factual — no hype, no startup-pitch slogans, no words like "passionate", "cutting-edge", "unlock", or "empower".
Return 3 distinct options and briefly recommend 1 for mobile readability.
```

*(Optional manual step: paste exact live outputs from your Claude session under each step if you want raw transcript screenshots archived.)*
