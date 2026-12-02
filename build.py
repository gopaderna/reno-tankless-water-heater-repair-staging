#!/usr/bin/env python3
"""Static site generator for Reno Tankless Water Heater Repair.

  python3 build.py            -> staging build (noindex, robots blocked) into ./docs
  python3 build.py --prod     -> production build (indexable) into ./docs

Edit URLs below, and copy/services/cities in content.py.
"""
import json, os, shutil, sys, html
from datetime import date
from content import *

STAGING_URL = "https://gopaderna.github.io/reno-tankless-water-heater-repair-staging"
PROD_URL = "https://www.renotanklesswaterheaterrepair.com"

PROD = "--prod" in sys.argv
STAGING = not PROD
SITE_URL = PROD_URL if PROD else STAGING_URL
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
TODAY = date.today().isoformat()

PAGES = []  # (path, priority) for sitemap


def esc(s):
    return html.escape(s, quote=True)


def px(key, w=1200):
    pid = IMG[key][0]
    return f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w={w}"


def img(key, cls="", eager=False, sizes="(max-width: 800px) 100vw, 50vw"):
    alt = IMG[key][1]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img class="{cls}" src="{px(key, 1200)}" srcset="{px(key, 600)} 600w, {px(key, 1200)} 1200w, {px(key, 1800)} 1800w" '
            f'sizes="{sizes}" width="1200" height="800" alt="{esc(alt)}" {load}>')


def tel_link(cls="", label=None):
    return f'<a class="{cls}" href="tel:{PHONE_TEL}">{label or "Call " + PHONE}</a>'


# ---------------------------------------------------------------- layout

def nav(r):
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    loc = "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">{c["name"]}</a></li>' for c in CITIES)
    return f"""
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="{r}" aria-label="{BRAND} home"><span class="logo-mark">RTW</span><span class="logo-text">Reno <b>Tankless Repair</b></span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="main-nav">Menu</button>
    <nav id="main-nav" class="main-nav" aria-label="Main">
      <ul>
        <li><a href="{r}">Home</a></li>
        <li class="has-sub"><a href="{r}services/">Services</a><ul class="sub">{svc}</ul></li>
        <li class="has-sub"><a href="{r}service-areas/">Service Areas</a><ul class="sub">{loc}</ul></li>
        <li><a href="{r}about/">About</a></li>
        <li><a href="{r}contact/">Contact</a></li>
      </ul>
    </nav>
    {tel_link("btn btn-call header-call", PHONE)}
  </div>
</header>"""


def footer(r):
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{s["name"]} in {CITY}</a></li>' for s in SERVICES)
    loc = "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">Tankless Repair {c["name"]}</a></li>' for c in CITIES)
    return f"""
<section class="cta-band">
  <div class="wrap cta-inner">
    <div><h2>No hot water? We can help.</h2><p>Tankless water heater repair in {CITY}, {STATE} and nearby cities. Call for an honest quote.</p></div>
    {tel_link("btn btn-call btn-lg")}
  </div>
</section>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">{BRAND}</p>
      <p>Tankless water heater repair, installation and maintenance serving {CITY}, {STATE} and the Truckee Meadows.</p>
      <p><strong>Phone:</strong> {tel_link("", PHONE)}<br><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br><strong>Hours:</strong> {HOURS}<br><strong>Service area:</strong> {CITY}, {STATE} {CITY_ZIPS}</p>
    </div>
    <div><p class="footer-h">Services</p><ul>{svc}</ul></div>
    <div><p class="footer-h">Service Areas</p><ul><li><a href="{r}">Tankless Repair {CITY}</a></li>{loc}</ul></div>
    <div><p class="footer-h">Company</p><ul><li><a href="{r}about/">About Us</a></li><li><a href="{r}contact/">Contact Us</a></li><li><a href="{r}services/">All Services</a></li><li><a href="{r}service-areas/">All Service Areas</a></li></ul></div>
  </div>
  <div class="wrap footer-bottom"><p>&copy; {date.today().year} {BRAND}. All rights reserved. Photos courtesy of <a href="https://www.pexels.com" rel="nofollow noopener" target="_blank">Pexels</a>.</p></div>
</footer>
<a class="mobile-call" href="tel:{PHONE_TEL}" aria-label="Call {PHONE}">&#9742; Call Now: {PHONE}</a>
<script src="{r}assets/js/main.js" defer></script>"""


