# 표정 라이브러리(fruitfly-lab-expressions)의 동작 그림을 줄여 sprites.json / thumbs.json으로 만든다.
# 사용: python3 sprites.py <fruitfly-lab-expressions 경로>
from PIL import Image
import base64, io, json, os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/adminmrobo/fruitfly-lab-expressions'
B = os.path.join(SRC, 'images', 'motions')
HERE = os.path.dirname(os.path.abspath(__file__))
POSES = {  # 무대 위 인물 자세: (캐릭터, 동작, 시작 프레임, 끝 프레임)
 'haru_idle': ('haru', 'A1', 1, 4), 'haru_walk': ('haru', 'A1', 5, 8), 'haru_win': ('haru', 'A4', 1, 4),
 'sia_idle': ('sia', 'S1', 1, 4), 'sia_sad': ('sia', 'S15', 5, 8), 'sia_clap': ('sia', 'S14', 5, 8), 'sia_cheer': ('sia', 'S15', 1, 4), 'sia_doubt': ('sia', 'S13', 5, 8),
 'moa_idle': ('moa', 'M1', 1, 4), 'moa_point': ('moa', 'M12', 1, 4), 'moa_cheer': ('moa', 'M15', 1, 4), 'moa_clap': ('moa', 'M14', 5, 8),
}
THUMBS = {  # 목록 썸네일: 파일 → (캐릭터, 동작, 시작, 끝, 이름표)
 '00_map.html': ('haru', 'A1', 5, 8, '하루'),
 '01_copy_vs_reason.html': ('sia', 'S1', 5, 8, '시아'),
 '02_first_principle.html': ('doctor', 'D1', 1, 4, '박사'),
 '03_fact_vs_assumption.html': ('moa', 'M12', 1, 4, '모아'),
 '04_five_whys.html': ('fruitfly', 'F3', 5, 8, '초파리'),
 '05_socratic.html': ('fruitfly', 'F5', 1, 8, '초파리'),
 '06_issue_tree.html': ('doctor', 'D5', 1, 8, '박사'),
 '07_fermi.html': ('jupanbot', 'R1', 5, 8, '주판봇'),
 '08_real_goal.html': ('haru', 'A2', 5, 8, '하루'),
 '09_inherited_limits.html': ('x1', 'X1A', 1, 4, 'X1'),
 '10_minimum.html': ('sia', 'S5', 1, 8, '시아'),
 '11_premortem.html': ('jupanbot', 'R2', 5, 8, '주판봇'),
 '12_rebuild.html': ('moa', 'M6', 1, 8, '모아'),
 '13_explain_simply.html': ('x2', 'X2A', 5, 8, 'X2'),
 '14_small_test.html': ('fruitfly', 'F6', 1, 8, '초파리'),
 '15_ai_agent.html': ('jupanbot', 'R5', 1, 8, '주판봇'),
 '16_when_to_use.html': ('x3', 'X3A', 5, 8, 'X3'),
}
def enc(im, q):
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q); return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
out = {}
for k, (c, m, a, z) in POSES.items():
    out[k] = [enc((lambda im: im.resize((round(im.width*.5), round(im.height*.5)), Image.NEAREST))(Image.open(f'{B}/{c}/{m}_f{f:02d}.webp').convert('RGBA')), 90) for f in range(a, z+1)]
json.dump(out, open(os.path.join(HERE, 'sprites.json'), 'w'))
th = {}
for k, (c, m, a, z, nm) in THUMBS.items():
    frs = []
    for f in range(a, z+1):
        im = Image.open(f'{B}/{c}/{m}_f{f:02d}.webp').convert('RGBA')
        r = 92 / im.height; im = im.resize((round(im.width*r), 92), Image.LANCZOS)
        frs.append(enc(im, 82))
    th[k] = {'name': nm, 'frames': frs}
json.dump(th, open(os.path.join(HERE, 'thumbs.json'), 'w'), ensure_ascii=False)
print('sprites', sum(len(x) for v in out.values() for x in v)//1024, 'KB / thumbs', sum(len(x) for v in th.values() for x in v['frames'])//1024, 'KB')
