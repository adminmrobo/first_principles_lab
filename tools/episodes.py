# 제1원리 사고로 문제 풀기 — 꼭지별 애니메이션 장면 정의
# 각 단계: who(말하는 사람), face(표정), text(대사), show(나타날 요소), cls/rm(클래스 붙이기/떼기), style(위치 등), counter

def D(id, kind=''):
    return f'<div class="down hidden {kind}" id="{id}"><i></i><b></b></div>'

P1, P2, P3, P4 = '1부 왜 따라 하기만으로는 부족한가', '2부 생각 도구 상자', '3부 다시 짓고 시험하기', '4부 쓰는 법과 한계'

EPISODES = []

# ------------------------------------------------------------ 00 전체 지도
ST = [  # 번호, 짧은 이름, 파일, x%, y%
    (1, '따라 하기', '01_copy_vs_reason.html', 18, 9), (2, '제1원리', '02_first_principle.html', 50, 9), (3, '사실·가정', '03_fact_vs_assumption.html', 82, 9),
    (4, '왜 × 5', '04_five_whys.html', 82, 31), (5, '질문 6개', '05_socratic.html', 60, 31), (6, '이슈 트리', '06_issue_tree.html', 38, 31), (7, '페르미', '07_fermi.html', 16, 31),
    (8, '진짜 목표', '08_real_goal.html', 16, 48), (9, '물려받은 제약', '09_inherited_limits.html', 38, 48), (10, '최소판', '10_minimum.html', 60, 48), (11, '사전 부검', '11_premortem.html', 82, 48),
    (12, '다시 짓기', '12_rebuild.html', 82, 68), (13, '쉽게 설명', '13_explain_simply.html', 50, 68), (14, '작게 시험', '14_small_test.html', 18, 68),
    (15, 'AI와 함께', '15_ai_agent.html', 35, 88), (16, '언제 쓰나', '16_when_to_use.html', 65, 88),
]
pt = {n: (x, y) for n, _, _, x, y in ST}
def seg(ns):
    return ' '.join(f'{pt[n][0]},{pt[n][1]}' for n in ns)
stations = '\n'.join(
    f'<a class="st" id="st{n}" href="./{f}" style="left:{x}%;top:{y}%"><span class="sn">{n}</span><span class="nm">{nm}</span></a>'
    for n, nm, f, x, y in ST)
EPISODES.append(dict(
    file='00_map.html', title='전체 지도 — 16개 정거장', part='한눈에 보기', h=640, cast=[],
    sub='하루와 함께 1부에서 4부까지 걸어가 보자. 정거장을 누르면 그 꼭지로 간다.',
    search='제1원리 사고 16개 꼭지를 지도 위 정거장으로 보여 주는 픽셀풍 안내 애니메이션. 안내 캐릭터가 출발 마을, 도구 상자, 공방, 전망대 구역을 차례로 걸어가며 정거장마다 확인 표시를 붙인다. 목차, 로드맵, 학습 지도.',
    extra_faces=['haru_cheer'],
    css='''
#map{position:relative;height:520px;margin-top:-10px}
.zone{position:absolute;left:0;right:0;font-size:11px;padding:3px 6px;color:#5a6172}
#z1{top:0;height:20%;background:#fff4e8}#z2{top:20%;height:39%;background:#eef3ff}#z3{top:59%;height:19%;background:#eaf7ef}#z4{top:78%;height:22%;background:#f6eefc}
#map svg{position:absolute;inset:0;width:100%;height:100%}
#map polyline{fill:none;vector-effect:non-scaling-stroke}
.base{stroke:#b9c0d0;stroke-width:4;stroke-dasharray:6 6}
.lit{stroke:var(--blue);stroke-width:5}
.st{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;text-decoration:none;color:var(--ink);z-index:2}
.st .sn{position:relative;width:30px;height:30px;display:flex;align-items:center;justify-content:center;background:#fff;border:3px solid var(--ink);box-shadow:3px 3px 0 var(--ink);font-size:13px}
.st .nm{font-size:10px;margin-top:3px;background:rgba(255,255,255,.85);padding:0 3px;white-space:nowrap}
.st.done .sn{background:var(--blue);color:#fff}
 .st.done .sn::after{content:"✔";position:absolute;right:-12px;top:-12px;font-size:10px;background:var(--green);color:#fff;border:2px solid var(--ink);padding:0 2px}
#tok{position:absolute;width:46px;height:46px;border:3px solid var(--ink);background:#fff;transform:translate(-50%,-115%);z-index:4}
#ws{margin:12px auto 0;width:88%}
''',
    stage=f'''
<div id="map">
  <div class="zone" id="z1">1부 출발 마을</div><div class="zone" id="z2">2부 도구 상자</div><div class="zone" id="z3">3부 공방</div><div class="zone" id="z4">4부 전망대</div>
  <svg viewBox="0 0 100 100" preserveAspectRatio="none">
    <polyline class="base" points="{seg(range(1, 17))}"/>
    <polyline class="lit hidden" id="s1" points="{seg([1, 2, 3])}"/>
    <polyline class="lit hidden" id="s2" points="{seg(range(3, 12))}"/>
    <polyline class="lit hidden" id="s3" points="{seg(range(11, 15))}"/>
    <polyline class="lit hidden" id="s4" points="{seg([14, 15, 16])}"/>
  </svg>
  {stations}
  <img id="tok" class="mv" data-face="haru_cheer" alt="하루" style="left:8%;top:9%">
</div>
<div class="box gold hidden" id="ws"><span class="tag">여기서 시작</span>한 장 분해 워크시트 — 부록 A</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', counter='0 / 16', text='제1원리 사고로 문제 풀기 지도예요. 16개 정거장을 함께 걸어 볼게요.'),
        dict(who='haru', face='haru_explain', counter='3 / 16', show=['s1'], cls=[[f'st{n}', 'done'] for n in (1, 2, 3)], style=[['tok', 'left:82%;top:9%']],
             text='1부 출발 마을. 따라 하기와 다시 짓기, 제1원리, 사실과 가정을 나눠요.'),
        dict(who='haru', face='haru_explain', counter='11 / 16', show=['s2'], cls=[[f'st{n}', 'done'] for n in range(4, 12)], style=[['tok', 'left:82%;top:48%']],
             text='2부 도구 상자. 왜 묻기, 질문하기, 쪼개기, 어림하기, 목표·제약·최소판, 실패 미리 보기까지 여덟 가지 도구예요.'),
        dict(who='haru', face='haru_explain', counter='14 / 16', show=['s3'], cls=[[f'st{n}', 'done'] for n in (12, 13, 14)], style=[['tok', 'left:18%;top:68%']],
             text='3부 공방. 확인된 사실만으로 다시 짓고, 쉽게 설명하고, 작게 시험해요.'),
        dict(who='haru', face='haru_proud', counter='16 / 16', show=['s4'], cls=[[f'st{n}', 'done'] for n in (15, 16)], style=[['tok', 'left:65%;top:88%']],
             text='4부 전망대. AI 에이전트와 함께 쓰는 법, 그리고 언제 쓰고 언제 아낄지 정리해요.'),
        dict(who='haru', face='haru_cheer', show=['ws'], cls=[['ws', 'glow']], style=[['tok', 'left:84%;top:99%']],
             text='어디서 시작할지 모르겠다면 한 장 분해 워크시트부터! 정거장을 누르면 그 꼭지로 가요.'),
    ]))

# ------------------------------------------------------------ 01 따라 하기와 다시 짓기
EPISODES.append(dict(
    file='01_copy_vs_reason.html', title='꼭지 1. 따라 하기와 다시 짓기', part=P1, h=520,
    sub='남들이 한 대로 곧장 갈 수도 있고, 확인된 사실까지 내려갔다가 다시 올라올 수도 있다.',
    search='따라 하기(유추)와 제1원리로 다시 짓기의 차이를 두 갈래 선으로 보여 주는 픽셀풍 애니메이션. 문제에서 답으로 곧장 가는 선과 사실 바닥까지 내려갔다 올라오는 곡선을 비교한다. 유추 대 제1원리, 진로 선택 예시.',
    css='''
#sc{position:relative;height:330px}
#sc svg{position:absolute;inset:0;width:100%;height:100%}
#sc .abs{position:absolute;transform:translate(-50%,-50%);white-space:nowrap}
.node{width:16px;height:16px;background:#fff;border:3px solid var(--ink)}
#bar{position:absolute;left:6%;right:6%;top:258px;height:34px;background:#eef3ff;border:3px solid var(--blue);box-shadow:4px 4px 0 var(--blue);text-align:center;font-size:12px;line-height:28px;color:var(--blue)}
''',
    stage='''
<div id="sc">
  <svg viewBox="0 0 320 330" preserveAspectRatio="none">
    <path id="pc" class="draw hidden" pathLength="1" d="M40,60 L280,60" stroke="#7d8497" stroke-width="4" fill="none"/>
    <path id="pd" class="draw hidden" pathLength="1" d="M40,60 C40,230 100,250 160,250" stroke="#2b59c3" stroke-width="5" fill="none"/>
    <path id="pu" class="draw hidden" pathLength="1" d="M160,250 C220,250 280,230 280,60" stroke="#2b59c3" stroke-width="5" fill="none"/>
  </svg>
  <div class="abs node" style="left:12.5%;top:60px"></div><div class="abs node" style="left:87.5%;top:60px"></div>
  <div class="abs lbl" style="left:12.5%;top:30px">문제</div><div class="abs lbl" style="left:87.5%;top:30px">답</div>
  <div class="abs chip hidden" id="lc" style="left:50%;top:44px">시아의 길 · 따라 하기</div>
  <div class="abs chip asm hidden" id="a1" style="left:34%;top:88px">가정: 다들 하니까 맞겠지</div>
  <div class="abs chip asm hidden" id="a2" style="left:66%;top:116px">가정: 안정적이면 다 좋다</div>
  <div class="abs chip hidden" id="ansA" style="left:87.5%;top:92px">공무원 시험</div>
  <div id="bar" class="hidden">사실 (내가 직접 확인한 것)</div>
  <div class="abs chip fact hidden" id="f1" style="left:30%;top:310px">숫자 정리를 잘한다</div>
  <div class="abs chip fact hidden" id="f2" style="left:70%;top:310px">사람 만나는 일이 즐겁다</div>
  <div class="abs chip hidden" id="lr" style="left:50%;top:222px;border-color:var(--blue);color:var(--blue)">모아의 길 · 다시 짓기</div>
  <div class="abs chip hidden" id="ansB" style="left:87.5%;top:160px;border-color:var(--blue);color:var(--blue)">영업관리 인턴</div>
</div>
<div class="col"><div class="rule hidden" id="rule">한 줄 규칙 · 남들이 하니까 하고 있다면, <b>그 이유가 나에게도 맞는지</b> 확인한다</div></div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='진로를 정해야 하는 상황이에요. 문제에서 답까지 가는 길은 두 가지예요.'),
        dict(who='sia', face='sia_explain', show=['pc', 'lc', 'ansA'], text='친구들이 다 공무원 시험을 준비하니까, 저도 바로 시작할래요!'),
        dict(who='haru', face='haru_think', show=['a1', 'a2'], text='빠르긴 해요. 그런데 이 길에는 남들의 가정이 같이 따라와요.'),
        dict(who='moa', face='moa_think', show=['pd', 'bar'], text='저는 먼저 바닥까지 내려가 볼게요. 내가 직접 확인한 사실이 뭐지?'),
        dict(who='moa', face='moa_explain', show=['f1', 'f2'], text='제가 잘하는 건 숫자 정리, 즐거운 건 사람 만나는 일이에요. 둘 다 해 봐서 알아요.'),
        dict(who='moa', face='moa_proud', show=['pu', 'lr', 'ansB'], text='이 사실에서 다시 올라오니까, 답이 달라졌어요!'),
        dict(who='haru', face='haru_ok', show=['rule'], text='따라 하기가 늘 나쁜 건 아니에요. 다만 남들의 이유가 나에게도 맞는지는 꼭 확인해요.'),
    ]))

