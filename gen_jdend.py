# -*- coding: utf-8 -*-
"""제이디엔드 통합 기업 홈페이지 초안 생성기 (jdend.co.kr 개편안 v1)"""
import io, os, re, json, hashlib
import html as html_lib

# 출력 폴더는 이 스크립트가 있는 곳의 site/ 다.
# 경로를 박아두지 않으므로 다른 PC 에서 받아도 그대로 돌아간다.
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site") + os.sep
SITE = "https://jdend.co.kr"
TEL_D = "02-6925-0516"
TEL_L = "tel:0269250516"
MOBILE_D = "010-5660-7213"
MAIL = "jdgp@jdgp.co.kr"
MYTRUCK_URL = "https://www.mytruck.kr/"
ERP_URL = "https://rentcarerp.com"
ERP_HOST = "rentcarerp.com"

# (파일명, 메뉴명, [(하위 링크, 하위 메뉴명), ...])
# 메뉴 이름 → 한 줄 설명. 없는 항목은 이름만 나온다.
NAV_DESC = {
    "렌터카 ERP":   "렌터카 회사 전용",
    "차량 구입자금": "렌터카 영업용 차량",
    "플릿케어":     "장기렌트 · 리스 · 할부",
    "마이트럭":     "화물 · 상용 리스",
}

NAV = [
    ("about.html", "회사소개", [
        ("/about#what",    "하는 일"),
        ("/about#biz",     "사업 구조"),
        ("/about#howwork", "일하는 방식"),
    ]),
    ("erp.html", "렌터카 ERP", [
        ("/erp#service",  "서비스"),
        ("/erp#features", "기능"),
        ("/erp#pricing",  "요금제"),
        ("/erp#howto",    "도입 절차"),
        ("/erp-faq",      "자주 묻는 질문"),
    ]),
    ("finance.html", "차량 구입자금", [
        ("/finance#how",   "신청 안내"),
        ("/finance#steps", "신청 절차"),
    ]),
    ("fleetcare.html", "플릿케어", [
        ("/fleetcare#what",   "서비스 안내"),
        ("/fleetcare#target", "이런 기업에서"),
    ]),
    (MYTRUCK_URL, "마이트럭", []),
    ("contact.html", "문의", []),
]


def slug(path):
    return "" if path == "index.html" else path[:-5]


ORG_LD = {
    "@type": "Organization",
    "@id": SITE + "/#org",
    "name": "제이디엔드",
    "legalName": "주식회사 제이디엔드",
    "alternateName": "JDEND",
    "url": SITE + "/",
    "logo": SITE + "/assets/og.png",
    "telephone": "+82-2-6925-0516",
    "email": MAIL,
    "taxID": "766-86-02631",
    "address": {
        "@type": "PostalAddress",
        "addressCountry": "KR",
        "addressRegion": "서울특별시",
        "addressLocality": "영등포구",
        "streetAddress": "여의대방로 379, 605호",
    },
}


def faq_ld(body):
    """화면의 질문과 답을 그대로 읽어 FAQPage 로 만든다. 화면 문구만 고치면 같이 바뀐다."""
    pairs = re.findall(r'<summary>(.*?)</summary>\s*<div class="qa-a">(.*?)</div>', body, re.S)
    text = lambda h: html_lib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))).strip()
    return [{"@type": "Question", "name": text(q),
             "acceptedAnswer": {"@type": "Answer", "text": text(a)}} for q, a in pairs]


def json_ld(fname, body):
    """검색엔진용 회사 정보. 홈에는 사이트 정보를, ERP 질문 쪽에는 질문과 답을 더한다."""
    graph = [ORG_LD]
    if fname == "index.html":
        graph.append({"@type": "WebSite", "@id": SITE + "/#site", "name": "제이디엔드",
                      "url": SITE + "/", "inLanguage": "ko-KR",
                      "publisher": {"@id": SITE + "/#org"}})
    if fname == "erp-faq.html":
        graph.append({"@type": "FAQPage", "@id": SITE + "/erp-faq#faq",
                      "mainEntity": faq_ld(body)})
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return '\n<script type="application/ld+json">' + data.replace("</", "<\\/") + "</script>"


def head(title, desc, path, page_class="", extra=""):
    canon = SITE + "/" + slug(path)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow">

<meta property="og:type" content="website">
<meta property="og:site_name" content="제이디엔드">
<meta property="og:locale" content="ko_KR">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/og.png">

<!-- 네이버 서치어드바이저 소유 확인 — 지우지 말 것 -->
<meta name="naver-site-verification" content="40846d9a0128c9a524df2f964142ae9e33ccc588">

<meta name="theme-color" content="#14293D">

<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable.min.css">
<link rel="stylesheet" href="/css/style.css">

<script src="/js/main.js" defer></script>{extra}
</head>
<body{(' class="' + page_class + '"') if page_class else ''}>

<a class="skip" href="#main">본문 바로가기</a>
"""


def is_ext(href):
    return href.startswith("http")


def nav_label(label):
    """메뉴 이름 + 한 줄 설명. 설명이 없으면 이름만."""
    desc = NAV_DESC.get(label)
    if not desc:
        return f'<span class="nav-t">{label}</span>'
    return (f'<span class="nav-t">{label}</span>'
            f'<span class="nav-d">{desc}</span>')


def nav_a(href, label, cur="", extra=""):
    """메뉴 링크 한 줄. 외부 주소면 새 창으로 열고 표시를 붙인다."""
    inner = nav_label(label)
    if is_ext(href):
        return (f'<a class="ext" href="{href}" target="_blank" rel="noopener"'
                f' aria-label="{label} — 외부 사이트">{inner}</a>')
    return f'<a href="/{href}"{cur}{extra}>{inner}</a>'


def header(active):
    links = ""
    for i, (href, label, subs) in enumerate(NAV):
        cur = ' aria-current="page"' if href == active else ""
        if not subs:
            links += f'        <li>{nav_a(href, label, cur)}</li>\n'
            continue
        sid = "sub%d" % i
        items = "".join(
            f'              <li><a href="{u}">{t}</a></li>\n' for u, t in subs)
        links += f"""        <li class="has-sub">
          {nav_a(href, label, cur, f' aria-haspopup="true" aria-expanded="false" aria-controls="{sid}"')}
          <button class="sub-toggle" type="button" aria-label="{label} 하위 메뉴" aria-expanded="false" aria-controls="{sid}"></button>
          <ul class="subnav" id="{sid}">
{items}          </ul>
        </li>\n"""
    return f"""
<header class="hdr">
  <div class="wrap hdr-in">
    <a class="hdr-logo hdr-wordmark" href="/" aria-label="제이디엔드 홈">
      <span class="wm-main">JDEND</span><span class="wm-sub">주식회사 제이디엔드</span>
    </a>

    <nav class="gnb" id="gnb" aria-label="주요 메뉴">
      <ul>
{links}      </ul>
    </nav>

    <div class="hdr-cta">
      <a class="hdr-tel" href="{TEL_L}">{TEL_D}</a>
      <a class="btn btn-ink" href="/contact.html">문의하기</a>
    </div>

    <button class="hdr-menu" type="button" id="menuBtn" aria-expanded="false" aria-controls="gnb" aria-label="메뉴 열기">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>
"""


def page_head(title, lead, eyebrow=None):
    eb = f'<p class="ph-eyebrow">{eyebrow}</p>' if eyebrow else ""
    return f"""
  <section class="ph">
    <div class="wrap">
      {eb}
      <h1>{title}</h1>
      <p class="ph-lead">{lead}</p>
    </div>
  </section>
