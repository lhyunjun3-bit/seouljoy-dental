# 서울조이치과 사이트 생성기
# 사용: python tools/build.py  (사이트 폴더에서 실행)
# - 공통 머리말(원래 사이트 로고·메뉴)과 바닥글을 모든 페이지에 씌운다
# - 메인 본문: src/home.html / 세부 페이지 내용: 아래 T, *_page()
import json, os, html, datetime, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://lhyunjun3-bit.github.io/seouljoy-dental/'
TEL = '032-834-2870'
TODAY = datetime.date.today().isoformat()


def ver(path):
    # 파일 내용이 바뀌면 주소(?v=)도 바뀌어 브라우저가 예전 파일을 쓰지 않게 한다
    with open(os.path.join(ROOT, path), 'rb') as fh:
        return path + '?v=' + hashlib.md5(fh.read()).hexdigest()[:8]

TREATS = [  # (파일, 이름, 한 줄 설명)
    ('endo', '신경치료', '내 치아를 살리는 근관치료'),
    ('cavity', '충치치료', '덜 깎는 단계별 치료'),
    ('implant', '임플란트', 'CT 진단 · 가이드 수술'),
    ('prosthetic', '심미보철', '크라운 · 인레이 · 앞니 보철'),
    ('perio', '치주치료', '잇몸 · 스케일링 · 정기관리'),
    ('kids', '소아치과', '아이 눈높이 진료 · 예방'),
    ('wisdom', '사랑니 발치', 'CT로 신경 확인 후 발치'),
    ('tmj', '턱관절 치료', '턱 통증 · 소리 · 이갈이'),
]

ICON = {
    'doctor': '<svg width="17" height="17" viewBox="0 0 24 24"><circle cx="12" cy="7.5" r="4.2"/><path d="M3.5 21c.8-4.6 4.2-7 8.5-7s7.7 2.4 8.5 7z"/></svg>',
    'clock': '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>',
    'list': '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke-width="2"><rect x="4" y="3.5" width="16" height="17" rx="1.5"/><path d="M8 8.5h8M8 12h8M8 15.5h5"/></svg>',
    'eye': '<svg width="17" height="17" viewBox="0 0 24 24"><path d="M12 5C6.5 5 2.7 9.6 1.5 12c1.2 2.4 5 7 10.5 7s9.3-4.6 10.5-7C21.3 9.6 17.5 5 12 5zm0 11.2A4.2 4.2 0 1 1 12 7.8a4.2 4.2 0 0 1 0 8.4zm0-6.4a2.2 2.2 0 1 0 0 4.4 2.2 2.2 0 0 0 0-4.4z"/></svg>',
    'pin': '<svg width="17" height="17" viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.6A2.6 2.6 0 1 1 12 6.4a2.6 2.6 0 0 1 0 5.2z"/></svg>',
}

NAV = [('doctor', 'doctor.html', '의료진 소개'), ('clock', 'hours.html', '진료시간'),
       ('list', 'treatments.html', '진료과목'), ('eye', 'tour.html', '둘러보기'),
       ('pin', 'location.html', '찾아오시는 길')]


# 상단 메뉴 (블랑쉬식: 로고 가운데 위, 메뉴 아래 한 줄, 오른쪽 알약 버튼)
TOPNAV = [('index.html', '홈'), ('doctor.html', '병원 소개'), ('treatments.html', '진료 과목'),
          ('hours.html', '진료 시간'), ('tour.html', '둘러보기'), ('location.html', '오시는 길')]


def header(active):
    items = []
    treat_files = [t[0] + '.html' for t in TREATS]
    for href, label in TOPNAV:
        on = ' class="on"' if href == active or (href == 'treatments.html' and active in treat_files) else ''
        sub = ''
        if href == 'treatments.html':
            sub = '<div class="sub">' + ''.join(f'<a href="{f}.html">{n}</a>' for f, n, _ in TREATS) + '</div>'
        items.append(f'<li><a href="{href}"{on}>{label}</a>{sub}</li>')
    return f'''<header class="hd" id="top">
  <a class="hd__logo" href="index.html"><img src="img/logo-top.png" width="251" height="44" alt="서울조이치과 SEOUL JOY DENTAL CLINIC"></a>
  <nav class="hd__nav" aria-label="주요 메뉴"><ul>{''.join(items)}</ul></nav>
  <a class="hd__cta" href="tel:{TEL}"><svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>상담 예약</a>
  <button class="hd__menu" aria-label="메뉴 열기" aria-expanded="false"><span></span><span></span></button>
</header>'''


FOOTER = f'''<footer class="ft">
  <img class="ft__logo" src="img/logo.png" alt="서울조이치과 SEOUL JOY DENTAL CLINIC" width="337" height="59" loading="lazy">
  <nav class="ft__nav" aria-label="바닥 메뉴">{''.join(f'<a href="{h}">{l}</a>' for _, h, l in NAV)}</nav>
  <p>상호명 서울조이치과의원 <span>|</span> 대표 이경은 <span>|</span> 사업자등록번호 707-07-02942</p>
  <p>인천광역시 연수구 해돋이로151번길 4 인피니티타워 603호</p>
  <p>대표전화 <a href="tel:{TEL}">{TEL}</a> <span>|</span> 팩스 032-834-2890</p>
  <p class="ft__c">© 2026 Seoul Joy Dental Clinic. All rights reserved.</p>
</footer>
<a class="quick" href="tel:{TEL}" aria-label="전화 상담"><span class="quick__plus">+</span><span class="quick__t">전화상담</span></a>
<a class="bar" href="tel:{TEL}">상담 예약하기 <span aria-hidden="true">⌃</span></a>'''

