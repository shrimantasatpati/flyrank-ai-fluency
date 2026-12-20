# Decide Once: Identity Kit (`CUSTOM-MQX00WJN-0CE9EDFA`)

- **Portal Card:** `CUSTOM-MQX00WJN-0CE9EDFA` (Week 3 · Foundations · 2h)
- **Implemented verbatim in:** `docs/index.html`, `docs/case-studies.html`, and `docs/assets/*.svg`

---

## 1. Typography (2 Free Fonts)

| Role | Font Family | Fallback | Weight | Source |
|---|---|---|---|---|
| **Display / Headings & Body** | `Inter` | `system-ui, -apple-system, sans-serif` | 400 / 500 / 600 / 700 | Google Fonts (free) |
| **Code / Metrics / Badges** | `JetBrains Mono` | `ui-monospace, Consolas, monospace` | 400 / 500 | Google Fonts (free) |

*(Loaded via Google Fonts with `display=swap` and clean system fallbacks so pages stay fast and legible even offline.)*

---

## 2. Calm 4-Color Palette (Hex Codes + WCAG Contrast)

| Token | Hex | Usage | Notes |
|---|---|---|---|
| `--bg` | `#F7F7F4` | Page background | Warm off-white paper tone; softer than harsh `#FFFFFF` |
| `--surface` | `#FFFFFF` | Cards, form, tool panel | Crisp subtle separation (`1px solid #E2E5E1`) |
| `--ink` | `#16202A` | Primary headings & body text | High contrast (`> 14:1` on `--bg` and `--surface`) |
| `--accent` | `#0F766E` | Links, primary CTA, diagram highlights | Deep calm teal (`~5.4:1` on white — passes WCAG AA) |

*(Supporting neutral muted ink `--muted: #4A5568` for metadata and subtle `#E2E5E1` hairlines — still within the same calm neutral family.)*

---

## 3. Logo / Favicon Spec

- **Mark:** Geometric `SS` monogram inside a rounded `#0F766E` square (`rx="8"`), crisp `#F7F7F4` strokes.
- **Asset:** [docs/assets/favicon.svg](../../docs/assets/favicon.svg) (inline SVG — sharp at 16px, 32px, and Retina sizes, zero pixelation, ~450 bytes).

---

## 4. Two-Line Style Note (Saved in Claude Project)

> Warm editorial paper (`#F7F7F4`), deep slate ink (`#16202A`), and one calm teal accent (`#0F766E`) paired with Inter and JetBrains Mono. No neon gradients, no floating blobs, no fake stock photography — let real engineering artifacts and clean diagrams carry the page.
