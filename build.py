"""Omega Superior Maintenance — static site builder.

Pages live in src/pages/*.html. Each file starts with a JSON front-matter comment:
    <!--{"title": "...", "description": "...", "nav": "services", "cta": true}-->
followed by the page's <main> content. build.py wraps every page with the shared
<head>, header (menu + submenus), CTA band and footer, and writes <name>.html at the
repo root (GitHub Pages serves the root).

Run:  python build.py
"""
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
PAGES = ROOT / "src" / "pages"

PHONE = "647-427-4410"
TEL = "+16474274410"
EMAIL = "info@omegamaintenance.ca"

# ---- Site architecture (Excel "V2 Rev - Site Architecture") ----
SERVICES = [
    ("janitorial", "Janitorial &amp; Office Cleaning", "Daily, nightly &amp; periodic programs"),
    ("superintendent", "Superintendent Services", "On-site &amp; relief superintendents"),
    ("maintenance", "Building Maintenance", "Handyman, painting &amp; repairs"),
    ("carpet", "Commercial Carpet Cleaning", "IICRC-standard methods"),
    ("windows", "Window Cleaning &amp; Power Washing", "Glass, entrances &amp; garages"),
    ("turnover", "Turnover Cleaning", "Suites ready for the next resident"),
]
INDUSTRIES = [
    ("condominiums", "Condominiums", "Condo corporations &amp; managers"),
    ("apartments", "Apartment Buildings", "Rental &amp; REIT portfolios"),
    ("commercial", "Commercial &amp; Office Buildings", "Office towers &amp; commercial"),
    ("industrial", "Industrial Facilities &amp; Warehouses", "Plants &amp; distribution"),
    ("medical", "Medical Offices", "Clinics &amp; healthcare suites"),
    ("retail", "Shopping Centres", "Malls &amp; retail plazas"),
]
AREAS = [
    ("toronto", "Toronto &amp; GTA", "Head office · North York"),
    ("mississauga", "Mississauga", "Peel Region"),
    ("oakville", "Oakville", "Halton Region"),
    ("hamilton", "Hamilton", "Golden Horseshoe"),
    ("london", "London", "Southwestern Ontario"),
]

CHEV = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5L6 8l3.5-3.5"/></svg>'


def dd(key, label, href, items, page, current, cols=1, foot=""):
    """Desktop nav item with dropdown panel."""
    links = "".join(
        f'<a href="{page}#{i}"><b>{l}</b><span>{s}</span></a>' for i, l, s in items
    )
    cur = ' aria-current="page"' if current == key else ""
    return (
        f'<div class="dd{" is-current" if current == key else ""}">'
        f'<a class="dd__top" href="{href}"{cur}>{label}</a>'
        f'<button class="dd__btn" aria-expanded="false" aria-label="{label} menu">{CHEV}</button>'
        f'<div class="dd__panel dd__panel--c{cols}"><div class="dd__links">{links}</div>'
        f'<a class="dd__all" href="{href}">{foot} <span class="arr">→</span></a></div></div>'
    )


def mgroup(label, href, items, page):
    links = "".join(f'<a href="{page}#{i}">{l}</a>' for i, l, _ in items)
    return (
        f'<div class="mnav__group"><div class="mnav__row"><a href="{href}">{label}</a>'
        f'<button class="mnav__toggle" aria-expanded="false" aria-label="Show {label} pages">{CHEV}</button></div>'
        f'<div class="mnav__sub"><div>{links}</div></div></div>'
    )


def header(current):
    def top(key, label, href):
        cur = ' aria-current="page"' if current == key else ""
        return f'<a class="nav__link" href="{href}"{cur}>{label}</a>'

    nav = "".join([
        dd("services", "Services", "services.html", SERVICES, "services.html", current, 1, "All services"),
        dd("industries", "Industries Served", "industries.html", INDUSTRIES, "industries.html", current, 2, "All industries"),
        dd("areas", "Service Areas", "service-areas.html", AREAS, "service-areas.html", current, 1, "All service areas"),
        top("about", "About", "about.html"),
        top("contact", "Contact", "contact.html"),
    ])
    mnav = "".join([
        mgroup("Services", "services.html", SERVICES, "services.html"),
        mgroup("Industries Served", "industries.html", INDUSTRIES, "industries.html"),
        mgroup("Service Areas", "service-areas.html", AREAS, "service-areas.html"),
        '<div class="mnav__group"><div class="mnav__row"><a href="about.html">About</a></div></div>',
        '<div class="mnav__group"><div class="mnav__row"><a href="contact.html">Contact</a></div></div>',
    ])
    return f"""<a class="skip" href="#main">Skip to content</a>

<header class="hdr" id="hdr">
  <div class="hdr__in wrap">
    <a href="index.html" class="hdr__logo" aria-label="Omega Superior Maintenance — Home">
      <img class="logo-w" src="assets/img/logo-white.png" alt="Omega Superior Maintenance Inc." width="160" height="47">
      <img class="logo-c" src="assets/img/logo-color.png" alt="" width="160" height="47" aria-hidden="true">
    </a>
    <nav class="hdr__nav" aria-label="Main">{nav}</nav>
    <div class="hdr__cta">
      <a href="tel:{TEL}" class="hdr__tel">{PHONE}</a>
      <a href="index.html#qualifications" class="btn btn--accent btn--sm">View Qualifications</a>
      <button class="hdr__burger" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button>
    </div>
  </div>
  <nav class="mnav" id="mnav" aria-label="Mobile">
    {mnav}
    <a href="index.html#qualifications" class="mnav__tel">View Qualifications →</a>
    <a href="tel:{TEL}" class="mnav__tel">{PHONE}</a>
  </nav>
</header>
"""