"""


CTA_BAND = f"""
  <section class="cta">
    <div class="wrap cta-in">
      <div>
        <h2>어느 쪽이든 먼저 통화부터 하시면 됩니다.</h2>
        <p>렌터카 운영이든 법인 차량이든, 지금 상황을 들으면 어느 서비스가 맞는지 정리해 드립니다.</p>
      </div>
      <div class="cta-btns">
        <a class="btn btn-blue btn-lg" href="{TEL_L}">{TEL_D}</a>
        <a class="btn btn-ghost btn-lg" href="/contact.html">문의하기</a>
      </div>
    </div>
  </section>
"""


def footer():
    # 푸터는 좁아서 설명 없이 이름만 쓴다
    links = "".join(
        f'<li><a class="ext" href="{h}" target="_blank" rel="noopener">{l}</a></li>'
        if is_ext(h) else f'<li><a href="/{h}">{l}</a></li>'
        for h, l, _ in NAV)
    return f"""
<footer class="ftr">
  <div class="wrap ftr-in">
    <div class="ftr-brand">
      <p class="ftr-wm">JDEND</p>
      <p class="ftr-tag">차량 사업의 시스템과 자금, 그리고 관리</p>
    </div>

    <nav class="ftr-nav" aria-label="사이트 메뉴">
      <p class="ftr-h">사업</p>
      <ul>{links}</ul>
    </nav>

    <div class="ftr-info">
      <p class="ftr-h">회사 정보</p>
      <dl>
        <div><dt>상호</dt><dd>주식회사 제이디엔드</dd></div>
        <div><dt>대표이사</dt><dd>박동천</dd></div>
        <div><dt>사업자등록번호</dt><dd>766-86-02631</dd></div>
        <div><dt>주소</dt><dd>서울특별시 영등포구 여의대방로 379, 605호</dd></div>
        <div><dt>대표전화</dt><dd><a href="{TEL_L}">{TEL_D}</a></dd></div>
        <div><dt>이메일</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
      </dl>
    </div>
  </div>
  <div class="wrap ftr-legal">
    <!-- 대부업 오인 방지 — 이 문구는 지우지 말 것 -->
    <p>주식회사 제이디엔드는 영업용 차량 구입자금 대출 및 법인 자동차 리스·렌트를 <strong>중개</strong>합니다.
      실제 대출 심사와 승인은 각 금융사의 기준에 따라 결정되며, 신청이 승인을 보장하지 않습니다.</p>
  </div>
  <div class="wrap ftr-copy">
    <p>© 2026 주식회사 제이디엔드. All rights reserved.</p>
    <p class="ftr-legal-links"><a href="/terms.html">이용약관</a></p>
  </div>
</footer>

<div class="mbar">
  <a class="mbar-tel" href="{TEL_L}">전화 상담 {TEL_D}</a>
  <a class="mbar-form" href="/contact.html">문의하기</a>
</div>

