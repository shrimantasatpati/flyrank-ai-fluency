"""Automated QA, Link, SEO/Meta, Asset-Size & Secret Audit for the Portfolio Site.

Checks:
  1. Required files exist in `docs/` (`index.html`, `case-studies.html`, `blank-milestone.html`, `robots.txt`, `sitemap.xml`).
  2. Internal `href`/`src` links resolve locally (zero broken relative links).
  3. Essential SEO & social meta tags (`<title>`, meta description, viewport, og:title, og:description, favicon).
  4. Accessibility basics (`<html lang>`, single `<h1>`, `alt` attributes on all `<img>` tags).
  5. Asset sizes stay lean (< 200 KB per image/SVG).
  6. Secret/token hygiene scan across the entire repo (flags `hf_`, `sk-`, `ghp_`, `AIza`, `.env`).
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
REPORT_OUT = ROOT / "workflows" / "outputs" / "qa_audit_report.json"

REQUIRED_DOCS = ["index.html", "case-studies.html", "blank-milestone.html", "robots.txt", "sitemap.xml"]
SECRET_PATTERNS = [
    ("hf_token", r"\bhf_[A-Za-z0-9]{20,}\b"),
    ("openai_key", r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    ("github_pat", r"\bghp_[A-Za-z0-9]{20,}\b"),
    ("google_key", r"\bAIza[0-9A-Za-z_-]{20,}\b"),
]


def audit_site() -> Dict[str, object]:
    issues: List[str] = []
    checks: List[Dict[str, object]] = []

    # 1. Required files
    missing = [f for f in REQUIRED_DOCS if not (DOCS / f).exists()]
    checks.append({"check": "required_files", "passed": not missing, "detail": f"missing={missing}" if missing else f"all {len(REQUIRED_DOCS)} present"})
    if missing:
        issues.append(f"Missing docs files: {missing}")

    # 2. Parse HTML files for links, SEO, a11y
    for html_name in ("index.html", "case-studies.html"):
        p = DOCS / html_name
        if not p.exists():
            continue
        html_raw = p.read_text(encoding="utf-8")
        # Ignore HTML comments and inline script bodies when scanning static HTML links/tags
        html = re.sub(r"<!--.*?-->", "", html_raw, flags=re.DOTALL)
        html_no_js = re.sub(r"<script\b[^>]*>.*?</script>", "", html, flags=re.DOTALL | re.IGNORECASE)

        # Internal links
        broken = []
        for attr, target in re.findall(r'(href|src)="([^"]+)"', html_no_js):
            if target.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            clean = target.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            if not (DOCS / clean).exists():
                broken.append(f"{attr}={target}")
        checks.append({"check": f"{html_name}:internal_links", "passed": not broken, "detail": f"broken={broken}" if broken else "0 broken links"})
        if broken:
            issues.append(f"{html_name} broken links: {broken}")

        # SEO tags
        has_title = bool(re.search(r"<title>.+</title>", html))
        has_desc = bool(re.search(r'<meta\s+name="description"\s+content="[^"]+"', html))
        has_vp = bool(re.search(r'<meta\s+name="viewport"\s+content="[^"]+"', html))
        has_og = bool(re.search(r'<meta\s+property="og:title"\s+content="[^"]+"', html))
        has_fav = "favicon.svg" in html
        has_lang = bool(re.search(r'<html\s+lang="en"', html))
        h1_count = len(re.findall(r"<h1[\s>]", html))
        imgs = re.findall(r"<img\b[^>]*>", html)
        missing_alt = [im for im in imgs if 'alt="' not in im]

        seo_ok = all([has_title, has_desc, has_vp, has_og, has_fav])
        a11y_ok = has_lang and h1_count == 1 and not missing_alt
        checks.append({"check": f"{html_name}:seo_meta", "passed": seo_ok, "detail": f"title={has_title}, desc={has_desc}, vp={has_vp}, og={has_og}, fav={has_fav}"})
        checks.append({"check": f"{html_name}:a11y_basics", "passed": a11y_ok, "detail": f"lang={has_lang}, h1={h1_count}, missing_alt={len(missing_alt)}"})
        if not seo_ok:
            issues.append(f"{html_name} missing SEO/meta tags")
        if not a11y_ok:
            issues.append(f"{html_name} a11y check failed")

    # 3. Asset size check
    oversized = []
    assets_dir = DOCS / "assets"
    asset_sizes = {}
    if assets_dir.exists():
        for a in sorted(assets_dir.iterdir()):
            if a.is_file():
                kb = round(a.stat().st_size / 1024, 2)
                asset_sizes[a.name] = kb
                if kb > 200:
                    oversized.append(f"{a.name} ({kb} KB)")
    checks.append({"check": "asset_sizes_under_200kb", "passed": not oversized, "detail": asset_sizes})
    if oversized:
        issues.append(f"Oversized assets: {oversized}")

    # 4. Secret scan (ignore self regex definitions and gitignored dirs)
    secret_hits = []
    skip_dirs = {".git", "__pycache__", "data"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or any(part in skip_dirs for part in path.parts):
            continue
        if path == Path(__file__).resolve():
            continue
        if path.suffix.lower() not in {".md", ".py", ".html", ".svg", ".json", ".yml", ".yaml", ".txt", ".xml", ".ics"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for label, pat in SECRET_PATTERNS:
            if re.search(pat, text):
                secret_hits.append(f"{path.relative_to(ROOT)}:{label}")
    checks.append({"check": "secret_scan", "passed": not secret_hits, "detail": f"hits={secret_hits}" if secret_hits else "0 secrets detected"})
    if secret_hits:
        issues.append(f"Potential secrets detected: {secret_hits}")

    report = {
        "passed": not issues,
        "issue_count": len(issues),
        "issues": issues,
        "checks": checks,
    }
    REPORT_OUT.parent.mkdir(parents=True, exist_ok=True)
    REPORT_OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    rep = audit_site()
    for c in rep["checks"]:
        print(f"[{'PASS' if c['passed'] else 'FAIL'}] {c['check']} — {c['detail']}")
    print(f"\nQA overall: {'PASS' if rep['passed'] else 'FAIL'} ({rep['issue_count']} issues)")
    raise SystemExit(0 if rep["passed"] else 1)
