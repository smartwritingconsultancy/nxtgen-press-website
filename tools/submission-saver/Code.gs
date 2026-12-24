/**
 * Saves emails about books, theses, articles and applications from the three
 * websites to Google Drive, and can send an automatic "we received it" reply.
 *
 *   Website Submissions / <website> / Books | Theses | Articles | ... / <date - name - title>
 *
 * Run "setup" once. After that "saveSubmissions" runs by itself every 15 minutes.
 * Replies are OFF until "turnOnReplies" is run. "turnOffReplies" stops them.
 * It reads Gmail and sends only these replies. It only sees the Drive files that
 * it made itself, and it never deletes emails or files.
 */
function setup() {
  siteFolders_();
  ScriptApp.getProjectTriggers()
    .filter(t => t.getHandlerFunction() === 'saveSubmissions')
    .forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('saveSubmissions').timeBased().everyMinutes(15).create();
  saveSubmissions();
  console.log('Setup is complete. New emails will be saved every 15 minutes.');
}

const ROOT = 'Website Submissions';
const TZ = 'Asia/Kolkata';
const DAYS = 30;       // how far back each run looks
const MAX_TRIES = 5;   // then the folder is marked and left for a person
const TYPES = ['Books', 'Theses', 'Articles'];
const EDITORS = 'Editor Applications';
const REVIEWERS = 'Reviewer Applications';
const EXPERTS = 'Expert Applications';
const EXTRA_TYPES = {
  'nxtgenjournals.com': [EDITORS, REVIEWERS],
  'genaismartsolutions.com': [EXPERTS]
};
const CHECK_FIRST = 'Check first (was in Spam)';

const ADDRESSES = {
  'info@nxtgenpress.com':            { site: 'nxtgenpress.com' },
  'submissions@nxtgenpress.com':     { site: 'nxtgenpress.com', fallback: 'Books' },
  'info@genaismartsolutions.com':    { site: 'genaismartsolutions.com' },
  'training@genaismartsolutions.com':{ site: 'genaismartsolutions.com' },
  'editor@nxtgenjournals.com':       { site: 'nxtgenjournals.com', fallback: 'Articles' },
  'info@nxtgenjournals.com':         { site: 'nxtgenjournals.com' }
};
const SITES = ['nxtgenpress.com', 'genaismartsolutions.com', 'nxtgenjournals.com'];

const FORM_SENDER = 'formresponses@netlify.com';
const FILE_FORMS = { manuscript: 1, submission: 2 };  // form name -> files it must carry
const IGNORED_FORMS = ['newsletter', 'alerts'];
const FILE_HOSTS = /(^|\.)(cloudfront\.net|netlify\.com|netlify\.app|amazonaws\.com)$/;

const WORDS = {
  Theses: /\b(thesis|theses|dissertations?|ph\.?\s?d|synopsis)\b/i,
  Articles: /\b(articles?|papers?|journals?|call for papers|peer review)\b/i,
  Books: /\b(books?|e-?books?|textbooks?|monographs?|manuscripts?|novels?|chapters?|isbn|kdp|kindle|publish(ing|ed|er)?|publication)\b/i
};
const DOC_EXT = /\.(docx?|pdf|rtf|odt|tex|txt|epub|zip|rar|7z|pptx?|xlsx?)$/i;
const SKIP_EXT = /\.(ics|p7s|vcf|asc|exe|js|vbs|bat|cmd|scr|jar|msi|html?|lnk)$/i;

// ---------- Automatic replies ----------

