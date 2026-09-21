# -*- coding: utf-8 -*-
"""제이디엔드 통합 기업 홈페이지 초안 생성기 (jdend.co.kr 개편안 v1)"""
import io, os, re, json, hashlib

OUT = r"C:/Users/home/Desktop/동천/제이디엔드/jdend-new/site/"
SITE = "https://jdend.co.kr"
TEL_D = "02-6925-0516"
TEL_L = "tel:0269250516"
MOBILE_D = "010-5660-7213"
MAIL = "jdgp@jdgp.co.kr"

NAV = [
    ("about.html",     "회사소개"),
    ("erp.html",       "렌터카 ERP"),
    ("finance.html",   "차량 구입자금"),
    ("fleetcare.html", "플릿케어"),
    ("mytruck.html",   "마이트럭"),
    ("contact.html",   "문의"),
]


def slug(path):
    return "" if path == "index.html" else path[:-5]


def head(title, desc, path, page_class=""):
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
<meta name="twitter:card" content="summary_large_image">

<meta name="theme-color" content="#14293D">

<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable.min.css">
<link rel="stylesheet" href="/css/style.css">

<script src="/js/main.js" defer></script>
</head>
<body{(' class="' + page_class + '"') if page_class else ''}>

<a class="skip" href="#main">본문 바로가기</a>
"""


def header(active):
    links = ""
    for href, label in NAV:
        cur = ' aria-current="page"' if href == active else ""
        links += f'        <li><a href="/{href}"{cur}>{label}</a></li>\n'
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
    links = "".join(f'<li><a href="/{h}">{l}</a></li>' for h, l in NAV)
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
          <p>쓰시던 IMS는 그대로 두고 비어 있던 경영관리만 채웁니다.
            수납이 곧바로 회계로 이어져 경영자가 직접 재무 판단을 합니다.
            차량 대수와 무관하게 월 10만원입니다.</p>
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
          <p>화물차 리스와 할부 조건을 온라인에서 비교합니다.
            차종과 사양을 넣으면 조건을 정리해 드립니다.
            특장이 붙는 건도 그대로 진행됩니다.</p>
          <p class="biz-more"><a class="tlink" href="/mytruck.html">마이트럭 자세히 보기</a></p>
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
  <section class="sec">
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
      <h2 class="h2">사업 구조</h2>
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
      <h2 class="h2">일하는 방식</h2>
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
    "쓰시던 IMS는 그대로 두고, 비어 있던 경영관리만 채웁니다.",
    "JDEND ERP"
) + """
  <section class="sec">
    <div class="wrap">
      <div class="statrow">
        <div><p class="stat-n">8개</p><p class="stat-l">핵심 관리 모듈</p></div>
        <div><p class="stat-n">월 10만원</p><p class="stat-l">차량 대수 무관 단일 요금</p></div>
        <div><p class="stat-n">1개월</p><p class="stat-l">무료 체험 후 결제</p></div>
      </div>

      <h2 class="h2">대체재가 아니라 보완재입니다</h2>
      <p class="sec-lead measure">쓰시던 IMS를 바꾸지 않아도 됩니다.
        JDEND ERP는 IMS가 채우지 못하는 경영관리 영역만 담당합니다.
        업무 전환 비용도, 직원 재교육 부담도 없습니다.</p>

      <div class="two">
        <div class="layer layer-old">
          <p class="layer-h">현재 사용 중 · IMS</p>
          <p class="layer-s">현장 운영 레이어</p>
          <ul class="ck">
            <li>고객등록 · 계약서 작성</li>
            <li>운전면허 진위조회</li>
            <li>보험사 청구 데이터 송부</li>
          </ul>
        </div>
        <div class="layer layer-new">
          <p class="layer-h">여기를 채웁니다 · JDEND ERP</p>
          <p class="layer-s">경영관리 레이어</p>
          <ul class="ck">
            <li>수납 → 회계 전표 자동 연결</li>
            <li>재무제표 · 차입금 · 자금일보</li>
            <li>보험 갱신 · 정비 이력 관리</li>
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
      <p class="sec-lead measure">계약·수납은 입력되지만 그 숫자가 회계로 이어지지 않을 때 생기는 일입니다.</p>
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
      <h2 class="h2">8가지 핵심 모듈</h2>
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

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2">요금제</h2>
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

  <section class="sec">
    <div class="wrap">
      <h2 class="h2">도입 절차</h2>
      <p class="sec-lead measure">신청부터 서비스 이용까지 1~2 영업일이면 충분합니다.</p>
      <ol class="rev">
        <li><p class="rev-t">도입 신청</p><p class="rev-d">요금제 구분 없이 월 10만원 단일 요금으로 신청합니다.</p></li>
        <li><p class="rev-t">정보 입력</p><p class="rev-d">회사명·담당자·연락처·이메일을 입력합니다.</p></li>
        <li><p class="rev-t">카드 등록</p><p class="rev-d">1개월 무료 후 매월 자동결제됩니다.</p></li>
        <li><p class="rev-t">계정 발급</p><p class="rev-d">확인 후 1~2 영업일 내 이메일로 계정 정보를 안내드립니다.</p></li>
        <li><p class="rev-t">서비스 이용</p><p class="rev-d">브라우저에서 바로 접속해 데이터 입력 즉시 운영을 시작합니다.</p></li>
      </ol>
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

      <h2 class="h2">두 가지 경로가 있습니다</h2>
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
      <h2 class="h2">신청 절차</h2>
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
        <h2 class="h2">법인 전용 플릿 에이전트</h2>
        <p class="lead">법인 총무 담당자의 부담은 일이 많다는 데 있지 않습니다.
          정비는 공업사, 보험은 보험사, 만기는 캐피탈사로
          매번 다른 곳에 전화해야 한다는 데 있습니다.</p>
        <p class="lead">플릿케어는 그 연락처를 하나로 줄입니다.
          계약 전 조건 비교부터 계약 이후 보험 갱신, 만기 손익 분석,
          분기별 현장관리까지 담당자 한 명이 이어서 맡습니다.</p>
        <p class="lead"><strong>차량관리 대행 비용은 받지 않습니다.</strong></p>
        <div class="hero-btns">
          <a class="btn btn-green btn-lg" href="https://fleetcare.co.kr/" target="_blank" rel="noopener">플릿케어 사이트 바로가기</a>
        </div>
      </div>
      <div class="note-card note-green">
        <h3>플릿케어가 맡는 것</h3>
        <ul class="ck">
          <li>여러 금융사 조건 비교와 계약 대행</li>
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
      <h2 class="h2">이런 기업에서 찾으십니다</h2>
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
# 마이트럭
# ==========================================================================
MYTRUCK = page_head(
    "마이트럭 — 화물차 리스 견적",
    "화물차 리스와 할부 조건을 온라인에서 비교합니다.",
    "화물 운송 사업자 대상"
) + """
  <section class="sec">
    <div class="wrap two">
      <div>
        <h2 class="h2">화물차는 기준이 다릅니다</h2>
        <p class="lead">승용차와 달리 화물차는 특장이 붙고, 적재 사양에 따라 가액이 크게 달라집니다.
          금융사가 잔가를 잡는 기준도 제각각이라
          같은 차라도 어디에서 진행하느냐에 따라 조건이 벌어집니다.</p>
        <p class="lead">마이트럭은 화물차만 다룹니다.
          차종과 사양을 넣으면 리스·할부 조건을 정리해 드립니다.
          특장이 붙는 건도 그대로 진행됩니다.</p>
        <!-- TODO: 마이트럭의 실제 기능 범위에 맞춰 아래 항목을 확정할 것 -->
        <div class="hero-btns">
          <a class="btn btn-amber btn-lg" href="https://mytruck.kr/" target="_blank" rel="noopener">마이트럭 바로가기</a>
        </div>
      </div>
      <div class="note-card note-amber">
        <h3>이럴 때 쓰시면 됩니다</h3>
        <ul class="ck">
          <li>화물차 리스·할부 조건을 비교하고 싶을 때</li>
          <li>특장이 붙는 차량의 조건이 궁금할 때</li>
          <li>여러 금융사 견적을 한 번에 받고 싶을 때</li>
          <li>개인사업자·법인 어느 쪽인지에 따라 조건이 달라질 때</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2">특장이 붙으면 플릿케어로 이어집니다</h2>
      <p class="sec-lead measure">마이트럭에서 견적을 받으신 뒤
        윙바디·탑차·리프트 같은 특장 작업이 필요하시면,
        플릿케어가 제작사 섭외부터 금융 승인, 구조변경과 등록까지 진행합니다.</p>
      <div class="target">
        <article>
          <h3>특장비를 리스료에 포함</h3>
          <p>대부분의 리스사는 특장비를 리스료에 넣어주지 않습니다.
            금융사와 협의해 포함시킵니다.</p>
        </article>
        <article>
          <h3>원상복구 없는 반납</h3>
          <p>만기에 특장물을 떼어내라는 조건이 붙는 경우가 많습니다.
            그 요구가 없는 금융사로 진행합니다.</p>
        </article>
        <article>
          <h3>구조변경·등록까지</h3>
          <p>제작 완료 후 구조변경 승인과 등록 절차를 확인하고 차량을 인도합니다.</p>
        </article>
      </div>
      <p class="sec-note"><a class="tlink" href="/fleetcare.html">플릿케어 화물·특장 솔루션 보기</a></p>
    </div>
  </section>
""" + CTA_BAND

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
          <p>1개월 무료로 써보고 결정하시면 됩니다. 관리 차량 대수를 알려주세요.</p>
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
          <p>차종과 사양을 알려주시면 리스·할부 조건을 정리해 드립니다.</p>
          <p class="biz-more"><a class="tlink" href="/mytruck.html">마이트럭 안내</a></p>
        </article>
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
     "쓰시던 IMS는 그대로 두고 비어 있던 경영관리만 채웁니다. 수납이 회계로 이어져 "
     "경영자가 직접 재무 판단을 합니다. 차량 대수 무관 월 10만원, 1개월 무료.",
     "erp.html", ERP, ""),

    ("finance.html", "영업용 차량 구입자금 중개 — 제이디엔드",
     "증차 자금이 필요할 때 금융사에 연결해 드립니다. ERP 사용 업체는 수납·차입금 데이터가 "
     "그대로 심사 자료가 되고, 미사용 업체도 승인 여부와 한도를 조회해 드립니다.",
     "finance.html", FINANCE, ""),

    ("fleetcare.html", "플릿케어 — 법인 차량관리 서비스 | 제이디엔드",
     "법인차량 도입부터 화물 특장 승인, 운용리스 보험, 만기 손익 분석, 분기별 현장관리까지 "
     "전담 창구 한 곳에서. 관리 대행 비용 없음.", "fleetcare.html", FLEETCARE, ""),

    ("mytruck.html", "마이트럭 — 화물차 리스·할부 견적 | 제이디엔드",
     "화물차 리스와 할부 조건을 온라인에서 비교합니다. 특장이 붙는 건은 "
     "제작사 섭외부터 금융 승인, 구조변경과 등록까지 이어집니다.", "mytruck.html", MYTRUCK, ""),

    ("contact.html", "문의 — 제이디엔드",
     "렌터카 ERP, 차량 구입자금, 플릿케어, 마이트럭 문의를 한 창구에서 받습니다. "
     "전화 02-6925-0516, 평일 09:00–18:00.", "contact.html", CONTACT, ""),
]

PAGE_TITLES = {
    "index.html": "홈", "about.html": "회사소개", "erp.html": "렌터카 ERP",
    "finance.html": "차량 구입자금", "fleetcare.html": "플릿케어",
    "mytruck.html": "마이트럭", "contact.html": "문의",
}

os.makedirs(OUT, exist_ok=True)

for fname, title, desc, active, body, cls in PAGES:
    html = head(title, desc, fname, cls) + header(active) + \
        '\n<main id="main">\n' + body + '\n</main>\n' + footer()
    html = re.sub(r'href="/([a-z]+)\.html(#[^"]*)?"',
                  lambda m: 'href="/%s%s"' % (m.group(1), m.group(2) or ""), html)
    io.open(OUT + fname, "w", encoding="utf-8", newline="\n").write(html)
    print("wrote %-16s %6d bytes" % (fname, len(html)))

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
io.open(OUT + "sitemap.xml", "w", encoding="utf-8", newline="\n").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
io.open(OUT + "robots.txt", "w", encoding="utf-8", newline="\n").write(
    "User-agent: *\nAllow: /\n\nSitemap: https://jdend.co.kr/sitemap.xml\n")
print("wrote sitemap.xml, robots.txt")
