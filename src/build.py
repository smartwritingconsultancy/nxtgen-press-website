#!/usr/bin/env python3
"""Builds the static site into ../dist. Run: python3 build.py
Every page shares one header, footer and head; edit content in PAGES below.
Placeholders (prices, ISBNs, phone, email, testimonials) are marked with ph() and must be
replaced with real details before launch."""
import json, pathlib, html, re

OUT = pathlib.Path(__file__).resolve().parent.parent / "dist"
SITE_URL = "https://nxtgenpress.com"  # primary domain in Netlify; www redirects here (see dist/_redirects)
PRESS = "NxtGen Skills and Research Press"
AI = "GenAI Smart Solutions"
PARENT = "Smart Tech Solutions"  # registered business; both brands are units of it


def ph(text):
    """A visible placeholder that must be replaced before launch."""
    return f'<em class="ph">{text}</em>'


PHONE = '<a href="tel:+917083549388">+91 70835 49388</a>'
EMAIL = '<a href="mailto:info@nxtgenpress.com">info@nxtgenpress.com</a>'
EMAIL_SUBMIT = '<a href="mailto:submissions@nxtgenpress.com">submissions@nxtgenpress.com</a>'  # manuscripts
ADDRESS = "49-48-12/A, NGGOs Colony, near IOCL Petrol Bunk,<br>Akkayyapalem, Visakhapatnam,<br>Andhra Pradesh - 530016"

LOGO_PRESS = '''<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="9" fill="#7a1f3d"/><path d="M8 12c4-1.6 8-1.2 12 1.2V30c-4-2.4-8-2.8-12-1.2z" fill="#fff"/><path d="M32 12c-4-1.6-8-1.2-12 1.2V30c4-2.4 8-2.8 12-1.2z" fill="#f5d27a"/></svg>'''
LOGO_AI = '''<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="9" fill="#2433b8"/><path d="M8 26c4-1.6 8-1.2 12 1.2 4-2.4 8-2.8 12-1.2" stroke="#fff" stroke-width="2.4" fill="none"/><g fill="#3fd8e6"><circle cx="20" cy="11" r="3"/><circle cx="11" cy="17" r="2.4"/><circle cx="29" cy="17" r="2.4"/></g><path d="M20 11 11 17M20 11l9 6M11 17l9 6 9-6M20 11v12" stroke="#fff" stroke-width="1.4" opacity=".8"/></svg>'''

WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.9 1 3.9.8a3.3 3.3 0 0 0 2.2-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.5z"/></svg>'

NAV = [
    ("index.html", "Home"), ("about.html", "About"), ("books.html", "Books"),
    ("publish.html", "Publish with us"), ("services.html", "Services"),
    ("research.html", "Research support"), ("blog.html", "Blog"), ("contact.html", "Contact"),
]

ORG_SCHEMA = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "Organization", "@id": SITE_URL + "/#press", "name": PRESS,
         "url": SITE_URL + "/", "logo": SITE_URL + "/img/logo-press.svg",
         "description": "Academic and professional book publisher in India for authors, researchers, faculty and institutions.",
         "areaServed": "IN",
         "address": {"@type": "PostalAddress", "streetAddress": "49-48-12/A, NGGOs Colony, near IOCL Petrol Bunk, Akkayyapalem", "addressLocality": "Visakhapatnam", "addressRegion": "Andhra Pradesh", "postalCode": "530016", "addressCountry": "IN"},
         "email": "info@nxtgenpress.com", "telephone": "+91-7083549388",
         "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": "+91-7083549388", "email": "info@nxtgenpress.com", "areaServed": "IN", "availableLanguage": ["English"]},
         "parentOrganization": {"@type": "Organization", "name": PARENT}},
        {"@type": "Organization", "@id": SITE_URL + "/#genai", "name": AI,
         "url": SITE_URL + "/genai.html", "logo": SITE_URL + "/img/logo-genai.svg",
         "description": "AI tools, workshops and training for students, faculty and institutions.",
         "parentOrganization": {"@type": "Organization", "name": PARENT}},
    ],
}


def head(title, desc, path, ai=False, extra_schema=None):
    url = SITE_URL + "/" + ("" if path == "index.html" else path)
    brand = AI if ai else PRESS
    full = f"{title} | {brand}" if path != "index.html" else f"{PRESS} | Academic book publishing in India"
    schema = [ORG_SCHEMA] + ([extra_schema] if extra_schema else [])
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full)}</title>
<meta name="claude:search" content="A multi-page website for an Indian academic book publisher and its AI training arm. Visitors browse the book catalogue, read the publishing process and packages, and send a manuscript or enquiry. Oxblood and white pages for the press, deep blue pages for the AI brand, with illustrated book and network pictures.">
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{html.escape(brand)}">
<meta property="og:title" content="{html.escape(full)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{'#141c6e' if ai else '#5a1229'}">
<link rel="icon" href="img/{'logo-genai' if ai else 'logo-press'}.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Literata:opsz,wght@7..72,600&family=Space+Grotesk:wght@500;700&display=swap">
<link rel="stylesheet" href="css/style.css">
{ld}
</head>
<body{' class="ai"' if ai else ''}>
<a class="skip" href="#main">Skip to content</a>
'''


def header(path, ai=False):
    links = "".join(
        f'<a href="{p}"{" aria-current=page" if p == path else ""}>{n}</a>' for p, n in NAV
    )
    ai_cur = ' aria-current="page"' if path == "genai.html" else ""
    logo = (f'<a class="logo" href="genai.html">{LOGO_AI}<span>{AI}<small>A unit of {PARENT}</small></span></a>'
            if ai else
            f'<a class="logo" href="index.html">{LOGO_PRESS}<span>NxtGen Press<small>Skills and Research</small></span></a>')
    return f'''<header class="top"><div class="wrap">
{logo}
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" class="nav" aria-label="Main">{links}<a class="ai-link" href="genai.html"{ai_cur}>GenAI Smart Solutions</a></nav>
</div></header>
<main id="main">
'''


def footer():
    return f'''</main>
<footer class="band"><div class="wrap">
<div class="cols">
<div>
<a class="logo" href="index.html" style="color:#fff">{LOGO_PRESS}<span>{PRESS}</span></a>
<p style="margin-top:12px">Academic and professional publishing for authors, researchers and institutions in India.</p>
</div>
<div>
<h2>Publishing</h2>
<ul><li><a href="books.html">Book catalogue</a></li><li><a href="publish.html">Publish with us</a></li><li><a href="publish.html#submit">Submit a manuscript</a></li><li><a href="services.html">Editing, ISBN and KDP</a></li><li><a href="research.html">Research support</a></li></ul>
</div>
<div>
<a class="logo" href="genai.html" style="color:#fff">{LOGO_AI}<span>{AI}</span></a>
<ul style="margin-top:12px"><li><a href="genai.html#tools">AI tools</a></li><li><a href="genai.html#workshops">Workshops</a></li><li><a href="genai.html#training">Training programmes</a></li></ul>
</div>
<div>
<h2>Newsletter</h2>
<p>New books, calls for chapters and workshop dates, about once a month.</p>
<form name="newsletter" method="POST" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you. Please check your inbox to confirm.">
<input type="hidden" name="form-name" value="newsletter">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<div class="news"><label class="hp" for="nl-email">Email</label><input id="nl-email" name="email" type="email" required placeholder="Your email" autocomplete="email" aria-label="Your email"><button class="btn" type="submit">Subscribe</button></div>
<p class="msg" role="status" tabindex="-1"></p>
</form>
</div>
</div>
<div class="base"><span>&copy; <span id="year">2026</span> {PRESS}. A unit of {PARENT}.</span><span><a href="contact.html">Contact</a> &middot; <a href="privacy.html">Privacy</a> &middot; <a href="terms.html">Terms</a> &middot; <a href="refunds.html">Refunds</a> &middot; <a href="delivery.html">Delivery</a></span></div>
</div></footer>
<a class="wa-float" href="contact.html#whatsapp" data-wa="Hello NxtGen Press, I have an enquiry." aria-label="Message us on WhatsApp">{WA_ICON}</a>
<script src="js/main.js" defer></script>
</body>
</html>
'''


def page_title(title, lede, crumbs="", extra=""):
    return f'''<section class="band ptitle"><div class="wrap">