def business_schema():
    return {
        "@context": "https://schema.org",
        "@type": BIZ_TYPE,
        "@id": f"{SITE_URL}/#business",
        "name": BRAND,
        "url": f"{SITE_URL}/",
        "telephone": PHONE,
        "email": EMAIL,
        "image": px("hero", 1200),
        "priceRange": "$$",
        "address": {"@type": "PostalAddress", "addressLocality": CITY, "addressRegion": STATE, "postalCode": ZIP, "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "openingHours": HOURS_SCHEMA,
        "areaServed": [{"@type": "City", "name": f"{CITY}, {STATE}"}] + [{"@type": "City", "name": f'{c["name"]}, {STATE}'} for c in CITIES],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Tankless water heater services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"]}} for s in SERVICES]},
    }


def breadcrumb_schema(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE_URL}/{p}"} for i, (n, p) in enumerate(crumbs)]}


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def breadcrumbs_html(r, crumbs):
    items = []
    for i, (n, p) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            items.append(f'<li><a href="{r}{p}">{esc(n)}</a></li>')
    return f'<nav class="breadcrumbs wrap" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


def faq_html(faqs, heading):
    items = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f'<section class="section"><div class="wrap narrow"><h2>{heading}</h2><div class="faq">{items}</div></div></section>'


def page(path, title, meta, body, schemas, og_img="hero", priority="0.8"):
    """path: '' for home, 'services/' etc. Always ends with / or is ''."""
    depth = path.count("/")
    r = "../" * depth
    canonical = f"{SITE_URL}/{path}"
    robots = "noindex, nofollow" if (STAGING or path == "thank-you/") else "index, follow, max-image-preview:large"
    banner = '<div class="staging-bar">STAGING SITE: not indexed by search engines</div>' if STAGING else ""
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    doc = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta name="geo.region" content="US-NV">
<meta name="geo.placename" content="{CITY}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{px(og_img, 1200)}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0c2430">
<link rel="preconnect" href="https://images.pexels.com">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&family=Archivo+Narrow:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/style.css">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{ld}
</head>
<body>
{banner}
<a class="skip" href="#main">Skip to content</a>
{nav(r)}
<main id="main">
{body(r)}
</main>
{footer(r)}
</body>
</html>"""
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(doc)
    PAGES.append((path, priority))


def service_cards(r, exclude=None):
    out = []
    for s in SERVICES:
        if s["slug"] == exclude:
            continue
        out.append(f'<a class="card" href="{r}services/{s["slug"]}/"><h3>{s["name"]}</h3><p>{esc(s["short"])}</p><span class="more">Learn more &rarr;</span></a>')
    return f'<div class="cards">{"".join(out)}</div>'


def city_links(r, exclude=None, home=True):
    items = [f'<li><a href="{r}">{CITY}</a></li>'] if home else []
    items += [f'<li><a href="{r}service-areas/{c["slug"]}/">{c["name"]}</a></li>' for c in CITIES if c["slug"] != exclude]
    return f'<ul class="pill-list">{"".join(items)}</ul>'


def quote_form(r, service=None, city=None, compact=False, title="Get a Free Quote"):
    def opts(items, sel, first):
        out = f"<option value=\"\">{first}</option>"
        for i in items:
            out += f'<option{" selected" if i == sel else ""}>{i}</option>'
        return out
    svc = opts([s["name"] for s in SERVICES] + ["Other / not sure"], service, "Choose a service")
    cty = opts([CITY] + [c["name"] for c in CITIES] + ["Other"], city, "Choose your city")
    msg = "" if compact else '<label>What\'s going on? <span class="opt">(optional)</span><textarea name="message" rows="3" placeholder="Error code, noises, when it started..."></textarea></label>'
    return f"""<form class="quote-form{' compact' if compact else ''}" action="https://formsubmit.co/{FORM_EMAIL}" method="POST">
  <p class="form-title">{title}</p>
  <p class="form-sub">Fast response. No obligation.</p>
  <div class="row2"><label>Name<input name="name" autocomplete="name" required></label>
  <label>Phone<input name="phone" type="tel" autocomplete="tel" inputmode="tel" required></label></div>
  <label>Water heater brand (if known)<input name="unit" placeholder="e.g. Rinnai, Navien, Noritz"></label>
  <div class="row2"><label>Service<select name="service" required>{svc}</select></label>
  <label>City<select name="city" required>{cty}</select></label></div>
  {msg}
  <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <input type="hidden" name="_subject" value="New quote request - {BRAND}">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="_next" value="{SITE_URL}/thank-you/">
  <button class="btn btn-call btn-lg btn-block" type="submit">Get My Free Quote</button>
  <p class="form-note">Prefer to talk? Call <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
</form>"""


TRUST = f"""<ul class="trust">
<li><b>All major brands</b><span>Rinnai, Navien, Noritz &amp; more</span></li>
<li><b>Fast scheduling</b><span>Call for today's availability</span></li>
<li><b>Upfront quotes</b><span>Approve before we start</span></li>
<li><b>{HOURS.split(' ')[0]}</b><span>{HOURS.split(' ', 1)[1]}</span></li>
</ul>"""

HOW = """<section class="section alt"><div class="wrap">
<h2 class="center">How our tankless service works</h2>
<ol class="steps">
<li><b>Call or request a quote</b><span>Tell us your water heater brand and what it's doing. We'll give you a price range and the earliest time we can come out.</span></li>
<li><b>We come to your home</b><span>Your technician arrives with the tools, descaling equipment and common tankless parts.</span></li>
<li><b>Diagnose and approve</b><span>We find the real cause, explain it in plain English and quote the fix. No work starts until you say yes.</span></li>
<li><b>Hot water restored</b><span>Most repairs and maintenance visits are finished the same visit, tested and ready to use.</span></li>
</ol></div></section>"""


# ---------------------------------------------------------------- pages

def build_home():
    faqs = [
        ("Why is my tankless water heater not producing hot water?", "Common causes include mineral scale, a clogged inlet filter, ignition or gas supply problems, venting faults and freeze damage. The error code on the controller usually points us in the right direction."),
        ("What areas do you serve?", f"We serve {CITY} ({CITY_ZIPS}) plus " + ", ".join(c["name"] for c in CITIES[:-1]) + f" and {CITIES[-1]['name']}."),
        ("How often should a tankless water heater be serviced?", "Most manufacturers recommend flushing and servicing at least once a year, and more often with harder water."),
        ("Which brands do you work on?", "We service most major brands, including Rinnai, Navien, Noritz, Rheem, Takagi, Bosch and A.O. Smith."),
        ("Should I repair or replace my tankless water heater?", "Well-maintained tankless heaters often last 15–20 years. If the heat exchanger is badly damaged or the unit is very old, replacement may make more sense. We'll give you an honest recommendation."),
    ]

    def body(r):
        return f"""
<section class="hero">
  {img("hero", "hero-img", eager=True, sizes="100vw")}
  <div class="hero-overlay"></div>
  <div class="wrap hero-content hero-grid">
    <div>
      <p class="eyebrow">Tankless specialists &bull; {CITY}, {STATE}</p>
      <h1>Tankless Water Heater Repair in Reno, NV</h1>
      <p class="lead">No hot water, error codes or cold-water sandwiches? We repair, install and maintain tankless water heaters across Reno and Sparks.</p>
      <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-ghost btn-lg" href="#quote">Get a Free Quote</a></div>
    </div>
    <div id="quote" class="hero-form">{quote_form(r, compact=True, title="Get a Free Quote Today")}</div>
  </div>
</section>
<div class="wrap">{TRUST}</div>

<section class="section"><div class="wrap split">
  <div>
    <h2>Reno's tankless water heater specialists</h2>
    <p>Tankless water heaters are efficient and reliable, but they're different from the old tank in your garage. They need correct sizing, a properly sized gas line, good venting and regular descaling, and Reno's altitude and freezing winters add their own challenges. That's all we do.</p>
    <p>We handle <a href="{r}services/tankless-water-heater-repair/">tankless repair</a>, <a href="{r}services/tankless-water-heater-installation/">new installations</a>, <a href="{r}services/tankless-descaling-flushing/">descaling and flushing</a>, <a href="{r}services/tankless-error-code-troubleshooting/">error code troubleshooting</a> and <a href="{r}services/freeze-protection-winterization/">freeze damage</a> for homes throughout Reno, from Old Southwest and Midtown to Northwest Reno, Caughlin Ranch and South Meadows.</p>
    <p>{tel_link("btn btn-call")}</p>
  </div>
  <div>{img("fitting", "rounded")}</div>
</div></section>

<section class="section alt"><div class="wrap">
  <h2 class="center">Tankless water heater services in Reno</h2>
  <p class="center sub-lead">Gas and electric units. Rinnai, Navien, Noritz, Rheem, Takagi and more.</p>
  {service_cards(r)}
  <p class="center"><a class="btn btn-outline" href="{r}services/">View all services</a></p>
</div></section>

<section class="section"><div class="wrap split reverse">
  <div>{img("shower", "rounded")}</div>
  <div>
    <h2>Why tankless heaters need a specialist in Reno</h2>
    <ul class="checks">
      <li><b>Altitude.</b> At about 4,500 feet, many gas tankless units need high-altitude settings to burn cleanly and reach full output.</li>
      <li><b>Freezing winters.</b> Garage and exterior-wall units are exposed to hard freezes that can crack the heat exchanger.</li>
      <li><b>Mineral scale.</b> Minerals in the water slowly coat the heat exchanger and cause error codes without regular flushing.</li>
      <li><b>Gas supply.</b> Undersized gas lines are one of the most common causes of ignition codes and temperature swings.</li>
      <li><b>Honest advice.</b> We tell you when a repair makes sense and when it doesn't.</li>
    </ul>
  </div>
</div></section>

{HOW}

<section class="section"><div class="wrap">
  <h2 class="center">Serving Reno and nearby communities</h2>
  <p class="center sub-lead">Based in Reno ({CITY_ZIPS}), we also serve the surrounding Truckee Meadows and Carson City.</p>
  {city_links(r, home=False)}
  <p class="center"><a class="btn btn-outline" href="{r}service-areas/">See all service areas</a></p>
</div></section>

{faq_html(faqs, "Tankless water heater FAQs")}
"""
    page("", f"Tankless Water Heater Repair Reno NV | Call {PHONE}",
         f"Tankless water heater repair, installation, descaling and maintenance in Reno, NV. Rinnai, Navien, Noritz and more. Call {PHONE} for a free quote.",
         body, [business_schema(), faq_schema(faqs),
                {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": f"{SITE_URL}/"}], priority="1.0")


def build_services_hub():
    crumbs = [("Home", ""), ("Services", "services/")]

    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Tankless Water Heater Services in Reno, NV</h1>
  <p class="lead">Repair, installation, descaling and maintenance for gas and electric tankless water heaters in Reno and nearby cities.</p>
  {tel_link("btn btn-call btn-lg")}
</div></section>
<section class="section"><div class="wrap">{service_cards(r)}</div></section>
<section class="section alt"><div class="wrap narrow">
  <h2>Have a different water heater problem?</h2>
  <p>We also help with recirculation pumps, pressure relief valves, expansion tanks and hot water problems at specific fixtures. Call {tel_link("", PHONE)} and describe what's happening, and we'll tell you how we can help.</p>
</div></section>
{HOW}"""
    page("services/", "Tankless Water Heater Services Reno NV | Repair & Install",
         f"Tankless water heater repair, installation, descaling, error code troubleshooting and maintenance in Reno, NV. Call {PHONE}.",
         body, [business_schema(), breadcrumb_schema(crumbs)], priority="0.9")


def build_service(s):
    crumbs = [("Home", ""), ("Services", "services/"), (s["name"], f'services/{s["slug"]}/')]
    schema = {
        "@context": "https://schema.org", "@type": "Service",
        "name": f'{s["name"]} in {CITY}, {STATE}', "serviceType": s["name"],
        "provider": {"@id": f"{SITE_URL}/#business"},
        "areaServed": [{"@type": "City", "name": f"{CITY}, {STATE}"}] + [{"@type": "City", "name": f'{c["name"]}, {STATE}'} for c in CITIES],
        "description": s["meta"], "url": f'{SITE_URL}/services/{s["slug"]}/',
    }

    def body(r):
        intro = "".join(f"<p>{esc(p)}</p>" for p in s["intro"])
        signs = "".join(f"<li>{esc(x)}</li>" for x in s["signs"])
        inc = "".join(f"<li>{esc(x)}</li>" for x in s["includes"])
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero with-img"><div class="wrap split">
  <div>
    <p class="eyebrow">Tankless service &bull; {CITY}, {STATE}</p>
    <h1>{s["name"]} in Reno, NV</h1>
    <p class="lead">{esc(s["short"])} Serving Reno, Sparks and nearby.</p>
    <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-outline btn-lg" href="#quote">Request a Quote</a></div>
  </div>
  <div>{img(s["img"], "rounded", eager=True)}</div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>{s["kw"][0].upper() + s["kw"][1:]}</h2>
  {intro}
</div></section>
<section class="section alt"><div class="wrap two-col">
  <div class="box"><h2>Signs you need {s["name"].lower()}</h2><ul class="checks">{signs}</ul></div>
  <div class="box"><h2>What's included</h2><ul class="checks">{inc}</ul></div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>{s["name"]} near you</h2>
  <p>We provide {s["name"].lower()} throughout {CITY} ({CITY_ZIPS}) and these nearby communities:</p>
  {"<ul class='pill-list'>" + "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">{s["name"]} in {c["name"]}</a></li>' for c in CITIES) + "</ul>"}
</div></section>
<section class="section alt" id="quote"><div class="wrap narrow-form">{quote_form(r, service=s["name"], title=f'Get a {s["name"]} Quote')}</div></section>
{faq_html(s["faqs"], f'{s["name"]} FAQs')}
<section class="section alt"><div class="wrap">
  <h2 class="center">Other tankless services</h2>
  {service_cards(r, exclude=s["slug"])}
</div></section>"""
    page(f'services/{s["slug"]}/', s["title"], s["meta"], body,
         [schema, faq_schema(s["faqs"]), breadcrumb_schema(crumbs)], og_img=s["img"], priority="0.8")


def build_areas_hub():
    crumbs = [("Home", ""), ("Service Areas", "service-areas/")]

    def body(r):
        cards = f'<a class="card" href="{r}"><h3>{CITY}, {STATE}</h3><p>Our home base. ZIP codes {CITY_ZIPS}.</p><span class="more">View &rarr;</span></a>'
        cards += "".join(f'<a class="card" href="{r}service-areas/{c["slug"]}/"><h3>{c["name"]}, {STATE}</h3><p>{c["name"]} is {c["dir"]}. ZIP codes {c["zips"]}.</p><span class="more">View &rarr;</span></a>' for c in CITIES)
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Tankless Water Heater Service Areas Near Reno, NV</h1>
  <p class="lead">From our base in Reno we serve the surrounding Truckee Meadows communities and Carson City. Close to one of these areas? Call and ask.</p>
  {tel_link("btn btn-call btn-lg")}
</div></section>
<section class="section"><div class="wrap"><div class="cards">{cards}</div></div></section>"""
    page("service-areas/", "Tankless Water Heater Service Areas | Reno, Sparks & More",
         "Tankless water heater repair in Reno, Sparks, South Reno, Spanish Springs, Sun Valley, Verdi, Cold Springs, Lemmon Valley and Carson City, NV.",
         body, [business_schema(), breadcrumb_schema(crumbs)], priority="0.9")


def build_city(c):
    n = c["name"]
    crumbs = [("Home", ""), ("Service Areas", "service-areas/"), (f"{n}, {STATE}", f'service-areas/{c["slug"]}/')]
    faqs = [
        (f"Do you service tankless water heaters in {n}?", f"Yes. {n} is {c['dir']}, and it's part of our regular service area. We serve ZIP codes {c['zips']}."),
        (f"What tankless services do you offer in {n}?", "Repair, new installation, tank-to-tankless conversion, descaling and flushing, error code troubleshooting, gas line and venting work, freeze protection and annual maintenance."),
        (f"How soon can you get to {n}?", f"It depends on the day's schedule. Call {PHONE} and we'll give you the earliest available time."),
    ]
    schema = {
        "@context": "https://schema.org", "@type": "Service", "serviceType": "Tankless water heater repair",
        "name": f"Tankless Water Heater Repair in {n}, {STATE}", "provider": {"@id": f"{SITE_URL}/#business"},
        "areaServed": {"@type": "City", "name": f"{n}, {STATE}"}, "url": f'{SITE_URL}/service-areas/{c["slug"]}/',
    }

    def body(r):
        svc = "".join(f'<li><a href="{r}services/{s["slug"]}/"><b>{s["name"]}</b></a> &mdash; {esc(s["short"])}</li>' for s in SERVICES)
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero with-img"><div class="wrap split">
  <div>
    <p class="eyebrow">Serving {n}, {STATE} {c["zips"]}</p>
    <h1>Tankless Water Heater Repair in {n}, NV</h1>
    <p class="lead">Repair, installation and maintenance for tankless water heaters in {n}. Honest diagnosis and an upfront quote before we start.</p>
    <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-outline btn-lg" href="#quote">Request a Quote</a></div>
  </div>
  <div>{img(c["img"], "rounded", eager=True)}</div>
</div></section>
<div class="wrap">{TRUST}</div>
<section class="section"><div class="wrap narrow">
  <h2>Local tankless water heater service in {n}</h2>
  <p>{BRAND} is based in Reno, and {n} ({c["dir"]}) is part of our regular service area. We get around using {c["roads"]}, serving homes near {c["spots"]} and throughout the area.</p>
  <p>{esc(c["local"])}</p>
  <p>Every visit starts with a real diagnosis and a clear price. Most repairs are finished in one visit, and if replacement makes more sense, we'll explain why.</p>
</div></section>
<section class="section alt"><div class="wrap narrow">
  <h2>Tankless services we offer in {n}</h2>
  <ul class="svc-list">{svc}</ul>
</div></section>
<section class="section" id="quote"><div class="wrap narrow-form">{quote_form(r, city=n, title=f"Get a Free Quote in {n}")}</div></section>
{faq_html(faqs, f"{n} tankless water heater FAQs")}
<section class="section alt"><div class="wrap">
  <h2 class="center">Other nearby areas we serve</h2>
  {city_links(r, exclude=c["slug"])}
</div></section>"""
    page(f'service-areas/{c["slug"]}/', f"Tankless Water Heater Repair {n} NV" + (f" | Call {PHONE}" if len(n) < 12 else ""),
         f"Tankless water heater repair, installation and flushing in {n}, NV. Rinnai, Navien, Noritz and more. Serving {c['zips']}. Call {PHONE}.",
         body, [schema, faq_schema(faqs), breadcrumb_schema(crumbs)], og_img=c["img"], priority="0.8")


def build_about():
    crumbs = [("Home", ""), ("About Us", "about/")]

    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>About {BRAND}</h1>
  <p class="lead">Tankless water heater service for Reno homeowners, done right the first time.</p>
</div></section>
<section class="section"><div class="wrap split">
  <div>
    <h2>Why we focus on tankless</h2>
    <p>Tankless water heaters have become the go-to choice for many Reno homes, but plenty of general plumbers rarely work on them. That means misdiagnosed error codes, parts swapped by guesswork and units that never get the maintenance they need.</p>
    <p>We focus on tankless systems. We know how altitude, cold winters, gas supply and mineral scale affect these units, and we explain the problem in plain English and quote the price before any work starts.</p>
  </div>
  <div>{img("tools", "rounded")}</div>
</div></section>
<section class="section alt"><div class="wrap">
  <h2 class="center">What you can expect</h2>
  <div class="cards three">
    <div class="card static"><h3>Straight answers</h3><p>We tell you what needs fixing now, what can wait and when replacement makes more sense than repair.</p></div>
    <div class="card static"><h3>The right parts</h3><p>We use manufacturer-approved parts for your specific model whenever they're available.</p></div>
    <div class="card static"><h3>Respect for your home</h3><p>Shoe covers, a clean work area and the old parts taken away when we're done.</p></div>
  </div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>Proudly serving the Truckee Meadows</h2>
  <p>Reno is home base, and we also serve:</p>
  {city_links(r, home=False)}
  <p>See our full list of <a href="{r}services/">tankless services</a> or <a href="{r}contact/">get in touch</a> for a quote.</p>
</div></section>"""
    page("about/", f"About Us | {BRAND} | Reno, NV",
         f"Learn about {BRAND}, tankless water heater specialists serving Reno, Sparks and nearby communities. Call {PHONE}.",
         body, [business_schema(), breadcrumb_schema(crumbs)], og_img="tools", priority="0.6")


def build_contact():
    crumbs = [("Home", ""), ("Contact Us", "contact/")]
    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Contact {BRAND}</h1>
  <p class="lead">The fastest way to reach us is by phone. You can also send a request below and we'll get back to you with a quote.</p>
</div></section>
<section class="section"><div class="wrap two-col">
  <div class="box">
    <h2>Call or text</h2>
    <p class="big-phone">{tel_link("", PHONE)}</p>
    <p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><strong>Hours:</strong> {HOURS}</p>
    <p><strong>Service area:</strong> {CITY}, {STATE} {CITY_ZIPS} and nearby, including {", ".join(c["name"] for c in CITIES)}.</p>
    <p>If you can, have your water heater's brand and model handy (it's on the label on the unit) plus any error code it's showing.</p>
    {img("bath3", "rounded")}
  </div>
  <div class="box">
    {quote_form(r, title="Request a Quote")}
  </div>
</div></section>"""
    page("contact/", f"Contact Us | {BRAND} | {PHONE}",
         f"Contact {BRAND} for a quote on tankless water heater repair in Reno, NV and nearby cities. Call {PHONE} or send a request online.",
         body, [business_schema(), breadcrumb_schema(crumbs)], og_img="bath3", priority="0.7")


def build_thanks():
    def body(r):
        return f"""
<section class="section"><div class="wrap narrow center">
  <h1>Thanks! We got your request.</h1>
  <p class="lead">We'll call you back shortly with a quote. Need help right now? Call us.</p>
  <p>{tel_link("btn btn-call btn-lg")}</p>
  <p><a href="{r}">Back to the homepage</a></p>
</div></section>"""
    page("thank-you/", f"Thank You | {BRAND}", "Thanks for your quote request.", body, [], priority="0.1")
    PAGES.pop()  # keep out of sitemap


def build_404():
    robots = '<meta name="robots" content="noindex">'
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page Not Found | {BRAND}</title>{robots}<link rel="stylesheet" href="{SITE_URL}/assets/css/style.css"></head>
<body><main class="section"><div class="wrap narrow center"><h1>Page not found</h1><p>Sorry, that page doesn't exist. Need tankless water heater help in Reno?</p>
<p><a class="btn btn-call btn-lg" href="tel:{PHONE_TEL}">Call {PHONE}</a></p><p><a href="{SITE_URL}/">Go to the homepage</a> &middot; <a href="{SITE_URL}/services/">Services</a> &middot; <a href="{SITE_URL}/contact/">Contact</a></p></div></main></body></html>"""
    with open(os.path.join(OUT, "404.html"), "w") as f:
        f.write(doc)


def build_meta_files():
    urls = "".join(f"<url><loc>{SITE_URL}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        if STAGING:
            f.write("# STAGING - block all crawlers\nUser-agent: *\nDisallow: /\n")
        else:
            f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"), os.path.join(OUT, "assets"))
    build_home()
    build_services_hub()
    for s in SERVICES:
        build_service(s)
    build_areas_hub()
    for c in CITIES:
        build_city(c)
    build_about()
    build_contact()
    build_thanks()
    build_404()
    build_meta_files()
    print(f"Built {len(PAGES)} pages -> {OUT} ({'STAGING' if STAGING else 'PRODUCTION'}, {SITE_URL})")


if __name__ == "__main__":
    main()
