#!/usr/bin/env python3
"""Builds the NIJISET journal site into ../dist. Run: python3 src/build.py

- Contact details, domain, e-ISSN, frequency and APC live in site.json. Leave a value empty ("")
  and the site shows a dashed "to be announced" placeholder instead.
- Published issues and articles live in issues.json (see README.md for the format). Each article
  gets its own page in dist/article/ with Google Scholar (Highwire) meta tags and schema.org markup.
  Put article PDFs in dist/pdf/.
- Page text is in the PAGES section below. Anything wrapped in ph() is a visible placeholder to
  replace before launch. Never fill a placeholder with a made-up name, number or date.
- Set PREVIEW=1 in the environment to build a copy whose forms do not send."""
import html
import json
import os
import pathlib
import shutil
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "dist"
CFG = json.loads((HERE / "site.json").read_text())
ISSUES = json.loads((HERE / "issues.json").read_text())
SITE_URL = CFG["site_url"].rstrip("/")
PRESS_URL = CFG["press_url"].rstrip("/")
PREVIEW = os.environ.get("PREVIEW") == "1"

JOURNAL = "NxtGen International Journal of Intelligent Systems and Emerging Technologies"
ABBR = "NIJISET"
PRESS = "NxtGen Skills and Research Press"
LICENCE_URL = "https://creativecommons.org/licenses/by/4.0/"


def ph(text):
    """A visible placeholder that must be replaced before launch."""
    return f'<em class="ph">{text}</em>'


def esc(s):
    return html.escape(str(s), quote=True)


def cfg_or_ph(key, text="to be announced"):
    return esc(CFG[key]) if CFG.get(key) else ph(text)


EMAIL = f'<a href="mailto:{CFG["email"]}">{CFG["email"]}</a>'
EMAIL_INFO = f'<a href="mailto:{CFG["email_info"]}">{CFG["email_info"]}</a>'
PHONE = f'<a href="tel:{CFG["phone"].replace("-", "")}">{CFG["phone_display"]}</a>'
EISSN = cfg_or_ph("eissn", "to be assigned after the first issue")
FREQ = cfg_or_ph("frequency")
APC = cfg_or_ph("apc")
FIRST_DEADLINE = cfg_or_ph("first_issue_deadline")
FIRST_ISSUE_DATE = cfg_or_ph("first_issue_date")
JOIN_URL = SITE_URL + "/join"  # short link for sharing; Netlify serves join.html here

LOGO = '''<svg viewBox="0 0 42 42" aria-hidden="true"><rect width="42" height="42" rx="6" fill="#0f2442"/><path d="M9 12.5c4-1.6 8-1.2 12 1v18c-4-2.2-8-2.6-12-1z" fill="#fff"/><path d="M33 12.5c-4-1.6-8-1.2-12 1v18c4-2.2 8-2.6 12-1z" fill="#dfe6f2"/><g fill="#f5b52e"><circle cx="26" cy="18" r="1.8"/><circle cx="29.5" cy="23" r="1.8"/><circle cx="25" cy="26.5" r="1.8"/></g><path d="M26 18l3.5 5-4.5 3.5M26 18l-1 8.5" stroke="#1a3d6b" stroke-width="1.1" fill="none"/><path d="M12 17h6M12 20.5h6M12 24h4.5" stroke="#1a3d6b" stroke-width="1.3"/></svg>'''
WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.9 1 3.9.8a3.3 3.3 0 0 0 2.2-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.5z"/></svg>'
CC_BADGE = '<svg viewBox="0 0 88 31" role="img" aria-label="Creative Commons Attribution 4.0"><rect width="88" height="31" rx="3" fill="#aab2ab"/><rect x="1" y="1" width="86" height="29" rx="2" fill="#000"/><circle cx="16" cy="15.5" r="11" fill="#fff"/><text x="16" y="20" font-family="Arial,sans-serif" font-size="12" font-weight="700" text-anchor="middle">cc</text><text x="57" y="13" fill="#fff" font-family="Arial,sans-serif" font-size="10" font-weight="700" text-anchor="middle">BY 4.0</text><text x="57" y="24" fill="#aab2ab" font-family="Arial,sans-serif" font-size="7" text-anchor="middle">ATTRIBUTION</text></svg>'
PERSON_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/></svg>'

NAV = [
    ("index.html", "Home"), ("aims-scope.html", "Aims & Scope"), ("editorial-board.html", "Editorial Board"),
    ("join.html", "Join the Board"),
    ("author-guidelines.html", "For Authors"), ("policies.html", "Policies"),
    ("current-issue.html", "Current Issue"), ("archives.html", "Archives"), ("contact.html", "Contact"),
]

PAGES_BUILT = []  # (path, priority) for sitemap


# ---------------------------------------------------------------- issues and articles
def issue_key(i):
    return (int(i["volume"]), int(i["issue"]))


ISSUES.sort(key=issue_key, reverse=True)
CURRENT = ISSUES[0] if ISSUES else None


def issue_slug(i):
    return f'v{i["volume"]}i{i["issue"]}'


def issue_name(i):
    return f'Volume {i["volume"]}, Issue {i["issue"]}' + (f' ({esc(i["label"])})' if i.get("label") else "")


def authors_text(a):
    return ", ".join(esc(x["name"]) for x in a.get("authors", []))


def article_url(a, rel=""):
    return f'{rel}article/{a["id"]}.html'


def article_item(a, rel=""):
    links = [f'<a href="{article_url(a, rel)}">Abstract</a>']
    if a.get("pdf"):
        links.append(f'<a href="{rel}{esc(a["pdf"])}">PDF</a>')
    if a.get("doi"):
        links.append(f'<a href="https://doi.org/{esc(a["doi"])}">doi:{esc(a["doi"])}</a>')
    pages = f' &middot; Pages {esc(a["pages"])}' if a.get("pages") else ""
    return f'''<article class="art">
<p class="k" style="margin:0 0 4px;font-size:13px;color:var(--accent);font-weight:700;text-transform:uppercase;letter-spacing:.08em">{esc(a.get("type", "Research article"))}{pages}</p>
<h3><a href="{article_url(a, rel)}">{esc(a["title"])}</a></h3>
<p class="au">{authors_text(a)}</p>
<div class="links">{"".join(links)}</div>
</article>'''


def issue_block(i, rel=""):
    arts = "".join(article_item(a, rel) for a in i.get("articles", []))
    date = f'<span class="note">Published {esc(i["published"])}</span>' if i.get("published") else ""
    return f'''<div class="issue-head"><h2>{issue_name(i)}</h2>{date}</div>
{arts or '<p class="note">Articles for this issue will be listed here.</p>'}'''


FIRST_ISSUE_SLOT = f'''<div class="slot">
<h3>Volume 1, Issue 1: open for submissions</h3>
<p>The first issue is being prepared. Accepted articles will appear here with an abstract page, a free PDF and a citation. Submission deadline: {FIRST_DEADLINE}. Publication date: {FIRST_ISSUE_DATE}.</p>
<div class="row"><a class="btn" href="submit.html">Submit a manuscript</a><a class="btn alt" href="author-guidelines.html">Read the author guidelines</a></div>
</div>'''


# ---------------------------------------------------------------- schema.org
def periodical():
    p = {
        "@type": "Periodical", "@id": SITE_URL + "/#journal", "name": JOURNAL, "alternateName": ABBR,
        "url": SITE_URL + "/", "inLanguage": "en", "isAccessibleForFree": True,
        "license": LICENCE_URL,
        "description": "An international, peer-reviewed, open-access journal on intelligent systems, artificial intelligence and emerging technologies.",
        "publisher": {"@id": SITE_URL + "/#publisher"},
    }
    if CFG.get("eissn"):
        p["issn"] = CFG["eissn"]
    return p


def publisher():
    return {
        "@type": "Organization", "@id": SITE_URL + "/#publisher", "name": PRESS, "url": PRESS_URL + "/",
        "contactPoint": {"@type": "ContactPoint", "contactType": "editorial office", "email": CFG["email"], "telephone": CFG["phone"], "availableLanguage": ["English"]},
    }