<p class="crumbs"><a href="index.html">Home</a> / {crumbs or title}</p>
<h1>{title}</h1>
<p class="lede">{lede}</p>{extra}
</div></section>
'''


def icon(path_d):
    return f'<div class="icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path_d}</svg></div>'


I_BOOK = '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M8 7h7"/>'
I_PEN = '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>'
I_GRID = '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/>'
I_BAR = '<path d="M4 4v16M8 6v14M12 4v16M16 8v12M20 5v15"/>'
I_PRINT = '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M6 14h12v7H6z"/>'
I_TAB = '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M10 18h4"/>'
I_SEARCH = '<circle cx="11" cy="11" r="7"/><path d="m21 21-5-5"/>'
I_CHART = '<path d="M3 3v18h18"/><path d="m7 14 4-4 4 4 5-6"/>'
I_SHIELD = '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>'
I_CHIP = '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>'
I_USERS = '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0"/><path d="M16 4a4 4 0 0 1 0 8M22 21a7 7 0 0 0-5-6.7"/>'
I_CAP = '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>'

HERO_PRESS = '''<svg viewBox="0 0 600 440" role="img" aria-labelledby="hp-t"><title id="hp-t">A shelf of books labelled Research, Editing, ISBN, Print and Kindle, with an open book on a desk in front</title>
<defs>
<linearGradient id="hs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8e2a4b"/><stop offset="1" stop-color="#4a0f22"/></linearGradient>
<linearGradient id="hw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe3b0" stop-opacity=".55"/><stop offset="1" stop-color="#fbe3b0" stop-opacity="0"/></linearGradient>
<linearGradient id="hd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b3a24"/><stop offset="1" stop-color="#4a2516"/></linearGradient>
</defs>
<rect width="600" height="440" fill="url(#hs)"/>
<path d="M60 0h150L120 300H-40z" fill="url(#hw)"/>
<rect x="40" y="212" width="520" height="14" rx="3" fill="#3b0b1b"/>
<rect x="40" y="212" width="520" height="4" fill="#a8546f"/>
<g font-family="Inter,Arial,sans-serif" font-weight="700" font-size="15" fill="#fff">
<rect x="78" y="70" width="58" height="142" rx="4" fill="#f2b632"/><rect x="122" y="70" width="14" height="142" fill="#c48a12"/><rect x="78" y="70" width="5" height="142" fill="#ffe29a"/>
<text transform="translate(113 196) rotate(-90)" fill="#4a2a00">Research</text>
<rect x="140" y="92" width="50" height="120" rx="4" fill="#f6efe6"/><rect x="178" y="92" width="12" height="120" fill="#d9cbbb"/><rect x="140" y="92" width="4" height="120" fill="#fff"/>
<text transform="translate(171 196) rotate(-90)" fill="#5a1229">Editing</text>
<rect x="194" y="58" width="46" height="154" rx="4" fill="#1d6f78"/><rect x="229" y="58" width="11" height="154" fill="#124c53"/><rect x="194" y="58" width="4" height="154" fill="#4fb3bd"/>
<text transform="translate(223 170) rotate(-90)">ISBN</text>
<g transform="rotate(14 300 212)"><rect x="252" y="84" width="52" height="128" rx="4" fill="#26232b"/><rect x="292" y="84" width="12" height="128" fill="#121015"/><rect x="252" y="84" width="4" height="128" fill="#5b5763"/>
<text transform="translate(284 180) rotate(-90)">Print</text></g>
<rect x="356" y="104" width="44" height="108" rx="4" fill="#e7a6b9"/><rect x="389" y="104" width="11" height="108" fill="#c27c92"/><rect x="356" y="104" width="4" height="108" fill="#fbd6e1"/>
<text transform="translate(384 192) rotate(-90)" fill="#4a0f22">Kindle</text>
<rect x="404" y="80" width="40" height="132" rx="4" fill="#f2b632"/><rect x="434" y="80" width="10" height="132" fill="#c48a12"/>
<rect x="448" y="96" width="36" height="116" rx="4" fill="#f6efe6"/><rect x="474" y="96" width="10" height="116" fill="#d9cbbb"/>
</g>
<path d="M0 330h600v110H0z" fill="url(#hd)"/>
<path d="M0 330h600v5H0z" fill="#8a5436"/>
<ellipse cx="300" cy="402" rx="190" ry="18" fill="#2c140b" opacity=".6"/>
<path d="M118 390c60-30 120-34 182-10V270c-62-24-122-20-182 10z" fill="#f6efe6"/>
<path d="M482 390c-60-30-120-34-182-10V270c62-24 122-20 182 10z" fill="#fffaf2"/>
<path d="M300 270v110" stroke="#cdbba5" stroke-width="3"/>
<path d="M118 390c60-30 120-34 182-10 62-24 122-20 182 10v8c-60-28-120-32-182-8-62-24-122-20-182 8z" fill="#d9cbbb"/>
<g stroke="#b9a68f" stroke-width="3" stroke-linecap="round" fill="none"><path d="M146 300c40-14 80-16 130-4M146 318c40-14 80-16 130-4M146 336c40-14 80-16 100-8"/><path d="M324 296c50-12 90-10 130 4M324 314c50-12 90-10 130 4M324 332c40-10 70-8 100 2"/></g>
<circle cx="510" cy="300" r="22" fill="#f2b632"/><path d="M500 300l7 7 13-14" stroke="#4a2a00" stroke-width="4" fill="none" stroke-linecap="round"/>
</svg>'''

HERO_AI = '''<svg viewBox="0 0 600 440" role="img" aria-labelledby="ha-t"><title id="ha-t">An open book with a network of connected points rising from its pages towards a laptop screen</title>
<defs>
<linearGradient id="as" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2e3fd1"/><stop offset="1" stop-color="#0f1550"/></linearGradient>
<radialGradient id="ag" cx=".5" cy=".55" r=".5"><stop offset="0" stop-color="#3fd8e6" stop-opacity=".45"/><stop offset="1" stop-color="#3fd8e6" stop-opacity="0"/></radialGradient>
</defs>
<rect width="600" height="440" fill="url(#as)"/>
<circle cx="300" cy="200" r="210" fill="url(#ag)"/>
<rect x="360" y="54" width="200" height="130" rx="10" fill="#0b0f38"/><rect x="370" y="64" width="180" height="104" rx="4" fill="#1b2590"/>
<g fill="#3fd8e6"><rect x="384" y="80" width="90" height="8" rx="4"/><rect x="384" y="96" width="140" height="6" rx="3" opacity=".6"/><rect x="384" y="108" width="120" height="6" rx="3" opacity=".6"/><rect x="384" y="130" width="60" height="22" rx="11" fill="#fff"/></g>
<path d="M340 184h240l-14 16H354z" fill="#0b0f38"/>
<g stroke="#bff4fa" stroke-width="2" opacity=".85" fill="none">
<path d="M300 300 210 210 160 130M300 300l0-120 60-50M300 300l90-80M210 210l90-30 90 40M160 130l140 50M300 180l-60-90M240 90l120 40"/>
</g>
<g fill="#3fd8e6"><circle cx="300" cy="180" r="11"/><circle cx="210" cy="210" r="9"/><circle cx="390" cy="220" r="9"/><circle cx="160" cy="130" r="8"/><circle cx="240" cy="90" r="7"/><circle cx="360" cy="130" r="7"/></g>
<g fill="#fff"><circle cx="297" cy="177" r="3"/><circle cx="207" cy="207" r="2.5"/><circle cx="387" cy="217" r="2.5"/></g>
<path d="M0 340h600v100H0z" fill="#0a0e34"/>
<ellipse cx="300" cy="404" rx="190" ry="16" fill="#000" opacity=".45"/>
<path d="M118 392c60-30 120-34 182-10V286c-62-24-122-20-182 10z" fill="#e8ecff"/>
<path d="M482 392c-60-30-120-34-182-10V286c62-24 122-20 182 10z" fill="#ffffff"/>
<path d="M118 392c60-30 120-34 182-10 62-24 122-20 182 10v8c-60-28-120-32-182-8-62-24-122-20-182 8z" fill="#aab3ec"/>
<path d="M300 286v100" stroke="#aab3ec" stroke-width="3"/>
<g stroke="#9aa4e6" stroke-width="3" stroke-linecap="round" fill="none"><path d="M146 318c40-14 80-16 130-4M146 336c40-14 80-16 100-6"/><path d="M324 314c50-12 90-10 130 4M324 332c40-10 70-8 100 2"/></g>
</svg>'''

CTA_BAND = f'''<section class="band deep"><div class="wrap row" style="justify-content:space-between">
<div><h2 style="margin:0">Have a manuscript ready?</h2><p class="lede" style="margin:6px 0 0">Send it for a free first review. We reply with the next steps.</p></div>
<div class="row"><a class="btn" href="publish.html#submit">Submit manuscript</a><a class="btn alt" href="contact.html">Ask a question</a></div>
</div></section>
'''

# ---------------- Pages ----------------
PAGES = {}

PAGES["index.html"] = dict(
    title="Home",
    desc="NxtGen Skills and Research Press publishes academic and professional books in India, with editing, ISBN, Amazon KDP print and Kindle services, research support and GenAI training.",
    body=f'''<section class="band hero-band"><div class="wrap hero">