def cta():
    return f"""
<!-- ============ CTA ============ -->
<section class="cta" id="get-started">
  <img class="cta__bg" src="assets/img/hero-towers.jpg" alt="" loading="lazy">
  <div class="cta__shade"></div>
  <div class="wrap cta__in">
    <div class="cta__txt">
      <p class="eyebrow eyebrow--light">Get started</p>
      <h2>Let's talk about your portfolio.</h2>
      <p>Tell us about your buildings and we'll show you how Omega would handle them — scope, staffing and supervision.</p>
      <div class="hero__btns">
        <a href="contact.html" class="btn btn--accent">Request a Quote <span class="arr">→</span></a>
        <a href="tel:{TEL}" class="btn btn--ghost">Call {PHONE}</a>
      </div>
    </div>
    <div class="cta__card">
      <p class="cta__card-k">Head office</p>
      <ul>
        <li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span>Phone</span><a href="tel:{TEL}">{PHONE}</a></li>
        <li><span>Address</span>3858 Chesswood Drive<br>North York, ON</li>
        <li><span>Office hours</span>Mon–Fri · 8:00 am – 4:30 pm</li>
        <li><span>Field teams</span>24/7/365</li>
      </ul>
    </div>
  </div>
</section>
"""


def footer():
    col = lambda title, href, items, page: (
        f'<div class="ftr__col"><h4><a href="{href}">{title}</a></h4>'
        + "".join(f'<a href="{page}#{i}">{l}</a>' for i, l, _ in items) + "</div>"
    )
    return f"""
<footer class="ftr">
  <div class="wrap">
    <div class="ftr__top">
      <div class="ftr__brand">
        <img src="assets/img/logo-white.png" alt="Omega Superior Maintenance Inc." width="200" height="58" loading="lazy">
        <p>Commercial cleaning and janitorial services, professionally managed, for Toronto, the GTA and Southern Ontario.</p>
        <ul class="ftr__social">
          <li><a href="https://www.linkedin.com/company/omegasuperiormaintenance/" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24"><path d="M4.5 3a2 2 0 110 4 2 2 0 010-4zM3 9h3v12H3zM9 9h3v1.7c.5-.9 1.7-2 3.6-2 3.4 0 4.4 2.1 4.4 5.3V21h-3v-6.2c0-1.6-.3-3-2.1-3-1.9 0-2.9 1.1-2.9 3.1V21H9z"/></svg></a></li>
          <li><a href="https://www.facebook.com/OmegaSuperiorMaintenance" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24"><path d="M14 8V6.3c0-.8.2-1.3 1.4-1.3H17V2h-2.6C11.4 2 10.5 3.6 10.5 6v2H8v3h2.5v11H14V11h2.6l.4-3z"/></svg></a></li>
          <li><a href="https://www.instagram.com/omegasuperiormaintenance/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24"><path d="M7.5 2h9A5.5 5.5 0 0122 7.5v9a5.5 5.5 0 01-5.5 5.5h-9A5.5 5.5 0 012 16.5v-9A5.5 5.5 0 017.5 2zm0 2A3.5 3.5 0 004 7.5v9A3.5 3.5 0 007.5 20h9a3.5 3.5 0 003.5-3.5v-9A3.5 3.5 0 0016.5 4zM12 7a5 5 0 110 10 5 5 0 010-10zm0 2a3 3 0 100 6 3 3 0 000-6zm5.3-3.3a1.2 1.2 0 110 2.4 1.2 1.2 0 010-2.4z"/></svg></a></li>
        </ul>
      </div>
      {col("Services", "services.html", SERVICES, "services.html")}
      {col("Industries Served", "industries.html", INDUSTRIES, "industries.html")}
      {col("Service Areas", "service-areas.html", AREAS, "service-areas.html")}
      <div class="ftr__col">
        <h4>Company</h4>
        <a href="about.html">About Omega</a><a href="index.html#qualifications">Qualifications</a><a href="about.html#careers">Careers</a><a href="contact.html">Contact</a><a href="#">Privacy Policy</a>
      </div>
    </div>
    <div class="ftr__bars" aria-hidden="true"><i></i><i></i><i></i></div>
    <div class="ftr__bot">
      <p>© 2026 Omega Superior Maintenance Inc. All rights reserved.</p>
      <p>3858 Chesswood Drive, North York, ON · <a href="tel:{TEL}">{PHONE}</a></p>
    </div>
  </div>
</footer>
"""


def page(meta, body):
    title = meta["title"]
    desc = meta["description"]
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{escape(desc, quote=True)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Funnel+Display:wght@400;500;600&family=Funnel+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="{meta.get("body", "")}">

{header(meta.get("nav", ""))}
<main id="main">
{body.strip()}
</main>
{cta() if meta.get("cta", True) else ""}{footer()}
<script src="assets/main.js"></script>
</body>
</html>
"""


def main():
    built = []
    for src in sorted(PAGES.glob("*.html")):
        raw = src.read_text(encoding="utf-8")
        m = re.match(r"\s*<!--(\{.*?\})-->", raw, re.S)
        if not m:
            raise SystemExit(f"{src.name}: missing JSON front matter")
        meta = json.loads(m.group(1))
        out = ROOT / src.name
        out.write_text(page(meta, raw[m.end():]), encoding="utf-8", newline="\n")
        built.append(src.name)
    print("built:", ", ".join(built))


if __name__ == "__main__":
    main()