# ---------------------------------------------------------------- shared parts
def head(title, desc, path, extra=None, rel="", meta="", image="share-journal.png", image_alt=f"{JOURNAL} ({ABBR})", canonical=None):
    url = canonical or SITE_URL + "/" + ("" if path == "index.html" else path)
    full = f"{JOURNAL} ({ABBR})" if path == "index.html" else f"{title} | {ABBR}"
    graph = [periodical(), publisher()] + (extra or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    forms = ' data-forms="preview"' if PREVIEW else ""
    return f'''<!DOCTYPE html>
<html lang="en"{forms} data-wa="{CFG["whatsapp"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="claude:search" content="Website of NIJISET, an international peer-reviewed open-access journal on intelligent systems and emerging technologies published by NxtGen Skills and Research Press. Authors read the aims and scope, author guidelines and policies, submit a manuscript, and read published issues. Navy pages with a saffron accent and serif headings.">
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{ABBR}">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/img/{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(image_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f2442">
{meta}<link rel="icon" href="{rel}img/logo-nijiset.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Literata:opsz,wght@7..72,600&display=swap">
<link rel="stylesheet" href="{rel}css/style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''


def header(path, rel=""):
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{rel}{h}"{cur if h == path else ""}>{t.replace("&", "&amp;")}</a>' for h, t in NAV)
    return f'''<header class="top"><div class="wrap">
<a class="logo" href="{rel}index.html" aria-label="{ABBR} home">{LOGO}<span>{ABBR}<small>Intl. Journal of Intelligent Systems &amp; Emerging Technologies</small></span></a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" class="nav" aria-label="Main">{links}<a class="cta" href="{rel}submit.html"{cur if path == "submit.html" else ""}>Submit</a></nav>
</div></header>
<main id="main">
'''


def footer(rel=""):
    return f'''</main>
<footer class="band foot-site"><div class="wrap">
<div class="cols">
<div>
<a class="logo" href="{rel}index.html">{LOGO}<span>{ABBR}<small>Intl. Journal of Intelligent Systems &amp; Emerging Technologies</small></span></a>
<p style="margin-top:14px">An international, peer-reviewed, open-access journal published by <a href="{PRESS_URL}/">{PRESS}</a>, India.</p>
<p>e-ISSN: {EISSN}</p>
<p>Editorial office: {EMAIL}<br>{PHONE}</p>
</div>
<div><h2>For authors</h2><ul><li><a href="{rel}aims-scope.html">Aims &amp; scope</a></li><li><a href="{rel}author-guidelines.html">Author guidelines</a></li><li><a href="{rel}submit.html">Submit a manuscript</a></li><li><a href="{rel}policies.html#apc">Publication fee</a></li><li><a href="{rel}join.html">Join as an editor or reviewer</a></li></ul></div>
<div><h2>Policies</h2><ul><li><a href="{rel}policies.html#peer-review">Peer review</a></li><li><a href="{rel}policies.html#ethics">Publication ethics</a></li><li><a href="{rel}policies.html#open-access">Open access &amp; licence</a></li><li><a href="{rel}policies.html#ai">Use of AI tools</a></li><li><a href="{rel}policies.html#privacy">Privacy</a></li></ul></div>
<div>
<h2>Call-for-papers alerts</h2>
<p>Get an email when a new call for papers or a new issue is published.</p>
<form name="alerts" method="POST" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you. You will hear from us when a new call or issue is out.">
<input type="hidden" name="form-name" value="alerts">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<div class="news"><input name="email" type="email" required placeholder="Your email" autocomplete="email" aria-label="Your email"><button class="btn" type="submit">Subscribe</button></div>
<p class="msg" role="status" tabindex="-1"></p>
</form>
</div>
</div>
<div class="base"><span class="cc"><a href="{LICENCE_URL}" rel="license">{CC_BADGE}</a><span>Articles are published under the <a href="{LICENCE_URL}" rel="license">CC BY 4.0</a> licence.</span></span><span>&copy; <span id="year">2026</span> {PRESS}. A unit of Smart Tech Solutions. &middot; <a href="{rel}contact.html">Contact</a></span></div>
</div></footer>
<a class="wa-float" href="{rel}contact.html#whatsapp" data-wa="Hello NIJISET editorial office, I have a question." aria-label="Message the editorial office on WhatsApp">{WA_ICON}</a>
<script src="{rel}js/main.js" defer></script>
</body>
</html>
'''


def page_title(eyebrow, title, lede, crumb, rel=""):
    return f'''<section class="band ptitle"><div class="wrap">
<p class="crumbs"><a href="{rel}index.html">Home</a> / {crumb}</p>
<p class="eyebrow">{eyebrow}</p>
<h1>{title}</h1>
<p class="lede">{lede}</p>
</div></section>
'''


def doc_page(sections):
    """A long page with a sticky table of contents. sections = [(id, heading, html)]."""
    toc = "".join(f'<li><a href="#{i}">{h}</a></li>' for i, h, _ in sections)
    body = "".join(f'<section id="{i}"><h2>{h}</h2>{b}</section>' for i, h, b in sections)
    return f'''<section class="band"><div class="wrap doc">
<nav class="toc" aria-label="On this page"><p>On this page</p><ul>{toc}</ul></nav>
<div>{body}</div>
</div></section>
'''


def cta():
    return f'''<section class="band deep"><div class="wrap row" style="justify-content:space-between">
<div><h2 style="margin:0">Ready to submit your research?</h2><p class="lede" style="margin:8px 0 0">Send your manuscript through the form or by email to {EMAIL}.</p></div>
<div class="row"><a class="btn" href="submit.html">Submit a manuscript</a><a class="btn alt" href="author-guidelines.html">Author guidelines</a></div>
</div></section>
'''


def write(path, html_text, priority="0.7"):
    out = OUT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html_text)
    if not path.startswith("404"):
        PAGES_BUILT.append((path, priority))


# ---------------------------------------------------------------- content shared by pages
SUBJECTS = [
    ("Artificial intelligence and machine learning", ["Machine learning and deep learning", "Explainable and trustworthy AI", "Reinforcement learning", "Optimisation and soft computing", "Fuzzy and evolutionary systems"]),
    ("Generative and agentic AI", ["Large language models", "Generative AI applications", "AI agents and multi-agent systems", "Prompt engineering and retrieval-augmented generation", "Evaluation and safety of AI systems"]),
    ("Perception and language", ["Computer vision and image processing", "Natural language processing", "Speech and audio processing", "Multimodal learning"]),
    ("Intelligent and connected systems", ["Internet of Things and edge AI", "Cyber-physical systems", "Robotics and autonomous systems", "Embedded and intelligent control systems", "Wireless and communication networks"]),
    ("Data, cloud and security", ["Data science and big data analytics", "Cloud, fog and distributed computing", "Cybersecurity and privacy", "Blockchain and distributed ledgers", "Quantum computing and its applications"]),
    ("Applications for society and industry", ["Smart grids, power and energy systems", "Electric vehicles and renewable energy", "Healthcare and biomedical AI", "Smart cities, agriculture and environment", "Industry 4.0 and manufacturing", "AI in education, finance and governance", "Ethics, law and the social impact of AI"]),
]

ARTICLE_TYPES = [
    ("Research article", "Original research with a clear contribution, method, results and discussion.", "4,000 to 8,000 words"),
    ("Review article", "A critical, systematic or state-of-the-art review that organises a field and points to open problems.", "6,000 to 10,000 words"),
    ("Short communication", "A brief report of new findings, a new dataset or early results of clear interest.", "2,000 to 3,500 words"),
    ("Case study", "A well-documented application of intelligent systems in industry, healthcare, education or government.", "3,000 to 6,000 words"),
]

FACTS = [
    ("Publisher", f'<a href="{PRESS_URL}/">{PRESS}</a>, India'),
    ("e-ISSN", EISSN),
    ("Frequency", FREQ),
    ("Peer review", "Double-blind, at least two reviewers"),
    ("Access", "Open access, free to read"),
    ("Licence", f'<a href="{LICENCE_URL}">CC BY 4.0</a>'),
    ("Publication fee (APC)", APC),
    ("Language", "English"),
]


def facts():
    return '<dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in FACTS) + "</dl>"


# ---------------------------------------------------------------- PAGES
def home():
    cover = f'''<div class="cover" aria-hidden="true">
<div class="c-small">International &middot; Peer reviewed &middot; Open access</div>
<div class="c-abbr">{ABBR}</div>
<div class="c-title">International Journal of Intelligent Systems and Emerging Technologies</div>
<hr><div class="c-foot">{issue_name(CURRENT) if CURRENT else "Volume 1, Issue 1"}<br>e-ISSN: {EISSN}</div>
<svg viewBox="0 0 280 70"><g stroke="#1a3d6b" stroke-width="1.4" fill="none" opacity=".7"><path d="M10 55 60 20 110 45 160 15 210 40 270 12"/><path d="M60 20 110 45M110 45l50-30M160 15l50 25"/></g><g fill="#f5b52e"><circle cx="10" cy="55" r="4"/><circle cx="60" cy="20" r="4"/><circle cx="110" cy="45" r="4"/><circle cx="160" cy="15" r="4"/><circle cx="210" cy="40" r="4"/><circle cx="270" cy="12" r="4"/></g></svg>
<div class="c-foot">{PRESS}</div>
</div>'''
    areas = "".join(f'<div class="card top-line"><h3>{t}</h3><p>{", ".join(x for x in items[:4])}, and more.</p></div>' for t, items in SUBJECTS)
    if CURRENT:
        latest = issue_block(CURRENT) + '<p style="margin-top:18px"><a class="btn alt" href="archives.html">All issues</a></p>'
    else:
        latest = FIRST_ISSUE_SLOT
    body = f'''<section class="band hero-band"><div class="wrap hero">
<div>
<p class="eyebrow">International &middot; Peer reviewed &middot; Open access</p>
<h1>{JOURNAL}</h1>
<p class="lede">{ABBR} publishes original research, reviews and case studies on artificial intelligence, intelligent systems and the emerging technologies that are changing industry and society. Every article is free to read and reuse under CC BY 4.0.</p>
<div class="row" style="margin-top:22px"><a class="btn" href="submit.html">Submit a manuscript</a><a class="btn alt" href="aims-scope.html">Aims &amp; scope</a></div>
</div>
{cover}
</div></section>

<section class="band"><div class="wrap">
<h2 class="sr-h">Journal at a glance</h2>
{facts()}
</div></section>

<section class="band deep"><div class="wrap row" style="justify-content:space-between">
<div><p class="eyebrow">Call for editors and reviewers</p><h2 style="margin:0">Join the founding editorial board</h2><p class="lede" style="margin:8px 0 0">We invite an Editor-in-Chief, editors, advisory board members and reviewers from India and around the world.</p></div>
<div class="row"><a class="btn" href="join.html">See the invitation</a></div>
</div></section>

<section class="band tint"><div class="wrap">
<p class="eyebrow">Call for papers</p>
<h2>Now accepting submissions for Volume 1</h2>
<p class="lede">We welcome research articles, reviews, short communications and case studies from researchers, faculty, PhD scholars and industry professionals in India and around the world.</p>
<div class="grid two" style="margin-top:20px">
<div class="card"><h3>Why publish with {ABBR}</h3><ul class="tick">
<li>Double-blind peer review by at least two independent reviewers</li>
<li>Immediate open access: anyone can read, download and cite your work</li>
<li>You keep the copyright to your article (CC BY 4.0)</li>
<li>Clear, published policies on review, ethics and fees</li>
<li>Every article gets its own page with a citation and a free PDF</li>
</ul></div>
<div class="card"><h3>Key dates</h3>
<div class="tablewrap" style="margin:0"><table><tbody>
<tr><th scope="row">Submission deadline, Vol. 1 Issue 1</th><td>{FIRST_DEADLINE}</td></tr>
<tr><th scope="row">First decision</th><td>{ph("target to be announced")}</td></tr>
<tr><th scope="row">Publication</th><td>{FIRST_ISSUE_DATE}</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Submissions are reviewed as they arrive. Accepted articles are published in the next available issue.</p>
</div>
</div>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">Subject areas</p>
<h2>What we publish</h2>
<p class="lede">The journal covers the theory, design and use of intelligent systems. Work that applies AI to real problems in engineering, energy, health, education and governance is especially welcome.</p>
<div class="grid" style="margin-top:22px">{areas}</div>
<p style="margin-top:20px"><a href="aims-scope.html">Read the full aims and scope</a></p>
</div></section>

<section class="band tint"><div class="wrap">
<p class="eyebrow">{"Current issue" if CURRENT else "First issue"}</p>
{latest}
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">How it works</p>
<h2>From submission to publication</h2>
<ol class="steps" style="margin-top:20px">
<li><b>Submit</b>Send your manuscript through the online form or by email.</li>
<li><b>Editorial check</b>The editor checks scope, format and originality (similarity check).</li>
<li><b>Peer review</b>At least two independent experts review it double-blind.</li>
<li><b>Decision and revision</b>You receive the reviews and revise if needed.</li>
<li><b>Publication</b>Your article is published open access with its own page and PDF.</li>
</ol>
<p style="margin-top:18px"><a href="policies.html#peer-review">Read the peer review policy</a></p>
</div></section>

<section class="band tint"><div class="wrap grid two">
<div><p class="eyebrow">Indexing</p><h2>Honest about where we are</h2>
<p>{ABBR} is a new journal. It is not yet indexed in Scopus, Web of Science, DOAJ or any other database, and we will never claim an indexing we do not have. As the journal builds a record of regular, quality issues, we will apply to the indexes that fit it and list each one here only once it is confirmed.</p></div>
<div><p class="eyebrow">Publisher</p><h2>{PRESS}</h2>
<p>{ABBR} is owned and published by {PRESS}, an academic publisher in India that supports authors, researchers and institutions with book publishing and research support.</p>
<p><a href="{PRESS_URL}/">Visit {PRESS}</a></p></div>
</div></section>
{cta()}'''
    write("index.html", head("Home", f"{ABBR} is an international, peer-reviewed, open-access journal on AI, intelligent systems and emerging technologies, published by {PRESS}. Submit your research.", "index.html") + header("index.html") + body + footer(), "1.0")


def aims():
    topics = "".join(f'<div class="card top-line"><h3>{t}</h3><ul class="topics">{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for t, items in SUBJECTS)
    types = "".join(f"<tr><th scope='row'>{t}</th><td>{d}</td><td>{w}</td></tr>" for t, d, w in ARTICLE_TYPES)
    body = page_title("About the journal", "Aims &amp; scope", f"{ABBR} is a forum for rigorous, useful research on intelligent systems and emerging technologies, open to everyone to read.", "Aims &amp; scope") + f'''
<section class="band"><div class="wrap grid two">
<div>
<h2>Aims</h2>
<p>The {JOURNAL} ({ABBR}) publishes high-quality research on how intelligent systems are designed, built, tested and used. It aims to:</p>
<ul class="tick">
<li>publish original, carefully reviewed work on artificial intelligence and the technologies around it;</li>
<li>connect theory with practice, so that new methods are tested on real problems and real data;</li>
<li>give researchers, faculty, PhD scholars and industry professionals in India and abroad a trusted, open venue;</li>
<li>encourage reproducible research by asking authors to share code and data wherever they can;</li>
<li>keep every article free to read and reuse, with clear and fair policies.</li>
</ul>
</div>
<div>
<h2>Journal details</h2>
{facts()}
</div>
</div></section>
<section class="band tint"><div class="wrap">
<h2>Scope</h2>
<p class="lede">We welcome work in the areas below and closely related fields. If you are not sure whether your paper fits, email the editorial office with your title and abstract before you submit.</p>
<div class="grid two" style="margin-top:20px">{topics}</div>
</div></section>
<section class="band"><div class="wrap">
<h2>Article types</h2>
<div class="tablewrap"><table><thead><tr><th scope="col">Type</th><th scope="col">What it is</th><th scope="col">Typical length</th></tr></thead><tbody>{types}</tbody></table></div>
<p class="note">Lengths include the main text but not references, tables or appendices. The editor may accept longer papers when the content needs it.</p>
<h2 style="margin-top:32px">Who should read and publish</h2>
<p>Academic researchers and faculty, PhD and postgraduate scholars, engineers and data scientists in industry, and policy makers who need reliable evidence about AI and emerging technologies.</p>
</div></section>
{cta()}'''
    write("aims-scope.html", head("Aims & Scope", f"Aims, scope, subject areas and article types of {ABBR}: AI, machine learning, generative and agentic AI, IoT, robotics, cybersecurity, smart energy and more.", "aims-scope.html") + header("aims-scope.html") + body + footer(), "0.9")


def board():
    def person(role, slug, note):
        return f'''<div class="person"><div class="avatar">{PERSON_ICON}</div><div><p class="role">{role}</p><h3>Position open</h3><p>{note}</p><p><a href="join.html?role={slug}#apply">Apply<span class="sr-h"> for {role}</span></a></p></div></div>'''
    eic = person("Editor-in-Chief", "editor-in-chief", "A senior researcher to lead the journal")
    managing = person("Managing Editor", "managing-editor", "An organised academic to run the editorial process")
    assoc = person("Associate Editors", "associate-editor", "Subject experts in each of our areas")
    advisory = person("International Advisory Board", "advisory-board", "Experienced academics and industry leaders from any country")
    body = page_title("People", "Editorial board", f"{ABBR} is forming its founding editorial board and invites researchers from India and abroad to apply.", "Editorial board") + f'''
<section class="band"><div class="wrap">
<div class="callout"><p>The editorial board is being formed. Members are listed here only after they have agreed in writing to serve, with their real name, institution and country. We do not list anyone without their consent.</p></div>
<p style="margin-top:20px"><a class="btn" href="join.html">See the invitation and apply</a></p>
<h2 style="margin-top:32px">Open positions</h2>
<div class="board">{eic}{managing}{assoc}{advisory}</div>
</div></section>

<section class="band tint"><div class="wrap grid two">
<div>
<h2>What editors and reviewers do</h2>
<ul class="tick">
<li><b>Editor-in-Chief:</b> sets the direction of the journal and makes final decisions on manuscripts.</li>
<li><b>Associate Editors:</b> manage the review of papers in their subject area and recommend decisions.</li>
<li><b>Advisory Board:</b> advises on scope, quality and the growth of the journal.</li>
<li><b>Reviewers:</b> give a fair, confidential, expert opinion on manuscripts in their field.</li>
</ul>
<p>Editors follow the journal's <a href="policies.html#ethics">publication ethics</a> and <a href="policies.html#conflicts">conflict of interest</a> policies. An editor never handles a paper by a close colleague or by themselves.</p>
</div>
<div class="card top-line" id="join">
<h2>Join the editorial team</h2>
<p>We welcome researchers with a PhD or equivalent experience and a record of publications in our subject areas, from India and from abroad. The invitation page explains each role, who can apply and how members are chosen.</p>
<div class="row"><a class="btn" href="join.html">Read the invitation</a><a class="btn alt" href="join.html?role=reviewer#apply">Become a reviewer</a></div>
</div>
</div></section>'''
    write("editorial-board.html", head("Editorial Board", f"Editorial board of {ABBR}, and how researchers from India and abroad can join as reviewers or editors.", "editorial-board.html") + header("editorial-board.html") + body + footer(), "0.8")


ROLES = [
    ("editor-in-chief", "Editor-in-Chief", "Leads the journal, sets its direction and makes the final decision on every manuscript.", "A senior academic or researcher with a PhD, a strong publication record and editorial or reviewing experience."),
    ("managing-editor", "Managing Editor", "Runs the day-to-day editorial process: first checks, reviewer invitations, reminders and issue planning.", "An organised academic with good written English and some experience of journal publishing."),
    ("associate-editor", "Associate Editor", "Handles papers in one subject area: chooses reviewers, weighs their reports and recommends a decision.", "A PhD or equivalent experience, and publications in the subject area."),
    ("advisory-board", "Advisory Board member", "Advises on scope, quality and growth, and helps the journal reach researchers in their country and field.", "An experienced academic or industry leader from any country."),
    ("reviewer", "Reviewer", "Gives a fair, confidential, expert opinion on papers in their field.", "A PhD, or a research scholar or professional with relevant publications."),
]


def join():
    title = "Call for editors, board members and reviewers"
    share_text = f"{ABBR}, a new international open-access journal on AI, intelligent systems and emerging technologies, invites editors, advisory board members and reviewers. Read the invitation and apply: {JOIN_URL}"
    q = lambda t: urllib.parse.quote(t, safe="")
    cards = "".join(f'''<div class="card top-line"><h3>{name}</h3><p>{does}</p><p class="note"><b>Suits:</b> {who}</p><p style="margin-top:auto"><a href="?role={slug}#apply" data-role="{slug}">Apply<span class="sr-h"> as {name}</span></a></p></div>''' for slug, name, does, who in ROLES)
    opts = "".join(f'<option value="{name}" data-slug="{slug}">{name}</option>' for slug, name, _, _ in ROLES)
    subj = "".join(f"<option>{t}</option>" for t, _ in SUBJECTS)
    body = page_title("Invitation", "Join the founding editorial board", f"{ABBR} is a new international, open-access journal on artificial intelligence, intelligent systems and emerging technologies. We invite editors, advisory board members and reviewers from India and around the world.", "Join the board").replace("</div></section>", '<div class="row" style="margin-top:22px"><a class="btn" href="#apply">Apply now</a><a class="btn alt" href="#roles">See the roles</a></div>\n</div></section>', 1) + f'''
<section class="band"><div class="wrap" id="roles">
<h2>Roles open now</h2>
<p class="lede">Choose the role that fits your experience. You can apply for one role and tell us if you would consider another.</p>
<div class="grid three" style="margin-top:22px">{cards}</div>
</div></section>

<section class="band tint"><div class="wrap grid two">
<div>
<h2>What members receive</h2>
<ul class="tick">
<li>A part in shaping a new journal from its first issue</li>
<li>Your name, institution and academic profile on the journal's website</li>
<li>An appointment letter from the publisher</li>
<li>Experience of editorial work and peer review in your field</li>
</ul>
<p>These are honorary, unpaid roles. There is no fee to apply or to serve, and no member is asked to bring in papers or payments.</p>
</div>
<div>
<h2>What we ask of members</h2>
<ul class="tick">
<li>Fair, confidential and timely work on each paper</li>
<li>Respect for our <a href="policies.html#ethics">publication ethics</a>, based on COPE guidance</li>
<li>Openness about any <a href="policies.html#conflicts">conflict of interest</a></li>
<li>Decisions made on quality alone, never on fees or connections</li>
</ul>
</div>
</div></section>

<section class="band"><div class="wrap">
<h2>How members are chosen</h2>
<ol class="steps" style="margin-top:20px">
<li><b>Apply</b>Fill in the form below with a link to your academic profile.</li>
<li><b>Review</b>We check your profile, publications and subject area.</li>
<li><b>Discuss</b>If there is a match, we email you to agree the role, duties and term.</li>
<li><b>Confirm</b>You are listed on the website only after you agree in writing.</li>
</ol>
<div class="callout" style="margin-top:22px"><p><b>Where the journal stands today:</b> {ABBR} is new. The first issue is being prepared, there is no ISSN yet, and the journal is not indexed in any database. We would rather you know this before you apply.</p></div>
</div></section>

<section class="band tint"><div class="wrap grid two" style="align-items:start">
<div class="formbox" id="apply">
<h2>Apply to join</h2>
<form name="editorial-application" method="POST" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you. We have received your application. The editorial office will review your profile and reply by email.">
<input type="hidden" name="form-name" value="editorial-application">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<label>Role<select name="role" id="j-role" required><option value="">Choose one</option>{opts}</select></label>
<div class="f2">
<label>Full name<input name="name" id="j-name" required autocomplete="name"></label>
<label>Highest qualification<input name="qualification" id="j-qual" required placeholder="e.g. PhD in Computer Science"></label>
</div>
<label>Email<span class="hint">Your institutional email, if you have one</span><input name="email" id="j-email" type="email" required autocomplete="email"></label>
<label>Phone or WhatsApp <span class="opt">(optional, with country code)</span><input name="phone" id="j-phone" type="tel" autocomplete="tel"></label>
<div class="f2">
<label>Designation<input name="designation" id="j-des" required placeholder="e.g. Associate Professor" autocomplete="organization-title"></label>
<label>Country<input name="country" id="j-country" required autocomplete="country-name"></label>
</div>
<label>Institution or organisation<input name="institution" id="j-inst" required autocomplete="organization"></label>
<label>Main subject area<select name="subject" id="j-subject" required><option value="">Choose one</option>{subj}</select></label>
<label>Areas of expertise<input name="expertise" id="j-exp" required placeholder="e.g. deep learning, smart grids"></label>
<label>Link to your academic profile<span class="hint">Google Scholar, ORCID, Scopus or your institution's page</span><input name="profile" id="j-profile" required inputmode="url" autocapitalize="none" spellcheck="false"></label>
<label>Editorial or reviewing experience, and anything else <span class="opt">(optional)</span><textarea name="experience" id="j-more" style="min-height:100px"></textarea></label>
<label class="check"><input type="checkbox" name="consent" id="j-consent" value="yes" required><span>The details above are true, and the editorial office may use them to consider my application, as described in the <a href="policies.html#privacy">privacy policy</a>.</span></label>
<button class="btn" type="submit">Send my application</button>
<p class="msg" role="status" tabindex="-1"></p>
</form>
</div>
<div class="ways">
<div><h3>Share this invitation</h3><p>Know a colleague who would be a good editor or reviewer? Please pass this on.</p>
<p><a href="{JOIN_URL}">{JOIN_URL.split("//")[1]}</a></p>
<div class="row"><a class="btn wa" href="https://wa.me/?text={q(share_text)}" target="_blank" rel="noopener">WhatsApp</a><a class="btn alt" href="https://www.linkedin.com/sharing/share-offsite/?url={q(JOIN_URL)}" target="_blank" rel="noopener">LinkedIn</a><a class="btn alt" href="mailto:?subject={q(f"Invitation to join the editorial board of {ABBR}")}&amp;body={q(share_text)}">Email</a><button class="btn alt" type="button" data-copy="{JOIN_URL}">Copy link</button></div></div>
<div><h3>Apply by email</h3><p>Prefer email? Send your CV, the role you want and a link to your profile to {EMAIL}.</p></div>
<div><h3>Questions?</h3><p>Message the editorial office on WhatsApp or call {PHONE}.</p><a class="btn wa" href="contact.html" data-wa="Hello NIJISET editorial office, I have a question about joining the editorial board.">Ask on WhatsApp</a></div>
</div>
</div></section>'''
    write("join.html", head(title, f"{ABBR}, a new international open-access journal on AI and emerging technologies, invites editors, advisory board members and reviewers. See the roles and apply.", "join.html", image="share-join.png", image_alt=f"Invitation to join the founding editorial board of {ABBR}", canonical=JOIN_URL) + header("join.html") + body + footer(), "0.9")


def guidelines():
    types = "".join(f"<li><b>{t}</b> ({w}): {d}</li>" for t, d, w in ARTICLE_TYPES)
    sections = [
        ("before", "Before you submit", f'''<p>Please check that your manuscript:</p><ul class="tick">
<li>fits the journal's <a href="aims-scope.html">aims and scope</a>;</li>
<li>is your own original work, has not been published before, and is not under review at another journal;</li>
<li>has been read and approved by every author;</li>
<li>follows the formatting rules on this page;</li>
<li>has an overall similarity of 15% or less (excluding references) and no more than 2% from any single source.</li>
</ul>
<p>A preprint on a server such as arXiv or SSRN is not prior publication. Tell us about it in your cover letter.</p>'''),
        ("types", "Article types", f"<ul>{types}</ul>"),
        ("format", "Manuscript format", f'''<ul>
<li><b>File:</b> Microsoft Word (.docx) for review. LaTeX users may send a PDF for review and the source files after acceptance.</li>
<li><b>Template:</b> the journal template will be available here: {ph("template download link to be added")}. Until then, follow the rules below.</li>
<li><b>Page:</b> A4, single column, 2.5 cm margins, 1.5 line spacing, page numbers and line numbers.</li>
<li><b>Font:</b> Times New Roman 12 pt for text; 10 pt for tables and captions.</li>
<li><b>Language:</b> clear English, British or American used consistently. Please have the paper checked for language before you submit.</li>
<li><b>Units:</b> SI units throughout.</li>
</ul>'''),
        ("structure", "Structure of the manuscript", '''<ol>
<li><b>Title:</b> short and specific, without unexplained abbreviations.</li>
<li><b>Abstract:</b> 150 to 250 words, with the problem, method, main results and conclusion. No references.</li>
<li><b>Keywords:</b> 4 to 6 keywords.</li>
<li><b>Introduction:</b> the problem, why it matters, and your contributions.</li>
<li><b>Related work:</b> a critical review of the most relevant studies.</li>
<li><b>Methods:</b> enough detail for another researcher to repeat the work.</li>
<li><b>Results and discussion:</b> results compared fairly with suitable baselines, with their limits stated.</li>
<li><b>Conclusion:</b> what was found and what should be done next.</li>
<li><b>Declarations:</b> funding, conflicts of interest, data and code availability, use of AI tools, and author contributions (see below).</li>
<li><b>References</b></li>
</ol>
<p>Review articles may use their own structure, but must explain how the literature was searched and selected.</p>'''),
        ("blind", "Preparing for double-blind review", '''<p>Send two files:</p><ul>
<li><b>Title page:</b> title, all authors' full names, affiliations, emails and ORCID iDs, the corresponding author, and the declarations.</li>
<li><b>Anonymous manuscript:</b> the full paper with no author names, affiliations or acknowledgements. Cite your own earlier work in the third person ("Kumar et al. [5] showed...") and remove names from the file properties.</li>
</ul>'''),
        ("figures", "Figures, tables and equations", '''<ul>
<li>Number figures and tables in the order they are cited, each with a caption that explains it without the text.</li>
<li>Figures should be clear at print size: at least 300 dpi for images, or vector formats for charts and diagrams.</li>
<li>Make tables with the table tool, not as pictures.</li>
<li>Type equations with the Word equation editor or LaTeX, and number them in round brackets.</li>
<li>If you use a figure from another source, you must have permission and must cite it.</li>
</ul>'''),
        ("references", "References", '''<p>Use the <b>IEEE</b> reference style: number references in square brackets [1] in the order they appear, and list them in that order at the end. Give DOIs where they exist. Cite peer-reviewed sources wherever possible, and check that every reference is real and supports the sentence it is attached to.</p>
<p class="cite">[1] A. Author, B. Author, and C. Author, "Title of the article," <i>Journal Name</i>, vol. 10, no. 2, pp. 100&ndash;110, 2025, doi: 10.xxxx/xxxxx.</p>'''),
        ("declarations", "Declarations", f'''<ul>
<li><b>Funding:</b> name every funder and grant number, or state that the work received no funding.</li>
<li><b>Conflicts of interest:</b> declare any financial or personal interest that could be seen to affect the work, or state that there are none.</li>
<li><b>Data and code availability:</b> say where the data and code can be found (for example GitHub or Zenodo), or why they cannot be shared.</li>
<li><b>Use of AI tools:</b> describe any use of generative AI in writing or analysis (see the <a href="policies.html#ai">AI policy</a>).</li>
<li><b>Ethics approval and consent:</b> for research with people, patient data or animals, give the approving committee and reference number.</li>
<li><b>Author contributions:</b> who did what, using the CRediT roles if you wish.</li>
</ul>'''),
        ("after", "After acceptance", f'''<ul>
<li>You will be asked to send the final files and to sign the publishing agreement (you keep the copyright; the article is published under CC BY 4.0).</li>
<li>The publication fee is payable only after acceptance. See <a href="policies.html#apc">publication fee</a>.</li>
<li>You will receive proofs to check. Only small corrections are possible at this stage.</li>
<li>Your article is then published online with its own page and PDF, free to everyone.</li>
</ul>'''),
    ]
    body = page_title("For authors", "Author guidelines", "How to prepare your manuscript for submission to " + ABBR + ". Following these rules speeds up review.", "Author guidelines") + doc_page(sections) + cta()
    write("author-guidelines.html", head("Author Guidelines", f"How to prepare and format a manuscript for {ABBR}: article types, structure, double-blind files, figures, IEEE references and declarations.", "author-guidelines.html") + header("author-guidelines.html") + body + footer(), "0.9")


def policies():
    sections = [
        ("peer-review", "Peer review", f'''<p>{ABBR} uses <b>double-blind peer review</b>: reviewers do not know who the authors are, and authors do not know who the reviewers are.</p>
<ol>
<li><b>Editorial screening:</b> the editor checks every new manuscript for scope, format, quality and similarity. Papers that are out of scope or below the journal's standard are declined without review, quickly.</li>
<li><b>Review:</b> the handling editor invites at least two independent experts. Reviewers may not be from the authors' institution, and may not be recent co-authors.</li>
<li><b>Decision:</b> based on the reviews, the editor decides to accept, ask for minor or major revision, or reject. Reviewers' comments are always sent to the authors.</li>
<li><b>Revision:</b> authors reply to each comment in a response letter. Major revisions usually go back to the reviewers.</li>
<li><b>Final decision:</b> the Editor-in-Chief makes the final decision. Fees or the authors' connections never affect it.</li>
</ol>
<p>Target times: first decision {ph("to be announced")}; publication after acceptance {ph("to be announced")}.</p>
<p>Manuscripts written by an editor of the journal are handled by another editor, and the author editor has no access to the review.</p>'''),
        ("ethics", "Publication ethics", f'''<p>{ABBR} follows the <a href="https://publicationethics.org/core-practices">Core Practices</a> and flowcharts of the Committee on Publication Ethics (COPE) in handling all ethical questions.</p>
<h3>Authors must</h3><ul>
<li>submit only original work, and cite the work of others properly;</li>
<li>not submit the same paper to more than one journal at a time;</li>
<li>list as authors only those who made a real contribution, and agree the author list before submission;</li>
<li>report data honestly, and never fabricate, falsify or manipulate data or images;</li>
<li>declare funding and conflicts of interest, and correct errors they find later.</li>
</ul>
<h3>Reviewers must</h3><ul>
<li>keep manuscripts confidential, and not use unpublished work for their own research;</li>
<li>decline if they have a conflict of interest or lack the expertise;</li>
<li>give fair, constructive and timely reviews, and not upload manuscripts to AI tools.</li>
</ul>
<h3>Editors must</h3><ul>
<li>judge manuscripts only on their merit, regardless of the authors' gender, religion, nationality or institution;</li>
<li>keep the review confidential and decline papers where they have a conflict of interest.</li>
</ul>'''),
        ("plagiarism", "Plagiarism and similarity checks", '''<p>Every submission is checked with similarity-detection software before review. As a guide, the overall similarity should be 15% or less (excluding references), with no more than 2% from a single source. The editor reads the report and does not rely on the number alone. Copying text, ideas, figures or data without credit, and reusing your own published text without citing it, are plagiarism. Plagiarised papers are rejected, and if found after publication they are retracted.</p>'''),
        ("ai", "Use of AI tools", '''<ul>
<li>Generative AI tools (such as ChatGPT, Claude or Gemini) cannot be listed as authors, because they cannot take responsibility for the work.</li>
<li>Authors may use AI tools to improve language or to help with code and analysis, but must describe that use in the declarations section and remain fully responsible for the content.</li>
<li>AI-generated images or data must not be presented as real results.</li>
<li>Reviewers and editors must not upload manuscripts or reviews to AI tools, as this breaks confidentiality.</li>
</ul>'''),
        ("open-access", "Open access and licence", f'''<p>{ABBR} is a fully open-access journal. All articles are free to read, download, share and cite from the day they are published, with no subscription or registration.</p>
<p class="cc">{CC_BADGE}<span>Articles are published under the <a href="{LICENCE_URL}">Creative Commons Attribution 4.0 International licence (CC BY 4.0)</a>. Anyone may share and adapt the work for any purpose, as long as they give proper credit to the authors and the journal.</span></p>'''),
        ("copyright", "Copyright", '''<p>Authors keep the copyright to their articles. On acceptance, authors grant the journal a licence to publish the article first and to distribute it under CC BY 4.0. Authors may post the published version anywhere, including institutional repositories, personal websites and academic networks, with a link to the journal's article page.</p>'''),
        ("apc", "Publication fee (APC)", f'''<div class="tablewrap"><table><thead><tr><th scope="col">Item</th><th scope="col">Fee</th></tr></thead><tbody>
<tr><th scope="row">Submission and peer review</th><td>Free</td></tr>
<tr><th scope="row">Publication, authors in India</th><td>{cfg_or_ph("apc_india")} per accepted paper</td></tr>
<tr><th scope="row">Publication, authors outside India</th><td>{cfg_or_ph("apc_abroad")} per accepted paper</td></tr>
<tr><th scope="row">DOI</th><td>To be introduced</td></tr>
</tbody></table></div>
<ul>
<li>No fee is charged for submission or review. The publication fee is payable only after a paper has been accepted.</li>
<li>Paying a fee never guarantees acceptance, and the editors' decisions are made without knowing whether an author can pay.</li>
<li>Waivers or discounts may be given to authors who cannot pay, especially students and authors from low-income countries. Ask the editorial office before you submit.</li>
<li>There are no hidden charges. Any fee is shown here before you submit.</li>
</ul>'''),
        ("conflicts", "Conflicts of interest", '''<p>Authors, reviewers and editors must declare any financial, professional or personal interest that could affect, or be seen to affect, their judgement. Editors and reviewers with a conflict must not handle the manuscript.</p>'''),
        ("data", "Data and code sharing", '''<p>We encourage authors to share the data and code behind their results in a public repository (for example GitHub, Zenodo or Kaggle) and to cite it in the paper. If data cannot be shared, for example for privacy reasons, authors should say why and how it can be requested.</p>'''),
        ("corrections", "Corrections, retractions and appeals", f'''<ul>
<li><b>Corrections:</b> errors that do not change the conclusions are fixed with a published correction linked to the article.</li>
<li><b>Retractions:</b> articles with serious errors, plagiarism, fabricated data or unethical research are retracted, following COPE guidance. The retraction notice stays online and the article is marked "Retracted".</li>
<li><b>Appeals:</b> authors may appeal a decision once, by email to {EMAIL}, explaining why the decision should be changed. The appeal is considered by an editor who did not handle the paper.</li>
<li><b>Complaints:</b> complaints about the journal's process are acknowledged within a week and handled by the Editor-in-Chief.</li>
</ul>'''),
        ("archiving", "Archiving", f'''<p>Every published article is kept permanently on this website as a PDF and an abstract page. We also plan to deposit articles in a long-term digital preservation service: {ph("archiving service to be announced")}.</p>'''),
        ("advertising", "Advertising and marketing", '''<p>The journal does not sell advertising, and does not send unsolicited bulk emails asking for papers. Calls for papers are sent only to people who have subscribed.</p>'''),
        ("privacy", "Privacy", f'''<p>The names, contact details and career details given to this journal are used only for the journal's work: handling manuscripts and reviews, considering applications to join the editorial board, and sending alerts you asked for. They are never sold or shared with third parties. Forms on this site are processed by our website host (Netlify). To see, correct or delete your data, or to unsubscribe from alerts, email {EMAIL}.</p>'''),
    ]
    body = page_title("Policies", "Journal policies", f"How {ABBR} handles peer review, ethics, open access, fees and corrections. These policies apply to every manuscript.", "Policies") + doc_page(sections)
    write("policies.html", head("Policies", f"Peer review, publication ethics (COPE), AI use, open access CC BY 4.0, copyright, publication fee, corrections and privacy policies of {ABBR}.", "policies.html") + header("policies.html") + body + footer(), "0.8")


