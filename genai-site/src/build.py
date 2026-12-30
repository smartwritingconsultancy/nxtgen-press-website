#!/usr/bin/env python3
"""Builds the GenAI Smart Solutions site into ../dist. Run: python3 build.py
Contact details and the domain live in site.json. Every page shares one head, header and footer;
edit content in the PAGES section below. Anything wrapped in ph() is a visible placeholder
(fees, dates, client names, testimonials, addresses) to replace with real details before launch.
Set PREVIEW=1 in the environment to build a copy whose forms do not send."""
import hashlib
import html
import json
import os
import pathlib
import re

from courses import (BATCH_SIZE, CAREER_HOURS, CAREER_SUPPORT, CLASS_DAYS, CLASS_TIMES, COURSE_HOURS, COURSE_WEEKS, COURSES, FIRST_BATCH, NO_CODE_RULE,
                     LISTINGS_CHECKED, course_info)

import arabic  # the Arabic pages, src/arabic.py

# The Arabic text still needs an expert's review. Set to True to publish the Arabic pages and the language link.
PUBLISH_ARABIC = False

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "dist"
CFG = json.loads((HERE / "site.json").read_text())
SITE_URL = CFG["site_url"].rstrip("/")
PRESS_URL = CFG["press_url"].rstrip("/")
BRAND = "GenAI Smart Solutions"
PRESS = "NxtGen Skills and Research Press"
PARENT = "Smart Tech Solutions"  # registered business; both brands are units of it
PREVIEW = os.environ.get("PREVIEW") == "1"


def asset(path):
    """Link to a file in dist/ with a short content hash, so browsers fetch it again only when it changes."""
    return f"{path}?v={hashlib.sha256((OUT / path).read_bytes()).hexdigest()[:8]}"


def ph(text):
    """A visible placeholder that must be replaced before launch."""
    return f'<em class="ph">{text}</em>'


def esc(s):
    return html.escape(s, quote=True)


PHONE = f'<a href="tel:{CFG["phone"].replace("-", "")}">{CFG["phone_display"]}</a>'
EMAIL = f'<a href="mailto:{CFG["email"]}">{CFG["email"]}</a>'
EMAIL_TRAINING = f'<a href="mailto:{CFG["email_training"]}">{CFG["email_training"]}</a>'

ADDRESS = "49-48-12/A, NGGOs Colony, near IOCL Petrol Bunk,<br>Akkayyapalem, Visakhapatnam,<br>Andhra Pradesh - 530016"
# Partners, listed with the owner's permission (name and address only: no logo or phone number).
# These are the partners' own locations, not offices of ours, so keep them out of the schema.org data.
PARTNER = "COSS Cloud Solutions"
PARTNER_ADDRESS = "Flat No. 109, Eastern Home, C.B, Srinagar Colony, Kamala Nagar,<br>Dilsukhnagar, Hyderabad - 500060"
PARTNER2 = "Caren InfoTech And Management Pvt Ltd."
PARTNER2_ADDRESS = "Samrudhi Center, S. No. 52/1/90,<br>Nagar Road, Pune - 411014, Maharashtra"
# Industry partner, listed with its agreement (owner confirmed 2026-12-30; name only, no logo). The description comes from
# nthphase.com (checked 2026-12-30). It offers no recruitment service there, so do not suggest jobs or placement.
PARTNER3 = "NTHPHASE Software Solutions Pvt. Ltd."
PARTNER3_PLACE = "Hyderabad, Telangana"
PARTNER3_WORK = "A software engineering company working in product and mobile engineering, cloud and DevOps, data, and test automation."

LOGO = '''<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="9" fill="#2433b8"/><path d="M8 26c4-1.6 8-1.2 12 1.2 4-2.4 8-2.8 12-1.2" stroke="#fff" stroke-width="2.4" fill="none"/><g fill="#3fd8e6"><circle cx="20" cy="11" r="3"/><circle cx="11" cy="17" r="2.4"/><circle cx="29" cy="17" r="2.4"/></g><path d="M20 11 11 17M20 11l9 6M11 17l9 6 9-6M20 11v12" stroke="#fff" stroke-width="1.4" opacity=".8"/></svg>'''
WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.9 1 3.9.8a3.3 3.3 0 0 0 2.2-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.5z"/></svg>'

NAV = [
    ("index.html", "Home"), ("consulting.html", "Consultancy"), ("programmes.html", "Training"),
    ("workshops.html", "Workshops & FDPs"),
    ("about.html", "About"), ("contact.html", "Contact"),
]


def icon(d):
    return f'<div class="icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg></div>'


I = {
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    "agent": '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9 16h6"/>',
    "nodes": '<circle cx="5" cy="12" r="2.5"/><circle cx="19" cy="5" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M7.3 11 16.7 6M7.3 13l9.4 5"/>',
    "rocket": '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2M15 9l-6 6M9 15l-3-1 2-4h4M9 15l1 3 4-2v-4M20 4c-4 0-8 2-10 6l4 4c4-2 6-6 6-10z"/>',
    "code": '<path d="m8 8-5 4 5 4M16 8l5 4-5 4M14 4l-4 16"/>',
    "box": '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5M12 13v8"/>',
    "cap": '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
    "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.5 3-6 7-6s7 2.5 7 6M16 4.5a3.5 3.5 0 0 1 0 7M18 14c2.5.6 4 2.8 4 6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "flow": '<rect x="3" y="3" width="7" height="6" rx="1.5"/><rect x="14" y="15" width="7" height="6" rx="1.5"/><path d="M6.5 9v4a2 2 0 0 0 2 2H14"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "bell": '<path d="M3 18h18M5 18a7 7 0 0 1 14 0M12 11V8M10 7.5h4"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M9 15l2 2 4-4"/>',
    "food": '<path d="M6 3v6a2.5 2.5 0 0 0 5 0V3M8.5 11.5V21M17.5 21V3c-2 0-3.5 2.5-3.5 5.5s1.5 5 3.5 5"/>',
    "bed": '<path d="M3 20V5M3 16h18v4M21 16v-3a3 3 0 0 0-3-3h-8v6"/><circle cx="6.5" cy="12" r="1.5"/>',
    "megaphone": '<path d="M3 10v4h4l10 5V5L7 10zM8 14.5l1.5 6h3L11 15.5M20.5 9.5a4 4 0 0 1 0 5"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
}

# ---------------------------------------------------------------- programmes
# aud keys: eng = engineering, mgmt = management and business, noneng = arts, science, commerce
# and other non-engineering, stu = students, pro = working professionals, fac = faculty
PROGRAMMES = [
    dict(id="prompt", icon="spark", title="Prompt Engineering with Generative AI", level="Beginner to intermediate",
         aud="eng mgmt noneng stu pro fac", who="Everyone: no coding experience needed",
         blurb="Get reliable, useful results from ChatGPT, Claude, Gemini and Copilot for study, research and everyday work.",
         modules=["Generative AI and large language models, in plain words",
                  "Core and advanced prompting techniques",
                  "Prompting for research",
                  "Building small tools with an AI assistant, without writing code",
                  "AI agents and automation",
                  "Safety, ethics and security",
                  "Industry uses, hands-on labs and a mini project"],
         outcome="A tested prompt library and a mini project for your own work or subject."),
    dict(id="agentic", icon="agent", title="Agentic AI", level="Beginner to intermediate",
         aud="eng mgmt noneng stu pro fac", who="Students, faculty and professionals: no coding needed",
         blurb="Build AI agents that plan, use tools, remember context and complete multi-step tasks.",
         modules=["Agentic AI concepts, agent types and architecture",
                  "Large language models as agent brains",
                  "Planning, reasoning and breaking down tasks",
                  "Memory and context management",
                  "Connecting agents to tools and apps",
                  "Autonomous workflows with human approval",
                  "Multi-agent basics, ethics and a capstone project"],
         outcome="A working agent you can demonstrate, with its design notes."),
    dict(id="multiagent", icon="nodes", title="Multi-Agent Systems", level="Intermediate",
         aud="eng mgmt noneng stu pro fac", who="Students, IT professionals and AI practitioners: no coding needed",
         blurb="Design systems where several specialised agents work together, and make them dependable enough for real use.",
         modules=["Agent architectures, planning, tools and memory",
                  "Communication and collaboration between agents",
                  "CrewAI in its visual editor, with demonstrations of Microsoft Agent Framework and LangGraph",
                  "Multi-agent RAG, knowledge systems and MCP",
                  "Automation for business processes",
                  "Security, evaluation and publishing",
                  "Industry capstone project"],
         outcome="A multi-agent project for your portfolio or your team."),
    dict(id="fde", icon="rocket", title="Forward Deployed Engineering", level="Intermediate",
         aud="eng mgmt noneng stu pro fac", who="Developers, consultants and graduates: no coding needed",
         blurb="Learn the role that takes AI from demo to working system inside a client's business, sitting with the users who need it.",
         modules=["Customer discovery, solution design and planning",
                  "Connecting apps and data without code",
                  "Applied AI and document search (RAG)",
                  "Tools and workflow automation with human approval",
                  "Customer demos, feedback and acceptance testing",
                  "Release, security and reliability",
                  "Capstone: from customer need to handover"],
         outcome="A working first version (MVP) of a customer solution and a delivery portfolio."),
    dict(id="aieng", icon="code", title="AI Engineering", level="Intermediate",
         aud="eng mgmt noneng stu pro fac", who="Students, faculty and professionals: no coding needed",
         blurb="Learn how modern AI applications are designed, built, tested and run, and build your own with visual tools.",
         modules=["Working with hosted and open-weight models",
                  "Prompt engineering and structured outputs",
                  "Embeddings, vector databases and RAG",
                  "Connecting tools and building a simple app",
                  "Evaluation, and when to fine-tune",
                  "Publishing, monitoring and cost (LLMOps)",
                  "Security, and a published capstone"],
         outcome="A published AI application with tests and monitoring."),
    dict(id="product", icon="box", title="AI Product Development", level="Beginner to intermediate",
         aud="eng mgmt noneng stu pro fac", who="Students, faculty, entrepreneurs and future product managers: no coding needed",
         blurb="Turn AI ideas into products people use: find the right problem, build a working first version, test it and plan the business.",
         modules=["Finding and checking a user problem",
                  "Product architecture and user experience",
                  "Adding generative AI features without code",
                  "Building a first version (MVP) in a no-code tool",
                  "Workflow automation, testing and evaluation",
                  "Publishing, analytics and business models",
                  "Capstone product demonstration and pitch"],
         outcome="A working AI product (MVP), its evaluation report and a pitch."),
]

AUD_LABEL = [("", "All"), ("eng", "Engineering"), ("mgmt", "Management"), ("noneng", "Non-engineering"),
             ("stu", "Students"), ("pro", "Working professionals"), ("fac", "Faculty")]


def programme_card(p, link=True):
    tags = "".join(f'<span class="tag">{t}</span>' for t in [p["level"]])
    mods = "".join(f"<li>{m}</li>" for m in p["modules"])
    return f'''<article class="card prog" id="{p["id"]}" data-aud="{p["aud"]}">
{icon(I[p["icon"]])}<h3>{p["title"]}</h3>
<div class="meta">{tags}</div>
<p>{p["blurb"]}</p>
<p class="k"><b>For:</b> {p["who"]}</p>
<details><summary>What you will learn</summary><ul class="tick">{mods}</ul><p><b>You leave with:</b> {p["outcome"]}</p></details>
<p><a href="{COURSES[p["id"]]["page"]}"><b>Full {p["title"]} course and jobs</b></a></p>
<div class="foot"><p><b>{course_info(COURSES[p["id"]])["length"]}, live online</b>, plus {CAREER_HOURS} hours of career support</p><a class="btn alt" href="contact.html?topic=training&amp;programme={p["id"]}">Enquire</a></div>
</article>'''


def programme_teaser(p):
    return f'''<a class="card" href="{COURSES[p["id"]]["page"]}" style="text-decoration:none;color:inherit">
{icon(I[p["icon"]])}<h3>{p["title"]}</h3><p class="k">{p["level"]}</p><p>{p["blurb"]}</p><span class="more" style="color:var(--brand)">See course and jobs</span></a>'''


# ---------------------------------------------------------------- shared parts
def org_schema():
    return {
        "@type": "Organization", "@id": SITE_URL + "/#org", "name": BRAND, "url": SITE_URL + "/",
        "logo": SITE_URL + "/img/logo-genai.svg",
        "description": "AI consultancy support and training in prompt engineering, agentic AI, multi-agent systems, AI engineering, forward deployed engineering and AI product development, with workshops and faculty development programmes for colleges and companies in India, the UAE and abroad.",
        "email": CFG["email"], "telephone": CFG["phone"],
        "areaServed": [{"@type": "Country", "name": "India"}, {"@type": "Country", "name": "United Arab Emirates"}, "Worldwide"],
        "knowsAbout": ["Generative AI", "Prompt engineering", "Agentic AI", "Multi-agent systems", "AI engineering", "Forward deployed engineering", "AI product development"],
        "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "telephone": CFG["phone"], "email": CFG["email"], "areaServed": ["IN", "AE"], "availableLanguage": ["English"]},
        "address": {"@type": "PostalAddress", "streetAddress": "49-48-12/A, NGGOs Colony, near IOCL Petrol Bunk, Akkayyapalem", "addressLocality": "Visakhapatnam", "addressRegion": "Andhra Pradesh", "postalCode": "530016", "addressCountry": "IN"},
        "parentOrganization": {"@type": "Organization", "name": PARENT},
    }