</body>
</html>
"""


# ==========================================================================
# 홈
# ==========================================================================
INDEX = f"""
  <section class="hero hero-corp">
    <div class="wrap">
      <p class="hero-eyebrow">주식회사 제이디엔드</p>
      <h1>차량 사업의 시스템과 자금,<br>그리고 관리까지</h1>
      <p class="hero-sub">렌터카 회사에는 전용 ERP와 차량 구입자금을,
        법인 고객에는 차량 통합 관리를 제공합니다.
        차량이 도는 자리마다 필요한 것을 만듭니다.</p>
      <div class="hero-btns">
        <a class="btn btn-ink btn-lg" href="/contact.html">문의하기</a>
        <a class="btn btn-line btn-lg" href="{TEL_L}">{TEL_D}</a>
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <h2 class="h2">네 가지 사업</h2>
      <p class="sec-lead measure">렌터카 회사와 법인, 그리고 화물.
        차량으로 사업하는 곳이 막히는 지점은 각각 다릅니다.
        그 지점마다 다른 답을 준비했습니다.</p>

      <div class="biz">
        <article class="biz-erp">
          <p class="biz-tag">SaaS</p>
          <h3>렌터카 전용 클라우드 ERP</h3>
          <p class="biz-for">렌터카 회사</p>
          <p>렌터카 회계를 전문으로 다룹니다. 수납이 곧바로 회계로 이어져
            증차·감차를 감이 아니라 실시간 숫자로 결정합니다.
            보험·정기검사·수리 이력도 차량별로 남습니다.
            차량 대수와 무관하게 월 10만원이며, rentcarerp.com 에서 바로 쓰십니다.</p>
          <p class="biz-more"><a class="tlink" href="/erp.html">ERP 자세히 보기</a></p>
        </article>

        <article class="biz-fin">
          <p class="biz-tag">중개</p>
          <h3>영업용 차량 구입자금</h3>
          <p class="biz-for">렌터카 회사</p>
          <p>증차하고 싶은데 자금이 막힐 때, 금융사에 연결해 드립니다.
            ERP를 쓰시면 이미 쌓인 수납·차입금 데이터가 그대로 심사 자료가 됩니다.
            쓰지 않으셔도 승인 여부와 한도 조회는 도와드립니다.</p>
          <p class="biz-more"><a class="tlink" href="/finance.html">구입자금 자세히 보기</a></p>
        </article>

        <article class="biz-fc">
          <p class="biz-tag">서비스</p>
          <h3>플릿케어 — 법인 차량관리</h3>
          <p class="biz-for">법인 고객사</p>
          <p>법인차량 도입부터 화물 특장 승인, 운용리스 보험, 만기 손익 분석,
            분기별 현장관리까지 전담 창구 한 곳에서 받습니다.
            관리 대행 비용을 받지 않습니다.</p>
          <p class="biz-more"><a class="tlink" href="/fleetcare.html">플릿케어 자세히 보기</a></p>
        </article>

        <article class="biz-mt">
          <p class="biz-tag">플랫폼</p>
          <h3>마이트럭 — 화물차 리스 견적</h3>
          <p class="biz-for">화물 운송 사업자</p>
          <p>운용리스·금융리스·할부를 같은 조건으로 나란히 계산해 드립니다.
            전화번호를 남기지 않으셔도 영업일 1일 이내에 이메일로 견적서를 보내드립니다.
            영업 전화에 시달릴 일이 없습니다.</p>
          <p class="biz-more"><a class="tlink ext" href="{MYTRUCK_URL}" target="_blank" rel="noopener">mytruck.kr 에서 견적 요청</a></p>
        </article>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2">왜 한 회사가 이 네 가지를 하는가</h2>
      <div class="two">
        <div>
          <p class="lead">차량 산업에는 공급자와 수요자가 있습니다.
            렌터카 회사가 차를 사서 굴리고, 법인이 그 차를 빌려 씁니다.
            대부분의 업체는 이 중 한쪽만 봅니다.</p>
          <p class="lead">제이디엔드는 양쪽에서 일합니다.
            렌터카 회사의 장부와 자금 사정을 알고,
            법인 총무팀이 차량 때문에 무엇에 시달리는지도 압니다.
            <strong>한쪽에서 배운 것이 다른 쪽에서 쓰입니다.</strong></p>
          <p class="lead">렌터카 회사의 회계를 만들면서 차량 원가 구조를 알게 되고,
            그 지식이 법인 고객의 만기 손익 분석에 쓰입니다.
            법인 현장에서 듣는 불편이 다시 ERP 기능이 됩니다.</p>
        </div>
        <div class="note-card">
          <h3>두 갈래로 읽으시면 됩니다</h3>
          <ul class="ck">
            <li><strong>렌터카 회사</strong>라면 — 렌터카 ERP, 차량 구입자금</li>
            <li><strong>법인 고객사</strong>라면 — 플릿케어</li>
            <li><strong>화물 운송 사업자</strong>라면 — 마이트럭</li>
          </ul>
          <p class="note-more">어디에 해당하는지 모르시겠으면 전화 주세요.
            상황을 들으면 정리해 드립니다.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <h2 class="h2">회사 정보</h2>
      <div class="factgrid">
        <div><dt>상호</dt><dd>주식회사 제이디엔드</dd></div>
        <div><dt>대표이사</dt><dd>박동천</dd></div>
        <div><dt>사업자등록번호</dt><dd>766-86-02631</dd></div>
        <div><dt>사업 영역</dt><dd>렌터카 ERP, 차량금융 중개, 법인 차량관리, 화물차 리스 플랫폼</dd></div>
        <div><dt>주소</dt><dd>서울특별시 영등포구 여의대방로 379, 605호</dd></div>
        <div><dt>대표전화</dt><dd>{TEL_D}</dd></div>
      </div>
      <p class="sec-note">각 사업의 상세 내용은 위 메뉴에서 확인하실 수 있습니다.
        <a class="tlink" href="/about.html">회사소개 보기</a></p>
    </div>
  </section>
{CTA_BAND}
"""

# ==========================================================================
# 회사소개
# ==========================================================================
ABOUT = page_head(
    "회사소개",
    "차량으로 사업하는 회사가 막히는 지점에서 일합니다."
) + f"""
  <section class="sec" id="what">
    <div class="wrap two">
      <div>
        <h2 class="h2">하는 일</h2>
        <p class="lead">주식회사 제이디엔드는 차량관리 솔루션을 제공합니다.
          렌터카 회사에는 전용 ERP와 차량 구입자금 중개를,
          법인 고객에는 차량 통합 관리 서비스를 제공하고,
          화물차 리스 견적 플랫폼을 운영합니다.</p>
        <p class="lead">네 가지가 따로 있는 것처럼 보이지만 하나의 축으로 이어져 있습니다.
          <strong>차량이 회사의 자산으로 들어오고, 굴러가고, 빠져나가는 전 과정</strong>입니다.
          그 과정에서 돈과 서류가 어디서 막히는지가 저희가 다루는 문제입니다.</p>
      </div>
      <div class="factbox">
        <h3>한눈에</h3>
        <dl>
          <div><dt>상호</dt><dd>주식회사 제이디엔드</dd></div>
          <div><dt>대표이사</dt><dd>박동천</dd></div>
          <div><dt>사업자등록번호</dt><dd>766-86-02631</dd></div>
          <div><dt>주소</dt><dd>서울특별시 영등포구<br>여의대방로 379, 605호</dd></div>
          <div><dt>대표전화</dt><dd>{TEL_D}</dd></div>
          <div><dt>이메일</dt><dd>{MAIL}</dd></div>
        </dl>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2" id="biz">사업 구조</h2>
      <p class="sec-lead measure">차량 한 대가 렌터카 회사에 들어와 법인 고객에게 가기까지,
        각 단계에서 필요한 것을 만듭니다.</p>

      <ol class="steps">
        <li>
          <span class="step-n">1</span>
          <div><h3>렌터카 회사가 차를 산다</h3>
            <p>증차 자금이 필요합니다. 영업용 차량 구입자금을 금융사에 연결해 드립니다.
              ERP에 쌓인 수납·차입금 데이터가 그대로 심사 자료가 됩니다.</p></div>
        </li>
        <li>
          <span class="step-n">2</span>
          <div><h3>렌터카 회사가 차를 굴린다</h3>
            <p>계약·수납·회계·차량 이력이 따로 놉니다.
              전용 ERP로 수납이 회계로 이어지게 만들고, 경영자가 숫자를 직접 보게 합니다.</p></div>
        </li>
        <li>
          <span class="step-n">3</span>
          <div><h3>법인이 그 차를 빌려 쓴다</h3>
            <p>총무팀은 정비·보험·만기로 여러 곳에 전화를 돌립니다.
              플릿케어가 그 창구를 하나로 줄이고, 만기에는 손익을 계산해 드립니다.</p></div>
        </li>
        <li class="step-key">
          <span class="step-n">4</span>
          <div><h3>화물은 따로 본다</h3>
            <p>화물차는 특장이 붙고 금융 심사 기준도 다릅니다.
              마이트럭에서 리스·할부 조건을 비교하고, 특장 건은 플릿케어가 승인까지 진행합니다.</p>
            <p class="step-tag">양쪽을 다 보기 때문에 가능한 구조입니다</p></div>
        </li>
      </ol>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <h2 class="h2" id="howwork">일하는 방식</h2>
      <div class="svc svc-alt">
        <article>
          <h3>업종에 맞춘 것만 만듭니다</h3>
          <p>범용 솔루션을 가져다 붙이지 않습니다.
            렌터카 ERP는 렌터카 업무 흐름에만 맞췄고,
            플릿케어는 법인 총무 담당자가 실제로 겪는 일에서 출발했습니다.</p>
        </article>
        <article>
          <h3>범위를 먼저 밝힙니다</h3>
          <p>직접 하는 일과 중개·연결만 하는 일을 나눠 적습니다.
            대출은 중개이고 심사는 금융사가 합니다.
            "다 해드립니다"는 계약 후에 분쟁이 됩니다.</p>
        </article>
        <article>
          <h3>한 곳에서 배운 것을 다른 곳에 씁니다</h3>
          <p>렌터카 회사의 원가 구조를 알기 때문에 법인 고객의 만기 손익을 계산할 수 있고,
            법인 현장에서 듣는 불편이 다시 ERP 기능이 됩니다.</p>
        </article>
      </div>
    </div>
  </section>
