# PF-04 — Personal Website Live on HTTPS + DNS Walkthrough

- **Portal Card:** `PF-04` (Week 5 · Build · 6h)
- **Live HTTPS Portfolio URL:** `https://shrimantasatpati.github.io/flyrank-ai-fluency/`
- **Existing Personal Blog:** `https://shrimanta-satpati.github.io/`
- **ML Capstone Paper URL:** `https://shrimantasatpati.github.io/flyrank-ml-internship/`

---

## Plain-English DNS, CNAME, Resolver & HTTPS Walkthrough (~350 words)

When someone types `https://shrimantasatpati.github.io/flyrank-ai-fluency/` into a browser, their device does not yet know which machine on the internet holds my HTML files. It asks a **DNS resolver** (usually operated by their ISP, Cloudflare `1.1.1.1`, or Google `8.8.8.8`). Think of DNS like the internet's contact directory: it translates a human-readable domain name into a numeric IP address.

For a **GitHub Pages subdomain** (`*.github.io`), GitHub already manages the top-level DNS records pointing to GitHub's edge CDN servers. If I later attach a **custom domain** (such as `portfolio.example.com`), I would log into my registrar and create a **CNAME record** (`portfolio` → `shrimantasatpati.github.io.`). A CNAME ("Canonical Name") is simply an alias saying *"go look up the address of this other hostname instead."* (For a bare root/apex domain like `example.com`, DNS uses `A`/`AAAA` records pointing to GitHub Pages IP addresses instead, because root records generally cannot be pure CNAMEs.)

Once the browser receives the IP address, it connects and checks **HTTPS (TLS)**. GitHub Pages automatically provisions and renews a free **Let's Encrypt TLS certificate** proving that the server genuinely controls the hostname and encrypting every byte in transit (so no Wi-Fi snooper can read or tamper with the page). When a request arrives for `/flyrank-ai-fluency/`, GitHub's edge server matches the repository name and serves `docs/index.html` from my `main` branch.

Why verify the site **logged out** (or in an incognito tab)? Because a logged-in author session can hide broken permissions, private repo settings, or cached local assets. Checking the URL in incognito and on cellular mobile guarantees any recruiter sees the exact same working HTTPS page.

---

## Manual Profile Linking Checklist (User Action)
- [ ] Verify `https://shrimantasatpati.github.io/flyrank-ai-fluency/` opens cleanly in an **incognito browser** over HTTPS.
- [ ] Add the live URL to your **LinkedIn** profile (`Contact Info` / `Featured`) and **CV / LaTeX resume** (`shrimantasatpati/resume`).
- [ ] Replace the footer badge pill once FlyRank issues the official completion badge after capstone approval (`https://internship-badge.netlify.app/`).