def head(title, desc, path, extra=None, image=None, noindex=False, lang="en"):
    url = SITE_URL + "/" + ("" if path == "index.html" else path)
    full = title if path == "index.html" else f"{title} | {BRAND}"
    graph = [org_schema()] + (extra or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    forms = ' data-forms="preview"' if PREVIEW else ""
    more = f'\n<meta property="og:image" content="{SITE_URL}/{image}">' if image else ""
    if noindex:
        more += '\n<meta name="robots" content="noindex">'
    skip = "Skip to content"
    fonts = "family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;700"
    if lang == "ar":
        skip = "انتقل إلى المحتوى"
        fonts = "family=IBM+Plex+Sans+Arabic:wght@400;500;600;700"
    pair = next(((e, a) for e, a in arabic.PAIRS.items() if path in (e, a)), None)
    if pair and PUBLISH_ARABIC:
        more += "".join(f'\n<link rel="alternate" hreflang="{code}" href="{SITE_URL}/{"" if f == "index.html" else f}">' for code, f in zip(("en", "ar"), pair))
    return f'''<!DOCTYPE html>
<html lang="{lang}"{' dir="rtl"' if lang == "ar" else ""}{forms} data-wa="{CFG["whatsapp"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="claude:search" content="Website for GenAI Smart Solutions, an AI consultancy and training company. Visitors compare AI training programmes by audience, read about workshops and faculty development programmes for colleges and companies in India and the UAE, and send an enquiry. Deep blue pages with a faint cyan grid and network illustrations.">
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">{more}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121a66">
<link rel="icon" href="img/logo-genai.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<link rel="stylesheet" href="{asset("css/style.css")}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{skip}</a>
'''


def header(path):
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{h}"{cur if h == path else ""}>{t}</a>' for h, t in NAV)
    lang = f'<a class="lang" href="{arabic.PAIRS.get(path, "ar.html")}" lang="ar" hreflang="ar" dir="rtl">العربية</a>\n' if PUBLISH_ARABIC else ""
    return f'''<header class="top"><div class="wrap">
<a class="logo" href="index.html">{LOGO}<span>{BRAND}<small>AI consultancy &amp; training</small></span></a>
{lang}<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" class="nav" aria-label="Main">{links}<a class="cta" href="contact.html?topic=workshop">Book a session</a></nav>
</div></header>
<main id="main">
'''


def footer():
    progs = "".join(f'<li><a href="{COURSES[p["id"]]["page"]}">{p["title"]}</a></li>' for p in PROGRAMMES)
    return f'''</main>
<footer class="band foot-site"><div class="wrap">
<div class="cols">
<div>
<a class="logo" href="index.html">{LOGO}<span>{BRAND}<small>AI consultancy &amp; training</small></span></a>
<p style="margin-top:14px">AI consultancy support and practical training for colleges, companies and professionals in India, the UAE and beyond.</p>
<p>{PHONE}<br>{EMAIL}</p>
</div>
<div><h2>Programmes</h2><ul>{progs}</ul></div>
<div><h2>Consultancy &amp; events</h2><ul><li><a href="workshops.html#colleges">Engineering colleges</a></li><li><a href="workshops.html#fdp">Faculty development programmes</a></li><li><a href="workshops.html#corporate">Corporate training</a></li><li><a href="workshops.html#manpower">Trainer &amp; manpower support</a></li><li><a href="workshops.html#hospitality">AI for hospitality</a></li><li><a href="consulting.html">AI consultancy support</a></li><li><a href="agent-starter-kit.html">Free Agent Starter Kit</a></li><li><a href="join.html">Join our expert team</a></li><li><a href="partner-with-us.html">Partner with us</a></li></ul></div>
<div>
<h2>Newsletter</h2>
<p>New programmes, open workshops and practical AI tips, about once a month.</p>
<form name="newsletter" method="POST" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you for subscribing.">
<input type="hidden" name="form-name" value="newsletter">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<div class="news"><input id="nl-email" name="email" type="email" required placeholder="Your email" autocomplete="email" aria-label="Your email"><button class="btn" type="submit">Subscribe</button></div>
<p class="msg" role="status" tabindex="-1"></p>
</form>
</div>
</div>
<div class="base"><span>&copy; <span id="year">2026</span> {BRAND}. A unit of {PARENT}. Sister brand: <a href="{PRESS_URL}/">{PRESS}</a>.</span><span><a href="contact.html">Contact</a> &middot; <a href="privacy.html">Privacy</a> &middot; <a href="terms.html">Terms</a> &middot; <a href="refunds.html">Refunds</a> &middot; <a href="delivery.html">Delivery</a></span></div>
</div></footer>
<a class="wa-float" href="contact.html#whatsapp" data-wa="Hello GenAI Smart Solutions, I have an enquiry." aria-label="Message us on WhatsApp">{WA_ICON}</a>
<script src="{asset("js/main.js")}" defer></script>
</body>
</html>
'''


def page_title(eyebrow, title, lede, crumb):
    return f'''<section class="band ptitle"><div class="wrap">
<p class="crumbs"><a href="index.html">Home</a> / {crumb}</p>
<p class="eyebrow">{eyebrow}</p>
<h1>{title}</h1>
<p class="lede">{lede}</p>
</div></section>
'''


def cta(title, text, wa_text, topic="workshop", label="Send an enquiry"):
    return f'''<section class="band deep"><div class="wrap row" style="justify-content:space-between">
<div><h2 style="margin:0">{title}</h2><p class="lede" style="margin:8px 0 0">{text}</p></div>
<div class="row"><a class="btn" href="contact.html?topic={topic}">{label}</a><a class="btn alt" href="contact.html#whatsapp" data-wa="{esc(wa_text)}">WhatsApp us</a></div>
</div></section>
'''


HERO_ART = '''<svg viewBox="0 0 560 460" role="img" aria-labelledby="hero-t"><title id="hero-t">An orchestrator agent at the centre, connected to specialist agents for research, code, data and review, with a person approving the result</title>
<defs><radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#3fd8e6" stop-opacity=".35"/><stop offset="1" stop-color="#3fd8e6" stop-opacity="0"/></radialGradient></defs>
<circle cx="280" cy="220" r="200" fill="url(#glow)"/>
<g stroke="#7fe6f0" stroke-width="2" fill="none" opacity=".8" stroke-dasharray="6 6">
<path d="M280 220 120 100M280 220 440 100M280 220 110 330M280 220 450 330M280 220v170"/></g>
<g font-family="Space Grotesk,Inter,sans-serif" font-size="15" font-weight="700" text-anchor="middle">
<g><rect x="50" y="68" width="140" height="64" rx="14" fill="#1d2a9e" stroke="#3fd8e6"/><text x="120" y="98" fill="#fff">Research</text><text x="120" y="117" fill="#9feaf2" font-size="12" font-weight="500">agent</text></g>
<g><rect x="370" y="68" width="140" height="64" rx="14" fill="#1d2a9e" stroke="#3fd8e6"/><text x="440" y="98" fill="#fff">Code</text><text x="440" y="117" fill="#9feaf2" font-size="12" font-weight="500">agent</text></g>
<g><rect x="40" y="298" width="140" height="64" rx="14" fill="#1d2a9e" stroke="#3fd8e6"/><text x="110" y="328" fill="#fff">Data</text><text x="110" y="347" fill="#9feaf2" font-size="12" font-weight="500">agent</text></g>
<g><rect x="380" y="298" width="140" height="64" rx="14" fill="#1d2a9e" stroke="#3fd8e6"/><text x="450" y="328" fill="#fff">Review</text><text x="450" y="347" fill="#9feaf2" font-size="12" font-weight="500">agent</text></g>
<circle cx="280" cy="220" r="62" fill="#3fd8e6"/><circle cx="280" cy="220" r="50" fill="#121a66"/>
<text x="280" y="216" fill="#fff" font-size="16">Orchestrator</text><text x="280" y="236" fill="#9feaf2" font-size="12" font-weight="500">plans &amp; delegates</text>
<g><rect x="215" y="390" width="130" height="50" rx="25" fill="#fff"/><circle cx="244" cy="415" r="11" fill="#2433b8"/><path d="m239 415 4 4 7-8" stroke="#fff" stroke-width="2.4" fill="none"/><text x="296" y="420" fill="#121a66" font-size="14">You approve</text></g>
</g></svg>'''

PAGES = {}

# Consultancy services, shown on the home page (first four) and the consultancy page (all)
services = [
    ("target", "AI strategy and readiness", "Find where AI can help, check data and skills, and build a practical roadmap."),
    ("spark", "Use-case discovery", "Workshops with your teams to list, score and choose AI use cases worth building."),
    ("rocket", "Prototypes and proofs of concept", "Working prototypes in weeks, built on your own data and tools."),
    ("flow", "Agentic workflow automation", "AI agents and multi-agent systems that automate multi-step work, with human checks."),
    ("box", "AI product development", "From idea to launch: product design, building, evaluation and improvement."),
    ("users", "Forward deployed engineers", "Engineers who work alongside your team to deploy AI into real systems."),
    ("chat", "Chatbots and knowledge assistants", "Assistants that answer from your documents, policies or course material."),
    ("shield", "Responsible AI and governance", "Policies, risk checks and guidelines for safe and fair use of AI."),
]
# Start-up support, websites, marketing and content: shown under the AI services on the consultancy page
digital_services = [
    ("rocket", "Start-up planning and support", "For AI start-ups and other new companies: testing the idea, a business plan, choosing AI tools, a first version of the product, and website and marketing setup."),
    ("code", "Website design and maintenance", "Websites for companies and institutes, designed, built and kept up to date."),
    ("megaphone", "Marketing strategies with AI agents", "Marketing plans for companies and institutes, with AI agents helping to carry them out."),
    ("cap", "Lab manuals and training content", "Lab manuals, slides, exercises and course material prepared for your programme."),
    ("spark", "Social media content and AI videos", "Posts, graphics and AI-made videos for your social media pages."),
    ("chart", "Social media follower growth", "Organic growth on LinkedIn, Instagram, Facebook, YouTube and other platforms, through regular content and engagement."),
]

# ---------------------------------------------------------------- open roles
# Shown in the sliding strip on the home page, on the Join page, and on one page each (job-<slug>.html).
# To close a role, delete it here, remove its line from dist/_redirects, delete its page from dist and rebuild.
PREFERRED = "Corporate training experience. Tell us in the form which corporate trainings you have handled"
WORK_WHERE = "India, the UAE, other countries or online, depending on the assignment"
ROLES = [
    dict(id="trainer", slug="corporate-trainer", icon="brief", title="Corporate trainer",
         blurb="Leads training for company teams on generative AI, agents and AI engineering.",
         duties=["Lead training for company teams, on site or online", "Teach generative AI, AI agents and AI engineering through hands-on exercises", "Adjust the examples to each company's work"],
         qual="Bachelor's or master's degree in engineering, computer science or a related field",
         exp="4 to 5 years in corporate training, AI or software"),
    dict(id="resource", slug="fdp-resource-person", icon="cap", title="Resource person for FDPs and workshops",
         blurb="Leads sessions at engineering colleges and universities, on campus or online.",
         duties=["Lead sessions for students and faculty at colleges and universities", "Run hands-on labs during workshops and faculty development programmes", "Answer participants' questions during the programme"],
         qual="PhD or M.Tech, or strong industry experience in AI",
         exp="4 to 5 years in AI, teaching or training"),
    dict(id="mentor", slug="lab-project-mentor", icon="users", title="Lab and project mentor",
         blurb="Supports participants in hands-on labs, capstone projects and hackathons.",
         duties=["Help participants during hands-on labs", "Guide teams through capstone projects", "Support teams at hackathons"],
         qual="Practical skills in Python and AI tools",
         exp="4 to 5 years in AI, software or project mentoring"),
    dict(id="consultant", slug="ai-consultant", icon="target", title="AI consultant",
         blurb="Advises clients on AI strategy and use cases, and helps scope projects.",
         duties=["Advise clients on where AI can help their organisation", "Help clients choose AI use cases", "Scope projects with the client's team"],
         qual="Bachelor's or master's degree in engineering, computer science, management or a related field",
         exp="4 to 5 years delivering AI or data projects for organisations"),
    dict(id="fde", slug="forward-deployed-engineer", icon="rocket", title="Forward deployed engineer",
         blurb="Builds and deploys AI solutions alongside client teams, on site or remotely.",
         duties=["Build AI solutions alongside the client's team", "Connect them to the client's systems and data", "Deploy them, on site or remotely"],
         qual="Bachelor's degree in engineering or computer science, or equivalent practical skills",
         exp="4 to 5 years in software or AI engineering, including building LLM, RAG or agent applications"),
]


def job_page(r):
    return f"job-{r['slug']}.html"


def jobs_strip():
    """Sliding strip of open roles at the top of the home page. The list is repeated so the loop has no gap;
    only the first copy is read by screen readers and reachable by keyboard."""
    def items(copy):
        extra = ' aria-hidden="true" hidden' if copy else ""
        tab = ' tabindex="-1"' if copy else ""
        return f'<ul{extra}>' + "".join(
            f'<li><a href="{job_page(r)}"{tab}><b>{r["title"]}</b><span>View role and apply</span></a></li>' for r in ROLES) + f'<li><a class="partner" href="partner-with-us.html"{tab}><b>Training institutes and consultancies</b><span>Partner with us</span></a></li></ul>'
    return f'''<section class="jobs" aria-label="Open roles and partnerships">
<div class="jobs-head"><b>We are inviting</b><button type="button" class="jobs-pause" hidden>Pause</button></div>
<div class="jobs-view"><div class="jobs-track">{"".join(items(n) for n in range(4))}</div></div>
</section>
'''


# ---------------------------------------------------------------- home
faq_home = [
    ("What does your AI consultancy support include?", "We help you choose the right AI use cases, build prototypes, automate work with AI agents, develop AI products and set up responsible-use policies. Support can be a short advisory session, a defined project, ongoing monthly support or engineers on site."),
    ("Do participants need to know coding?", "No. All six courses are for people with no coding experience. You work with visual tools, ready-made templates and AI assistants. Some jobs, such as AI engineer, also ask for programming, and each course page says which ones."),
    ("Can you train our faculty or staff at our location?", "Yes. We run sessions on campus, at your office, online or in a hybrid format, in India, the UAE and other countries. Tell us your location and dates in the enquiry form."),
    ("Can a programme be changed to suit our group?", "Yes. We adjust the depth, examples and duration to your audience, for example engineering students, MBA students, faculty or a corporate team."),
    ("Do you provide trainers for events that we organise?", "Yes. We can provide resource persons, hands-on lab mentors and session coordinators for your workshops, FDPs, bootcamps and hackathons."),
]
faq_schema = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_home]}
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq_home)