""" + CTA_BAND

# ==========================================================================
# 렌터카 ERP
# ==========================================================================
ERP = page_head(
    "렌터카 전용 클라우드 ERP",
    "렌터카 회계를 전문으로 다룹니다. 증차와 감차를 감이 아니라 숫자로 결정하십시오.",
    "JDEND ERP"
) + """
  <section class="sec">
    <div class="wrap">
      <div class="statrow">
        <div><p class="stat-n">8개</p><p class="stat-l">핵심 관리 모듈</p></div>
        <div><p class="stat-n">월 10만원</p><p class="stat-l">차량 대수 무관 단일 요금</p></div>
        <div><p class="stat-n">1개월</p><p class="stat-l">무료 체험 후 결제</p></div>
      </div>

      <div class="erpbar">
        <div>
          <p class="erpbar-l">서비스 접속 주소</p>
          <p class="erpbar-u">rentcarerp.com</p>
          <p class="erpbar-d">설치 없이 브라우저에서 바로 씁니다. 이미 쓰고 계시면 여기로 로그인하세요.</p>
        </div>
        <a class="btn btn-blue btn-lg" href="https://rentcarerp.com" target="_blank" rel="noopener">ERP 접속</a>
      </div>

      <h2 class="h2" id="service">증차와 감차, 감으로 결정하고 계십니까</h2>
      <p class="sec-lead measure">차를 몇 대 더 넣을지, 어느 차를 뺄지는 회사의 현금 흐름을 바꾸는 결정입니다.
        그런데 판단할 숫자가 손에 없으면 결국 감으로 정하게 됩니다.
        JDEND ERP는 렌터카 회계를 전문으로 다루는 프로그램입니다.
        매출과 차입금, 미수금과 손익을 실시간으로 보고 결정하실 수 있습니다.</p>

      <div class="pair">
        <div class="layer layer-new">
          <p class="layer-h">01 · 의사결정</p>
          <p class="layer-s">정확한 회계 데이터로 결정합니다</p>
          <p class="layer-d">계약과 수납이 입력되는 순간 전표가 만들어집니다.
            월말이나 세무사의 회신을 기다리지 않아도 지금 숫자를 볼 수 있습니다.</p>
          <ul class="ck">
            <li>수납 → 회계 전표 자동 생성</li>
            <li>손익계산서 · 재무상태표 실시간 조회</li>
            <li>매출 · 차입금 · 미수금 · 자금일보 한 화면</li>
            <li>증차 · 감차 판단에 필요한 숫자를 그 자리에서 확인</li>
          </ul>
        </div>
        <div class="layer layer-new">
          <p class="layer-h">02 · 기록 관리</p>
          <p class="layer-s">차량에 붙는 일들을 기록으로 남깁니다</p>
          <p class="layer-d">보험 갱신일과 정기검사일이 담당자 머릿속에만 있으면 언젠가 빠집니다.
            차량마다 기록으로 남기고, 때가 되면 화면이 먼저 알려 드립니다.</p>
          <ul class="ck">
            <li>차량별 보험 가입 · 갱신일 관리</li>
            <li>정기검사 주기와 만료일 관리</li>
            <li>수리 · 정비 이력 누적 기록</li>
            <li>만기 임박 건 대시보드 알림</li>
          </ul>
        </div>
      </div>
      <p class="sec-note">초기 데이터 셋팅은 제이디엔드가 직접 등록해 드리므로,
        도입 첫날부터 숫자를 볼 수 있습니다.</p>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2">숫자가 없으면 경영자가 세 가지를 떠안습니다</h2>
      <p class="sec-lead measure">차량과 계약은 늘어나는데 그 숫자가 회계로 이어지지 않을 때 생기는 일입니다.</p>
      <div class="target">
        <article>
          <h3>재무 리스크</h3>
          <p>재무제표를 세무사에게만 의존하게 됩니다.
            등록 누락이나 오류를 경영자가 검증할 방법이 없고, 잘못된 숫자 위에서 의사결정이 내려집니다.</p>
        </article>
        <article>
          <h3>자금 리스크</h3>
          <p>매출·차입금·미납금이 한 화면에 없습니다.
            증차와 상환 계획을 감으로 판단하게 되고, 자금 경색을 뒤늦게 발견합니다.</p>
        </article>
        <article>
          <h3>운영 리스크</h3>
          <p>보험 미가입이나 정기검사 누락이 걸러지지 않습니다.
            무보험 사고 한 건, 과태료 한 건이 연간 시스템 비용을 훌쩍 넘습니다.</p>
        </article>
      </div>
      <p class="sec-note">세 가지 모두 <strong>기록이 남지 않아서</strong> 생기는 문제입니다.
        기능이 아니라 데이터의 문제입니다.</p>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <h2 class="h2" id="features">8가지 핵심 모듈</h2>
      <div class="svc">
        <article><h3>대시보드</h3>
          <p>실시간 KPI, 만기임박 계약, 보험 갱신 알림, 미수금 현황을 한 화면에서 봅니다.</p></article>
        <article><h3>계약관리</h3>
          <p>장기·단기·월렌트 계약을 통합 관리하고 청구서를 자동 발행합니다.</p></article>
        <article><h3>수납관리</h3>
          <p>미수금을 실시간 추적하고, 완납되는 순간 상태가 자동으로 바뀝니다.</p></article>
        <article><h3>회계·전표</h3>
          <p>업무 이벤트마다 전표가 자동 생성되고 손익계산서·재무상태표를 즉시 조회합니다.</p></article>
        <article><h3>차량관리</h3>
          <p>차량별 취득가·감가상각 자동 계산, 보험 만기 알림, 선수금 전표 연동.</p></article>
        <article><h3>고객관리</h3>
          <p>법인·개인 고객 통합 관리, 사업자번호 중복 차단, 전체 계약 이력 조회.</p></article>
        <article><h3>법무관리</h3>
          <p>소송 현황과 법무비용이 회계 전표와 자동 연동됩니다. 별도 장부가 필요 없습니다.</p></article>
        <article><h3>권한관리</h3>
          <p>회사관리자·책임자·실무자 3단계 접근 통제, 다중 지점 독립 운영 지원.</p></article>
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <h2 class="h2">도입 기대효과</h2>
      <p class="sec-lead measure">수기로 나눠 처리하던 업무가 하나로 이어지면 이렇게 달라집니다.</p>
      <div class="effect5">
        <div><p class="eff-n">70%</p><p class="eff-l">청구·수납 처리 시간 단축</p></div>
        <div><p class="eff-n">0건</p><p class="eff-l">자동 추적으로 미수금 누락 방지</p></div>
        <div><p class="eff-n">즉시</p><p class="eff-l">손익·재무제표 실시간 조회</p></div>
        <div><p class="eff-n">1인</p><p class="eff-l">기존 3인 업무를 1인이 커버</p></div>
        <div><p class="eff-n">100%</p><p class="eff-l">업데이트 자동 반영, 추가 비용 없음</p></div>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2" id="pricing">요금제</h2>
      <div class="two">
        <div class="pricebox pricebox-blue">
          <p class="price-label">JDEND ERP</p>
          <p class="price-num">월 100,000원</p>
          <p class="price-d">차량 대수 무관 · 전 기능 포함</p>
          <p class="price-d">차량이 10대든 500대든 요금은 같습니다.
            등급을 나누지 않았고, 대수가 늘어도 요금이 오르지 않습니다.</p>
        </div>
        <div class="note-card">
          <h3>포함되는 것</h3>
          <ul class="ck">
            <li>8개 모듈 전 기능, 무제한 차량 등록</li>
            <li>다중 지점 통합 관리, 3단계 권한</li>
            <li>초기 온보딩 지원 (데이터 셋팅 대행)</li>
            <li>기능 업데이트 무상</li>
            <li>이메일·전화 CS 지원, 세금계산서 발행</li>
          </ul>
          <p class="note-more">1개월 무료로 써보고 결정하시면 됩니다. 설치 없이 바로 사용합니다.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="sec" id="howto-sec">
    <div class="wrap">
      <h2 class="h2" id="howto">도입 절차</h2>
      <p class="sec-lead measure">신청부터 서비스 이용까지 1~2 영업일이면 충분합니다.</p>
      <ol class="rev">
        <li><p class="rev-t">도입 신청</p><p class="rev-d">요금제 구분 없이 월 10만원 단일 요금으로 신청합니다.</p></li>
        <li><p class="rev-t">정보 입력</p><p class="rev-d">회사명·담당자·연락처·이메일을 입력합니다.</p></li>
        <li><p class="rev-t">카드 등록</p><p class="rev-d">1개월 무료 후 매월 자동결제됩니다.</p></li>
        <li><p class="rev-t">계정 발급</p><p class="rev-d">확인 후 1~2 영업일 내 이메일로 계정 정보를 안내드립니다.</p></li>
        <li><p class="rev-t">서비스 이용</p><p class="rev-d">rentcarerp.com 으로 접속해 데이터 입력 즉시 운영을 시작합니다.</p></li>
      </ol>
      <p class="sec-note">도입·요금·기능·보안에 대해 자주 받는 질문을 따로 정리해 두었습니다.
        <a class="tlink" href="/erp-faq.html">ERP 자주 묻는 질문 보기</a></p>
    </div>
  </section>
