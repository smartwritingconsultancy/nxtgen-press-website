#!/usr/bin/env python3
"""Writes one syllabus document (HTML, ready to import into Google Docs or Word) per course.
Run: python3 syllabus_docs.py OUTPUT_FOLDER"""
import pathlib
import sys

from build import BRAND, CFG, JOBS_NOTE, PROGRAMMES
from courses import COURSES


def bullets(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def jobs(items):
    return "<ul>" + "".join(f"<li><b>{t}:</b> {d}</li>" for t, d in items) + "</ul>"


def syllabus(p):
    c = COURSES[p["id"]]
    cell = 'style="border:1px solid #c9cfe8;padding:7px;vertical-align:top"'
    head = 'style="border:1px solid #c9cfe8;padding:7px;background-color:#e8ebfb;text-align:left"'
    rows = "".join(f'<tr><td {cell}><b>Day {n}</b></td><td {cell}><b>{t}</b>{bullets(topics)}</td><td {cell}>{practice}</td></tr>'
                   for n, (t, topics, practice) in enumerate(c["days"], 1))
    versions = "".join(f"<tr><td {cell}><b>{a}</b></td><td {cell}>{b}</td></tr>" for a, b in [
        ("1 day", c["one"]), ("2 days", c["two"]), ("5 days", "The full plan above."), ("Bootcamp (several weeks)", c["long"])])
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>{p["title"]}: course syllabus</title></head><body>
<h1>{p["title"]}: course syllabus</h1>
<p>{BRAND}. Level: {p["level"]}. Online or on campus.</p><p>{p["blurb"]}</p>
<h2>Who can join</h2>{bullets(c["join"])}
<h2>What you should already know</h2>{bullets(c["know"])}
<h2>Five-day plan</h2>
<table style="border-collapse:collapse;width:100%"><tr><th {head} width="12%">Day</th><th {head} width="56%">Topics</th><th {head} width="32%">Practice</th></tr>{rows}</table>
<h2>Shorter and longer versions</h2><table style="border-collapse:collapse;width:100%"><tr><th {head} width="28%">Length</th><th {head} width="72%">What it covers</th></tr>{versions}</table>
<h2>Tools</h2><p>{", ".join(c["tools"])}. Tools change quickly, so we may replace one with a newer or more suitable tool.</p>
<h2>Projects</h2>{bullets(c["projects"])}<p><b>You leave with:</b> {p["outcome"]}</p>
<h2>Jobs you can prepare for</h2>
<h3>Roles to aim for first</h3>{jobs(c["first"])}
<h3>Roles that need more experience</h3>{jobs(c["later"])}
<h3>Skills employers ask for that you practise here</h3>{bullets(c["covered"])}
<h3>What else you may need</h3>{bullets(c["need"])}
<p><i>{JOBS_NOTE}</i></p>
<h2>Fees and certificate</h2>
<p>Group fees depend on the number of days, the group and the place: <a href="{CFG["site_url"]}/workshops.html#fees">workshop fees</a>. You receive a certificate when you complete the programme and attend at least 80% of the sessions.</p>
<p>Enquiries: {CFG["phone_display"]} (phone and WhatsApp), {CFG["email"]}</p>
</body></html>'''


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for p in PROGRAMMES:
        (out / f'{COURSES[p["id"]]["page"][7:-5]}-syllabus.html').write_text(syllabus(p))