<div>
<h1>Publish your research and books with an academic press that guides you at every step</h1>
<p class="lede">We help authors, researchers, faculty and institutions in India turn manuscripts into well-edited books, with ISBN, print and eBook editions on Amazon KDP.</p>
<div class="row"><a class="btn" href="publish.html#submit">Submit your manuscript</a><a class="btn alt" href="publish.html">See how it works</a></div>
</div>
<div class="art">{HERO_PRESS}</div>
</div></section>

<section class="band"><div class="wrap">
<h2>Everything a book needs, in one place</h2>
<p class="lede">From the first edit to a listed book on Amazon, one team handles each stage and keeps you informed.</p>
<div class="grid">
<div class="card">{icon(I_PEN)}<h3>Editing and proofreading</h3><p>Language, structure and reference checks for academic and general books.</p><a href="services.html#editing">Editing services</a></div>
<div class="card">{icon(I_GRID)}<h3>Formatting and design</h3><p>Print-ready interiors, tables, figures and a professional cover.</p><a href="services.html#formatting">Formatting services</a></div>
<div class="card">{icon(I_BAR)}<h3>ISBN and registration</h3><p>Help with ISBN allocation, copyright page and book metadata.</p><a href="services.html#isbn">ISBN support</a></div>
<div class="card">{icon(I_PRINT)}<h3>Amazon KDP publishing</h3><p>Paperback, hardcover and Kindle eBook editions, set up and listed.</p><a href="services.html#kdp">KDP services</a></div>
</div>
</div></section>

<section class="band tint"><div class="wrap">
<h2>From manuscript to published book in five steps</h2>
<ol class="steps">
<li><b>Submit</b>Send your manuscript and a short summary.</li>
<li><b>Review</b>Our editors read it and suggest a package.</li>
<li><b>Edit and design</b>Editing, formatting and cover, with your approval.</li>
<li><b>ISBN and files</b>ISBN, copyright page and print and eBook files.</li>
<li><b>Publish</b>Your book goes live in print and on Kindle.</li>
</ol>
<p style="margin-top:20px"><a class="btn" href="publish.html">Read the full process</a></p>
</div></section>

<section class="band"><div class="wrap">
<div class="row" style="justify-content:space-between;align-items:end"><div><h2>From our catalogue</h2><p class="lede">Books by our authors across disciplines.</p></div><a class="btn alt" href="books.html">Browse all books</a></div>
<div class="books" style="margin-top:20px">{{BOOKS4}}</div>
</div></section>

<section class="brands" aria-label="Our two brands">
<a class="p" href="publish.html"><h3>{PRESS}</h3><p>Academic and professional book publishing, editing, ISBN and Amazon KDP print and eBook editions.</p><span>Publish with us</span></a>
<a class="g" href="genai.html"><h3>{AI}</h3><p>Practical AI tools, hands-on workshops and training programmes for students, faculty and institutions.</p><span>Explore GenAI Smart Solutions</span></a>
</section>

<section class="band"><div class="wrap grid two">
<div><h2>Why authors choose us</h2>
<ul class="tick"><li>An academic focus, with editors who understand research writing</li><li>Clear packages with no hidden steps</li><li>You keep the copyright to your work</li><li>Print and eBook editions sold on Amazon</li><li>Support in simple English, by email and WhatsApp</li></ul></div>
<div class="card"><h3>What our authors say</h3><p>{ph("Author testimonial to be added")}</p><p class="note">{ph("Author name, designation and institution")}</p><p class="note">We publish only real testimonials, shared with the author's permission.</p></div>
</div></section>
{CTA_BAND}''')

PAGES["about.html"] = dict(
    title="About us",
    desc="About NxtGen Skills and Research Press, an academic and professional publisher in India, and its sister brand GenAI Smart Solutions.",
    body=page_title("About us", "An academic and professional publisher built to help Indian authors, researchers and institutions share their work with the world.") + f'''
<section class="band"><div class="wrap grid two">
<div>
<h2>Who we are</h2>
<p>{PRESS} publishes academic, reference and professional books. We work with first-time authors, experienced researchers, faculty members and institutions that want their work edited, designed and published to a high standard.</p>
<p>Our team combines editing, book design and publishing experience with an understanding of research writing, so your book is accurate, readable and ready for print and eBook stores.</p>
<p>{PRESS} and {AI} are units of {PARENT}. {AI} is our sister brand for artificial intelligence. It offers AI tools, workshops and training so that students and educators can use these tools responsibly in research and teaching.</p>
</div>
<div class="card">
<h3>Our mission</h3>
<p>To make quality publishing and modern research skills reachable for every author and institution in India.</p>
<h3>Our values</h3>
<ul class="tick"><li>Academic honesty and ethical publishing</li><li>Clear communication and fair pricing</li><li>Respect for the author's ownership of their work</li><li>Learning that keeps pace with new technology</li></ul>
</div>
</div></section>
<section class="band tint"><div class="wrap">
<h2>Our team</h2>
<p class="lede">Profiles of our founders, editors and trainers will appear here.</p>
<div class="grid">
<div class="card"><p class="k">Founder and Managing Director</p><h3>{ph("Name to be added")}</h3><p>{ph("Short profile to be added")}</p></div>
<div class="card"><p class="k">Editorial lead</p><h3>{ph("Name to be added")}</h3><p>{ph("Short profile to be added")}</p></div>
<div class="card"><p class="k">Lead trainer, GenAI Smart Solutions</p><h3>{ph("Name to be added")}</h3><p>{ph("Short profile to be added")}</p></div>
</div>
</div></section>
{CTA_BAND}''')

# Real books are dicts (leave out any detail not confirmed yet); tuples are sample placeholders.
# A book with no "amazon" link shows as "Coming soon". Once it is on sale, add "amazon" and replace
# "formats" with "editions", as in the first book.
SERIES = "NxtGen AI Essentials"
ALL_FORMATS = ["Paperback", "Hardcover", "Kindle"]
BOOKS = [
    {"title": "The Silent Mind", "subtitle": "Neuralese and the Future of AI Oversight",
     "author": "Dr. Ramesh Rudrapati", "cat": "computing", "series": SERIES,
     "cover": "img/the-silent-mind-cover.webp",
     "amazon": "https://www.amazon.com/dp/B0HVP3JK5S",
     "editions": [("Paperback", "ISBN", "9798150906587"), ("Hardcover", "ISBN", "9798150907829"),
                  ("Kindle", "ASIN", "B0HVKCWVXM")]},
    {"title": "Reading the Machine Mind", "subtitle": "Interpretability and the Science of Understanding AI",
     "author": "Dr. Ramesh Rudrapati", "cat": "computing", "series": SERIES,
     "cover": "img/reading-the-machine-mind-cover.webp", "formats": ALL_FORMATS},
    {"title": "The Agent Society", "subtitle": "Multi-Agent AI Systems: Collaboration, Coordination and Control",
     "author": "Dr. Ramesh Rudrapati", "cat": "computing", "series": SERIES,
     "cover": "img/the-agent-society-cover.webp", "formats": ALL_FORMATS},
    {"title": "World Models", "subtitle": "How AI Learns to Predict, Plan and Act in the Physical World",
     "author": "Dr. Ramesh Rudrapati", "cat": "computing", "series": SERIES,
     "cover": "img/world-models-cover.webp", "formats": ALL_FORMATS},
    {"title": "Forward Deployed Engineering", "subtitle": "Turning Frontier AI into Business Value",
     "author": "Dr. Ramesh Rudrapati", "cat": "computing", "series": SERIES,
     "cover": "img/forward-deployed-engineering-cover.webp", "formats": ALL_FORMATS},
    ("Sample title in Engineering", "engineering", "#1d6f78"),
    ("Sample title in Management", "management", "#7a1f3d"),
    ("Sample title in Education", "education", "#b07a00"),
    ("Sample title in Computer Science and AI", "computing", "#2433b8"),
    ("Sample edited volume in Social Sciences", "social", "#26232b"),
    ("Sample title in Life Sciences", "science", "#3d6b2a"),
    ("Sample conference proceedings", "proceedings", "#5a3d7a"),
    ("Sample textbook for undergraduates", "education", "#9c3b1b"),
]
CATS = {"engineering": "Engineering", "management": "Management and Commerce", "education": "Education",
        "computing": "Computer Science and AI", "social": "Social Sciences and Humanities",
        "science": "Sciences", "proceedings": "Proceedings and edited volumes"}


def book_card(b):
    if isinstance(b, dict):
        eds = b.get("editions", [])
        ids = "".join(f"<p>{f} {kind}: {num}</p>" for f, kind, num in eds) or f'<p>ISBN: {ph("to be added")}</p>'
        formats = ", ".join([f for f, _, _ in eds] or b.get("formats", [])) or ph("to be added")
        series = f'<p>{b["series"]} series</p>' if b.get("series") else ""
        buy = (f'<p><a href="{b["amazon"]}" target="_blank" rel="noopener" aria-label="View {b["title"]} on Amazon (opens in a new tab)">View on Amazon</a></p>'
               if b.get("amazon") else "<p><b>Coming soon</b></p>")
        return f'''<article class="book" data-cat="{b["cat"]}"><img class="cover-img" src="{b["cover"]}" width="800" height="1280" loading="lazy" alt="Cover of {b["title"]} by {b["author"]}">
