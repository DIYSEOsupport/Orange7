// Builds the wording lists managers edit at /admin (content/text/*.json) from the pages themselves.
// Run from the repo root after changing page text in code:  node tools/build_text.js
// Edits already made at /admin are kept. Any edit whose original text no longer exists is listed
// so it can be re-entered by hand.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const PAGES = [
  { id: 'home', file: 'index.html', title: 'Home page' },
  { id: 'schedule', file: 'schedule.html', title: 'Schedule page' },
  { id: 'playbook', file: 'server_cheat_sheet.html', title: 'Server Playbook' },
];
const TYPES = { '.html': 'text/html', '.json': 'application/json', '.js': 'text/javascript', '.css': 'text/css' };

async function scan(ctx, pg) {
  const p = await ctx.newPage();
  await p.goto('http://site.local/' + pg.file);
  // Page scripts are off, so this sees the page exactly as written; run the same collector the site uses
  const src = fs.readFileSync(path.join(ROOT, 'assets/site-text.js'), 'utf8');
  const items = await p.evaluate(src => {
    window.fetch = () => new Promise(() => {});          // the collector only; don't apply anything
    (0, eval)(src);
    return window.SITE.collect().filter(x => x.editable).map(x => ({ original: x.original, section: x.section, shared: x.shared }));
  }, src);
  await p.close();
  // Messages the page script builds itself: every T("...") in the page
  const html = fs.readFileSync(path.join(ROOT, pg.file), 'utf8');
  const msgs = [];
  for (const m of html.matchAll(/\bT\("((?:[^"\\]|\\.)*)"/g)) {
    const t = JSON.parse('"' + m[1] + '"');
    if (!msgs.includes(t)) msgs.push(t);
  }
  return { items, msgs };
}

function group(items) {
  const secs = [];
  for (const it of items) {
    let s = secs.find(x => x.name === it.section);
    if (!s) secs.push(s = { name: it.section, items: [] });
    s.items.push({ original: it.original });
  }
  // Page title first, hidden labels last, everything else in page order
  const rank = n => n.startsWith('Page title') ? 0 : n.startsWith('Hidden labels') ? 2 : 1;
  return secs.sort((a, b) => rank(a.name) - rank(b.name));
}

// Carry over earlier edits: match by original text, in order of appearance
function merge(file, data, report) {
  let old = {};
  try { old = JSON.parse(fs.readFileSync(file, 'utf8')); } catch (e) {}
  const q = {};
  (old.sections || []).forEach(s => (s.items || []).forEach(i => (q[i.original] = q[i.original] || []).push(i.text)));
  data.sections.forEach(s => s.items.forEach(i => {
    const v = q[i.original] && q[i.original].length ? q[i.original].shift() : undefined;
    i.text = v === undefined ? i.original : v;
  }));
  const om = {};
  (old.messages || []).forEach(m => { om[m.original] = m.text; });
  data.messages = data.messages.map(t => ({ original: t, text: t in om ? om[t] : t }));
  // Report edits that no longer have a home
  Object.keys(q).forEach(k => q[k].forEach(v => { if (v != null && v !== k) report.push(`${path.basename(file)}: "${k}" → "${v}"`); }));
  Object.keys(om).forEach(k => { if (om[k] !== k && !data.messages.some(m => m.original === k)) report.push(`${path.basename(file)} (message): "${k}" → "${om[k]}"`); });
  return data;
}

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ javaScriptEnabled: false });
  await ctx.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.hostname !== 'site.local') return r.abort();
    const f = path.join(ROOT, decodeURIComponent(u.pathname));
    if (!f.startsWith(ROOT) || !fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ body: fs.readFileSync(f), contentType: TYPES[path.extname(f)] || 'application/octet-stream' });
  });
  const res = {};
  for (const pg of PAGES) res[pg.id] = await scan(ctx, pg);
  await b.close();

  // Header and footer are shared by the home and schedule pages: edit once, change both
  const shared = [];
  for (const id of ['home', 'schedule']) {
    const count = {};
    res[id].items.filter(i => i.shared).forEach(i => {
      count[i.original] = (count[i.original] || 0) + 1;
      if (shared.filter(s => s.original === i.original).length < count[i.original]) shared.push(i);
    });
  }
  // Messages used on more than one page are shared too
  const allMsgs = PAGES.map(p => res[p.id].msgs);
  const sharedMsgs = [...new Set(allMsgs.flat())].filter(t => allMsgs.filter(l => l.includes(t)).length > 1);

  const dir = path.join(ROOT, 'content/text');
  fs.mkdirSync(dir, { recursive: true });
  const report = [];
  const write = (id, data) => {
    const f = path.join(dir, id + '.json');
    fs.writeFileSync(f, JSON.stringify(merge(f, data, report), null, 2) + '\n');
    const n = data.sections.reduce((a, s) => a + s.items.length, 0);
    console.log(`content/text/${id}.json: ${n} pieces of text, ${data.messages.length} messages`);
  };
  write('shared', { page: 'Header, footer & shared messages', sections: group(shared), messages: sharedMsgs });
  for (const pg of PAGES) {
    write(pg.id, {
      page: pg.title,
      sections: group(res[pg.id].items.filter(i => !(i.shared && pg.id !== 'playbook'))),
      messages: res[pg.id].msgs.filter(t => !sharedMsgs.includes(t)),
    });
  }
  if (report.length) console.log('\nEdits whose original text is gone (re-enter these at /admin):\n' + report.join('\n'));
})();