DENTIST = {
    "@context": "https://schema.org", "@type": "Dentist", "@id": BASE + "#dentist",
    "name": "서울조이치과의원", "alternateName": "Seoul Joy Dental Clinic", "url": BASE,
    "image": BASE + "img/og.jpg", "logo": BASE + "img/logo-top.png",
    "telephone": "+82-32-834-2870", "faxNumber": "+82-32-834-2890",
    "address": {"@type": "PostalAddress", "streetAddress": "해돋이로151번길 4 인피니티타워 603호",
                "addressLocality": "연수구", "addressRegion": "인천광역시", "addressCountry": "KR"},
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Thursday", "Friday"], "opens": "10:00", "closes": "19:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Wednesday", "opens": "14:00", "closes": "21:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday", "Sunday"], "opens": "10:00", "closes": "14:00"}],
    "medicalSpecialty": "Dentistry",
    "availableService": [{"@type": "MedicalProcedure", "name": n, "url": BASE + f + ".html"} for f, n, _ in TREATS],
    "employee": {"@type": "Person", "name": "이경은", "jobTitle": "대표원장 · 통합치의학과 전문의", "alumniOf": "서울대학교 치과대학"},
}


def page(slug, title, desc, body, jsonld=(), og_title=None):
    url = BASE if slug == 'index' else BASE + slug + '.html'
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in jsonld)
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="서울조이치과">
<meta property="og:title" content="{html.escape(og_title or title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og.jpg">
<meta name="theme-color" content="#1f3a8a">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Prata&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="{ver('css/style.css')}">
{ld}</head>
<body>
<a class="skip" href="#main">본문으로 건너뛰기</a>
{header(slug + '.html')}
<main id="main">
{body}
</main>
{FOOTER}
<script src="{ver('js/main.js')}" defer></script>
</body>
</html>
'''


def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate([("홈", BASE)] + items)]}


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def faq_html(faqs):
    return '<div class="faq reveal">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs) + '</div>'


def sub_hero(img, en, title, crumb):
    return f'''<section class="shero">
  <img src="img/{img}" alt="" aria-hidden="true">
  <div class="shero__txt">
    <p class="shero__en">{en}</p>
    <h1>{title}</h1>
    <p class="shero__crumb"><a href="index.html">홈</a> <span>›</span> {crumb}</p>
  </div>
</section>'''


def cta():
    return f'''<section class="cta">
  <p class="pill pill--light">• RESERVATION</p>
  <h2>궁금한 점은 편하게 전화로 물어보세요</h2>
  <p>진료 예약과 상담은 전화로 안내해 드립니다.</p>
  <a class="cta__tel" href="tel:{TEL}">{TEL}</a>
  <p class="cta__h">월·목·금 10–19시 · 수 14–21시(야간) · 토·일 10–14시 · 화·공휴일 휴진</p>