def submit():
    subj = "".join(f"<option>{t}</option>" for t, _ in SUBJECTS)
    types = "".join(f"<option>{t}</option>" for t, _, _ in ARTICLE_TYPES)
    body = page_title("For authors", "Submit a manuscript", "Send your manuscript through the form below, or by email to the editorial office. Submission and review are free.", "Submit") + f'''
<section class="band"><div class="wrap grid two" style="align-items:start">
<div class="formbox">
<h2>Online submission</h2>
<form name="submission" method="POST" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you. Your manuscript has been received. The editorial office will email you an acknowledgement with a manuscript number.">
<input type="hidden" name="form-name" value="submission">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<fieldset><legend>Corresponding author</legend>
<div class="f2"><label>Full name<input name="name" required autocomplete="name"></label>
<label>Email<input name="email" type="email" required autocomplete="email"></label></div>
<div class="f2"><label>Phone or WhatsApp <span class="opt">(optional)</span><input name="phone" type="tel" autocomplete="tel"></label>
<label>ORCID iD <span class="opt">(optional)</span><input name="orcid" placeholder="0000-0000-0000-0000"></label></div>
<div class="f2"><label>Institution<input name="institution" required autocomplete="organization"></label>
<label>Country<input name="country" required autocomplete="country-name"></label></div>
<label>Co-authors <span class="opt">(optional)</span><span class="hint">Names, institutions and emails, one per line</span><textarea name="coauthors" style="min-height:90px"></textarea></label>
</fieldset>
<fieldset><legend>Manuscript</legend>
<label>Title<input name="title" required></label>
<div class="f2"><label>Article type<select name="type" required><option value="">Choose one</option>{types}</select></label>
<label>Subject area<select name="subject" required><option value="">Choose one</option>{subj}</select></label></div>
<label>Abstract<textarea name="abstract" required></textarea></label>
<label>Keywords<input name="keywords" required placeholder="4 to 6 keywords, separated by commas"></label>
<label>Anonymous manuscript (.docx or .pdf)<span class="hint">No author names in the file. Up to 8 MB in total for both files.</span><input name="manuscript" type="file" required accept=".doc,.docx,.pdf" data-max-mb="8"></label>
<label>Title page with author details (.docx or .pdf)<input name="titlepage" type="file" required accept=".doc,.docx,.pdf" data-max-mb="8"></label>
<label>Cover letter or note to the editor <span class="opt">(optional)</span><textarea name="note" style="min-height:90px"></textarea></label>
<label>Suggested reviewers <span class="opt">(optional)</span><span class="hint">Name, institution and email. Not from your institution or recent co-authors.</span><textarea name="reviewers" style="min-height:90px"></textarea></label>
</fieldset>
<fieldset><legend>Declarations</legend>
<label class="check"><input type="checkbox" name="original" value="yes" required><span>This work is original, has not been published before and is not under review at another journal.</span></label>
<label class="check"><input type="checkbox" name="authors_agree" value="yes" required><span>All authors have read and approved this submission.</span></label>
<label class="check"><input type="checkbox" name="ethics" value="yes" required><span>I have read the <a href="policies.html#ethics">publication ethics</a> and <a href="policies.html#ai">AI use</a> policies and have declared funding, conflicts of interest and any use of AI tools.</span></label>
<label class="check"><input type="checkbox" name="licence" value="yes" required><span>If accepted, I agree that the article will be published open access under CC BY 4.0, and I have read the <a href="policies.html#apc">publication fee</a> policy.</span></label>
</fieldset>
<button class="btn" type="submit">Submit manuscript</button>
<p class="msg" role="status" tabindex="-1"></p>
</form>
</div>
<div class="ways">
<div><h3>Submit by email</h3><p>Prefer email, or are your files larger than 8 MB? Send the anonymous manuscript, the title page and a short cover letter to {EMAIL} with the subject "New submission: your paper title".</p><a class="btn alt" href="mailto:{CFG["email"]}?subject=New%20submission%3A%20">Email the editorial office</a></div>
<div><h3>Before you submit</h3><ul class="tick"><li>Fits the <a href="aims-scope.html">aims and scope</a></li><li>Follows the <a href="author-guidelines.html">author guidelines</a></li><li>Anonymous manuscript and separate title page</li><li>References in IEEE style</li><li>Declarations included</li></ul></div>
<div><h3>What happens next</h3><p>You will receive an acknowledgement with a manuscript number by email. The editor screens every paper, and papers that pass go to double-blind peer review. You can ask about your paper's status at any time by email, quoting the manuscript number.</p></div>
<div id="whatsapp"><h3>Questions?</h3><p>Message the editorial office on WhatsApp or call {PHONE}.</p><a class="btn wa" href="contact.html" data-wa="Hello NIJISET editorial office, I have a question about submitting a paper.">WhatsApp the editorial office</a></div>
</div>
</div></section>'''
    write("submit.html", head("Submit a Manuscript", f"Submit your research article, review or case study to {ABBR} online or by email. Free submission and double-blind peer review.", "submit.html") + header("submit.html") + body + footer(), "0.9")


