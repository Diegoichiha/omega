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

from content import AREA_PAGES, INDUSTRY_PAGES, SERVICE_INFO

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
    ("carpet", "Commercial Carpet &amp; Floor Cleaning", "Extraction, encapsulation &amp; floor care"),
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

IND_FILE = {p["id"]: p["file"] for p in INDUSTRY_PAGES}
AREA_FILE = {p["id"]: p["file"] for p in AREA_PAGES}
# (href, label, sub) used by menus, submenus and footer
SVC_LINKS = [(f"services.html#{i}", l, s) for i, l, s in SERVICES]
IND_LINKS = [(IND_FILE[i], l, s) for i, l, s in INDUSTRIES]
AREA_LINKS = [(AREA_FILE[i], l, s) for i, l, s in AREAS]

CHEV = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5L6 8l3.5-3.5"/></svg>'


def dd(key, label, href, items, current, cols=1, foot=""):
    """Desktop nav item with dropdown panel."""
    links = "".join(
        f'<a href="{h}"><b>{l}</b><span>{s}</span></a>' for h, l, s in items
    )
    cur = ' aria-current="page"' if current == key else ""
    return (
        f'<div class="dd{" is-current" if current == key else ""}">'
        f'<a class="dd__top" href="{href}"{cur}>{label}</a>'
        f'<button class="dd__btn" aria-expanded="false" aria-label="{label} menu">{CHEV}</button>'
        f'<div class="dd__panel dd__panel--c{cols}"><div class="dd__links">{links}</div>'
        f'<a class="dd__all" href="{href}">{foot} <span class="arr">→</span></a></div></div>'
    )


