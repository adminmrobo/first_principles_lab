**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# first_principles_lab

[![AI와 함께 키우는 사고력 — 애니메이션 목록](assets/cover.webp)](https://adminmrobo.github.io/first_principles_lab/)

AI와 함께 키우는 사고력 — 따라 하기에서 다시 짓기로

남의 답을 따라 하면 그 답에 깔린 가정까지 함께 따라온다. 확인된 사실까지 내려가서 거기서부터 답을 다시 세운다.

- 사이트: https://adminmrobo.github.io/first_principles_lab/

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/first_principles_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/first_principles_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/first_principles_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/first_principles_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/first_principles_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/first_principles_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/first_principles_lab/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

# first_principles_lab

[![Growing your thinking skills with AI — Animation index](assets/cover.webp)](https://adminmrobo.github.io/first_principles_lab/index.en.html)

Growing your thinking skills with AI — From following to rebuilding

If you copy someone else's answer, the assumptions beneath it come along too. Go down to the confirmed facts, and rebuild the answer from there.

- Site: https://adminmrobo.github.io/first_principles_lab/index.en.html

## Languages

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: when you first visit a Korean page, if your browser language is a supported one, it switches to that language edition. If you come in via a translated address, it opens as-is.
- Append `?lang=en` to the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Languages | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/first_principles_lab/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/first_principles_lab/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/first_principles_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/first_principles_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/first_principles_lab/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/first_principles_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/first_principles_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Documents

- [본문_초고.md](./본문_초고.md) — 본문 초고 v0.2 (16꼭지 + 부록 A·B·C + 참고문헌, 꼭지마다 'AI와 함께 해 보기')
- [제1원리_사고_기획안.md](./제1원리_사고_기획안.md) — 콘텐츠 기획안 (풀버전, v0.6)

## Animations (HTML)

- [index.html](./index.en.html) — Site home (animation index + links to documents)
- [anim/](./anim/) — Full map + chapters 1–16, 17 animations
- Characters on stage (Haru, Sia, Moa) with speech bubbles, part colors (Part 1 orange, Part 2 blue, Part 3 green, Part 4 purple), and play, pause, previous, and next buttons
- Index thumbnails: Haru, Sia, Moa, Doctor, Fruit fly, AbaBot, X1, X2, X3 each perform actions related to their chapter
- Art: expressions and poses from [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/)

## How it's made

```
python3 tools/sprites.py <fruitfly-lab-expressions 경로>   # 동작 그림 → sprites.json, thumbs.json
python3 tools/gen.py                                      # 장면 정의(episodes.py) → anim/*.html 17편
python3 tools/idx.py                                      # 목록 → anim/index.html, index.html
```

The README cover (`assets/cover.webp`) is a capture of the site's home screen. The pixel-breakage correction (px-fix v1) lives in `tools/px_fix.html` and is applied automatically during generation.

## Uses

- First two weeks of the course "AI Agents for Business Problem Solving" (problem-definition unit)
- Introductory lecture for 'Generative AI business strategy for emerging markets'
- Lab explainer page (plain edition)

---

Written by Ahn Sangsun (CEO, M-Robo Inc.)

---

<a id="zh"></a>

# first_principles_lab

[![与AI一起培养思考力 —— 动画目录](assets/cover.webp)](https://adminmrobo.github.io/first_principles_lab/index.zh.html)

与AI一起培养思考力 —— 从照着做到重新构建

照搬别人的答案，也会一并照搬那个答案背后的假设。下探到确认的事实，再从那里重新搭建答案。

- 网站: https://adminmrobo.github.io/first_principles_lab/index.zh.html

## 语言

本系列有韩文原版和6个外文版本可供阅读。

- 选择方法: 在页面最上方菜单的🌐语言选择框，或右下角的🌐横幅中选择。所选语言会被浏览器记住。
- 自动切换: 首次进入韩文页面时，若浏览器语言为受支持语言，则会切换到该语言版。通过译文地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/first_principles_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/first_principles_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/first_principles_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/first_principles_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/first_principles_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/first_principles_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/first_principles_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 文档

- [본문_초고.md](./본문_초고.md) — 본문 초고 v0.2 (16꼭지 + 부록 A·B·C + 참고문헌, 꼭지마다 'AI와 함께 해 보기')
- [제1원리_사고_기획안.md](./제1원리_사고_기획안.md) — 콘텐츠 기획안 (풀버전, v0.6)

## 动画（HTML）

- [index.html](./index.zh.html) — 网站首页（动画目录 + 文档快捷入口）
- [anim/](./anim/) — 整体地图 + 第1~16节，共17部
- 舞台上的人物（小夏·西娅·茉雅）与对话框，按部区分的颜色（第一部橙色·第二部蓝色·第三部绿色·第四部紫色），播放·暂停·上一个·下一个按钮
- 目录中的缩略图：小夏·西娅·茉雅·博士·果蝇·算盘宝·X1·X2·X3做出与各节相关的动作
- 插图：来自 [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/) 的表情与动作图

## 制作方法

```
python3 tools/sprites.py <fruitfly-lab-expressions 경로>   # 동작 그림 → sprites.json, thumbs.json
python3 tools/gen.py                                      # 장면 정의(episodes.py) → anim/*.html 17편
python3 tools/idx.py                                      # 목록 → anim/index.html, index.html
```

README封面（`assets/cover.webp`）是网站首页的截图。图像像素失真修正（px-fix v1）放在 `tools/px_fix.html`，生成时会自动加入。

## 用途

- 《AI智能体与经营问题解决》前两周课程（问题定义单元）
- 《新兴市场生成式AI商业战略》导入讲座
- 研究室解说页面（plain版）

---

文 · Ahn Sangsun (M-Robo 公司 CEO)

---

<a id="ja"></a>

# first_principles_lab

[![AIと一緒に育てる思考力 — アニメーション一覧](assets/cover.webp)](https://adminmrobo.github.io/first_principles_lab/index.ja.html)

AIと一緒に育てる思考力 — まねすることから組み直すことへ

他人の答えをまねすると、その答えに潜んでいる仮定まで一緒についてきます。確認された事実まで降りて、そこから答えを組み立て直します。

- サイト: https://adminmrobo.github.io/first_principles_lab/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版6言語で読めます。

- 選び方：画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 見る |
|---|---|---|
| 한국어 | `index.html` | [見る](https://adminmrobo.github.io/first_principles_lab/index.html) |
| English | `index.en.html` | [見る](https://adminmrobo.github.io/first_principles_lab/index.en.html) |
| 中文 | `index.zh.html` | [見る](https://adminmrobo.github.io/first_principles_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [見る](https://adminmrobo.github.io/first_principles_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [見る](https://adminmrobo.github.io/first_principles_lab/index.uz.html) |
| Русский | `index.ru.html` | [見る](https://adminmrobo.github.io/first_principles_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [見る](https://adminmrobo.github.io/first_principles_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 文書

- [본문_초고.md](./본문_초고.md) — 본문 초고 v0.2 (16꼭지 + 부록 A·B·C + 참고문헌, 꼭지마다 'AI와 함께 해 보기')
- [제1원리_사고_기획안.md](./제1원리_사고_기획안.md) — 콘텐츠 기획안 (풀버전, v0.6)

## アニメーション（HTML）

- [index.html](./index.ja.html) — サイトの最初の画面（アニメーション一覧 + 文書へのリンク）
- [anim/](./anim/) — 全体マップ + 第1〜16話、17本
- 舞台の上の人物（ハル・シア・モア）と吹き出し、部ごとの色（第1部 オレンジ・第2部 青・第3部 緑・第4部 紫）、再生・停止・前へ・次へのボタン
- 一覧のサムネイル：ハル・シア・モア・博士・ショウジョウバエ・アバボット・X1・X2・X3が、話に関連する動きを見せる
- 絵：[fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/)の表情・動作の絵

## 作り方

```
python3 tools/sprites.py <fruitfly-lab-expressions 경로>   # 동작 그림 → sprites.json, thumbs.json
python3 tools/gen.py                                      # 장면 정의(episodes.py) → anim/*.html 17편
python3 tools/idx.py                                      # 목록 → anim/index.html, index.html
```

READMEの表紙（`assets/cover.webp`）はサイトの最初の画面を撮った絵です。絵のピクセルのにじみを補正する処理（px-fix v1）は `tools/px_fix.html` にあり、生成時に自動で組み込まれます。

## 用途

- 「AIエージェントと経営問題解決」の序盤2週分（問題定義の単元）
- 「新興市場のための生成AIビジネス戦略」導入講義
- 研究室の解説ページ（plain版）

---

文 · アン・サンソン（(株)M-Robo 代表）

---

<a id="uz"></a>

# first_principles_lab

[![Sun'iy intellekt bilan tafakkurni o'stirish — animatsiyalar ro'yxati](assets/cover.webp)](https://adminmrobo.github.io/first_principles_lab/index.uz.html)

Sun'iy intellekt bilan tafakkurni o'stirish — taqlid qilishdan qayta qurishgacha

Boshqaning javobiga ergashsangiz, u javobdagi taxminlarni ham birga olasiz. Tasdiqlangan faktlargacha tushib, o'sha yerdan javobni qayta quring.

- Sayt: https://adminmrobo.github.io/first_principles_lab/index.uz.html

## Til

Bu seriya koreys tilidagi asl nusxa va 6 ta tarjima bilan ko'rish mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlovchidan yoki o'ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o'tish: koreys tilidagi sahifaga birinchi marta kirganingizda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, shu tildagi nusxaga o'tadi. Tarjima manzili bilan kirsangiz, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Til fayllari `nom.til_kodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/first_principles_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/first_principles_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/first_principles_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/first_principles_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/first_principles_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/first_principles_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/first_principles_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Hujjatlar

- [본문_초고.md](./본문_초고.md) — 본문 초고 v0.2 (16꼭지 + 부록 A·B·C + 참고문헌, 꼭지마다 'AI와 함께 해 보기')
- [제1원리_사고_기획안.md](./제1원리_사고_기획안.md) — 콘텐츠 기획안 (풀버전, v0.6)

## Animatsiyalar (HTML)

- [index.html](./index.uz.html) — sayt bosh sahifasi (animatsiyalar ro'yxati + hujjatlarga havola)
- [anim/](./anim/) — umumiy xarita + bo'lim 1~16, 17 ta animatsiya
- Sahnadagi qahramonlar (Haru·Sia·Moa) va nutq pufakchalari, qism ranglari (1-qism to'q sariq, 2-qism ko'k, 3-qism yashil, 4-qism binafsha), ijro etish·to'xtatish·oldingi·keyingi tugmalari
- Ro'yxatdagi eskizlar: Haru·Sia·Moa·Doktor·Meva pashshasi·AbaBot·X1·X2·X3 bo'limga mos harakatni ko'rsatadi
- Rasmlar: [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/) dagi ifodalar va harakatlar rasmlari

## Qanday yaratiladi

```
python3 tools/sprites.py <fruitfly-lab-expressions 경로>   # 동작 그림 → sprites.json, thumbs.json
python3 tools/gen.py                                      # 장면 정의(episodes.py) → anim/*.html 17편
python3 tools/idx.py                                      # 목록 → anim/index.html, index.html
```

README muqovasi (`assets/cover.webp`) sayt bosh sahifasining suratidir. Rasm piksellarini tuzatish (px-fix v1) `tools/px_fix.html` da, yaratishda avtomatik qo'llaniladi.

## Foydalanish

- «AI agentlari bilan biznes muammolarini yechish» kursining dastlabki 2 haftalik qismi (muammoni aniqlash bo'limi)
- «Rivojlanayotgan bozorlar uchun generativ sun'iy intellekt biznes strategiyasi» kirish darsi
- Tadqiqot markazi sharhi sahifasi (oddiy variant)

---

Matn · Ahn Sangsun (M-Robo kompaniyasi rahbari)

---

<a id="ru"></a>

# first_principles_lab

[![Развитие мышления вместе с ИИ — список анимаций](assets/cover.webp)](https://adminmrobo.github.io/first_principles_lab/index.ru.html)

Развитие мышления вместе с ИИ — от повторения к пересборке

Если повторять чужой ответ, вместе с ним приходят и скрытые в нём допущения. Спускаемся до подтверждённых фактов и строим ответ заново с них.

- Сайт: https://adminmrobo.github.io/first_principles_lab/index.ru.html

## Язык

Этот курс доступен на корейском языке (оригинал) и в 6 переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на версию этого языка. Если вы открыли адрес переводной версии, она откроется как есть.
- Можно добавить к адресу `?lang=en` (например), чтобы сразу открыть нужный язык.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/first_principles_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/first_principles_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/first_principles_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/first_principles_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/first_principles_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/first_principles_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/first_principles_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Документы

- [본문_초고.md](./본문_초고.md) — 본문 초고 v0.2 (16꼭지 + 부록 A·B·C + 참고문헌, 꼭지마다 'AI와 함께 해 보기')
- [제1원리_사고_기획안.md](./제1원리_사고_기획안.md) — 콘텐츠 기획안 (풀버전, v0.6)

## Анимации (HTML)

- [index.html](./index.ru.html) — первая страница сайта (список анимаций + ссылки на документы)
- [anim/](./anim/) — общая карта + главы 1–16, 17 анимаций
- Персонажи на сцене (Хару, Сия, Моа) и реплики, цвета по частям (Часть 1 оранжевый, Часть 2 синий, Часть 3 зелёный, Часть 4 фиолетовый), кнопки воспроизведения, паузы, назад и вперёд
- Миниатюры в списке: Хару, Сия, Моа, Доктор, Дрозофила, АбаБот, X1, X2, X3 показывают действия, связанные с главой
- Рисунки: выражения и позы из [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/)

## Как сделано

```
python3 tools/sprites.py <fruitfly-lab-expressions 경로>   # 동작 그림 → sprites.json, thumbs.json
python3 tools/gen.py                                      # 장면 정의(episodes.py) → anim/*.html 17편
python3 tools/idx.py                                      # 목록 → anim/index.html, index.html
```

Обложка README (`assets/cover.webp`) — снимок первой страницы сайта. Исправление пиксельных артефактов (px-fix v1) лежит в `tools/px_fix.html` и применяется автоматически при генерации.

## Применение

- «Решение управленческих задач с ИИ-агентами»: материал первых двух недель (раздел постановки проблемы)
- Вводная лекция «Генеративный ИИ в бизнес-стратегии для развивающихся рынков»
- Разъяснительная страница лаборатории (plain-версия)

---

Текст · Ан Сансун (генеральный директор M-Robo)

---

<a id="vi"></a>

# first_principles_lab

[![Nuôi dưỡng tư duy cùng AI — Tuyển tập hoạt hình](assets/cover.webp)](https://adminmrobo.github.io/first_principles_lab/index.vi.html)

Nuôi dưỡng tư duy cùng AI — Từ làm theo đến dựng lại

Nếu làm theo đáp án của người khác, bạn cũng kéo theo cả những giả định nằm bên dưới đáp án đó. Hãy đi xuống tận sự thật đã được xác nhận rồi dựng lại đáp án từ đó.

- Trang web: https://adminmrobo.github.io/first_principles_lab/index.vi.html

## Ngôn ngữ

Bộ sách này có bản gốc tiếng Hàn và 6 bản tiếng nước ngoài.

- Cách chọn: chọn ở ô 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/first_principles_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/first_principles_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/first_principles_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/first_principles_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/first_principles_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/first_principles_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/first_principles_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tài liệu

- [본문_초고.md](./본문_초고.md) — 본문 초고 v0.2 (16꼭지 + 부록 A·B·C + 참고문헌, 꼭지마다 'AI와 함께 해 보기')
- [제1원리_사고_기획안.md](./제1원리_사고_기획안.md) — 콘텐츠 기획안 (풀버전, v0.6)

## Hoạt hình (HTML)

- [index.html](./index.vi.html) — Trang đầu của trang web (danh sách hoạt hình + lối tắt tài liệu)
- [anim/](./anim/) — Bản đồ toàn bộ + Chương 1~16, 17 hoạt hình
- Nhân vật trên sân khấu (Haru·Sia·Moa) và bong bóng thoại, màu theo phần (Phần 1 cam·Phần 2 xanh dương·Phần 3 xanh lục·Phần 4 tím), các nút phát·dừng·trước·sau
- Ảnh thu nhỏ trong danh sách: Haru·Tiến sĩ·Ruồi giấm·AbaBot·X1·X2·X3 đều thể hiện hành động liên quan đến chương
- Hình vẽ: biểu cảm và hành động từ [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/)

## Cách làm

```
python3 tools/sprites.py <fruitfly-lab-expressions 경로>   # 동작 그림 → sprites.json, thumbs.json
python3 tools/gen.py                                      # 장면 정의(episodes.py) → anim/*.html 17편
python3 tools/idx.py                                      # 목록 → anim/index.html, index.html
```

Ảnh bìa README (`assets/cover.webp`) là ảnh chụp màn hình đầu trang web. Bản sửa lỗi vỡ pixel (px-fix v1) nằm ở `tools/px_fix.html` và được tự động áp dụng khi tạo ảnh.

## Mục đích sử dụng

- Khoảng 2 tuần đầu của 「AI Agent và giải quyết vấn đề kinh doanh」 (đơn vị xác định vấn đề)
- Bài giới thiệu của học phần 'Chiến lược kinh doanh AI tạo sinh cho thị trường mới nổi'
- Trang giải thích cho phòng nghiên cứu (bản plain)

---

Viết bởi · Ahn Sangsun (Giám đốc điều hành M-Robo)