<h3>{b["title"]}</h3><p>{b["subtitle"]}</p>{series}<p>{CATS[b["cat"]]}</p><p>Author: {b["author"]}</p><p>Formats: {formats}</p>{ids}{buy}</article>'''
    t, c, col = b
    return f'''<article class="book" data-cat="{c}"><div class="cover" style="background:{col}" aria-hidden="true"><b>{t}</b><small>NxtGen Press</small></div>
<h3>{t}</h3><p>{CATS[c]}</p><p>Author: {ph("to be added")}</p><p>ISBN: {ph("to be added")}</p><p>Formats: Paperback, Kindle</p></article>'''


BOOKS_HTML = "".join(book_card(b) for b in BOOKS)
SCHEMA_FORMATS = {"Paperback": "Paperback", "Hardcover": "Hardcover", "Kindle": "EBook"}


def book_schema(b):
    item = {"@type": "Book", "name": b["title"], "alternativeHeadline": b["subtitle"], "genre": CATS[b["cat"]],
            "publisher": {"@id": SITE_URL + "/#press"}, "inLanguage": "en",
            "author": {"@type": "Person", "name": b["author"]},
            "image": SITE_URL + "/" + b["cover"], "sameAs": b["amazon"]}
    editions = []
    for f, kind, num in b.get("editions", []):
        ed = {"@type": "Book", "bookFormat": "https://schema.org/" + SCHEMA_FORMATS[f]}
        ed.update({"isbn": num} if kind == "ISBN" else
                  {"identifier": {"@type": "PropertyValue", "propertyID": kind, "value": num}})
        editions.append(ed)
    if editions:
        item["workExample"] = editions
    return item


# Only books on sale go in the structured data, so search engines never see samples or coming titles.
BOOK_SCHEMA = {"@context": "https://schema.org", "@type": "ItemList", "name": "NxtGen Press book catalogue",
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": book_schema(b)}
                                   for i, b in enumerate(b for b in BOOKS if isinstance(b, dict) and b.get("amazon"))]}

PAGES["books.html"] = dict(
    title="Book catalogue",
    desc="Browse academic, reference and professional books published by NxtGen Skills and Research Press, in paperback, hardcover and Kindle editions.",
    schema=BOOK_SCHEMA,
    body=page_title("Book catalogue", "Academic, reference and professional books by our authors, in print and eBook editions.") + f'''
<section class="band"><div class="wrap">
<div class="filters" role="search">
<label class="hp" for="q">Search books</label><input id="q" type="search" placeholder="Search by title, author or subject" aria-label="Search books">
<label class="hp" for="cat">Subject</label><select id="cat" aria-label="Filter by subject"><option value="">All subjects</option>{"".join(f'<option value="{k}">{v}</option>' for k, v in CATS.items())}</select>
<p id="count" class="note" aria-live="polite" style="align-self:center;margin:0"></p>
</div>
<p class="note">Entries named "Sample" are placeholders. More titles will be added soon.</p>
<div id="books" class="books">{BOOKS_HTML}</div>
</div></section>
<section class="band tint"><div class="wrap grid two">
<div><h2>For libraries and institutions</h2><p>We supply books to college and university libraries and can arrange bulk orders for courses and events.</p><a class="btn" href="contact.html?topic=bulk">Request a quote</a></div>
<div><h2>Call for books and chapters</h2><p>We welcome proposals for monographs, textbooks, edited volumes and conference proceedings.</p><a class="btn alt" href="publish.html#submit">Send a proposal</a></div>
</div></section>''')

# Price ranges as (authors in India, authors in other countries). All are negotiable; the written
# quotation gives the final price. Change them here, and the pages follow.
PACKAGE_PRICES = {
    "Essential": ("₹12,000 to ₹20,000", "$400 to $800"),
    "Academic": ("₹25,000 to ₹45,000", "$1,000 to $2,000"),
    "Complete": ("₹50,000 to ₹1,00,000", "$2,500 to $5,000"),
}
SERVICE_PRICES = {
    "editing": ("₹0.50 to ₹3 per word", "$0.01 to $0.03 per word"),
    "formatting": ("₹5,000 to ₹22,000 per book", "$200 to $800 per book"),
    "isbn": ("₹1,000 to ₹2,500 per book", "$25 to $60 per book"),
    "kdp": ("₹3,000 to ₹8,000 per book", "$80 to $250 per book"),
    "kindle": ("₹2,500 to ₹8,000 per book", "$80 to $250 per book"),
    "thesis": ("₹30,000 to ₹75,000 per book", "$1,000 to $3,000 per book"),
}
PRICE_NOTE = ("All prices are ranges and are negotiable. The final price depends on the length of the book, "
              "its tables, figures and equations, and the work it needs. We confirm it in a written quotation before you pay.")


PACKAGES = [
    ("Essential", "For authors with a ready, edited manuscript.", ["Basic proofreading", "Interior formatting", "Standard cover design", "ISBN support", "Paperback on Amazon KDP"], False),
    ("Academic", "Our most chosen package for research books.", ["Full copy editing", "Reference and citation check", "Interior formatting with tables and figures", "Custom cover design", "ISBN and copyright page", "Paperback and Kindle eBook"], True),
    ("Complete", "Full support from draft to launch.", ["Developmental and copy editing", "Plagiarism check report", "Premium cover design", "ISBN and copyright page", "Paperback, hardcover and Kindle eBook", "Author copies and launch support"], False),
]
FAQ = [
    ("Do I keep the copyright to my book?", "Yes. You keep the copyright. We publish under an agreement that explains rights, royalties and responsibilities clearly before you sign."),
    ("Are your prices negotiable?", "Yes. The prices on this website are ranges, and we are happy to discuss them. Send us your manuscript details and budget, and we will reply with a written quotation. There is one range for authors in India and one in US dollars for authors in other countries."),
    ("How long does publishing take?", "Timelines depend on the length of the book and the package. We share a schedule after reviewing your manuscript."),
    ("Do you publish edited volumes and conference proceedings?", "Yes. We publish edited books, conference proceedings and institutional publications."),
    ("Which file formats can I send?", "Word (.docx) is best. We also accept PDF for first review."),
    ("Will my book be on Amazon?", "Yes. Our packages include listing on Amazon through Kindle Direct Publishing (KDP) in the formats you choose. KDP sells its paperbacks and hardcovers on sites such as Amazon.com and Amazon.co.uk, but not on Amazon.in. If you need printed copies for readers in India, tell us and we will discuss it with you."),
    ("Do you check for plagiarism?", "Yes. We check every manuscript for originality before publishing, and the Complete package includes a report."),
]
FAQ_SCHEMA = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

PAGES["publish.html"] = dict(
    title="Publish with us",
    desc="How to publish your book with NxtGen Skills and Research Press: the process, publishing packages, and online manuscript submission.",
    schema=FAQ_SCHEMA,
    body=page_title("Publish with us", "A clear, guided path from manuscript to a published book in print and on Kindle.",
                    extra='<p class="row" style="margin-top:18px"><a class="btn" href="#submit">Submit manuscript</a><a class="btn alt" href="#packages">See packages</a></p>') + f'''
