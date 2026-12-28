"""The 20 prompts in the free prompt library for teachers. Used by samples.py (web page) and
prompt_library_pdf.py (PDF). Each prompt: title, when to use it, the prompt, what to check, example result.
The example results were written by Claude from the prompt with the values shown, then shortened."""

GROUPS = [
    ("Plan lessons", [
        ("One-class lesson plan", "You have a topic and one class to teach it.",
         """You are helping a teacher plan one class.
Topic: [TOPIC]
Learners: [CLASS OR YEAR], who already know [WHAT THEY KNOW]
Time: [MINUTES] minutes. Available: [BOARD, PROJECTOR, LAB]

Write a lesson plan as a table with the columns Time, Teacher does, Students do. Include a two-minute opening question, one activity in pairs and a three-question check at the end. The times must add up to [MINUTES] minutes. If you need a fact you do not have, ask me first.""",
         "Add up the minutes, and try the closing questions yourself.",
         """<p><b>Topic: Ohm's law. First-year diploma. 40 minutes.</b></p><table><tr><th>Time</th><th>Teacher does</th><th>Students do</th></tr><tr><td>2 min</td><td>Asks: why does a phone charge slowly with a long, thin cable?</td><td>Share guesses</td></tr><tr><td>12 min</td><td>Explains V = IR with one worked example</td><td>Copy and complete the example</td></tr><tr><td>16 min</td><td>Gives four voltage and current readings</td><td>In pairs, plot them and find R from the slope</td></tr><tr><td>7 min</td><td>Discusses one correct and one wrong graph</td><td>Correct their own graph</td></tr><tr><td>3 min</td><td>Asks three closing questions</td><td>Answer on a slip of paper</td></tr></table>"""),
        ("Unit plan from a syllabus", "You have a syllabus unit and a fixed number of classes.",
         """Here is one unit of my syllabus:
[PASTE THE UNIT]

I have [NUMBER] classes of [MINUTES] minutes. Divide the unit into classes in a sensible order. For each class, give the topic, one learning outcome that starts with an action verb, and the topic students must know before it. Mark any class that looks too full. Use only topics from the unit I pasted.""",
         "Compare the list with the syllabus. Nothing should be missing or added.", None),
        ("Learning outcomes that can be measured", "Your outcomes say \u201cunderstand\u201d or \u201cknow\u201d.",
         """Rewrite these learning outcomes so that each one can be tested:
[PASTE OUTCOMES]

Start each with one action verb, name the level in Bloom's taxonomy, and suggest one short task that would show a student has reached it. Keep the meaning the same. Return a table: Old outcome, New outcome, Level, Task.""",
         "Make sure that the level matches how you will really test it.",
         """<table><tr><th>Old outcome</th><th>New outcome</th><th>Level</th><th>Task</th></tr><tr><td>Understand photosynthesis</td><td>Explain how light, water and carbon dioxide affect the rate of photosynthesis</td><td>Understand</td><td>Predict and explain what happens to a plant kept in dim light</td></tr><tr><td>Know about graphs</td><td>Draw a line graph from a table of data, with labelled axes and units</td><td>Apply</td><td>Plot six temperature readings</td></tr></table>"""),
        ("One lesson, three levels", "Your class has mixed abilities.",
         """I am teaching [TOPIC] to [CLASS]. Here is my main task:
[PASTE TASK]

Make three versions with the same learning goal: one with more support, one as it is, and one with more challenge. In the support version, give hints and a worked first step, not easier content. Do not label the versions as weak or strong. Give neutral names.""",
         "All three versions should lead to the same goal.", None),
    ]),
    ("Explain ideas", [
        ("Explain with a local example", "Students find an idea abstract.",
         """Explain [IDEA] to [CLASS] students in India in under 150 words. Use one example from daily life that they will know, such as [BUS, CRICKET, KITCHEN OR MARKET]. Then say in one sentence where the example stops matching the real idea.""",
         "Read the last sentence with care. It stops the example from creating a wrong idea.",
         """<p><b>Idea: electric current and resistance. Example: a bus.</b></p><p>Think of passengers leaving a crowded bus. If the door is wide, many people get out each second. If the door is narrow, fewer people get out, even when everyone is pushing. The push is like voltage, the number of people passing each second is like current, and the narrow door is like resistance.</p><p><b>Where it stops matching:</b> passengers leave the bus, but in a circuit the same charge keeps moving around the loop and is not used up.</p>"""),
        ("Find the likely mistakes", "Before you teach a topic that students often get wrong.",
         """List the five most common mistakes that [CLASS] students make with [TOPIC]. For each one, give the wrong idea in the student's own words, why it feels right, and one question that would show me the student has this idea. Tell me which of the five you are least sure about.""",
         "Compare the list with mistakes you have seen in your own class.",
         """<p><b>Topic: adding fractions. Class 6. First of five.</b></p><p><b>Wrong idea:</b> \u201cI add the tops and I add the bottoms, so 1/2 + 1/3 = 2/5.\u201d</p><p><b>Why it feels right:</b> it works like adding two separate whole numbers.</p><p><b>Question to ask:</b> \u201cIs 2/5 more or less than 1/2? Can the total be smaller than one of the parts?\u201d</p>"""),
        ("Simplify a hard passage", "The textbook is too difficult to read.",
         """Rewrite this passage for students who read English as a second language:
[PASTE PASSAGE]

Use short sentences and common words. Keep these technical terms and explain each one the first time: [TERMS]. Do not remove any fact or number. After the passage, list anything you were unsure how to simplify.""",
         "Compare every number and technical term with the original.", None),
        ("Script for a five-minute video", "You want to record a short lesson.",
         """Write a script for a five-minute video on [TOPIC] for [CLASS]. About 600 words, in spoken English. Start with a question, explain one idea only, show one worked example and end with a task for the viewer. In square brackets, say what should be on the screen. Do not include statistics unless I give them to you.""",
         "Read it aloud with a timer before you record.", None),
    ]),
    ("Write quizzes and exams", [
        ("Quiz from your own notes", "You want questions only on what you taught.",
         """Write [NUMBER] multiple-choice questions using only these notes:
[PASTE NOTES]

Each question has four options and one correct answer. Each wrong option should come from a mistake that a student could really make. After each question, give the correct answer, a one-line reason and the sentence in the notes that supports it. If the notes do not support enough questions, write fewer.""",
         "Answer every question yourself before you use the quiz.",
         """<p><b>From notes on the water cycle:</b></p><p>1. Which change turns water vapour into cloud droplets?<br>A. Evaporation &nbsp; B. Condensation &nbsp; C. Melting &nbsp; D. Collection</p><p><b>Answer:</b> B. Vapour cools and becomes liquid droplets.<br><b>From the notes:</b> \u201cAs vapour rises it cools and condenses into tiny droplets, which form clouds.\u201d</p>"""),
        ("Questions at four levels", "Your paper has too many memory questions.",
         """Write eight questions on [TOPIC] for [CLASS]: two that test memory, two that test understanding, two that apply the idea to a new case, and two that ask students to compare or judge. Give the marks for each and a short model answer. Do not repeat the same skill twice.""",
         "Check that the last four cannot be answered from memory.", None),
        ("Marking guide", "Two people will mark the same answers.",
         """Here is an exam question worth [MARKS] marks:
[PASTE QUESTION]

Write a marking guide. List what earns each mark, two different answers that should get full marks, and two common answers that should get part marks, with the reason. Keep the total at [MARKS] marks.""",
         "Mark two old answers with the guide and compare with a colleague.",
         """<p><b>Question (3 marks): Why do iron gates rust faster near the sea?</b></p><ul><li>1 mark: rusting needs both water and oxygen</li><li>1 mark: sea air carries salt</li><li>1 mark: salt water conducts better, so the reaction is faster</li></ul><p><b>Part marks:</b> \u201cBecause sea air is wet\u201d gets 1 mark. It names water but not the effect of salt.</p>"""),
        ("Check my question paper", "Your paper is ready and you want a second look.",
         """Review this question paper as a careful colleague:
[PASTE PAPER, WITH NO STUDENT DETAILS]

List only real problems: unclear wording, more than one correct answer, missing data or units, marks that do not add up, or a question that gives away the answer to another. Quote the exact words each time and suggest a fix. If a question is fine, do not mention it.""",
         "You decide on each point. The AI can also flag things that are correct.", None),
    ]),
    ("Give feedback", [
        ("Feedback on a draft", "A student's draft needs comments, not marks.",
         """Here is a student's draft with the name removed:
[PASTE DRAFT]

The task was: [TASK]. Give feedback in simple English: two things that work, with a quote for each, and the two changes that would help most, with a question that makes the student think. Do not rewrite the draft and do not give a mark.""",
         "Remove names first, and change the words to sound like you.",
         """<p><b>What works:</b> your first line, \u201cOur village has three wells but only one is safe\u201d, gives the reader a clear problem at once.</p><p><b>Change first:</b> you say the water is \u201cvery bad\u201d. What did you see, smell or measure that shows this?</p>"""),
        ("Rubric for a project", "You are setting a project or presentation.",
         """Make a rubric for this project:
[DESCRIBE PROJECT] for [CLASS], total [MARKS] marks.

Use four criteria and three levels. Describe what a teacher would see at each level, and avoid words such as good or poor. Include one criterion on how students used and declared AI tools. Marks must add up to [MARKS].""",
         "Share the rubric with students before they start.", None),
        ("Group feedback after a test", "Many students made the same mistakes.",
         """These are the common mistakes in my last test on [TOPIC], with the number of students for each:
[PASTE LIST, NO NAMES]

Write a five-minute talk for the class. Start with what went well: [WHAT WENT WELL]. Explain the two most common mistakes with one new example each. Then give three practice questions with answers for me only.""",
         "Solve the practice questions before class.", None),
        ("Questions for a project viva", "You want to know whether students understand their own work.",
         """Here is the summary of a student project, with names removed:
[PASTE SUMMARY]

Write eight viva questions: three on why they made their choices, three on how a part works, and two on what would change if [CONDITION] were different. For each, say what a student who did the work would be able to explain. Do not ask for definitions.""",
         "Pick the questions that fit each student's part of the work.", None),
    ]),
    ("Save time on writing", [
        ("Message to parents", "You must share news politely and clearly.",
         """Write a message to parents about [SUBJECT]. Facts: [DATE, TIME, PLACE, WHAT TO DO]. Use simple, polite English, under 90 words, with the action and the date in the first two lines. Do not add any fact that I did not give.""",
         "Check the date, time and place against the official notice.", None),
        ("Notes from a meeting", "You have rough notes and need a clean record.",
         """Turn these rough notes into minutes:
[PASTE NOTES, WITHOUT PRIVATE DETAILS]

Use the headings Decisions, Actions (who, what, by when) and Open points. Do not guess: if a name or date is missing, write \u201cnot recorded\u201d.""",
         "Ask one person who attended to read it.", None),
        ("Lab instructions that are easy to follow", "Students keep asking what to do next.",
         """Rewrite these lab instructions as numbered steps:
[PASTE INSTRUCTIONS]

One action in each step. Put each safety warning just before the step it belongs to. Keep every quantity and unit exactly the same. At the end, list any step that is unclear or seems to be missing. Do not fill the gap yourself.""",
         "Follow the steps yourself once. You are responsible for safety, not the AI.", None),
        ("Improve any prompt", "An answer from AI was not useful.",
         """This is the prompt I used:
[PASTE PROMPT]

This is what was wrong with the answer: [PROBLEM]. Ask me up to three questions that would help. After I reply, write a better version of the prompt and explain in two lines what you changed.""",
         "Save the better version, so you do not start again next time.", None),
    ]),
]
RULES = [
    ("Keep students private", "Do not paste names, roll numbers, marks or personal details."),
    ("Fill every bracket", "Replace each [BRACKET] with your own details. Clear details give better answers."),
    ("Check before class", "AI can be wrong and still sound sure. Check facts, sums and answers."),
    ("You decide", "Use AI for a first draft. Marks and decisions about students stay with you."),
]
assert sum(len(p) for _, p in GROUPS) == 20
