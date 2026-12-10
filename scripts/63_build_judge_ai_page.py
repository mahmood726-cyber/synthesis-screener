"""Build the 40-record strictness judging page WITH AI advice, shown only after the judge has answered.
Layout: review criteria (left) and trial (right). Answer y/n/u; the first answer is kept apart from later revisions.
Advice is shown up front by default (optional Blind mode hides it until answered; the export records which mode each answer used). For each criterion domain it shows the AI's verbatim
criterion quote, the verbatim evidence quote from the record, a status (met / not met / unclear / not stated) and a one-line
meaning, drawn as yellow highlights joined by yellow lines, plus the AI's bottom line and the original screener score.
Quotes are verified as verbatim substrings here; a failing quote loses its link but keeps its explanation.
Inputs: data/raw/heart_adjud/sheet.csv (scripts/61) and advice/out_0.json, out_1.json (AI, blind to labels and scores).
Writes data/raw/heart_adjud/judge_heart_40_ai.html (gitignored). Usage: python scripts/63_build_judge_ai_page.py"""
import importlib.util
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/raw/heart_adjud/judge_heart_40_ai.html"


def main():
    spec = importlib.util.spec_from_file_location("s59", ROOT / "scripts/59_heart_report.py")
    s59 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s59)
    scored = s59.load().set_index("id")
    sheet = pd.read_csv(ROOT / "data/raw/heart_adjud/sheet.csv", dtype=str).fillna("")
    adv = {}
    for k in (0, 1):
        adv.update(json.loads((ROOT / f"data/raw/heart_adjud/advice/out_{k}.json").read_text(encoding="utf-8")))
    assert set(adv) == set(sheet.id), f"advice ids differ: missing {sorted(set(sheet.id) - set(adv))[:5]}, extra {sorted(set(adv) - set(sheet.id))[:5]}"
    cards = json.loads((ROOT / "data/raw/heart_adjud/advice/cards.json").read_text(encoding="utf-8")) if (ROOT / "data/raw/heart_adjud/advice/cards.json").exists() else {}
    recs, bad, total = [], 0, 0
    for r in sheet.itertuples():
        checks = []
        for c in adv[r.id]["checks"]:
            total += 1
            crit, ev = c.get("criterion", ""), c.get("evidence", "")
            ok_c = bool(crit) and crit in r.review_criteria
            ok_e = (ev == "") or (ev in r.trial_title) or (ev in r.trial_abstract)
            if not ok_c or not ok_e:                                   # quote not verbatim: keep the explanation, drop the link
                bad += 1
                if not ok_c: crit = ""
                if not ok_e: ev = ""
            checks.append(dict(domain=c["domain"], criterion=crit, evidence=ev, status=c["status"], meaning=c["meaning"], unverified=not (ok_c and ok_e)))
        recs.append(dict(id=r.id, criteria=r.review_criteria, title=r.trial_title, abstract=r.trial_abstract, checks=checks, bottom=adv[r.id]["bottom_line"], reg=cards.get(r.id),
                         ai_score=int(scored.loc[r.id, "score"]), ai_reason=str(scored.loc[r.id, "reason"])))
    page = HTML.replace("__DATA__", json.dumps(recs, ensure_ascii=False).replace("</", "<\\/"))
    OUT.write_text(page, encoding="utf-8"); print(f"{len(recs)} records, {total} checks, {bad} with a non-verbatim quote (link dropped) -> {OUT} ({OUT.stat().st_size // 1000} KB)")


