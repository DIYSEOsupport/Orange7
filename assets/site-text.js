/* Editable wording and business info (name, address, phone), changed by managers at /admin.
   Wording lives in content/text/*.json and business info in content/business.json.
   The words written in each page are the originals: an empty or missing field, or a file that
   fails to load, simply shows the original wording, so a bad edit can't break a page.
   Rebuild the wording lists after changing page text in code:  node tools/build_text.js        */
(function(){
  "use strict";
  var root=document.documentElement;
  var PAGE=root.getAttribute("data-page")||"home";
  // The business info written into the pages. Anything changed at /admin replaces these everywhere.
  var NAP0={name:"Seven Grill Sports Bar",street:"1100 El Jobean Rd",unit:"Unit 128",city:"Port Charlotte",state:"FL",zip:"33948",
    phone:"941-979-8657",facebook:"https://www.facebook.com/profile.php?id=61585700823777"};
  var ATTRS=["alt","aria-label","title","placeholder"];
  var SKIP="script,style,noscript,svg,template,[data-notext]";

  function norm(s){return String(s==null?"":s).replace(/\s+/g," ").trim()}
  // Offer any text with a letter or number in it, except the business info itself
  // (name, address and phone are changed once in "Business info" and update everywhere)
  function wordy(s){
    if(s.length<2)return false;
    var rest=s;["name","street","unit","city","zip","phone","facebook"].forEach(function(k){rest=rest.split(NAP0[k]).join(" ")});
    return /[A-Za-z0-9]/.test(rest.replace(/\bFL\b/g,""));
  }
  function shared(el){return !!el.closest("header.site,footer,[data-shared]")}

  // Snapshot every piece of wording in the page as written, before page scripts add anything.
  // tools/build_text.js uses this same function to build the lists managers edit.
  function collect(){
    var out=[];
    function add(kind,el,node,attr,text){
      var t=norm(text);if(!t)return;
      // every piece gets the business-info update; only wordy ones are offered for editing
      out.push({kind:kind,el:el,node:node,attr:attr,original:t,editable:wordy(t),shared:shared(el),section:sectionOf(el,kind)});
    }
    var title=document.querySelector("title");if(title)add("head",title,title.firstChild,null,title.textContent);
    document.querySelectorAll('meta[name="description"],meta[property="og:title"],meta[property="og:description"]').forEach(function(m){add("head",m,null,"content",m.getAttribute("content"))});
    (function walk(el){
      ATTRS.forEach(function(a){if(el.hasAttribute(a))add("attr",el,null,a,el.getAttribute(a))});
      for(var c=el.firstChild;c;c=c.nextSibling){
        if(c.nodeType===3)add("text",el,c,null,c.nodeValue);
        else if(c.nodeType===1&&!c.matches(SKIP))walk(c);
      }
    })(document.body);
    return out;
  }
  function sectionOf(el,kind){
    if(kind==="head")return "Page title & Google description";
    if(kind==="attr")return "Hidden labels (screen readers & image descriptions)";
    var s=el.closest("[data-section]");
    if(s)return s.getAttribute("data-section");
    if(el.closest("header.site"))return "Header & navigation";
    if(el.closest("footer"))return "Footer";
    return "Other text";
  }

  var snap=collect();
  var TEXT={},MSG={},NAP=NAP0,reps=[];

  function digits(p){return String(p||"").replace(/\D/g,"")}
  function buildReps(){
    reps=[];
    function r(a,b){if(a&&b!=null&&a!==b)reps.push([a,b])}
    var N=NAP;
    r(NAP0.name,N.name);r(NAP0.street,N.street);r(NAP0.unit,N.unit);r(NAP0.city,N.city);
    r(NAP0.state+" "+NAP0.zip,N.state+" "+N.zip);r(NAP0.phone,N.phone);
    if(digits(N.phone).length===10)r("+1"+digits(NAP0.phone),"+1"+digits(N.phone));
    r(NAP0.facebook,N.facebook);
  }
  function nap(s){
    s=String(s);
    for(var i=0;i<reps.length;i++)s=s.split(reps[i][0]).join(reps[i][1]);
    return s;
  }
  function addressChanged(){return ["street","unit","city","state","zip","name"].some(function(k){return NAP[k]!==NAP0[k]})}
  function mapsHref(h){
    try{
      var u=new URL(h);if(!/google\.[a-z.]+$/.test(u.hostname)||u.pathname.indexOf("/maps")!==0)return h;
      var q=[NAP.name,NAP.street,NAP.unit,NAP.city,NAP.state,NAP.zip].filter(Boolean).join(" ");
      if(u.searchParams.has("destination"))u.searchParams.set("destination",q);else u.searchParams.set("query",q);
      return u.toString();
    }catch(e){return h}
  }
  // Wording for messages the page builds itself, e.g. T("No {league} games this day.",{league:"NFL"})
  function T(s,vars){
    var v=MSG[s],out=(v!=null&&norm(v)!=="")?String(v):s;
    if(vars)out=out.replace(/\{(\w+)\}/g,function(m,k){return Object.prototype.hasOwnProperty.call(vars,k)?vars[k]:m});
    return nap(out);
  }

  function apply(){
    var queues={};
    function q(list,isShared){
      (list||[]).forEach(function(sec){(sec.items||[]).forEach(function(it){
        if(!it||!it.original)return;
        var k=(isShared?"s|":"p|")+norm(it.original);(queues[k]=queues[k]||[]).push(it.text);
      })});
    }
    q(TEXT.shared,true);q(TEXT.page,false);
    snap.forEach(function(x){
      var list=x.editable&&queues[(x.shared?"s|":"p|")+x.original],v=list&&list.length?list.shift():null;
      var t=(v!=null&&norm(v)!=="")?String(v):null;
      if(x.attr){
        var cur=x.el.getAttribute(x.attr);if(cur==null)return;
        x.el.setAttribute(x.attr,nap(t!=null?t:cur));
      }else if(x.node&&x.node.parentNode){
        var raw=x.node.nodeValue,lead=raw.match(/^\s*/)[0],tail=raw.match(/\s*$/)[0];
        var nv=t!=null?lead+t+tail:raw;nv=nap(nv);
        if(nv!==raw)x.node.nodeValue=nv;
      }
    });
    if(reps.length)document.querySelectorAll("a[href]").forEach(function(a){
      var h=a.getAttribute("href"),nh=nap(h);
      if(addressChanged())nh=mapsHref(nh);
      if(nh!==h)a.setAttribute("href",nh);
    });
  }

  function get(f){return fetch("content/"+f+".json",{cache:"no-cache"}).then(function(r){if(!r.ok)throw 0;return r.json()}).catch(function(){return null})}
  var ready=Promise.all([get("text/shared"),get("text/"+PAGE),get("business")]).then(function(x){
    try{
      var sh=x[0]||{},pg=x[1]||{},biz=x[2]||{};
      TEXT={shared:sh.sections,page:pg.sections};
      [sh,pg].forEach(function(f){(f.messages||[]).forEach(function(m){if(m&&m.original)MSG[m.original]=m.text})});
      // An empty field keeps the original, except Unit, which can be emptied (no suite number)
      NAP={};Object.keys(NAP0).forEach(function(k){NAP[k]=biz[k]!=null&&(norm(biz[k])!==""||k==="unit")?norm(biz[k]):NAP0[k]});
      buildReps();apply();
    }catch(e){if(window.console)console.warn("Editable wording not applied:",e)}
    reveal();
  });
  function reveal(){root.classList.remove("st-wait")}
  setTimeout(reveal,1500);   // never hide the page for long, even on a slow connection

  window.SITE={ready:ready,T:T,nap:nap,collect:collect,business:function(){return NAP}};
})();
