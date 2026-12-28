#!/usr/bin/env python3
"""Makes the prompt library and product brief PDFs in dist/downloads from src/prompts.py and src/samples.py.
Needs Chrome or Chromium (set CHROME to its path) and internet access for the fonts."""
import html
import os
import pathlib
import subprocess
import sys
import tempfile

SITE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SITE / "src"))
from prompts import GROUPS, RULES  # noqa: E402
from samples import BRIEF  # noqa: E402

CHROME = os.environ.get("CHROME", "/opt/pw-browsers/chromium")
LOGO = (SITE / "dist/img/logo-genai.svg").as_uri()
WEB = "www.genaismartsolutions.com"
BASE = '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>%s</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=block">
<style>
*{box-sizing:border-box}
body{margin:0;font:10.5pt/1.5 Inter,sans-serif;color:#141729;print-color-adjust:exact;-webkit-print-color-adjust:exact}
h1,h2,h3{font-family:"Space Grotesk",sans-serif;line-height:1.12;margin:0}
p{margin:0 0 7pt}ul{margin:0 0 7pt;padding-left:15pt}
%s</style></head><body>%s</body></html>'''

LIB_CSS = '''
@page{size:A4;margin:17mm 17mm 18mm;@bottom-left{content:"Prompt library for teachers, GenAI Smart Solutions";font:8.5pt Inter;color:#4d5370}@bottom-right{content:counter(page);font:8.5pt Inter;color:#4d5370}}
@page cover{margin:0;@bottom-left{content:none}@bottom-right{content:none}}
.cover{page:cover;height:297mm;background:#121a66;color:#fff;padding:24mm 20mm;display:flex;flex-direction:column}
.cover img{width:17mm}.cover h1{font-size:47pt;margin:40mm 0 8mm;line-height:1.02;max-width:150mm}
.cover p{font-size:14pt;max-width:130mm;color:#d9defb}.cover .foot{margin-top:auto;font-size:11pt;color:#fff}
h2{font-size:23pt;color:#2433b8;margin:0 0 5mm}h2{break-after:avoid}.group{margin-top:12mm}.group.first{break-before:page;margin-top:0}
.p{break-inside:avoid;margin-bottom:7mm;padding-top:4mm;border-top:.7pt solid #c9cfe8}
.group h2+.p{border-top:0;padding-top:0}
.p h3{font-size:14pt;margin-bottom:1.5mm}
.p h3 span{color:#2433b8;margin-right:5pt}
pre{white-space:pre-wrap;font:10pt/1.5 Inter,sans-serif;background:#f2f4fd;border-radius:5pt;padding:9pt 11pt;margin:0 0 7pt}
.ex{border-left:2.5pt solid #00838f;padding-left:10pt;font-size:9.5pt;margin-top:8pt}.ex h4{margin:0 0 4pt;font-size:9.5pt;color:#006a74}
.ex p{margin-bottom:5pt}.ex table{border-collapse:collapse;width:100%}.ex td,.ex th{border-bottom:.6pt solid #c9cfe8;padding:3pt 8pt 3pt 0;text-align:left;vertical-align:top}
.rules{display:grid;grid-template-columns:1fr 1fr;gap:6mm 10mm;margin:0 0 10mm}.rules h3{font-size:13pt;margin-bottom:1mm}
.toc{columns:2;column-gap:10mm}.toc div{break-inside:avoid;margin-bottom:5mm}.toc ol{margin:1mm 0 0;padding-left:18pt}.ex td:first-child{min-width:42pt}.about{margin-top:8mm}'''


def library():
    n, body, toc = 0, "", ""
    for g, prompts in GROUPS:
        items = ""
        toc += f'<div><b>{g}</b><ol start="{n + 1}">{"".join(f"<li>{p[0]}</li>" for p in prompts)}</ol></div>'
        for title, use, prompt, check, example in prompts:
            n += 1
            ex = f'<div class="ex"><h4>Example result, shortened</h4>{example}</div>' if example else ""
            items += f'<div class="p"><h3><span>{n}</span>{title}</h3><p>{use}</p><pre>{html.escape(prompt)}</pre><p><b>Check:</b> {check}</p>{ex}</div>'
        body += f'<section class="group{"" if body else " first"}"><h2>{g}</h2>{items}</section>'
    rules = "".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in RULES)
    return BASE % ("Prompt library for teachers", LIB_CSS, f'''<div class="cover"><img src="{LOGO}" alt=""><h1>Prompt library for teachers</h1>
<p>20 prompts to plan lessons, explain ideas, write quizzes, give feedback and save time on writing.</p>
<p class="foot">GenAI Smart Solutions<br>{WEB}</p></div>
<section><h2>Before you start</h2><p>These prompts work with ChatGPT, Claude, Gemini and Copilot. Copy one, fill in the brackets and read the answer with care.</p>
<div class="rules">{rules}</div><h2>The 20 prompts</h2><div class="toc">{toc}</div>
<p class="about">The example results were written with Claude and shortened. Your own results will be different. Last updated in December 2026.</p></section>
{body}<div class="p"><h3>Want a hands-on session for your teachers?</h3><p>We run workshops and faculty development programmes at colleges and online. Write to training@genaismartsolutions.com or visit {WEB}.</p></div>''')


def brief():
    css = '''@page{size:A4;margin:14mm 16mm}body{font-size:11pt;line-height:1.5}
.top{background:#121a66;color:#fff;border-radius:6pt;padding:8mm 9mm;margin-bottom:7mm}.top h1{font-size:30pt;margin:2mm 0}.top p{margin:0;color:#d9defb;font-size:11.5pt}
.tag{color:#3fd8e6!important;font-weight:600;font-size:10pt!important}
.cols{columns:2;column-gap:11mm;margin-bottom:5mm}.cols div{break-inside:avoid;margin-bottom:5mm}h2{font-size:13.5pt;color:#2433b8;margin-bottom:1.5mm}
.end{border-top:.7pt solid #c9cfe8;padding-top:4mm;font-size:9pt;color:#4d5370}'''
    return BASE % ("VivaReady product brief", css, f'''<div class="top"><p class="tag">Demo project, not a product on sale</p><h1>VivaReady</h1><p>An app that helps engineering students practise for viva exams</p></div>
<div class="cols">{"".join(f"<div><h2>{t}</h2>{b}</div>" for t, b in BRIEF)}</div><p class="end">Made by GenAI Smart Solutions. Try the prototype at {WEB}/sample-product-brief</p>''')


for name, doc in [("prompt-library-for-teachers", library()), ("vivaready-product-brief", brief())]:
    with tempfile.TemporaryDirectory() as tmp:
        page = pathlib.Path(tmp) / "page.html"
        page.write_text(doc, encoding="utf-8")
        out = SITE / f"dist/downloads/{name}.pdf"
        subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                        f"--print-to-pdf={out}", page.as_uri()], check=True, capture_output=True, timeout=90)
        print(out.name, out.stat().st_size // 1024, "KB")