""" + CTA_BAND

# ==========================================================================
# 차량 구입자금
# ==========================================================================
FINANCE = page_head(
    "영업용 차량 구입자금",
    "증차하고 싶은데 자금이 막힐 때, 금융사에 연결해 드립니다.",
    "중개 서비스"
) + """
  <section class="sec">
    <div class="wrap">
      <div class="warnbox">
        <p><strong>주식회사 제이디엔드는 영업용 차량 구입자금 대출 및 법인 자동차 리스·렌트를 중개합니다.</strong>
          실제 대출 심사와 승인은 각 금융사의 기준에 따라 결정되며, 신청이 승인을 보장하지 않습니다.
          제이디엔드는 대부업자가 아니며 직접 자금을 대여하지 않습니다.</p>
      </div>

      <h2 class="h2" id="how">두 가지 경로가 있습니다</h2>
      <p class="sec-lead measure">ERP를 쓰고 계시면 이미 쌓인 데이터가 그대로 심사 자료가 됩니다.
        쓰지 않으셔도 신청과 한도 조회는 도와드립니다.</p>

      <div class="two">
        <div class="path path-a">
          <p class="path-tag">경로 A · ERP 사용 업체</p>
          <h3>ERP 화면에서 바로 신청</h3>
          <p>ERP 안의 대출신청 메뉴에서 신청하면 심사·승인·한도 확인까지 이어집니다.
            이미 등록된 수납·차입금·차량 데이터가 그대로 심사 자료로 활용되어,
            따로 서류를 만들 필요가 없습니다.</p>
          <ul class="ck">
            <li>수납·차입금 데이터 자동 활용</li>
            <li>서류 재작성 없이 신청</li>
            <li>심사 결과·한도를 ERP에서 확인</li>
          </ul>
        </div>
        <div class="path path-b">
          <p class="path-tag">경로 B · ERP 미사용 업체</p>
          <h3>ERP 없이도 신청 가능</h3>
          <p>JDEND ERP를 사용하지 않으셔도 대출 신청, 승인 여부, 한도 부여 여부를 확인해 드립니다.
            먼저 자금 문제부터 해결하시고, ERP는 필요할 때 도입하셔도 됩니다.</p>
          <ul class="ck">
            <li>가입 없이 상담·신청 가능</li>
            <li>승인 여부 및 한도 조회</li>
            <li>전화·이메일로 바로 접수</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2" id="steps">신청 절차</h2>
      <ol class="rev">
        <li><p class="rev-t">신청</p><p class="rev-d">ERP 화면 또는 전화·이메일로 접수합니다.</p></li>
        <li><p class="rev-t">자료 확인</p><p class="rev-d">수납·차입금 데이터를 검토해 제출 자료를 정리합니다.</p></li>
        <li><p class="rev-t">심사</p><p class="rev-d">금융사에서 자체 기준으로 심사를 진행합니다.</p></li>
        <li><p class="rev-t">승인·한도</p><p class="rev-d">결과와 한도를 안내해 드립니다.</p></li>
      </ol>
      <p class="sec-note">심사와 승인은 금융사가 결정합니다.
        제이디엔드는 자료를 정리해 연결하고 진행 상황을 알려드리는 역할입니다.</p>
    </div>
  </section>
""" + CTA_BAND

# ==========================================================================
# 플릿케어
# ==========================================================================
FLEETCARE = page_head(
    "플릿케어 — 법인 차량관리",
    "법인차량 도입부터 화물 특장, 보험, 만기 관리까지 단 하나의 전담 창구.",
    "법인 고객 대상 서비스"
) + """
  <section class="sec">
    <div class="wrap two">
      <div>
        <h2 class="h2" id="what">법인 전용 플릿 에이전트</h2>
        <p class="lead">법인 총무 담당자의 부담은 일이 많다는 데 있지 않습니다.
          정비는 공업사, 보험은 보험사, 만기는 캐피탈사로
          매번 다른 곳에 전화해야 한다는 데 있습니다.</p>
        <p class="lead">플릿케어는 그 연락처를 하나로 줄입니다.
          계약 전 조건 비교부터 계약 이후 보험 갱신, 만기 손익 분석,
          분기별 현장관리까지 담당자 한 명이 이어서 맡습니다.</p>
        <p class="lead">장기렌트와 리스가 중심이고, 할부가 맞는 경우라면
          할부로 진행하도록 돕습니다. 세 방식을 같은 차·같은 기간으로
          계산해 비교표로 드립니다.</p>
        <p class="lead"><strong>차량관리 대행 비용은 받지 않습니다.</strong></p>
        <div class="hero-btns">
          <a class="btn btn-green btn-lg" href="https://fleetcare.co.kr/" target="_blank" rel="noopener">플릿케어 사이트 바로가기</a>
        </div>
      </div>
      <div class="note-card note-green">
        <h3>플릿케어가 맡는 것</h3>
        <ul class="ck">
          <li>리스 · 렌탈 · 할부 조건 비교와 계약 대행</li>
          <li>화물·특장 승인, 특장비 리스료 포함</li>
          <li>원상복구 없는 반납 조건 확보</li>
          <li>운용리스 보험 가입·갱신 관리</li>
          <li>만기 손익 분석 리포트</li>
          <li>납기 역산 차량 교체 일정</li>
          <li>분기별 현장 방문과 보고</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2" id="target">이런 기업에서 찾으십니다</h2>
      <div class="target">
        <article>
          <h3>법인차량 도입·교체를 검토 중인 재무·총무 담당자</h3>
          <p>어느 금융사가 유리한지, 지금 받은 견적이 좋은 조건인지 판단하기 어려운 경우입니다.</p>
        </article>
        <article>
          <h3>특장·외주장착으로 출고가 지연되는 물류·제조 기업</h3>
          <p>장착업체와 금융사 사이에서 서류와 사양 확인이 오가며 시간이 흘러가는 경우입니다.</p>
        </article>
        <article>
          <h3>운용리스 보험 관리가 버거운 기업</h3>
          <p>차량마다 갱신일이 달라 매번 챙기기 어려운 경우입니다.</p>
        </article>
      </div>
      <p class="sec-note">플릿케어는 별도 사이트에서 자세히 안내하고 있습니다.
        <a class="tlink" href="https://fleetcare.co.kr/" target="_blank" rel="noopener">fleetcare.co.kr</a></p>
    </div>
  </section>
