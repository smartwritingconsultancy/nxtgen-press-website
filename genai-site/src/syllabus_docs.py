#!/usr/bin/env python3
"""Writes one syllabus document (HTML, ready to import into Google Docs or Word) per course.
Run: python3 syllabus_docs.py OUTPUT_FOLDER"""
import pathlib
import sys

from build import (BRAND, CERTIFICATE_RULE, CFG, FIVE_DAY_PRICE, HOW_TO_PAY, JOBS_NOTE, REFUND_RULE, PROGRAMMES, course_facts, fee_covers, plan_text)
from courses import CAREER_HOURS, CAREER_SUPPORT, COURSES, FIRST_BATCH, NO_CODE_RULE, course_info


def dates(n):
    return "".join(f"<p><b>{t}:</b> {d}</p>" for t, d in n["dates"]) or f"<p><b>First batches:</b> {FIRST_BATCH}. Exact date: to be announced.</p>"


def bullets(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def jobs(items):
    return "<ul>" + "".join(f"<li><b>{t}:</b> {d}</li>" for t, d in items) + "</ul>"


def syllabus(p):
    c = COURSES[p["id"]]
    n = course_info(c)
    practical = any(m[2] for m in c["modules"])
    cell = 'style="border:1px solid #c9cfe8;padding:7px;vertical-align:top"'
    head = 'style="border:1px solid #c9cfe8;padding:7px;background-color:#e8ebfb;text-align:left"'
    rows = "".join(
        f'<tr><td {cell}><b>Module {i}</b><br>{n["labels"][i - 1]}</td><td {cell}><b>{t}</b>{bullets(topics)}</td>'
        + (f'<td {cell}>{practice}{"".join(f"<br><br><b>{n["output"]}:</b> {o[0].lower() + o[1:]}" for o in out)}</td>' if practical else "") + "</tr>"
        for i, (t, topics, practice, *out) in enumerate(c["modules"], 1))
    third = f'<th {head} width="32%">Practice</th>' if practical else ""
    extras = "".join(f"<p><b>{t}:</b> {c[k]}</p>" for t, k in [("Assessment", "assessment"), ("Scope", "scope")] if k in c)
    versions = "".join(f"<tr><td {cell}><b>{a}</b></td><td {cell}>{b}</td></tr>" for a, b in [
        ("1 day", c["one"]), ("2 days", c["two"]), *([("5 days", f'{c["five"]} {FIVE_DAY_PRICE}.')] if "five" in c else []), ("Bootcamp (several weeks)", c["long"])])
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>{p["title"]}: course syllabus</title></head><body>
<h1>{p["title"]}: course syllabus</h1>
<p>{BRAND}. Level: {p["level"]}. {n["length"]}, live online, plus {CAREER_HOURS} hours of career support.</p><p>{p["blurb"]}</p>
<h2>Fee and class details</h2><p><b>Fee per student:</b> {n["india"]} in India, {n["abroad"]} outside India. The fee covers {fee_covers(n)}.</p><p><b>{REFUND_RULE}</b> Please check the course content and class times, and ask us any questions, before you pay.</p><p><b>How to join:</b> {HOW_TO_PAY}</p>{jobs(course_facts(n))}{dates(n)}
<h2>Who can join</h2>{bullets(c["join"])}
<h2>What you should already know</h2>{bullets(c["know"])}
<h2>Course plan: {len(c["modules"])} modules, {n["hours"]} hours</h2><p>{plan_text(c, n)}</p><p><b>{NO_CODE_RULE}</b></p>
<table style="border-collapse:collapse;width:100%"><tr><th {head} width="16%">Module</th><th {head} width="{52 if practical else 84}%">{"Daily plan" if n["per_day"] else "Topics" if n["theory"] else "Sessions (1 hour each)"}</th>{third}</tr>{rows}</table>{extras}
<h2>Career support: {CAREER_HOURS} extra hours</h2>{jobs(CAREER_SUPPORT)}<p>This is help with your preparation. It is not a placement service or a promise of a job.</p>
<h2>Workshop versions for colleges and companies</h2><table style="border-collapse:collapse;width:100%"><tr><th {head} width="28%">Length</th><th {head} width="72%">What it covers</th></tr>{versions}</table>
<h2>Tools</h2><p>{", ".join(c["tools"])}. Tools change quickly, so we may replace one with a newer or more suitable tool.</p>
<h2>Projects</h2>{bullets(c["projects"])}{"<p>" + c["projects_note"] + "</p>" if "projects_note" in c else ""}<p><b>You leave with:</b> {p["outcome"]}</p>
<h2>Jobs you can prepare for</h2>
<h3>Roles to aim for first</h3>{jobs(c["first"])}
<h3>Roles that need more experience or programming</h3>{jobs(c["later"])}
<h3>Skills employers ask for that you practise here</h3>{bullets(c["covered"])}
<h3>What else you may need</h3>{bullets(c["need"])}
<p><i>{JOBS_NOTE}</i></p>
<h2>Certificate and group fees</h2>
<p>{CERTIFICATE_RULE} Colleges and companies pay one fee for the whole group: <a href="{CFG["site_url"]}/workshops.html#fees">workshop fees</a>. Please read the <a href="{CFG["site_url"]}/terms.html">payment terms</a> and the <a href="{CFG["site_url"]}/refunds.html#courses">refund policy</a> before you pay.</p>
<p>Enquiries: {CFG["phone_display"]} (phone and WhatsApp), {CFG["email"]}</p>
</body></html>'''


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for p in PROGRAMMES:
        (out / f'{COURSES[p["id"]]["page"][7:-5]}-syllabus.html').write_text(syllabus(p))
