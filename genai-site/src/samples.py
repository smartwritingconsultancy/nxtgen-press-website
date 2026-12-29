"""Sample work: the overview page, five demo projects and the owner's books.
build.py calls pages() with its shared helpers. Demo projects must stay labelled as demos, and every college,
person and number in them is invented. Real client work, workshops and photos (still to come from the owner)
belong in their own section, only with permission.
Downloads: samples/make_n8n_workflow.py, samples/make_pdfs.py and samples/make_zip.py."""
from prompts import GROUPS, RULES

AMAZON_CHECKED = "28 December 2026"

# Amazon.com links only (owner's rule). "amazon" is left out until the book's page on Amazon.com is confirmed.
BOOKS = [
    dict(title="The Silent Mind", sub="Neuralese and the Future of AI Oversight", img="the-silent-mind", amazon="https://www.amazon.com/dp/B0HVP3JK5S"),
    dict(title="Industry 4.0", sub="Concepts, Technologies, and Prompt-Based Learning for Intelligent Industry", img="industry-4-0",
         by="Dr. Ramesh Rudrapati and Dr. Rajkumar Sivanraju", amazon="https://www.amazon.com/dp/B0GHZVJ7ML"),
    dict(title="The Agent Society", sub="Multi-Agent AI Systems: Collaboration, Coordination and Control", img="the-agent-society"),
    dict(title="Forward Deployed Engineering", sub="Turning Frontier AI into Business Value", img="forward-deployed-engineering"),
    dict(title="World Models", sub="How AI Learns to Predict, Plan and Act in the Physical World", img="world-models"),
    dict(title="Reading the Machine Mind", sub="Interpretability and the Science of Understanding AI", img="reading-the-machine-mind"),
]

SAMPLES = [
    dict(page="sample-college-assistant.html", title="College enquiry assistant", img="assistant", w=1000, h=941,
         alt="The assistant answers a question about hostel cost and names the document it used",
         text="Students ask about admissions, fees and dates. The assistant answers from the college's own documents, shows the source, and passes on what it cannot answer.",
         tools="Document search in the browser", action="Try the assistant"),
    dict(page="sample-enquiry-automation.html", title="Enquiry follow-up automation", img="n8n-workflow", w=1600, h=658,
         alt="The workflow in n8n: form, sheet, draft, approval, then send or keep for a personal reply",
         text="A form entry is saved to a sheet and a reply is drafted. Nothing goes out until a person approves it.",
         tools="n8n, Google Sheets, Gmail, an AI model", action="See how it works"),
    dict(page="sample-paper-team.html", title="Research paper team", img="paper-team", w=1200, h=744,
         alt="The reference check, with one wrong year and one reference that was not found",
         text="One agent reads a paper, one writes a summary and one looks up every reference in Crossref.",
         tools="CrewAI, Python, Crossref", action="Read the sample report"),
    dict(page="sample-prompt-library.html", title="Prompt library for teachers", img="prompt-library", w=1200, h=760,
         alt="Three pages of the prompt library PDF",
         text="20 prompts for lesson plans, quizzes, feedback and everyday writing, each with a check to do before you use the answer.",
         tools="ChatGPT, Claude, Gemini or Copilot", action="Get the free PDF"),
    dict(page="sample-product-brief.html", title="AI product brief: VivaReady", img="product", w=1200, h=840,
         alt="The VivaReady prototype giving feedback on an answer about transformers",
         text="A one-page plan for an app that helps engineering students practise for viva exams, with a prototype you can click through.",
         tools="HTML and JavaScript prototype", action="Read the brief and try it"),
]

