# Open It on Your Phone (`CUSTOM-MQX0F1Q7-8C275C69`)

- **Portal Card:** `CUSTOM-MQX0F1Q7-8C275C69` (Week 6 · Build+ · 4h)
- **Live URL:** `https://shrimantasatpati.github.io/flyrank-ai-fluency/`

---

## Responsive Design Fixes Already Built In
- `<meta name="viewport" content="width=device-width, initial-scale=1.0">` present on every HTML page.
- Fluid typography via CSS `clamp()` (`h1`: `2rem → 3rem`, `h2`: `1.45rem → 1.9rem`) avoids cramped or overflowing headlines on `360px` phones.
- Responsive `repeat(auto-fit, minmax(190px/220px/300px, 1fr))` grids collapse cleanly to 1 column on narrow screens.
- SVG diagrams use `width: 100%; height: auto;` inside `viewBox` — zero horizontal overflow or blurriness on Retina screens.
- Sticky header wraps gracefully (`flex-wrap: wrap`) and tightens section padding at `@media (max-width: 600px)`.
- Tap-friendly CTA buttons (`padding: 11px 20px`) and WCAG AA+ contrast (`#16202A` on `#F7F7F4` > `14:1`; `#0F766E` on `#FFFFFF` ~`5.4:1`).

## Real-Phone Fix Log *(User Action Required — Do Not Fake)*
- [ ] Open `https://shrimantasatpati.github.io/flyrank-ai-fluency/` on a **real smartphone** (portrait + landscape) and check:
  - [ ] No horizontal scrolling
  - [ ] Nav links readable & tappable
  - [ ] SVG diagram text legible on phone (pinch/zoom or resize if cramped)
  - [ ] Calculator & Contact form inputs don't clip
- [ ] Save before/after screenshots (`screenshots/w06_phone_check.png`) and record any tweaks made below:

| Device / Browser | Issue Found | Fix Applied | Verified |
|---|---|---|---|
| Narrow desktop/tablet pane (~600px) | Right edge of `Contact` link clipped inside sticky header | Tightened nav gaps, added `white-space: nowrap`, and forced full-width wrapped `nav` under `600px` in `docs/index.html` | Pushed to `main` (auto-deploying) |
| `[YOUR PHONE]` | `[NONE / ISSUE]` | `[FIX]` | `[ ]` |
