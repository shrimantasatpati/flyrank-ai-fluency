# Break Your Own Site (`CUSTOM-MQX0LDQC-0D807C09`)

- **Portal Card:** `CUSTOM-MQX0LDQC-0D807C09` (Week 7 · Submit · 2h — hardening gate)
- **Automated Audit Script:** `scripts/qa_audit.py` (receipt: `workflows/outputs/qa_audit_report.json`)

---

## 1. Real Bugs Caught & Fixed (Before → After)

| # | Defect Found | Severity | Bucket | Resolution |
|---:|---|---|---|---|
| 1 | `docs/index.html` used `innerHTML` with a template-interpolated `mailto:` string | Medium (XSS hygiene) | **Fix Now** | Replaced with safe `document.createElement("a")` + `.href` + `.textContent`. |
| 2 | `scripts/qa_audit.py` scanned HTML comments & inline JS string literals, falsely flagging commented portrait `assets/profile.webp` and `${mailto}` | Low (audit false positive) | **Fix Now** | Stripped HTML comments & `<script>` blocks before static relative-link audit. |
| 3 | Contact form sends via `mailto:` rather than server-side POST | Info | **Known Limitation** | Intentional for `$0/mo` static privacy; optional Formspree hook is commented directly in `docs/index.html`. |
| 4 | SVG diagram labels scale down on very small (`360px`) phones | Low | **Known Limitation** | Readable on pinch-zoom; crisp vector SVG keeps file sizes tiny (`3.08 KB` & `4.47 KB`). |
| 5 | LinkedIn URL & PDF CV links not yet added | Low | **Known Limitation** | Awaiting user's preferred public links (`CUSTOM_the_through_line.md`). |

---

## 2. Stress-Test & SEO/Meta Checklist

- **Empty form submit:** Blocked inline with clear error message (`All fields are required`).
- **Garbage email (`not-an-email`):** Blocked inline (`Please enter a valid email address`).
- **Double-submit spam (< 4s):** Button disabled for 4 seconds + inline throttle warning.
- **Calculator bad numbers (`0`, `999`, blank):** Blocked inline with valid range prompt.
- **Broken internal links:** `0` broken relative links across `index.html` and `case-studies.html`.
- **SEO / Meta:** `<title>`, `<meta name="description">`, `<meta name="viewport">`, `og:title`, `og:description`, `og:image`, Twitter card, `favicon.svg`, `robots.txt`, and `sitemap.xml` all verified.
- **Asset sizes:** `favicon.svg` (`0.32 KB`), `og-card.svg` (`1.40 KB`), `ml-pipeline-card.svg` (`3.08 KB`), `mcp-suite-card.svg` (`4.47 KB`) — total image payload **< 10 KB**!
- **Secret hygiene:** `0` secrets (`hf_`, `sk-`, `ghp_`, `AIza`) anywhere in tracked files.
- [ ] **Optional manual check:** Run Google Lighthouse / PageSpeed Insights on `https://shrimantasatpati.github.io/flyrank-ai-fluency/` after deploy and record the real score.
