import sys; sys.path.insert(0,'.')
from episodes import EPISODES
import json, os
faces=json.load(open(os.path.join(os.path.dirname(__file__),'faces.json')))
extra={'04_five_whys.html':'<li><a href="./04_five_whys_v2.html" style="border-color:#e07b16;box-shadow:4px 4px 0 #e07b16"><span class="t">꼭지 4 · 새 시안 (v2) — 무대 위 인물·부별 색·효과</span><span class="s">지금 버전과 비교해 보는 시안. 마음에 들면 17편 모두 이 방식으로 바꾼다.</span></a></li>'}
rows=''.join(f'<li><a href="./{e["file"]}"><span class="t">{e["title"]}</span><span class="s">{e["sub"]}</span></a></li>'+extra.get(e["file"],'') for e in EPISODES)
html=f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI와 함께 키우는 사고력 — 애니메이션 모음</title>
<meta name="claude:search" content="AI와 함께 키우는 사고력(제1원리 사고로 문제 풀기) 강의의 꼭지별 픽셀풍 애니메이션 17편을 모은 목록 페이지. 전체 지도와 16개 꼭지로 이동할 수 있다. Five Whys, 이슈 트리, 페르미 추정, 사전 부검, AI 에이전트 활용.">
<meta name="color-scheme" content="light">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/galmuri@latest/dist/galmuri.css">
<style>
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:#fff;color:#1f2330;font-family:"Galmuri11",system-ui,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;line-height:1.5}}
.wrap{{max-width:620px;margin:0 auto;padding:20px 14px 32px}}
header{{display:flex;gap:14px;align-items:center;border:3px solid #1f2330;box-shadow:5px 5px 0 #1f2330;padding:14px;background:#f3f5fa}}
header img{{width:96px;height:96px;border:3px solid #1f2330;flex:none}}
h1{{font-size:24px;line-height:1.15;margin:0 0 6px}}
header p{{margin:0;font-size:13px;color:#5a6172}}
ul{{list-style:none;padding:0;margin:20px 0 0;display:flex;flex-direction:column;gap:10px}}
li a{{display:block;text-decoration:none;color:inherit;border:3px solid #1f2330;box-shadow:4px 4px 0 #1f2330;padding:10px 12px;background:#fff}}
li a:hover,li a:focus-visible{{background:#fffbe6;outline:none}}
li:first-child a{{background:#eef3ff;border-color:#2b59c3;box-shadow:4px 4px 0 #2b59c3}}
.t{{display:block;font-size:15px}}.s{{display:block;font-size:12px;color:#5a6172;margin-top:2px}}
.foot{{font-size:11px;color:#9aa1b2;text-align:center;margin-top:18px}}
</style></head><body><div class="wrap">
<header><img src="{faces['haru_guide']}" alt="하루"><div><h1>AI와 함께 키우는 사고력</h1><p>따라 하기에서 다시 짓기로 · 제1원리 사고 · 꼭지별 애니메이션 17편. 각 장면은 재생하거나 한 단계씩 넘겨 볼 수 있다.</p></div></header>
<ul>{rows}</ul>
<div class="foot">안내 하루 · 인턴 시아 · 인턴 모아 &nbsp;|&nbsp; 글 · 안상선 ((주)M-Robo 대표)</div>
</div></body></html>'''
for b in ['\uc0ac\ub2e4\ub9ac', '\uad00\ud1b5', '\uce78']: assert b not in html
open(os.path.join(os.path.dirname(__file__),'..','anim','index.html'),'w',encoding='utf-8').write(html)
