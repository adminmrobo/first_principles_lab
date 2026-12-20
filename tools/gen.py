import json, re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from episodes import EPISODES

HERE = os.path.dirname(os.path.abspath(__file__))
FACES = json.load(open(os.path.join(HERE, 'faces.json')))
SPR = json.load(open(os.path.join(HERE, 'sprites.json')))
OUT = os.path.join(os.path.dirname(__file__), '..', 'anim')
WHO = {'haru': '하루 · 실험조수', 'sia': '시아 · 인턴', 'moa': '모아 · 인턴'}

CSS = r"""
:root{--part:#2b59c3;--partbg:#eef3ff;--partsoft:#dce6ff;--ink:#1f2330;--paper:#fff;--soft:#f3f5fa;--blue:#2b59c3;--gold:#ffcf3a;--green:#2e9d5b;--red:#d64545;--orange:#e07b16;--grey:#9aa1b2}
*{box-sizing:border-box;min-width:0}
html,body{margin:0;background:var(--paper);color:var(--ink)}
body{font-family:"Galmuri11","Galmuri9",system-ui,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;line-height:1.5;overflow-x:clip}
.wrap{max-width:560px;margin:0 auto;padding:16px 14px 28px}
.kicker{font-size:12px;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.kicker a{color:var(--ink)}
.ptag{background:var(--part);color:#fff;padding:2px 8px;border:2px solid var(--ink)}
h1{font-size:21px;margin:6px 0 2px;line-height:1.2}
.sub{font-size:13px;color:#5a6172;margin:0 0 12px}
.stage{position:relative;background:var(--partbg);border:3px solid var(--ink);box-shadow:5px 5px 0 var(--ink);padding:40px 10px 0;overflow:hidden;
 background-image:linear-gradient(var(--partsoft) 1px,transparent 1px),linear-gradient(90deg,var(--partsoft) 1px,transparent 1px);background-size:16px 16px}
.stage.shake{animation:shake .4s steps(8)}
@keyframes shake{0%,100%{transform:none}20%{transform:translate(-5px,2px)}40%{transform:translate(5px,-2px)}60%{transform:translate(-4px,-1px)}80%{transform:translate(3px,2px)}}
.counter.bump{animation:bump .35s steps(3)}
@keyframes bump{50%{transform:scale(1.35);background:var(--gold)}}
.stage.focus .col>*:not(.keep){opacity:.28}
.zoom{transform:scale(1.08);z-index:3}
.spark{position:absolute;width:8px;height:8px;background:var(--gold);border:2px solid var(--ink);animation:spark 1s steps(4) infinite}
@keyframes spark{0%,100%{transform:scale(.4) rotate(45deg)}50%{transform:scale(1.2) rotate(45deg)}}
.slam.enter{animation:slam .35s steps(3)}
@keyframes slam{0%{transform:rotate(-10deg) scale(2.4);opacity:0}70%{transform:rotate(-10deg) scale(.9);opacity:1}100%{transform:rotate(-10deg) scale(1)}}
.chip.enter,.badge.enter,.why.enter{animation:pop .35s steps(3)}
@keyframes pop{0%{transform:scale(0)}70%{transform:scale(1.25)}100%{transform:scale(1)}}
.bubble{position:relative;margin:14px 4% 0;background:#fff;border:3px solid var(--ink);box-shadow:4px 4px 0 var(--ink);padding:8px 10px;font-size:14px;min-height:66px;z-index:4}
.bubble::after{content:"";position:absolute;bottom:-14px;left:var(--tx,50%);margin-left:-9px;border-left:9px solid transparent;border-right:9px solid transparent;border-top:12px solid var(--ink)}
.bubble.notail::after{display:none}
.bubble .sp{font-size:11px;color:var(--part);display:block}
.floor{position:relative;height:178px;margin:12px -10px 0;background:linear-gradient(transparent 128px,var(--partsoft) 128px,var(--partsoft) 134px,var(--partbg) 134px)}
.floor.none{height:16px;background:none}
.pp{position:absolute;bottom:42px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center}
.pp img{display:block;image-rendering:pixelated}
.pp .nm{font-size:11px;background:#fff;border:2px solid var(--ink);padding:0 5px;margin-top:2px}
.pp.talk .nm{background:var(--part);color:#fff}
.pp.talk img{animation:hop .5s steps(2)}
@keyframes hop{50%{transform:translateY(-8px)}}
.pp.quiet img{filter:saturate(.55)}
.conf{position:absolute;top:-12px;width:8px;height:8px;border:1px solid var(--ink);animation:fall 1.8s steps(14) forwards;z-index:7}
@keyframes fall{to{transform:translateY(900px) rotate(360deg)}}
.counter{position:absolute;top:8px;right:10px;font-size:13px;background:#fff;border:2px solid var(--ink);padding:2px 6px;z-index:5}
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
.down i{display:block;width:4px;height:14px;background:var(--part)}
.down b{display:block;width:0;height:0;border-left:7px solid transparent;border-right:7px solid transparent;border-top:9px solid var(--part)}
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
.enter{animation:drop .5s steps(5)}
@keyframes drop{0%{transform:translateY(-28px);opacity:0}70%{transform:translateY(4px);opacity:1}100%{transform:none}}
svg .enter{animation:fade .4s steps(4)}
@keyframes fade{from{opacity:0}to{opacity:1}}
path.draw.enter,polyline.draw.enter{animation:dash 1.1s steps(12) forwards}
@keyframes dash{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
path.draw,polyline.draw{stroke-dasharray:1;stroke-dashoffset:0}
.rule{margin-top:14px;width:94%;background:var(--ink);color:#fff;font-size:13px;padding:8px 10px;text-align:center}
.rule b{color:var(--gold)}
.note{font-size:11px;color:var(--grey);text-align:center;margin-top:6px}
.ctrl{display:flex;gap:8px;justify-content:center;align-items:center;margin-top:14px;flex-wrap:wrap}
button{font-family:inherit;font-size:13px;background:#fff;color:var(--ink);border:3px solid var(--ink);box-shadow:3px 3px 0 var(--ink);padding:8px 10px;min-height:44px;cursor:pointer}
button:active{transform:translate(2px,2px);box-shadow:1px 1px 0 var(--ink)}
button:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
button.primary{background:var(--part);color:#fff}
button:disabled{opacity:.4}
.dots{display:flex;gap:5px;justify-content:center;margin-top:10px}
.dot{width:10px;height:10px;border:2px solid var(--ink);background:#fff}.dot.on{background:var(--part)}
.nav{display:flex;justify-content:space-between;margin-top:14px;font-size:12px}
.nav a{color:var(--part)}
.foot{font-size:11px;color:var(--grey);text-align:center;margin-top:12px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""


# 부별 색
PARTS = {
    '1부': ('#e07b16', '#fff4e8', '#fde3c8'),
    '2부': ('#2b59c3', '#eef3ff', '#dce6ff'),
    '3부': ('#2e9d5b', '#eaf7ef', '#cfeedd'),
    '4부': ('#7b4bc4', '#f6eefc', '#e6d6f7'),
}
def part_colors(part):
    for k, v in PARTS.items():
        if part.startswith(k):
            return v
    return ('#1f2330', '#f3f5fa', '#e3e7f0')

# 표정 → 무대 위 자세
FACE2POSE = {
    'haru_guide': 'haru_idle', 'haru_explain': 'haru_idle', 'haru_think': 'haru_idle', 'haru_ok': 'haru_idle',
    'haru_cheer': 'haru_win', 'haru_proud': 'haru_win',
    'sia_explain': 'sia_idle', 'sia_think': 'sia_doubt', 'sia_sheep': 'sia_sad', 'sia_joy': 'sia_cheer', 'sia_surprise': 'sia_doubt',
    'moa_think': 'moa_idle', 'moa_explain': 'moa_point', 'moa_proud': 'moa_cheer', 'moa_joy': 'moa_cheer', 'moa_ok': 'moa_point',
}
CAST = ['sia', 'haru', 'moa']
POS = {'sia': 15, 'haru': 50, 'moa': 85}

def stage_poses(steps):
    """단계마다 세 사람의 자세를 정한다. 말하는 사람은 표정에 맞는 자세, 나머지는 서 있기. 마지막 단계는 함께 축하."""
    out = []
    n = len(steps)
    for i, st in enumerate(steps):
        p = {c: c + '_idle' for c in CAST}
        if i == 0 and st['who'] == 'haru':
            p['haru'] = 'haru_walk'
        p[st['who']] = FACE2POSE.get(st['face'], st['who'] + '_idle')
        if i == n - 1:
            p.update({'haru': 'haru_win', 'sia': 'sia_clap', 'moa': 'moa_clap'})
        p.update(st.get('pose', {}))
        out.append(p)
    return out

JS = r"""
{
const WHO = __WHO__, POS = __POS__, CAST = __CAST__;
const reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = id => document.getElementById(id);
const stage = $('stage');
let cur = 0, timer = null, typing = null, tick = 0, pose = {};
const ALL = new Set(), CLS = new Set(), STY = new Set();
STEPS.forEach(s => { (s.show||[]).forEach(x=>ALL.add(x)); (s.cls||[]).concat(s.rm||[]).forEach(([id,c])=>CLS.add(id+'|'+c)); (s.style||[]).forEach(([id])=>STY.add(id)); });
const BASE = {}; STY.forEach(id => BASE[id] = $(id).getAttribute('style') || '');
const dots = $('dots');
STEPS.forEach(()=>{const d=document.createElement('div');d.className='dot';dots.appendChild(d);});
document.querySelectorAll('[data-face]').forEach(el=>{el.src=IMG[el.dataset.face];});
function drawSprites(){for(const w of CAST){const fr=SPR[pose[w]];if(!fr)continue;const img=$('i_'+w),src=fr[reduce?0:tick%fr.length];if(img.getAttribute('src')!==src)img.src=src;}}
if(CAST.length) setInterval(()=>{tick++;drawSprites();},190);
function typeLine(t){clearInterval(typing);const el=$('line');if(reduce){el.textContent=t;return;}let n=0;el.textContent='';typing=setInterval(()=>{n++;el.textContent=t.slice(0,n);if(n>=t.length)clearInterval(typing);},24);}
function confetti(){if(reduce)return;const cols=['#ffcf3a','#2b59c3','#2e9d5b','#d64545','#e07b16','#7b4bc4'];
  for(let k=0;k<26;k++){const c=document.createElement('div');c.className='conf';c.style.left=(Math.random()*96+2)+'%';c.style.background=cols[k%cols.length];c.style.animationDelay=(Math.random()*.6)+'s';stage.appendChild(c);setTimeout(()=>c.remove(),2600);}}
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
  const s=STEPS[i], fx=s.fx||[];
  stage.classList.toggle('focus',fx.includes('focus'));
  if(anim&&fx.includes('shake')&&!reduce){stage.classList.remove('shake');void stage.offsetWidth;stage.classList.add('shake');}
  if(anim&&(fx.includes('confetti')||i===STEPS.length-1))confetti();
  const ct=$('counter'); const nv=counter||'';
  if(ct.textContent!==nv){ct.textContent=nv; if(anim&&!reduce&&nv){ct.classList.remove('bump');void ct.offsetWidth;ct.classList.add('bump');}}
  ct.style.display=nv?'':'none';
  pose=POSES[i]; drawSprites();
  for(const w of CAST){$('p_'+w).classList.toggle('talk',w===s.who);$('p_'+w).classList.toggle('quiet',w!==s.who);}
  $('bubble').style.setProperty('--tx',(POS[s.who]||50)+'%');
  $('sp').textContent=WHO[s.who]; typeLine(s.text);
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
render(0,false);
}
"""

PAGE = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@title@@ — AI와 함께 키우는 사고력</title>
<meta name="claude:search" content="@@search@@">
<meta name="color-scheme" content="light">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/galmuri@latest/dist/galmuri.css">
<style>@@css@@
:root{--part:@@c1@@;--partbg:@@c2@@;--partsoft:@@c3@@}
@@extra@@</style>
</head>
<body>
<div class="wrap">
  <div class="kicker"><span class="ptag">@@part@@</span><a href="./index.html">AI와 함께 키우는 사고력</a></div>
  <h1>@@title@@</h1>
  <p class="sub">@@sub@@</p>
  <div class="stage" id="stage" aria-live="polite">
    <div class="counter" id="counter"></div>
    <div style="min-height:@@h@@px">
@@stage@@
    </div>
    <div class="bubble@@notail@@" id="bubble"><span class="sp" id="sp"></span><span id="line"></span></div>
    <div class="floor@@nofloor@@">@@cast@@</div>
  </div>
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
const SPR = @@spr@@;
const STEPS = @@steps@@;
const POSES = @@poses@@;
@@js@@
</script>
</body>
</html>
"""