# ------------------------------------------------------------ 02 제1원리란
EPISODES.append(dict(
    file='02_first_principle.html', title='꼭지 2. 제1원리란 무엇인가', part=P1, h=440,
    sub='믿음은 다른 믿음 위에 쌓여 있다. "이건 무엇에 기대고 있지?"를 계속 물으면 바닥에 닿는다.',
    search='믿음이 쌓인 블록 더미를 위에서부터 하나씩 따져 내려가 맨 아래 사실에 닿는 과정을 보여 주는 픽셀풍 애니메이션. 제1원리의 뜻, 아리스토텔레스의 정의.',
    css='''
.pile{display:flex;flex-direction:column;align-items:center;gap:6px;margin-top:10px}
.lay{display:flex;align-items:center;gap:10px;width:100%;justify-content:center}
.blk{display:flex;gap:3px}
.blk i{display:block;width:34px;height:28px;background:#fff;border:3px solid var(--ink)}
.lay .t{font-size:12px;width:46%}
.lay.base .blk i{background:#eef3ff;border-color:var(--blue)}
.lay.hl .t{background:var(--gold);padding:0 4px}
.lay.glowb .blk i{animation:glow 1.2s steps(2) infinite}
''',
    stage='''
<div class="pile">
  <div class="lay" id="r1"><div class="blk"><i></i><i></i></div><div class="t">결정: 통계 과목은 피한다</div></div>
  <div class="lay" id="r2"><div class="blk"><i></i><i></i><i></i></div><div class="t">믿음: 나는 통계에 약하다</div></div>
  <div class="lay base" id="r3"><div class="blk"><i></i><i></i><i></i><i></i></div><div class="t">사실: 고1 때 통계 시험을 한 번 망쳤다</div></div>
</div>
<div class="col">
  <div class="box blue hidden" id="lab" style="margin-top:22px;width:80%"><span class="tag">더 내려갈 수 없는 곳</span>제1원리 = 그 사람이 직접 확인한 사실</div>
  <div class="note hidden" id="ari">아리스토텔레스: 어떤 것을 알게 되는 첫 출발점</div>
  <div class="rule hidden" id="rule">한 줄 규칙 · 바닥의 사실을 빼고는 <b>모두 다시 따져 볼 수 있다</b></div>
</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='시아의 결정 하나를 블록 더미로 쌓아 봤어요. 위에서부터 내려가 볼게요.'),
        dict(who='sia', face='sia_explain', cls=[['r1', 'hl']], text='저는 통계 과목은 피하려고요.'),
        dict(who='haru', face='haru_think', text='그 결정은 무엇에 기대고 있어요?'),
        dict(who='sia', face='sia_sheep', cls=[['r1', 'dim'], ['r2', 'hl']], rm=[['r1', 'hl']], text='음… 제가 통계에 약하니까요.'),
        dict(who='moa', face='moa_think', cls=[['r2', 'dim'], ['r3', 'hl'], ['r3', 'glowb']], rm=[['r2', 'hl']], text='그건 또 무엇에 기대고 있어? 실제로 있었던 일은 고1 때 시험 한 번이네.'),
        dict(who='haru', face='haru_explain', show=['lab', 'ari'], text='더 내려갈 수 없는 사실, 이게 제1원리예요. 그 위의 믿음과 결정은 모두 다시 따져 볼 수 있어요.'),
        dict(who='haru', face='haru_ok', show=['rule'], text='시험 한 번이 "통계에 약하다"까지 정해 버린 거예요. 위층부터 다시 지어 봐요.'),
    ]))

# ------------------------------------------------------------ 03 사실과 가정
belief = [('d1', 'F1', '고1 때 통계 시험을 한 번 망쳤다', True), ('d2', 'F2', '그때 선생님이 한숨을 쉬었다', True),
          ('d3', 'A1', '나는 통계에 약하다', False), ('d4', 'A2', '통계 과목은 피하는 게 낫다', False), ('d5', 'A3', '통계 쓰는 직업은 나와 안 맞다', False)]
deck = ''.join(f'<div class="chip card hidden" id="{d}">{t}</div>' for d, _, t, _ in belief)
fcol = ''.join(f'<div class="chip fact hidden" id="{c}">{t}</div>' for _, c, t, f in belief if f)
acol = ''.join(f'<div class="chip asm hidden" id="{c}">{t}</div>' for _, c, t, f in belief if not f)
EPISODES.append(dict(
    file='03_fact_vs_assumption.html', title='꼭지 3. 사실과 가정 구분하기', part=P1, h=500,
    sub='가정은 속에서 보면 사실과 똑같이 느껴진다. 종이에 꺼내서 나눠야 보인다.',
    search='믿음 카드들을 사실과 가정 두 줄로 나누는 픽셀풍 애니메이션. 직접 확인한 것만 사실로 세는 연습. 사실 대 가정, 통계에 약하다는 믿음 예시.',
    css='''
.deck{display:flex;flex-direction:column;gap:6px;align-items:center;min-height:170px}
.card{width:84%;text-align:center}
.cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px;margin-top:12px}
.cols .h{font-size:12px;text-align:center;padding:3px;border:3px solid var(--ink);background:#fff;margin-bottom:6px}
.cols .h.f{border-color:var(--blue);color:var(--blue)}.cols .h.a{border-color:var(--orange);color:var(--orange)}
.cols .c{display:flex;flex-direction:column;gap:6px}
.cols .chip{font-size:11px}
''',
    stage=f'''
<div class="lbl" style="text-align:center;margin-bottom:6px">믿음 카드</div>
<div class="deck">{deck}</div>
<div class="cols">
  <div><div class="h f">사실 · 직접 확인함</div><div class="c">{fcol}</div></div>
  <div><div class="h a">가정 · 확인 안 함</div><div class="c">{acol}</div></div>
</div>
<div class="col"><div class="rule hidden" id="rule">한 줄 규칙 · <b>내가 직접 확인한 것만</b> 사실로 센다</div></div>
''',
    steps=[
        dict(who='haru', face='haru_guide', counter='사실 0 · 가정 0', text='"나는 통계에 약하다"는 믿음, 그 주변의 생각을 카드로 꺼내 볼게요.'),
        dict(who='sia', face='sia_explain', show=['d1', 'd2', 'd3', 'd4', 'd5'], text='제가 믿는 걸 다 적어 봤어요. 전부 맞는 말 같은데요?'),
        dict(who='moa', face='moa_think', counter='사실 2 · 가정 0', show=['F1', 'F2'], cls=[['d1', 'dim'], ['d2', 'dim']],
             text='시험 망친 것, 선생님이 한숨 쉰 것은 실제로 있었던 일이야. 사실 쪽으로.'),
        dict(who='moa', face='moa_explain', counter='사실 2 · 가정 3', show=['A1', 'A2', 'A3'], cls=[['d3', 'dim'], ['d4', 'dim'], ['d5', 'dim']],
             text='나머지 세 개는 그 뒤로 한 번도 확인해 본 적이 없지? 전부 가정이야.'),
        dict(who='sia', face='sia_surprise', text='헉, 제 진로를 정한 건 거의 다 가정이었네요…'),
        dict(who='haru', face='haru_ok', show=['rule'], text='가정이 나쁜 게 아니에요. 가정인 줄 알고 있어야 확인해 볼 수 있다는 거죠.'),
    ]))

# ------------------------------------------------------------ 04 Five Whys
EPISODES.append(dict(
    file='04_five_whys.html', title="꼭지 4. '왜'를 다섯 번 묻기", part=P2, h=600,
    sub='이유를 묻고, 그 답에 다시 이유를 묻는다. 직접 바꿀 수 있는 것이 나오면 멈춘다. 꼭 다섯 번일 필요는 없다.',
    search="'왜'를 다섯 번 묻기(Five Whys)를 단계별 픽셀풍 애니메이션으로 보여 주는 교육용 페이지. 회의가 늦게 끝나는 문제에서 출발해 상자가 하나씩 내려오며 직접 바꿀 수 있는 원인을 찾는다. 근본 원인 분석, 5 Whys 연습.",
    css='''
.w80{width:80%}
.lk{position:relative;width:100%;display:flex;justify-content:center}
.why{position:absolute;left:calc(50% + 12px);top:7px;background:#fff;border:2px solid var(--blue);padding:0 4px;font-size:12px;color:var(--blue)}
.side{position:absolute;right:1%;top:14px;width:33%;background:#fff;border:3px dashed var(--grey);padding:6px;font-size:12px;text-align:center}
.stamp{position:absolute;right:-10px;top:-16px;transform:rotate(-10deg);color:var(--red);border:3px solid var(--red);padding:1px 6px;font-size:12px;white-space:nowrap;background:rgba(255,255,255,.9)}
''',
    stage='''
<div class="col">
  <div class="box red w80"><span class="tag">문제</span>월요일 회의가 매주 30분 늦게 끝난다</div>
  <div class="lk hidden" id="l1"><div class="down"><i></i><b></b></div><span class="why">왜?</span></div>
  <div class="box w80 hidden" id="b1">안건이 너무 많다</div>
  <div class="lk hidden" id="l2" style="height:70px"><div class="down" style="height:70px"><i style="height:50px"></i><b></b></div><span class="why">왜?</span>
    <div class="side hidden" id="side">다들 말이 길다<span class="stamp slam hidden" id="stamp">사람 탓</span></div></div>
  <div class="box w80 hidden" id="b2">회의 중에 자료를 처음 본다</div>
  <div class="lk hidden" id="l3"><div class="down"><i></i><b></b></div><span class="why">왜?</span></div>
  <div class="box w80 hidden" id="b3">자료가 회의 직전에 올라온다</div>
  <div class="lk hidden" id="l4"><div class="down"><i></i><b></b></div><span class="why">왜?</span></div>
  <div class="box gold w80 hidden" id="b4">자료 마감일이 정해져 있지 않다<span class="badge hidden" id="bd">직접 바꿀 수 있다!</span><span class="spark hidden" id="k1" style="left:-12px;top:-10px"></span><span class="spark hidden" id="k2" style="right:-14px;bottom:-8px;animation-delay:.3s"></span><span class="spark hidden" id="k3" style="left:40%;bottom:-16px;animation-delay:.6s"></span></div>
  <div class="down g hidden" id="l5"><i></i><b></b></div>
  <div class="box green w80 hidden" id="b5"><span class="tag" style="color:var(--green)">해결</span><b>자료 마감 = 금요일 오후 5시</b></div>
  <div class="rule hidden" id="rule">한 줄 규칙 · <b>직접 바꿀 수 있는 것</b>이 나오면 멈춘다</div>
</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', counter='왜? × 0', text="월요일 회의가 매주 30분씩 늦게 끝나요. '왜?'를 물으면서 한 단계씩 내려가 볼게요."),
        dict(who='sia', face='sia_think', counter='왜? × 1', show=['l1', 'b1'], text='안건이 너무 많아서 그런 거 아닐까요?'),
        dict(who='sia', face='sia_sheep', counter='왜? × 2', show=['l2', 'side', 'stamp'], fx=['shake'], pose={'sia': 'sia_doubt'}, text='그럼 안건이 왜 많냐면… 음, 다들 말이 길어서요?'),
        dict(who='haru', face='haru_explain', cls=[['side', 'dim']], pose={'sia': 'sia_sad'}, text='그건 사람 탓이에요. 사람 탓에서 멈추면 바꿀 게 없어요. 같은 질문을 한 번 더 해 봐요.'),
        dict(who='moa', face='moa_think', show=['b2'], text='회의 중에 자료를 처음 봐서, 설명부터 하느라 길어지는 것 같아요.'),
        dict(who='moa', face='moa_explain', counter='왜? × 3', show=['l3', 'b3'], text='왜 처음 보냐면… 자료가 회의 직전에야 올라오거든요.'),
        dict(who='moa', face='moa_proud', counter='왜? × 4', show=['l4', 'b4', 'bd', 'k1', 'k2', 'k3'], cls=[['b4', 'glow'], ['b4', 'zoom'], ['b4', 'keep']], fx=['focus'], pose={'sia': 'sia_cheer'}, text='왜 직전에 올라오냐면, 자료 마감일이 아예 정해져 있지 않아요!'),
        dict(who='haru', face='haru_ok', show=['l5', 'b5', 'rule'], rm=[['b4', 'zoom']], text='이건 우리가 직접 바꿀 수 있어요. 자료 마감을 금요일 오후 5시로 정하면 끝!'),
    ]))

# ------------------------------------------------------------ 05 소크라테스식 질문
qs = ['① 정확히 무슨 뜻?', '② 무엇을 전제로?', '③ 근거는?', '④ 다르게 볼 수는?', '⑤ 맞다면 무엇이 따라오나?', '⑥ 이 질문은 왜 중요?']
qhtml = ''.join(f'<div class="chip hidden" id="q{i+1}">{q}</div>' for i, q in enumerate(qs))
EPISODES.append(dict(
    file='05_socratic.html', title='꼭지 5. 소크라테스식 질문 6가지', part=P2, h=470,
    sub='Five Whys가 원인을 찾는 도구라면, 소크라테스식 질문은 주장의 근거를 따지는 도구다.',
    search='팀의 주장 하나에 여섯 가지 질문을 차례로 던져 근거가 약한 곳을 드러내는 픽셀풍 애니메이션. 소크라테스식 질문, 주장 검증, 고객층 가정 예시.',
    css='''
.qs{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;width:92%;margin-top:14px}
.qs .chip{text-align:center}
.qs .chip.hl{background:var(--gold)}
.crack{border-style:dashed!important;border-color:var(--red)!important;box-shadow:4px 4px 0 var(--red)!important}
''',
    stage=f'''
<div class="col">
  <div class="box hidden" id="cl" style="width:80%"><span class="tag">팀의 주장</span>"우리 고객은 20대다"<span class="badge hidden" id="weak">근거 약함</span></div>
  <div class="qs">{qhtml}</div>
  <div class="chip asm hidden" id="ev" style="margin-top:14px">근거: SNS 댓글 몇 개뿐 · 구매 데이터는 본 적 없음</div>
  <div class="down g hidden" id="ar"><i></i><b></b></div>
  <div class="box green hidden" id="nx" style="width:80%"><span class="tag" style="color:var(--green)">다음 할 일</span>지난 3개월 구매 데이터에서 나이대 확인</div>
  <div class="rule hidden" id="rule">한 줄 규칙 · 주장을 들으면 <b>근거부터</b> 묻는다</div>
</div>
''',
    steps=[
        dict(who='sia', face='sia_explain', show=['cl'], text='우리 고객은 20대예요. 다들 그렇게 말하던데요?'),
        dict(who='moa', face='moa_think', show=['q1', 'q2'], text='정확히 "20대"가 무슨 뜻이야? 사는 사람? 구경하는 사람? 그리고 무엇을 전제로 하고 있어?'),
        dict(who='moa', face='moa_explain', show=['q3', 'ev'], cls=[['q3', 'hl']], text='근거는 뭐야? …SNS 댓글 몇 개가 전부구나.'),
        dict(who='moa', face='moa_think', show=['q4', 'q5', 'q6'], text='다르게 볼 수는 없을까? 이게 맞다면 무엇이 따라오지? 그리고 이게 왜 중요하지?'),
        dict(who='haru', face='haru_explain', show=['weak'], cls=[['cl', 'crack']], text='여섯 질문을 거치니 주장에 금이 갔어요. 틀렸다는 게 아니라, 아직 확인이 안 된 거예요.'),
        dict(who='haru', face='haru_ok', show=['ar', 'nx', 'rule'], text='그럼 할 일이 분명해져요. 실제 구매 데이터를 보는 거죠.'),
    ]))

# ------------------------------------------------------------ 06 이슈 트리
EPISODES.append(dict(
    file='06_issue_tree.html', title='꼭지 6. 쪼개 보기와 이슈 트리', part=P2, h=520,
    sub='빠짐없이, 겹치지 않게 나눈다. 나눈 뒤 숫자를 붙여 가장 크게 움직인 곳을 찾는다.',
    search='카페 매출 감소를 손님 수와 1인당 금액으로 나누고 다시 세부 가지로 나눠 숫자로 원인을 찾는 이슈 트리 픽셀풍 애니메이션. MECE, 문제 분해, 로직 트리.',
    css='''
.tree{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px;width:100%;margin-top:4px}
.br{display:flex;flex-direction:column;align-items:center;gap:6px}
.br .chip{width:94%;text-align:center}
.num{display:block;font-size:13px;margin-top:2px}
.num.m{color:var(--red)}
''',
    stage='''
<div class="col">
  <div class="box red" style="width:76%"><span class="tag">문제</span>동네 카페 매출이 줄었다</div>
  <div class="down hidden" id="d0"><i></i><b></b></div>
  <div class="chip hidden" id="eq" style="margin-bottom:8px">매출 = 손님 수 × 1인당 금액</div>
  <div class="tree">
    <div class="br"><div class="box hidden" id="A" style="width:94%">손님 수</div>
      <div class="chip hidden" id="A1">새로 온 손님<span class="num m hidden" id="n1">−5%</span></div>
      <div class="chip hidden" id="A2">다시 오는 손님<span class="num m hidden" id="n2">−30%</span></div></div>
    <div class="br"><div class="box hidden" id="B" style="width:94%">1인당 금액</div>
      <div class="chip hidden" id="B1">메뉴 가격<span class="num hidden" id="n3">0%</span></div>
      <div class="chip hidden" id="B2">추가 주문<span class="num m hidden" id="n4">−3%</span></div></div>
  </div>
  <div class="note hidden" id="nt">숫자는 교육용 예시 · 지난달 대비</div>
  <div class="rule hidden" id="rule">한 줄 규칙 · 쪼갠 뒤 하나씩 본다. <b>가장 큰 곳은 예상과 다를 때가 많다</b></div>
</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='동네 카페 매출이 줄었어요. 한 덩어리로 보면 막막하죠.'),
        dict(who='sia', face='sia_think', text='할인 행사를 하면 되지 않을까요? 다른 카페들도 그러던데…'),
        dict(who='moa', face='moa_explain', show=['d0', 'eq', 'A', 'B'], text='먼저 나눠 보자. 매출은 손님 수 곱하기 1인당 금액이야. 둘이 겹치지도 않고 빠진 것도 없어.'),
        dict(who='moa', face='moa_think', show=['A1', 'A2', 'B1', 'B2'], text='손님 수는 새로 온 손님과 다시 오는 손님으로, 1인당 금액은 메뉴 가격과 추가 주문으로.'),
        dict(who='haru', face='haru_explain', show=['n1', 'n2', 'n3', 'n4', 'nt'], text='가지마다 지난달 대비 숫자를 붙여 볼게요.'),
        dict(who='moa', face='moa_proud', cls=[['A2', 'glow'], ['A1', 'dim'], ['B1', 'dim'], ['B2', 'dim'], ['B', 'dim']],
             text='다시 오는 손님이 30%나 줄었어요! 할인보다 단골이 왜 안 오는지부터 봐야겠네요.'),
        dict(who='haru', face='haru_ok', show=['rule'], text='나누지 않았으면 할인 행사에 돈을 썼을 거예요.'),
    ]))

# ------------------------------------------------------------ 07 페르미 추정
EPISODES.append(dict(
    file='07_fermi.html', title='꼭지 7. 페르미 추정 — 모르는 숫자 어림하기', part=P2, h=500,
    sub='모르는 숫자를 아는 사실 몇 개로 쪼개 어림한다. 정답보다, 어떤 숫자가 가정인지 드러내는 것이 목적이다.',
    search='학교 앞 카페의 하루 손님 수를 영업시간, 시간당 손님, 보정값으로 쪼개 어림하는 페르미 추정 픽셀풍 애니메이션. 각 숫자에 사실과 가정 표시를 붙인다.',
    css='''
.eqn{display:flex;flex-direction:column;gap:8px;width:90%;margin-top:12px}
.fx{display:flex;align-items:center;gap:8px}
.fx .op{width:22px;text-align:center;font-size:18px}
.fx .box{flex:1;text-align:left;font-size:13px}
.fx .chip{font-size:11px;flex:none}
''',
    stage='''
<div class="col">
  <div class="box blue" style="width:84%"><span class="tag">질문</span>학교 앞 카페, 하루 손님은 몇 명일까?</div>
  <div class="eqn">
    <div class="fx hidden" id="f1"><span class="op"></span><div class="box">영업시간 12시간</div><span class="chip fact">사실 · 간판 확인</span></div>
    <div class="fx hidden" id="f2"><span class="op">×</span><div class="box">10분에 5명 → 시간당 30명</div><span class="chip fact">사실 · 직접 셈</span></div>
    <div class="fx hidden" id="f3"><span class="op">×</span><div class="box">한가한 시간 보정 0.6</div><span class="chip asm">가정</span></div>
    <div class="fx hidden" id="f4"><span class="op">=</span><div class="box gold" id="res">12 × 30 × 0.6 = 216 → <b>약 200명</b></div></div>
  </div>
  <div class="rule hidden" id="rule">한 줄 규칙 · 어림한 숫자마다 <b>사실인지 가정인지</b> 표시한다</div>
</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='학교 앞 카페에 하루 손님이 몇 명 올까요? 아무도 정답을 알려 주지 않아요.'),
        dict(who='sia', face='sia_sheep', text='그건 사장님만 아는 거 아닐까요…?'),
        dict(who='moa', face='moa_explain', show=['f1'], text='쪼개 보자. 문 앞 간판에 영업시간이 12시간이라고 적혀 있었어.'),
        dict(who='moa', face='moa_think', show=['f2'], text='점심때 10분 동안 세어 보니 5명. 그럼 시간당 30명이야.'),
        dict(who='haru', face='haru_think', show=['f3'], text='점심때만 셌으니 하루 평균은 더 적겠죠. 0.6을 곱할게요. 이건 가정이에요.'),
        dict(who='moa', face='moa_proud', show=['f4'], cls=[['res', 'glow']], text='곱하면 216, 대략 200명이에요!'),
        dict(who='haru', face='haru_ok', show=['rule'], text='틀려도 괜찮아요. 0.6이 가정이라는 게 보이니까, 그것만 확인하면 돼요.'),
    ]))