PAGES["index.html"] = dict(
    title="GenAI Smart Solutions | AI consultancy and training in India and the UAE",
    desc="AI consultancy support and hands-on training in prompt engineering, agentic AI, multi-agent systems, AI engineering and AI product development, with workshops and FDPs for colleges and companies in India, Dubai and abroad.",
    extra=[faq_schema],
    body=jobs_strip() + f'''<section class="band hero-band"><div class="wrap hero">
<div>
<p class="eyebrow">AI consultancy &amp; training</p>
<h1>AI consultancy and training, from first prompt to multi-agent systems</h1>
<p class="lede">Consultancy support to plan, build and run AI solutions, and hands-on training for students, faculty, professionals and companies, in India, the UAE and beyond.</p>
<ul class="chips" aria-label="Topics"><li>Prompt engineering</li><li>Agentic AI</li><li>Multi-agent systems</li><li>AI engineering</li><li>Forward deployed engineering</li><li>AI product development</li></ul>
<div class="row"><a class="btn" href="contact.html?topic=consulting">Get consultancy support</a><a class="btn alt" href="contact.html?topic=workshop">Book a workshop or FDP</a></div>
</div>
<div class="art">{HERO_ART}</div>
</div></section>

<section class="band" style="padding-block:0"><div class="wrap strip">
<div><b>For every background</b><span>Engineering, management and non-engineering learners</span></div>
<div><b>Students to leaders</b><span>Students, faculty, professionals and executives</span></div>
<div><b>Any format</b><span>Workshops, FDPs, bootcamps, corporate and online</span></div>
<div><b>India, UAE and abroad</b><span>On campus, on site, online or hybrid</span></div>
</div></section>

<section class="band tint" id="consultancy"><div class="wrap">
<p class="eyebrow">Consultancy support</p>
<h2>AI consultancy for companies, colleges and start-ups</h2>
<p class="lede">From the first idea to a working system: we advise, build alongside your team and support you after launch.</p>
<div class="grid four">{"".join(f'<div class="card">{icon(I[i])}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in services[:4])}</div>
<div class="row" style="margin-top:24px"><a class="btn" href="contact.html?topic=consulting">Book a discovery call</a><a class="btn alt" href="consulting.html">All consultancy services</a></div>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">Training programmes</p>
<h2>Six programmes, from basics to production AI</h2>
<p class="lede">Each one is hands-on, built around real tasks, and adjusted to the group in the room.</p>
<div class="grid three">{"".join(programme_teaser(p) for p in PROGRAMMES)}</div>
<p style="margin-top:24px"><a class="btn alt" href="programmes.html">Compare programmes by audience</a></p>
</div></section>

<section class="band deep" id="starter-kit"><div class="wrap kit">
<div>
<p class="eyebrow">Free download</p>
<h2>Agent Starter Kit: build your first AI agent with Claude</h2>
<p class="lede">9 short, practical guides by Dr. Ramesh Rudrapati, for developers, testers and anyone moving into an AI role.</p>
<ul class="tick"><li>Your first agent in about 30 lines of Python</li><li>Chatbot, workflow or agent: how to choose</li><li>A 30-day learning roadmap</li></ul>
<a class="btn" href="agent-starter-kit.html">Get the free kit</a>
</div>
<a class="kit-cover" href="agent-starter-kit.html" tabindex="-1" aria-hidden="true"><img src="img/agent-starter-kit-cover.jpg" width="794" height="1123" alt="" loading="lazy"></a>
</div></section>

<section class="band tint"><div class="wrap">
<p class="eyebrow">Who we work with</p>
<h2>Training that fits the learner</h2>
<div class="grid four">
<div class="card">{icon(I["cap"])}<h3>Engineering colleges</h3><p>Student workshops, FDPs and short-term training programmes, with hands-on labs and capstone projects.</p><a class="more" href="workshops.html#colleges">For colleges</a></div>
<div class="card">{icon(I["brief"])}<h3>Companies</h3><p>In-house training for engineering, product and business teams, plus AI briefings for leaders.</p><a class="more" href="workshops.html#corporate">For companies</a></div>
<div class="card">{icon(I["users"])}<h3>Management and non-engineering</h3><p>MBA, commerce, arts and science learners use AI well without writing code.</p><a class="more" href="programmes.html">Find a programme</a></div>
<div class="card">{icon(I["target"])}<h3>Working professionals</h3><p>Evening online classes to move into AI engineering, FDE and AI product roles.</p><a class="more" href="programmes.html">Find a programme</a></div>
</div>
</div></section>

<section class="band deep"><div class="wrap">
<p class="eyebrow">What we do</p>
<h2>Three ways we help</h2>
<div class="grid">
<div class="card">{icon(I["cap"])}<h3>Training</h3><p>Structured programmes in generative AI, agents and AI engineering for individuals and groups.</p><a class="more" href="programmes.html">Programmes</a></div>
<div class="card">{icon(I["users"])}<h3>Workshops, FDPs and trainer support</h3><p>We plan and run events at colleges and companies, or provide resource persons and lab mentors for yours.</p><a class="more" href="workshops.html">Workshops &amp; FDPs</a></div>
<div class="card">{icon(I["flow"])}<h3>Consultancy support</h3><p>AI strategy, use-case discovery, prototypes, agent workflows and AI product development for your organisation.</p><a class="more" href="consulting.html">Consultancy</a></div>
</div>
</div></section>

<section class="band tint"><div class="wrap">
<p class="eyebrow">How it works</p>
<h2>From enquiry to session</h2>
<ol class="steps">
<li><b>Tell us your needs</b>Audience, topic, dates, location and group size.</li>
<li><b>Get a plan</b>We send an agenda, format and quote for your group.</li>
<li><b>We deliver</b>Hands-on sessions with labs, examples and practice tasks.</li>
<li><b>Follow-up</b>Materials, project review and certificates as agreed.</li>
</ol>
</div></section>

<section class="band"><div class="wrap faq" style="max-width:860px">
<h2>Common questions</h2>
{faq_html}
</div></section>
''' + cta("Bring AI training to your campus or company", "Tell us your audience and dates, and we will plan a session that fits.", "Hello GenAI Smart Solutions, I would like to plan an AI training session."),
)

# ---------------------------------------------------------------- programmes
AUD_COLS = [("eng", "Engineering"), ("mgmt", "Management"), ("noneng", "Non-engineering"), ("stu", "Students"), ("pro", "Professionals"), ("fac", "Faculty")]
rows = "".join(
    f'<tr><th scope="row"><a href="#{p["id"]}">{p["title"]}</a></th>' + "".join(
        f'<td class="y">Yes</td>' if k in p["aud"].split() else '<td>&ndash;</td>' for k, _ in AUD_COLS) + "</tr>"
    for p in PROGRAMMES)
matrix = f'''<div class="tablewrap"><table><caption class="sr">Which programme suits which audience</caption>
<thead><tr><th scope="col">Programme</th>{"".join(f'<th scope="col">{t}</th>' for _, t in AUD_COLS)}</tr></thead><tbody>{rows}</tbody></table></div>'''
filter_btns = "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if not k else "false"}">{t}</button>' for k, t in AUD_LABEL)
course_schema = [{"@type": "Course", "name": p["title"], "description": p["blurb"], "url": f'{SITE_URL}/{COURSES[p["id"]]["page"]}',
                  "provider": {"@id": SITE_URL + "/#org"}, "educationalLevel": p["level"], "inLanguage": "en",
                  "teaches": p["modules"]} for p in PROGRAMMES]
formats = [
    ("Online course", f"{COURSE_HOURS} hours over {COURSE_WEEKS} weeks, or 45 class days for Forward Deployed Engineering: 1 hour a day, {CLASS_DAYS}, plus {CAREER_HOURS} hours of career support."),
    ("Workshop", "1 or 2 days of hands-on sessions on one topic."),
    ("Faculty development programme", "Usually 5 days, with labs, a project and certificates."),
    ("Bootcamp", "Several weeks, ending in a capstone project."),
    ("Corporate training", "In-house, built around your team's tools and work."),
    ]
JOBS_NOTE = f"The experience levels come from a small sample of public job listings, mostly in India, checked in {LISTINGS_CHECKED}. Requirements differ between employers and change often. Our courses do not teach programming. The courses and career support help you prepare. We do not promise a job, a salary or a placement."


def job_names(jobs):
    return "<br>".join(t for t, _ in jobs)


jobs_table = f'''<div class="tablewrap" tabindex="0" role="region" aria-label="Courses and jobs"><table><caption class="sr">Jobs each course can help you prepare for</caption>
<thead><tr><th scope="col">Course</th><th scope="col">Roles to aim for first</th><th scope="col">Roles that need more experience or programming</th></tr></thead><tbody>{"".join(
    f'<tr><th scope="row"><a href="{COURSES[p["id"]]["page"]}">{p["title"]}</a></th><td>{job_names(COURSES[p["id"]]["first"])}</td><td>{job_names(COURSES[p["id"]]["later"])}</td></tr>' for p in PROGRAMMES)}</tbody></table></div>'''
# Course refund rule set by the owner on 24 December 2026.
REFUND_RULE = "Full refund if you cancel before the first class. No refund after classes start."
course_fee_rows = "".join('<tr><th scope="row"><a href="{}">{}</a></th><td>{}</td><td>{}</td><td>{}</td></tr>'.format(
    COURSES[p["id"]]["page"], p["title"], n["length"], n["india"], n["abroad"]) for p in PROGRAMMES for n in [course_info(COURSES[p["id"]])])