const REPLIES_PER_PERSON = 3;   // a day
const REPLIES_PER_DAY = 100;    // in total
const BRANDS = {
  'nxtgenpress.com': { from: 'submissions@nxtgenpress.com', name: 'NxtGen Skills and Research Press', sign: 'NxtGen Skills and Research Press\nhttps://nxtgenpress.com' },
  'genaismartsolutions.com': { from: 'info@genaismartsolutions.com', name: 'GenAI Smart Solutions', sign: 'GenAI Smart Solutions\nhttps://www.genaismartsolutions.com' },
  'nxtgenjournals.com': { from: 'editor@nxtgenjournals.com', name: 'NxtGen Journals Editorial Office', sign: 'Editorial Office\nNxtGen Journals\nhttps://nxtgenjournals.com' }
};
const REPLIES = {
  Books: { subject: 'We have received your book submission',
    text: 'Thank you for writing to us about your book. We have received your message and will read it carefully.\n\nWe aim to send you a personal reply within 3 days.' },
  Theses: { subject: 'We have received your thesis submission',
    text: 'Thank you for writing to us about your thesis. We have received your message and will read it carefully.\n\nWe aim to send you a personal reply within 3 days.' },
  Articles: { subject: 'We have received your article submission',
    text: 'Thank you for writing to us about your article. We have received your message.\n\nWe aim to send you a first personal reply within 3 days. If your article goes to peer review, the review takes longer. This message is not a decision on your article.' },
  [EDITORS]: { subject: 'We have received your editorial board application',
    text: 'Thank you for your interest in joining our editorial board. We have received your application and will review your profile.\n\nWe aim to send you a personal reply within 3 days. This message is not a decision on your application.' },
  [REVIEWERS]: { subject: 'We have received your reviewer application',
    text: 'Thank you for your interest in reviewing for us. We have received your application and will review your profile.\n\nWe aim to send you a personal reply within 3 days. This message is not a decision on your application.' },
  [EXPERTS]: { subject: 'We have received your application',
    text: 'Thank you for your interest in working with us. We have received your application and will review your profile.\n\nWe aim to send you a personal reply within 3 days. This message is not a decision on your application.' },
  General: { subject: 'We have received your message',
    text: 'Thank you for contacting us. We have received your message.\n\nWe aim to send you a personal reply within 3 days.' }
};
const NO_REPLY_TO = /(^|[._-])(no-?reply|do-?not-?reply|mailer-daemon|postmaster|bounces?|notifications?|newsletter|alerts?)([._+-]|@)/i;

function turnOnReplies() {
  PropertiesService.getScriptProperties().setProperty('replies_from', String(Date.now()));
  console.log('Automatic replies are ON for emails that arrive from now on.');
}

function turnOffReplies() {
  PropertiesService.getScriptProperties().deleteProperty('replies_from');
  console.log('Automatic replies are OFF.');
}

