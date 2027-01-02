# -*- coding: utf-8 -*-
"""제이디엔드 회사 홈페이지 생성기 (jdend.co.kr)

python3 gen_jdend.py 를 돌리면 site/ 의 화면을 다시 만든다.
ERP 질문과 답은 erp_faq.json 에서 읽는다.
subscription, card-register, payment-result, terms 는 결제에 쓰는 화면이라 여기서 만들지 않는다.
"""
import io, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "site") + os.sep
SITE = "https://jdend.co.kr"
TEL = "02-6925-0517"
TEL_L = "tel:0269250517"
MAIL = "jdgp@jdgp.co.kr"
ADDR = "서울특별시 영등포구 여의대방로 379, 6층 605호"
BIZNO = "766-86-02631"
SALENO = "2026-서울영등포-2266"
UPDATED = "2027-01-02"

# 첫 화면에서 차례로 켜지는 사업
# 아이디, 이름, 한 줄 설명, 표에 넣을 사실, 보이는 주소, 연결 주소, 화면 안 그림
def pic(name, w, h, cls=""):
    return f'<img src="/assets/biz/{name}" alt="" width="{w}" height="{h}"{f" class={cls}" if cls else ""}>'


def film(name, w, h):
    return f'<video muted loop playsinline preload="none" poster="/assets/biz/{name}.jpg" width="{w}" height="{h}"><source src="/assets/biz/{name}.mp4" type="video/mp4"></video>'


SERVICES = [
    ("only", "온니카톡", "신용이 낮아 차를 구하기 어려운 분께 기아 레이를 장기렌트로 안내합니다.",
     [("보증금", "0원"), ("월 렌트료", "49만 원, 48개월 기준"), ("상담", "카카오톡")],
     "onlycartalk.com", "https://www.onlycartalk.com", '<p class="ad"><span>저신용자 레이 장기렌트</span>보증금 0원</p>' + pic("ray-cut.webp", 926, 585)),
    ("truck", "마이트럭", "특장 화물차를 상담부터 리스, 할부까지 한 번에 진행합니다.",
     [("차종", "포터, 봉고, 특장차"), ("방식", "리스, 할부"), ("상담", TEL)],
     "mytruck.kr", "https://mytruck.kr", film("truck", 1440, 540)),
    ("fleet", "플릿케어", "회사 차량을 대신 관리하고, 분기마다 사업장을 방문합니다.",
     [("대상", "법인"), ("관리 비용", "없음"), ("관리 항목", "정비, 보험, 만기")],
     "fleetcare.co.kr", "https://fleetcare.co.kr", pic("grandeur.webp", 273, 143) + pic("carnival.webp", 460, 258) + pic("staria.webp", 309, 137) + pic("sorento.webp", 460, 300)),
    ("carilo", "차일로", "사고로 대차가 필요할 때 여러 렌트사의 견적을 받아 비교합니다.",
     [("비교", "하루 부담금, 차종, 배차 시간"), ("방식", "렌트사 견적 중개")],
     "carilo.co.kr", "https://www.carilo.co.kr", pic("carilo.webp", 1860, 705)),
    ("erp", "렌터카 ERP", "렌터카 회사의 계약, 수납, 회계를 한 프로그램에서 처리합니다. 차량 구입자금도 중개합니다.",
     [("이용료", "월 10만 원"), ("차량 대수", "제한 없음"), ("무료 기간", "처음 1개월")],
     "자세히 보기", "/erp", pic("erp.webp", 900, 700)),
]

MENU = [("/about", "회사소개"), ("/business", "사업영역"), ("/erp", "렌터카 ERP"), ("/contact", "문의")]
ERP_MENU = [("/erp", "렌터카 ERP"), ("/erp-faq", "자주 묻는 질문"), ("/finance", "차량 구입자금")]

ORG_LD = {
    "@type": "Organization", "@id": SITE + "/#org",
    "name": "제이디엔드", "legalName": "주식회사 제이디엔드", "alternateName": "JDEND",
    "url": SITE + "/", "logo": SITE + "/assets/og.png",
    "telephone": "+82-2-6925-0517", "email": MAIL, "taxID": BIZNO,
    "address": {"@type": "PostalAddress", "addressCountry": "KR",
                "addressRegion": "서울특별시", "addressLocality": "영등포구",
                "streetAddress": "여의대방로 379, 6층 605호"},
}


def ext(href):
    return ' target="_blank" rel="noopener"' if href.startswith("http") else ""


