const { chromium } = require('playwright');
// Rebuilds pdf/seven-grill-menu.pdf and pdf/server-playbook.pdf (links stay clickable).
// Run from the repo root: node tools/make_pdfs.js
// Pages read content/*.json with fetch, so the repo is served at a pretend address (no web server needed).
const fs=require('fs'),path=require('path');
const ROOT=path.resolve(__dirname,'..');
const TYPES={'.html':'text/html','.json':'application/json','.js':'text/javascript','.css':'text/css','.png':'image/png','.gif':'image/gif','.jpg':'image/jpeg','.jpeg':'image/jpeg','.webp':'image/webp','.svg':'image/svg+xml'};
async function serve(ctx){
  await ctx.route('https://site.api.espn.com/**',r=>r.fulfill({json:{events:[]}}));   // no live scores in a printout
  await ctx.route('http://site.local/**',r=>{
    let u=decodeURIComponent(new URL(r.request().url()).pathname);if(u.endsWith('/'))u+='index.html';
    const f=path.join(ROOT,u);
    if(!f.startsWith(ROOT)||!fs.existsSync(f))return r.fulfill({status:404,body:''});
    r.fulfill({body:fs.readFileSync(f),contentType:TYPES[path.extname(f).toLowerCase()]||'application/octet-stream'});
  });
}
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1100,height:900}});await serve(ctx);const p=await ctx.newPage();
const e=[];p.on('pageerror',x=>e.push(x.message));

await p.goto('http://site.local/index.html');await p.waitForTimeout(1500);
await p.click('#paper-open');await p.waitForTimeout(500);
await p.emulateMedia({media:'print'});
await p.pdf({path:ROOT+'/pdf/seven-grill-menu.pdf',format:'Letter',printBackground:true,scale:0.8,margin:{top:'0.4in',bottom:'0.4in',left:'0.4in',right:'0.4in'}});
const q=await ctx.newPage();q.on('pageerror',x=>e.push(x.message));await q.goto('http://site.local/server_cheat_sheet.html');await q.waitForTimeout(1200);
await q.emulateMedia({media:'print'});
await q.pdf({path:ROOT+'/pdf/server-playbook.pdf',format:'Letter',printBackground:true,scale:0.92,margin:{top:'0',bottom:'0',left:'0',right:'0'}});
console.log('errors:',e.join()||'none');await b.close();})();