/** Sends one acknowledgement, only to a real person writing for the first time about this matter. */
function reply_(msg, plan, store) {
  const from = Number(store.getProperty('replies_from'));
  if (!from || msg.date.getTime() < from) return;
  const to = plan.isForm ? plan.email : senderEmail_(msg.replyTo || msg.from);
  if (!/^[^\s@<>,;:"]+@[^\s@<>,;:"]+\.[a-z]{2,}$/i.test(to) || NO_REPLY_TO.test(to)) return;
  if (ADDRESSES[to.toLowerCase()] || /@(.+\.)?netlify\.com$/i.test(to)) return;
  if (!plan.isForm && (msg.bulk || msg.auto || msg.isAnswer)) return;

  const day = Utilities.formatDate(new Date(), TZ, 'yyyy-MM-dd');
  const person = to.toLowerCase();
  const matterKey = 'r_' + hash_([person, plan.site, plan.type, plan.title.toLowerCase()].join('|'));
  const personKey = 'n_' + day + '_' + hash_(person);
  const totalKey = 'n_' + day + '_total';
  const count = k => Number(store.getProperty(k) || 0);
  if (store.getProperty(matterKey) || count(personKey) >= REPLIES_PER_PERSON || count(totalKey) >= REPLIES_PER_DAY) return;

  const brand = BRANDS[plan.site];
  const reply = REPLIES[plan.type] || REPLIES.General;
  // A name is used only if it is plainly a name: form text must not reach strangers through us.
  const name = /^[\p{L}][\p{L}\p{M}' -]*(\. ?[\p{L}\p{M}' -]+)*\.?$/u.test(plan.name) && plan.name.length <= 50 &&
    !/\.\S{2,}/.test(plan.name) && plan.name !== 'No name' ? plan.name : '';
  const headers = [
    'From: ' + word_(brand.name) + ' <' + brand.from + '>',
    'To: ' + to,
    'Subject: ' + word_(reply.subject),
    'Auto-Submitted: auto-replied',
    'X-Auto-Response-Suppress: All',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: base64'
  ];
  const text = 'Dear ' + (name || 'Sir or Madam') + ',\n\n' + reply.text +
    '\n\nThis is an automatic message. If you want to add something, just reply to this email.\n\nRegards,\n' + brand.sign + '\n';
  const body = Utilities.base64Encode(text, Utilities.Charset.UTF_8).replace(/(.{76})/g, '$1\r\n');
  // Noted before sending: a lost reply is better than the same reply twice.
  store.setProperty(matterKey, String(Date.now()));
  store.setProperty(personKey, String(count(personKey) + 1));
  store.setProperty(totalKey, String(count(totalKey) + 1));
  Gmail.Users.Messages.send({ raw: Utilities.base64EncodeWebSafe(headers.join('\r\n') + '\r\n\r\n' + body) }, 'me');
}

function word_(s) { return '=?UTF-8?B?' + Utilities.base64Encode(s, Utilities.Charset.UTF_8) + '?='; }
function hash_(s) {
  return Utilities.base64EncodeWebSafe(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, s, Utilities.Charset.UTF_8)).slice(0, 16);
}

// ---------- Saving ----------

function saveSubmissions() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(1000)) return;
  const problems = [];
  try {
    const store = PropertiesService.getScriptProperties();
    const started = Date.now();
    const done = store.getProperties();
    const who = Object.keys(ADDRESSES).map(a => 'to:' + a + ' cc:' + a).join(' ');
    const inbox = listIds_('newer_than:' + DAYS + 'd {' + who + '}');
    const spam = listIds_('in:spam newer_than:' + DAYS + 'd {' + who + '}');
    const queue = inbox.map(id => ({ id: id, spam: false }))
      .concat(spam.map(id => ({ id: id, spam: true })))
      .filter(m => !done['d_' + m.id]);

    let saved = 0;
    for (const item of queue) {
      if (Date.now() - started > 4 * 60 * 1000) break;  // the next run carries on
      try {
        if (handle_(item, store)) saved++;
        store.setProperty('d_' + item.id, String(Date.now()));
        store.deleteProperty('p_' + item.id);
      } catch (e) {
        const state = JSON.parse(store.getProperty('p_' + item.id) || '{}');
        state.tries = (state.tries || 0) + 1;
        store.setProperty('p_' + item.id, JSON.stringify(state));
        console.error('Message ' + item.id + ', try ' + state.tries + ': ' + e);
        if (state.tries >= MAX_TRIES) {
          store.setProperty('d_' + item.id, String(Date.now()));
          store.deleteProperty('p_' + item.id);
          problems.push('https://mail.google.com/mail/#all/' + item.id + ' (' + e.message + ')');
        }
      }
    }
    prune_(store);
    console.log('Checked ' + queue.length + ' new message(s), saved ' + saved + '.');
  } finally {
    lock.releaseLock();
  }
  // A failed run makes Google email the owner, so nothing is lost silently.
  if (problems.length) throw new Error('Could not save these emails, please save them by hand: ' + problems.join(', '));
}

