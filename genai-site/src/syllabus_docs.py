#!/usr/bin/env python3
"""Writes one syllabus document (HTML, ready to import into Google Docs or Word) per course.
Run: python3 syllabus_docs.py OUTPUT_FOLDER"""
import pathlib
import sys

from build import BRAND, CERTIFICATE_RULE, CFG, COURSE_FACTS, FEE_COVERS, JOBS_NOTE, PROGRAMMES
from courses import COURSE_FEE_ABROAD, COURSE_FEE_INDIA, CAREER_HOURS, CAREER_SUPPORT, COURSE_HOURS, COURSE_WEEKS, COURSES, SESSIONS_PER_MODULE


def bullets(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def jobs(items):
    return "<ul>" + "".join(f"<li><b>{t}:</b> {d}</li>" for t, d in items) + "</ul>"


def syllabus(p):
    c = COURSES[p["id"]]
    cell = 'style="border:1px solid #c9cfe8;padding:7px;vertical-align:top"'
    head = 'style="border:1px solid #c9cfe8;padding:7px;background-color:#e8ebfb;text-align:left"'
    rows = "".join(f'<tr><td {cell}><b>Module {n}</b><br>{SESSIONS_PER_MODULE} sessions</td><td {cell}><b>{t}</b>{bullets(topics)}</td><td {cell}>{practice}</td></tr>'
                   for n, (t, topics, practice) in enumerate(c["modules"], 1))
    versions = "".join(f"<tr><td {cell}><b>{a}</b></td><td {cell}>{b}</td></tr>" for a, b in [
        ("1 day", c["one"]), ("2 days", c["two"]), ("Bootcamp (several weeks)", c["long"])])
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>{p["title"]}: course syllabus</title></head><body>
<h1>{p["title"]}: course syllabus</h1>
<p>{BRAND}. Level: {p["level"]}. {COURSE_HOURS} hours in {COURSE_WEEKS} weeks, live online, plus {CAREER_HOURS} hours of career support.</p><p>{p["blurb"]}</p>
<h2>Fee and class details</h2><p><b>Fee per student:</b> {COURSE_FEE_INDIA} in India, {COURSE_FEE_ABROAD} outside India. The fee covers {FEE_COVERS}.</p>{jobs(COURSE_FACTS)}<p><b>Class days and start date:</b> to be announced.</p>
<h2>Who can join</h2>{bullets(c["join"])}
<h2>What you should already know</h2>{bullets(c["know"])}
<h2>Course plan: {len(c["modules"])} modules, {COURSE_HOURS} hours</h2><p>Each module has {SESSIONS_PER_MODULE} live online sessions of 1 hour.</p>
<table style="border-collapse:collapse;width:100%"><tr><th {head} width="16%">Module</th><th {head} width="52%">Sessions (1 hour each)</th><th {head} width="32%">Practice</th></tr>{rows}</table>
<h2>Career support: {CAREER_HOURS} extra hours</h2>{jobs(CAREER_SUPPORT)}<p>This is help with your preparation. It is not a placement service or a promise of a job.</p>
<h2>Workshop versions for colleges and companies</h2><table style="border-collapse:collapse;width:100%"><tr><th {head} width="28%">Length</th><th {head} width="72%">What it covers</th></tr>{versions}</table>
<h2>Tools</h2><p>{", ".join(c["tools"])}. Tools change quickly, so we may replace one with a newer or more suitable tool.</p>
<h2>Projects</h2>{bullets(c["projects"])}<p><b>You leave with:</b> {p["outcome"]}</p>
<h2>Jobs you can prepare for</h2>
<h3>Roles to aim for first</h3>{jobs(c["first"])}
<h3>Roles that need more experience</h3>{jobs(c["later"])}
<h3>Skills employers ask for that you practise here</h3>{bullets(c["covered"])}
<h3>What else you may need</h3>{bullets(c["need"])}
<p><i>{JOBS_NOTE}</i></p>
<h2>Certificate and group fees</h2>
<p>{CERTIFICATE_RULE} Colleges and companies pay one fee for the whole group: <a href="{CFG["site_url"]}/workshops.html#fees">workshop fees</a>. Please read the <a href="{CFG["site_url"]}/terms.html">payment terms</a> and the <a href="{CFG["site_url"]}/refunds.html">refund policy</a> before you pay.</p>
<p>Enquiries: {CFG["phone_display"]} (phone and WhatsApp), {CFG["email"]}</p>
</body></html>'''


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for p in PROGRAMMES:
        (out / f'{COURSES[p["id"]]["page"][7:-5]}-syllabus.html').write_text(syllabus(p))