PAGES["programmes.html"] = dict(
    title="AI training programmes", extra=course_schema,
    desc="Training in prompt engineering with generative AI, agentic AI, multi-agent systems, forward deployed engineering, AI engineering and AI product development, for students, faculty and professionals.",
    body=page_title("Programmes", "AI training programmes", "Hands-on programmes for engineering, management and non-engineering learners, from students to senior professionals.", "Programmes") + f'''
<section class="band"><div class="wrap">
<h2 class="sr">Filter by audience</h2>
<div class="filter" role="group" aria-label="Show programmes for">{filter_btns}</div>
<p class="note" id="prog-count" role="status">Showing {len(PROGRAMMES)} programmes</p>
<div class="grid two">{"".join(programme_card(p) for p in PROGRAMMES)}</div>
</div></section>

<section class="band tint"><div class="wrap">
<h2>Which programme is right for you?</h2>
<p class="lede">A quick guide. Every programme can be adjusted for your group.</p>
{matrix}
</div></section>

<section class="band" id="jobs"><div class="wrap">
<h2>Courses and the jobs you can prepare for</h2>
<p class="lede">Choose a course by the work you would like to do. All six courses need no coding, but some of these jobs do, and each course page says which. Employers also look at your degree, projects and experience.</p>
{jobs_table}
<p class="note" style="margin-top:14px">{JOBS_NOTE}</p>
</div></section>

<section class="band tint"><div class="wrap">
<h2>Ways to take a programme</h2>
<div class="grid">{"".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in formats)}</div>
<div class="tablewrap" id="course-fees" tabindex="0" role="region" aria-label="Online course fees" style="margin-top:28px"><table><caption class="sr">Online course fee per student</caption>
<thead><tr><th scope="col">Online course</th><th scope="col">Length</th><th scope="col">Fee per student in India</th><th scope="col">Fee per student outside India</th></tr></thead><tbody>{course_fee_rows}</tbody></table></div>
<p class="note" style="margin-top:14px"><b>{REFUND_RULE}</b> <a href="refunds.html#courses">See the refund policy</a>. Small batches of up to {BATCH_SIZE} students, {CLASS_DAYS}, in the evening: {CLASS_TIMES}. First batches: {FIRST_BATCH[0].lower() + FIRST_BATCH[1:]}. Prompt Engineering starts first, at 9 to 10 pm: free demo class on Saturday, 2 January 2027, and regular classes from Monday, 4 January 2027. For the other courses, <a href="contact.html?topic=training">ask us for the exact date</a>. For groups at colleges and companies, <a href="workshops.html#fees">see workshop fees</a>.</p>
</div></section>
''' + cta("Not sure where to start?", "Tell us about your group and goals, and we will suggest a programme.", "Hello GenAI Smart Solutions, please suggest an AI programme for our group."),
)

# ---------------------------------------------------------------- workshop fees
# Fee per group: (length, colleges in India, companies in India, other countries).
# Set by the owner on 26 Dec 2026: companies in India Rs 25,000 a day, colleges Rs 15,000 to 25,000 a day.
# All are negotiable; the written quotation gives the final fee.
WORKSHOP_FEES = [
    ("Half day (3 hours)", "₹7,500 to ₹12,500", "On request", "$500 to $1,000"),
    ("1 day", "₹15,000 to ₹25,000", "₹25,000", "$1,200 to $2,500"),
    ("2 days", "₹30,000 to ₹50,000", "₹50,000", "$2,200 to $4,500"),
    ("3 days", "₹45,000 to ₹75,000", "₹75,000", "$3,200 to $6,500"),
    ("5 days (FDP)", "₹75,000 to ₹1,25,000", "₹1,25,000", "$5,000 to $10,000"),
    ("Bootcamp (several weeks)", "By quotation", "By quotation", "By quotation"),
]
fee_rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in WORKSHOP_FEES)
FEES_SECTION = f'''
<section class="band" id="fees"><div class="wrap">
<p class="eyebrow">Fees</p>
<h2>Workshop fees by number of days</h2>
<p class="lede">These fees are for the whole group, not per person, and can be discussed. On a phone, swipe the table sideways to see every column.</p>
<div class="tablewrap" tabindex="0" role="region" aria-label="Workshop fees by number of days"><table><caption class="sr">Workshop fees by number of days and type of group</caption>
<thead><tr><th scope="col">Length</th><th scope="col">Colleges in India<br>(up to 60 people)</th><th scope="col">Companies in India<br>(up to 25 people)</th><th scope="col">Other countries<br>(up to 25 people)</th></tr></thead><tbody>{fee_rows}</tbody></table></div>
<div class="grid two" style="margin-top:20px">
<div class="card"><h3>What changes the fee</h3><ul class="tick"><li>Number of days and hours per day</li><li>Number of participants and lab mentors</li><li>Topic and level, from beginner to advanced</li><li>Online or at your campus or office</li></ul></div>
<div class="card"><h3>Good to know</h3><ul class="tick"><li>Travel and stay for on-site sessions are extra and paid by the host</li><li>Larger groups are welcome and are quoted separately</li><li>We confirm the final fee in a written quotation before you pay</li></ul><p style="margin-bottom:0"><a class="btn" href="contact.html?topic=workshop">Ask for a quotation</a></p></div>
</div>
</div></section>
'''

# ---------------------------------------------------------------- AI for hospitality (section on the workshops page)
# A new service: no client names, results or testimonials until there are real ones.
HOSPITALITY_TEAMS = [
    ("bell", "Front office", "Reply to guest emails and WhatsApp messages, in several languages."),
    ("calendar", "Reservations and sales", "Write quotes, group proposals and follow-ups."),
    ("food", "Food and beverage", "Write menu descriptions, event plans and upselling scripts."),
    ("bed", "Housekeeping", "Make checklists, shift notes and training guides."),
    ("megaphone", "Marketing", "Create posts and offers, and reply to online reviews."),
    ("chart", "Managers", "Summarise guest feedback and reports, and plan AI agents."),
]
HOSPITALITY_FORMATS = [
    ("2 hours", "Leaders&rsquo; briefing", "Where AI helps in your business, the costs and the risks."),
    ("1 day", "Hands-on workshop", "All departments together, working on your own property&rsquo;s examples."),
    ("4 weeks", "Team programme", "Weekly sessions that end with one working AI assistant, such as a guest-enquiry helper."),
]
HOSPITALITY_SECTION = f'''
<section class="band deep" id="hospitality"><div class="wrap">
<div class="grid two" style="align-items:center;margin-bottom:28px">
<div>
<p class="eyebrow">For hotels, resorts and restaurants</p>
<h2>AI for hospitality</h2>
<p class="lede">Better service, less paperwork. Hands-on AI training for hotels, resorts, restaurants, travel companies and hotel management colleges. No coding needed.</p>
<div class="row"><a class="btn" href="contact.html?topic=hospitality">Book a pilot workshop</a><a class="btn alt" href="downloads/ai-for-hospitality-brochure.pdf" download>Download the brochure (PDF)</a></div>
</div>
<img class="shot" src="img/ai-for-hospitality.jpg" width="898" height="674" alt="Illustration of a hotel at night with a network of connected points above it" loading="lazy">
</div>
<h3>What each team learns to do with AI</h3>
<div class="grid">{"".join(f'<div class="card">{icon(I[i])}<h4>{t}</h4><p>{d}</p></div>' for i, t, d in HOSPITALITY_TEAMS)}</div>
<h3 style="margin-top:32px">Choose your format</h3>
<div class="grid">{"".join(f'<div class="card"><p class="big">{n}</p><h4>{t}</h4><p>{d}</p></div>' for n, t, d in HOSPITALITY_FORMATS)}</div>
<p style="margin-top:20px"><b>Guest data comes first.</b> Staff learn never to paste passport, card or phone details into AI tools, and to check every AI reply before it goes out.</p>
<p style="margin-bottom:0">At your property, online or hybrid. The price depends on your team size and format, and we confirm it in a written quotation.</p>
</div></section>
'''

# ---------------------------------------------------------------- course pages (content in courses.py)
def ticks(items):
    return '<ul class="tick">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def job_list(jobs):
    return '<dl class="joblist">' + "".join(f"<dt>{t}</dt><dd>{d}</dd>" for t, d in jobs) + "</dl>"


# Set by the owner on 28 December 2026: the full 30-hour course in 5 days is not sold at the day-rate workshop fee.
FIVE_DAY_PRICE = "Price on request"
HOW_TO_PAY = "Send an enquiry to reserve a seat. We will share the payment details with you directly."
CERTIFICATE_RULE = "You receive a completion certificate when you finish the course and attend at least 80% of the sessions."


def fee_covers(n):
    return f'{n["hours"]} hours of live classes, {CAREER_HOURS} hours of career support, session recordings and a completion certificate'


def course_facts(n):
    return [
        ("Batch size", f"Small batches, up to {BATCH_SIZE} students"),
        ("Class days", CLASS_DAYS),
        ("Class time", n["class_time"]),
        ("Length", f'{n["hours"]} hours, 1 hour a day: {n["weeks"]}'),
        ("Recordings", "Every session is recorded for the students of the batch"),
    ]


def plan_text(c, n):
    if n["per_day"]:
        return f'{len(c["modules"])} modules in {n["length"].replace(",", " of live online classes,")}. {c["daily"]}'
    return f'{len(c["modules"])} modules and {n["hours"]} hours of live online classes in {COURSE_WEEKS} weeks. ' + (
        f'{100 * n["theory"] / n["hours"]:.0f}% theory ({n["theory"]:g} hours) and {100 - 100 * n["theory"] / n["hours"]:.0f}% practical work ({n["hours"] - n["theory"]:g} hours).' if n["theory"] else "Each module has a practice task.")