HTML = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Strictness check with AI advice</title>
<style>
:root{--bg:#fafafa;--fg:#1c1c1c;--card:#fff;--line:#d9d9d9;--acc:#1a5fb4;--ok:#2a7a3b;--no:#b3261e;--un:#8a6d00}
body{margin:0;font:15px/1.5 system-ui,Segoe UI,Arial,sans-serif;background:var(--bg);color:var(--fg)}
header{position:sticky;top:0;background:var(--card);border-bottom:1px solid var(--line);padding:10px 16px;display:flex;gap:12px;align-items:center;flex-wrap:wrap;z-index:5}
button{font:inherit;padding:6px 12px;border:1px solid var(--line);background:#fff;border-radius:6px;cursor:pointer}
button.sel{outline:3px solid var(--acc)}
#wrap{position:relative;max-width:1300px;margin:0 auto;padding:12px 16px 80px}
#cols{display:grid;grid-template-columns:1fr 1fr;gap:110px;position:relative;z-index:2}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 16px}
.card h3{margin:0 0 6px;font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:#555}
.txt{white-space:pre-wrap}
mark{background:#ffe53a;color:inherit;padding:0 1px;border-radius:2px}
mark.ns{background:#fff4a8;outline:1px dashed #b39500}
mark sup{font-size:10px;font-weight:700;background:#222;color:#fff;border-radius:8px;padding:0 4px;margin-left:2px}
#svg{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;z-index:3;overflow:visible}
.meta{color:#555;font-size:13px}
#ask{margin:12px 0}
#adv{display:none;margin-top:12px;border:2px solid #e6b800;background:#fffbe0;border-radius:8px;padding:10px 14px;position:relative;z-index:2}
.pill{display:inline-block;padding:0 8px;border-radius:10px;font-weight:600;font-size:13px}
.keep{background:#d9f2de;color:var(--ok)} .rej{background:#fbdad7;color:var(--no)} .unc{background:#fdecc0;color:var(--un)} .nst{background:#e6e6e6;color:#444}
.row{display:grid;grid-template-columns:26px 100px 1fr;gap:8px;padding:6px 0;border-top:1px solid #ecd98a}
.q{font-style:italic;color:#333}
#reg .h{font-weight:700;font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:#555}
#reg dl{margin:4px 0;display:grid;grid-template-columns:110px 1fr;gap:2px 8px;font-size:14px} #reg dt{color:#555} #reg dd{margin:0}
textarea{width:100%;box-sizing:border-box;min-height:44px;font:inherit}
</style></head><body>
<header><strong id="pos"></strong><progress id="bar" max="1" value="0"></progress><span id="done" class="meta"></span>
<button id="prev">&larr; Prev</button><button id="next">Next &rarr;</button><button id="unans">Next unanswered</button><button id="export">Export CSV</button><label class="meta"><input type="checkbox" id="blind"> Blind mode (hide AI until I answer)</label></header>
<div id="wrap">
<p class="meta">Question for every trial: <b>would a careful reviewer applying THIS review's criteria pass this trial to full-text review?</b> The AI's evidence for each record is shown up front: read the strip, check the yellow links, answer. Keys: y / n / u, arrows to move. (Tick Blind mode to hide the AI until you answer.)</p>
<div id="sum" class="card" style="margin-bottom:12px;border:2px solid #e6b800;background:#fffbe0;display:none"></div>
<div id="cols"><div class="card"><h3>Review criteria</h3><div id="crit" class="txt"></div></div>
<div class="card"><h3>Trial</h3><div id="title" class="txt" style="font-weight:600"></div><div id="abs" class="txt" style="margin-top:8px"></div>
<div id="reg" style="margin-top:12px;border-top:2px solid #e6b800;padding-top:8px"></div></div></div>
<div id="ask"><button data-v="Y">Pass to full text (y)</button> <button data-v="N">Not eligible (n)</button> <button data-v="U">Unsure (u)</button>
<span id="mine" class="meta"></span></div>
<div id="adv"><div><b>AI bottom line:</b> <span id="bot"></span></div>
<div class="meta" style="margin:4px 0 6px">Yellow = text the AI links. Each numbered line joins what the review requires (left) to what the record says (right); the label on the line is the AI's verdict. Dashed yellow = required by the review but not stated in the record.</div>
<div class="meta" style="margin-bottom:4px"><span id="ln"></span> <button id="redraw" style="padding:1px 8px;font-size:12px">Redraw lines</button></div>
<div id="list"></div>
<div class="meta" style="margin-top:8px">Original screener (frozen v1 prompt): score <span id="sc" class="pill"></span> <span id="verdict"></span> &mdash; its reason: <span id="why"></span></div></div>
<textarea id="cm" placeholder="Optional comment"></textarea>
<svg id="svg"></svg></div>
<script>
var D=__DATA__, KEY='heart40_ai_judge_v2', ans={}, i=0, BLIND=false;
try{BLIND=localStorage.getItem(KEY+'_blind')==='1'}catch(e){}
try{ans=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){ans={}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(ans))}catch(e){}}
function $(x){return document.getElementById(x)}
var COL={'met':'#2a7a3b','not met':'#b3261e','unclear':'#8a6d00','not stated':'#555'}, PILL={'met':'keep','not met':'rej','unclear':'unc','not stated':'nst'};
function spans(text,items,side){var out=[];items.forEach(function(c,k){var q=side==='c'?c.criterion:c.evidence;if(!q)return;var s=text.indexOf(q);if(s<0)return;out.push({s:s,e:s+q.length,k:k})});
  out.sort(function(a,b){return a.s-b.s});var res=[],end=-1;out.forEach(function(o){if(o.s>=end){res.push(o);end=o.e}});return res}
function render(el,text,items,side,on){el.textContent='';if(!on){el.appendChild(document.createTextNode(text));return}
  var sp=spans(text,items,side),pos=0;sp.forEach(function(o){if(o.s>pos)el.appendChild(document.createTextNode(text.slice(pos,o.s)));
    var m=document.createElement('mark');m.setAttribute('data-c',o.k);m.setAttribute('data-side',side);m.textContent=text.slice(o.s,o.e);
    var sup=document.createElement('sup');sup.textContent=String(o.k+1);m.appendChild(sup);el.appendChild(m);pos=o.e});
  if(pos<text.length)el.appendChild(document.createTextNode(text.slice(pos)))}
function lines(){var svg=$('svg');while(svg.firstChild)svg.removeChild(svg.firstChild);var d=D[i],a=ans[d.id];if(BLIND&&(!a||!a.v))return;
  var drawn=0,w=$('wrap').getBoundingClientRect(),ns='http://www.w3.org/2000/svg';svg.setAttribute('viewBox','0 0 '+w.width+' '+w.height);
  d.checks.forEach(function(c,k){var cm=$('crit').querySelector('mark[data-c="'+k+'"]');if(!cm)return;
    var em=document.querySelector('#cols .card:nth-child(2) mark[data-c="'+k+'"]');
    if(!em){cm.className='ns';return}
    var p=cm.getBoundingClientRect(),q=em.getBoundingClientRect(),x1=p.right-w.left,y1=p.top+p.height/2-w.top,x2=q.left-w.left,y2=q.top+q.height/2-w.top;
    var path=document.createElementNS(ns,'path');path.setAttribute('d','M'+x1+','+y1+' C'+(x1+60)+','+y1+' '+(x2-60)+','+y2+' '+x2+','+y2);
    var under=path.cloneNode(true);under.setAttribute('fill','none');under.setAttribute('stroke','#7a6200');under.setAttribute('stroke-width','6');under.setAttribute('stroke-opacity','.45');svg.appendChild(under);
    path.setAttribute('fill','none');path.setAttribute('stroke','#ffd400');path.setAttribute('stroke-width','3.5');path.setAttribute('stroke-linecap','round');svg.appendChild(path);drawn++;
    var mx=(x1+x2)/2,my=(y1+y2)/2,t=document.createElementNS(ns,'text');t.setAttribute('x',mx);t.setAttribute('y',my+4);t.setAttribute('text-anchor','middle');
    t.setAttribute('font-size','12');t.setAttribute('font-weight','700');t.setAttribute('fill',COL[c.status]||'#333');t.setAttribute('stroke','#fff');t.setAttribute('stroke-width','4');t.setAttribute('paint-order','stroke');
    t.textContent=(k+1)+' '+c.status;svg.appendChild(t)});
  var tot=d.checks.filter(function(c){return c.evidence}).length;$('ln').textContent='Lines drawn: '+drawn+' of '+tot+' linkable checks.'}
function regPanel(d,reveal){var R=$('reg');R.textContent='';if(!reveal||!d.reg)return;var g=d.reg,h=document.createElement('div');h.className='h';h.textContent='ClinicalTrials.gov record';R.appendChild(h);
  var st=document.createElement('div');var pl=document.createElement('span');pl.className='pill '+(g.status==='validated'?'keep':g.status==='suspect'?'unc':'nst');
  pl.textContent=g.status==='validated'?'linked':g.status==='suspect'?'suspect link':'not linked';st.appendChild(pl);st.appendChild(document.createTextNode(' '+g.reason));R.appendChild(st);
  if(!g.card)return;var c=g.card,dl=document.createElement('dl');
  function row(k,v){if(v===''||v==null||(Array.isArray(v)&&!v.length))return;var a=document.createElement('dt');a.textContent=k;var b=document.createElement('dd');b.textContent=Array.isArray(v)?v.join('; '):String(v);dl.appendChild(a);dl.appendChild(b)}
  row('Registration',c.nct+(c.status?' ('+c.status.toLowerCase()+')':''));row('Title',c.official_title||c.title);row('Design',[c.study_type,c.allocation,c.model,c.masking&&('masking: '+c.masking)].filter(Boolean).join(', '));
  row('Enrolment',c.enrollment);row('Conditions',c.conditions);
  row('Arms',c.arms.map(function(a){return a.label+' ['+a.type.toLowerCase()+']: '+(a.interventions||[]).join(', ')}));
  row('Primary outcome',c.primary_outcomes.map(function(o){return o.measure+(o.time_frame?' ('+o.time_frame+')':'')}));
  row('Population',[c.sex&&('sex: '+c.sex),c.min_age&&('min age '+c.min_age),c.max_age&&('max age '+c.max_age)].filter(Boolean).join(', '));row('Has results',c.has_results?'yes':'no');R.appendChild(dl);
  if(c.eligibility){var de=document.createElement('details');var sm=document.createElement('summary');sm.textContent='Registered eligibility criteria';de.appendChild(sm);var pre=document.createElement('div');pre.className='txt';pre.style.fontSize='13px';pre.textContent=c.eligibility;de.appendChild(pre);R.appendChild(de)}}
function show(){var d=D[i],a=ans[d.id]||{},have=!!a.v,reveal=!BLIND||have;$('blind').checked=BLIND;
  $('pos').textContent='Record '+(i+1)+' / '+D.length;
  render($('crit'),d.criteria,d.checks,'c',reveal);
  var inTitle=d.checks.map(function(c){return c.evidence&&d.title.indexOf(c.evidence)>=0});
  var tchecks=d.checks.map(function(c,k){return inTitle[k]?c:{}}),achecks=d.checks.map(function(c,k){return inTitle[k]?{}:c});
  render($('title'),d.title,tchecks,'e',reveal);render($('abs'),d.abstract||'(no abstract)',achecks,'e',reveal);
  [].forEach.call(document.querySelectorAll('#ask button'),function(b){b.className=(a.r||a.v)===b.getAttribute('data-v')?'sel':''});
  regPanel(d,reveal);
  $('mine').textContent=have?('  Your first answer: '+a.v+(a.r&&a.r!==a.v?'  (revised to '+a.r+')':'')):'';
  $('adv').style.display=reveal?'block':'none';
  var S=$('sum');S.style.display=reveal?'block':'none';S.textContent='';
  if(reveal){var bl=document.createElement('div');bl.style.fontWeight='600';bl.textContent='AI: '+d.bottom;S.appendChild(bl);var ch=document.createElement('div');ch.style.marginTop='6px';
    d.checks.forEach(function(c,k){var sp=document.createElement('span');sp.className='pill '+(PILL[c.status]||'nst');sp.style.marginRight='8px';sp.textContent=(k+1)+' '+c.domain+': '+c.status;ch.appendChild(sp)});S.appendChild(ch)}
  if(reveal){$('bot').textContent=d.bottom;var L=$('list');L.textContent='';
    d.checks.forEach(function(c,k){var r=document.createElement('div');r.className='row';
      var n=document.createElement('b');n.textContent=String(k+1);r.appendChild(n);
      var s=document.createElement('div');var dm=document.createElement('div');dm.textContent=c.domain;dm.style.textTransform='capitalize';s.appendChild(dm);
      var pl=document.createElement('span');pl.className='pill '+(PILL[c.status]||'nst');pl.textContent=c.status;s.appendChild(pl);r.appendChild(s);
      var b=document.createElement('div');var l1=document.createElement('div');l1.className='q';l1.textContent='Review requires: “'+(c.criterion||'(quote unavailable)')+'”';b.appendChild(l1);
      var l2=document.createElement('div');l2.className='q';l2.textContent=c.evidence?'Record says: “'+c.evidence+'”':'Record says: (nothing on this in the title/abstract)';b.appendChild(l2);
      var l3=document.createElement('div');l3.textContent='Meaning: '+c.meaning;b.appendChild(l3);r.appendChild(b);L.appendChild(r)});
    $('sc').textContent=d.ai_score+'/100';var kp=d.ai_score>=25;$('sc').className='pill '+(kp?'keep':'rej');
    $('verdict').textContent=kp?'(passed to full text, threshold 25)':'(rejected, threshold 25)';$('why').textContent=d.ai_reason}
  $('cm').value=a.c||'';
  var n=D.filter(function(x){return ans[x.id]&&ans[x.id].v}).length;$('bar').value=n/D.length;$('done').textContent=n+' of '+D.length+' answered';
  requestAnimationFrame(function(){requestAnimationFrame(lines)});setTimeout(lines,150);setTimeout(lines,600)}
function answer(v){var d=D[i],a=ans[d.id]||{};if(!a.v){a.v=v;a.m=BLIND?'blind':'shown'}else{a.r=v}ans[d.id]=a;save();show()}
[].forEach.call(document.querySelectorAll('#ask button'),function(b){b.onclick=function(){answer(b.getAttribute('data-v'))}});
$('cm').oninput=function(){var d=D[i],a=ans[d.id]||{};a.c=$('cm').value;ans[d.id]=a;save()};
function go(n){i=Math.max(0,Math.min(D.length-1,n));show();window.scrollTo(0,0)}
$('prev').onclick=function(){go(i-1)};$('next').onclick=function(){go(i+1)};
$('unans').onclick=function(){for(var k=1;k<=D.length;k++){var j=(i+k)%D.length;if(!(ans[D[j].id]&&ans[D[j].id].v)){go(j);return}}};
document.addEventListener('keydown',function(e){if(e.target.tagName==='TEXTAREA')return;var c=e.key.toLowerCase();
  if(c==='y')answer('Y');else if(c==='n')answer('N');else if(c==='u')answer('U');else if(e.key==='ArrowLeft')go(i-1);else if(e.key==='ArrowRight')go(i+1)});
$('blind').onchange=function(){BLIND=$('blind').checked;try{localStorage.setItem(KEY+'_blind',BLIND?'1':'0')}catch(e){}show()};
window.addEventListener('resize',lines);window.addEventListener('load',lines);$('redraw').onclick=lines;
if(window.ResizeObserver){new ResizeObserver(function(){lines()}).observe($('wrap'))}
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(lines);
function q(s){s=String(s==null?'':s);if(/^[=+@\t\r]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'}
$('export').onclick=function(){var out=['id,judgement_YNU,revised_YNU,advice_mode,comment'];D.forEach(function(d){var a=ans[d.id]||{};out.push([q(d.id),q(a.v||''),q(a.r||''),q(a.m||''),q(a.c||'')].join(','))});
  var blob=new Blob(['﻿'+out.join('\n')],{type:'text/csv;charset=utf-8'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='adjudication_answers.csv';
  document.body.appendChild(a);a.click();document.body.removeChild(a);setTimeout(function(){URL.revokeObjectURL(url)},1000)};
show();
</script></body></html>
"""



if __name__ == "__main__":
    main()