def head(title, desc, path, graph, index=True):
    canon = SITE + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    urls = f'<link rel="canonical" href="{canon}">\n<meta property="og:url" content="{canon}">\n' if index else ""
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{'index' if index else 'noindex'}, follow">
{urls}<meta property="og:type" content="website">
<meta property="og:site_name" content="제이디엔드">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<!-- 네이버 서치어드바이저 소유 확인. 지우지 말 것 -->
<meta name="naver-site-verification" content="40846d9a0128c9a524df2f964142ae9e33ccc588">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="/css/style.css">
<script>document.documentElement.className = "js"</script>
<script src="/js/main.js" defer></script>
<script type="application/ld+json">{ld}</script>
</head>
<body{' class="home"' if path in ("/", "/business") else ""}>
<a class="skip" href="#main">본문 바로가기</a>
"""


def link(h, t, active):
    cur = ' aria-current="page"' if h == active else ""
    return f'<a href="{h}"{cur}>{t}</a>'


def header(active):
    links = "".join(link(h, t, active) for h, t in MENU)
    return f'<header class="hdr"><a class="logo" href="/"><b>JDEND</b> 제이디엔드</a><nav aria-label="주요 메뉴">{links}</nav><a class="tel" href="{TEL_L}">{TEL}</a></header>\n'


def footer():
    return f"""<footer class="ftr">
