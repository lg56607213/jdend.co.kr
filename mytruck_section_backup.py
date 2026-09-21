# -*- coding: utf-8 -*-
# 마이트럭 내부 페이지 백업 — 외부 링크 단일 메뉴로 전환하면서 떼어냄 (2026-09-15)
# 다시 살리려면 이 블록을 gen_jdend.py 에 붙이고 PAGES/NAV 를 되돌릴 것

# 마이트럭
# ==========================================================================
MYTRUCK = page_head(
    "마이트럭 — 화물차 리스·할부",
    "포터·봉고부터 특장차까지. 조건부터 비교하고 결정하세요.",
    "화물 운송 사업자 대상"
) + """
  <section class="sec">
    <div class="wrap">
      <div class="nocall">
        <p class="nocall-k">마이트럭이 다른 점</p>
        <h2 class="nocall-h">영업사원의 부담스러운 전화, 없습니다</h2>
        <p class="nocall-d">화물차 견적을 한 번 넣으면 여러 곳에서 전화가 쏟아지는 것이 이 바닥의 관행입니다.
          마이트럭은 <strong>전화번호를 남기지 않으셔도 됩니다.</strong>
          이메일로 견적서만 보내드리고, 계약을 원하실 때 먼저 연락 주시면 그때 진행합니다.
          통화로 물어보고 싶으신 분만 번호를 남기시면 되고, 남겨주신 분께만 연락드립니다.</p>
        <a class="btn btn-amber btn-lg" href="https://www.mytruck.kr/" target="_blank" rel="noopener">마이트럭 바로가기</a>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2">네 가지 방식 중에서 고릅니다</h2>
      <p class="sec-lead measure">소유 형태와 회계 처리 방식이 다릅니다.
        상황에 맞는 쪽을 함께 찾아 드립니다.</p>

      <div class="svc">
        <article><h3>운용리스 — 경비처리 유리</h3>
          <p>차량 소유권은 리스사에 있고, 매달 납입하는 리스료 전액을 비용으로 처리할 수 있습니다.
            자산에 잡히지 않아 부채비율에 영향이 없습니다.</p></article>
        <article><h3>금융리스 — 소유권 이전</h3>
          <p>차량을 자산으로 등록하고 감가상각과 이자비용을 처리합니다.
            만기가 되면 소유권이 이전됩니다.</p></article>
        <article><h3>할부 — 처음부터 내 명의</h3>
          <p>출고 시점부터 차량이 본인 명의가 됩니다.
            원금과 이자를 나누어 납입합니다.</p></article>
        <article><h3>중고차 리스 — 출고 대기 없음</h3>
          <p>중고 화물차도 리스로 진행하실 수 있습니다.
            차종과 필요 시기를 주시면 차량을 확인해 견적을 보내드립니다.</p></article>
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <h2 class="h2">정비비까지 월 납입금 하나로</h2>
      <div class="two">
        <div>
          <p class="lead">화물차는 주행거리가 길어 소모품 교체 주기가 빠릅니다.
            엔진오일부터 타이어까지 정해진 범위의 정비를 월 납입금에 포함할 수 있습니다.</p>
          <p class="lead">운행량과 예산에 따라 포함 범위를 네 단계로 나눠 고르실 수 있습니다.
            정비를 직접 처리하고 납입금을 가장 낮게 가져가는 방식도 있습니다.</p>
        </div>
        <div class="note-card note-amber">
          <h3>정비 포함 범위</h3>
          <ul class="ck">
            <li><strong>정비 불포함형</strong> — 정비는 직접 처리하고 납입금을 가장 낮게</li>
            <li><strong>실속형</strong> — 엔진오일·오일필터 등 기본 소모품과 법정 정기점검 중심</li>
            <li><strong>일반형</strong> — 기본 소모품에 브레이크패드·배터리·와이퍼 추가</li>
            <li><strong>고급형</strong> — 타이어 교체와 주요 부품까지 폭넓게 포함</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="sec sec-paper">
    <div class="wrap">
      <h2 class="h2">견적 요청부터 출고까지</h2>
      <p class="sec-lead measure">온라인으로 조건을 남기시면 나머지는 저희가 준비해 드립니다.</p>
      <ol class="steps">
        <li>
          <span class="step-n">1</span>
          <div><h3>견적 요청</h3>
            <p>차량과 조건을 선택해 온라인으로 신청합니다. 1분이면 충분합니다.
              차종, 연식, 주행거리, 예산, 추가 옵션, 기간을 아시는 만큼만 적으시면 됩니다.</p></div>
        </li>
        <li>
          <span class="step-n">2</span>
          <div><h3>견적서 발송</h3>
            <p>영업일 1일 이내에 조건별 월 납입금을 정리해 <strong>이메일로</strong> 보내드립니다.
              운용리스·금융리스·할부를 같은 조건으로 나란히 계산해 비교하실 수 있습니다.</p></div>
        </li>
        <li>
          <span class="step-n">3</span>
          <div><h3>상담 · 심사</h3>
            <p>조건이 맞으면 그때 연락 주시면 됩니다.
              조건을 조율한 뒤 서류를 접수하고 금융사 심사를 진행합니다.</p></div>
        </li>
        <li class="step-key">
          <span class="step-n">4</span>
          <div><h3>계약 · 출고</h3>
            <p>계약서를 작성하고 차량을 출고합니다. 특장 작업이 있으면 완료 후 인도됩니다.</p>
            <p class="step-tag">특장 작업은 플릿케어가 맡습니다</p></div>
        </li>
      </ol>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <h2 class="h2">특장이 붙으면 플릿케어로 이어집니다</h2>
      <p class="sec-lead measure">마이트럭에서 견적을 받으신 뒤
        윙바디·탑차·파워게이트 같은 외주장착이 필요하시면,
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
      <p class="sec-note"><a class="tlink" href="/fleetcare.html">플릿케어 안내 보기</a></p>
    </div>
  </section>
""" + CTA_BAND