# ------------------------------------------------------------ 08 진짜 목표
EPISODES.append(dict(
    file='08_real_goal.html', title='꼭지 8. 진짜 목표 찾기', part=P2, h=470,
    sub='원하는 것과, 그걸 얻는 방법으로 처음 떠올린 것을 혼동하기 쉽다.',
    search='자격증 따기라는 방법 뒤에 숨은 진짜 목표를 찾고, 그 목표로 가는 여러 길을 보여 주는 픽셀풍 애니메이션. 목표와 수단 구분.',
    css='''
.paths{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;width:96%}
.paths .chip{text-align:center;font-size:11px}
''',
    stage='''
<div class="col">
  <div class="box hidden" id="c1" style="width:76%"><span class="tag">시아의 계획</span>컴퓨터활용능력 자격증 따기</div>
  <div class="down hidden" id="d1"><i></i><b></b></div>
  <div class="chip hidden" id="qq">이걸로 얻고 싶은 게 뭐야?</div>
  <div class="down hidden" id="d2"><i></i><b></b></div>
  <div class="box blue hidden" id="g" style="width:84%"><span class="tag">진짜 목표</span>회사에서 자료를 빨리 정리하는 능력</div>
  <div class="down g hidden" id="d3"><i></i><b></b></div>
  <div class="paths">
    <div class="chip hidden" id="p1">자격증 공부</div>
    <div class="chip hidden" id="p2">실제 업무 자료로 연습</div>
    <div class="chip hidden" id="p3">선배 보고서 따라 만들어 보기</div>
  </div>
  <div class="rule hidden" id="rule">한 줄 규칙 · 해결책을 찾기 전에, <b>해결책 이름 없이</b> 목표를 적는다</div>
</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='시아가 방학 계획을 세웠어요.'),
        dict(who='sia', face='sia_explain', show=['c1'], text='방학 동안 컴활 자격증을 딸 거예요!'),
        dict(who='haru', face='haru_think', show=['d1', 'qq'], text='좋아요. 그런데 그 자격증으로 얻고 싶은 게 뭐예요?'),
        dict(who='sia', face='sia_think', show=['d2', 'g'], cls=[['c1', 'dim']], text='음… 회사에 가서 자료를 빨리 정리하고 싶어요.'),
        dict(who='moa', face='moa_explain', show=['d3', 'p1', 'p2', 'p3'], text='그럼 가는 길이 여러 개 보여. 자격증은 그중 하나일 뿐이야.'),
        dict(who='haru', face='haru_ok', show=['rule'], cls=[['g', 'glow']], text='목표를 방법 이름 없이 적으면, 처음 아이디어가 가리던 길이 보여요.'),
    ]))

# ------------------------------------------------------------ 09 물려받은 제약
EPISODES.append(dict(
    file='09_inherited_limits.html', title='꼭지 9. 진짜 제약과 물려받은 제약', part=P2, h=470,
    sub='어떤 제약은 사실에서 오고, 어떤 제약은 습관에서 온다. 이유가 사라졌는데 규칙만 남은 경우가 있다.',
    search='구매 결재 도장 세 개 중 이유가 사라진 두 개를 찾아내는 픽셀풍 애니메이션. 물려받은 규칙, 관행 점검, 햄 양 끝 자르기 우화와 같은 원리.',
    css='''
.stamps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;width:100%;margin-top:8px}
.sp{display:flex;flex-direction:column;align-items:center;gap:8px}
.seal{width:64px;height:64px;border-radius:50%;border:4px solid var(--red);color:var(--red);display:flex;align-items:center;justify-content:center;font-size:13px;background:#fff;position:relative}
.sp .chip{font-size:11px;text-align:center;width:100%}
''',
    stage='''
<div class="col">
  <div class="box" style="width:84%"><span class="tag">회사 규칙</span>구매 결재에 도장 세 번</div>
  <div class="stamps">
    <div class="sp"><div class="seal" id="s1">팀장</div><div class="chip fact hidden" id="r1">금액·용도 확인 — 지금도 필요</div></div>
    <div class="sp"><div class="seal" id="s2">부장</div><div class="chip asm hidden" id="r2">10년 전 사고 한 건 뒤에 추가</div></div>
    <div class="sp"><div class="seal" id="s3">재무팀</div><div class="chip asm hidden" id="r3">같은 내용을 전산이 이미 확인</div></div>
  </div>
  <div class="down g hidden" id="d1" style="margin-top:10px"><i></i><b></b></div>
  <div class="box green hidden" id="res" style="width:84%"><span class="tag" style="color:var(--green)">바뀐 규칙</span>팀장 도장 1번 + 전산 확인</div>
  <div class="rule hidden" id="rule">한 줄 규칙 · "원래 그래"를 들으면 <b>누가 언제 왜</b> 정했는지 묻는다</div>
</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='구매 결재를 받으려면 도장이 세 번 필요해요. 하나 받는 데 하루씩 걸리고요.'),
        dict(who='sia', face='sia_think', text='원래 그렇게 하는 거 아니에요? 다들 그렇게 하던데요.'),
        dict(who='moa', face='moa_think', show=['r1', 'r2', 'r3'], text='도장마다 누가, 언제, 왜 정했는지 물어봤어요.'),
        dict(who='haru', face='haru_explain', fx=['shake'], cls=[['s2', 'dim'], ['s3', 'dim'], ['s1', 'ok'], ['s2', 'no'], ['s3', 'no']],
             text='팀장 도장은 지금도 이유가 있어요. 나머지 둘은 이유가 사라졌거나 다른 장치와 겹쳐요.'),
        dict(who='moa', face='moa_proud', show=['d1', 'res'], text='도장 하나에 전산 확인. 사흘 걸리던 결재가 하루로 줄어요!'),
        dict(who='haru', face='haru_ok', show=['rule'], text='이유가 사라지면, 규칙도 사라질 수 있어요.'),
    ]))