def course_page(p):
    c = COURSES[p["id"]]
    n = course_info(c)
    nxt = next(q for q in PROGRAMMES if q["id"] == c["next"])
    enquire = f'contact.html?topic=training&amp;programme={p["id"]}'
    wa = f'Hello GenAI Smart Solutions, I would like to know more about the {p["title"]} course.'
    modules = "".join(f'''<li><p class="modno">Module {i}<span>{n["labels"][i - 1]}</span></p><div><h3>{t}</h3>{ticks(topics)}{f'<p class="practice"><b>Practice:</b> {practice}</p>' if practice else ""}{"".join(f'<p class="outcome"><b>{n["output"]}:</b> {o[0].lower() + o[1:]}</p>' for o in out)}</div></li>'''
                   for i, (t, topics, practice, *out) in enumerate(c["modules"], 1))
    facts = "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in course_facts(n))
    dates = "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in n["dates"]) or f'<div><dt>First batches</dt><dd>{FIRST_BATCH}. <a href="{enquire}">Ask us for the exact date</a></dd></div>'
    extras = "".join(f'<p class="note"><b>{t}:</b> {c[k]}</p>' for t, k in [("Assessment", "assessment"), ("Scope", "scope")] if k in c)
    five = f'<div class="card"><h4>5 days</h4><p>{c["five"]}</p><p><b>{FIVE_DAY_PRICE}</b></p><a class="more" href="contact.html?topic=workshop&amp;programme={p["id"]}">Ask for a quotation</a></div>\n' if "five" in c else ""
    career = "".join(f"<div><h4>{t}</h4><p>{d}</p></div>" for t, d in CAREER_SUPPORT)
    schema = [
        {"@type": "Course", "name": p["title"], "description": p["blurb"], "url": f'{SITE_URL}/{c["page"]}',
         "provider": {"@id": SITE_URL + "/#org"}, "educationalLevel": p["level"], "inLanguage": "en",
         "coursePrerequisites": c["know"], "teaches": [re.sub("<[^>]+>", "", t) for m in c["modules"] for t in m[1]],
         "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": f'PT{n["hours"]}H'},
         "offers": [{"@type": "Offer", "category": "Paid", "price": a, "priceCurrency": b}
                    for a, b in [(n["inr"], "INR"), (n["usd"], "USD")]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL + "/"},
            {"@type": "ListItem", "position": 2, "name": "Programmes", "item": SITE_URL + "/programmes.html"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": f'{SITE_URL}/{c["page"]}'}]},
    ]
    body = f'''<section class="band ptitle"><div class="wrap">
<p class="crumbs"><a href="index.html">Home</a> / <a href="programmes.html">Programmes</a> / {p["title"]}</p>
<p class="eyebrow">Course</p>
<h1>{p["title"]}</h1>
<p class="lede">{p["blurb"]}</p>
<ul class="chips"><li>No coding needed</li><li>{p["level"]}</li><li>{len(c["modules"])} modules</li><li>{n["length"]}</li><li>Live online</li>{"<li>70% practical</li>" if n["theory"] == 0.3 * n["hours"] else ""}<li>{CAREER_HOURS} extra hours of career support</li></ul>
<div class="row"><a class="btn" href="{enquire}">Enquire about this course</a><a class="btn alt" href="#fees">See the fee</a><a class="btn alt" href="#jobs">See the jobs</a></div>
</div></section>

<section class="band"><div class="wrap grid two">
<div class="card"><h2 class="h3">Who can join</h2>{ticks(c["join"])}</div>
<div class="card"><h2 class="h3">What you should already know</h2>{ticks(c["know"])}</div>
</div></section>

<section class="band" id="fees" style="padding-top:0"><div class="wrap">
<h2>Fee and class details</h2>
<div class="grid two">
<div class="card"><h3>Fee per student</h3><div class="feepair"><p><b>{n["india"]}</b>Students in India</p><p><b>{n["abroad"]}</b>Students outside India</p></div><p>The fee covers {fee_covers(n)}.</p><p class="refund"><b>{REFUND_RULE}</b> Please check the course content and class times, and ask us any questions, before you pay.</p><p><b>How to join:</b> {HOW_TO_PAY}</p><p><a class="btn" href="{enquire}">Reserve a seat</a></p><p class="note" style="margin:0">Please read the <a href="terms.html">payment terms</a> and the <a href="refunds.html#courses">refund policy</a> before you pay.</p></div>
<div class="card"><h3>Online classes</h3><dl class="facts">{facts}{dates}</dl></div>
</div>
</div></section>

<section class="band tint" id="content"><div class="wrap">
<p class="eyebrow">Course content</p>
<h2>What you learn in {n["hours"]} hours</h2>
<p class="lede">{plan_text(c, n)}</p>
<p><b>{NO_CODE_RULE}</b></p>
<ol class="modules">{modules}</ol>
{extras}
<div class="card career"><h3>Career support: {CAREER_HOURS} extra hours</h3><p>In addition to the {n["hours"]} hours of classes, we help you get ready to apply for work.</p><div class="grid three">{career}</div><p class="note" style="margin:0">This is help with your preparation. It is not a placement service or a promise of a job.</p></div>
<h3 style="margin-top:36px">For colleges and companies: workshop versions</h3>
<p>We can also teach this subject to your group, online or at your place.</p>
<div class="grid {"two" if "five" in c else "three"}">
<div class="card"><h4>1 day</h4><p>{c["one"]}</p></div>
<div class="card"><h4>2 days</h4><p>{c["two"]}</p></div>
{five}<div class="card"><h4>Bootcamp (several weeks)</h4><p>{c["long"]}</p></div>
</div>
</div></section>

<section class="band"><div class="wrap grid two">
<div><h2>Tools you use</h2><ul class="toolset">{"".join(f"<li>{t}</li>" for t in c["tools"])}</ul><p class="note">Tools change quickly, so we may replace one with a newer or more suitable tool.</p></div>
<div><h2>Projects you build</h2>{ticks(c["projects"])}{f'<p>{c["projects_note"]}</p>' if "projects_note" in c else ""}<p><b>You leave with:</b> {p["outcome"]}</p></div>
</div></section>

<section class="band tint" id="jobs"><div class="wrap">
<p class="eyebrow">Careers</p>
<h2>Jobs you can prepare for</h2>
<div class="grid two">
<div class="card"><h3>Roles to aim for first</h3>{job_list(c["first"])}</div>
<div class="card"><h3>Roles that need more experience or programming</h3>{job_list(c["later"])}</div>
<div class="card"><h3>Skills employers ask for that you practise here</h3>{ticks(c["covered"])}</div>
<div class="card"><h3>What else you may need</h3>{ticks(c["need"])}</div>
</div>
<p class="note" style="margin-top:18px">{JOBS_NOTE}</p>
</div></section>

<section class="band"><div class="wrap grid three">
<div class="card"><h2 class="h3">For groups</h2><p>Colleges and companies pay one fee for the whole group, not per student.</p><a class="more" href="workshops.html#fees">See group workshop fees</a></div>
<div class="card"><h2 class="h3">Certificate</h2><p>{CERTIFICATE_RULE}</p><a class="more" href="terms.html">Read the terms</a></div>
<div class="card"><h2 class="h3">A good next course</h2><p>{nxt["title"]}: {nxt["blurb"][0].lower() + nxt["blurb"][1:]}</p><a class="more" href="{COURSES[nxt["id"]]["page"]}">See {nxt["title"]}</a></div>
</div></section>
<section class="band deep"><div class="wrap row" style="justify-content:space-between">
<div><h2 style="margin:0">Interested in this course?</h2><p class="lede" style="margin:8px 0 0">Tell us about yourself or your group, and we will reply with the details.</p></div>
<div class="row"><a class="btn" href="{enquire}">Enquire</a><a class="btn alt" href="contact.html#whatsapp" data-wa="{esc(wa)}">WhatsApp us</a></div>
</div></section>
'''
    return dict(title=f'{p["title"]} course and jobs', desc=c["seo"], extra=schema, body=body)


for _p in PROGRAMMES:
    PAGES[COURSES[_p["id"]]["page"]] = course_page(_p)

# ---------------------------------------------------------------- workshops
PAGES["workshops.html"] = dict(
    title="Workshops, FDPs and corporate AI training",
    desc="Generative AI and agentic AI workshops, faculty development programmes and corporate training, plus trainer and manpower support, for engineering colleges and companies in India, Dubai and abroad.",
    extra=[{"@type": "Service", "name": "AI workshops, FDPs and corporate training", "provider": {"@id": SITE_URL + "/#org"},
            "areaServed": ["India", "United Arab Emirates", "Worldwide"], "serviceType": "AI training"}],
    body=page_title("Workshops &amp; FDPs", "Workshops, FDPs and corporate training", "We plan and run hands-on AI sessions at your campus or office, or support the events you organise with trainers and mentors.", "Workshops &amp; FDPs") + f'''
<section class="band" id="colleges"><div class="wrap grid two" style="align-items:start">
<div>
<p class="eyebrow">For engineering colleges</p>
<h2>Workshops and programmes for students</h2>
<p>Practical sessions that prepare students for AI-related projects, internships and jobs. Students build something real in every session.</p>
<ul class="tick"><li>1 and 2 day hands-on workshops on generative AI, agents and AI engineering</li><li>Short-term training programmes and bootcamps for final-year students</li><li>Project guidance and capstone mentoring</li><li>Hackathon design, mentoring and judging</li><li>Expert talks and guest lectures</li></ul>
<a class="btn" href="contact.html?topic=workshop">Plan a student workshop</a>
</div>
<div class="card" id="fdp">
<p class="eyebrow">Faculty development programmes</p>
<h3>AI for teaching, research and labs</h3>
<p>FDPs that help faculty teach AI subjects, use AI tools in teaching and research, and guide student projects.</p>
<ul class="tick"><li>Generative AI and prompt engineering for educators</li><li>Agentic AI and multi-agent systems, with lab exercises</li><li>AI engineering: RAG, evaluation and deployment</li><li>AI in research writing, with academic integrity</li><li>Designing AI lab experiments and course projects</li></ul>
<p class="note">Typical length: 5 days, online or on campus. Certificates for participants.</p>
<a class="btn alt" href="contact.html?topic=fdp">Plan an FDP</a>
</div>
</div></section>

<section class="band tint" id="corporate"><div class="wrap">
<p class="eyebrow">For companies</p>
<h2>Corporate AI training</h2>
<p class="lede">In-house training for teams that need to use, build or manage AI, at your office or online.</p>
<div class="grid">
<div class="card">{icon(I["users"])}<h3>All staff</h3><p>Generative AI and prompt engineering for daily work, with safe-use rules that fit your company policy.</p></div>
<div class="card">{icon(I["code"])}<h3>Engineering teams</h3><p>Agentic AI, multi-agent systems, AI engineering and forward deployed engineering, using your tech stack.</p></div>
<div class="card">{icon(I["chart"])}<h3>Managers and leaders</h3><p>AI strategy, use-case selection, AI product development and governance, in short executive sessions.</p></div>
</div>
</div></section>

{HOSPITALITY_SECTION}{FEES_SECTION}
<section class="band deep" id="manpower"><div class="wrap">
<p class="eyebrow">Trainer &amp; manpower support</p>
<h2>Trainers and mentors for your events</h2>
<p class="lede">Already running a workshop, FDP, bootcamp or hackathon? We can provide the people to deliver it.</p>
<div class="grid four">
<div class="card"><h3>Resource persons</h3><p>Subject experts to lead sessions on generative AI, agents and AI engineering.</p></div>
<div class="card"><h3>Lab mentors</h3><p>Hands-on helpers who support participants during practical sessions.</p></div>
<div class="card"><h3>Project mentors</h3><p>Guides for capstone projects, hackathons and student teams.</p></div>
<div class="card"><h3>Session coordinators</h3><p>Planning, schedules, materials and participant support for the event.</p></div>
</div>
<p style="margin-top:22px"><a class="btn" href="contact.html?topic=manpower">Request trainers</a></p>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">Where we work</p>
<h2>India, the UAE and abroad</h2>
<div class="grid">
<div class="card region"><h3>{icon(I["globe"])}India</h3><p>Engineering colleges, universities and companies across India, on campus or online.</p></div>
<div class="card region"><h3>{icon(I["globe"])}UAE and Dubai</h3><p>Corporate training, workshops and programmes for organisations in Dubai and across the UAE.</p><p class="note">For UAE enquiries, call or WhatsApp us on {PHONE}.</p></div>
<div class="card region"><h3>{icon(I["globe"])}Other countries</h3><p>Online programmes worldwide, and on-site delivery by arrangement.</p></div>
</div>
<div class="grid" style="margin-top:20px">
<div class="card region"><h3>{icon(I["users"])}Hyderabad Training Partner</h3><p><b>{PARTNER}</b><br>{PARTNER_ADDRESS}</p><p class="note">This is our partner&rsquo;s location. For enquiries, please call or message us on {PHONE}.</p></div>
<div class="card region"><h3>{icon(I["users"])}Pune Recruitment and Training Partner</h3><p><b>{PARTNER2}</b><br>{PARTNER2_ADDRESS}</p><p class="note">This is our partner&rsquo;s location. For enquiries, please call or message us on {PHONE}.</p></div>
<div class="card region"><h3>{icon(I["users"])}Industry Partner</h3><p><b>{PARTNER3}</b><br>{PARTNER3_PLACE}</p><p>{PARTNER3_WORK}</p><p class="note">For enquiries, please call or message us on {PHONE}.</p></div>
</div>
</div></section>

<section class="band tint"><div class="wrap">
<h2>How we plan an event</h2>
<ol class="steps">
<li><b>Brief</b>Audience, topic, dates, venue, lab set-up and group size.</li>
<li><b>Proposal</b>Agenda, trainers, format and quote.</li>
<li><b>Preparation</b>Pre-reading, software set-up guide and lab checks.</li>
<li><b>Delivery</b>Hands-on sessions, practice tasks and Q&amp;A.</li>
<li><b>Wrap-up</b>Materials, feedback summary and certificates.</li>
</ol>
</div></section>
''' + cta("Planning a workshop or FDP?", "Share your dates and audience and we will send a proposal.", "Hello GenAI Smart Solutions, I would like to plan a workshop or FDP."),
)

# ---------------------------------------------------------------- consulting
PAGES["consulting.html"] = dict(
    title="AI consultancy support",
    desc="AI consultancy support for companies, colleges and start-ups: AI strategy, use-case discovery, prototypes, agentic workflow automation, AI product development, forward deployed engineers, responsible AI, websites, marketing with AI agents, social media growth and training content.",
    extra=[{"@type": "Service", "name": "AI consultancy support", "provider": {"@id": SITE_URL + "/#org"}, "serviceType": "AI consultancy",
            "areaServed": ["India", "United Arab Emirates", "Worldwide"]}],
    body=page_title("Consultancy", "AI consultancy support", "Practical help to choose, build and run AI solutions, plus websites, marketing, social media and training content, for companies, colleges, start-ups and institutions.", "Consultancy") + f'''
<section class="band"><div class="wrap">
<h2>What we can do for you</h2>
<div class="grid four">{"".join(f'<div class="card">{icon(I[i])}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in services)}</div>
</div></section>

<section class="band tint" id="digital"><div class="wrap">
<h2>Start-up support, websites and marketing</h2>
<div class="grid three">{"".join(f'<div class="card">{icon(I[i])}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in digital_services)}</div>
</div></section>

<section class="band deep"><div class="wrap">
<h2>Ways we support you</h2>
<p class="lede">Choose the level of support that fits your stage and budget.</p>
<div class="grid four">
<div class="card"><h3>Advisory sessions</h3><p>Short expert sessions to review an idea, a plan or a vendor choice.</p></div>
<div class="card"><h3>Project delivery</h3><p>A defined project, such as a prototype, chatbot or agent workflow, delivered with your team.</p></div>
<div class="card"><h3>Ongoing support</h3><p>Monthly support to improve, monitor and extend AI systems after launch.</p></div>
<div class="card"><h3>On-site engineers</h3><p>Forward deployed engineers who work at your office in India, the UAE or abroad.</p></div>
</div>
<p style="margin-top:16px">Fees depend on the scope of the work. We confirm the full fee in a written quotation before you pay.</p>
</div></section>

<section class="band tint"><div class="wrap">
<h2>How an engagement works</h2>
<ol class="steps">
<li><b>Discovery call</b>We learn your goals, data, systems and constraints.</li>
<li><b>Assessment</b>We suggest the best use cases with effort, value and risk.</li>
<li><b>Prototype</b>We build a small working version and test it with real users.</li>
<li><b>Deploy</b>We connect it to your systems and set up monitoring.</li>
<li><b>Train and hand over</b>Your team learns to run and improve it.</li>
</ol>
</div></section>

<section class="band"><div class="wrap grid two" style="align-items:start">
<div>
<h2>Who this is for</h2>
<ul class="tick"><li>Companies starting with AI or moving past pilots</li><li>Colleges and universities planning AI labs, AI courses and curriculum, or student services</li><li>Start-ups building AI products</li><li>Training and research organisations</li></ul>
</div>
<div class="card">
<h3>Before the discovery call</h3>
<p>It helps to have these ready. Rough notes are fine.</p>
<ul class="tick"><li>The task or problem you want to improve</li><li>Who does it today, and how long it takes</li><li>The data and systems involved</li><li>Any privacy or compliance rules we must follow</li></ul>
<p class="note">We do not share client details without permission.</p>
</div>
</div></section>
''' + cta("Have an AI idea or problem?", "Book a discovery call to talk it through.", "Hello GenAI Smart Solutions, I would like AI consultancy support.", "consulting", "Book a discovery call"),
)

# ---------------------------------------------------------------- team
# Expert team shown on the About page, up to 15. Add only real people who have agreed to be listed.
# Each entry: name, role, expertise, org (company or university, country), optional photo (in img/team/) and link.
TEAM = []


def team_card(m):
    photo = (f'<img class="avatar" src="img/team/{m["photo"]}" width="160" height="160" alt="Portrait of {esc(m["name"])}" loading="lazy">'
             if m.get("photo") else f'<div class="avatar initials" aria-hidden="true">{"".join(w[0] for w in m["name"].split()[:2])}</div>')
    link = f'<a href="{esc(m["link"])}" rel="noopener">Profile</a>' if m.get("link") else ""
    return f'<div class="card member">{photo}<h3>{esc(m["name"])}</h3><p class="k">{esc(m["role"])}</p><p>{esc(m["expertise"])}</p><p class="note">{esc(m["org"])}</p>{link}</div>'


def team_section():
    if TEAM:
        cards = "".join(team_card(m) for m in TEAM[:15])
        return f'''<section class="band" id="team"><div class="wrap">
<p class="eyebrow">Expert team</p><h2>Our experts</h2>
<p class="lede">Practitioners, trainers and researchers who deliver our consultancy and training.</p>
<div class="grid team">{cards}</div>
<p style="margin-top:24px"><a class="btn alt" href="join.html">Join our expert team</a></p>
</div></section>'''
    return '''<section class="band" id="team"><div class="wrap grid two" style="align-items:center">
<div><p class="eyebrow">Expert team</p><h2>Our expert team is growing</h2>
<p class="lede">We are inviting AI practitioners, corporate trainers, researchers and engineers in India, the UAE and other countries to work with us on consultancy projects, workshops and FDPs.</p></div>
<div class="row"><a class="btn" href="join.html">Join our expert team</a><a class="btn alt" href="join.html#roles">See the roles</a></div>
</div></section>'''


FOUNDER_BOOKS = "https://www.amazon.com/s?k=ramesh+rudrapati&amp;i=stripbooks-intl-ship"
# The LinkedIn button appears once "founder_linkedin" in site.json holds the profile address.
FOUNDER_LINKEDIN = CFG.get("founder_linkedin", "")
linkedin_btn = f'<a class="btn alt" href="{esc(FOUNDER_LINKEDIN)}" rel="noopener">Connect on LinkedIn</a>' if FOUNDER_LINKEDIN else ""
FOUNDER_SCHEMA = {"@type": "Person", "@id": SITE_URL + "/about.html#founder", "name": "Dr. Ramesh Rudrapati",
                  "jobTitle": "Founder", "worksFor": {"@id": SITE_URL + "/#org"}, "image": SITE_URL + "/img/team/ramesh-rudrapati.jpg",
                  "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Jadavpur University"}, {"@type": "CollegeOrUniversity", "name": "JNTU Kakinada"}],
                  **({"sameAs": [FOUNDER_LINKEDIN]} if FOUNDER_LINKEDIN else {}),
                  "knowsAbout": ["Generative AI", "Large language models", "AI agents", "Prompt engineering"]}