<section class="band" id="process"><div class="wrap">
<h2>The publishing process</h2>
<ol class="steps">
<li><b>Submit your manuscript</b>Use the form below with a short summary of your book.</li>
<li><b>Editorial review</b>We check scope, originality and readiness, and reply with a recommended package.</li>
<li><b>Agreement</b>You receive a clear agreement covering rights, royalties and timeline.</li>
<li><b>Editing</b>Our editors improve language, structure and references. You approve every change.</li>
<li><b>Design</b>Interior layout and cover design, shared for your feedback.</li>
<li><b>ISBN and final files</b>ISBN, copyright page, and print and eBook files are prepared.</li>
<li><b>Publication</b>Your book is listed on Amazon in paperback, hardcover or Kindle. KDP print editions sell on sites such as Amazon.com, not on Amazon.in.</li>
</ol>
</div></section>

<section class="band tint" id="packages"><div class="wrap">
<h2>Publishing packages</h2>
<p class="lede">Choose a starting point. We will suggest the best fit after reviewing your manuscript.</p>
<div class="grid">
{"".join(f'<div class="card pk{" feature" if f else ""}"><p class="k">{"Most chosen" if f else "Package"}</p><h3>{n}</h3><p>{d}</p><p class="k">Authors in India</p><p class="price">{PACKAGE_PRICES[n][0]}</p><p class="k">Authors in other countries<br><b>{PACKAGE_PRICES[n][1]}</b></p><p class="k">Price negotiable</p><ul class="tick">{"".join(f"<li>{x}</li>" for x in items)}</ul><a class="btn{"" if f else " alt"}" href="#submit">Choose {n}</a></div>' for n, d, items, f in PACKAGES)}
</div>
<p class="note" style="margin-top:14px">{PRICE_NOTE} Package prices are for a book of up to 60,000 words; longer books are quoted separately.</p>
</div></section>

<section class="band" id="guidelines"><div class="wrap grid two">
<div><h2>Manuscript guidelines</h2>
<ul class="tick"><li>Word (.docx) file, with chapters in order</li><li>Title page with author names, designations and institutions</li><li>Abstract or book summary of 150 to 300 words</li><li>References in one consistent style, such as APA</li><li>Figures and tables numbered, with sources cited</li><li>Permission for any third-party material you include</li></ul></div>
<div><h2>Publishing ethics</h2><p>We follow accepted publication ethics. Every manuscript is checked for originality, and we do not publish work that is plagiarised, fabricated or already published elsewhere without permission.</p><p>Authors are responsible for the accuracy of their content and for declaring any conflicts of interest.</p></div>
</div></section>

<section class="band tint" id="submit"><div class="wrap grid two">
<div>
<h2>Submit your manuscript</h2>
<p>Fill in the form and attach your manuscript. We usually reply within a few working days with feedback and next steps.</p>
<p>Prefer to talk first? <a href="contact.html#whatsapp" data-wa="Hello, I would like to publish a book with NxtGen Press.">Message us on WhatsApp</a> or email {EMAIL_SUBMIT}.</p>
</div>
<form class="card" name="manuscript" method="POST" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you. Your manuscript has been received. We will reply by email.">
<input type="hidden" name="form-name" value="manuscript">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<div class="f2">
<label for="m-name">Full name<input id="m-name" name="name" required autocomplete="name"></label>
<label for="m-email">Email<input id="m-email" name="email" type="email" required autocomplete="email"></label>
<label for="m-phone">Phone or WhatsApp<input id="m-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel"></label>
<label for="m-inst">Institution <span class="opt">(optional)</span><input id="m-inst" name="institution" autocomplete="organization"></label>
</div>
<label for="m-title">Working title of the book<input id="m-title" name="title" required></label>
<div class="f2">
<label for="m-type">Type of book<select id="m-type" name="type" required><option value="">Choose one</option><option>Monograph or research book</option><option>Textbook</option><option>Edited volume</option><option>Conference proceedings</option><option>Thesis to book</option><option>General or professional book</option></select></label>
<label for="m-pkg">Package of interest<select id="m-pkg" name="package"><option>Not sure yet</option><option>Essential</option><option>Academic</option><option>Complete</option></select></label>
</div>
<label for="m-sum">Short summary<textarea id="m-sum" name="summary" required placeholder="What is the book about, who is it for, and about how many pages?"></textarea></label>
<label for="m-file">Manuscript file (.docx or .pdf)<input id="m-file" name="manuscript" type="file" accept=".doc,.docx,.pdf" required></label>
<label class="check" for="m-ok"><input id="m-ok" name="consent" type="checkbox" required> I confirm this is my original work and I agree to be contacted about it.</label>
<button class="btn" type="submit">Submit manuscript</button>
<p class="msg" role="status" tabindex="-1"></p>
</form>
</div></section>

<section class="band"><div class="wrap">
<h2>Common questions</h2>
{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)}
</div></section>''')

SERVICES = [
    ("editing", I_PEN, "Editing and proofreading", "Clear, correct and consistent writing that keeps your voice.",
     ["Proofreading for spelling, grammar and punctuation", "Copy editing for clarity, flow and consistency", "Developmental editing for structure and argument", "Reference and citation formatting (APA, MLA, IEEE, Chicago)", "Plagiarism and originality check"]),
    ("formatting", I_GRID, "Formatting and book design", "Print-ready interiors and covers that look professional.",
     ["Interior layout to KDP trim sizes such as 6 x 9 inches", "Tables, figures, equations and index", "Contents page, running headers and page numbers", "Custom front, back and spine cover design"]),
    ("isbn", I_BAR, "ISBN and registration", "The identifiers and pages a published book needs.",
     ["Guidance on ISBN allocation for each format", "Copyright page and imprint details", "Book metadata, keywords and categories", "Barcode for the back cover"]),
    ("kdp", I_PRINT, "Amazon KDP paperback and hardcover", "Your book printed on demand and sold on Amazon.",
     ["Paperback interior and cover files to KDP rules", "Hardcover (case laminate) editions", "Set-up of the KDP listing, pricing and categories", "Proof copy check before release"]),
    ("kindle", I_TAB, "Kindle eBook", "A reflowable eBook that reads well on any device.",
     ["EPUB file built to Kindle publishing guidelines", "Linked table of contents and navigation", "Figures and tables made readable on small screens", "Kindle listing and pricing support"]),
    ("thesis", I_CAP, "Thesis to book", "Turn your PhD or MPhil thesis into a published book.",
     ["Restructuring for a wider readership", "Removing thesis-only sections", "Editing, design and publishing"]),
]
ISBN_NOTE = '<p class="note">The ISBN itself is free from the Indian ISBN agency. This price is for our help with the application, copyright page and barcode.</p>'

PAGES["services.html"] = dict(
    title="Publishing services",
    desc="Book editing, proofreading, formatting, cover design, ISBN support, and Amazon KDP paperback, hardcover and Kindle eBook services in India.",
    body=page_title("Publishing services", "Choose a full package or pick only the services you need.") + f'''