""" + CTA_BAND

# ==========================================================================

# ==========================================================================
# 문의
# ==========================================================================
CONTACT = page_head(
    "문의",
    "어느 사업이든 이 창구로 오시면 됩니다. 상황을 들으면 맞는 서비스로 안내해 드립니다."
) + f"""
  <section class="sec">
    <div class="wrap">
      <div class="contact">
        <div class="contact-call">
          <p class="call-label">전화 상담</p>
          <a class="call-num" href="{TEL_L}">{TEL_D}</a>
          <p class="call-time">평일 09:00 – 18:00 (점심 12:00 – 13:00)</p>
          <p class="call-hint">토·일·공휴일은 휴무입니다.
            어느 사업에 해당하는지 모르셔도 괜찮습니다.
            지금 상황을 말씀해 주시면 정리해 드립니다.</p>
          <hr class="call-rule">
          <p class="call-mail">이메일 <a href="mailto:{MAIL}">{MAIL}</a></p>
        </div>

        <div class="contact-form">
          <form id="contactForm" novalidate>
            <p class="form-lead">담당자명과 연락처만 필수입니다. 1영업일 내 연락드립니다.</p>

            <div class="field">
              <label for="topic">문의 분야 <span class="req">필수</span></label>
              <select id="topic" name="topic" required aria-required="true">
                <option value="">선택해 주세요</option>
                <option value="렌터카 ERP">렌터카 ERP 도입</option>
                <option value="차량 구입자금">영업용 차량 구입자금</option>
                <option value="플릿케어">플릿케어 (법인 차량관리)</option>
                <option value="마이트럭">마이트럭 (화물차 리스)</option>
                <option value="기타">기타 · 잘 모르겠음</option>
              </select>
            </div>

            <div class="row2">
              <div class="field">
                <label for="company">회사명 <span class="opt">선택</span></label>
                <input type="text" id="company" name="company" autocomplete="organization">
              </div>
              <div class="field">
                <label for="name">담당자명 <span class="req">필수</span></label>
                <input type="text" id="name" name="name" autocomplete="name" required aria-required="true">
              </div>
            </div>

            <div class="row2">
              <div class="field">
                <label for="phone">연락처 <span class="req">필수</span></label>
                <input type="tel" id="phone" name="phone" autocomplete="tel" inputmode="tel" required aria-required="true" placeholder="010-0000-0000">
              </div>
              <div class="field">
                <label for="email">이메일 <span class="opt">선택</span></label>
                <input type="email" id="email" name="email" autocomplete="email">
              </div>
            </div>

            <div class="field">
              <label for="message">문의 내용 <span class="opt">선택</span></label>
              <textarea id="message" name="message" rows="4" placeholder="관리 차량 대수, 지금 쓰시는 프로그램, 필요한 자금 규모 등 아시는 만큼만 적어 주세요."></textarea>
            </div>

            <div class="hp" aria-hidden="true">
              <label for="website">웹사이트</label>
              <input type="text" id="website" name="website" tabindex="-1" autocomplete="off">
            </div>

            <div class="consent">
              <input type="checkbox" id="agree" name="agree" required aria-required="true">
              <label for="agree">개인정보 수집·이용에 동의합니다.
                <span class="consent-d">수집 항목: 회사명, 담당자명, 연락처, 이메일, 문의 내용 ·
                  이용 목적: 상담 회신 · 보유 기간: 상담 종료 후 1년.
                  동의를 거부하실 수 있으며, 이 경우 전화로 상담해 주세요.</span>
              </label>
            </div>

            <p class="form-err" id="formError" role="alert" hidden></p>

            <button type="submit" class="btn btn-ink btn-lg btn-full" id="submitBtn">문의하기</button>
          </form>

          <div class="form-done" id="formDone" hidden role="status">
            <p class="done-t">접수됐습니다. 1영업일 내 연락드리겠습니다.</p>
            <p class="done-d">급하시면 <a href="{TEL_L}">{TEL_D}</a>으로 전화 주세요.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2">사업별 안내</h2>
      <div class="biz biz-compact">
        <article class="biz-erp">
          <h3>렌터카 ERP</h3>
          <p>1개월 무료로 써보고 결정하시면 됩니다. 관리 차량 대수를 알려주세요.
            이미 쓰고 계시면 <a href="https://rentcarerp.com" target="_blank" rel="noopener">rentcarerp.com</a> 으로 접속하세요.</p>
          <p class="biz-more"><a class="tlink" href="/erp.html">ERP 안내</a></p>
        </article>
        <article class="biz-fin">
          <h3>차량 구입자금</h3>
          <p>ERP 사용 여부와 관계없이 상담해 드립니다. 필요한 금액과 증차 계획을 알려주세요.</p>
          <p class="biz-more"><a class="tlink" href="/finance.html">구입자금 안내</a></p>
        </article>
        <article class="biz-fc">
          <h3>플릿케어</h3>
          <p>차량 대수와 만기일만 알려주시면 됩니다. 관리 대행 비용은 받지 않습니다.</p>
          <p class="biz-more"><a class="tlink" href="/fleetcare.html">플릿케어 안내</a></p>
        </article>
        <article class="biz-mt">
          <h3>마이트럭</h3>
          <p>차종과 조건을 남기시면 영업일 1일 이내에 이메일로 견적서를 보내드립니다.
            전화번호는 남기지 않으셔도 됩니다.</p>
          <p class="biz-more"><a class="tlink ext" href="{MYTRUCK_URL}" target="_blank" rel="noopener">mytruck.kr 바로가기</a></p>
        </article>
      </div>
    </div>
  </section>