# ---------------------------------------------------------------- about
PAGES["about.html"] = dict(
    title="About us",
    extra=[FOUNDER_SCHEMA],
    desc="GenAI Smart Solutions is the AI consultancy and training unit of Smart Tech Solutions, serving colleges, companies and professionals in India, the UAE and abroad.",
    body=page_title("About", "About GenAI Smart Solutions", "We help people and organisations use AI with skill and confidence.", "About") + f'''
<section class="band"><div class="wrap grid two" style="align-items:start">
<div>
<h2>Who we are</h2>
<p>GenAI Smart Solutions provides AI consultancy support and training. We help organisations plan, build and run AI solutions. We teach prompt engineering, agentic AI, multi-agent systems, AI engineering, forward deployed engineering and AI product development to engineering, management and non-engineering learners.</p>
<p>We run workshops and faculty development programmes at engineering colleges, train teams in companies, and supply trainers and mentors for events, in India, the UAE (especially Dubai) and other countries.</p>
<p>We are a unit of {PARENT}. Our sister brand, <a href="{PRESS_URL}/">{PRESS}</a>, is an academic and professional book publisher.</p>
</div>
<div class="card">
<h3>How we teach</h3>
<ul class="tick"><li><b>Hands-on first.</b> Every session ends with something built.</li><li><b>Plain English.</b> Clear explanations without jargon.</li><li><b>Fitted to the group.</b> Examples from your subject or industry.</li><li><b>Responsible use.</b> Privacy, accuracy and integrity in every programme.</li><li><b>Up to date.</b> Content reviewed as tools and models change.</li></ul>
</div>
</div></section>

<section class="band tint" id="founder"><div class="wrap founder">
<img class="portrait" src="img/team/ramesh-rudrapati.jpg" width="720" height="720" alt="Portrait of Dr. Ramesh Rudrapati" loading="lazy">
<div>
<p class="eyebrow">Leadership</p>
<h2 style="margin-bottom:4px">Dr. Ramesh Rudrapati</h2>
<p class="role">Founder, GenAI Smart Solutions</p>
<p>AI consultant, corporate trainer and author with more than seventeen years across research, academia and industry. He has trained more than 2,500 professionals in Generative AI, large language models and AI agents, and is also the founder of <a href="{PRESS_URL}/">{PRESS}</a>.</p>
<p>He worked on applied AI at CSIR in Kolkata for more than six years. He has written 20 books and has 6 published patents.</p>
<div class="figs"><div><b>17+</b><span>years in research, academia and industry</span></div><div><b>6+</b><span>years of applied AI at CSIR, Kolkata</span></div><div><b>20</b><span>books written</span></div><div><b>6</b><span>published patents</span></div><div><b>2,500+</b><span>professionals trained in GenAI and AI agents</span></div></div>
<ul class="creds"><li><b>Ph.D.</b> Applications of AI/ML in engineering systems, Jadavpur University</li><li><b>M.Tech</b> Computer Science &amp; Engineering, JNTU Kakinada</li><li><b>M.E.</b> Manufacturing, Jadavpur University</li></ul>
<div class="row" style="margin-top:20px"><a class="btn" href="{FOUNDER_BOOKS}" rel="noopener">See his books on Amazon</a>{linkedin_btn}</div>
</div>
</div></section>

{team_section()}
''' + cta("Work with us", "Consultancy, training or workshops: tell us what you need.", "Hello GenAI Smart Solutions, I have an enquiry."),
)

# ---------------------------------------------------------------- join the expert team
role_cards = "".join(
    f'<div class="card"><h3>{r["title"]}</h3><p>{r["blurb"]}</p><p class="k"><b>Experience:</b> {r["exp"]}. Corporate training experience preferred.</p><a class="more" href="{job_page(r)}">View role and apply</a></div>'
    for r in ROLES)
area_checks = "".join(f'<label class="check"><input type="checkbox" name="areas" value="{p["title"]}"> {p["title"]}</label>' for p in PROGRAMMES) + \
    '<label class="check"><input type="checkbox" name="areas" value="AI consultancy"> AI consultancy</label><label class="check"><input type="checkbox" name="areas" value="Other"> Other (tell us below)</label>'


def apply_form(role=None):
    """The one application form, used on the Join page and on every role page (the page's role is chosen already).
    All copies share the name expert-application, so every application arrives in one Netlify list: keep the fields the same."""
    opts = "".join(f'<option value="{r["id"]}"{" selected" if r is role else ""}>{r["title"]}</option>' for r in ROLES)
    heading = "Apply for this role" if role else "Apply to join"
    return f'''<form name="expert-application" method="POST" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you. We have received your application and will contact you by email if your profile matches our needs.">
<input type="hidden" name="form-name" value="expert-application">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<h2 style="margin:0">{heading}</h2>
<div class="f2">
<label for="j-name">Full name<input id="j-name" name="name" required autocomplete="name"></label>
<label for="j-email">Email<input id="j-email" name="email" type="email" required autocomplete="email"></label>
</div>
<div class="f2">
<label for="j-phone">Phone or WhatsApp <span class="opt">(optional)</span><input id="j-phone" name="phone" type="tel" autocomplete="tel"></label>
<label for="j-role">Role you are applying for<select id="j-role" name="role" required><option value="">Choose one</option>{opts}</select></label>
</div>
<div class="f2">
<label for="j-title">Current position<input id="j-title" name="position" required placeholder="For example, Senior AI Engineer"></label>
<label for="j-org">Company or university<input id="j-org" name="organisation" required autocomplete="organization"></label>
</div>
<div class="f2">
<label for="j-loc">City and country<input id="j-loc" name="location" required placeholder="For example, Bengaluru, India or Dubai, UAE"></label>
<label for="j-years">Years of experience<input id="j-years" name="experience" type="number" min="0" max="60" inputmode="numeric" required></label>
</div>
<label for="j-qual">Highest qualification<input id="j-qual" name="qualification" required placeholder="For example, M.Tech in Computer Science"></label>
<label for="j-trainings">Corporate trainings you have handled <span class="opt">(optional)</span><textarea id="j-trainings" name="corporate_trainings" placeholder="For each one: company or industry, topic, number of days and number of participants."></textarea></label>
<fieldset><legend>Areas you can teach or work on</legend><div class="f2">{area_checks}</div></fieldset>
<fieldset><legend>Where you can work</legend><div class="f2">
<label class="check"><input type="checkbox" name="regions" value="India"> India</label>
<label class="check"><input type="checkbox" name="regions" value="UAE"> UAE</label>
<label class="check"><input type="checkbox" name="regions" value="Other countries"> Other countries</label>
<label class="check"><input type="checkbox" name="regions" value="Online"> Online</label>
</div></fieldset>
<label for="j-link">LinkedIn or profile link <span class="opt">(optional)</span><input id="j-link" name="profile" type="url" placeholder="https://"></label>
<label for="j-bio">About you<textarea id="j-bio" name="bio" required placeholder="Your qualifications, AI experience, training or teaching experience, and anything else we should know."></textarea></label>
<label class="check"><input type="checkbox" name="consent" required> <span>I agree that GenAI Smart Solutions may store these details and contact me about this application, as described in the <a href="privacy.html">privacy policy</a>. My name will appear on the website only if I am selected and I agree.</span></label>
<button class="btn" type="submit">Send application</button>
<p class="msg" role="status" tabindex="-1"></p>
</form>'''


JOIN_URL = SITE_URL + "/join"
SHARE_TEXT = "GenAI Smart Solutions is inviting AI trainers, consultants and engineers to join its expert team for consultancy, workshops and FDPs in India, the UAE and abroad. Apply here: " + JOIN_URL
share_q = html.escape(SHARE_TEXT)
from urllib.parse import quote
PAGES["join.html"] = dict(
    title="Join our expert team",
    desc="GenAI Smart Solutions invites AI trainers, resource persons, mentors, consultants and forward deployed engineers in India, the UAE and abroad to join its expert team.",
    body=page_title("Join us", "Join our expert team", "We invite AI practitioners, trainers, researchers and engineers to work with us on consultancy projects, corporate training, workshops and FDPs, in India, the UAE and around the world.", "Join our expert team") + f'''
<section class="band" id="roles"><div class="wrap">
<h2>Roles open now</h2>
<p class="lede">Choose the role that fits you best. You can mention other roles in your application.</p>
<div class="grid three">{role_cards}</div>
<p style="margin-top:24px">Are you a training institute or a consultancy? <a href="partner-with-us.html">Partner with us</a>.</p>
</div></section>

<section class="band tint"><div class="wrap grid two" style="align-items:start">
<div>
<h2>Why join</h2>
<ul class="tick"><li>Work on AI projects and training for colleges and companies</li><li>Teach the topics that matter now: generative AI, agents, multi-agent systems and AI engineering</li><li>Join a network of practitioners across India, the UAE and other countries</li><li>Your profile on our website once you are selected and agree</li></ul>
<div class="card" id="payment" style="margin-top:20px">
<h3>Payment</h3>
<p style="margin:0">Payment varies with each assignment. It depends on factors such as the number of training days, the participants' level and the type of work, and is discussed and agreed with you before each assignment.</p>
</div>
</div>
<div>
<h2>How it works</h2>
<ol class="steps" style="grid-template-columns:1fr">
<li><b>Apply</b>Fill in the form below. It takes about five minutes.</li>
<li><b>Review</b>We review your profile and contact shortlisted experts.</li>
<li><b>Conversation</b>A short call about your expertise and availability.</li>
<li><b>Assignments</b>We match you to suitable projects. Payment and terms for each assignment are agreed with you before it starts.</li>
</ol>
</div>
</div></section>

<section class="band" id="apply"><div class="wrap" style="max-width:900px">
{apply_form()}
</div></section>

<section class="band deep" id="share"><div class="wrap">
<h2>Know someone who should apply?</h2>
<p class="lede">Share this page with AI trainers, engineers and researchers in your network.</p>
<p class="share-link"><code>{JOIN_URL}</code></p>
<div class="row">
<button class="btn" type="button" data-copy="{share_q}">Copy invitation</button>
<a class="btn alt" href="https://wa.me/?text={quote(SHARE_TEXT)}" rel="noopener">Share on WhatsApp</a>
<a class="btn alt" href="https://www.linkedin.com/sharing/share-offsite/?url={quote(JOIN_URL)}" rel="noopener">Share on LinkedIn</a>
</div>
<p class="msg copy-msg" role="status"></p>
</div></section>
''',
)

