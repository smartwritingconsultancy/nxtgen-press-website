/* NIJISET site script: mobile menu, WhatsApp links, Netlify Forms (with file upload) and the footer year. */
{
  const root = document.documentElement;
  const SITE = {
    // On the live Netlify site forms are sent to Netlify Forms. A preview build sets data-forms="preview".
    formsLive: root.dataset.forms !== 'preview',
    whatsapp: root.dataset.wa || ''
  };

  const btn = document.querySelector('.menu');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  document.querySelectorAll('[data-wa]').forEach(a => {
    if (SITE.whatsapp) {
      a.href = 'https://wa.me/' + SITE.whatsapp + '?text=' + encodeURIComponent(a.dataset.wa || 'Hello NIJISET editorial office, I have a question.');
      a.target = '_blank';
      a.rel = 'noopener';
    }
  });

  // Prefill a select from ?topic=
  const params = new URLSearchParams(location.search);
  const topic = document.getElementById('e-topic');
  if (topic && params.get('topic')) {
    const opt = [...topic.options].find(o => o.value === params.get('topic'));
    if (opt) topic.value = opt.value;
  }

  // Invitation page: choose the role from ?role= or from a role card, and copy the share link
  const role = document.getElementById('j-role');
  if (role) {
    const pick = slug => {
      const opt = [...role.options].find(o => o.dataset.slug === slug);
      if (opt) role.value = opt.value;
    };
    pick(params.get('role'));
    document.querySelectorAll('a[data-role]').forEach(a => a.addEventListener('click', e => {
      e.preventDefault();
      pick(a.dataset.role);
      document.getElementById('apply').scrollIntoView();
      role.focus({ preventScroll: true });
    }));
  }
  document.querySelectorAll('[data-copy]').forEach(b => {
    const label = b.textContent;
    b.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(b.dataset.copy);
        b.textContent = 'Link copied';
      } catch (err) {
        b.textContent = 'Copy the link above';
      }
      setTimeout(() => { b.textContent = label; }, 2500);
    });
  });

  // Reject files over the size limit before upload (Netlify Forms accepts up to 8 MB per submission)
  document.querySelectorAll('input[type=file][data-max-mb]').forEach(inp => {
    inp.addEventListener('change', () => {
      const max = Number(inp.dataset.maxMb) * 1024 * 1024;
      const big = [...inp.files].some(f => f.size > max);
      inp.setCustomValidity(big ? 'This file is larger than ' + inp.dataset.maxMb + ' MB. Please email it to the editorial office instead.' : '');
      if (big) inp.reportValidity();
    });
  });

  const encode = fd => new URLSearchParams([...fd.entries()].filter(([, v]) => typeof v === 'string')).toString();
  document.querySelectorAll('form[data-form]').forEach(f => {
    const msg = f.querySelector('.msg');
    const submit = f.querySelector('[type=submit]');
    f.addEventListener('submit', async e => {
      e.preventDefault();
      if (!f.reportValidity()) return;
      const say = t => { if (msg) { msg.textContent = t; msg.classList.add('show'); msg.focus(); } };
      if (!SITE.formsLive) {
        say('This is a preview, so nothing was sent. On the live site this form reaches the NIJISET editorial office.');
        return;
      }
      const multipart = f.enctype === 'multipart/form-data';
      if (submit) submit.disabled = true;
      try {
        const res = multipart
          ? await fetch('/', { method: 'POST', body: new FormData(f) })
          : await fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: encode(new FormData(f)) });
        if (!res.ok) throw new Error(res.status);
        f.reset();
        say(f.dataset.ok || 'Thank you. We have received your message and will reply soon.');
      } catch (err) {
        say('Sorry, the form could not be sent. Please email the editorial office or message us on WhatsApp.');
      } finally {
        if (submit) submit.disabled = false;
      }
    });
  });

  const y = document.getElementById('year');
  if (y) y.textContent = String(new Date().getFullYear());
}