def current_issue():
    content = issue_block(CURRENT) if CURRENT else FIRST_ISSUE_SLOT
    body = page_title("Issues", "Current issue", "Every article is free to read and download.", "Current issue") + f'''
<section class="band"><div class="wrap narrow">{content}
<p style="margin-top:24px"><a href="archives.html">Browse all issues</a></p></div></section>'''
    write("current-issue.html", head("Current Issue", f"The current issue of {ABBR}, with free PDFs of every article.", "current-issue.html") + header("current-issue.html") + body + footer(), "0.9")


def archives():
    if ISSUES:
        items = "".join(f'<li><a href="issue/{issue_slug(i)}.html"><b>{issue_name(i)}</b><br><span class="note">{len(i.get("articles", []))} articles</span></a></li>' for i in ISSUES)
        content = f'<ul class="arch">{items}</ul>'
    else:
        content = '<div class="slot"><h3>No issues published yet</h3><p>Past issues will be listed here, newest first, once the first issue is published.</p><a class="btn alt" href="current-issue.html">About the first issue</a></div>'
    body = page_title("Issues", "Archives", f"All published issues of {ABBR}, newest first.", "Archives") + f'<section class="band"><div class="wrap">{content}</div></section>'
    write("archives.html", head("Archives", f"All published issues of {ABBR}.", "archives.html") + header("archives.html") + body + footer(), "0.7")
    for i in ISSUES:
        rel = "../"
        body = page_title("Archives", issue_name(i), f"{len(i.get('articles', []))} articles, free to read.", f'<a href="{rel}archives.html">Archives</a> / {issue_name(i)}', rel)
        body += f'<section class="band"><div class="wrap narrow">{issue_block(i, rel)}</div></section>'
        write(f"issue/{issue_slug(i)}.html", head(issue_name(i), f"{issue_name(i)} of {ABBR}.", f"issue/{issue_slug(i)}.html", rel=rel) + header("", rel) + body + footer(rel), "0.6")
        for a in i.get("articles", []):
            article_page(i, a)