<section class="band"><div class="wrap">
<nav class="filters" aria-label="Services on this page">{"".join(f'<a class="btn alt" href="#{i}">{t}</a>' for i, _, t, _, _ in SERVICES)}</nav>
<div class="grid two">
{"".join(f'<article class="card" id="{i}">{icon(ic)}<h3>{t}</h3><p>{d}</p><ul class="tick">{"".join(f"<li>{x}</li>" for x in items)}</ul><p class="k">In India: <b>{SERVICE_PRICES[i][0]}</b><br>Other countries: <b>{SERVICE_PRICES[i][1]}</b><br>Price negotiable</p>{ISBN_NOTE if i == "isbn" else ""}<a href="contact.html?topic={i}">Ask about {t.lower()}</a></article>' for i, ic, t, d, items in SERVICES)}
</div>
<p class="note" style="margin-top:14px">{PRICE_NOTE}</p>
</div></section>
<section class="band tint"><div class="wrap">
<h2>Book formats we prepare</h2>
<div class="grid">
<div class="card"><h3>Paperback</h3><p>The most popular print format, at standard trim sizes, printed on demand.</p></div>
<div class="card"><h3>Hardcover</h3><p>A durable case laminate edition for libraries and reference use.</p></div>
<div class="card"><h3>Kindle eBook</h3><p>A reflowable eBook for Kindle devices and apps.</p></div>
</div>
</div></section>
{CTA_BAND}''')

PAGES["research.html"] = dict(
    title="Research support",
    desc="Research support for scholars and faculty in India: research paper writing guidance, literature reviews, journal selection, data analysis and thesis support.",
    body=page_title("Research support", "Guidance for students, scholars and faculty at each stage of a research project, done ethically and with you in charge of your work.") + f'''
<section class="band"><div class="wrap grid">
<div class="card">{icon(I_SEARCH)}<h3>Literature review</h3><p>Finding, organising and summarising relevant studies, with a clear map of the research gap.</p></div>
<div class="card">{icon(I_PEN)}<h3>Paper writing guidance</h3><p>Structure, academic language and editing for research papers and review articles.</p></div>
<div class="card">{icon(I_BOOK)}<h3>Journal selection</h3><p>Help choosing suitable indexed journals and preparing your submission.</p></div>
<div class="card">{icon(I_CHART)}<h3>Data analysis</h3><p>Guidance with statistical analysis, tables and charts, and explaining results.</p></div>
<div class="card">{icon(I_CAP)}<h3>Thesis support</h3><p>Synopsis, chapter structure, formatting and referencing for PhD and master's theses.</p></div>
<div class="card">{icon(I_SHIELD)}<h3>Originality check</h3><p>Plagiarism reports with guidance on correct citation and paraphrasing.</p></div>
</div></section>
<section class="band deep"><div class="wrap grid two">
<div><h2>Our ethics promise</h2><p class="lede">We guide, edit and teach. We do not write theses or papers for submission in someone else's name, and we do not promise acceptance in any journal.</p></div>
<ul class="tick"><li>You remain the author of your work</li><li>All sources are cited correctly</li><li>Your data and drafts are kept confidential</li><li>AI tools are used openly and responsibly</li></ul>
</div></section>
<section class="band"><div class="wrap row" style="justify-content:space-between">
<div><h2 style="margin:0">Tell us about your research</h2><p class="lede" style="margin:6px 0 0">Share your topic and stage. We will suggest the right support.</p></div>
<a class="btn" href="contact.html?topic=research">Send an enquiry</a>
</div></section>''')

PAGES["genai.html"] = dict(
    title="GenAI Smart Solutions",
    ai=True,
    desc="GenAI Smart Solutions offers AI tools, hands-on generative AI workshops and training programmes for students, faculty, researchers and institutions in India.",
    body=f'''<section class="band hero-band"><div class="wrap hero">
<div>
<p class="crumbs"><a href="index.html">NxtGen Press</a> / {AI}</p>
<h1>Practical AI skills for students, educators and researchers</h1>
<p class="lede">Hands-on workshops, training programmes and simple AI tools that help you learn, teach and research better, and use AI responsibly.</p>
<div class="row"><a class="btn" href="#workshops">Book a workshop</a><a class="btn alt" href="https://www.genaismartsolutions.com/">Visit genaismartsolutions.com</a></div>
</div>
<div class="art">{HERO_AI}</div>
</div></section>

<section class="band" id="tools"><div class="wrap">
<h2>AI tools</h2>
<p class="lede">Easy tools built for academic work. Details and access will be added as each tool launches.</p>
<div class="grid">
<div class="card">{icon(I_SEARCH)}<h3>Research assistant</h3><p>Find and summarise papers, and build a reading list for your topic.</p><p class="k">Status: {ph("launch date to be added")}</p></div>
<div class="card">{icon(I_PEN)}<h3>Academic writing helper</h3><p>Improve clarity and grammar while you keep your own ideas and voice.</p><p class="k">Status: {ph("launch date to be added")}</p></div>
<div class="card">{icon(I_CAP)}<h3>Teaching assistant</h3><p>Create lesson plans, question banks and rubrics faster.</p><p class="k">Status: {ph("launch date to be added")}</p></div>
</div>
</div></section>

<section class="band tint" id="workshops"><div class="wrap">
<h2>Workshops</h2>
<p class="lede">One-day and two-day hands-on sessions, on campus or online, for colleges, universities and companies.</p>
<div class="grid">
<div class="card"><p class="k">For faculty</p><h3>Generative AI in teaching and research</h3><ul class="tick"><li>Using AI tools for lesson planning</li><li>AI for literature search and writing</li><li>Academic integrity and AI policy</li></ul></div>
<div class="card"><p class="k">For students</p><h3>AI tools for study and careers</h3><ul class="tick"><li>Prompting skills for learning</li><li>AI for projects and presentations</li><li>Responsible and honest use</li></ul></div>
<div class="card"><p class="k">For researchers</p><h3>AI for research productivity</h3><ul class="tick"><li>Literature review with AI</li><li>Data analysis assistance</li><li>Writing and checking papers</li></ul></div>
</div>
<p style="margin-top:20px"><a class="btn" href="contact.html?topic=workshop">Request a workshop for your institution</a></p>
</div></section>

<section class="band" id="training"><div class="wrap">
<h2>Training programmes</h2>
<div class="grid">
<div class="card pk"><p class="k">Short course</p><h3>Foundations of Generative AI</h3><p>Concepts, tools and safe use for beginners.</p><p class="k">Duration and fee: <a href="https://www.genaismartsolutions.com/workshops#fees">by number of days</a></p><a class="btn alt" href="contact.html?topic=training">Enquire</a></div>
<div class="card pk feature"><p class="k">Faculty development programme</p><h3>AI for Educators</h3><p>A structured FDP with certificates for participating faculty.</p><p class="k">Duration and fee: <a href="https://www.genaismartsolutions.com/workshops#fees">by number of days</a></p><a class="btn" href="contact.html?topic=training">Enquire</a></div>
<div class="card pk"><p class="k">Advanced</p><h3>Building with AI</h3><p>Automation, chatbots and simple AI apps with no-code and low-code tools.</p><p class="k">Duration and fee: <a href="https://www.genaismartsolutions.com/workshops#fees">by number of days</a></p><a class="btn alt" href="contact.html?topic=training">Enquire</a></div>
</div>
</div></section>