# ------------------------------------------------------------ 10 최소판
EPISODES.append(dict(
    file='10_minimum.html', title='꼭지 10. 최소판과 비교하기', part=P2, h=420,
    sub='처음부터 만든다면 가장 단순한 판은 무엇일까? 그 최소판과의 차이가 필요가 아니라 습관인 부분이다.',
    search='4시간 걸리던 주간 보고서가 실제로 필요한 숫자 세 개, 20분짜리 최소판으로 줄어드는 막대 픽셀풍 애니메이션. 최소 기능, 업무 다이어트.',
    css='''
.track{position:relative;width:96%;height:58px;margin-top:16px}
#ghost{position:absolute;inset:0;border:3px dashed var(--grey);background:repeating-linear-gradient(45deg,#fff,#fff 6px,#f1f2f6 6px,#f1f2f6 12px);display:flex;align-items:center;justify-content:flex-end;padding-right:8px;font-size:12px;color:#5a6172}
#bar{position:absolute;left:0;top:0;bottom:0;width:100%;background:var(--blue);border:3px solid var(--ink);color:#fff;font-size:13px;display:flex;align-items:center;padding-left:8px;white-space:nowrap;overflow:hidden}
.three{display:flex;gap:8px;margin-top:16px;flex-wrap:wrap;justify-content:center}
''',
    stage='''
<div class="col">
  <div class="lbl">매주 금요일 오후 · 주간 보고서 10쪽</div>
  <div class="track"><div id="ghost" class="hidden">습관 220분 · 아무도 다 읽지 않는 쪽</div><div id="bar" class="mv"></div></div>
  <div class="three">
    <div class="chip fact hidden" id="k1">이번 주 매출</div><div class="chip fact hidden" id="k2">해결 안 된 이슈</div><div class="chip fact hidden" id="k3">다음 주 일정</div>
  </div>
  <div class="box gold hidden" id="mn" style="width:80%;margin-top:14px"><span class="tag">최소판</span>숫자 세 개 · 20분</div>
  <div class="rule hidden" id="rule">한 줄 규칙 · 최소판부터 정하고, <b>그보다 더 하는 이유</b>를 묻는다</div>
</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', counter='240분', text='매주 금요일 오후, 주간 보고서에 4시간이 들어가요.'),
        dict(who='sia', face='sia_explain', text='10쪽은 써야 성의 있어 보이잖아요!'),
        dict(who='moa', face='moa_think', show=['k1', 'k2', 'k3'], text='팀장님께 물어봤는데, 실제로 보는 건 숫자 세 개래.'),
        dict(who='moa', face='moa_proud', counter='20분', show=['ghost', 'mn'], style=[['bar', 'width:9%']], text='그 세 개만 만들면 20분이야. 나머지 220분은 습관이었어.'),
        dict(who='haru', face='haru_ok', show=['rule'], text='줄인 3시간 40분을 진짜 필요한 일에 쓰면 돼요.'),
    ]))

# ------------------------------------------------------------ 11 사전 부검
EPISODES.append(dict(
    file='11_premortem.html', title='꼭지 11. 거꾸로 생각하기와 사전 부검', part=P2, h=500,
    sub='"어떻게 성공할까?" 대신 "실패했다면 왜일까?"를 먼저 적는다. 실패 이유가 곧 계획이 기대는 가정이다.',
    search='축제 부스 계획이 실패했다고 미리 가정하고 실패 이유를 찾아 대비책으로 바꾸는 사전 부검 픽셀풍 애니메이션. 거꾸로 생각하기, pre-mortem, 위험 대비.',
    css='''
.tl{display:grid;grid-template-columns:minmax(0,1fr) 30px minmax(0,1fr);gap:6px;width:100%;align-items:start}
.tl .c{display:flex;flex-direction:column;gap:8px;align-items:stretch}
.tl .chip{font-size:11px;text-align:center}
.arr{font-size:18px;text-align:center;color:var(--red);padding-top:60px}
''',
    stage='''
<div class="tl">
  <div class="c"><div class="box blue"><span class="tag">지금</span>동아리 축제 부스 계획</div>
    <div class="chip fact hidden" id="x1">재료 20% 더 준비</div><div class="chip fact hidden" id="x2">계좌이체 QR 추가</div><div class="chip fact hidden" id="x3">입구에 안내판</div></div>
  <div class="arr hidden" id="ar">◀</div>
  <div class="c"><div class="box red hidden" id="fut"><span class="tag">축제가 끝난 뒤</span>실패했다!</div>
    <div class="chip asm hidden" id="c1">재료가 일찍 떨어짐</div><div class="chip asm hidden" id="c2">결제 줄이 너무 김</div><div class="chip asm hidden" id="c3">부스가 구석이라 안 보임</div></div>
</div>
<div class="col"><div class="rule hidden" id="rule">한 줄 규칙 · 시작 전에 <b>실패 이유</b>를 먼저 적고, 대비책으로 바꾼다</div></div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='동아리 축제 부스 계획이에요. 다들 잘될 거라고만 생각하고 있죠.'),
        dict(who='haru', face='haru_think', show=['fut'], text='이번엔 거꾸로 해 봐요. 축제가 끝났는데 실패했다고 쳐요. 왜 실패했을까요?'),
        dict(who='sia', face='sia_surprise', show=['c1', 'c2', 'c3'], text='음… 재료가 일찍 떨어졌다든가, 줄이 너무 길었다든가, 자리가 구석이었다든가요?'),
        dict(who='moa', face='moa_explain', show=['ar', 'x1', 'x2', 'x3'], text='그럼 지금 바로 대비하면 돼. 재료 더, 결제 수단 하나 더, 안내판까지.'),
        dict(who='haru', face='haru_ok', show=['rule'], text='실패 이유 하나하나가 계획이 기대는 가정이었어요. 미리 보면 미리 막을 수 있어요.'),
    ]))