</section>'''


# ------------------------------------------------------------------ 진료과목 세부 내용
T = {
 'endo': dict(
   img='interior-7.webp', en='ROOT CANAL TREATMENT', h='신경치료', josa='가',
   title='송도 신경치료 | 서울조이치과 · 근관치료',
   desc='송도 서울조이치과 신경치료(근관치료). 통합치의학과 전문의가 원칙대로 꼼꼼하게 치료해 자연치아를 최대한 오래 쓰도록 돕습니다. 수요일 야간·주말 진료.',
   lead='충치가 깊어져 치아 속 신경까지 염증이 생기면, 뽑기 전에 먼저 신경치료로 내 치아를 살릴 수 있는지 확인합니다.',
   signs=['찬 것·뜨거운 것에 시린 느낌이 오래 남아요', '가만히 있어도 욱신거리거나 밤에 더 아파요', '씹을 때 특정 치아가 아파요', '잇몸에 고름 주머니(뾰루지)가 생겼어요', '예전에 신경치료한 치아가 다시 아파요'],
   steps=[('진단', '엑스레이·CT로 염증 범위와 뿌리 모양을 확인합니다.'), ('마취·격리', '충분히 마취하고, 침이 들어가지 않도록 치아를 격리합니다.'), ('세척·소독', '감염된 신경을 제거하고 뿌리 속 관을 깨끗이 소독합니다.'), ('충전', '소독한 관을 빈틈없이 채워 다시 세균이 들어오지 않게 막습니다.'), ('보철', '약해진 치아를 크라운으로 덮어 깨지지 않게 보호합니다.')],
   points=[('원칙대로, 꼼꼼하게', '신경치료의 결과는 뿌리 속을 얼마나 깨끗이 소독하느냐에 달려 있습니다. 시간을 아끼지 않고 단계를 지킵니다.'), ('자연치아 먼저', '살릴 수 있는 치아는 먼저 살립니다. 발치·임플란트는 그다음 선택지입니다.'), ('통증 관리', '충분한 마취와 진행 상황 설명으로 긴장을 덜어드립니다.')],
   faqs=[('신경치료는 몇 번 받아야 하나요?', '염증 정도와 뿌리 개수에 따라 다르지만 보통 2~4회 정도 내원합니다. 첫 진료 때 예상 횟수를 안내해 드립니다.'), ('신경치료 후 꼭 크라운을 해야 하나요?', '신경치료한 치아는 잘 깨질 수 있어, 대부분 크라운으로 보호하는 것을 권합니다. 앞니 등 일부는 예외가 있습니다.'), ('치료 중에 아픈가요?', '마취 후 진행하므로 대부분 크게 불편하지 않습니다. 치료 후 며칠은 씹을 때 뻐근할 수 있습니다.')]),
 'cavity': dict(
   img='interior-6.webp', en='CAVITY TREATMENT', h='충치치료', josa='가',
   title='송도 충치치료 | 서울조이치과 · 레진 · 인레이',
   desc='송도 서울조이치과 충치치료. 구강카메라로 충치를 함께 보며 범위를 정하고, 레진·인레이·크라운 중 꼭 필요한 만큼만 치료합니다.',
   lead='충치는 작을 때 치료할수록 덜 깎고, 시간과 비용도 줄어듭니다. 크기와 위치에 맞는 방법을 함께 정합니다.',
   signs=['단 것을 먹으면 시큰해요', '치아에 검은 점이나 구멍이 보여요', '음식이 자꾸 한 곳에 끼어요', '예전에 때운 곳 주변이 변색됐어요', '정기검진을 1년 넘게 못 받았어요'],
   steps=[('검진', '구강카메라·엑스레이로 충치 위치와 깊이를 확인하고 화면으로 보여드립니다.'), ('방법 결정', '작으면 레진, 넓으면 인레이, 많이 약해졌으면 크라운을 권합니다.'), ('치료', '썩은 부분만 정확히 제거하고 치아와 잘 맞게 채웁니다.'), ('교합 확인', '씹을 때 높거나 걸리는 곳이 없는지 확인하고 다듬습니다.')],
   points=[('보여드리고 결정', '구강카메라 화면으로 충치를 직접 보시고, 방법을 함께 고릅니다.'), ('필요한 만큼만', '과잉진료 없이 지금 꼭 필요한 치료부터 권합니다.'), ('구강스캐너', '인레이·크라운 본뜨기를 디지털 스캔으로 편하게 진행합니다.')],
   faqs=[('레진과 인레이는 어떻게 다른가요?', '레진은 작은 충치를 당일 바로 채우는 방법이고, 인레이는 범위가 넓을 때 본을 떠서 만든 조각을 붙이는 방법입니다.'), ('충치가 아프지 않은데도 치료해야 하나요?', '초기 충치는 통증이 없는 경우가 많습니다. 작을 때 치료하면 덜 깎고 신경치료까지 가는 것을 막을 수 있습니다.'), ('하루에 여러 개 치료할 수 있나요?', '가능합니다. 개수와 위치, 컨디션을 보고 한 번에 할 범위를 상의해 정합니다.')]),
 'implant': dict(
   img='interior-8.webp', en='IMPLANT', h='임플란트', josa='가',
   title='송도 임플란트 | 서울조이치과 · CT 진단 · 가이드 임플란트',
   desc='송도 서울조이치과 임플란트. CT로 뼈 상태를 확인하고 가이드 임플란트로 계획한 위치에 식립합니다. 골유착 측정기로 안정도를 확인한 뒤 보철을 올립니다.',
   lead='빠진 치아를 오래 비워두면 옆 치아가 기울고 잇몸뼈가 줄어듭니다. 정확한 진단과 계획으로 안정적인 임플란트를 만듭니다.',
   signs=['치아를 뽑았거나 뽑아야 한다고 들었어요', '빠진 자리를 오래 비워두었어요', '브릿지·틀니가 불편해요', '양옆 치아를 깎고 싶지 않아요'],
   steps=[('CT 진단', 'CT로 잇몸뼈 높이·두께와 신경 위치를 3차원으로 확인합니다.'), ('수술 계획', '스캔 데이터로 식립 위치·각도·깊이를 미리 계획합니다.'), ('가이드 수술', '계획대로 만든 가이드를 따라 정확하게 식립합니다.'), ('골유착 확인', '뼈와 붙는 기간을 기다린 뒤, 측정기로 안정도를 수치로 확인합니다.'), ('보철 완성', '구강스캐너로 본을 떠 잘 맞는 크라운을 올립니다.')],
   points=[('계획한 대로 정확하게', '가이드 임플란트로 계획한 위치에 식립해 수술 시간과 부담을 줄입니다.'), ('숫자로 확인', '골유착 측정기로 안정도를 확인한 뒤 다음 단계로 넘어갑니다.'), ('끝까지 관리', '식립 후 정기검진으로 잇몸과 교합을 꾸준히 점검합니다.')],
   faqs=[('임플란트 기간은 얼마나 걸리나요?', '뼈 상태에 따라 다르지만 보통 식립 후 2~4개월 정도 기다린 뒤 보철을 올립니다. 뼈이식이 필요하면 더 걸릴 수 있습니다.'), ('뼈가 부족하다고 들었는데 가능할까요?', 'CT로 뼈 양을 확인한 뒤, 필요하면 뼈이식을 함께 계획합니다.'), ('당뇨나 혈압약을 먹고 있어도 되나요?', '조절이 잘 되고 있다면 대부분 가능합니다. 복용 약과 지병을 미리 알려주시면 안전하게 계획합니다.')]),
 'prosthetic': dict(
   img='interior-3.webp', en='AESTHETIC PROSTHETICS', h='심미보철', josa='이',
   title='송도 심미보철 | 서울조이치과 · 크라운 · 앞니 보철',
   desc='송도 서울조이치과 심미보철. 깨지거나 변색된 치아, 오래된 보철을 크라운·인레이로 자연스럽게 회복합니다. 예쁘게 웃고 맛있게 씹을 수 있도록.',
   lead='보철은 모양만 예뻐서는 오래가지 않습니다. 잘 씹히고, 잇몸과 잘 맞고, 자연스러워 보이도록 함께 맞춥니다.',
   signs=['앞니가 깨지거나 변색됐어요', '오래된 금속 보철이 보기 싫어요', '보철 주변 잇몸이 검게 보여요', '신경치료한 치아를 보호해야 해요', '치아 사이가 벌어져 있어요'],
   steps=[('상담', '원하시는 모양과 색, 불편한 점을 듣고 사진·스캔으로 상태를 확인합니다.'), ('치아 준비', '필요한 만큼만 다듬고 임시치아로 생활하실 수 있게 합니다.'), ('디지털 본뜨기', '구강스캐너로 정밀하게 본을 뜹니다.'), ('맞춤·조정', '색과 모양, 씹는 높이를 확인한 뒤 붙입니다.')],
   points=[('자연스러운 색과 모양', '주변 치아와 어울리는 색·형태를 함께 고릅니다.'), ('기능이 먼저', '보기 좋은 것만큼 잘 씹히고 오래 쓰는 것을 중요하게 봅니다.'), ('디지털 정밀도', '구강스캐너로 본을 떠 정확하게 맞춥니다.')],
   faqs=[('크라운은 어떤 재료로 하나요?', '위치와 씹는 힘, 원하시는 모양에 따라 지르코니아·세라믹·금 등 중에서 상담 후 정합니다.'), ('보철은 얼마나 쓰나요?', '관리와 씹는 습관에 따라 다르지만, 정기검진과 꼼꼼한 양치로 오래 쓰실 수 있습니다.'), ('앞니 하나만 해도 티가 나지 않나요?', '옆 치아의 색과 모양에 맞춰 제작해 최대한 자연스럽게 맞춥니다.')]),
 'perio': dict(
   img='interior-5.webp', en='PERIODONTAL CARE', h='치주치료', josa='가',
   title='송도 잇몸치료 | 서울조이치과 · 스케일링 · 치주치료',
   desc='송도 서울조이치과 치주치료. 잇몸 출혈·붓기·시림을 단계별로 치료하고, 스케일링과 정기관리로 잇몸 건강을 지킵니다.',
   lead='잇몸은 모든 치아와 보철·임플란트를 받치는 기초입니다. 아프지 않아도 정기적으로 관리해야 오래 씁니다.',
   signs=['양치할 때 피가 나요', '잇몸이 붓고 입 냄새가 나요', '치아가 흔들리는 느낌이 있어요', '잇몸이 내려가 치아가 길어 보여요', '스케일링을 1년 넘게 안 받았어요'],
   steps=[('잇몸 검사', '잇몸 깊이와 염증, 뼈 상태를 확인합니다.'), ('스케일링', '치석과 세균막을 제거합니다.'), ('치근활택술', '잇몸 속 깊은 치석까지 제거하고 뿌리 표면을 매끈하게 다듬습니다.'), ('재평가·유지관리', '회복 정도를 다시 확인하고, 3~6개월마다 관리합니다.')],
   points=[('단계별 치료', '잇몸 상태에 맞춰 필요한 단계까지만 진행합니다.'), ('양치법 안내', '집에서 하는 관리가 절반입니다. 맞는 칫솔·치간칫솔 사용법을 알려드립니다.'), ('정기관리', '임플란트·보철이 있는 분일수록 정기적인 잇몸 관리가 중요합니다.')],
   faqs=[('스케일링은 얼마나 자주 받아야 하나요?', '보통 1년에 1회를 권하며, 잇몸이 약한 분은 3~6개월마다 받으시는 것이 좋습니다. 만 19세 이상은 연 1회 건강보험이 적용됩니다.'), ('스케일링하면 이가 시린가요?', '치석이 떨어진 자리가 일시적으로 시릴 수 있지만 대부분 며칠 안에 좋아집니다.'), ('잇몸에서 피가 나면 양치를 줄여야 하나요?', '아니요. 염증 때문에 피가 나는 경우가 많아 부드럽게 꼼꼼히 닦는 것이 좋습니다. 계속되면 검진을 받아보세요.')]),
 'kids': dict(
   img='interior-2.webp', en='PEDIATRIC DENTISTRY', h='소아치과', josa='',
   title='송도 소아치과 진료 | 서울조이치과 · 불소 · 실란트',
   desc='송도 서울조이치과 어린이 진료. 아이가 겁먹지 않도록 천천히 설명하며 충치치료, 불소도포, 실란트로 예방합니다. 주말 진료 가능.',
   lead='어릴 때 치과 경험이 평생의 치과 습관을 만듭니다. 아이 속도에 맞춰 천천히, 무섭지 않게 진료합니다.',
   signs=['아이 치아에 검은 점이 보여요', '영구치가 나기 시작했어요(실란트 시기)', '불소도포를 받아본 적이 없어요', '유치가 흔들리는데 영구치가 먼저 나요', '아이가 치과를 무서워해요'],
   steps=[('익숙해지기', '진료 의자와 기구를 먼저 보여주고 설명해 긴장을 풉니다.'), ('검진', '충치·치열·양치 상태를 확인하고 보호자께 설명합니다.'), ('예방·치료', '필요에 따라 불소도포·실란트·충치치료를 진행합니다.'), ('관리 안내', '양치 습관과 간식 습관, 다음 검진 시기를 안내합니다.')],
   points=[('아이 눈높이 설명', '무엇을 할지 미리 말해주고, 아이가 준비되면 시작합니다.'), ('예방 중심', '불소와 실란트로 충치가 생기기 전에 막습니다.'), ('주말 진료', '토·일요일 오전에도 진료해 학교·학원 일정과 맞추기 쉽습니다.')],
   faqs=[('실란트는 언제 하나요?', '어금니 영구치가 올라오는 만 6세 전후와 12세 전후가 적기입니다. 만 18세 이하 영구 어금니는 건강보험이 적용됩니다.'), ('유치는 어차피 빠지는데 치료해야 하나요?', '유치 충치를 두면 통증·염증이 생기고 영구치 자리에도 영향을 줄 수 있어 치료하는 것이 좋습니다.'), ('불소도포는 얼마나 자주 하나요?', '보통 3~6개월마다 권하며, 충치 위험도에 따라 조절합니다.')]),
 'wisdom': dict(
   img='interior-8.webp', en='WISDOM TOOTH', h='사랑니 발치', josa='가',
   title='송도 사랑니 발치 | 서울조이치과 · CT 진단',
   desc='송도 서울조이치과 사랑니 발치. CT로 신경과 뿌리 위치를 확인한 뒤 안전하게 발치합니다. 매복 사랑니도 상담 가능.',
   lead='모든 사랑니를 뽑아야 하는 것은 아닙니다. 위치와 상태를 확인하고, 뽑아야 할 사랑니만 안전하게 뽑습니다.',
   signs=['사랑니 주변 잇몸이 자주 붓고 아파요', '음식이 자주 끼고 냄새가 나요', '사랑니 앞 치아에 충치가 생겼어요', '교정 전에 발치가 필요하다고 들었어요', '누워 있는(매복) 사랑니가 있어요'],
   steps=[('엑스레이·CT', '뿌리 모양과 아래턱 신경까지의 거리를 확인합니다.'), ('발치 계획', '난이도와 주의사항, 회복 기간을 미리 설명합니다.'), ('발치', '충분히 마취하고 주변 조직 손상을 줄이며 발치합니다.'), ('회복 안내', '지혈·식사·약 복용 방법을 안내하고 필요 시 소독합니다.')],
   points=[('CT로 미리 확인', '신경과 가까운 사랑니는 CT로 위치를 확인해 위험을 줄입니다.'), ('꼭 필요한 경우만', '문제가 없는 사랑니는 지켜보는 것도 방법입니다.'), ('충분한 설명', '발치 전후 주의사항을 자세히 안내합니다.')],
   faqs=[('사랑니는 꼭 뽑아야 하나요?', '바르게 나서 잘 닦이고 문제가 없다면 지켜볼 수 있습니다. 염증이 반복되거나 앞 치아에 피해를 주면 발치를 권합니다.'), ('발치 후 얼마나 붓나요?', '매복 정도에 따라 2~3일 붓다가 일주일 안에 대부분 가라앉습니다.'), ('양쪽을 한 번에 뽑을 수 있나요?', '상태에 따라 가능하지만, 식사 불편을 줄이려면 한쪽씩 나눠 뽑는 경우가 많습니다.')]),
 'tmj': dict(
   img='interior-4.webp', en='TMJ TREATMENT', h='턱관절 치료', josa='가',
   title='송도 턱관절 치료 | 서울조이치과 · 턱 통증 · 이갈이',
   desc='송도 서울조이치과 턱관절 진료. 턱 통증, 딱딱 소리, 입 벌림 불편, 이갈이·이악물기를 진단하고 생활습관 교정과 스플린트로 관리합니다.',
   lead='턱관절 질환은 습관과 스트레스, 씹는 방식이 함께 얽혀 생깁니다. 원인을 찾고 무리 없는 방법부터 관리합니다.',
   signs=['입을 벌릴 때 딱딱 소리가 나요', '턱이나 귀 앞쪽이 아파요', '입이 크게 안 벌어져요', '자고 일어나면 턱이 뻐근해요', '이를 갈거나 악문다는 말을 들어요'],
   steps=[('문진·검사', '증상, 생활습관, 턱 움직임과 근육 상태를 확인합니다.'), ('영상 확인', '필요 시 엑스레이·CT로 관절 상태를 봅니다.'), ('보존적 치료', '생활습관 교정, 온찜질·운동 안내, 필요 시 약물을 사용합니다.'), ('스플린트', '이갈이·이악물기가 있으면 맞춤 장치로 턱과 치아를 보호합니다.')],
   points=[('원인부터', '통증만 줄이는 것이 아니라 악화 요인을 함께 찾습니다.'), ('무리 없는 치료', '되돌릴 수 있는 보존적 치료부터 시작합니다.'), ('치아 보호', '이갈이로 인한 치아 마모·파절도 함께 관리합니다.')],
   faqs=[('턱에서 소리만 나고 아프지 않으면 괜찮나요?', '통증과 입 벌림 제한이 없다면 지켜볼 수 있지만, 점점 심해지면 검진을 받아보세요.'), ('스플린트는 언제 끼나요?', '대부분 잘 때 착용합니다. 증상에 따라 착용 시간을 안내합니다.'), ('턱관절 치료는 오래 걸리나요?', '증상과 습관에 따라 다르며, 보통 몇 주~몇 달에 걸쳐 경과를 보며 조절합니다.')]),
}


KINDS = {
    'implant': [('nav-implant', '네비게이션 임플란트', 'CT·구강스캔 데이터로 미리 계획한 위치에 가이드를 따라 식립합니다.'),
                ('imm-implant', '발치즉시 임플란트', '조건이 맞으면 발치와 동시에 식립해 치료 기간을 줄입니다.'),
                ('implant', '뼈이식 임플란트', '부족한 잇몸뼈를 뼈이식으로 회복한 뒤 식립합니다.'),
                ('full-implant', '전악 임플란트', '치아가 모두 없는 경우, 구강 상태를 면밀히 분석해 전체를 계획합니다.')],
    'endo': [('endo', '신경치료 · 재신경치료', '감염된 신경조직을 제거하고 깨끗이 소독해 자연치아를 최대한 보존합니다.'),
             ('regen-endo', '재생신경치료', '좋은 재료를 사용해 자연치아를 더 오래 보존할 수 있도록 치료합니다.')],
}
BAND = {'endo': 'interior-6.webp', 'cavity': 'interior-5.webp', 'implant': 'interior-7.webp', 'prosthetic': 'interior-3.webp',
        'perio': 'interior-6.webp', 'kids': 'interior-2.webp', 'wisdom': 'interior-5.webp', 'tmj': 'interior-4.webp'}


def kinds_html(f, name):
    if f not in KINDS:
        return ''
    cards = ''.join(f'<article class="kind reveal"><img src="img/tx/{i}.webp" alt="{t}" loading="lazy"><h3>{t}</h3><p>{d}</p></article>' for i, t, d in KINDS[f])
    return f'''<section class="sec">
  <p class="pill reveal">• TYPES</p>
  <h2 class="ttl reveal">{name} 종류</h2>
  <div class="kinds kinds--{len(KINDS[f])}">{cards}</div>
