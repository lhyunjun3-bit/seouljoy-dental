# 서울조이치과 홈페이지

인천 송도 서울조이치과 사이트 (블랑쉬치과 레이아웃 기반, 푸른 색감, 상단 로고·메뉴는 기존 서울조이치과 사이트와 동일).

- 접속 주소: https://lhyunjun3-bit.github.io/seouljoy-dental/

## 페이지 (14개)
메인 · 의료진 소개 · 진료시간 · 진료과목 · 둘러보기 · 찾아오시는 길
진료과목 세부 8개: 신경치료(endo) · 충치치료(cavity) · 임플란트(implant) · 심미보철(prosthetic) · 치주치료(perio) · 소아치과(kids) · 사랑니 발치(wisdom) · 턱관절 치료(tmj)

## 수정하는 법
| 바꿀 것 | 고칠 곳 |
|---|---|
| 메인 본문 | `src/home.html` |
| 상단 메뉴·바닥글·세부 페이지 글 | `tools/build.py` |
| 디자인 | `css/style.css` |

고친 뒤 `python tools/build.py` 를 실행하면 모든 .html 과 sitemap.xml 이 다시 만들어집니다.
그다음 main 브랜치에 올리면 GitHub Pages에 1~2분 안에 반영됩니다. (.html 파일을 직접 고치면 다음 빌드 때 덮어써집니다.)