PXFIX = open(os.path.join(HERE, 'px_fix.html'), encoding='utf-8').read()  # 그림 픽셀 깨짐 보정 (ahnboat 공통)

def main():
  order = [e['file'] for e in EPISODES]
  titles = {e['file']: e['title'] for e in EPISODES}
  for idx, e in enumerate(EPISODES):
      cast = e.get('cast', CAST)
      poses = stage_poses(e['steps']) if cast else [{} for _ in e['steps']]
      used_spr = sorted({v for p in poses for c, v in p.items() if c in cast})
      imgs = {k: FACES[k] for k in e.get('extra_faces', [])}
      casthtml = ''.join(f'<div class="pp" id="p_{c}" style="left:{POS[c]}%"><img id="i_{c}" alt="{WHO[c].split(" ")[0]}"><span class="nm">{WHO[c].split(" ")[0]}</span></div>' for c in cast)
      c1, c2, c3 = part_colors(e['part'])
      prev = f'<a href="./{order[idx-1]}">◀ {titles[order[idx-1]]}</a>' if idx > 0 else '<span></span>'
      nxt = f'<a href="./{order[idx+1]}">{titles[order[idx+1]]} ▶</a>' if idx < len(order)-1 else '<span></span>'
      js = (JS.replace('__WHO__', json.dumps(WHO, ensure_ascii=False)).replace('__POS__', json.dumps(POS))
              .replace('__CAST__', json.dumps(cast)).replace('__SPEED__', str(e.get('speed', 4000))))
      vals = dict(title=e['title'], search=e['search'], part=e['part'], sub=e['sub'], h=str(e.get('h', 520) - 60),
                  prev=prev, next=nxt, c1=c1, c2=c2, c3=c3, notail='' if cast else ' notail', nofloor='' if cast else ' none',
                  cast=casthtml, extra=e.get('css', ''), css=CSS, stage=e['stage'], imgs=json.dumps(imgs),
                  spr=json.dumps({k: SPR[k] for k in used_spr}), steps=json.dumps(e['steps'], ensure_ascii=False),
                  poses=json.dumps(poses), js=js)
      html = PAGE
      for k in ['title', 'search', 'part', 'sub', 'h', 'prev', 'next', 'c1', 'c2', 'c3', 'notail', 'nofloor', 'cast', 'extra', 'css', 'stage', 'imgs', 'spr', 'steps', 'poses', 'js']:
          html = html.replace('@@' + k + '@@', vals[k])
      for bad in ['\uc0ac\ub2e4\ub9ac', '\uad00\ud1b5', '\uce78']:
          assert bad not in html, (e['file'], bad)
      html = html.replace('</head>', PXFIX + '</head>', 1)
      open(os.path.join(OUT, e['file']), 'w', encoding='utf-8').write(html)
      print('wrote', e['file'], len(html) // 1024, 'KB')


if __name__ == '__main__':
    main()