"""

# ==========================================================================
# ERP 자주 묻는 질문
# ==========================================================================
ERP_FAQ = page_head(
    "ERP 자주 묻는 질문",
    "도입 절차, 요금과 결제, 기능, 보안까지 가장 많이 받는 질문입니다.",
    "JDEND ERP"
) + """
  <section class="sec">
    <div class="wrap">
      <h2 class="h2">서비스 일반</h2>
      <div class="qalist">
        <details class="qa" open>
          <summary>ERP가 무엇인가요? 저희 렌터카 회사에도 꼭 필요한가요?</summary>
          <div class="qa-a"><p>ERP(Enterprise Resource Planning)는 고객·차량·계약·수납·회계 등 회사 업무 전반을 하나의 시스템으로 통합 관리하는 소프트웨어입니다. 지금까지 엑셀 파일이나 수기 장부로 나눠서 관리하던 업무를 한 화면에서 처리할 수 있게 됩니다. 특히 렌터카 업종은 차량 대수가 늘어날수록 계약·수납·정비 이력이 복잡해지기 때문에, 대수가 10대만 넘어도 ERP 도입 효과를 체감하시는 경우가 많습니다. 오류 없이 빠르게 업무를 처리하고 싶다면, 렌터카 전용 ERP는 선택이 아닌 필수입니다.</p></div>
        </details>

        <details class="qa">
          <summary>JDEND ERP는 왜 렌터카에 특화되어 있나요?</summary>
          <div class="qa-a"><p>일반 ERP는 제조·유통·서비스 등 다양한 업종을 동시에 지원하도록 설계되어, 렌터카 업무에 꼭 필요한 기능이 빠져 있거나 별도 커스터마이징 비용이 발생합니다. JDEND ERP는 처음부터 렌터카 전문 솔루션으로 설계되어, 차량 발주·선급·등록·배차, 계약 만기·중도상환 관리, 차입금 스케줄, 보험 만기 추적, 정비·검사 이력, 연체 및 미수 관리까지 렌터카 운영에 필요한 모든 흐름을 기본으로 제공합니다. 별도 개발 없이 도입 즉시 실무에 활용 가능합니다.</p></div>
        </details>

        <details class="qa">
          <summary>다른 렌터카 솔루션과 비교했을 때 JDEND ERP만의 차별점은 무엇인가요?</summary>
          <div class="qa-a"><p>JDEND ERP의 가장 큰 차별점은 회계 자동화입니다. 계약 체결·수납·중도상환·보험·정비 등 업무 이벤트가 발생할 때마다 전표가 자동으로 생성되어, 별도 회계 프로그램 없이 재무상태표와 손익계산서를 실시간으로 확인할 수 있습니다. 또한 은행 거래내역 파일을 업로드하면 수납 내역과 자동 매칭되는 기능, 청구서·세금계산서 직접 발행, 일일 자금일보 출력 등 경리 담당자의 반복 업무를 크게 줄여 줍니다. 사용자 권한 관리를 통해 지점별·역할별로 접근 범위를 세분화할 수 있는 점도 타 솔루션과 구분되는 강점입니다.</p></div>
        </details>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2">도입 / 시작</h2>
      <div class="qalist">
        <details class="qa">
          <summary>도입까지 어떤 절차로 진행되나요?</summary>
          <div class="qa-a"><p>도입 신청 → 정보 입력 → 카드 등록 → 계정 발급 → 서비스 이용 다섯 단계입니다. 요금제 구분 없이 월 10만원 단일 요금으로 신청하시고, 회사명·담당자·연락처·이메일을 입력한 뒤 카드를 등록하시면 됩니다. 1개월 무료 이후 매월 자동결제됩니다. 카드 등록이 확인되면 1~2 영업일 내에 이메일로 계정 정보를 안내드리고, 브라우저에서 바로 접속해 데이터 입력 즉시 운영을 시작하실 수 있습니다. 초기 기초 데이터 세팅은 제이디엔드가 직접 등록해 드립니다.</p></div>
        </details>

        <details class="qa">
          <summary>기존에 엑셀이나 다른 프로그램으로 관리하던 데이터를 이전할 수 있나요?</summary>
          <div class="qa-a"><p>네, 기존 데이터 이전을 지원합니다. 고객 정보·차량 정보·계약 이력 등 핵심 데이터는 엑셀 파일을 제공해 주시면 담당자가 시스템에 일괄 등록하는 방식으로 진행됩니다. 다만 데이터 형식이나 항목 구성에 따라 작업 범위와 기간이 달라질 수 있으므로, 상담 단계에서 현재 보유 데이터의 현황을 함께 공유해 주시면 더 정확한 안내가 가능합니다. 이전 과정에서 발생하는 오류는 담당자가 직접 확인하고 수정해 드립니다.</p></div>
        </details>

        <details class="qa">
          <summary>직원들이 컴퓨터를 잘 못 다뤄도 사용할 수 있나요? 별도 교육이 필요한가요?</summary>
          <div class="qa-a"><p>JDEND ERP는 렌터카 실무 흐름에 맞춰 화면을 구성했기 때문에, 메뉴 이름과 버튼 위치가 직관적입니다. 전산에 익숙하지 않은 경리·관리 직원도 기본 업무(계약 등록, 수납 처리, 청구서 발행 등)는 1~2일 안에 익히시는 경우가 대부분입니다. 도입 시 기본 사용 안내를 무상으로 제공하며, 이후 추가적으로 궁금한 사항은 이메일·전화로 CS팀에 문의하시면 빠르게 안내해 드립니다. 별도 현장 방문 교육이 필요하신 경우에는 별도 협의 후 지원 가능합니다.</p></div>
        </details>
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <h2 class="h2">요금 / 결제</h2>
      <div class="qalist">
        <details class="qa">
          <summary>요금제별 차이가 무엇인가요? 어떤 요금제를 선택해야 할까요?</summary>
          <div class="qa-a"><p>요금제를 나누지 않습니다. 차량 대수와 상관없이 월 100,000원 단일 요금이며 전 기능을 제한 없이 쓰실 수 있습니다. 차량이 10대든 500대든 요금은 같고, 대수가 늘어도 요금이 오르지 않습니다. 사업이 커질 때 요금제를 다시 고민하지 않으셔도 됩니다.</p></div>
        </details>

        <details class="qa">
          <summary>계약 기간이 정해져 있나요? 중도에 해지하면 어떻게 되나요?</summary>
          <div class="qa-a"><p>JDEND ERP는 월 단위 구독 방식으로 운영됩니다. 최소 약정 기간 및 계약 기간에 대한 세부 조건은 도입 상담 시 안내해 드리며, 구체적인 해지 절차와 환불 정책도 그 시점에 확인하실 수 있습니다. 서비스 해지를 원하실 경우 jdgp@jdgp.co.kr 또는 전화(010-5660-7213)로 먼저 문의해 주시면 빠르게 안내해 드립니다.</p></div>
        </details>

        <details class="qa">
          <summary>결제 방법은 어떻게 되나요? 세금계산서 발행이 가능한가요?</summary>
          <div class="qa-a"><p>도입 신청 시 카드를 등록하시면 1개월 무료 이후 매월 자동결제됩니다. 법인·사업자 고객 모두 세금계산서 발행이 가능하며, 요청하시면 담당자가 처리해 드립니다.</p></div>
        </details>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2">기능 관련</h2>
      <div class="qalist">
        <details class="qa">
          <summary>계약할 때마다 회계 전표를 직접 입력해야 하나요?</summary>
          <div class="qa-a"><p>아닙니다. JDEND ERP는 업무 이벤트에 따라 전표가 자동으로 생성됩니다. 계약 체결, 수납 처리, 중도상환, 보험료 납입, 정비비 지출, 법무 비용 발생 등 주요 이벤트가 발생할 때마다 해당 회계 계정으로 전표가 자동 생성되며, 관리자가 전표 승인 화면에서 검토 후 확정하는 구조입니다. 전표에 사용할 계정명은 '기타계정관리' 메뉴에서 사업체 상황에 맞게 직접 설정할 수 있어, 세무사·회계사와 맞춘 계정 체계를 그대로 적용할 수 있습니다.</p></div>
        </details>

        <details class="qa">
          <summary>세금계산서나 청구서를 시스템에서 바로 발행할 수 있나요?</summary>
          <div class="qa-a"><p>네, 가능합니다. '수납관리 > 청구관리' 메뉴에서 청구서 생성 및 발행, 세금계산서 발행을 시스템 내에서 직접 처리할 수 있습니다. 고객별 계약 정보와 수납 스케줄이 연동되어 있기 때문에, 별도로 금액을 계산하거나 수기로 작성하지 않아도 됩니다. 발행 이력은 시스템에 자동 저장되어 나중에 조회하거나 재출력하는 것도 간편합니다.</p></div>
        </details>

        <details class="qa">
          <summary>기존 거래 은행 입출금 내역을 ERP와 연동할 수 있나요?</summary>
          <div class="qa-a"><p>직접 API 연동보다는 파일 업로드 방식을 지원합니다. '수납관리 > 은행내역업로드' 메뉴에서 은행에서 다운로드한 거래내역 파일을 업로드하면, 시스템이 기존 수납 스케줄과 자동으로 매칭해 입금 여부를 반영합니다. 이 방식은 특정 은행에 종속되지 않고 다양한 금융기관의 내역을 처리할 수 있어 실용적입니다. 매칭이 되지 않는 건은 담당자가 수동으로 확인·처리할 수 있습니다.</p></div>
        </details>

        <details class="qa">
          <summary>지점이 여러 개인 경우에도 하나의 시스템으로 관리할 수 있나요?</summary>
          <div class="qa-a"><p>네, 다중 지점 운영을 지원합니다. '총괄관리 > 사용자관리' 메뉴에서 직원별·지점별로 계정을 생성하고 접근 권한을 다르게 설정할 수 있습니다. 예를 들어 지점 직원은 해당 지점의 계약·수납 업무만 처리하고, 본사 관리자는 전 지점 현황과 회계 데이터를 통합 조회하는 방식으로 운영할 수 있습니다. 사용자 권한은 역할과 범위를 세분화할 수 있어 정보 보안과 업무 분리를 동시에 달성할 수 있습니다.</p></div>
        </details>
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <h2 class="h2">보안 / 데이터</h2>
      <div class="qalist">
        <details class="qa">
          <summary>고객 개인정보와 계약 데이터는 얼마나 안전하게 관리되나요?</summary>
          <div class="qa-a"><p>JDEND ERP는 인터넷망에서 운영되는 SaaS 서비스로, 데이터 전송 구간은 HTTPS 암호화를 적용하고 있습니다. 사용자 계정별 접근 권한을 엄격하게 분리하여, 권한이 없는 직원은 다른 지점이나 관리자 메뉴에 접근할 수 없습니다. 개인정보 처리 방침은 「개인정보 보호법」을 준수하며, 고객 데이터는 서비스 제공 목적 외에는 사용하지 않습니다. 보안 정책의 세부 사항은 도입 계약 시 제공되는 약관과 개인정보 처리방침 문서에서 확인하실 수 있습니다.</p></div>
        </details>

        <details class="qa">
          <summary>데이터 백업은 어떻게 이루어지나요? 실수로 잘못 입력한 데이터를 복구할 수 있나요?</summary>
          <div class="qa-a"><p>데이터베이스 백업은 정기적으로 자동 수행됩니다. 백업 주기, 보관 기간, 복구 요청 절차의 세부 사항은 현재 인프라 운영 방식에 따라 확정된 내용을 도입 상담 시 정확히 안내해 드립니다. 잘못 입력한 데이터는 대부분의 경우 해당 화면에서 직접 수정하거나 담당 CS팀에 복구를 요청하실 수 있습니다. 대용량 오류 입력이나 일괄 수정이 필요한 경우에는 별도로 문의해 주시면 지원 가능 여부를 확인해 드립니다.</p></div>
        </details>

        <details class="qa">
          <summary>서버는 어디에 위치하나요? 국내 서버를 사용하나요?</summary>
          <div class="qa-a"><p>현재 JDEND ERP 서버 위치 및 인프라 구성에 대한 세부 사항은 확인 후 정확하게 안내해 드릴 수 있습니다. 서버 위치, 클라우드 제공사, 가용성(업타임) 보장 등 인프라 관련 사항이 중요한 경우 도입 상담 시 해당 내용을 명확히 요청해 주시면 담당자가 상세히 답변드립니다. jdgp@jdgp.co.kr 또는 010-5660-7213으로 문의해 주세요.</p></div>
        </details>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2">지원 / 유지보수</h2>
      <div class="qalist">
        <details class="qa">
          <summary>시스템에 문제가 생기면 얼마나 빨리 해결해 주나요?</summary>
          <div class="qa-a"><p>장애 발생 시 이메일(jdgp@jdgp.co.kr) 또는 전화(010-5660-7213 / 02-6925-0516)로 신고해 주시면 담당자가 우선 확인 후 대응합니다. 업무에 직접 영향을 주는 장애(수납 처리 불가, 데이터 조회 오류 등)는 최대한 빠르게 처리하는 것을 원칙으로 하고 있습니다. 단순 사용 문의는 CS팀이 이메일 또는 유선으로 신속하게 안내합니다. 정식 SLA(서비스 수준 협약) 조건은 도입 계약 시 확인하시기 바랍니다.</p></div>
        </details>

        <details class="qa">
          <summary>기능 업데이트는 어떻게 이루어지나요? 업데이트 비용이 별도로 발생하나요?</summary>
          <div class="qa-a"><p>JDEND ERP는 SaaS 방식으로 제공되므로, 기능 업데이트와 버그 수정은 별도 비용 없이 자동으로 반영됩니다. 고객사에서 새 버전을 별도 설치할 필요 없이 시스템에 접속하는 것만으로 최신 기능을 사용할 수 있습니다. 업데이트 내용 중 화면이나 프로세스가 변경되는 사항은 공지를 통해 미리 안내할 예정이며, 주요 기능 개선 사항은 홈페이지 공지사항(www.jdend.co.kr)에도 게시됩니다. 현장에서 필요한 기능이 있으시면 jdgp@jdgp.co.kr로 의견을 주시면 검토 후 반영 계획을 안내해 드립니다.</p></div>
        </details>
      </div>
    </div>
  </section>
