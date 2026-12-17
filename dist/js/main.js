/* Site script. Edit SITE below once you have the real details. */
{
  const SITE = {
    // true on the live Netlify site (forms are handled by Netlify Forms). Set false for a local preview.
    formsLive: true,
    // WhatsApp number in international format, digits only, e.g. 91XXXXXXXXXX. Empty = not set yet.
    whatsapp: '917083549388',
    email: 'smartwritingconsultancy@gmail.com'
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

  // WhatsApp and email links: fill in when SITE has values
  document.querySelectorAll('[data-wa]').forEach(a => {
    if (SITE.whatsapp) {
      const text = encodeURIComponent(a.dataset.wa || 'Hello, I have an enquiry.');
      a.href = 'https://wa.me/' + SITE.whatsapp + '?text=' + text;
    }
  });
  document.querySelectorAll('[data-mail]').forEach(a => {
    if (SITE.email) { a.href = 'mailto:' + SITE.email; a.textContent = SITE.email; }
  });

  // Forms: Netlify Forms when live, a clear preview message otherwise
  const encode = fd => new URLSearchParams([...fd.entries()].filter(([, v]) => typeof v === 'string')).toString();
  document.querySelectorAll('form[data-form]').forEach(f => {
    const msg = f.querySelector('.msg');
    f.addEventListener('submit', async e => {
      e.preventDefault();
      if (!f.reportValidity()) return;
      const say = t => { if (msg) { msg.textContent = t; msg.classList.add('show'); msg.focus(); } };
      if (!SITE.formsLive) {
        say('This is a preview, so nothing was sent. Once the site is live, this form will reach the NxtGen team.');
        return;
      }
      try {
        const hasFile = f.querySelector('input[type=file]');
        const res = hasFile
          ? await fetch('/', { method: 'POST', body: new FormData(f) })
          : await fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: encode(new FormData(f)) });
        if (!res.ok) throw new Error(res.status);
        f.reset();
        say(f.dataset.ok || 'Thank you. We have received your message and will reply soon.');
      } catch (err) {
        say('Sorry, the form could not be sent. Please email us or message us on WhatsApp.');
      }
    });
  });

  // Book catalogue search and filter
  const q = document.getElementById('q');
  const cat = document.getElementById('cat');
  const list = document.getElementById('books');
  if (q && cat && list) {
    const count = document.getElementById('count');
    const run = () => {
      const t = q.value.trim().toLowerCase();
      let n = 0;
      list.querySelectorAll('.book').forEach(b => {
        const ok = (!cat.value || b.dataset.cat === cat.value) && (!t || b.textContent.toLowerCase().includes(t));
        b.hidden = !ok; if (ok) n++;
      });
      count.textContent = n + (n === 1 ? ' book' : ' books');
    };
    q.addEventListener('input', run);
    cat.addEventListener('change', run);
    run();
  }

  const y = document.getElementById('year');
  if (y) y.textContent = String(new Date().getFullYear());
}
