/* Demo: a walk through the enquiry follow-up workflow. The draft is a fixed template and nothing is sent. */
(() => {
  const root = document.getElementById('flow-demo');
  if (!root) return;
  const form = root.querySelector('form');
  const out = root.querySelector('.flow-out');
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; };
  const ASK = {
    Workshop: 'We can hold a workshop at your place, online or as a mix of both. To prepare a quote, please tell us the number of participants, their subject and two or three possible dates.',
    Course: 'Our courses are live and online. To suggest the right one, please tell us what you do now and what you would like to use AI for.',
    Consultancy: 'We can start with a short call to understand the work you want to improve. Please tell us two or three times that suit you, and who will join.'
  };
  const step = (title, ...body) => { const s = el('div', 'flow-step'); s.append(el('h4', '', title), ...body); out.append(s); return s; };
  const row = (e, status) => {
    const dl = el('dl', 'sheet-row');
    [['Name', e.name], ['Topic', e.topic], ['Message', e.message, 'wide'], ['Status', status, 'wide']].forEach(([k, v, cls]) => {
      const d = el('div', cls); d.append(el('dt', '', k), el('dd', '', v)); dl.append(d);
    });
    return dl;
  };

  form.addEventListener('submit', ev => {
    ev.preventDefault();
    if (!form.reportValidity()) return;
    const e = Object.fromEntries(new FormData(form));
    out.replaceChildren();
    const first = step('1. Saved to the sheet', row(e, 'Waiting for approval'));
    const label = el('label', '', 'You can edit the draft before you approve it.');
    const text = el('textarea');
    text.rows = 13;
    text.value = `Dear ${e.name},\n\nThank you for your enquiry. ${ASK[e.topic]}\n\nA colleague will confirm the cost and dates.\n\nKind regards,\nThe training team`;
    label.append(text);
    const send = el('button', 'btn', 'Send it'), self = el('button', 'btn alt', 'I will reply myself');
    send.type = self.type = 'button';
    const buttons = el('div', 'row'); buttons.append(send, self);
    const ask = step('2. A reply is drafted, and a person checks it', label, buttons);
    const finish = (title, note, status) => {
      buttons.remove(); text.readOnly = true; label.firstChild.textContent = 'The draft';
      const end = step(title, el('p', '', note), row(e, status));
      end.tabIndex = -1; end.focus({ preventScroll: true }); end.scrollIntoView({ block: 'nearest' });
    };
    send.addEventListener('click', () => finish('3. Sent, and the sheet is updated', 'In the real workflow, the customer now receives this email. In this demo, nothing was sent.', 'Reply sent'));
    self.addEventListener('click', () => finish('3. Kept for a personal reply', 'Nothing goes to the customer. The sheet shows that a person must reply.', 'Needs a personal reply'));
    first.tabIndex = -1; first.focus({ preventScroll: true }); first.scrollIntoView({ block: 'nearest' });
  });
})();
