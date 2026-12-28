/* Demo: clickable prototype of VivaReady, a viva practice app. Feedback looks for key ideas in the answer.
   Everything stays in the browser. */
(() => {
  const SUBJECTS = {
    'Electrical machines': [
      ['Why is the core of a transformer laminated?', [
        ['Thin insulated sheets', /thin|sheet|layer|insulat|laminat(ed|ions?) (are|is|plates|sheet)/i, 'What are laminations, and what is between them?'],
        ['Eddy currents', /eddy/i, 'Which unwanted current flows in a solid core?'],
        ['Less heat or loss', /loss|heat|efficien/i, 'What does that current waste?']],
      'The core is made of thin sheets that are insulated from each other. This limits eddy currents, so less energy is lost as heat.'],
      ['Why does an induction motor always run below synchronous speed?', [
        ['Relative motion or slip', /slip|relative|differen/i, 'What must exist between the field and the rotor?'],
        ['Induced current in the rotor', /induc|emf|current/i, 'How does the rotor get its current?'],
        ['Torque', /torque|force|turn/i, 'What would happen to the turning force at equal speeds?']],
      'The rotor needs relative motion to the rotating field. Without it, no current is induced in the rotor, so there is no torque.']
    ],
    'Computer networks': [
      ['What happens when you type a web address and press Enter?', [
        ['DNS lookup', /dns|domain name|ip address/i, 'How does the browser find the server?'],
        ['Connection', /tcp|connect|handshake|tls/i, 'What is set up before data is sent?'],
        ['Request and response', /request|response|http|html|server sends/i, 'What does the browser ask for, and what comes back?']],
      'DNS gives the IP address of the server. The browser opens a connection, sends an HTTP request, and shows the page that comes back.'],
      ['When would you choose UDP instead of TCP?', [
        ['Speed or low delay', /fast|speed|delay|latency|real.?time|quick/i, 'What does UDP do better?'],
        ['No guarantee of delivery', /guarantee|reliab|lost|loss|acknowledg|order/i, 'What do you give up?'],
        ['An example', /video|call|voice|game|stream|dns|live/i, 'Can you name a real use?']],
      'UDP suits cases where low delay matters more than perfect delivery, such as live calls and games. Lost packets are not sent again.']
    ]
  };

  const judge = (answer, points) => points.map(([name, test, hint]) => ({ name, hint, ok: test.test(answer) }));
  if (typeof module !== 'undefined') { module.exports = { SUBJECTS, judge }; return; }

  const app = document.getElementById('viva-app');
  if (!app) return;
  let subject, index, results;
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; };
  const button = (text, act, cls = 'btn') => { const b = el('button', cls, text); b.type = 'button'; b.addEventListener('click', act); return b; };
  const screen = (title, ...parts) => {
    const h = el('h3', '', title); h.tabIndex = -1;
    app.replaceChildren(h, ...parts);
    if (screen.used) h.focus({ preventScroll: true });
    screen.used = true;
  };

  const home = () => screen('Practise for your viva', el('p', '', 'Pick a subject. You get two questions.'),
    ...Object.keys(SUBJECTS).map(s => button(s, () => { subject = s; index = 0; results = []; question(); }, 'btn alt')));

  const question = () => {
    const [q] = SUBJECTS[subject][index];
    const label = el('label', '', 'Your answer, in your own words');
    const box = el('textarea'); box.rows = 5; label.append(box);
    const warn = el('p', 'note'); warn.setAttribute('role', 'status');
    screen(q, label, warn, button('Check my answer', () => {
      if (box.value.trim().split(/\s+/).length < 4) { warn.textContent = 'Write at least one full sentence.'; box.focus(); return; }
      feedback(box.value);
    }));
    app.prepend(el('p', 'note', `${subject}: question ${index + 1} of ${SUBJECTS[subject].length}`));
  };

  const feedback = answer => {
    const [, points, model] = SUBJECTS[subject][index];
    const marks = judge(answer, points);
    const got = marks.filter(m => m.ok).length;
    results.push([got, marks.length]);
    const list = el('ul', 'viva-points');
    marks.forEach(m => list.append(el('li', m.ok ? 'ok' : 'miss', m.ok ? 'You covered: ' + m.name : 'Think about: ' + m.hint)));
    const more = el('details'); more.append(el('summary', '', 'Show a model answer'), el('p', '', model));
    const last = index + 1 === SUBJECTS[subject].length;
    screen(`${got} of ${marks.length} key ideas found`, list, more, el('p', 'note', 'This checks for key words, so it can miss a correct answer that uses other words.'),
      button(last ? 'See my summary' : 'Next question', () => { index++; last ? summary() : question(); }),
      button('Try this answer again', () => { results.pop(); question(); }, 'btn alt'));
  };

  const summary = () => {
    const got = results.reduce((a, r) => a + r[0], 0), all = results.reduce((a, r) => a + r[1], 0);
    screen('Your practice summary', el('p', '', `You covered ${got} of ${all} key ideas in ${subject}.`),
      el('p', '', got === all ? 'Now say your answers aloud without looking at the screen.' : 'Read the hints again, then explain the missing ideas aloud to a friend.'),
      button('Practise again', home));
  };
  home();
})();