def mgroup(label, href, items):
    links = "".join(f'<a href="{h}">{l}</a>' for h, l, _ in items)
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
        dd("services", "Services", "services.html", SVC_LINKS, current, 1, "All services"),
        dd("industries", "Industries Served", "industries.html", IND_LINKS, current, 2, "All industries"),
        dd("areas", "Service Areas", "service-areas.html", AREA_LINKS, current, 1, "All service areas"),
        top("about", "About", "about.html"),
        top("contact", "Contact", "contact.html"),
    ])
    mnav = "".join([
        mgroup("Services", "services.html", SVC_LINKS),
        mgroup("Industries Served", "industries.html", IND_LINKS),
        mgroup("Service Areas", "service-areas.html", AREA_LINKS),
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
    col = lambda title, href, items: (
        f'<div class="ftr__col"><h4><a href="{href}">{title}</a></h4>'
        + "".join(f'<a href="{h}">{l}</a>' for h, l, _ in items) + "</div>"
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
      {col("Services", "services.html", SVC_LINKS)}
      {col("Industries Served", "industries.html", IND_LINKS)}
      {col("Service Areas", "service-areas.html", AREA_LINKS)}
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


# ---------------------------------------------------------------------------
# Detail-page templates (one page per industry and per service area)
# ---------------------------------------------------------------------------
def faq_html(items):
    return "".join(
        f'<div class="faq__item"><button class="faq__q" aria-expanded="false">{q}<i></i></button>'
        f'<div class="faq__a"><div><p>{a}</p></div></div></div>'
        for q, a in items
    )


# Line icons per service (24x24, stroke) — shown on service cards
SVC_ICONS = {
    "janitorial": '<path d="M9 8h5v3l2 2v8H8v-8l1-2z"/><path d="M9 8V5h4l3 2"/><path d="M19 4.5h.01M20.5 7h.01M20.5 2.5h.01"/><path d="M8 16h8"/>',
    "superintendent": '<circle cx="12" cy="8" r="3.2"/><path d="M5 21c0-3.9 3.1-7 7-7s7 3.1 7 7"/><path d="M7.5 5.5c1.2-1.6 2.7-2.3 4.5-2.3s3.3.7 4.5 2.3"/>',
    "maintenance": '<path d="M14.7 6.3a4 4 0 00-5.3 5.3L3.5 17.5a1.4 1.4 0 002 2l5.9-5.9a4 4 0 005.3-5.3l-2.4 2.4-2.3-.4-.4-2.3z"/>',
    "carpet": '<rect x="3.5" y="5" width="13" height="14" rx="1"/><path d="M3.5 9h13M3.5 13h13M3.5 17h13"/><path d="M16.5 7.5c2.2 0 4 1.8 4 4s-1.8 4-4 4"/>',
    "windows": '<rect x="4" y="3" width="16" height="18" rx="1.2"/><path d="M12 3v18M4 12h16"/><path d="M7 8.5l2-2M15 8.5l2-2"/>',
    "turnover": '<path d="M6 21V4.5A1.5 1.5 0 017.5 3h9A1.5 1.5 0 0118 4.5V21"/><path d="M3 21h18"/><path d="M14.5 12.5h.01"/><path d="M10 8l2-2 2 2"/>',
}


def svc_cards(mapping):
    """mapping: service id -> audience-specific text (or None for generic)."""
    out = []
    for sid, text in mapping.items():
        label, generic = SERVICE_INFO[sid]
        out.append(
            f'<a class="scard" href="services.html#{sid}">'
            f'<span class="scard__ico"><svg viewBox="0 0 24 24" aria-hidden="true">{SVC_ICONS[sid]}</svg></span>'
            f'<h3>{label}</h3><p>{text or generic}</p><span class="scard__go">View service <span class="arr">→</span></span></a>'
        )
    return "".join(out)


def proof_strip():
    return """
<section class="band band--text" aria-label="Why Omega">
  <div class="wrap band__in" data-stagger>
    <div><b>Area supervisors</b><span>Each with a portfolio of buildings, visiting every site</span></div>
    <div><b>Audit reports</b><span>Formal audits with photos and scores</span></div>
    <div><b>WHMIS trained</b><span>Plus on-site training on equipment and chemicals</span></div>
    <div><b>24/7/365</b><span>Field teams around the clock</span></div>
  </div>
</section>"""


def phero(img, alt, crumbs, h1, lead, aside_title, aside_items, video=None):
    bg = (f'<img class="phero__bg" src="{img}" alt="" fetchpriority="high">' if not video else
          f'<video class="phero__bg" autoplay muted loop playsinline preload="metadata" poster="{img}" aria-hidden="true"><source src="{video}" type="video/mp4"></video>')
    crumb = '<a href="index.html">Home</a>' + "".join(
        f'<i></i><a href="{h}">{l}</a>' if h else f'<i></i><span>{l}</span>' for h, l in crumbs)
    aside = "".join(f'<li><a href="{h}">{l}</a><b>{b}</b></li>' for h, l, b in aside_items)
    return f"""<section class="phero">
  {bg}
  <div class="phero__shade"></div>
  <div class="phero__in wrap">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb">{crumb}</nav>
      <h1>{h1}</h1>
      <p class="phero__lead">{lead}</p>
      <div class="phero__btns">
        <a href="contact.html" class="btn btn--accent">Request a Quote <span class="arr">→</span></a>
        <a href="tel:{TEL}" class="btn btn--ghost">Call {PHONE}</a>
      </div>
    </div>
    <aside class="phero__aside" aria-label="{aside_title}">
      <p>{aside_title}</p>
      <ul>{aside}</ul>
    </aside>
  </div>
</section>"""


def split(kicker, h, statement, paras):
    ps = "".join(f"<p>{p}</p>" for p in paras)
    return f"""
<section class="split">
  <div class="wrap split__in">
    <div data-up><p class="eyebrow">{kicker}</p><h2>{h}</h2></div>
    <div class="split__body" data-up><p class="statement">{statement}</p>{ps}</div>
  </div>
</section>"""


ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>'


def rcard(x):
    """Premium industry card: parallax photo, glass tag, reveal blurb, arrow button, brand bar."""
    return (
        f'<a class="rcard" href="{x["file"]}">'
        f'<span class="rcard__media"><img src="{x["img"]}" alt="" loading="lazy" data-par></span>'
        f'<span class="rcard__tag">{x["kicker"]}</span>'
        f'<span class="rcard__go">{ARROW}</span>'
        f'<span class="rcard__body"><b>{x["label"]}</b><span class="rcard__more"><span>{x["blurb"]}</span></span></span>'
        f'<i class="rcard__bar" aria-hidden="true"></i></a>'
    )


def industry_page(p):
    others = [x for x in INDUSTRY_PAGES if x["id"] != p["id"]]
    body = phero(
        p["img"], p["alt"], [("industries.html", "Industries Served"), (None, p["label"])],
        p["h1"], p["lead"], "Services for this industry",
        [(f"services.html#{sid}", SERVICE_INFO[sid][0], f"{n:02d}") for n, sid in enumerate(p["services"], 1)],
    )
    body += split(p["kicker"], p["intro_h"], p["intro_statement"], p["intro"])
    body += f"""
<section class="scards-sec">
  <div class="wrap">
    <div class="sec-head sec-head--split"><p class="eyebrow">Services</p><h2>Services we provide for {p["label"].lower() if p["id"] not in ("commercial",) else "commercial &amp; office buildings"}</h2></div>
    <div class="scards" data-stagger>{svc_cards(p["services"])}</div>
  </div>
</section>"""
    body += proof_strip()
    body += f"""
<section class="faq-sec">
  <div class="wrap faq-sec__in">
    <div class="faq-sec__lead" data-up>
      <p class="eyebrow">FAQ</p>
      <h2>{p["label"]}: common questions</h2>
      <p>More questions? Email <a class="link" href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div class="faq" data-up>{faq_html(p["faq"])}</div>
  </div>
</section>
<section class="related">
  <div class="wrap">
    <div class="related__head" data-up><p class="eyebrow">Other industries we serve</p><a class="link" href="industries.html">All industries <span class="arr">→</span></a></div>
    <div class="related__grid" data-stagger>{"".join(rcard(x) for x in others)}</div>
  </div>
</section>"""
    return {"title": p["title"], "description": p["description"], "nav": "industries", "body": "inner"}, body


def area_page(p):
    ind = {x["id"]: x for x in INDUSTRY_PAGES}
    near = {x["id"]: x for x in AREA_PAGES}
    body = phero(
        p["img"], p["alt"], [("service-areas.html", "Service Areas"), (None, p["label"])],
        p["h1"], p["lead"], f"Omega in {p['city']}",
        [("service-areas.html", "Region", p["region"].split(" · ")[0]),
         ("contact.html", "From head office", p["distance"].replace(" from head office", "")),
         ("services.html", "Services available", "6"),
         ("industries.html", "Industries served", str(len(p["industries"])))],
    )
    body += split(p["region"], p["intro_h"], p["intro_statement"], p["intro"])
    body += f"""
<section class="scards-sec">
  <div class="wrap">
    <div class="sec-head sec-head--split"><p class="eyebrow">Services in {p["city"]}</p><h2>Commercial cleaning and janitorial services available in {p["city"]}</h2></div>
    <div class="scards" data-stagger>{svc_cards({k: None for k in SERVICE_INFO})}</div>
  </div>
</section>"""
    body += proof_strip()
    body += f"""
<section class="related">
  <div class="wrap">
    <div class="related__head" data-up><p class="eyebrow">Industries we serve in {p["city"]}</p><a class="link" href="industries.html">All industries <span class="arr">→</span></a></div>
    <div class="related__grid" data-stagger>{"".join(rcard(ind[i]) for i in p["industries"])}</div>
  </div>
</section>
<section class="nearby">
  <div class="wrap">
    <p class="eyebrow">Nearby service areas</p>
    <ul class="areas__list" data-stagger>{"".join(f'<li><a href="{near[n]["file"]}"><span class="areas__n">{near[n]["region"].split(" · ")[0]}</span><b>{near[n]["label"]}</b><em>{near[n]["distance"]}</em><span class="arr">→</span></a></li>' for n in p["nearby"])}</ul>
  </div>
</section>"""
    return {"title": p["title"], "description": p["description"], "nav": "areas", "body": "inner"}, body


def main():
    built = []
    for p in INDUSTRY_PAGES:
        meta, body = industry_page(p)
        (ROOT / p["file"]).write_text(page(meta, body), encoding="utf-8", newline="\n")
        built.append(p["file"])
    for p in AREA_PAGES:
        meta, body = area_page(p)
        (ROOT / p["file"]).write_text(page(meta, body), encoding="utf-8", newline="\n")
        built.append(p["file"])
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