# ------------------------------------------------------------ 12 다시 짓기
blocks = [('k1', '원두 400원', 'left:6%;top:24px;transform:rotate(-8deg)', 'left:2%;top:222px;transform:none', 'left:2%;top:222px;transform:none'),
          ('k2', '컵·뚜껑 150원', 'left:58%;top:10px;transform:rotate(9deg)', 'left:26.5%;top:222px;transform:none', 'left:26.5%;top:222px;transform:none'),
          ('k3', '임대료 몫 1,200원', 'left:14%;top:120px;transform:rotate(6deg)', 'left:51%;top:222px;transform:none', 'left:51%;top:222px;transform:none;opacity:0'),
          ('k4', '인건비 몫 1,500원', 'left:56%;top:132px;transform:rotate(-5deg)', 'left:75.5%;top:222px;transform:none', 'left:75.5%;top:222px;transform:none')]
bhtml = ''.join(f'<div class="blk2 mv" id="{i}" style="{s0}">{t}</div>' for i, t, s0, _, _ in blocks)
EPISODES.append(dict(
    file='12_rebuild.html', title='꼭지 12. 사실만으로 다시 짓기', part=P3, h=500,
    sub='쪼개기는 절반이다. 나머지 절반은 사실을 새로운 방식으로 다시 조립하는 것. 남들과의 비교는 다 만든 뒤에 한다.',
    search='아메리카노 한 잔의 원가 블록을 바닥에 내려놓고 가장 큰 부분을 찾아 새 매장 구조로 다시 쌓는 픽셀풍 애니메이션. 원가 분해, 제1원리로 재설계.',
    css='''
#sc{position:relative;height:300px}
.blk2{position:absolute;width:22.5%;height:62px;background:#fff;border:3px solid var(--ink);box-shadow:3px 3px 0 var(--ink);font-size:11px;display:flex;align-items:center;justify-content:center;text-align:center;padding:2px}
#k3n{position:absolute;left:51%;top:252px;width:22.5%;height:32px;background:#eaf7ef;border:3px solid var(--green);font-size:11px;display:flex;align-items:center;justify-content:center;text-align:center}
#ground{position:absolute;left:0;right:0;top:288px;height:6px;background:var(--ink)}
''',
    stage=f'''
<div id="sc">{bhtml}<div id="k3n" class="hidden">임대료 몫 500원</div><div id="ground"></div></div>
<div class="note">숫자는 교육용 예시</div>
<div class="col">
  <div class="box green hidden" id="nw" style="width:86%;margin-top:8px"><span class="tag" style="color:var(--green)">새 구조</span>테이크아웃 전용 작은 매장 + 배달</div>
  <div class="rule hidden" id="rule">한 줄 규칙 · 사실만으로 답을 설계하고, <b>비교는 끝난 뒤에</b> 한다</div>
</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='아메리카노 한 잔 4,500원. 어디에 돈이 들어가는지 쪼개 봤어요.'),
        dict(who='moa', face='moa_explain', fx=['shake'], style=[[i, s1] for i, _, _, s1, _ in blocks], text='흩어진 숫자를 바닥에 나란히 놓아 볼게요.'),
        dict(who='haru', face='haru_think', cls=[['k3', 'glow'], ['k4', 'glow']], text='가장 큰 건 원두가 아니라 임대료와 인건비네요.'),
        dict(who='moa', face='moa_proud', show=['k3n', 'nw'], rm=[['k3', 'glow']], style=[[i, s2] for i, _, _, _, s2 in blocks],
             text='그럼 큰 매장 대신 테이크아웃 전용 작은 매장으로! 임대료 몫이 확 줄어요.'),
        dict(who='sia', face='sia_joy', text='남들처럼 큰 매장부터 구하지 않아도 되는 거네요!'),
        dict(who='haru', face='haru_ok', show=['rule'], rm=[['k4', 'glow']], text='사실에서 출발해서 다시 지으면, 남들이 안 하던 답이 나와요.'),
    ]))

# ------------------------------------------------------------ 13 쉽게 설명하기
EPISODES.append(dict(
    file='13_explain_simply.html', title='꼭지 13. 쉽게 설명해 보기', part=P3, h=440,
    sub='쉬운 말로 설명하지 못하면 아직 충분히 쪼개지 않은 것이다. 어려운 용어는 이해가 멈춘 자리를 가린다.',
    search='어려운 말로 한 설명은 꼬여서 길을 잃고, 쉬운 말로 한 설명은 곧게 도착하는 두 선을 비교하는 픽셀풍 애니메이션. 파인만 방식, 쉽게 설명하기.',
    css='''
#sc{position:relative;height:250px}
#sc svg{position:absolute;inset:0;width:100%;height:100%}
#sc .abs{position:absolute;white-space:nowrap}
.bub{position:absolute;left:2%;right:2%;font-size:12px;background:#fff;border:2px solid var(--ink);padding:4px 6px}
''',
    stage='''
<div id="sc">
  <svg viewBox="0 0 320 250" preserveAspectRatio="none">
    <path id="pw" class="draw hidden" pathLength="1" d="M20,80 C50,40 60,120 90,80 S130,40 150,90 S190,130 200,70" stroke="#d64545" stroke-width="4" fill="none"/>
    <path id="ps" class="draw hidden" pathLength="1" d="M20,200 L290,200" stroke="#2e9d5b" stroke-width="5" fill="none"/>
  </svg>
  <div class="bub hidden" id="bw" style="top:4px">시아: "확률적 표본추출에 기반한 모수 추정이라서…"</div>
  <div class="abs chip hidden" id="lost" style="left:66%;top:60px;border-color:var(--red);color:var(--red)">? 길을 잃음</div>
  <div class="abs chip hidden" id="mk" style="left:28%;top:118px;background:var(--gold)">여기서 막힘 = 아직 모르는 곳</div>
  <div class="bub hidden" id="bs" style="top:150px">모아: "100명만 골라 물어보고, 전체를 짐작하는 거야."</div>
  <div class="abs chip hidden" id="got" style="left:74%;top:212px;border-color:var(--green);color:var(--green)">✔ 알아들음</div>
</div>
<div class="col"><div class="rule hidden" id="rule">한 줄 규칙 · 막히거나 <b>어려운 말을 찾게 되는 곳</b>이 아직 모르는 곳이다</div></div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='팀 발표 전에, 다른 전공 친구에게 주제를 3분 동안 설명해 보기로 했어요.'),
        dict(who='sia', face='sia_explain', show=['bw', 'pw', 'lost'], text='이건 확률적 표본추출에 기반한 모수 추정이라서… 어, 그러니까…'),
        dict(who='haru', face='haru_think', show=['mk'], text='어려운 말을 꺼낸 바로 그 자리에서 막혔죠? 거기가 아직 모르는 곳이에요.'),
        dict(who='moa', face='moa_explain', show=['bs', 'ps', 'got'], text='100명만 골라서 물어보고, 그걸로 전체를 짐작하는 거야.'),
        dict(who='haru', face='haru_ok', show=['rule'], text='쉬운 말로 막힘없이 설명되면, 그때 진짜 이해한 거예요.'),
    ]))