def article_page(i, a):
    rel = "../"
    path = f"article/{a['id']}.html"
    url = SITE_URL + "/" + path
    pub = a.get("published") or i.get("published", "")
    first, _, last = (a.get("pages") or "").partition("-")
    m = [("citation_title", a["title"]), ("citation_journal_title", JOURNAL), ("citation_journal_abbrev", ABBR),
         ("citation_publisher", PRESS), ("citation_volume", i["volume"]), ("citation_issue", i["issue"]),
         ("citation_language", "en"), ("citation_abstract_html_url", url), ("DC.rights", LICENCE_URL)]
    for au in a.get("authors", []):
        m.append(("citation_author", au["name"]))
        if au.get("affiliation"):
            m.append(("citation_author_institution", au["affiliation"]))
        if au.get("orcid"):
            m.append(("citation_author_orcid", au["orcid"]))
    if pub:
        m.append(("citation_publication_date", pub.replace("-", "/")))
    if CFG.get("eissn"):
        m.append(("citation_issn", CFG["eissn"]))
    if first:
        m.append(("citation_firstpage", first))
    if last:
        m.append(("citation_lastpage", last))
    if a.get("doi"):
        m.append(("citation_doi", a["doi"]))
    if a.get("pdf"):
        m.append(("citation_pdf_url", SITE_URL + "/" + a["pdf"]))
    for k in a.get("keywords", []):
        m.append(("citation_keywords", k))
    meta = "".join(f'<meta name="{k}" content="{esc(v)}">\n' for k, v in m)
    schema = {
        "@type": "ScholarlyArticle", "headline": a["title"][:110], "name": a["title"], "url": url,
        "author": [{"@type": "Person", "name": au["name"], **({"affiliation": {"@type": "Organization", "name": au["affiliation"]}} if au.get("affiliation") else {})} for au in a.get("authors", [])],
        "abstract": a.get("abstract", ""), "keywords": ", ".join(a.get("keywords", [])), "inLanguage": "en",
        "license": LICENCE_URL, "isAccessibleForFree": True, "publisher": {"@id": SITE_URL + "/#publisher"},
        "isPartOf": {"@type": "PublicationIssue", "issueNumber": str(i["issue"]),
                     "isPartOf": {"@type": "PublicationVolume", "volumeNumber": str(i["volume"]), "isPartOf": {"@id": SITE_URL + "/#journal"}}},
    }
    if pub:
        schema["datePublished"] = pub
    if a.get("doi"):
        schema["sameAs"] = "https://doi.org/" + a["doi"]
    authors = "".join(f'<li>{esc(au["name"])}{" &middot; " + esc(au["affiliation"]) if au.get("affiliation") else ""}{f" &middot; <a href=\"https://orcid.org/{esc(au["orcid"])}\">ORCID</a>" if au.get("orcid") else ""}</li>' for au in a.get("authors", []))
    dates = [(k.title(), a[k]) for k in ("received", "accepted", "published") if a.get(k)]
    dl = "".join(f"<dt>{k}</dt><dd>{esc(v)}</dd>" for k, v in dates)
    year = pub[:4] if pub else ""
    cite = f'{authors_text(a)}, &ldquo;{esc(a["title"])},&rdquo; <i>{JOURNAL}</i>, vol. {i["volume"]}, no. {i["issue"]}' + (f', pp. {esc(a["pages"])}' if a.get("pages") else "") + (f", {year}" if year else "") + (f', doi: {esc(a["doi"])}' if a.get("doi") else "") + "."
    pdf = f'<a class="btn" href="{rel}{esc(a["pdf"])}">Download PDF</a>' if a.get("pdf") else ""
    doi = f'<a class="btn alt" href="https://doi.org/{esc(a["doi"])}">doi:{esc(a["doi"])}</a>' if a.get("doi") else ""
    kw = "".join(f'<span class="tag">{esc(k)}</span>' for k in a.get("keywords", []))
    body = page_title(esc(a.get("type", "Research article")), esc(a["title"]), authors_text(a), f'<a href="{rel}issue/{issue_slug(i)}.html">{issue_name(i)}</a>', rel) + f'''
<section class="band"><div class="wrap narrow">
<div class="row" style="margin-bottom:22px">{pdf}{doi}</div>
<h2>Authors</h2><ul>{authors}</ul>
<h2>Abstract</h2><p class="abstract">{esc(a.get("abstract", ""))}</p>
<p>{kw}</p>
<dl class="meta-list"><dt>Issue</dt><dd><a href="{rel}issue/{issue_slug(i)}.html">{issue_name(i)}</a></dd>{f"<dt>Pages</dt><dd>{esc(a['pages'])}</dd>" if a.get("pages") else ""}{dl}<dt>Licence</dt><dd><a href="{LICENCE_URL}" rel="license">CC BY 4.0</a></dd></dl>
<h2>How to cite</h2><p class="cite">{cite}</p>
</div></section>'''
    write(path, head(a["title"], (a.get("abstract", "") or a["title"])[:155], path, [schema], rel, meta) + header("", rel) + body + footer(rel), "0.6")