<div>
<p>주식회사 제이디엔드, 대표이사 박동천, <span class="nw">사업자등록번호 {BIZNO}</span>, <span class="nw">통신판매업 {SALENO}</span></p>
<p>{ADDR}, 전화 <a class="nw" href="{TEL_L}">{TEL}</a></p>
<!-- 대부업 오인 방지. 이 문구는 지우지 말 것 -->
<p class="legal">주식회사 제이디엔드는 영업용 차량 구입자금 대출 및 법인 자동차 리스·렌트를 중개합니다. 실제 대출 심사와 승인은 각 금융사의 기준에 따라 결정되며, 신청이 승인을 보장하지 않습니다.</p>
</div>
<p class="fl"><a href="/terms">이용약관</a> <a href="/terms#privacy">개인정보처리방침</a> <a href="/subscription">ERP 구독 관리</a></p>
</footer>
</body>
</html>
"""


def rows(items):
    return "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in items)


def submenu(active):
    return '<nav class="sub" aria-label="렌터카 회사 메뉴">' + "".join(link(h, t, active) for h, t in ERP_MENU) + "</nav>"


def tabs(items, cls="tabs"):
    """한 번에 한 칸만 보인다. 자바스크립트가 꺼져 있으면 모두 차례로 보인다."""
    bar = "".join(f'<a href="#{i}">{t}</a>' for i, t, _ in items)
    body = "".join(f'<section id="{i}"><h2>{t}</h2>{b}</section>' for i, t, b in items)
    return f'<div class="{cls}"><nav class="tabbar" aria-label="이 화면의 차례">{bar}</nav><div class="panes">{body}</div></div>'


# 사업영역: 분야, 하는 일, 서비스
FIELDS = [
    ("장기렌트", "저신용자 레이 장기렌트", "only"),
    ("특장 화물차", "특장 상담, 리스, 할부", "truck"),
    ("법인 차량 관리", "정비, 보험, 만기 관리", "fleet"),
    ("사고대차", "렌트사 견적 비교", "carilo"),
    ("업무 프로그램", "렌터카 회사 계약, 수납, 회계, 구입자금 중개", "erp"),
]
NAME = {x[0]: x[1] for x in SERVICES}
FIELD = {k: n for n, _, k in FIELDS}
# 웹 결제를 제이디엔드 이름으로 받는 서비스. 회사소개 아래에 이름과 주소만 둔다
ALSO = [("투데이히어로", "https://todayhero.co.kr"), ("코인인베스트", "https://www.coininvest.co.kr")]

INDEX = ('<div class="mix"><div class="p p-truck" aria-hidden="true">' + film("truck-sq", 800, 800) + '</div>'
         '<div class="p p-erp" aria-hidden="true"></div><div class="p p-fleet" aria-hidden="true">' + pic("carnival.webp", 460, 258) + '</div><div class="p p-car" aria-hidden="true"></div>'
         '<div class="win" aria-hidden="true">' + pic("erp.webp", 900, 700) + '</div><div class="ray" aria-hidden="true">' + pic("ray-cut.webp", 926, 585) + '</div>'
         '<a class="n n-car" href="/business#only">장기렌트</a><a class="n n-truck" href="/business#truck">특장 화물차</a>'
         '<a class="n n-erp" href="/business#erp">렌터카 ERP</a><a class="n n-fleet" href="/business#fleet">법인 차량</a></div>\n'
         '<div class="what"><h1>자동차를 중개하고, 렌터카 회사가 쓰는 ERP를 운영합니다.</h1>'
         + "".join(f'<a href="/business#{k}"><span>{n}</span>{NAME[k]}</a>' for n, _, k in FIELDS) + "</div>")

BUSINESS = ('<h1 class="vh">사업영역</h1><div class="show" id="show">' + "".join(
    f'<section class="sc" id="{i}"><div class="stage st-{i}" aria-hidden="true">{m}</div>'
    f'<div class="say"><div><p class="fd">{FIELD[i]}</p><h2>{n}</h2><p>{w}</p></div><dl>{"".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in f)}</dl>'
    f'<a class="go" href="{h}"{ext(h)}>{u}</a></div></section>\n' for i, n, w, f, u, h, m in SERVICES)
    + '<nav class="rail" aria-label="사업 고르기">' + "".join(f'<a href="#{x[0]}"><span>{FIELD[x[0]]}</span>{x[1]}</a>' for x in SERVICES) + "</nav></div>")

CO_ROWS = [("회사명", "주식회사 제이디엔드"), ("대표이사", "박동천"), ("사업자등록번호", BIZNO), ("통신판매업", SALENO),
           ("주소", ADDR + " (여의도동, 제일빌딩)"), ("전화", f'<a href="{TEL_L}">{TEL}</a>'),
           ("이메일", f'<a href="mailto:{MAIL}">{MAIL}</a>'), ("상담 시간", "평일 09:00~18:00, 점심 12:00~13:00")]
ABOUT = ('<h1>회사소개</h1><p>제이디엔드는 자동차 리스와 장기렌트를 중개하는 회사입니다. 렌터카 회사가 쓰는 업무 프로그램도 직접 운영합니다.</p>'
         '<div class="two"><section><h2>사업영역</h2><table class="info">' + rows([
             (n, f'<a href="/business#{k}">{NAME[k]}</a><span class="d"><br>{d}</span>') for n, d, k in FIELDS])
         + '</table><p class="also">운영 서비스: ' + ", ".join(f'<a href="{h}"{ext(h)}>{n}</a>' for n, h in ALSO) + '</p></section><section><h2>회사 정보</h2><table class="info">' + rows(CO_ROWS) + "</table></section></div>")

TOPICS = ["온니카톡 (레이 장기렌트)", "마이트럭 (특장 화물차)", "플릿케어 (법인 차량 관리)", "차일로 (사고대차)",
          "렌터카 ERP", "차량 구입자금", "투데이히어로 (학습 게임)", "코인인베스트", "그 밖의 문의"]

FORM = f"""<form id="contactForm" novalidate>
<div class="f"><label for="topic">문의할 서비스</label><select id="topic" name="topic"><option value="">골라 주세요</option>{"".join(f'<option>{t}</option>' for t in TOPICS)}</select></div>
<div class="f2"><div class="f"><label for="name">이름 <i>필수</i></label><input id="name" name="name" autocomplete="name" required></div>
<div class="f"><label for="phone">연락처 <i>필수</i></label><input id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div></div>
<div class="f2"><div class="f"><label for="company">회사명</label><input id="company" name="company" autocomplete="organization"></div>
<div class="f"><label for="email">이메일</label><input id="email" name="email" type="email" autocomplete="email"></div></div>
<div class="f"><label for="message">문의 내용</label><textarea id="message" name="message" rows="3"></textarea></div>
<div class="hp" aria-hidden="true"><label for="website">웹사이트</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>
<div class="agree"><input type="checkbox" id="agree" name="agree" required><label for="agree">개인정보 수집과 이용에 동의합니다. <span>수집 항목은 이름, 연락처, 회사명, 이메일, 문의 내용이고 상담 회신에만 씁니다. 상담이 끝난 뒤 1년 동안 보관합니다. 동의하지 않으시면 전화로 상담해 주세요.</span></label></div>
<p class="err" id="formError" role="alert" hidden></p>
<button type="submit" id="submitBtn">문의 보내기</button>
</form>
<div id="formDone" role="status" hidden><p><b>문의가 접수되었습니다.</b></p><p>1영업일 안에 연락드리겠습니다. 급하시면 <a class="nw" href="{TEL_L}">{TEL}</a>로 전화해 주세요.</p></div>"""

CONTACT = f"""<div class="ask"><div><h1>문의</h1><p>어떤 서비스에 관한 문의인지 골라 주시면 1영업일 안에 연락드립니다.</p><p class="big"><a href="{TEL_L}">{TEL}</a></p><p>평일 09:00~18:00<br>점심 12:00~13:00</p><p><a href="mailto:{MAIL}">{MAIL}</a></p></div><div>{FORM}</div></div>"""

ERP = submenu("/erp") + "<h1>렌터카 ERP</h1>" + tabs([
    ("service", "소개", """<div class="duo"><div><p>렌터카 회사의 계약, 수납, 회계, 차량 기록을 한곳에서 처리하는 프로그램입니다. 수납을 입력하면 회계 전표가 만들어지고, 손익계산서와 재무상태표를 바로 볼 수 있습니다.</p>