</section>'''


def treat_page(f):
    d = T[f]
    name = d['h']
    need = f'이럴 때 {name} 진료가 필요해요' if f == 'kids' else f'이럴 때 {name}{d["josa"]} 필요할 수 있어요'
    others = ''.join(f'<a href="{k}.html"{" class=\"on\"" if k == f else ""}>{n}</a>' for k, n, _ in TREATS)
    body = sub_hero(d['img'], d['en'], name, f'<a href="treatments.html">진료과목</a> <span>›</span> {name}') + f'''
<nav class="tabs" aria-label="진료과목">{others}</nav>
<section class="intro">
  <div class="intro__img reveal"><img src="img/tx/{f}.webp" alt="{name} 설명 그림"></div>
  <div class="intro__txt reveal">
    <p class="pill">• {d['en']}</p>
    <h2 class="ttl">{name}</h2>
    <p>{d['lead']}</p>
    <a class="intro__btn" href="tel:{TEL}">전화로 상담 예약</a>
  </div>
</section>
{kinds_html(f, name)}
<section class="sec sec--tint">
  <p class="pill reveal">• CHECK</p>
  <h2 class="ttl reveal">{need}</h2>
  <ul class="check reveal">{''.join(f'<li>{s}</li>' for s in d['signs'])}</ul>
