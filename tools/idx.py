# 애니메이션 목록 페이지(anim/index.html)를 만든다. 꼭지마다 연구소 식구가 관련 동작을 하는 작은 썸네일을 붙인다.
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from episodes import EPISODES
from gen import part_colors, PXFIX
faces = json.load(open(os.path.join(HERE, 'faces.json')))
thumbs = json.load(open(os.path.join(HERE, 'thumbs.json')))
TH = {k: v['frames'] for k, v in thumbs.items()}
def build(prefix='', docs=''):
  rows = ''
  for e in EPISODES:
      c1, c2, c3 = part_colors(e['part'])
      t = thumbs.get(e['file'])
      nm = t['name'] if t else ''
      rows += (f'<li style="--c1:{c1};--c2:{c2}"><a href="./{prefix}{e["file"]}">'
               f'<span class="th"><img data-th="{e["file"]}" alt="{nm}"><span class="tn">{nm}</span></span>'
               f'<span class="tx"><span class="pt">{e["part"]}</span><span class="t">{e["title"]}</span><span class="s">{e["sub"]}</span></span></a></li>')
  return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI와 함께 키우는 사고력 — 애니메이션 모음</title>
<meta name="claude:search" content="AI와 함께 키우는 사고력(제1원리 사고로 문제 풀기) 강의의 꼭지별 픽셀풍 애니메이션 17편을 모은 목록 페이지. 꼭지마다 연구소 캐릭터가 관련 동작을 하는 움직이는 썸네일이 붙어 있다. Five Whys, 이슈 트리, 페르미 추정, 사전 부검, AI 에이전트 활용.">
<meta name="color-scheme" content="light">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/galmuri@latest/dist/galmuri.css">
<style>
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:#fff;color:#1f2330;font-family:"Galmuri11",system-ui,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;line-height:1.5}}
.wrap{{max-width:640px;margin:0 auto;padding:20px 14px 32px}}
header{{display:flex;gap:14px;align-items:center;border:3px solid #1f2330;box-shadow:5px 5px 0 #1f2330;padding:14px;background:#f3f5fa}}
header img{{width:96px;height:96px;border:3px solid #1f2330;flex:none}}
h1{{font-size:24px;line-height:1.15;margin:0 0 6px}}
header p{{margin:0;font-size:13px;color:#5a6172}}
ul{{list-style:none;padding:0;margin:20px 0 0;display:flex;flex-direction:column;gap:10px}}
li a{{display:flex;gap:12px;align-items:center;text-decoration:none;color:inherit;border:3px solid #1f2330;box-shadow:4px 4px 0 var(--c1);padding:8px 10px;background:#fff}}
li a:hover,li a:focus-visible{{background:var(--c2);outline:none}}
.th{{flex:none;width:76px;height:104px;background:var(--c2);border:2px solid #1f2330;position:relative;display:flex;align-items:flex-end;justify-content:center;overflow:hidden;
 background-image:linear-gradient(transparent 78px,rgba(0,0,0,.08) 78px)}}
.th img{{max-width:100%;max-height:92px;image-rendering:auto;margin-bottom:8px}}
.tn{{position:absolute;left:0;top:0;font-size:10px;background:#1f2330;color:#fff;padding:0 4px}}
.tx{{display:flex;flex-direction:column}}
.pt{{font-size:11px;color:var(--c1)}}
.t{{font-size:15px}}.s{{font-size:12px;color:#5a6172;margin-top:2px}}
.docs{{display:flex;gap:10px;margin-top:14px;flex-wrap:wrap}}
.docs a{{flex:1;text-align:center;border:3px solid #1f2330;box-shadow:3px 3px 0 #1f2330;padding:10px;color:#1f2330;text-decoration:none;background:#fffbe6;min-height:44px}}
.foot{{font-size:11px;color:#9aa1b2;text-align:center;margin-top:18px}}
</style></head><body><div class="wrap">
<header><img src="{faces['haru_guide']}" alt="하루"><div><h1>AI와 함께 키우는 사고력</h1><p>따라 하기에서 다시 짓기로 · 제1원리 사고 · 꼭지별 애니메이션 17편. 각 장면은 재생하거나 한 단계씩 넘겨 볼 수 있다.</p></div></header>
{docs}<ul>{rows}</ul>
<div class="foot">하루 · 시아 · 모아 · 박사 · 초파리 · 주판봇 · X1 · X2 · X3 &nbsp;|&nbsp; 글 · 안상선 ((주)M-Robo 대표)</div>
</div>
<script>
{{
const TH = {json.dumps(TH)};
const reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
const imgs = [...document.querySelectorAll('img[data-th]')];
let t = 0;
function draw(){{ imgs.forEach((im,k)=>{{ const fr = TH[im.dataset.th]; if(!fr) return; im.src = fr[reduce ? 0 : (t + k) % fr.length]; }}); }}
draw(); if(!reduce) setInterval(()=>{{ t++; draw(); }}, 200);
}}
</script>
</body></html>'''
REPO = 'https://github.com/adminmrobo/first_principles_lab/blob/main/'
DOCS = ('<nav class="docs"><a href="' + REPO + '%EB%B3%B8%EB%AC%B8_%EC%B4%88%EA%B3%A0.md">본문 초고 읽기</a>'
        '<a href="' + REPO + '%EC%A0%9C1%EC%9B%90%EB%A6%AC_%EC%82%AC%EA%B3%A0_%EA%B8%B0%ED%9A%8D%EC%95%88.md">기획안 읽기</a></nav>')
for path, html in [(os.path.join(HERE, '..', 'anim', 'index.html'), build()), (os.path.join(HERE, '..', 'index.html'), build('anim/', DOCS))]:
    for b in ['\uc0ac\ub2e4\ub9ac', '\uad00\ud1b5', '\uce78']:
        assert b not in html
    html = html.replace('</head>', PXFIX + '</head>', 1)
    open(path, 'w', encoding='utf-8').write(html)
    print(path, len(html)//1024, 'KB')
