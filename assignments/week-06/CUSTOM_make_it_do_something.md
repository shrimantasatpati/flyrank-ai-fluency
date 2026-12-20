# Make It Do Something (`CUSTOM-MQX0KCLI-2775152F`)

- **Portal Card:** `CUSTOM-MQX0KCLI-2775152F` (Week 6 · Submit · 4h)
- **Live Working Features on `docs/index.html`:**
  1. **AI Workflow Triage & ROI Calculator** (`#tool`) — live client-side classification (`Just Me / Delegate / Collaborate / Automate`), monthly effort/savings calculation, and one-click Claude prompt copy.
  2. **Validated Contact Inquiry Form** (`#contact`) — empty-field check, email regex check, minimum-length check, **4-second double-submit cooldown**, safe DOM link generation (`createElement`, zero `innerHTML` injection), and pre-filled `mailto:` handoff (with a commented optional Formspree endpoint hook).

---

## Plain-Words Data-Flow Explainer

1. **User enters input** inside the browser (`#triage-form` or `#contact-form`).
2. **Event handler intercepts submit** (`e.preventDefault()`) so no full page reload happens.
3. **Validation runs locally** (non-empty strings, finite numeric ranges `1–200` / `1–600`, email pattern check, double-submit cooldown).
4. **Output renders safely** via `.textContent` and `document.createElement("a")` — preventing HTML/XSS injection.
5. **Privacy boundary:** Zero data leaves the user's browser until the user explicitly chooses to click the generated `mailto:` link in their own email client.

## Verified Test Run Cases (Manual Browser Check + Code Logic)

| Case | Input | Expected Behavior | Result |
|---|---|---|---|
| Valid Automate | `"Audit broken links"`, `8`, `20`, unchecked | Badge `Automate`, `~112 min/mo (1.9 hrs/mo)` saved, copyable script prompt | Verified logic |
| High-stakes keyword | `"Send outreach email"`, `5`, `15`, unchecked | Locked `Just Me`, `0 min` auto-saved, review-only prompt | Verified logic |
| Invalid range | `"Test"`, `0`, `999` | Inline error message shown, calculation blocked | Verified logic |
| Contact empty / bad email | `""`, `"not-an-email"`, `"hi"` | Inline error shown, button stays clean | Verified logic |
| Contact valid + double-click | Valid fields clicked twice in < 4s | First click builds safe `mailto:` link & disables button 4s; second click blocked | Verified logic |

- [ ] **Optional Formspree upgrade:** If you want server-side email delivery without opening a mail client, sign up on Formspree free tier and wire the endpoint URL into `#contact-form` (already commented in `docs/index.html`).
- [ ] Save 1 screenshot of a live test run inside your browser (`screenshots/w06_dynamic_feature_test.png`).