</section>
<section class="sec">
  <p class="pill reveal">• PROCESS</p>
  <h2 class="ttl reveal">진료 과정</h2>
  <ol class="steps">{''.join(f'<li class="reveal"><span>STEP {i + 1:02d}</span><h3>{t}</h3><p>{x}</p></li>' for i, (t, x) in enumerate(d['steps']))}</ol>
</section>
<section class="band band--sm">
  <img src="img/{BAND[f]}" alt="서울조이치과 진료 공간" loading="lazy">
  <div class="band__txt reveal"><p class="band__en">SEOUL JOY DENTAL CLINIC</p><p class="band__ko">꼭 필요한 치료만,<br>원칙대로 정직하게.</p></div>
</section>
<section class="points">
  <div class="points__inner">
    <p class="pill pill--light reveal">• SEOUL JOY</p>
    <h2 class="ttl ttl--w reveal">서울조이치과의 {name}</h2>
    <div class="points__grid">{''.join(f'<article class="reveal"><span>0{i + 1}</span><h3>{t}</h3><p>{x}</p></article>' for i, (t, x) in enumerate(d['points']))}</div>
  </div>
</section>
<section class="sec sec--tint">
  <p class="pill reveal">• FAQ</p>
  <h2 class="ttl reveal">{name} 자주 묻는 질문</h2>
  {faq_html(d['faqs'])}
  <p class="note reveal">※ 치료 기간과 방법은 개인의 구강 상태에 따라 다를 수 있으며, 진료 후 부작용이 생길 수 있습니다. 정확한 내용은 진료 시 상담해 주세요.</p>
