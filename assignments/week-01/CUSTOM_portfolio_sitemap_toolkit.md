# Draw the Path: Portfolio Sitemap + Toolkit (`CUSTOM-MQWZGZCD-45C6C6BE`)

- **Portal Card:** `CUSTOM-MQWZGZCD-45C6C6BE` (Week 1 · Setup · 3h)
- **Live Site Target:** `https://shrimantasatpati.github.io/flyrank-ai-fluency/`

---

## 1. Minimal Portfolio Sitemap

```mermaid
flowchart TD
    Home["index.html — Home (Single-Page Core)"]
    Home --> Hero["1. Hero: Proof Statement + Primary CTA (Inspect Work / Contact)"]
    Home --> Cases["2. Selected Case Studies (4 verified 3-beat cards)"]
    Home --> Interactive["3. Live Demo: AI Workflow Triage & ROI Calculator"]
    Home --> Stack["4. Engineering Principles & Agent Architecture (MCP Diagram)"]
    Home --> About["5. About: Verified Roles, Links (GitHub, Blog, FlyRank Paper)"]
    Home --> Contact["6. Contact: Validated Form + mailto Fallback"]
    Home --> Footer["7. Footer: Badge Slot + Privacy & AI Transparency Note"]
    Cases --> Deep["case-studies.html — Full 3-Beat Technical Notes"]
    Home --> Blank["blank-milestone.html — Archived Week 4 Empty-but-Live Check"]
```

---

## 2. Pressure-Test Prompt & Revision Made

**Prompt used:**
> Review this portfolio sitemap for a technical hiring manager who gives a site 30 seconds on a phone. Identify the weakest section, any unnecessary page, and one concrete structural change that makes proof visible faster.

**Pressure-test critique & change applied (≥ 1 real change):**
1. **Defect found:** Having separate pages for *Projects*, *Writing*, *Resume*, and *Agent Demo* forces extra clicks on mobile before a visitor sees real evidence.
2. **Change made:** Collapsed the core journey into **one calm scrollable `index.html`** with jump links (`Work`, `Live Tool`, `About`, `Contact`), putting the **4 verified 3-beat case studies immediately below the hero** and moving deep-dive notes to a single companion `case-studies.html` page.
3. **Second change:** Added an inline **interactive Workflow Triage & ROI Calculator** directly on the page so visitors can *use* something immediately rather than only reading static claims.

---

## 3. Toolkit Setup Checklist

| Tool | Role in Track | Status / Action |
|---|---|---|
| GitHub + GitHub Pages | Code host + free HTTPS static hosting | Ready (`shrimantasatpati/flyrank-ai-fluency`) |
| Python 3.11 (local) | Automation workflow, 3-agent MCP server, tests, QA audit | Verified locally (`Python 3.11.4`) |
| Node.js (local) | Optional tooling / browser checks | Verified locally (`v24.14.0`) |
| Claude Project (Tutor) | Context hub with proof statement, voice card, identity kit | **Manual:** create & screenshot (`FL-01`) |
| ChatGPT / Gemini / Perplexity | Cross-model comparison (`FL-02`) & research checks | **Manual:** sign into free accounts if not already |
| Hand-drawn / paper sitemap photo | Card asks for a photo of your sketch | **Manual:** sketch the flowchart above on paper, snap a photo, save as `screenshots/w01_sitemap_sketch.jpg` |