<p>차량마다 보험 갱신일, 정기검사일, 수리 이력을 남기고, 만기가 가까운 건은 첫 화면에 표시합니다.</p>
<p>설치하지 않고 인터넷 브라우저에서 씁니다.</p>
<p><a class="btn" href="https://rentcarerp.com" target="_blank" rel="noopener">ERP 로그인</a><a class="btn" href="/contact">도입 문의</a></p></div>
<img src="/assets/biz/erp.webp" alt="렌터카 ERP 전표승인 화면" width="900" height="700"></div>"""),
    ("features", "기능", '<table class="info">' + rows([
        ("대시보드", "만기가 가까운 계약, 보험 갱신, 미수금"),
        ("계약관리", "장기, 단기, 월렌트 계약과 청구서 발행"),
        ("수납관리", "미수금 확인, 은행 거래내역 올려서 맞추기"),
        ("회계, 전표", "전표 자동 생성, 손익계산서, 재무상태표"),
        ("차량관리", "취득가, 감가상각, 보험, 정기검사, 수리 이력"),
        ("고객관리", "법인과 개인 고객, 계약 이력"),
        ("법무관리", "소송 현황과 법무비용"),
        ("권한관리", "회사관리자, 책임자, 실무자 3단계, 여러 지점")]) + "</table>"),
    ("pricing", "요금", '<table class="info">' + rows([
        ("이용료", "월 100,000원"), ("차량 대수", "몇 대든 요금이 같습니다"), ("무료 기간", "처음 1개월, 이후 매월 자동결제"),
        ("들어 있는 것", "모든 기능, 처음 자료 등록 대행, 기능 업데이트, 이메일과 전화 상담"),
        ("해지", '<a href="/subscription">구독 관리 화면</a>에서 직접 할 수 있습니다')]) + "</table>"),
    ("howto", "도입 절차", """<ol class="how"><li>월 100,000원 단일 요금으로 도입을 신청합니다.</li><li>회사명, 담당자, 연락처, 이메일을 적습니다.</li><li>카드를 등록합니다. 처음 1개월은 요금이 없습니다.</li><li>1~2영업일 안에 이메일로 계정을 보내 드립니다.</li><li>rentcarerp.com 에서 로그인해 사용합니다.</li></ol><p><a class="btn" href="/contact">도입 문의</a></p>""")])

FINANCE = submenu("/finance") + "<h1>차량 구입자금</h1>" + tabs([
    ("how", "안내", """<p>렌터카 회사가 영업용 차량을 살 때 필요한 자금을 금융사에 연결해 드립니다. 제이디엔드는 중개만 하며 직접 돈을 빌려드리지 않습니다. 심사와 승인은 금융사가 결정합니다.</p>
<table class="info">""" + rows([
        ("ERP 사용", "ERP 안의 대출신청 메뉴에서 신청합니다. 등록된 수납, 차입금, 차량 자료를 심사 자료로 씁니다."),
        ("ERP 미사용", "전화나 이메일로 신청합니다. 승인 여부와 한도를 확인해 드립니다.")]) + '</table><p><a class="btn" href="/contact">상담 문의</a></p>'),
    ("steps", "신청 절차", '<ol class="how"><li>ERP 화면, 전화, 이메일 가운데 편한 방법으로 신청합니다.</li><li>제이디엔드가 수납과 차입금 자료를 확인해 제출 자료를 정리합니다.</li><li>금융사가 자체 기준으로 심사합니다.</li><li>결과와 한도를 알려 드립니다.</li></ol>')])

FLEET = """<h1>플릿케어</h1><p>회사 차량의 계약, 보험, 만기, 반납을 한 담당자가 맡습니다. 관리 대행 비용은 받지 않습니다.</p>
<table class="info">""" + rows([
    ("계약", "장기렌트, 리스, 할부를 같은 조건으로 비교해 드립니다"),
    ("화물, 특장", "특장 승인을 진행하고 특장비를 리스료에 포함합니다"),
    ("보험", "운용리스 차량의 보험 가입과 갱신일을 관리합니다"),
    ("만기", "인수와 반납의 손익을 계산해 드립니다"),
    ("방문", "분기마다 사업장을 방문해 차량 상태를 보고합니다")]) + """</table>
