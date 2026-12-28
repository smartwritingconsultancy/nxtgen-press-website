"""Looks up each reference of a paper in Crossref and compares title, year and first author. Uses no AI model."""
import difflib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

CROSSREF = "https://api.crossref.org/works"


def references(text):
    """The entries under the 'References' heading, one per line."""
    part = re.split(r"^\s*references\s*$", text, flags=re.I | re.M)
    return [re.sub(r"^\[?\d+[\].]\s*", "", line.strip()) for line in part[-1].splitlines() if line.strip()] if len(part) > 1 else []


def plain(s):
    return " ".join(re.findall(r"[a-z0-9]+", s.lower()))


def search(reference, tries=4):
    query = urllib.parse.urlencode({"query.bibliographic": reference, "rows": 5, "select": "DOI,title,author,issued"})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(f"{CROSSREF}?{query}", timeout=20) as reply:
                return json.load(reply)["message"]["items"]
        except (urllib.error.URLError, TimeoutError):
            if attempt == tries - 1:
                raise
            time.sleep(2 ** (attempt + 1))


def check(reference, find=search):
    """Returns (verdict, detail). Verdict is Found, Check details, Not found or Not checked."""
    try:
        items = find(reference)
    except (urllib.error.URLError, TimeoutError) as error:
        return "Not checked", f"Crossref could not be reached ({error})"
    ref = plain(reference)
    best, score = None, 0
    for item in items:
        title = plain((item.get("title") or [""])[0])
        if len(title.split()) < 3:
            continue
        match = difflib.SequenceMatcher(None, ref, title, autojunk=False).find_longest_match()
        if match.size / len(title) > score:
            best, score = item, match.size / len(title)
    if score < 0.85:
        return "Not found", "No paper with this title in Crossref. Check it by hand."
    problems = []
    year = (best.get("issued", {}).get("date-parts") or [[None]])[0][0]
    cited = re.search(r"\((\d{4})[a-z]?\)", reference)
    if year and cited and int(cited[1]) != year:
        problems.append(f"the paper says {cited[1]}, Crossref says {year}")
    author = plain((best.get("author") or [{}])[0].get("family", ""))
    if author and author not in ref:
        problems.append(f"the first author in Crossref is {best['author'][0]['family']}")
    link = "https://doi.org/" + best["DOI"]
    return ("Check details", "; ".join(problems) + ". " + link) if problems else ("Found", link)


def report(text):
    rows = []
    for ref in references(text):
        rows.append((ref, *check(ref)))
        time.sleep(1)  # Crossref asks free users to send requests slowly
    if not rows:
        return "No reference list was found."
    return "\n".join(f"{i}. {verdict}: {ref}\n   {detail}" for i, (ref, verdict, detail) in enumerate(rows, 1))


if __name__ == "__main__":
    print(report(open(sys.argv[1], encoding="utf-8").read()))