# ------------------------------------------------------------ 14 작게 시험하기
EPISODES.append(dict(
    file='14_small_test.html', title='꼭지 14. 믿기 전에 작게 시험하기', part=P3, h=640,
    sub='계획이 가장 크게 기대는 믿음 하나를 골라, 작고 싸게 먼저 시험한다. 결과는 숫자로 남긴다.',
    search='퇴사 전에 쿠키 가격 가정을 플리마켓 시범 판매로 시험하고 결과에 따라 진행 또는 멈춤으로 갈라지는 픽셀풍 애니메이션. 작은 실험, A/B 테스트, 가설 검증.',
    css='''
.fork{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px;width:96%}
.fork .box{font-size:12px}
.ab{width:92%;margin-top:12px;display:flex;flex-direction:column;gap:6px}
.abr{display:flex;align-items:center;gap:8px;font-size:12px}
.abr span{width:70px;flex:none}
.abr i{display:block;height:20px;background:var(--blue);border:2px solid var(--ink)}
''',
    stage='''
<div class="col">
  <div class="box" id="pl" style="width:86%"><span class="tag">시아의 계획</span>퇴사하고 수제 쿠키 가게 열기<span class="badge hidden" id="bg">기대는 믿음: 한 상자 2만 원에 사 준다</span></div>
  <div class="down hidden" id="d1"><i></i><b></b></div>
  <div class="box blue hidden" id="ts" style="width:86%"><span class="tag">작은 시험</span>주말 플리마켓에서 세 번 팔아 보기</div>
  <div class="chip hidden" id="dt" style="margin-top:8px">본 사람 120명 · 산 사람 18명 → 15%</div>
  <div class="down hidden" id="d2"><i></i><b></b></div>
  <div class="fork">
    <div class="box green hidden" id="yes"><span class="tag" style="color:var(--green)">된다</span>다음 단계로</div>
    <div class="box red hidden" id="no"><span class="tag" style="color:var(--red)">안 된다</span>멈춤 · 잃은 건 주말 세 번</div>
  </div>
  <div class="ab hidden" id="ab">
    <div class="lbl">가격 두 가지를 나눠 보여 주기 (A/B)</div>
    <div class="abr"><span>2만 원</span><i class="mv" id="ba" style="width:0%"></i>15%</div>
    <div class="abr"><span>1만 5천 원</span><i class="mv" id="bb" style="width:0%"></i>25%</div>
    <div class="note">숫자는 교육용 예시 · 우연히 생긴 차이일 수도 있는지 묻는 것이 통계의 출발점</div>
  </div>
  <div class="rule hidden" id="rule">한 줄 규칙 · 가장 크게 기대는 믿음 하나를 <b>작고 싸게 먼저</b> 시험한다</div>
</div>
''',
    steps=[
        dict(who='sia', face='sia_joy', text='회사 그만두고 수제 쿠키 가게를 열 거예요! 계산도 다 해 봤어요.'),
        dict(who='haru', face='haru_think', show=['bg'], text='계산은 꼼꼼한데, 전부 "한 상자 2만 원에 사 준다"는 믿음 하나에 기대고 있어요.'),
        dict(who='moa', face='moa_explain', show=['d1', 'ts'], text='그럼 퇴사 전에 그 믿음부터 시험해 보자. 주말 플리마켓 세 번.'),
        dict(who='moa', face='moa_think', show=['dt'], text='결과는 숫자로 남겼어. 120명이 봤고 18명이 샀어.'),
        dict(who='haru', face='haru_explain', show=['d2', 'yes', 'no'], text='된다면 다음 단계로, 안 된다면 멈춤. 어느 쪽이든 잃는 건 주말 몇 번뿐이에요.'),
        dict(who='moa', face='moa_proud', show=['ab'], style=[['ba', 'width:36%'], ['bb', 'width:60%']], text='가격을 두 가지로 나눠 보여 줬더니 이런 차이가 났어요. 우연인지도 확인해 봐야죠.'),
        dict(who='haru', face='haru_ok', show=['rule'], text='크게 걸기 전에, 작게 시험해요.'),
    ]))