# One-page product brief, used on the web page and in the PDF.
BRIEF = [
    ("The problem", "<p>Engineering students can often write an answer but find it hard to explain it aloud. Before a viva, many practise alone, with nobody to ask follow-up questions.</p>"),
    ("Who it is for", "<p>Second to final-year engineering students in the two weeks before a lab or project viva. Teachers choose the questions.</p>"),
    ("What the first version does", "<ul><li>Asks viva questions for one subject</li><li>Shows which key ideas an answer covered</li><li>Gives a hint for each missing idea, before the model answer</li><li>Shows a short summary at the end</li></ul>"),
    ("What it does not do", "<ul><li>It does not give marks or replace the examiner</li><li>It does not store answers under a student's name</li></ul>"),
    ("Where AI is used", "<p>An AI model compares the student's answer with key ideas approved by a teacher. The teacher's list decides what is correct, not the AI. In this prototype, a simple word check does this job.</p>"),
    ("What we would test first", "<ul><li>Do students come back for a second session without a reminder?</li><li>Does the feedback agree with a teacher on 50 real answers?</li><li>Do teachers find it easy to add ten questions?</li></ul>"),
    ("Main risks", "<ul><li><b>Wrong feedback:</b> show the model answer every time, and let students report a mistake</li><li><b>Learning by heart:</b> change the follow-up question each time</li><li><b>Cost:</b> limit the number of AI checks per student per day</li></ul>"),
    ("Decision after the test", "<p>Build the next version only if students return on their own and the feedback agrees with teachers in at least 45 of 50 answers. These targets are our starting proposal.</p>"),
]

REFS = [
    ("ok", "Found", "Roediger and Karpicke (2006). Test-enhanced learning", "No action", "10.1111/j.1467-9280.2006.01693.x"),
    ("ok", "Found", "Karpicke and Blunt (2011). Retrieval practice produces more learning than elaborative studying with concept mapping", "No action", "10.1126/science.1199327"),
    ("look", "Check details", "Freeman et al. (2012). Active learning increases student performance in science, engineering, and mathematics", "Correct the year. Crossref says 2014", "10.1073/pnas.1319030111"),
    ("ok", "Found", "Dunlosky et al. (2013). Improving students' learning with effective learning techniques", "No action", "10.1177/1529100612453266"),
    ("no", "Not found", "Sample and Example (2021). Weekly micro-quizzes and voltage intuition in tropical classrooms", "Ask the authors for a copy or a link. We invented this one for the demo", None),
]


