import json, re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from episodes import EPISODES

FACES = json.load(open(os.path.join(os.path.dirname(__file__), 'faces.json')))
OUT = os.path.join(os.path.dirname(__file__), '..', 'anim')
WHO = {'haru': '하루 (실험조수)', 'sia': '시아 (인턴)', 'moa': '모아 (인턴)'}

CSS = r"""
:root{--ink:#1f2330;--paper:#fff;--soft:#f3f5fa;--blue:#2b59c3;--gold:#ffcf3a;--green:#2e9d5b;--red:#d64545;--orange:#e07b16;--grey:#9aa1b2}
*{box-sizing:border-box;min-width:0}
html,body{margin:0;background:var(--paper);color:var(--ink)}
body{font-family:"Galmuri11","Galmuri9",system-ui,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;line-height:1.5;overflow-x:clip}
.wrap{max-width:560px;margin:0 auto;padding:16px 14px 28px}
.kicker{font-size:12px;color:var(--blue)}
.kicker a{color:var(--blue)}
h1{font-size:20px;margin:4px 0 2px}
.sub{font-size:13px;color:#5a6172;margin:0 0 12px}
.stage{position:relative;background:var(--soft);border:3px solid var(--ink);box-shadow:5px 5px 0 var(--ink);padding:40px 10px 16px;overflow:hidden;
 background-image:linear-gradient(#e6eaf3 1px,transparent 1px),linear-gradient(90deg,#e6eaf3 1px,transparent 1px);background-size:16px 16px}
.counter{position:absolute;top:8px;right:10px;font-size:12px;background:#fff;border:2px solid var(--ink);padding:2px 6px;z-index:5}
.col{display:flex;flex-direction:column;align-items:center}
.row{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;width:100%}
.box{background:#fff;border:3px solid var(--ink);box-shadow:4px 4px 0 var(--ink);padding:8px 10px;font-size:14px;text-align:center;position:relative}
.box .tag,.lbl{display:block;font-size:11px;color:var(--grey)}
.box.red{background:#fff4f4;border-color:var(--red);box-shadow:4px 4px 0 var(--red)}
.box.green{background:#eaf7ef;border-color:var(--green);box-shadow:4px 4px 0 var(--green)}
.box.blue{background:#eef3ff;border-color:var(--blue);box-shadow:4px 4px 0 var(--blue)}
.box.gold{background:#fffbe6}
.chip{display:inline-block;background:#fff;border:2px solid var(--ink);padding:3px 7px;font-size:12px;position:relative}
.fact{border-color:var(--blue);color:var(--blue)}
.asm{border-color:var(--orange);color:var(--orange);border-style:dashed}
.badge{position:absolute;right:-8px;top:-13px;background:var(--gold);border:2px solid var(--ink);font-size:11px;padding:1px 5px;transform:rotate(4deg);white-space:nowrap;color:var(--ink)}
.down{display:flex;flex-direction:column;align-items:center;height:34px;justify-content:center}
.down i{display:block;width:4px;height:14px;background:var(--blue)}
.down b{display:block;width:0;height:0;border-left:7px solid transparent;border-right:7px solid transparent;border-top:9px solid var(--blue)}
.down.g i{background:var(--green)}.down.g b{border-top-color:var(--green)}
.down.r i{background:var(--red)}.down.r b{border-top-color:var(--red)}
.glow{animation:glow 1.2s steps(2) infinite}
@keyframes glow{0%{box-shadow:4px 4px 0 var(--ink),0 0 0 4px var(--gold)}50%{box-shadow:4px 4px 0 var(--ink),0 0 0 8px var(--gold)}}
.dim{opacity:.35}
.strike{text-decoration:line-through;text-decoration-thickness:3px;text-decoration-color:var(--red)}
.ok::after{content:"✔";position:absolute;right:-9px;top:-11px;background:var(--green);color:#fff;border:2px solid var(--ink);font-size:11px;padding:0 4px}
.no::after{content:"✖";position:absolute;right:-9px;top:-11px;background:var(--red);color:#fff;border:2px solid var(--ink);font-size:11px;padding:0 4px}
.mv{transition:left .6s steps(6),top .6s steps(6),width .6s steps(6),height .6s steps(6),transform .6s steps(6)}
.hidden{visibility:hidden}
.gone{display:none}
.enter{animation:drop .45s steps(5)}
@keyframes drop{from{transform:translateY(-30px);opacity:0}to{transform:none;opacity:1}}
svg .enter{animation:fade .4s steps(4)}
@keyframes fade{from{opacity:0}to{opacity:1}}
path.draw.enter,polyline.draw.enter{animation:dash 1.1s steps(12) forwards}
@keyframes dash{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
path.draw,polyline.draw{stroke-dasharray:1;stroke-dashoffset:0}
.rule{margin-top:14px;width:94%;background:var(--ink);color:#fff;font-size:13px;padding:8px 10px;text-align:center}
.rule b{color:var(--gold)}
.note{font-size:11px;color:var(--grey);text-align:center;margin-top:6px}
.talk{display:flex;gap:10px;align-items:flex-start;margin-top:14px;background:#fff;border:3px solid var(--ink);box-shadow:5px 5px 0 var(--ink);padding:10px;min-height:104px}
.face{width:78px;height:78px;flex:0 0 78px;border:3px solid var(--ink);background:#e9ecf3;object-fit:cover}
.who{font-size:12px;color:var(--blue);margin-bottom:2px}.who.sia{color:#555b6b}.who.moa{color:#9a6a1f}
.line{font-size:14px;min-height:42px}
.ctrl{display:flex;gap:8px;justify-content:center;align-items:center;margin-top:14px;flex-wrap:wrap}
button{font-family:inherit;font-size:13px;background:#fff;color:var(--ink);border:3px solid var(--ink);box-shadow:3px 3px 0 var(--ink);padding:8px 10px;min-height:44px;cursor:pointer}
button:active{transform:translate(2px,2px);box-shadow:1px 1px 0 var(--ink)}
button:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
button.primary{background:var(--blue);color:#fff}
button:disabled{opacity:.4}
.dots{display:flex;gap:5px;justify-content:center;margin-top:10px}
.dot{width:10px;height:10px;border:2px solid var(--ink);background:#fff}.dot.on{background:var(--blue)}
.nav{display:flex;justify-content:space-between;margin-top:14px;font-size:12px}
.nav a{color:var(--blue)}
.foot{font-size:11px;color:var(--grey);text-align:center;margin-top:12px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""

JS = r"""
{
const WHO = __WHO__;
const reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = id => document.getElementById(id);
let cur = 0, timer = null, typing = null;
const ALL = new Set(), CLS = new Set(), STY = new Set();
STEPS.forEach(s => { (s.show||[]).forEach(x=>ALL.add(x)); (s.cls||[]).concat(s.rm||[]).forEach(([id,c])=>CLS.add(id+'|'+c)); (s.style||[]).forEach(([id])=>STY.add(id)); });
const BASE = {}; STY.forEach(id => BASE[id] = $(id).getAttribute('style') || '');
const dots = $('dots');
STEPS.forEach((_,i)=>{const d=document.createElement('div');d.className='dot';dots.appendChild(d);});
function typeLine(t){clearInterval(typing);const el=$('line');if(reduce){el.textContent=t;return;}let n=0;el.textContent='';typing=setInterval(()=>{n++;el.textContent=t.slice(0,n);if(n>=t.length)clearInterval(typing);},26);}
function render(i, anim){
  const vis=new Set(), cls=new Set(), sty={}; let counter=null;
  for(let k=0;k<=i;k++){const s=STEPS[k];
    (s.show||[]).forEach(x=>vis.add(x)); (s.hide||[]).forEach(x=>vis.delete(x));
    (s.cls||[]).forEach(([id,c])=>cls.add(id+'|'+c)); (s.rm||[]).forEach(([id,c])=>cls.delete(id+'|'+c));
    (s.style||[]).forEach(([id,v])=>sty[id]=v); if(s.counter!==undefined)counter=s.counter;}
  ALL.forEach(id=>{const el=$(id),on=vis.has(id),was=!el.classList.contains('hidden');
    el.classList.toggle('hidden',!on);
    if(on&&!was&&anim&&!reduce){el.classList.remove('enter');void el.getBoundingClientRect();el.classList.add('enter');}});
  CLS.forEach(k=>{const [id,c]=k.split('|');$(id).classList.toggle(c,cls.has(k));});
  STY.forEach(id=>$(id).setAttribute('style',BASE[id]+';'+(sty[id]||'')));
  const ct=$('counter'); if(ct){ct.textContent=counter||'';ct.style.display=counter?'':'none';}
  const s=STEPS[i]; $('face').src=IMG[s.face]; $('face').alt=WHO[s.who];
  const w=$('who'); w.textContent=WHO[s.who]; w.className='who '+s.who; typeLine(s.text);
  [...dots.children].forEach((d,k)=>d.classList.toggle('on',k<=i));
  $('prev').disabled=i===0; $('next').disabled=i===STEPS.length-1;
}
function go(i){cur=Math.max(0,Math.min(STEPS.length-1,i));render(cur,true);}
function stop(){clearInterval(timer);timer=null;$('play').textContent='▶ 재생';}
function play(){if(cur>=STEPS.length-1)go(0);$('play').textContent='⏸ 멈춤';timer=setInterval(()=>{if(cur>=STEPS.length-1){stop();return;}go(cur+1);},__SPEED__);}
$('play').onclick=()=>timer?stop():play();
$('next').onclick=()=>{stop();go(cur+1);};
$('prev').onclick=()=>{stop();go(cur-1);};
$('reset').onclick=()=>{stop();go(0);};
document.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){stop();go(cur+1);}else if(e.key==='ArrowLeft'){stop();go(cur-1);}else if(e.key===' '){e.preventDefault();timer?stop():play();}});
window.go=go;
document.querySelectorAll('[data-face]').forEach(el=>{el.src=IMG[el.dataset.face];});
render(0,false);
}
"""

PAGE = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@title@@ — 제1원리 사고로 문제 풀기</title>
<meta name="claude:search" content="@@search@@">
<meta name="color-scheme" content="light">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/galmuri@latest/dist/galmuri.css">
<style>@@css@@
@@extra@@</style>
</head>
<body>
<div class="wrap">
  <div class="kicker"><a href="./index.html">제1원리 사고로 문제 풀기</a> · @@part@@</div>
  <h1>@@title@@</h1>
  <p class="sub">@@sub@@</p>
  <div class="stage" style="min-height:@@h@@px" aria-live="polite">
    <div class="counter" id="counter"></div>
@@stage@@
  </div>
  <div class="talk"><img class="face" id="face" alt=""><div><div class="who" id="who"></div><div class="line" id="line"></div></div></div>
  <div class="ctrl">
    <button id="prev" aria-label="이전 단계">◀ 이전</button>
    <button id="play" class="primary" aria-label="자동 재생">▶ 재생</button>
    <button id="next" aria-label="다음 단계">다음 ▶</button>
    <button id="reset" aria-label="처음부터">↺ 처음</button>
  </div>
  <div class="dots" id="dots"></div>
  <div class="nav">@@prev@@<a href="./index.html">목록</a>@@next@@</div>
  <div class="foot">안내 하루 · 인턴 시아 · 인턴 모아 &nbsp;|&nbsp; 글 · 안상선 ((주)M-Robo 대표)</div>
</div>
<script>
const IMG = @@imgs@@;
const STEPS = @@steps@@;
@@js@@
</script>
</body>
</html>
"""