# ---------------------------------------------------------------- one page per open role
for r in ROLES:
    others = "".join(f'<a class="card" href="{job_page(o)}" style="text-decoration:none;color:inherit"><h3>{o["title"]}</h3><p>{o["blurb"]}</p><span class="more" style="color:var(--brand)">View role and apply</span></a>' for o in ROLES if o is not r)
    PAGES[job_page(r)] = dict(
        title=r["title"],
        desc=f"{r['blurb']} See the qualification and experience needed, and apply to {BRAND}.",
        body=page_title("Open role", r["title"], r["blurb"], f'<a href="join.html">Join our expert team</a> / {r["title"]}').replace("</div></section>", '<div class="row"><a class="btn" href="#apply">Apply for this role</a></div>\n</div></section>') + f'''
<section class="band" id="role"><div class="wrap grid two" style="align-items:start">
<div>
<h2>What you will do</h2>
<ul class="tick">{"".join(f"<li>{d}</li>" for d in r["duties"])}</ul>
</div>
<dl class="facts">
<div><dt>Required qualification</dt><dd>{r["qual"]}</dd></div>
<div><dt>Required experience</dt><dd>{r["exp"]}</dd></div>
<div><dt>Preferred</dt><dd>{PREFERRED}</dd></div>
<div><dt>Where you work</dt><dd>{WORK_WHERE}</dd></div>
<div><dt>Payment</dt><dd>Varies with each assignment, and is agreed with you before it starts</dd></div>
</dl>
</div></section>

<section class="band tint" id="apply"><div class="wrap" style="max-width:900px">
{apply_form(r)}
</div></section>

<section class="band"><div class="wrap">
<h2>Other open roles</h2>
<div class="grid four">{others}</div>
</div></section>
''')

# ---------------------------------------------------------------- partners: training institutes and consultancies
PARTNER_WORK = [
    ("brief", "Corporate training", "Training for company teams on generative AI, agents and AI engineering."),
    ("cap", "Workshops and FDPs", "Sessions for students and faculty at colleges and universities."),
    ("target", "AI consultancy projects", "Planning, building and running AI solutions for clients."),
    ("users", "Trainer and manpower support", "Trainers, lab mentors and engineers for assignments and events."),
]
partner_checks = "".join(f'<label class="check"><input type="checkbox" name="assignments" value="{t}"> {t}</label>' for _, t, _ in PARTNER_WORK)
PAGES["partner-with-us.html"] = dict(
    title="Partner with us",
    desc="GenAI Smart Solutions invites training institutes and consultancies in India, the UAE and abroad to work together on corporate training, workshops, FDPs and AI consultancy assignments.",
    body=page_title("Partner with us", "Training institutes and consultancies: work with us", "We invite training institutes and consultancies to join us for different assignments, in India, the UAE and other countries.", "Partner with us").replace("</div></section>", '<div class="row"><a class="btn" href="#partner">Send your details</a></div>\n</div></section>') + f'''
<section class="band"><div class="wrap">
<h2>Assignments we can do together</h2>
<div class="grid four">{"".join(f'<div class="card">{icon(I[i])}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in PARTNER_WORK)}</div>
</div></section>

<section class="band tint"><div class="wrap">
<h2>How it works</h2>
<ol class="steps">
<li><b>Send your details</b>Tell us about your organisation in the form below.</li>
<li><b>Conversation</b>We contact you to discuss where we can work together.</li>
<li><b>Assignments</b>Each organisation's work, payment and terms are agreed in writing before an assignment starts.</li>
</ol>
</div></section>

<section class="band" id="partner"><div class="wrap" style="max-width:900px">
<form name="partner-application" method="POST" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you. We have received your details and will contact you about working together.">
<input type="hidden" name="form-name" value="partner-application"><input type="hidden" name="language" value="English">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<h2 style="margin:0">Tell us about your organisation</h2>
<div class="f2">
<label for="p-org">Organisation name<input id="p-org" name="organisation" required autocomplete="organization"></label>
<label for="p-type">Type of organisation<select id="p-type" name="type" required><option value="">Choose one</option><option>Training institute</option><option>Consultancy</option><option>Other</option></select></label>
</div>
<div class="f2">
<label for="p-name">Contact person<input id="p-name" name="name" required autocomplete="name"></label>
<label for="p-title">Position<input id="p-title" name="position" required autocomplete="organization-title" placeholder="For example, Director"></label>
</div>
<div class="f2">
<label for="p-email">Email<input id="p-email" name="email" type="email" required autocomplete="email"></label>
<label for="p-phone">Phone or WhatsApp<input id="p-phone" name="phone" type="tel" required autocomplete="tel"></label>
</div>
<div class="f2">
<label for="p-loc">City and country<input id="p-loc" name="location" required placeholder="For example, Pune, India or Dubai, UAE"></label>
<label for="p-web">Website or LinkedIn page <span class="opt">(optional)</span><input id="p-web" name="website" type="url" placeholder="https://"></label>
</div>
<fieldset><legend>Assignments you are interested in</legend><div class="f2">{partner_checks}</div></fieldset>
<label for="p-about">About your organisation<textarea id="p-about" name="about" required placeholder="What you offer, the trainings or projects you have handled, and how you would like to work with us."></textarea></label>
<label class="check"><input type="checkbox" name="consent" required> <span>I agree that GenAI Smart Solutions may store these details and contact me about working together, as described in the <a href="privacy.html">privacy policy</a>.</span></label>
<button class="btn" type="submit">Send details</button>
<p class="msg" role="status" tabindex="-1"></p>
</form>
</div></section>

<section class="band tint"><div class="wrap">
<h2>Applying as an individual?</h2>
<p class="lede">See the open roles for trainers, mentors, consultants and engineers.</p>
<a class="btn alt" href="join.html#roles">See the roles</a>
</div></section>
''')

# ---------------------------------------------------------------- free Agent Starter Kit
# The form saves to Netlify Forms, then main.js opens the page named in data-next. "action" does the same without JavaScript.
KIT_PDF = "downloads/agent-starter-kit.pdf"
KIT_GUIDES = [
    "What an AI agent actually is", "Your first agent in about 30 lines of Python", "5 prompt blocks every agent needs",
    "Chatbot, workflow or agent: which one?", "Connect Claude to your tools with MCP", "Multi-agent teams with LangGraph and CrewAI",
    "Test your agent before your manager does", "Turn one agent project into a job offer", "A 30-day AI agent learning roadmap",
]
KIT_ROLES = ["Software developer", "Tester or QA engineer", "Data or AI professional", "Manager or team lead", "HR or L&amp;D",
             "Trainer or faculty", "Student or job seeker", "Business owner", "Other"]
PAGES["agent-starter-kit.html"] = dict(
    title="Free Agent Starter Kit: build your first AI agent with Claude", image="img/agent-starter-kit-share.jpg",
    desc="Free PDF with 9 practical guides to building AI agents with Claude, for developers, testers and anyone moving into an AI role. By Dr. Ramesh Rudrapati.",
    body=f'''<section class="band ptitle"><div class="wrap kit-top">
<div>
<p class="crumbs"><a href="index.html">Home</a> / Agent Starter Kit</p>
<p class="eyebrow">Free download</p>
<h1>Build your first AI agent with Claude</h1>
<p class="lede">The Agent Starter Kit has 9 short, practical guides for developers, testers and anyone moving into an AI role. 12-page PDF, free.</p>
<img class="shot" src="img/agent-starter-kit-cover.jpg" width="794" height="1123" alt="Cover of the Agent Starter Kit, listing its 9 guides">
</div>
<form class="card kit-form" id="get-kit" name="starter-kit" method="POST" action="/agent-starter-kit-download" data-netlify="true" netlify-honeypot="company" data-form data-next="agent-starter-kit-download.html" data-ok="Thank you. Opening your download page.">
<input type="hidden" name="form-name" value="starter-kit">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<h2 style="margin:0">Get the free kit</h2>
<label for="k-name">Your name<input id="k-name" name="name" required autocomplete="name"></label>
<label for="k-email">Email<input id="k-email" name="email" type="email" required autocomplete="email"></label>
<label for="k-role">Job role<select id="k-role" name="role" required><option value="">Choose one</option>{"".join(f"<option>{x}</option>" for x in KIT_ROLES)}</select></label>
<label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I agree that GenAI Smart Solutions may store these details to give me the kit, as described in the <a href="privacy.html">privacy policy</a>.</span></label>
<label class="check"><input type="checkbox" name="newsletter" value="yes"> <span>Also email me AI tips and news about training, about once a month. I can unsubscribe at any time. (optional)</span></label>
<button class="btn" type="submit">Get the kit</button>
<p class="msg" role="status" tabindex="-1"></p>
</form>
</div></section>

<section class="band"><div class="wrap">
<h2>What is inside</h2>
<ol class="steps">{"".join(f"<li><b>{g}</b></li>" for g in KIT_GUIDES)}</ol>
<p class="note" style="margin-top:18px">The hands-on guides use Python. You need a Claude API account to run the sample agent, and API use is charged by Anthropic.</p>
</div></section>

<section class="band tint"><div class="wrap" style="max-width:860px">
<p class="eyebrow">Who wrote it</p>
<h2>Dr. Ramesh Rudrapati</h2>
<p>Founder of GenAI Smart Solutions, corporate trainer in generative and agentic AI, and author of 20 books. <a href="about.html#founder">More about him</a>.</p>
</div></section>
''' + cta("Want your whole team to build agents?", "We run hands-on agentic AI training for companies and colleges.", "Hello GenAI Smart Solutions, I would like agentic AI training for my team.", "corporate"),
)
PAGES["agent-starter-kit-download.html"] = dict(
    title="Your Agent Starter Kit", noindex=True,
    desc="Download page for the free Agent Starter Kit.",
    body=f'''<section class="band ptitle"><div class="wrap">
<p class="eyebrow">Thank you</p>
<h1>Your Agent Starter Kit is ready</h1>
<p class="lede">Save the PDF, then start with Guide 02 to build your first agent.</p>
<div class="row"><a class="btn" href="{KIT_PDF}" download>Download the kit (PDF)</a><a class="btn alt" href="{KIT_PDF}">Read it in the browser</a></div>
</div></section>

<section class="band"><div class="wrap">
<h2>What to do next</h2>
<div class="grid">
<div class="card">{icon(I["code"])}<h3>Build it this week</h3><p>Follow Guide 02 and get the small to-do agent running.</p></div>
<div class="card">{icon(I["cap"])}<h3>Learn with a trainer</h3><p>Our Agentic AI programme takes you from a first agent to a capstone project. The course itself needs no coding.</p><a class="more" href="programmes.html#agentic">See the programme</a></div>
<div class="card">{icon(I["users"])}<h3>Train your team</h3><p>We run in-house sessions using your own tools and work.</p><a class="more" href="workshops.html#corporate">Corporate training</a></div>
</div>
</div></section>
''',
)

