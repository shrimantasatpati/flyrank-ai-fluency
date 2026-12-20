# Three Roads: Choose Your Stack with AI (`CUSTOM-MQX06U8B-9AAA4FBA`)

- **Portal Card:** `CUSTOM-MQX06U8B-9AAA4FBA` (Week 4 · Build · 2h)
- **Constraints Given to AI:** Free hosting only (`$0/mo`), single-maintainer simplicity, fast phone loading over HTTPS, displays structured case studies + SVG diagrams + interactive JS tool + form validation.

---

## 1. Three Stack Options Compared

| Option | Stack + Free Host | Strengths | Trade-offs | Cost |
|---|---|---|---|---|
| **A — Static HTML/CSS/JS** *(CHOSEN)* | Single-file semantic HTML + CSS variables + vanilla JS on **GitHub Pages (`main /docs`)** | Zero build step, zero dependency drift, instant deploys on `git push`, trivial for anyone to read/audit, tiny payload (~30 KB total). | No server-side DB; dynamic contact delivery uses `mailto:` or optional Formspree endpoint. | `$0/mo` |
| **B — Vite + React + Netlify** | React SPA built via Vite, deployed on **Netlify** | Great for stateful multi-view apps; built-in Netlify Forms free tier. | Overkill for a calm 4-case-study portfolio; adds `node_modules`, build failures, and extra JS payload on mobile. | `$0/mo` |
| **C — Next.js + Vercel** | Full-stack App Router on **Vercel** | SSR, API routes, server actions, image optimization. | Heavy framework maintenance for static copy + simple widgets; locks simple edits behind framework upgrades. | `$0/mo` |

---

## 2. Decision & Backend Rationale

- **Chosen stack:** **Option A — Static HTML/CSS/JS on GitHub Pages** (`https://shrimantasatpati.github.io/flyrank-ai-fluency/`).
- **Why it beats B & C:** Keeps the portfolio maintainable years from now with zero npm vulnerabilities, zero cold starts, and sub-100ms loads on phones. Matches the exact `main /docs` pattern proven in `flyrank-ml-internship`.
- **Backend decision:** No database needed. The interactive **Workflow Triage & ROI Calculator** runs 100% client-side (zero privacy risk), and the **Contact Form** validates client-side with a `mailto:` handoff (with a commented optional Formspree hook if server-side delivery is desired later).