order = [e['file'] for e in EPISODES]
titles = {e['file']: e['title'] for e in EPISODES}
for idx, e in enumerate(EPISODES):
    used = sorted({s['face'] for s in e['steps']} | set(e.get('extra_faces', [])))
    imgs = {k: FACES[k] for k in used}
    prev = f'<a href="./{order[idx-1]}">◀ {titles[order[idx-1]]}</a>' if idx > 0 else '<span></span>'
    nxt = f'<a href="./{order[idx+1]}">{titles[order[idx+1]]} ▶</a>' if idx < len(order)-1 else '<span></span>'
    vals = dict(title=e['title'], search=e['search'], css=CSS, extra=e.get('css', ''), part=e['part'], sub=e['sub'],
                       h=str(e.get('h', 520)), stage=e['stage'], imgs=json.dumps(imgs), steps=json.dumps(e['steps'], ensure_ascii=False),
                       js=JS.replace('__WHO__', json.dumps(WHO, ensure_ascii=False)).replace('__SPEED__', str(e.get('speed', 3600))),
                       prev=prev, next=nxt)
    html = PAGE
    for k in ['title','search','part','sub','h','prev','next','extra','css','stage','imgs','steps','js']:
        html = html.replace('@@'+k+'@@', vals[k])
    for bad in ['\uc0ac\ub2e4\ub9ac', '\uad00\ud1b5', '\uce78']:
        assert bad not in html, (e['file'], bad)
    open(os.path.join(OUT, e['file']), 'w', encoding='utf-8').write(html)
    print('wrote', e['file'], len(html))
