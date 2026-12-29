/* Demo: college enquiry assistant. Runs fully in the browser: it searches the sample documents
   below and quotes the best passage with its source. If nothing matches well, it says so.
   The college, its fees and its dates are invented. Tests: genai-site/tests/assistant.test.js */
(() => {
  const DOCS = [
    { id: 'admissions', title: 'Admissions guide', parts: [
      ['Who can apply', 'To apply for the four-year B.Tech, you need 10+2 with Physics, Mathematics and one more science subject, and at least 50% marks in these subjects together.', 'eligibility eligible qualification percentage requirement criteria minimum 12th intermediate'],
      ['How to apply', 'Fill in the online application form, upload your documents and pay the application fee of ₹500. You receive an application number by email.', 'apply application process procedure register registration steps'],
      ['Application dates', 'Applications open on 1 March and close on 31 May. Late applications are accepted until 15 June with a late fee of ₹250.', 'last date deadline open close start when apply admission'],
      ['Documents needed', 'Upload your 10th and 12th mark sheets, transfer certificate, a photo and an identity proof. Category and income certificates are needed only if you claim a benefit.', 'documents certificates marksheet papers bring upload required'],
      ['Entrance test', 'Seats are filled by the rank in the state entrance test. If seats remain, the college fills them by 12th marks in July.', 'entrance exam rank test selection merit without direct admission'],
      ['Lateral entry', 'Diploma holders with 45% marks can join the second year of B.Tech directly. There are 6 lateral entry seats in each branch.', 'lateral diploma polytechnic second year direct']
    ] },
    { id: 'programmes', title: 'Programme list', parts: [
      ['B.Tech branches', 'The college offers B.Tech in Computer Science, Electronics and Communication, Mechanical, and Civil Engineering. Each branch has 60 seats.', 'branch branches course courses offered department stream seats intake cse ece available many'],
      ['M.Tech and MBA', 'There are two postgraduate programmes: M.Tech in Power Systems with 18 seats, and a two-year MBA with 60 seats.', 'mtech mba postgraduate pg masters management'],
      ['Medium and class hours', 'Classes are taught in English from 9:00 am to 4:15 pm, Monday to Friday. Labs may run on some Saturdays.', 'timing timings language medium schedule working days saturday college hours']
    ] },
    { id: 'fees', title: 'Fee notice', parts: [
      ['Tuition fee', 'The B.Tech tuition fee is ₹80,000 a year. The MBA fee is ₹65,000 a year and the M.Tech fee is ₹55,000 a year.', 'tuition cost price amount much btech mba mtech yearly annual course fees'],
      ['Paying in instalments', 'You can pay the yearly tuition fee in two equal instalments, by 15 July and 15 December. There is no extra charge.', 'instalment installment emi part pay split payment two parts'],
      ['Late payment', 'If you pay a tuition instalment after the due date, a late fee of ₹50 a day is added, up to ₹2,000.', 'late fine penalty delay miss payment after due'],
      ['Scholarships', 'Students with 90% or more in 12th get a 25% cut in first-year tuition. Students with a family income below ₹2.5 lakh a year can apply for the state fee support scheme.', 'scholarship concession discount waiver merit financial help support poor income reduction'],
      ['Refund of fees', 'If you cancel before classes start, the tuition fee is refunded except ₹1,000. After classes start, no refund is given unless the seat is filled by another student.', 'refund cancel cancellation withdraw leave money back return']
    ] },
    { id: 'hostel', title: 'Hostel and transport handbook', parts: [
      ['Hostel rooms and fee', 'There are separate hostels for women and men. A shared room with meals costs ₹72,000 a year. A refundable deposit of ₹5,000 is paid once.', 'hostel accommodation stay room rent girls boys women men cost charges fees ladies'],
      ['Hostel food', 'The hostel mess serves vegetarian food every day, and egg or chicken twice a week.', 'food mess meals veg vegetarian non-veg canteen eat menu'],
      ['Hostel visiting hours', 'Parents can visit on Sundays from 10:00 am to 5:00 pm. The hostel gates close at 9:00 pm every day.', 'visit parents visitors gate curfew closing sunday'],
      ['College bus', 'College buses run on 8 routes in the city. The bus pass costs ₹18,000 a year. Routes are fixed in the first week of July.', 'bus transport travel route routes pass commute van']
    ] },
    { id: 'campus', title: 'Student handbook', parts: [
      ['Attendance', 'You need 75% attendance in each subject to sit the semester exam. With a medical certificate, 65% is accepted.', 'attendance minimum shortage medical absent leave exam'],
      ['Library hours', 'The library is open from 8:30 am to 8:00 pm on weekdays and 9:00 am to 1:00 pm on Saturdays. You can borrow 4 books for 14 days.', 'library books borrow open timing reading'],
      ['First day of classes', 'First-year classes begin on 1 August with a three-day welcome programme. The second semester begins on 10 January.', 'start begin commence first day orientation semester academic year classes'],
      ['Ragging', 'Ragging is banned. Report it to the anti-ragging committee at any hour through the student helpline on your identity card.', 'ragging complaint safety bully harassment report senior seniors'],
      ['Internships and placement cell', 'The placement cell helps students prepare for interviews and find internships from the third year. It does not guarantee a job.', 'placement placements job jobs internship company recruit interview guarantee career']
    ] }
  ];

  const STOP = new Set('a an the is are was be been am i me my we our you your he she it they them their this that these those of to in on at for from by with and or but if as do does did can could will would shall should may might must have has had what when where which who whom how why per there here any some about please tell want know need needed required much many get give let us hi hello sir madam dear also so not no than then into out up college collage student students information details detail regarding'.split(' '));
  const SAME = { fee: ['cost', 'tuition'], price: ['fee', 'cost'], charge: ['fee', 'cost'], dorm: ['hostel'], accommodation: ['hostel'], deadline: ['date', 'close'], cse: ['computer'], ece: ['electronic'], exam: ['test'], girl: ['women'], boy: ['men'], lady: ['women'], subject: ['branch'], job: ['placement'], timing: ['hour', 'open'], time: ['hour'], installment: ['instalment'], join: ['apply', 'admission'], money: ['fee'], mark: ['percentage'] };
  // Questions about one person's own case always go to staff.
  const PERSONAL = /\b(my|mine)\b.*\b(status|result|results|rank card|number|marks|receipt|login|password|payment failed|application (is|was|not)|attendance is)\b|\bdid (you|i)\b|\bhave (you|i) (received|got)\b/i;

  const stem = w => w.replace(/(ies)$/, 'y').replace(/(sses)$/, 'ss').replace(/([^s])s$/, '$1').replace(/(ing|ed)$/, m => (w.length > 6 ? '' : m));
  const words = s => (s.toLowerCase().replace(/b\.\s?tech/g, 'btech').replace(/m\.\s?tech/g, 'mtech').replace(/non-veg/g, 'nonveg').replace(/₹/g, ' ').match(/[a-z0-9%]+/g) || []);
  const terms = s => words(s).filter(w => !STOP.has(w)).map(stem);

  const PASSAGES = DOCS.flatMap(d => d.parts.map(([heading, text, extra]) => {
    const tf = {};
    const add = (s, n) => terms(s).forEach(t => { tf[t] = (tf[t] || 0) + n; });
    add(heading, 3); add(text, 1); add(extra, 2);
    return { doc: d.id, docTitle: d.title, heading, text, tf, len: Object.values(tf).reduce((a, b) => a + b, 0) };
  }));
  const avg = PASSAGES.reduce((a, p) => a + p.len, 0) / PASSAGES.length;
  const df = {};
  PASSAGES.forEach(p => Object.keys(p.tf).forEach(t => { df[t] = (df[t] || 0) + 1; }));
  const idf = t => Math.log(1 + (PASSAGES.length - (df[t] || 0) + 0.5) / ((df[t] || 0) + 0.5));

  function ask(question) {
    if (PERSONAL.test(question)) return { type: 'staff' };
    const q = [...new Set(terms(question + (/\bhow much (is|are|for|does|do)\b/i.test(question) ? ' fee' : '')))];
    if (!q.length) return { type: 'unknown', q };
    const scored = PASSAGES.map(p => {
      let score = 0, found = 0, total = 0;
      q.forEach(t => {
        const options = [[t, 1], ...(SAME[t] || []).map(s => [stem(s), 0.6])];
        const best = Math.max(...options.map(([w, k]) => {
          const f = p.tf[w] || 0;
          return f ? k * idf(w) * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * p.len / avg)) : 0;
        }));
        const known = options.some(([w]) => df[w]);
        const weight = known ? idf(t in df ? t : options.find(([w]) => df[w])[0]) : 3.2; // unknown words count against a match
        score += best; total += weight; if (best) found += weight;
      });
      return { p, score, cover: found / total };
    }).sort((a, b) => b.score - a.score);
    const [top, second] = scored;
    if (!top.score || top.cover < 0.5) return { type: 'unknown', q };
    const also = second.score > 0.72 * top.score && second.cover >= 0.5 ? second.p : null;
    return { type: 'answer', passage: top.p, also };
  }

  if (typeof module !== 'undefined') { module.exports = { ask, DOCS }; return; }

  const log = document.getElementById('chat-log');
  const form = document.getElementById('chat-form');
  const input = document.getElementById('chat-q');
  const docs = document.getElementById('chat-docs');
  if (!log || !form) return;
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; };
  const partId = p => 'doc-' + p.doc + '-' + p.heading.toLowerCase().replace(/[^a-z0-9]+/g, '-');

  DOCS.forEach(d => {
    const box = el('details'); box.id = 'doc-' + d.id;
    box.append(el('summary', '', d.title));
    d.parts.forEach(([heading, text]) => {
      const part = el('div', 'docpart'); part.id = partId({ doc: d.id, heading }); part.tabIndex = -1;
      part.append(el('b', '', heading), el('p', '', text));
      box.append(part);
    });
    docs.append(box);
  });

  const show = p => {
    docs.querySelectorAll('.docpart.on').forEach(n => n.classList.remove('on'));
    const part = document.getElementById(partId(p));
    part.closest('details').open = true;
    part.classList.add('on');
    part.focus({ preventScroll: true });
    part.scrollIntoView({ block: 'center' });
  };
  const source = p => {
    const b = el('button', 'src', 'Source: ' + p.docTitle + ', “' + p.heading + '”');
    b.type = 'button';
    b.addEventListener('click', () => show(p));
    return b;
  };

  const reply = question => {
    log.append(el('p', 'me', question));
    const r = ask(question);
    const box = el('div', 'bot');
    if (r.type === 'answer') {
      box.append(el('p', '', r.passage.text), source(r.passage));
      if (r.also) box.append(el('p', 'more-line', 'This may also help: ' + r.also.text), source(r.also));
    } else if (r.type === 'staff') {
      box.append(el('p', '', 'This is about your own case, so a person should answer it. In a real set-up, your question now goes to the admissions office with your contact details.'));
    } else {
      box.append(el('p', '', 'I could not find this in the college documents, so I will not guess. In a real set-up, your question now goes to the admissions office.'));
    }
    log.append(box);
    log.scrollTop = log.scrollHeight;
  };
  form.addEventListener('submit', e => {
    e.preventDefault();
    const q = input.value.trim();
    if (!q) return;
    input.value = '';
    reply(q);
  });
  document.querySelectorAll('[data-ask]').forEach(b => b.addEventListener('click', () => reply(b.textContent)));
})();