</section>
{cta()}'''
    url = BASE + f + '.html'
    ld = [crumbs([('진료과목', BASE + 'treatments.html'), (name, url)]),
          {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": d['title'], "url": url,
           "about": {"@type": "MedicalProcedure", "name": name}, "provider": {"@id": BASE + "#dentist"},
           "inLanguage": "ko"},
          faq_ld(d['faqs'])]
    return page(f, d['title'], d['desc'], body, ld)


# ------------------------------------------------------------------ 기타 세부 페이지
def doctor_page():
    body = sub_hero('interior-10.webp', 'DOCTOR', '의료진 소개', '의료진 소개') + f'''
<section class="doc doc--page">
  <div class="doc__inner">
    <div class="doc__photo reveal"><img src="img/doctor.webp" alt="서울조이치과 대표원장 이경은"></div>
    <div class="doc__txt reveal">
      <p class="doc__badge">보건복지부 인증 통합치의학과 전문의</p>
      <h2 class="doc__name"><span>대표원장</span> 이경은</h2>
      <blockquote class="doc__quote">“믿을 수 있는 지역 주치의가 되고자<br>최선을 다하겠습니다.”</blockquote>
      <ul class="doc__list">
        <li>통합치의학과 전문의</li><li>서울대학교 치과대학 졸업</li><li>서울대학교 치의학대학원 석사</li>
        <li>인천과학고등학교 졸업</li><li>KAIST 학사 · 석사</li><li>대한치과보철학회 정회원</li>
        <li>대한구강악안면임플란트학회 정회원</li><li>대한심미치과학회 정회원</li><li>대한근관치료학회 정회원</li>
      </ul>
    </div>
  </div>
</section>
<section class="intro intro--doc">
  <div class="intro__img reveal"><img src="img/doctor-stand.webp" alt="서울조이치과 대표원장 이경은"></div>
  <div class="intro__txt reveal">
    <p class="pill">• PHILOSOPHY</p>
    <h2 class="ttl">감사하는 마음을 담아<br>원칙을 지키며 진료합니다</h2>
    <p>아무리 작은 치료라도 세심하게 준비하여, 치료를 받고 편하게 생활하실 수 있도록 꼭 필요한 치료만을 진행하며 과잉진료를 하지 않을 것을 약속합니다.</p>
  </div>
</section>
<section class="sec sec--tint">
  <div class="values values--plain">
    <article class="val reveal"><h3 class="val__en">01</h3><p class="val__ko">편안한 치과</p><p class="val__d">충분히 설명하고 이해하신 뒤에 시작합니다.</p></article>
    <article class="val reveal"><h3 class="val__en">02</h3><p class="val__ko">늘 곁에 있는 치과</p><p class="val__d">수요일 야간, 토·일요일에도 진료합니다.</p></article>
    <article class="val reveal"><h3 class="val__en">03</h3><p class="val__ko">신뢰를 쌓아가는 치과</p><p class="val__d">처음 진단부터 마무리까지 대표원장이 직접 진료합니다.</p></article>
  </div>
</section>
<section class="sec sec--tint">
  <p class="pill reveal">• SPECIALIST</p>
  <h2 class="ttl reveal">통합치의학과 전문의란?</h2>
  <p class="lead reveal">보건복지부가 인증하는 치과 전문의 중 하나로, 충치·신경치료·보철·잇몸·임플란트 등<br>여러 분야를 아울러 입안 전체를 종합적으로 진단하고 치료하는 전문의입니다.</p>