<section class="band deep"><div class="wrap row" style="justify-content:space-between">
<div><h2 style="margin:0">Bring AI training to your campus</h2><p class="lede" style="margin:6px 0 0">Tell us your audience and dates. We will plan a session that fits.</p></div>
<div class="row"><a class="btn" href="contact.html?topic=workshop">Plan a workshop</a><a class="btn alt" href="contact.html#whatsapp" data-wa="Hello GenAI Smart Solutions, I would like to plan an AI workshop.">WhatsApp us</a></div>
</div></section>''')

# Published articles. The text of each one is in src/blog/<slug>.md and the page is blog-<slug>.html.
# To add one: write the .md file, add a line here (newest first), then run this script.
ARTICLES = [
    dict(slug="isbn-india", date="2026-12-24", kind="Publishing basics",
         title="How to get an ISBN in India, step by step", seo="How to get an ISBN in India: free, step by step",
         desc="Learn how to get a free ISBN in India, who should apply, which documents you need, how long it takes and which details cannot be changed later."),
    dict(slug="publish-on-amazon-kdp-india", date="2026-12-24", kind="Amazon KDP",
         title="How to publish your first book on Amazon KDP from India", seo="How to publish on Amazon KDP from India",
         desc="Publish your first paperback or Kindle eBook on Amazon KDP from India. Steps, ISBN, royalties, tax, and what changes when the Kindle store moves in 2027."),
    dict(slug="phd-thesis-to-book", date="2026-12-24", kind="Publishing tips",
         title="How to turn your PhD thesis into a book", seo="How to turn your PhD thesis into a book",
         desc="Turn your PhD thesis into a readable book. Check copyright and Shodhganga rules, decide what to cut, rebuild the chapters and prepare it for a publisher."),
]


def md_inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)


def md_table(lines):
    rows = [[md_inline(c.strip()) for c in l.strip().strip("|").split("|")] for l in lines]
    th = "".join(f'<th scope="col">{c}</th>' if c else "<td></td>" for c in rows[0])
    body = "".join(f'<tr><th scope="row">{row[0]}</th>' + "".join(f"<td>{c}</td>" for c in row[1:]) + "</tr>" for row in rows[2:])
    return f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def md(text):
    """Simple Markdown for articles: ## headings, paragraphs, lists, check lists, tables, quotes, bold, italic, links."""
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = block.split("\n")
        first = lines[0]
        if first.startswith("## "):
            out.append(f"<h2>{md_inline(first[3:])}</h2>")
        elif first.startswith("|"):
            out.append(md_table(lines))
        elif first.startswith("- [ ] "):
            out.append('<ul class="tick">' + "".join(f"<li>{md_inline(l[6:])}</li>" for l in lines) + "</ul>")
        elif first.startswith("- "):
            out.append("<ul>" + "".join(f"<li>{md_inline(l[2:])}</li>" for l in lines) + "</ul>")
        elif re.match(r"\d+\. ", first):
            out.append("<ol>" + "".join(f"<li>{md_inline(re.sub(r'^[0-9]+[.] ', '', l))}</li>" for l in lines) + "</ol>")
        elif first.startswith("> "):
            out.append(f"<blockquote><p>{md_inline(' '.join(l[2:] for l in lines))}</p></blockquote>")
        else:
            out.append(f"<p>{md_inline(' '.join(lines))}</p>")
    return "\n".join(out)


def nice_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {'January February March April May June July August September October November December'.split()[int(m) - 1]} {y}"


for a in ARTICLES:
    path = f"blog-{a['slug']}.html"
    text = (pathlib.Path(__file__).resolve().parent / "blog" / f"{a['slug']}.md").read_text(encoding="utf-8")
    more = "".join(f'<li><a href="blog-{o["slug"]}.html">{o["title"]}</a></li>' for o in ARTICLES if o is not a)
    PAGES[path] = dict(
        title=a["seo"], desc=a["desc"],
        schema={"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["desc"],
                "datePublished": a["date"], "dateModified": a["date"], "inLanguage": "en-IN",
                "mainEntityOfPage": f"{SITE_URL}/{path}",
                "author": {"@id": SITE_URL + "/#press"}, "publisher": {"@id": SITE_URL + "/#press"}},
        body=f"""<section class="band ptitle"><div class="wrap">
<p class="crumbs"><a href="index.html">Home</a> / <a href="blog.html">Blog and news</a></p>
<h1>{a["title"]}</h1>
<p class="lede">By {PRESS}. Published <time datetime="{a["date"]}">{nice_date(a["date"])}</time>.</p>
</div></section>
<section class="band"><div class="wrap"><article class="policy article">
{md(text)}
</article>
<nav class="policy" aria-label="More articles"><h2>More articles</h2><ul>{more}</ul></nav>
</div></section>""")

# Planned articles, shown on the Blog page as "Coming soon".
POSTS = [
    ("Paperback, hardcover or Kindle: which format should you choose?", "Formats", "What each format offers authors and readers, and when to publish more than one."),
    ("Using generative AI responsibly in research", "GenAI", "Practical rules for using AI tools while keeping your work original and honest."),
    ("Call for chapters: edited volumes", "News", "Details of upcoming edited volumes will be announced here."),
    ("Upcoming faculty development programme on AI", "Events", "Dates and registration details will be announced here."),
]

PAGES["blog.html"] = dict(
    title="Blog and news",
    desc="Publishing tips, research advice, GenAI updates, calls for chapters and event news from NxtGen Skills and Research Press.",
    body=page_title("Blog and news", "Guides for authors and researchers, plus news on books, calls for chapters and workshops.") + f'''
<section class="band"><div class="wrap">
<h2>Latest articles</h2>
<div class="grid">
{"".join(f'<article class="card post"><p class="k">{a["kind"]}, {nice_date(a["date"])}</p><h3><a href="blog-{a["slug"]}.html">{a["title"]}</a></h3><p>{a["desc"]}</p></article>' for a in ARTICLES)}
</div>
</div></section>
<section class="band tint"><div class="wrap">
<h2>Coming soon</h2>
<div class="grid">
{"".join(f'<article class="card post"><p class="k">{c}</p><h3>{t}</h3><p>{d}</p><p class="k">Coming soon</p></article>' for t, c, d in POSTS)}
</div>
</div></section>''')

PAGES["contact.html"] = dict(
    title="Contact us",
    desc="Contact NxtGen Skills and Research Press and GenAI Smart Solutions by enquiry form, email or WhatsApp.",
    body=page_title("Contact us", "Questions about publishing, services, research support or AI training? We are happy to help.") + f'''
<section class="band"><div class="wrap grid two">
<form class="card" name="enquiry" method="POST" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you. We have received your enquiry and will reply soon.">
<h2>Send an enquiry</h2>
<input type="hidden" name="form-name" value="enquiry">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<div class="f2">
<label for="e-name">Full name<input id="e-name" name="name" required autocomplete="name"></label>
<label for="e-email">Email<input id="e-email" name="email" type="email" required autocomplete="email"></label>
<label for="e-phone">Phone or WhatsApp <span class="opt">(optional)</span><input id="e-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel"></label>
<label for="e-topic">Topic<select id="e-topic" name="topic" required>
<option value="">Choose one</option><option value="publishing">Publishing a book</option><option value="editing">Editing and proofreading</option><option value="formatting">Formatting and design</option><option value="isbn">ISBN</option><option value="kdp">Amazon KDP print</option><option value="kindle">Kindle eBook</option><option value="thesis">Thesis to book</option><option value="research">Research support</option><option value="workshop">GenAI workshop</option><option value="training">GenAI training</option><option value="bulk">Bulk or library order</option><option value="other">Something else</option>
</select></label>
</div>
<label for="e-msg">Message<textarea id="e-msg" name="message" required></textarea></label>
<label class="check" for="e-ok"><input id="e-ok" name="consent" type="checkbox" required> I agree to be contacted about this enquiry.</label>
<button class="btn" type="submit">Send enquiry</button>
<p class="msg" role="status" tabindex="-1"></p>
</form>
<div class="ways">
<h2>Other ways to reach us</h2>
<div id="whatsapp"><h3>WhatsApp</h3><p>+91 70835 49388</p><a class="btn wa" href="#whatsapp" data-wa="Hello NxtGen Press, I have an enquiry.">{WA_ICON.replace('viewBox', 'width="20" height="20" viewBox')} Chat on WhatsApp</a></div>
<div id="contact-email"><h3>Email</h3><p>General enquiries: {EMAIL}<br>Manuscripts: {EMAIL_SUBMIT}</p></div>
<div><h3>Phone</h3><p>{PHONE}</p></div>
<div><h3>Office</h3><p>{PRESS}<br>{ADDRESS}</p><p class="note">Office hours: {ph("to be added")}</p></div>
</div>
</div></section>
<script>
{{const t=new URLSearchParams(location.search).get('topic');const s=document.getElementById('e-topic');if(t&&s&&[...s.options].some(o=>o.value===t))s.value=t;}}
</script>''')

PAGES["privacy.html"] = dict(
    title="Privacy policy",
    desc="How NxtGen Skills and Research Press collects and uses information sent through this website.",
    body=page_title("Privacy policy", "How we collect, use and protect the details you send us.") + f'''