# ---------------------------------------------------------------- contact
prog_opts = "".join(f'<option value="{p["id"]}">{p["title"]}</option>' for p in PROGRAMMES)
PAGES["contact.html"] = dict(
    title="Contact us",
    desc="Contact GenAI Smart Solutions about AI training, workshops, FDPs, corporate training, trainer support or AI consultancy support. Call, WhatsApp or email us.",
    body=page_title("Contact", "Contact us", "Tell us what you need and we will get back to you with a plan.", "Contact") + f'''
<section class="band"><div class="wrap grid two" style="align-items:start">
<form name="enquiry" method="POST" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you. We have received your enquiry and will reply soon.">
<input type="hidden" name="form-name" value="enquiry"><input type="hidden" name="language" value="English">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<h2 style="margin:0">Send an enquiry</h2>
<div class="f2">
<label for="e-name">Your name<input id="e-name" name="name" required autocomplete="name"></label>
<label for="e-org">Organisation <span class="opt">(optional)</span><input id="e-org" name="organisation" autocomplete="organization"></label>
</div>
<div class="f2">
<label for="e-email">Email<input id="e-email" name="email" type="email" required autocomplete="email"></label>
<label for="e-phone">Phone or WhatsApp <span class="opt">(optional)</span><input id="e-phone" name="phone" type="tel" autocomplete="tel"></label>
</div>
<div class="f2">
<label for="e-topic">I am interested in<select id="e-topic" name="topic" required>
<option value="">Choose one</option><option value="consulting">AI consultancy support</option><option value="training">Training programme</option><option value="workshop">Workshop for students</option><option value="fdp">Faculty development programme</option><option value="corporate">Corporate training</option><option value="hospitality">AI for hospitality</option><option value="manpower">Trainers or mentors for our event</option><option value="other">Something else</option></select></label>
<label for="e-prog">Programme <span class="opt">(optional)</span><select id="e-prog" name="programme"><option value="">Not sure yet</option>{prog_opts}</select></label>
</div>
<div class="f2">
<label for="e-aud">Audience <span class="opt">(optional)</span><select id="e-aud" name="audience"><option value="">Choose one</option><option>Engineering students</option><option>Management or MBA students</option><option>Non-engineering students</option><option>Faculty</option><option>Working professionals</option><option>Corporate team</option><option>Leaders and managers</option></select></label>
<label for="e-size">Number of participants <span class="opt">(optional)</span><input id="e-size" name="participants" type="number" min="1" inputmode="numeric"></label>
</div>
<div class="f2">
<label for="e-country">Country and city<input id="e-country" name="location" required placeholder="For example, Hyderabad, India or Dubai, UAE"></label>
<label for="e-mode">Mode <span class="opt">(optional)</span><select id="e-mode" name="mode"><option value="">Choose one</option><option>On campus or on site</option><option>Online</option><option>Hybrid</option></select></label>
</div>
<label for="e-dates">Preferred dates <span class="opt">(optional)</span><input id="e-dates" name="dates"></label>
<label for="e-msg">Message<textarea id="e-msg" name="message" required></textarea></label>
<label class="check"><input type="checkbox" name="consent" required> I agree that GenAI Smart Solutions may contact me about this enquiry, as described in the <a href="privacy.html">privacy policy</a>.</label>
<button class="btn" type="submit">Send enquiry</button>
<p class="msg" role="status" tabindex="-1"></p>
</form>
<div class="ways">
<div id="whatsapp"><h3>WhatsApp</h3><p>The quickest way to reach us.</p><a class="btn wa" href="https://wa.me/{CFG["whatsapp"]}" data-wa="Hello GenAI Smart Solutions, I have an enquiry.">Chat on WhatsApp</a></div>
<div><h3>Phone</h3><p>{PHONE}</p></div>
<div><h3>Email</h3><p>General enquiries: {EMAIL}<br>Training and workshops: {EMAIL_TRAINING}</p></div>
<div><h3>India office</h3><p>{BRAND}<br>{ADDRESS}</p></div>
<div><h3>UAE / Dubai</h3><p>We work with organisations in Dubai and across the UAE. Please call or WhatsApp us on {PHONE}.</p></div>
<div><h3>Hyderabad Training Partner</h3><p>{PARTNER}<br>{PARTNER_ADDRESS}</p><p class="note">This is our partner&rsquo;s location. For enquiries, please call or message us on {PHONE}.</p></div>
<div><h3>Pune Recruitment and Training Partner</h3><p>{PARTNER2}<br>{PARTNER2_ADDRESS}</p><p class="note">This is our partner&rsquo;s location. For enquiries, please call or message us on {PHONE}.</p></div>
<div><h3>Industry Partner</h3><p>{PARTNER3}<br>{PARTNER3_PLACE}</p><p>{PARTNER3_WORK}</p><p class="note">For enquiries, please call or message us on {PHONE}.</p></div>
</div>
</div></section>
''',
)

# ---------------------------------------------------------------- privacy
PAGES["privacy.html"] = dict(
    title="Privacy policy",
    desc="How GenAI Smart Solutions collects and uses the information you send through this website.",
    body=page_title("Privacy", "Privacy policy", "Last updated: 26 December 2026", "Privacy") + f'''
<section class="band"><div class="wrap" style="max-width:820px">
<h2>What we collect</h2>
<p>When you send an enquiry, apply to join our expert team, offer to partner with us, ask for a free download or subscribe to the newsletter, we collect the details you type in, such as your name, email, phone number, job role, organisation, experience and message.</p>
<p>Expert applications are used only to assess and contact applicants. We list an expert on this website only after they are selected and agree.</p>
<h2>How we use it</h2>
<p>We use these details only to reply to you, plan the training or service you asked about, give you the free download you asked for and, if you subscribed or ticked the box for emails, send the newsletter. We do not sell your details.</p>
<h2>Where it is stored</h2>
<p>Form messages are handled by our website host (Netlify) and our email provider. We keep enquiries only as long as we need them.</p>
<h2>Your choices</h2>
<p>You can ask us to show, correct or delete your details, or unsubscribe from the newsletter at any time, by emailing {EMAIL}.</p>
<h2>Cookies</h2>
<p>This site does not use advertising or tracking cookies. If this changes, we will update this page and ask for your consent.</p>
</div></section>
''',
)


# ---------------------------------------------------------------- terms, refunds, delivery
# Standard terms, to be corrected by the owner if needed. When GST registration is approved, update the GST wording in the terms.
def policy_page(title, crumb, desc, lede, sections, updated="24 December 2026"):
    body = "".join(f"<h2>{h}</h2>\n{b}\n" for h, b in sections)
    return dict(title=title, desc=desc, body=page_title("Policies", title, lede, crumb) + f"""
<section class="band"><div class="wrap policy">
{body}<p>Last updated: {updated}</p>
</div></section>
""")


POLICY_COMPLAINTS = ("Complaints and grievance officer", f"""<p>If something goes wrong, please write to us first. Our grievance officer will acknowledge your complaint within 48 hours and aim to resolve it within one month.</p>
<p>Grievance officer: Dr. Ramesh Rudrapati<br>Email: {EMAIL}<br>Phone: {PHONE}<br>Address:<br>{BRAND}<br>{ADDRESS}</p>""")

PAGES["terms.html"] = policy_page(
    "Terms and conditions", "Terms",
    "Terms for using this website and buying training or consultancy from GenAI Smart Solutions, a unit of Smart Tech Solutions.",
    "The terms for using this website, our training and our consultancy support.", [
    ("Who we are", f"<p>This website is run by {BRAND}, a unit of {PARENT}. In these terms, &ldquo;we&rdquo; and &ldquo;us&rdquo; mean {PARENT}, and &ldquo;you&rdquo; means the person or organisation using this website or our services.</p>"),
    ("Our services", "<p>We offer training programmes, workshops, faculty development programmes, trainer support and AI consultancy. The topics, dates, format and deliverables are written in the quotation or agreement we send you. If that agreement says something different from this page, the agreement applies.</p>"),
    ("Fees and payment", f"""<p>Workshop and consultancy fees on this website are a guide and can be discussed. Online course fees are shown per student on each <a href="programmes.html#course-fees">course page</a>. In all cases, the fee in your written quotation is the one that applies. We confirm the full fee in writing before you pay. Our GST registration is in process, and we do not charge GST until it is complete. After that, GST will be added where it applies, and our GST number will be shown here and on invoices. </p><ul><li><b>Individual learners:</b> full fee before the programme starts. {REFUND_RULE} See our <a href="refunds.html#courses">refund policy</a>.</li><li><b>Colleges and companies:</b> 50% in advance and the balance within 15 days after the session.</li><li><b>Consultancy projects:</b> payment stages are set out in the project agreement.</li><li><b>Travel and stay for on-site sessions:</b> paid by the host, as agreed in the quotation.</li></ul><p>A booking is confirmed when we receive the payment or purchase order agreed with you.</p>"""),
    ("Attending a programme", "<ul><li>Please give correct names and email addresses, because we use them for joining links and certificates.</li><li>Joining links are for the registered person only.</li><li>Please treat trainers and other participants with respect.</li><li>Please ask before recording a session.</li></ul>"),
    ("Certificates", f"<p>Certificates are for participants who complete the programme. You need to attend at least 80% of the sessions. A certificate does not promise a job, a grade or academic credit.</p>"),
    ("Course materials", "<p>Slides, notes and code samples are for your own learning. Please do not sell them or publish them without our permission.</p>"),
    ("Consultancy work", "<p>Ownership of the work, confidentiality and support after delivery are set out in the agreement for each project.</p>"),
    ("AI tools", "<p>AI tools can make mistakes, and their features and prices change. Please check AI results before you rely on them. Tools made by other companies have their own terms and may need a separate account or payment.</p>"),
    ("Cancellations and refunds", '<p>Please read our <a href="refunds.html">cancellation and refund policy</a>.</p>'),
    ("Law", f"<p>These terms follow the laws of India. Courts with jurisdiction: Visakhapatnam, Andhra Pradesh. Nothing here takes away your rights under consumer law.</p>"),
    POLICY_COMPLAINTS,
], updated="26 December 2026")

PAGES["refunds.html"] = policy_page(
    "Cancellation and refund policy", "Refunds",
    "How to cancel or move a GenAI Smart Solutions programme, workshop or project, and how refunds work.",
    "How to cancel or change a booking, and when money is returned.", [
    ("How to cancel", f"<p>Email {EMAIL_TRAINING} with your name, the programme and your invoice number. We will reply in writing to confirm the cancellation, and any refund that applies.</p>"),
    ('<span id="courses">Online courses for individual students</span>', f"""<ul><li><b>Cancelled before the first class of your batch:</b> full refund.</li>
<li><b>After the first class of your batch has started:</b> no refund. This also applies if you stop in the middle of the course or do not attend.</li>
<li><b>Moving to a later batch or sending someone else:</b> free once, if you tell us at least 2 days before the start date.</li>
<li><b>If we cancel the course or cannot deliver it:</b> you can choose another batch or a full refund.</li></ul>
<p>If a course is not delivered as described, please write to us and we will put it right. Nothing here takes away your rights under consumer law.</p>"""),
    ("Workshops for colleges and companies", f"<ul><li><b>Changing the date:</b> free once, if you tell us at least 7 days before the session.</li><li><b>Cancelled 7 or more days before the session:</b> full refund of the advance.</li><li><b>Cancelled less than 7 days before the session:</b> we refund half of the advance.</li><li><b>Travel already booked for the trainer:</b> the host pays any part we cannot get back.</li></ul>"),
    ("Consultancy projects", f"<p>If you stop a project early, you pay for the work done up to that date and we refund any advance beyond it. Work that has not been started is not charged.</p>"),
    ("If we cancel", "<p>If we cancel a course, workshop or programme, you can choose a new date or a full refund of the fee you paid us.</p>"),
    ("How refunds are paid", f"<p>Approved refunds go back to the original payment method. Time taken after approval: 7 to 10 working days. Your bank may need extra time to show the amount.</p>"),
    POLICY_COMPLAINTS,
])

PAGES["delivery.html"] = policy_page(
    "Shipping and delivery policy", "Delivery",
    "How GenAI Smart Solutions delivers training, workshops, certificates and consultancy work. No physical goods are shipped.",
    "How you receive your training, materials and project work.", [
    ("No physical shipping", "<p>We provide services, not physical goods, so nothing is shipped and there are no shipping charges.</p>"),
    ("Online programmes", f"<p>We send the joining link and instructions to your registered email. You will get them at least one day before the start.</p>"),
    ("On-site workshops", "<p>We deliver these at your college or office on the dates agreed in writing. The room, projector and internet needed are listed in our quotation.</p>"),
    ("Materials and certificates", f"<p>Course materials and certificates are sent by email or a download link. Certificates are sent within 7 working days of completing the programme.</p>"),
    ("Consultancy work", "<p>Reports, code and other work are delivered online, on the dates in your project agreement.</p>"),
    ("If something does not arrive", f"<p>Please check your spam folder, then email {EMAIL_TRAINING} or call {PHONE}. We will send it again.</p>"),
    POLICY_COMPLAINTS,
])


def build():
    OUT.mkdir(exist_ok=True)
    for path, p in PAGES.items():
        title = p["title"]
        doc = head(title, p["desc"], path, p.get("extra"), p.get("image"), p.get("noindex", False)) + header(path) + p["body"] + footer()
        (OUT / path).write_text(doc)
    ar = arabic.pages(globals())
    if not PUBLISH_ARABIC:
        for path in ar:
            (OUT / path).unlink(missing_ok=True)
        ar = {}
    for path, doc in ar.items():
        (OUT / path).write_text(doc)
    urls = "".join(f"<url><loc>{SITE_URL}/{'' if p == 'index.html' else p}</loc></url>" for p, d in PAGES.items() if not d.get("noindex")) + \
        "".join(f"<url><loc>{SITE_URL}/{p}</loc></url>" for p in ar)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print("Built", len(PAGES) + len(ar), "pages into", OUT)


if __name__ == "__main__":
    build()