def pages(h):
    """h: the build module's helpers (cta, asset, SITE_URL, esc)."""
    out = {}

    def title(name, lede, demo=True):
        crumb = f'<a href="sample-work.html">Sample work</a> / {name}'
        tag = '<p class="demo-tag">Demo project, not client work</p>' if demo else ""
        return f'''<link rel="stylesheet" href="{h.asset("css/samples.css")}">
<section class="band ptitle"><div class="wrap">
<p class="crumbs"><a href="index.html">Home</a> / {crumb if demo else name}</p>
{tag}
<h1>{name}</h1>
<p class="lede">{lede}</p>
</div></section>
'''

    def psr(problem, solution, real):
        return f'''<section class="band tint"><div class="wrap psr">
<div><h2>The problem</h2>{problem}</div>
<div><h2>Our solution</h2>{solution}</div>
<div><h2>What a real version adds</h2>{real}</div>
</div></section>
'''

    def end(course_page, course, wa, topic="consulting"):
        return f'''<section class="band"><div class="wrap grid two">
<div><h2>Learn to build this</h2><p>You practise this kind of project in our {course} course. No coding is needed.</p><a class="btn alt" href="{course_page}">See the course</a></div>
<div><h2>See another sample</h2><p>There are five demo projects, and books by our founder.</p><a class="btn alt" href="sample-work.html">All sample work</a></div>
</div></section>
''' + h.cta("Want something like this for your organisation?", "Tell us about the work you want to improve.", wa, topic)

    def add(page, name, desc, body, type_="CreativeWork", **schema):
        extra = [{"@type": type_, "name": name, "description": desc, "url": f"{h.SITE_URL}/{page}", "creator": {"@id": h.SITE_URL + "/#org"}, "inLanguage": "en", **schema},
                 {"@type": "BreadcrumbList", "itemListElement": [
                     {"@type": "ListItem", "position": i, "name": n, "item": f"{h.SITE_URL}/{p}"}
                     for i, (n, p) in enumerate([("Home", ""), ("Sample work", "sample-work.html")] + ([(name, page)] if page != "sample-work.html" else []), 1)]}]
        out[page] = dict(title=name, desc=desc, extra=extra, body=body)

    # ------------------------------------------------------------ overview
    rows = "".join(f'''<article class="sample">
<div><h3>{s["title"]}</h3><p>{s["text"]}</p><p class="uses"><b>Built with:</b> {s["tools"]}</p><a class="btn alt" href="{s["page"]}">{s["action"]}</a></div>
<a class="shot" href="{s["page"]}" tabindex="-1" aria-hidden="true"><img src="img/samples/{s["img"]}.webp" width="{s["w"]}" height="{s["h"]}" alt="{h.esc(s["alt"])}"{"" if i == 0 else ' loading="lazy"'}></a>
</article>''' for i, s in enumerate(SAMPLES))

    def buy(b):
        if "amazon" in b:
            return f'<a href="{b["amazon"]}" target="_blank" rel="noopener" aria-label="See {b["title"]} on Amazon.com (opens in a new tab)">See it on Amazon.com</a>'
        return "Coming soon"
    books = "".join(f'''<li><img src="img/samples/book-{b["img"]}.webp" width="480" height="768" loading="lazy" alt="Cover of {b["title"]}"><h3>{b["title"]}</h3><p>{b["sub"]}</p><p>{b.get("by", "Dr. Ramesh Rudrapati")}</p><p class="buy">{buy(b)}</p></li>''' for b in BOOKS)
    book_schema = [{"@type": "Book", "name": b["title"], "alternativeHeadline": b["sub"], "url": b["amazon"], "inLanguage": "en",
                    "image": f'{h.SITE_URL}/img/samples/book-{b["img"]}.webp',
                    "author": [{"@type": "Person", "name": n} for n in b.get("by", "Dr. Ramesh Rudrapati").split(" and ")]} for b in BOOKS if "amazon" in b]
    add("sample-work.html", "Sample work", "Try five AI demo projects by GenAI Smart Solutions: an enquiry assistant, an n8n workflow, a CrewAI research team, a prompt library for teachers and a product brief. See books by our founder.",
        title("Sample work", "Try five small projects that show how we work with AI, and see the books our founder has written.", demo=False) + f'''<section class="band"><div class="wrap">
<h2>Demo projects</h2>
<p>We built these to show our approach. They are not client work, and every college, person and enquiry in them is invented.</p>
{rows}
</div></section>
<section class="band tint" id="books"><div class="wrap">
<h2>Books by our founder</h2>
<p>Dr. Ramesh Rudrapati writes about AI for students, professionals and researchers. <a href="about.html#founder">Read about the founder</a>.</p>
<ul class="booklist">{books}</ul>
</div></section>
''' + h.cta("Have a similar idea?", "Tell us what you want to improve, and we will suggest a first step.", "Hello GenAI Smart Solutions, I saw your sample work and have an idea to discuss.", "consulting"),
        "CollectionPage", hasPart=[{"@type": "CreativeWork", "name": s["title"], "url": f'{h.SITE_URL}/{s["page"]}'} for s in SAMPLES] + book_schema)

    # ------------------------------------------------------------ 1. assistant
    asks = ["How much does the hostel cost?", "What is the last date to apply?", "I have a diploma. Can I join the second year?", "Is there a swimming pool?", "What is my application status?"]
    add("sample-college-assistant.html", "College enquiry assistant", "Demo project: an assistant that answers admission, fee and hostel questions from a college's own documents, shows its source and passes on what it cannot answer.",
        title("College enquiry assistant", "Ask about admissions, fees, dates or the hostel. Each answer comes from a college document, with its source.") + f'''<section class="band"><div class="wrap">
<h2>Try it</h2>
<p>Sample Valley College is not a real college. Its fees and dates are invented.</p>
<div class="asks" role="group" aria-label="Example questions">{"".join(f'<button type="button" data-ask>{a}</button>' for a in asks)}</div>
<div class="assistant">
<div class="chat"><p class="chat-head">Sample Valley College<span>Enquiry assistant</span></p>
<div id="chat-log" role="log" aria-label="Conversation" tabindex="0"><div class="bot"><p>Hello. Ask me about admissions, programmes, fees, the hostel or campus rules.</p></div></div>
<form id="chat-form"><label class="sr" for="chat-q">Your question</label><input id="chat-q" autocomplete="off" maxlength="200" placeholder="Type a question"><button class="btn" type="submit">Ask</button></form></div>
<div><h3>The documents it uses</h3><p>Choose the source under an answer to see the passage here.</p><div id="chat-docs"></div></div>
</div>
<noscript><p>This demo needs JavaScript.</p></noscript>
<p class="note" style="margin-top:18px">The demo runs in your browser. Your questions are not sent or saved.</p>
</div></section>
''' + psr("<p>College offices answer the same questions many times in admission season. Students ask in the evening, when the office is closed.</p>",
          "<ul class=\"tick\"><li>Answers only from approved documents</li><li>Names the document, so anyone can check</li><li>Says so when the answer is not there</li><li>Passes personal cases to staff</li></ul><p>We tested it on 20 new questions, and it handled 19 correctly the first time. We then fixed the one it missed.</p>",
          "<p>This demo finds and quotes the best passage. It does not use an AI model.</p><p>A real version adds a language model that writes the reply from those passages, support for Telugu, Hindi and other languages, WhatsApp, and a weekly list of unanswered questions.</p>")
        + end("course-ai-engineering.html", "AI Engineering", "Hello GenAI Smart Solutions, I tried the college enquiry assistant and would like one for our college.")
        + f'<script src="{h.asset("js/sample-assistant.js")}" defer></script>\n', "WebApplication", applicationCategory="EducationalApplication", operatingSystem="Any")

    # ------------------------------------------------------------ 2. automation
    add("sample-enquiry-automation.html", "Enquiry follow-up automation", "Demo project: an n8n workflow that saves each enquiry to a sheet, drafts a reply with AI and sends it only after a person approves. Free download.",
        title("Enquiry follow-up automation", "Each enquiry is saved and gets a draft reply. A person approves it before anything is sent.") + '''<section class="band"><div class="wrap">
<h2>Walk through one enquiry</h2>
<p>Send a sample enquiry, then act as the person who approves the reply. Nothing leaves this page.</p>
<div id="flow-demo">
<form><label>Name<input name="name" required maxlength="60" value="Priya Sample"></label>
<label>Topic<select name="topic"><option>Workshop</option><option>Course</option><option>Consultancy</option></select></label>
<label>Message<textarea name="message" required maxlength="400">We want a 2-day AI workshop for 60 second-year students in February. What will it cost?</textarea></label>
<button class="btn" type="submit">Send the sample enquiry</button></form>
<div class="flow-out" aria-live="polite"><p class="flow-empty">The saved row, the draft and the approval will appear here.</p></div>
</div>
<noscript><p>This demo needs JavaScript.</p></noscript>
<p class="note" style="margin-top:18px">On this page, the draft comes from a template. In the n8n workflow, an AI model writes it.</p>
</div></section>
''' + psr("<p>Enquiries arrive by form, email and phone. Some wait for days, and nobody can see which ones have a reply.</p>",
          "<ul class=\"tick\"><li>Every enquiry gets a number and a row in a sheet</li><li>The AI uses only the facts you give it, and never states a price</li><li>A person approves each reply or writes their own</li><li>The sheet shows what is still open</li></ul>",
          "<p>A real version uses your own form, facts and email account. It can also add a reminder when a reply waits too long, and a daily list of open enquiries.</p>") + '''<section class="band"><div class="wrap">
<h2>The workflow in n8n</h2>
<p>We ran this workflow in n8n with sample data, for both choices: approve, and reply personally. The red marks show steps that need your own accounts.</p>
<figure class="figure"><div class="scroll-x"><img src="img/samples/n8n-workflow.webp" width="1600" height="658" loading="lazy" alt="n8n workflow: Enquiry form, Tidy the enquiry, Save to the sheet, Draft a reply with an AI model, Ask a person to approve, then either Send the reply and Mark as sent, or Mark for a personal reply"></div></figure>
<div class="row" style="margin-top:22px"><a class="btn" href="downloads/enquiry-follow-up-n8n.json" download>Download the workflow</a></div>
<p class="note" style="margin-top:14px">In n8n, create a new workflow and choose Import from File. You can run it with the sample data before you connect any account.</p>
</div></section>
''' + end("course-agentic-ai.html", "Agentic AI", "Hello GenAI Smart Solutions, I saw the enquiry follow-up workflow and would like one for our organisation.")
        + f'<script src="{h.asset("js/sample-automation.js")}" defer></script>\n')

    # ------------------------------------------------------------ 3. paper team
    refs = "".join(f'<tr><td><span class="verdict {c}">{v}</span></td><td>{r}{f" (<a href=https://doi.org/{doi}>DOI</a>)" if doi else ""}</td><td>{do}</td></tr>' for c, v, r, do, doi in REFS)
    add("sample-paper-team.html", "Research paper team", "Demo project: three CrewAI agents read a research paper, write a plain-English summary and check every reference in Crossref. See a sample report and download the code.",
        title("Research paper team", "Three AI agents help you review a paper: one reads, one summarises and one checks the references.") + f'''<section class="band"><div class="wrap">
<h2>How the team works</h2>
<ol class="team-flow">
<li><b>Reader</b>Takes notes on the question, method, results and limits.</li>
<li><b>Summariser</b>Turns the notes into one page of plain English.</li>
<li><b>Reference checker</b>Looks up each reference in Crossref, a public index of research papers.</li>
<li><b>You</b>Read the report and check it against the paper.</li>
</ol>
</div></section>
<section class="band tint"><div class="wrap">
<h2>Sample report</h2>
<p>We invented the paper for this demo and hid two problems in its reference list. The checker found both.</p>
<div class="report">
<h3>Notes from the reader</h3>
<ul><li><b>Question:</b> do short weekly quizzes help more than reading the same questions with answers?</li><li><b>Method:</b> two class sections, the same teacher, syllabus and exam, for 10 weeks. Sections were not chosen at random.</li><li><b>Participants:</b> 62 and 58 first-year students in one college</li><li><b>Main result:</b> mean exam marks of 68.4 with quizzes and 61.9 with reading, out of 100</li><li><b>Limits:</b> one course, one college, and no marks from before the course</li></ul>
<h3>Summary</h3>
<p>This study asked whether a short quiz every week helps first-year students more than reading. Two sections of a circuits course took part for 10 weeks. One answered five questions a week. The other read the same questions with their answers.</p>
<p>The quiz section scored 6.5 marks more on the final exam. The gain was larger in numerical problems (9.1 marks) than in theory questions (2.3 marks). Nine students who missed more than three quizzes had a mean of 60.7, close to the reading section.</p>
<p>The result supports weekly quizzes but does not prove that they caused the gain. The sections were formed by the timetable, so one may have been stronger from the start.</p>
<p><b>Questions to ask the authors:</b></p>
<ul><li>How did the two sections compare in earlier exams?</li><li>How much do marks vary within each section?</li><li>Did the quiz section spend more time on the course?</li></ul>
<h3>Reference check</h3>
<div class="tablewrap"><table><thead><tr><th scope="col">Verdict</th><th scope="col">Reference</th><th scope="col">What to do</th></tr></thead><tbody>{refs}</tbody></table></div>
</div>
<p class="note" style="margin-top:14px">The reference check is a real Crossref lookup, run on {AMAZON_CHECKED}. The notes and summary are an example written with Claude from the same instructions. We tested the code with a stand-in model.</p>
</div></section>
''' + psr("<p>Reading a paper with care takes hours. A wrong or invented reference is easy to miss, and AI tools sometimes make up references.</p>",
          "<ul class=\"tick\"><li>Each agent has one clear job</li><li>The checker uses a database, not the AI's memory</li><li>The agents say when the paper does not state something</li><li>A person reads the result</li></ul>",
          "<p>A real version reads PDF files, handles many papers at once and checks whether a paper was retracted.</p><p>\u201cNot found\u201d does not prove a reference is false. Books and small journals are often missing from Crossref.</p>") + '''<section class="band"><div class="wrap">
<h2>Get the project</h2>
<p>The download has the CrewAI code, the sample paper, a test and a short guide. You need Python and an API key from an AI provider, which charges for use. The reference checker also works alone, without a key.</p>
<a class="btn" href="downloads/research-paper-team.zip" download>Download the project</a>
<p class="note" style="margin-top:14px">In our course you build an agent team in CrewAI's visual editor, without code.</p>
</div></section>
''' + end("course-multi-agent-systems.html", "Multi-Agent Systems", "Hello GenAI Smart Solutions, I saw the research paper team and would like to know more."), "SoftwareSourceCode", programmingLanguage="Python")

    # ------------------------------------------------------------ 4. prompt library
    by_title = {p[0]: p for _, ps in GROUPS for p in ps}
    shown = "".join(f'<div class="prompt-block"><h3>{t}</h3><p>{use}</p><pre>{h.esc(prompt)}</pre><p><b>Check:</b> {check}</p></div>'
                    for t, use, prompt, check, _ in [by_title[n] for n in ("Quiz from your own notes", "Find the likely mistakes")])
    lib = "".join(f'<li><b>{g}</b><ul>{"".join(f"<li>{p[0]}</li>" for p in ps)}</ul></li>' for g, ps in GROUPS)
    add("sample-prompt-library.html", "Prompt library for teachers", "Free PDF: 20 AI prompts for teachers to plan lessons, explain ideas, write quizzes, give feedback and save time. Works with ChatGPT, Claude, Gemini and Copilot.",
        title("Prompt library for teachers", "20 prompts to plan lessons, write quizzes and give feedback. Use them with ChatGPT, Claude, Gemini or Copilot.") + f'''<section class="band"><div class="wrap grid two" style="align-items:center">
<div><h2>Get the free PDF</h2><p>Copy a prompt, fill in the brackets and check the answer before class. Seven prompts come with an example result.</p><a class="btn" href="downloads/prompt-library-for-teachers.pdf" download>Download the PDF</a><p class="note" style="margin-top:14px">You do not need to give an email address. You may share the PDF with other teachers.</p></div>
<div class="pages"><img src="img/samples/library-1.webp" width="420" height="594" alt="Cover of the prompt library"><img src="img/samples/library-2.webp" width="420" height="594" alt="A page with a lesson plan prompt and an example result"><img src="img/samples/library-3.webp" width="420" height="594" alt="A page with quiz prompts"></div>
</div></section>
<section class="band tint"><div class="wrap"><h2>What is inside</h2><ul class="lib">{lib}</ul></div></section>
<section class="band"><div class="wrap"><h2>Two prompts to try now</h2>{shown}</div></section>
<section class="band tint"><div class="wrap"><h2>Four rules for safe use</h2><div class="psr four">{"".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in RULES)}</div></div></section>
''' + end("course-prompt-engineering.html", "Prompt Engineering", "Hello GenAI Smart Solutions, I downloaded the prompt library and would like a session for our teachers.", "workshop"), "LearningResource", isAccessibleForFree=True, audience={"@type": "EducationalAudience", "educationalRole": "teacher"})

    # ------------------------------------------------------------ 5. product brief
    add("sample-product-brief.html", "AI product brief: VivaReady", "Demo project: a one-page product brief and clickable prototype for VivaReady, an AI app that helps engineering students practise for viva exams.",
        title("AI product brief: VivaReady", "A one-page plan for an app that helps engineering students practise for a viva, with a prototype to try.") + f'''<section class="band"><div class="wrap brief-grid">
<div><h2>The brief</h2>{"".join(f"<h3>{t}</h3>{b}" for t, b in BRIEF)}
<p><a class="btn alt" href="downloads/vivaready-product-brief.pdf" download>Download the brief (PDF)</a></p></div>
<div class="proto"><h2>The prototype</h2><p>Pick a subject and answer in your own words.</p>
<div class="phone"><p class="phone-top">VivaReady</p><div id="viva-app"><noscript><p>This prototype needs JavaScript.</p></noscript></div></div>
<p class="note" style="margin-top:14px">VivaReady is an idea, not a product on sale. Your answers stay in your browser.</p></div>
</div></section>
''' + end("course-ai-product-development.html", "AI Product Development", "Hello GenAI Smart Solutions, I saw the VivaReady brief and have a product idea to discuss.")
        + f'<script src="{h.asset("js/sample-product.js")}" defer></script>\n')
    return out