</section>
{cta()}'''
    ld = [crumbs([('의료진 소개', BASE + 'doctor.html')]),
          {"@context": "https://schema.org", "@type": "Physician", "name": "이경은",
           "description": "서울조이치과 대표원장, 보건복지부 인증 통합치의학과 전문의", "medicalSpecialty": "Dentistry",
           "alumniOf": [{"@type": "CollegeOrUniversity", "name": "서울대학교"}],
           "worksFor": {"@id": BASE + "#dentist"}, "image": BASE + "img/doctor.webp"}]
    return page('doctor', '의료진 소개 | 서울조이치과 대표원장 이경은 · 통합치의학과 전문의',
                '서울조이치과 대표원장 이경은. 서울대학교 치과대학 졸업, 서울대학교 치의학대학원 석사, 보건복지부 인증 통합치의학과 전문의.', body, ld)


def hours_page():
    body = sub_hero('interior-3.webp', 'CONSULTING TIME', '진료시간', '진료시간') + f'''
<section class="sec">
  <p class="pill reveal">• CONSULTING TIME</p>
  <h2 class="ttl reveal">진료시간 안내</h2>
  <div class="tblwrap reveal">
    <table class="tbl tbl--light">
      <caption class="sr">요일별 진료 시간</caption>
      <thead><tr><th scope="col">요일</th><th scope="col">진료시간</th><th scope="col">비고</th></tr></thead>
      <tbody>
        <tr><th scope="row">월요일</th><td>10:00 – 19:00</td><td>점심 12:30 – 14:00</td></tr>
        <tr class="off"><th scope="row">화요일</th><td>휴진</td><td></td></tr>
        <tr class="hl"><th scope="row">수요일</th><td>14:00 – 21:00</td><td><em>야간진료</em></td></tr>
        <tr><th scope="row">목요일</th><td>10:00 – 19:00</td><td>점심 12:30 – 14:00</td></tr>
        <tr><th scope="row">금요일</th><td>10:00 – 19:00</td><td>점심 12:30 – 14:00</td></tr>
        <tr><th scope="row">토요일</th><td>10:00 – 14:00</td><td>점심시간 없음</td></tr>
        <tr><th scope="row">일요일</th><td>10:00 – 14:00</td><td>점심시간 없음</td></tr>
        <tr class="off"><th scope="row">공휴일</th><td>휴진</td><td></td></tr>
      </tbody>
    </table>
  </div>
  <p class="note reveal">※ 공휴일·병원 사정에 따른 변경은 전화로 확인해 주세요.</p>
  <div class="pair reveal"><img src="img/hero.webp" alt="접수 데스크" loading="lazy"><img src="img/interior-3.webp" alt="대기 라운지" loading="lazy"></div>
</section>
<section class="sec sec--tint">
  <p class="pill reveal">• FOR YOU</p>
  <h2 class="ttl reveal">바쁜 분들도 편하게</h2>
  <div class="values values--plain">
    <article class="val reveal"><h3 class="val__en">WED</h3><p class="val__ko">수요일 밤 9시까지</p><p class="val__d">퇴근 후에도 진료받으실 수 있습니다.</p></article>
    <article class="val reveal"><h3 class="val__en">SAT·SUN</h3><p class="val__ko">토·일요일 오전 진료</p><p class="val__d">주말에도 점심시간 없이 진료합니다.</p></article>
    <article class="val reveal"><h3 class="val__en">PARKING</h3><p class="val__ko">건물 주차 가능</p><p class="val__d">주차권을 발급해 드립니다.</p></article>
  </div>
</section>
{cta()}'''
    return page('hours', '진료시간 | 서울조이치과 송도 · 수요일 야간 · 주말 진료',
                '서울조이치과 진료시간: 월·목·금 10~19시, 수 14~21시 야간진료, 토·일 10~14시. 화요일·공휴일 휴진. 전화 032-834-2870.',
                body, [crumbs([('진료시간', BASE + 'hours.html')]), DENTIST])


def treatments_page():
    cards = ''.join(f'<a class="tr tr--img reveal" href="{f}.html"><span class="tr__img"><img src="img/tx/{f}.webp" alt="" loading="lazy"></span><span class="tr__no">{i + 1:02d}</span><h3>{n}</h3><p>{s}</p><span class="tr__more">자세히 보기 →</span></a>'
                    for i, (f, n, s) in enumerate(TREATS))
    body = sub_hero('interior-6.webp', 'TREATMENTS', '진료과목', '진료과목') + f'''
<section class="sec sec--tint">
  <p class="pill reveal">• TREATMENTS</p>
  <h2 class="ttl reveal">서울조이치과 진료과목</h2>
  <p class="lead reveal">통합치의학과 전문의가 처음부터 끝까지, 자연치아를 먼저 생각하며 진료합니다.</p>
  <div class="treats">{cards}</div>
</section>
<section class="sec">
  <p class="pill reveal">• EQUIPMENT</p>
  <h2 class="ttl reveal">장비 소개</h2>
  <img class="equip-img reveal" src="img/equipment.webp" alt="CT·파노라마, 이동식 X-ray, 구강스캐너, 구강카메라, 고압증기멸균기, 플라즈마멸균기, 초음파세척기, 골유착 측정기" loading="lazy">
</section>
{cta()}'''
    ld = [crumbs([('진료과목', BASE + 'treatments.html')]), DENTIST]
    return page('treatments', '진료과목 | 서울조이치과 송도 · 신경치료 · 임플란트 · 심미보철',
                '서울조이치과 진료과목: 신경치료, 충치치료, 임플란트, 심미보철, 치주치료, 소아치과, 사랑니 발치, 턱관절 치료.', body, ld)


def tour_page():
    pics = [('interior-10.webp', '입구'), ('hero.webp', '접수 데스크'), ('interior-2.webp', '대기 공간'),
            ('interior-3.webp', '라운지'), ('interior-4.webp', '상담실'), ('interior-5.webp', '진료실'),
            ('interior-6.webp', '창가 진료실'), ('interior-7.webp', '독립 진료실'), ('interior-8.webp', 'CT실'), ('interior-9.webp', '복도')]
    grid = ''.join(f'<figure class="reveal"><img src="img/{p}" alt="서울조이치과 {c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for p, c in pics)
    body = sub_hero('interior-2.webp', 'CLINIC TOUR', '둘러보기', '둘러보기') + f'''