<section class="band"><div class="wrap">
<h2>What we collect</h2><p>When you use our forms we collect the details you enter, such as your name, email, phone number, message and any manuscript you upload.</p>
<h2>How we use it</h2><p>We use these details only to reply to you, review your manuscript, provide the services you ask for and, if you subscribe, send our newsletter.</p>
<h2>Manuscripts</h2><p>Manuscripts are kept confidential and are shared only with the editors and designers working on your book.</p>
<h2>Your choices</h2><p>You can unsubscribe from the newsletter at any time and ask us to correct or delete your details by contacting us at {EMAIL}.</p>
<p>Last updated: 24 December 2026</p>
</div></section>''')


# ---------------------------------------------------------------- terms, refunds, delivery
# Standard terms, to be corrected by the owner if needed. When GST registration is approved, update the GST wording in the terms.
def policy_page(title, desc, lede, sections):
    body = "".join(f"<h2>{h}</h2>\n{b}\n" for h, b in sections)
    return dict(title=title, desc=desc, body=page_title(title, lede) + f"""
<section class="band"><div class="wrap policy">
{body}
<p>Last updated: 24 December 2026</p>
</div></section>""")


POLICY_COMPLAINTS = ("Complaints and grievance officer", f"""<p>If something goes wrong, please write to us first. Our grievance officer will acknowledge your complaint within 48 hours and aim to resolve it within one month.</p>
<p>Grievance officer: Dr. Ramesh Rudrapati<br>Email: {EMAIL}<br>Phone: {PHONE}<br>Address:<br>{PRESS}<br>{ADDRESS}</p>""")

PAGES["terms.html"] = policy_page(
    "Terms and conditions",
    "Terms for using this website and buying publishing services from NxtGen Skills and Research Press, a unit of Smart Tech Solutions.",
    "The terms for using this website and our publishing services.", [
    ("Who we are", f"<p>This website is run by {PRESS}, a unit of {PARENT}. In these terms, &ldquo;we&rdquo; and &ldquo;us&rdquo; mean {PARENT}, and &ldquo;you&rdquo; means the person or institution using this website or our services.</p>"),
    ("Our services", '<p>We offer book publishing packages and separate services such as editing, formatting, cover design, ISBN support and Amazon KDP set-up. What is included in your order is written in the quotation or publishing agreement we send you. If that agreement says something different from this page, the agreement applies.</p>'),
    ("Prices and payment", f"<p>We confirm the full price in writing before you pay. Prices on this website are ranges and can be discussed; the price in your written quotation is the one that applies. Prices are in Indian rupees for authors in India and in US dollars for authors in other countries. Our GST registration is in process, and we do not charge GST until it is complete. After that, GST will be added where it applies, and our GST number will be shown here and on invoices. You pay 50% in advance and the remaining 50% before we send the final files or publish the book, unless your quotation says otherwise.</p><p>Work starts after we receive your written approval and the first payment.</p>"),
    ("Your manuscript", "<ul><li>You keep the copyright to your work.</li><li>You confirm that the work is your own, or that you have permission for any material by others.</li><li>You are responsible for the accuracy of the content.</li><li>We may decline work that is plagiarised, unlawful or harmful.</li></ul>"),
    ("Proofs and changes", f"<p>We share proofs for your approval before publishing. Two rounds of changes are included. Changes after final approval, or beyond the agreed scope, may cost extra. We tell you the cost before starting them.</p>"),
    ("Amazon and other stores", "<p>Books are sold through stores such as Amazon, which have their own rules, prices and review times. We cannot control or promise their approval, delivery times, sales or rankings.</p>"),
    ("Royalties", "<p>Royalties and how they are paid are set out in your publishing agreement.</p>"),
    ("Cancellations and refunds", '<p>Please read our <a href="refunds.html">cancellation and refund policy</a>.</p>'),
    ("Using this website", "<p>You may read and share our pages. Please do not copy the text, logos or book covers for business use without our permission, or misuse the forms or the website.</p>"),
    ("Law", f"<p>These terms follow the laws of India. Courts with jurisdiction: Visakhapatnam, Andhra Pradesh. Nothing here takes away your rights under consumer law.</p>"),
    POLICY_COMPLAINTS,
])

PAGES["refunds.html"] = policy_page(
    "Cancellation and refund policy",
    "How to cancel a publishing service or report a problem with a book, and how refunds from NxtGen Skills and Research Press work.",
    "How to cancel an order, and when money is returned.", [
    ("How to cancel", f"<p>Email {EMAIL} with your name, book title and invoice number. We will reply in writing to confirm the cancellation and any refund.</p>"),
    ("Publishing packages and services", f"""<p>The refund depends on how much work has been done.</p>
<ul><li><b>Before work starts:</b> full refund.</li>
<li><b>After editing or design has started:</b> we refund the part of the work not yet done. We tell you in writing how we worked out the amount.</li>
<li><b>After you approve the final files, or the book is published:</b> no refund, but we correct our own mistakes free of charge.</li></ul>
<p>Money already spent with others for your book with your approval, such as printing, cannot be refunded. We show you the bill if you ask.</p>"""),
    ("If we cannot do the work", "<p>If we cancel your order or cannot provide the service, we refund the payment for work that has not been delivered.</p>"),
    ("Books bought from us", f"<p>If a book reaches you damaged, misprinted, or different from what you ordered, email us a photo within 7 days of delivery. We will replace it free or refund you in full. If a book arrives later than the date we gave you, you can return it for a refund, unless the delay was caused by events outside anyone&rsquo;s control. We do not take returns only because you changed your mind.</p>"),
    ("Books bought on Amazon or other stores", "<p>The store handles these orders, so please ask for a return or refund there. The store&rsquo;s own policy applies.</p>"),
    ("How refunds are paid", f"<p>Approved refunds go back to the original payment method. Time taken after approval: 7 to 10 working days. Your bank may need extra time to show the amount.</p>"),
    POLICY_COMPLAINTS,
])

PAGES["delivery.html"] = policy_page(
    "Shipping and delivery policy",
    "How NxtGen Skills and Research Press delivers publishing work, author copies and book orders.",
    "How you receive your files, services and printed books.", [
    ("Publishing services", "<p>Edited files, proofs and final files are sent by email or a download link. Nothing is shipped for these services. The schedule for your book is written in your quotation or publishing agreement.</p>"),
    ("Delays", "<p>The schedule depends on receiving your manuscript, corrections and approvals on time. If we expect a delay on our side, we will tell you and share a new date.</p>"),
    ("Author copies and direct orders", f"<ul><li><b>Areas we ship to:</b> all of India. For other countries, please ask us first.</li><li><b>Time to dispatch:</b> 3 to 5 working days after payment if the book is in stock. If copies must be printed, we tell you the date before you pay.</li><li><b>Delivery time:</b> usually 5 to 10 working days after dispatch.</li><li><b>Shipping charges:</b> depend on weight and place. We confirm them before you pay.</li></ul>"),
    ("Books bought on Amazon or other stores", "<p>The store prints, ships or delivers these books, including Kindle eBooks. Please check your order there for delivery dates.</p>"),
    ("Damaged or missing parcels", f'<p>Email {EMAIL} with your order details and, for damage, a photo. See our <a href="refunds.html">cancellation and refund policy</a>.</p>'),
    POLICY_COMPLAINTS,
])


def build():
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    (OUT / "img/logo-press.svg").write_text(LOGO_PRESS.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))
    (OUT / "img/logo-genai.svg").write_text(LOGO_AI.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))
    books4 = "".join(book_card(b) for b in BOOKS[:4])
    for path, p in PAGES.items():
        ai = p.get("ai", False)
        body = p["body"].replace("{BOOKS4}", books4)
        doc = head(p["title"], p["desc"], path, ai, p.get("schema")) + header(path, ai) + body + footer()
        (OUT / path).write_text(doc, encoding="utf-8")
    urls = "".join(f"<url><loc>{SITE_URL}/{'' if p == 'index.html' else p}</loc></url>" for p in PAGES)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print("built", len(PAGES), "pages into", OUT)


if __name__ == "__main__":
    build()