def contact():
    body = page_title("Contact", "Contact the editorial office", "Questions about scope, submissions, review status or joining the board? We reply to every message.", "Contact") + f'''
<section class="band"><div class="wrap grid two" style="align-items:start">
<div class="ways">
<div><h3>Email</h3><p>Papers and reviews: {EMAIL}<br>General questions: {EMAIL_INFO}</p><p class="note">For a submission, please quote your manuscript number if you have one.</p></div>
<div id="whatsapp"><h3>WhatsApp and phone</h3><p>{PHONE}</p><a class="btn wa" href="#" data-wa="Hello NIJISET editorial office, I have a question.">Message us on WhatsApp</a></div>
<div><h3>Postal address</h3><p>Editorial Office, {ABBR}<br>{PRESS}<br>{ph("Address to be added")}</p></div>
<div><h3>Publisher</h3><p><a href="{PRESS_URL}/">{PRESS}</a></p></div>
</div>
<div class="formbox">
<h2>Send a message</h2>
<form name="enquiry" method="POST" data-netlify="true" netlify-honeypot="company" data-form data-ok="Thank you. The editorial office will reply by email soon.">
<input type="hidden" name="form-name" value="enquiry">
<p class="hp"><label>Leave empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<div class="f2"><label>Name<input name="name" required autocomplete="name"></label>
<label>Email<input name="email" type="email" required autocomplete="email"></label></div>
<label>Topic<select id="e-topic" name="topic" required><option value="">Choose one</option><option value="scope">Is my paper in scope?</option><option value="status">Status of my submission</option><option value="reviewer">Reviewing or joining the board</option><option value="fee">Publication fee or waiver</option><option value="institution">Partnership or conference proceedings</option><option value="other">Something else</option></select></label>
<label>Manuscript number <span class="opt">(if you have one)</span><input name="manuscript_no"></label>
<label>Message<textarea name="message" required></textarea></label>
<button class="btn" type="submit">Send message</button>
<p class="msg" role="status" tabindex="-1"></p>
</form>
</div>
</div></section>'''
    write("contact.html", head("Contact", f"Contact the {ABBR} editorial office by email, WhatsApp or the enquiry form.", "contact.html") + header("contact.html") + body + footer(), "0.6")


def not_found():
    body = page_title("Error 404", "Page not found", "The page you were looking for is not here. It may have moved.", "Not found") + '<section class="band"><div class="wrap row"><a class="btn" href="/index.html">Go to the home page</a><a class="btn alt" href="/archives.html">Browse issues</a></div></section>'
    # absolute paths so the 404 page works at any URL depth
    write("404.html", head("Page not found", "Page not found.", "404.html", rel="/") + header("", "/") + body + footer("/"))


def extras():
    urls = "".join(f"<url><loc>{SITE_URL}/{'' if p == 'index.html' else 'join' if p == 'join.html' else p}</loc><priority>{pr}</priority></url>" for p, pr in PAGES_BUILT)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")


if __name__ == "__main__":
    for d in ("article", "issue"):
        shutil.rmtree(OUT / d, ignore_errors=True)
    home(); aims(); board(); join(); guidelines(); policies(); submit(); current_issue(); archives(); contact(); not_found(); extras()
    print(f"Built {len(PAGES_BUILT) + 1} pages into {OUT}" + (" (preview: forms do not send)" if PREVIEW else ""))
