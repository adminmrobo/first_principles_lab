# first_principles_lab

[![AI와 함께 키우는 사고력 — 애니메이션 목록](assets/cover.webp)](https://adminmrobo.github.io/first_principles_lab/)

AI와 함께 키우는 사고력 — 따라 하기에서 다시 짓기로

남의 답을 따라 하면 그 답에 깔린 가정까지 함께 따라온다. 확인된 사실까지 내려가서 거기서부터 답을 다시 세운다.

- 사이트: https://adminmrobo.github.io/first_principles_lab/

## 문서

- [본문_초고.md](./본문_초고.md) — 본문 초고 v0.2 (16꼭지 + 부록 A·B·C + 참고문헌, 꼭지마다 'AI와 함께 해 보기')
- [제1원리_사고_기획안.md](./제1원리_사고_기획안.md) — 콘텐츠 기획안 (풀버전, v0.6)

## 애니메이션 (HTML)

- [index.html](./index.html) — 사이트 첫 화면 (애니메이션 목록 + 문서 바로가기)
- [anim/](./anim/) — 전체 지도 + 꼭지 1~16, 17편
- 무대 위 인물(하루·시아·모아)과 말풍선, 부별 색(1부 주황·2부 파랑·3부 초록·4부 보라), 재생·멈춤·이전·다음 버튼
- 목록의 썸네일: 하루·시아·모아·박사·초파리·주판봇·X1·X2·X3가 꼭지와 관련된 동작을 보여 줌
- 그림: [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/)의 표정·동작 그림

## 만드는 방법

```
python3 tools/sprites.py <fruitfly-lab-expressions 경로>   # 동작 그림 → sprites.json, thumbs.json
python3 tools/gen.py                                      # 장면 정의(episodes.py) → anim/*.html 17편
python3 tools/idx.py                                      # 목록 → anim/index.html, index.html
```

README 표지(`assets/cover.webp`)는 사이트 첫 화면을 찍은 그림이다. 그림 픽셀 깨짐 보정(px-fix v1)은 `tools/px_fix.html`에 두고 생성할 때 자동으로 넣는다.

## 용도

- 「AI에이전트와경영문제해결」 초반 2주 분량 (문제 정의 단원)
- '신흥시장을 위한 생성형 AI 비즈니스 전략' 도입 강의
- 연구실 해설 페이지 (plain판)

---

글 · 안상선 ((주)M-Robo 대표)
