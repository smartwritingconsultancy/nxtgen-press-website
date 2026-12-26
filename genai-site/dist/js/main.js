/* GenAI Smart Solutions site script. Contact details are filled in by src/build.py from src/site.json. */
{
  const SITE = {
    // true on the live Netlify site (forms are handled by Netlify Forms). Set false for a local preview.
    formsLive: document.documentElement.dataset.forms !== 'preview',
    whatsapp: document.documentElement.dataset.wa || ''
  };

  // Mobile menu
  const btn = document.querySelector('.menu');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // WhatsApp links with a ready message
  document.querySelectorAll('[data-wa]').forEach(a => {
    if (SITE.whatsapp) {
      a.href = 'https://wa.me/' + SITE.whatsapp + '?text=' + encodeURIComponent(a.dataset.wa || 'Hello GenAI Smart Solutions, I have an enquiry.');
      a.target = '_blank';
      a.rel = 'noopener';
    }
  });

  // Prefill the enquiry form from ?topic= and ?programme=
  const params = new URLSearchParams(location.search);
  const topic = document.getElementById('e-topic');
  if (topic && params.get('topic')) {
    const opt = [...topic.options].find(o => o.value === params.get('topic'));
    if (opt) topic.value = opt.value;
  }
  const prog = document.getElementById('e-prog');
  if (prog && params.get('programme')) {
    const opt = [...prog.options].find(o => o.value === params.get('programme'));
    if (opt) prog.value = opt.value;
  }

  // Programme filter by audience
  const filter = document.querySelector('.filter');
  if (filter) {
    const cards = document.querySelectorAll('[data-aud]');
    const count = document.getElementById('prog-count');
    filter.addEventListener('click', e => {
      const b = e.target.closest('button');
      if (!b) return;
      filter.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
      let n = 0;
      cards.forEach(c => {
        const ok = !b.dataset.f || c.dataset.aud.split(' ').includes(b.dataset.f);
        c.hidden = !ok; if (ok) n++;
      });
      if (count) count.textContent = 'Showing ' + n + (n === 1 ? ' programme' : ' programmes');
    });
  }

  // Forms: Netlify Forms when live, a clear message in a preview
  const encode = fd => new URLSearchParams([...fd.entries()].filter(([, v]) => typeof v === 'string')).toString();
  document.querySelectorAll('form[data-form]').forEach(f => {
    const msg = f.querySelector('.msg');
    f.addEventListener('submit', async e => {
      e.preventDefault();
      if (!f.reportValidity()) return;
      const say = t => { if (msg) { msg.textContent = t; msg.classList.add('show'); msg.focus(); } };
      if (!SITE.formsLive) {
        say(f.dataset.preview || 'This is a preview, so nothing was sent. On the live site this form reaches the GenAI Smart Solutions team.');
        return;
      }
      try {
        const res = await fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: encode(new FormData(f)) });
        if (!res.ok) throw new Error(res.status);
        f.reset();
        // The starter kit form opens its download page after sending
        if (f.dataset.next) { location.href = f.dataset.next; return; }
        say(f.dataset.ok || 'Thank you. We have received your message and will reply soon.');
      } catch (err) {
        say(f.dataset.err || 'Sorry, the form could not be sent. Please email us or message us on WhatsApp.');
      }
    });
  });

  // Sliding strip of open roles: pause and play
  const pause = document.querySelector('.jobs-pause');
  if (pause) pause.addEventListener('click', () => {
    const on = pause.closest('.jobs').classList.toggle('paused');
    pause.textContent = on ? 'Play' : 'Pause';
  });

  // Copy a ready-made invitation
  document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    const out = b.closest('section')?.querySelector('.copy-msg');
    const show = t => { if (out) { out.textContent = t; out.classList.add('show'); } };
    try {
      await navigator.clipboard.writeText(b.dataset.copy);
      show('Copied. Paste it into WhatsApp, email or LinkedIn.');
    } catch (err) {
      show(b.dataset.copy);
    }
  }));

  const y = document.getElementById('year');
  if (y) y.textContent = String(new Date().getFullYear());
}