"""

# ==========================================================================
PAGES = [
    ("index.html", "제이디엔드 — 렌터카 ERP · 차량 구입자금 · 법인 차량관리 · 화물차 리스",
     "주식회사 제이디엔드는 렌터카 전용 클라우드 ERP와 영업용 차량 구입자금 중개, "
     "법인 차량관리 서비스 플릿케어, 화물차 리스 견적 플랫폼 마이트럭을 운영합니다.",
     None, INDEX, "home"),

    ("about.html", "회사소개 — 제이디엔드",
     "차량이 회사의 자산으로 들어오고 굴러가고 빠져나가는 전 과정에서 일합니다. "
     "주식회사 제이디엔드 사업 구조와 일하는 방식.", "about.html", ABOUT, ""),

    ("erp.html", "렌터카 전용 클라우드 ERP — 월 10만원 | 제이디엔드",
     "렌터카 회계 전문 클라우드 ERP. 증차·감차를 감이 아니라 실시간 재무 데이터로 결정합니다. "
     "보험·정기검사·수리 이력까지 차량별 기록 관리. 차량 대수 무관 월 10만원, 1개월 무료.",
     "erp.html", ERP, ""),

    ("finance.html", "영업용 차량 구입자금 중개 — 제이디엔드",
     "증차 자금이 필요할 때 금융사에 연결해 드립니다. ERP 사용 업체는 수납·차입금 데이터가 "
     "그대로 심사 자료가 되고, 미사용 업체도 승인 여부와 한도를 조회해 드립니다.",
     "finance.html", FINANCE, ""),

    ("fleetcare.html", "플릿케어 — 법인 차량관리 서비스 | 제이디엔드",
     "법인차량 도입부터 화물 특장 승인, 운용리스 보험, 만기 손익 분석, 분기별 현장관리까지 "
     "전담 창구 한 곳에서. 관리 대행 비용 없음.", "fleetcare.html", FLEETCARE, ""),

    ("erp-faq.html", "ERP 자주 묻는 질문 — 제이디엔드",
     "렌터카 ERP 도입 절차, 월 10만원 단일 요금제, 기존 데이터 이전, 회계 자동화, "
     "데이터 보안과 백업에 대한 답변.", "erp.html", ERP_FAQ, ""),

    ("contact.html", "문의 — 제이디엔드",
     "렌터카 ERP, 차량 구입자금, 플릿케어, 마이트럭 문의를 한 창구에서 받습니다. "
     "전화 02-6925-0516, 평일 09:00–18:00.", "contact.html", CONTACT, ""),
]

PAGE_TITLES = {
    "index.html": "홈", "about.html": "회사소개", "erp.html": "렌터카 ERP",
    "erp-faq.html": "ERP 자주 묻는 질문",
    "finance.html": "차량 구입자금", "fleetcare.html": "플릿케어",
    "contact.html": "문의",
}

os.makedirs(OUT, exist_ok=True)

for fname, title, desc, active, body, cls in PAGES:
    html = head(title, desc, fname, cls, json_ld(fname, body)) + header(active) + \
        '\n<main id="main">\n' + body + '\n</main>\n' + footer()
    html = re.sub(r'href="/([a-z-]+)\.html(#[^"]*)?"',
                  lambda m: 'href="/%s%s"' % (m.group(1), m.group(2) or ""), html)
    io.open(OUT + fname, "w", encoding="utf-8", newline="\n").write(html)
    print("wrote %-16s %6d bytes" % (fname, len(html)))

# 없는 주소로 들어왔을 때 보이는 화면. 사이트맵에는 넣지 않고 검색에도 잡히지 않게 한다.
NOT_FOUND = """
  <section class="sec">
    <div class="wrap">
      <h1 class="h2">찾으시는 페이지가 없습니다</h1>
      <p>주소가 바뀌었거나 잘못 입력되었을 수 있습니다. 아래에서 다시 찾아보세요.</p>
      <p style="margin-top:24px">
        <a class="btn btn-ink" href="/">홈으로</a>
        <a class="btn btn-line" href="/contact">문의하기</a>
      </p>
      <p style="margin-top:24px">전화 <a href="%s">%s</a></p>
    </div>
  </section>
""" % (TEL_L, TEL_D)
html = head("페이지를 찾을 수 없습니다 — 제이디엔드", "주소를 다시 확인해 주세요.", "404.html") + \
    header("") + '\n<main id="main">\n' + NOT_FOUND + '\n</main>\n' + footer()
html = html.replace('content="index, follow"', 'content="noindex, follow"')
html = re.sub(r'<link rel="canonical"[^>]*>\n', "", html)
html = re.sub(r'<meta property="og:url"[^>]*>\n', "", html)
html = re.sub(r'href="/([a-z-]+)\.html(#[^"]*)?"',
              lambda m: 'href="/%s%s"' % (m.group(1), m.group(2) or ""), html)
io.open(OUT + "404.html", "w", encoding="utf-8", newline="\n").write(html)
print("wrote 404.html")

urls = ""
for fname, *_ in PAGES:
    loc = SITE + "/" + slug(fname)
    pri = "1.0" if fname == "index.html" else "0.8"
    urls += f"""  <url>
    <loc>{loc}</loc>
    <lastmod>2026-09-11</lastmod>
    <changefreq>monthly</changefreq>
    <priority>{pri}</priority>
  </url>
"""
urls += f"""  <url>
    <loc>{SITE}/terms</loc>
    <lastmod>2026-09-15</lastmod>
    <changefreq>yearly</changefreq>
    <priority>0.3</priority>
  </url>
"""
io.open(OUT + "sitemap.xml", "w", encoding="utf-8", newline="\n").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
io.open(OUT + "robots.txt", "w", encoding="utf-8", newline="\n").write(
    "User-agent: *\nAllow: /\n\nSitemap: https://jdend.co.kr/sitemap.xml\n")
print("wrote sitemap.xml, robots.txt")
