# Explain It Like You Built It (`CUSTOM-MQX0CE9V-B5BB265F`)

- **Portal Card:** `CUSTOM-MQX0CE9V-B5BB265F` (Week 5 · Build+)
- **Topic Explained:** How my portfolio's live **Workflow Triage Calculator** and **GitHub Pages deploy** actually work.

---

## Plain-Words Explanation (As If Teaching a Friend)

Think of `docs/index.html` as a single self-contained booklet sitting inside a folder called `docs/` on GitHub. Whenever I push an update to the `main` branch, GitHub Pages acts like a quiet librarian: it takes the exact HTML, CSS, and SVG files in `docs/` and serves them over HTTPS at `https://shrimantasatpati.github.io/flyrank-ai-fluency/` — no separate server computer needs to stay turned on.

The visual look comes from CSS custom properties (`:root`) at the top of the file — basically four named paint buckets (`--bg`, `--surface`, `--ink`, `--accent`). Changing `--accent` once recolors every button, link, and badge across the whole page. For phone screens, I used CSS Grid with `repeat(auto-fit, minmax(300px, 1fr))`: on a wide laptop, two case-study cards sit side by side; on a narrow phone, they automatically stack into one clean column without writing complex layout code.

The interactive calculator runs right inside your browser using a short JavaScript block. When you hit **Classify Task**, `e.preventDefault()` stops the browser from reloading the page, reads your three inputs, checks that the numbers are inside sane bounds, runs simple keyword rules (locking irreversible tasks like emails or deletions to `Just Me`), computes monthly minutes saved, and updates the result box directly in the DOM. Nothing you type ever leaves your laptop or gets sent to an API — it's private by design.
