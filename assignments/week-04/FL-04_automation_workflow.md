# FL-04 — Ship an Automation Workflow v2

- **Portal Card:** `FL-04` (Week 4 · Build core · 7h)
- **Runnable Code:** `workflows/weekly_digest.py`
- **Sample Inputs (5 synthetic batches):** `workflows/sample_inputs/week_01.md` .. `week_05.md`
- **Generated Outputs & Telemetry:** `workflows/outputs/*_digest.md`, `workflows/outputs/batch_run_summary.json`

---

## 1. Architecture Diagram (4 Deterministic Steps)

```mermaid
flowchart LR
    In["Raw Weekly Note (.md)"] --> S1["1. Ingest & Parse"]
    S1 --> S2["2. Classify (4-Mode) & Priority Score"]
    S2 --> S3["3. Synthesize Digest + Time-Saved Est."]
    S3 --> S4["4. QA & Human-Review Gate"]
    S4 --> Out["Digest (.md) + Telemetry (.json)"]
```

*(Pure Python 3.11 stdlib — reproducible locally or inside GitHub Actions CI, and easily wrapped inside n8n Execute Command / Claude Project / NotebookLM workflows.)*

---

## 2. Five Real Executed Runs (`workflows/outputs/batch_run_summary.json`)

| Batch | Items | Effort (min) | Just Me | Automate | Collaborate | Delegate | Est. Saved (min) | Runtime (ms) | QA Gate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `week_01.md` | 6 | 165 | 1 | 3 | 2 | 0 | **45.5** | 0.50 | PASS |
| `week_02.md` | 6 | 170 | 1 | 2 | 2 | 1 | **26.5** | 0.33 | PASS |
| `week_03.md` | 6 | 150 | 1 | 2 | 2 | 1 | **32.2** | 0.27 | PASS |
| `week_04.md` | 6 | 175 | 1 | 3 | 1 | 1 | **67.2** | 0.25 | PASS |
| `week_05.md` | 6 | 145 | 4 | 2 | 0 | 0 | **21.0** | 0.30 | PASS |

- **Total across 5 batches:** `30` tasks processed, `0` dropped, **`192.4 min` (~3.2 hrs)** estimated conservative effort saved after review overhead *(on synthetic sample inputs modeled after `FL-01`)*.
- **Manual comparison:** Against the `FL-01` baseline of `~50 min` manual weekly digest prep, running `python workflows/weekly_digest.py --run-samples` takes `< 1 ms` per batch, leaving `< 10 min` for human review of priorities and risk flags.

---

## 3. Known Failure Points & Human Checks
1. **Keyword ambiguity:** A task phrased loosely (e.g., `"Ping team about launch"`) lacks the keyword `"email"` and falls safely to `Collaborate` rather than `Automate` — human review must catch implicit external comms.
2. **Unmodeled deadlines:** The script scores urgency strictly from explicit `[URGENT]` tags; external calendar deadlines require human check in Step 4.
3. **Synthetic samples note:** The 5 committed input batches are clearly labeled synthetic test scenarios (zero private client or employer data).