<section class="sec">
  <p class="pill reveal">• CLINIC TOUR</p>
  <h2 class="ttl reveal">밝고 편안한 공간</h2>
  <p class="lead reveal">송도 인피니티타워 6층, 창이 넓은 진료실에서 편안하게 진료받으세요.</p>
  <div class="gallery">{grid}</div>
</section>
{cta()}'''
    return page('tour', '둘러보기 | 서울조이치과 송도 인피니티타워 내부',
                '서울조이치과 내부 둘러보기. 접수·대기 공간, 상담실, 진료실, 독립 진료실, CT실.', body,
                [crumbs([('둘러보기', BASE + 'tour.html')])])


def location_page():
    body = sub_hero('interior-10.webp', 'LOCATION', '찾아오시는 길', '찾아오시는 길') + f'''
<section class="sec">
  <p class="pill reveal">• LOCATION</p>
  <h2 class="ttl reveal">찾아오시는 길</h2>
  <p class="lead reveal">인천광역시 연수구 해돋이로151번길 4, 인피니티타워 603호</p>
  <div class="loc">
    <div class="loc__map reveal">
      <iframe title="서울조이치과 위치 지도" src="https://www.google.com/maps?q=%EC%9D%B8%EC%B2%9C+%EC%97%B0%EC%88%98%EA%B5%AC+%ED%95%B4%EB%8F%8B%EC%9D%B4%EB%A1%9C151%EB%B2%88%EA%B8%B8+4&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      <div class="loc__btns">
        <a href="https://map.naver.com/p/search/%EC%84%9C%EC%9A%B8%EC%A1%B0%EC%9D%B4%EC%B9%98%EA%B3%BC" target="_blank" rel="noopener">네이버 지도</a>
        <a href="https://map.kakao.com/?q=%EC%84%9C%EC%9A%B8%EC%A1%B0%EC%9D%B4%EC%B9%98%EA%B3%BC" target="_blank" rel="noopener">카카오맵</a>
      </div>
    </div>
    <div class="loc__info reveal">
      <div class="way"><h3>자가용</h3><p>송도 백제원 옆, 재규어랜드로버 송도전시장 앞 건물입니다.<br><b>건물 주차 가능 · 주차권 발급</b></p></div>
      <div class="way"><h3>버스</h3><p><b>송도푸르지오월드마크</b> 정류장 하차</p>
        <ul class="bus"><li><i class="b1">간선</i>16, 58</li><li><i class="b2">지선</i>순환41, 순환42</li><li><i class="b3">직행</i>3002</li><li><i class="b4">좌석</i>303-1</li></ul></div>
      <div class="way"><h3>전화</h3><p><a class="big" href="tel:{TEL}">{TEL}</a><br>팩스 032-834-2890</p></div>
    </div>
  </div>
  <div class="pair reveal"><img src="img/interior-10.webp" alt="6층 서울조이치과 입구" loading="lazy"><img src="img/hero.webp" alt="접수 데스크" loading="lazy"></div>
</section>
{cta()}'''
    return page('location', '찾아오시는 길 | 서울조이치과 송도 인피니티타워 603호',
                '서울조이치과 오시는 길: 인천 연수구 해돋이로151번길 4 인피니티타워 603호. 송도푸르지오월드마크 정류장, 건물 주차·주차권 발급.',
                body, [crumbs([('찾아오시는 길', BASE + 'location.html')]), DENTIST])


HOME_FAQ = [
    ('서울조이치과 진료시간은 어떻게 되나요?', '월·목·금 오전 10시~오후 7시, 수요일 오후 2시~9시(야간진료), 토·일 오전 10시~오후 2시입니다. 화요일과 공휴일은 휴진이며 점심시간은 오후 12시 30분~2시입니다(토·일은 점심시간 없이 진료).'),
    ('주차가 가능한가요?', '건물 주차장을 이용하실 수 있고 주차권을 발급해 드립니다. 송도 백제원 옆, 재규어랜드로버 송도전시장 앞 인피니티타워입니다.'),
    ('대중교통으로는 어떻게 가나요?', '송도푸르지오월드마크 정류장에서 내리시면 됩니다. 간선 16·58번, 지선 순환41·순환42번, 직행 3002번, 좌석 303-1번 버스가 정차합니다.'),
    ('어떤 원장님이 진료하나요?', '서울대학교 치과대학을 졸업하고 같은 대학 치의학대학원 석사를 마친 보건복지부 인증 통합치의학과 전문의 이경은 대표원장이 진료합니다.'),
]


def main():
    out = {}
    home = open(os.path.join(ROOT, 'src', 'home.html'), encoding='utf-8').read()
    out['index'] = page('index', '서울조이치과 | 송도 치과 · 인천 연수구 통합치의학과 전문의',
                        '인천 송도 인피니티타워 603호 서울조이치과. 서울대학교 치과대학 출신 보건복지부 인증 통합치의학과 전문의가 신경치료·충치·임플란트·심미보철·소아·사랑니·턱관절을 진료합니다. 수요일 야간진료, 주말 진료.',
                        home, [DENTIST, faq_ld(HOME_FAQ)], og_title='서울조이치과 | 송도 치과 · 통합치의학과 전문의 진료')
    out['doctor'] = doctor_page()
    out['hours'] = hours_page()
    out['treatments'] = treatments_page()
    out['tour'] = tour_page()
    out['location'] = location_page()
    for f, _, _ in TREATS:
        out[f] = treat_page(f)
    for name, content in out.items():
        with open(os.path.join(ROOT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(content)
    urls = ''.join(f'  <url><loc>{BASE if n == "index" else BASE + n + ".html"}</loc><lastmod>{TODAY}</lastmod></url>\n' for n in out)
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    print('built', len(out), 'pages:', ', '.join(out))


if __name__ == '__main__':
    main()