<p><a class="btn" href="https://fleetcare.co.kr" target="_blank" rel="noopener">fleetcare.co.kr 열기</a></p>"""

with io.open(os.path.join(HERE, "erp_faq.json"), encoding="utf-8") as fp:
    FAQ_DATA = json.load(fp)
FAQ = submenu("/erp-faq") + "<h1>ERP 자주 묻는 질문</h1>" + tabs([
    ("q%d" % (i + 1), t.replace(" / ", ", "), "".join(
        f'<details name="g{i}"><summary>{q}</summary><p>{a}</p></details>' for q, a in qs))
    for i, (t, qs) in enumerate(FAQ_DATA)])
FAQ_LD = {"@type": "FAQPage", "@id": SITE + "/erp-faq#faq", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, qs in FAQ_DATA for q, a in qs]}

NOT_FOUND = f'<h1>찾으시는 화면이 없습니다</h1><p>주소가 바뀌었거나 잘못 입력되었을 수 있습니다.</p><p><a class="btn" href="/">첫 화면으로</a></p><p>전화 <a href="{TEL_L}">{TEL}</a></p>'

WEB_LD = {"@type": "WebSite", "@id": SITE + "/#site", "name": "제이디엔드", "url": SITE + "/",
          "inLanguage": "ko-KR", "publisher": {"@id": SITE + "/#org"}}

# 파일, 제목, 설명, 켜질 메뉴, 본문, 덧붙일 검색 정보
PAGES = [
    ("index", "주식회사 제이디엔드", "자동차 리스와 장기렌트를 중개하는 회사입니다. 온니카톡, 마이트럭, 플릿케어, 차일로, 렌터카 ERP를 운영합니다.", "", INDEX, [WEB_LD]),
    ("business", "사업영역 | 제이디엔드", "제이디엔드의 사업영역은 장기렌트, 특장 화물차, 법인 차량 관리, 사고대차, 렌터카 ERP입니다.", "/business", BUSINESS, []),
    ("about", "회사소개 | 제이디엔드", f"주식회사 제이디엔드의 사업과 사업자 정보입니다. 사업자등록번호 {BIZNO}, 전화 {TEL}.", "/about", ABOUT, []),
    ("contact", "문의 | 제이디엔드", f"제이디엔드 서비스 문의를 받습니다. 전화 {TEL}, 평일 09:00~18:00.", "/contact", CONTACT, []),
    ("erp", "렌터카 ERP, 월 10만원 | 제이디엔드", "렌터카 회사의 계약, 수납, 회계, 차량 기록을 한곳에서 처리하는 프로그램입니다. 차량 대수와 관계없이 월 10만원, 처음 1개월 무료.", "/erp", ERP, []),
    ("erp-faq", "ERP 자주 묻는 질문 | 제이디엔드", "렌터카 ERP의 도입 절차, 요금, 자료 이전, 회계, 보안에 관한 질문과 답입니다.", "/erp", FAQ, [FAQ_LD]),
    ("finance", "렌터카 차량 구입자금 중개 | 제이디엔드", "렌터카 회사가 영업용 차량을 살 때 필요한 자금을 금융사에 연결해 드립니다.", "/erp", FINANCE, []),
    ("fleetcare", "플릿케어 법인 차량 관리 | 제이디엔드", "회사 차량의 계약, 보험, 만기, 반납을 한 담당자가 맡습니다. 관리 대행 비용은 받지 않습니다.", "", FLEET, []),
]


def write(name, text):
    with io.open(OUT + name, "w", encoding="utf-8", newline="\n") as fp:
        fp.write(text)
    print("wrote", name)


def page(active, body):
    return header(active) + f'<main id="main">{body}</main>\n' + footer()


for name, title, desc, active, body, ld in PAGES:
    path = "/" if name == "index" else "/" + name
    write(name + ".html", head(title, desc, path, [ORG_LD] + ld) + page(active, body))
write("404.html", head("찾으시는 화면이 없습니다 | 제이디엔드", "주소를 다시 확인해 주세요.", "/404", [ORG_LD], index=False) + page("", NOT_FOUND))

locs = [("/" if n[0] == "index" else "/" + n[0], "0.8") for n in PAGES] + [("/terms", "0.3")]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod><priority>{'1.0' if p == '/' else r}</priority></url>\n" for p, r in locs) + "</urlset>\n")
write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: https://jdend.co.kr/sitemap.xml\n")
