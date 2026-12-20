# Kill Your Darlings: Curate Your Images (`CUSTOM-MQX033TI-DE712A19`)

- **Portal Card:** `CUSTOM-MQX033TI-DE712A19` (Week 3 · Foundations · 2h)

---

## 1. Final Curated Image Set (Zero Bloat, Zero Fake Imagery)

| Asset Path | Type | Where Used | Why Chosen Over Stock/AI Art |
|---|---|---|---|
| `docs/assets/favicon.svg` | Crisp geometric monogram SVG | Browser tab icon | Branded `SS` mark matching `--accent` `#0F766E`, < 500 bytes, infinite resolution |
| `docs/assets/ml-pipeline-card.svg` | Real-data visual summary SVG | Case Study 1 (`FlyRank ML Capstone`) | Shows **real verified metrics** (`44 → 16` ablation, June `P@50 = 0.900`, `P@500 = 0.982`, base `0.685`) instead of decorative AI graphs |
| `docs/assets/mcp-suite-card.svg` | System architecture diagram SVG | Case Study 2 & Architecture section | Maps actual code modules (`mcp_server.py` → `study_coach.py`, `task_triage.py`, `job_tracker.py` → local JSON) |
| `docs/assets/og-card.svg` | Social share card SVG | Open Graph / link preview fallback | Consistent palette & clean typography with zero misleading imagery |

---

## 2. Rejected Imagery Log ("Kill Your Darlings")

- **Rejected #1 — Generic AI glowing-brain / neural-network hero banner:** *Why rejected:* Cliché, signals template portfolio, adds 300KB+ payload, and says nothing about real engineering rigor.
- **Rejected #2 — AI-generated fake "dashboard screenshot":** *Why rejected:* Dishonest — hiring managers spot garbled labels instantly and assume metrics are fabricated. Replaced with exact-number SVG summary charts pulled verbatim from `sealed_june_2026_results.json`.
- **Rejected #3 — AI-generated corporate headshot:** *Why rejected:* Violates authenticity (`CUSTOM-MQX033TI` explicitly requires a real photo when depicting the user). Replaced with a clean typographic monogram layout until the user adds a real photo.

---

## 3. Manual User Step (Optional Portrait & Real Screenshots)
- [ ] **Real photo of you:** If you want a portrait in the `About` section, add a real compressed JPEG/WebP (`docs/assets/profile.webp`, < 120 KB) and uncomment the portrait slot in `docs/index.html`.
- [ ] **Optional real screenshot swap:** Capture real screenshots of (a) `flyrank-ml-internship` live paper charts, (b) `mcp_server.py` running inside Claude Desktop, and (c) mobile rendering on your phone (`CUSTOM-MQX0F1Q7`).