# ------------------------------------------------------------ 15 AI 에이전트
cards = [('c1', '동네에 배달 주문 수요가 있다', 'ok', '배달앱 주문 데이터 확인'), ('c2', '포장 용기 단가는 한 개 150원이다', 'ok', '견적서 확인'),
         ('c3', '손님은 빠른 배달을 가장 원한다', 'no', '근거 없음'), ('c4', '근처 카페들은 배달을 안 한다', 'no', '확인해 보니 두 곳은 이미 함'),
         ('c5', '배달 담당은 한 명이면 충분하다', 'no', '근거 없음'), ('c6', '배달비는 손님이 낸다', 'no', '앱 정책 확인 필요')]
chtml = ''.join(f'<div class="cd hidden" id="{i}"><span>{t}</span><em class="src hidden" id="{i}s">{s}</em></div>' for i, t, _, s in cards)
EPISODES.append(dict(
    file='15_ai_agent.html', title='꼭지 15. AI 에이전트와 함께 쓰기', part=P4, h=600,
    sub='AI는 가정 목록을 빠르게 뽑아 준다. 무엇이 사실인지는 사람이 확인한다.',
    search='AI 에이전트가 쏟아낸 가정 카드들을 사람이 하나씩 확인해 사실과 가정으로 나누는 픽셀풍 애니메이션. AI 활용, 사실 확인, 사람과 AI 역할 나누기.',
    css='''
.ai{width:70%;background:#1f2330;color:#fff;border:3px solid var(--ink);box-shadow:4px 4px 0 var(--blue);padding:8px;text-align:center;font-size:13px}
.cds{display:flex;flex-direction:column;gap:7px;width:94%;margin-top:12px}
.cd{position:relative;background:#fff;border:2px solid var(--ink);padding:5px 8px;font-size:12px}
.cd::before{content:"사실?";position:absolute;right:6px;top:5px;font-size:10px;color:var(--grey)}
.cd.ok::before,.cd.no::before{content:""}
.cd.ok{border-color:var(--green)}.cd.no{border-color:var(--orange);border-style:dashed}
.src{display:block;font-style:normal;font-size:10px;color:#5a6172}
''',
    stage=f'''
<div class="col">
  <div class="ai hidden" id="ai">AI 에이전트 · "배달을 시작하면" 가정 목록</div>
  <div class="cds">{chtml}</div>
  <div class="box gold hidden" id="tl" style="width:86%;margin-top:12px">AI가 뽑은 6개 → <b>사실 2 · 가정 4</b></div>
  <div class="rule hidden" id="rule">한 줄 규칙 · <b>뽑는 건 AI, 확인은 사람</b></div>
</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='카페에서 배달을 시작할지 고민 중이에요. 이번엔 AI 에이전트와 함께 해 볼게요.'),
        dict(who='sia', face='sia_explain', show=['ai'], text='AI한테 "배달을 시작하면 우리가 기대는 가정을 다 적어 줘"라고 했어요.'),
        dict(who='sia', face='sia_joy', show=[i for i, *_ in cards], text='와, 순식간에 여섯 개! 다 그럴듯해요.'),
        dict(who='moa', face='moa_think', show=['c1s', 'c2s'], cls=[['c1', 'ok'], ['c2', 'ok']], text='하나씩 확인해 볼게. 이 두 개는 주문 데이터랑 견적서로 확인됐어.'),
        dict(who='moa', face='moa_explain', fx=['shake'], show=['c3s', 'c4s', 'c5s', 'c6s'], cls=[[i, 'no'] for i in ('c3', 'c4', 'c5', 'c6')],
             text='나머지는 근거가 없거나, 확인해 보니 틀렸어. AI는 가정도 사실처럼 말하거든.'),
        dict(who='haru', face='haru_ok', counter='사실 2 · 가정 4', show=['tl', 'rule'], text='AI는 많이 뽑는 데 강하고, 확인은 사람 몫이에요. 그 확인이 이 수업의 과제예요.'),
    ]))

# ------------------------------------------------------------ 16 언제 쓰나
EPISODES.append(dict(
    file='16_when_to_use.html', title='꼭지 16. 언제 쓰고 언제 쓰지 않나', part=P4, h=540,
    sub='제1원리 사고는 느리고 힘들다. 작고 일상적인 일은 따라 하고, 막혔거나 많이 걸린 문제에 아껴 쓴다.',
    search='작은 일은 따라 하기, 큰 결정은 따져 보기로 기우는 저울과 제1원리 사고의 세 가지 함정을 보여 주는 픽셀풍 애니메이션. 사용 시점, 한계, 주의점.',
    extra_faces=['sia_joy', 'moa_proud'],
    css='''
#sc{position:relative;height:250px}
#beam{position:absolute;left:8%;right:8%;top:70px;height:8px;background:var(--ink);transform-origin:50% 50%}
#post{position:absolute;left:50%;top:74px;width:0;height:0;margin-left:-26px;border-left:26px solid transparent;border-right:26px solid transparent;border-bottom:110px solid #c9cfdd}
.pan{position:absolute;top:10px;width:46%;display:flex;flex-direction:column;align-items:center;gap:4px}
.pan img{width:52px;height:52px;border:3px solid var(--ink);background:#fff}
.pan .chip{font-size:11px;text-align:center}
#pl{left:-8%}#pr{right:-8%}
.pits{display:flex;flex-direction:column;gap:6px;width:92%;margin-top:6px}
.pits .chip{font-size:12px}
''',
    stage='''
<div id="sc">
  <div id="post"></div>
  <div id="beam" class="mv">
    <div class="pan hidden" id="pl" style="top:-92px"><img data-face="sia_joy" alt="시아"><div class="chip">작은 일 · 점심 메뉴 → 따라 하기</div></div>
    <div class="pan hidden" id="pr" style="top:-92px"><img data-face="moa_proud" alt="모아"><div class="chip fact">큰 일 · 사업 확장 → 따져 보기</div></div>
  </div>
</div>
<div class="col">
  <div class="lbl hidden" id="ph">조심할 함정 세 가지</div>
  <div class="pits">
    <div class="chip asm hidden" id="t1">① 이름만 제1원리 — 정해 둔 결론을 그럴듯하게 포장</div>
    <div class="chip asm hidden" id="t2">② 바닥 사실도 바뀐다 — 가격·법·취향, 확인한 날짜를 붙인다</div>
    <div class="chip asm hidden" id="t3">③ 오래된 방식의 숨은 이유 — 없애기 전에 "없으면 무엇이 깨지나?"</div>
  </div>
  <div class="rule hidden" id="rule">한 줄 규칙 · 작은 일은 따라 하고, <b>막혔거나 많이 걸린 문제에 아껴 쓴다</b></div>
</div>
''',
    steps=[
        dict(who='haru', face='haru_guide', text='제1원리 사고는 느리고 힘들어요. 모든 결정에 쓰면 하루가 모자라요.'),
        dict(who='sia', face='sia_joy', show=['pl'], style=[['beam', 'transform:rotate(-8deg)']], text='점심 메뉴는 그냥 인기 메뉴 따라 고를래요. 이건 따라 하는 게 맞죠?'),
        dict(who='moa', face='moa_proud', show=['pr'], style=[['beam', 'transform:rotate(12deg)']], text='맞아. 하지만 사업 확장처럼 크고 되돌리기 어려운 일은 따져 봐야 해.'),
        dict(who='haru', face='haru_explain', show=['ph', 't1', 't2', 't3'], text='따져 볼 때도 함정이 세 가지 있어요. 이것만 조심하면 돼요.'),
        dict(who='haru', face='haru_ok', show=['rule'], text='막혔을 때, 결정이 클 때, 다들 이유도 모르고 똑같이 할 때. 그때 꺼내 쓰는 도구예요.'),
    ]))