/** Saves one message and replies to it. Returns false when there was nothing to save. */
function handle_(item, store) {
  const msg = readMessage_(item.id);
  if (msg.labels.indexOf('SENT') >= 0) return false;
  const plan = plan_(msg);
  if (!plan) return false;
  if (!plan.type) {  // a general enquiry: nothing to save, but it still gets a reply
    if (!item.spam && !store.getProperty('t_' + msg.threadId)) tryReply_(msg, plan, store);
    return false;
  }
  if (item.spam && !plan.isForm && !msg.files.some(f => DOC_EXT.test(f.name))) return false;

  const key = 'p_' + msg.id;
  const state = JSON.parse(store.getProperty(key) || '{}');
  state.saved = state.saved || [];
  const remember = () => store.setProperty(key, JSON.stringify(state));

  const threadKey = 't_' + msg.threadId;
  if (!state.folder && !plan.isForm && !item.spam) {
    const known = (store.getProperty(threadKey) || '').split('|')[0];
    if (known && folderExists_(known)) { state.folder = known; state.followUp = true; }
  }
  if (!state.folder) {
    const parent = childFolder_(siteFolders_()[plan.site], item.spam ? CHECK_FIRST : plan.type);
    const day = Utilities.formatDate(msg.date, TZ, 'yyyy-MM-dd');
    state.folder = newFolder_([day, plan.name, plan.title].filter(String).map(clean_).join(' - '), parent);
  }
  remember();
  if (!plan.isForm && !item.spam) store.setProperty(threadKey, state.folder + '|' + Date.now());

  const stamp = Utilities.formatDate(msg.date, TZ, 'yyyy-MM-dd HH.mm');
  const names = [];
  const notes = [];
  msg.files.forEach((f, i) => {
    if (state.saved.indexOf(i) < 0) {
      const blob = Utilities.newBlob(fileBytes_(msg.id, f), f.mime || 'application/octet-stream', f.name);
      Drive.Files.create({ name: (state.followUp ? stamp + ' ' : '') + f.name, parents: [state.folder] }, blob);
      state.saved.push(i);
      remember();
    }
    names.push(f.name);
  });

  if (plan.isForm) {
    const links = formFileLinks_(msg);
    links.forEach(url => {
      const name = linkName_(url);
      if (state.saved.indexOf(url) < 0) {
        const res = UrlFetchApp.fetch(url, { muteHttpExceptions: true });
        if (res.getResponseCode() !== 200) throw new Error('file link answered ' + res.getResponseCode());
        Drive.Files.create({ name: name, parents: [state.folder] }, res.getBlob().setName(name));
        state.saved.push(url);
        remember();
      }
      names.push(name);
    });
    const wanted = FILE_FORMS[plan.form] || 0;
    if (links.length < wanted) {
      notes.push('PLEASE CHECK: the form should carry ' + wanted + ' file(s) but the email had ' + links.length +
        '. Open Netlify > this website > Forms to download what is missing.');
      const folder = Drive.Files.get(state.folder, { fields: 'name' });
      if (folder.name.indexOf('FILE MISSING') !== 0) Drive.Files.update({ name: 'FILE MISSING - ' + folder.name }, state.folder);
    }
  }
  const shared = (msg.text + ' ' + msg.html).match(/https:\/\/(drive|docs)\.google\.com\/[^\s"'<>)]+/g) || [];
  unique_(shared).forEach(u => notes.push('Shared by link, not copied: ' + u));

  const lines = [
    'Website: ' + plan.site, 'Type: ' + plan.type, 'From: ' + msg.from, 'To: ' + msg.to,
    'Date: ' + Utilities.formatDate(msg.date, TZ, 'd MMM yyyy, h:mm a') + ' (India time)',
    'Subject: ' + msg.subject,
    'Original email: https://mail.google.com/mail/#all/' + msg.id,
    'Files saved: ' + (names.join(', ') || 'none')
  ].concat(notes, ['', '----------------------------------------', '', body_(msg)]);
  Drive.Files.create(
    { name: 'Email details ' + stamp, parents: [state.folder], mimeType: 'application/vnd.google-apps.document' },
    Utilities.newBlob(lines.join('\n'), 'text/plain', 'details.txt'));
  if (!item.spam && !state.followUp) tryReply_(msg, plan, store);
  return true;
}

/** A reply that fails must not make the email be saved a second time. */
function tryReply_(msg, plan, store) {
  try {
    reply_(msg, plan, store);
  } catch (e) {
    console.error('Reply not sent for message ' + msg.id + ': ' + e);
  }
}

/**
 * Decides the website, type and folder name, or returns null to leave the email alone.
 * An empty type means a general enquiry, which is answered but not saved.
 */
function plan_(msg) {
  const to = (msg.to + ' ' + msg.cc).toLowerCase();
  const hits = Object.keys(ADDRESSES).filter(a => to.indexOf(a) >= 0);
  if (!hits.length) return null;
  const address = ADDRESSES[hits.filter(a => ADDRESSES[a].fallback)[0] || hits[0]];
  const site = address.site;

  if (senderEmail_(msg.from) === FORM_SENDER) {
    const form = ((msg.subject.match(/submission from (.+?) form/i) || [])[1] || '').trim().toLowerCase();
    if (IGNORED_FORMS.indexOf(form) >= 0) return null;
    const fields = formFields_(msg.text);
    const get = re => (fields.filter(f => re.test(f.label))[0] || { value: '' }).value;
    const title = get(/^(working )?title/i);
    let type;
    if (form === 'submission') type = 'Articles';
    else if (form === 'manuscript') type = WORDS.Theses.test(get(/^type of book/i)) ? 'Theses' : 'Books';
    else if (form === 'editorial-application') type = /reviewer/i.test(get(/^role/i)) ? REVIEWERS : EDITORS;
    else if (form === 'expert-application') type = EXPERTS;
    else type = classify_(site, [get(/^(topic|about|i am interested in)/i), get(/^message/i)].join('\n'));
    return { email: get(/^email/i).trim(), site: site, type: type, isForm: true, form: form, name: get(/^(full|your) name|^name/i) || 'No name',
             title: title || (/-application$/.test(form) ? get(/^role/i) : 'Website enquiry') };
  }

  const hasDoc = msg.files.some(f => DOC_EXT.test(f.name));
  if (!hasDoc && (msg.bulk || msg.auto)) return null;
  const fileNames = msg.files.map(f => f.name).join(' ').replace(/[_-]/g, ' ');
  const type = applicationType_(site, msg.subject + '\n' + body_(msg).slice(0, 1500), fileNames) ||
    classify_(site, [msg.subject, body_(msg).slice(0, 4000), fileNames].join('\n'));
  // Cold sales mail is not answered, because an answer only brings more of it.
  if (!type && !hasDoc && msg.labels.some(l => /^CATEGORY_(PROMOTIONS|SOCIAL|FORUMS|UPDATES)$/.test(l))) return null;
  return { site: site, type: type || (hasDoc ? address.fallback || 'Other' : ''), isForm: false,
           name: senderName_(msg.from), title: msg.subject.replace(/^((re|fwd?|fw):\s*)+/i, '') || 'No subject' };
}

function classify_(site, text) {
  const order = site === 'nxtgenjournals.com' ? ['Articles', 'Theses', 'Books'] : ['Theses', 'Books', 'Articles'];
  return order.filter(t => WORDS[t].test(text))[0] || '';
}

/** Spots people who apply by email to be an editor, reviewer or trainer. */
function applicationType_(site, text, fileNames) {
  const cv = /\b(cv|resume|curriculum vitae|bio-?data)\b/i;
  const near = (asks, role) => new RegExp('\\b(' + asks + ')\\b[^.\\n]{0,80}\\b(' + role + ')\\b|\\b(' + role + ') (application|position|role)\\b', 'i').test(text);
  if (site === 'nxtgenjournals.com') {
    const asks = 'apply|applying|application (for|to)|join|joining|interested in|interest in|serve|serving|nominat\\w+|willing to';
    if (near(asks, 'reviewers?')) return REVIEWERS;
    if (near(asks, 'editors?|editorial board|advisory board|board member') || cv.test(fileNames)) return EDITORS;
  }
  // Colleges ask us FOR trainers, so only plain words of applying count here.
  if (site === 'genaismartsolutions.com' &&
      (near('apply|applying|application for|join|work as|working as', 'trainer|mentor|resource person|consultant|engineer') || cv.test(fileNames))) return EXPERTS;
  return '';
}

/** Netlify emails are "Label:\nvalue" blocks separated by blank lines. */
function formFields_(text) {
  return text.replace(/\r/g, '').split(/\n---\n/)[0].split(/\n{2,}(?=[^\n]+:(?:\n|$))/).map(b => {
    const i = b.indexOf(':\n');
    return i < 0 ? { label: b.trim().replace(/:$/, ''), value: '' }
                 : { label: b.slice(0, i).trim(), value: b.slice(i + 2).trim() };
  });
}

/** Files uploaded in a website form arrive as links to Netlify's own storage. */
function formFileLinks_(msg) {
  const urls = (msg.text.split(/\n---\r?\n/)[0] + ' ' + msg.html).replace(/&amp;/g, '&').match(/https:\/\/[^\s"'<>]+/g) || [];
  return unique_(urls.map(u => u.replace(/[).,;]+$/, ''))).filter(u => {
    const host = u.split('/')[2].toLowerCase();
    return FILE_HOSTS.test(host) && /\.(docx?|pdf)$/i.test(linkName_(u));
  });
}

function linkName_(url) {
  const last = url.split(/[?#]/)[0].split('/').pop();
  try { return decodeURIComponent(last); } catch (e) { return last; }
}

// ---------- Gmail ----------

function listIds_(q) {
  const ids = [];
  let page;
  do {
    const res = Gmail.Users.Messages.list('me', { q: q, maxResults: 100, pageToken: page, includeSpamTrash: /in:spam/.test(q) });
    (res.messages || []).forEach(m => ids.push(m.id));
    page = res.nextPageToken;
  } while (page && ids.length < 1000);
  return ids.reverse();  // oldest first, so replies come after the first email
}

function readMessage_(id) {
  const m = Gmail.Users.Messages.get('me', id, { format: 'full' });
  const header = n => ((m.payload.headers || []).filter(h => h.name.toLowerCase() === n)[0] || { value: '' }).value;
  const out = { id: m.id, threadId: m.threadId, labels: m.labelIds || [], date: new Date(Number(m.internalDate)),
    from: header('from'), replyTo: header('reply-to'), to: header('to'), cc: header('cc'), subject: header('subject'),
    bulk: !!header('list-unsubscribe') || /bulk|list|junk/i.test(header('precedence')),
    isAnswer: !!header('in-reply-to'),
    auto: /^auto/i.test(header('auto-submitted')) || !!header('x-autoreply') || /auto_reply/i.test(header('precedence')), text: '', html: '', files: [] };
  const walk = p => {
    const h = n => ((p.headers || []).filter(x => x.name.toLowerCase() === n)[0] || { value: '' }).value;
    if (p.filename) {
      const inlineImage = /^image\//.test(p.mimeType) && (/^inline/i.test(h('content-disposition')) || h('content-id'));
      if (!inlineImage && !SKIP_EXT.test(p.filename)) {
        out.files.push({ name: p.filename, mime: p.mimeType, attachmentId: p.body.attachmentId, data: p.body.data });
      }
    } else if (p.mimeType === 'text/plain' && p.body && p.body.data) out.text += text_(p.body.data) + '\n';
    else if (p.mimeType === 'text/html' && p.body && p.body.data) out.html += text_(p.body.data);
    (p.parts || []).forEach(walk);
  };
  walk(m.payload);
  if (!out.text.trim()) {
    out.text = out.html.replace(/<(style|script)[\s\S]*?<\/\1>/gi, '').replace(/<br\s*\/?>|<\/(p|div|tr|li|h\d)>/gi, '\n')
      .replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
      .replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&');
  }
  return out;
}

/** The Gmail service hands data over as bytes, or as web-safe base64 text. */
function bytes_(data) { return typeof data === 'string' ? Utilities.base64DecodeWebSafe(data) : data; }
function text_(data) { return Utilities.newBlob(bytes_(data)).getDataAsString('UTF-8'); }
function fileBytes_(messageId, f) {
  return bytes_(f.attachmentId ? Gmail.Users.Messages.Attachments.get('me', messageId, f.attachmentId).data : f.data);
}

/** The message without the quoted older emails or Netlify's unsubscribe line. */
function body_(msg) {
  return msg.text.replace(/\r/g, '').split(/\n---\nUnsubscribe from these form/)[0]
    .split(/\nOn [^\n]{5,120}(\n[^\n]{0,120})?wrote:\n/)[0].split('\n').filter(l => l[0] !== '>').join('\n').trim();
}

function senderEmail_(from) { return ((from.match(/<([^>]+)>/) || [0, from])[1]).trim().toLowerCase(); }
function senderName_(from) {
  return from.replace(/<[^>]*>/, '').replace(/"/g, '').trim() || senderEmail_(from).split('@')[0];
}
function clean_(s) { return s.replace(/[\\\/:*?"<>|\s]+/g, ' ').trim().slice(0, 80).trim(); }
function unique_(a) { return a.filter((x, i) => a.indexOf(x) === i); }

// ---------- Drive ----------

/** Finds or makes the main folder and one folder per website. Returns {website: folderId}. */
function siteFolders_() {
  const store = PropertiesService.getScriptProperties();
  let root = store.getProperty('root');
  if (!root || !folderExists_(root)) {
    root = newFolder_(ROOT, 'root');
    store.setProperty('root', root);
  }
  const out = {};
  SITES.forEach(site => {
    const isNew = !store.getProperty('c_' + root + '_' + site);
    out[site] = childFolder_(root, site);
    if (isNew) TYPES.concat(EXTRA_TYPES[site] || []).forEach(t => childFolder_(out[site], t));
  });
  return out;
}

function childFolder_(parent, name) {
  const store = PropertiesService.getScriptProperties();
  const key = 'c_' + parent + '_' + name;
  let id = store.getProperty(key);
  if (!id || !folderExists_(id)) {
    id = newFolder_(name, parent);
    store.setProperty(key, id);
  }
  return id;
}

function newFolder_(name, parent) {
  return Drive.Files.create({ name: name, mimeType: 'application/vnd.google-apps.folder', parents: [parent] }).id;
}

function folderExists_(id) {
  try {
    return !Drive.Files.get(id, { fields: 'trashed' }).trashed;
  } catch (e) {
    if (/not found|404/i.test(String(e))) return false;
    throw e;  // a passing Drive error must not create a second set of folders
  }
}

/** Forgets old message ids, so the script's small memory never fills up. */
function prune_(store) {
  const all = store.getProperties();
  const old = days => Date.now() - days * 86400000;
  Object.keys(all).forEach(k => {
    if ((k.indexOf('d_') === 0 && Number(all[k]) < old(DAYS + 15)) ||
        (k.indexOf('r_') === 0 && Number(all[k]) < old(7)) ||
        (k.indexOf('n_') === 0 && k.slice(2, 12) < Utilities.formatDate(new Date(old(2)), TZ, 'yyyy-MM-dd')) ||
        (k.indexOf('t_') === 0 && Number(all[k].split('|')[1]) < old(365))) store.deleteProperty(k);
  });
}
