/* 제이디엔드 회사 홈페이지 */

/* ==========================================================================
   1. 한 화면에서 차례를 눌러 바꿔 보기 (.tabs)
   주소 뒤 #이름 으로 바로 열 수 있고, 뒤로 가기도 된다.
   ========================================================================== */
(function () {
  "use strict";

  var box = document.querySelector(".tabs");
  if (!box) return;
  var panes = box.querySelectorAll("section");
  var links = box.querySelectorAll(".tabbar a");

  function show() {
    var id = location.hash.slice(1);
    var found = false;
    for (var i = 0; i < panes.length; i++) if (panes[i].id === id) found = true;
    if (!found) id = panes[0].id;
    for (var j = 0; j < panes.length; j++) {
      panes[j].classList.toggle("on", panes[j].id === id);
      if (links[j].getAttribute("href") === "#" + id) links[j].setAttribute("aria-current", "true");
      else links[j].removeAttribute("aria-current");
    }
  }

  window.addEventListener("hashchange", show);
  window.addEventListener("popstate", show);
  show();

  // 누를 때 화면이 아래로 튀지 않게 주소만 바꾼다
  box.querySelector(".tabbar").addEventListener("click", function (e) {
    var a = e.target.closest("a");
    if (!a) return;
    e.preventDefault();
    history.pushState(null, "", a.getAttribute("href"));
    show();
  });
})();

/* ==========================================================================
   2. 문의 폼
   폼 내용을 /api/contact 로 보내면 Worker 가 메일로 전달한다.
   ========================================================================== */
(function () {
  "use strict";

  var TEL = "02-6925-0517";

  var form = document.getElementById("contactForm");
  var done = document.getElementById("formDone");
  var errBox = document.getElementById("formError");
  var btn = document.getElementById("submitBtn");
  if (!form || !done || !errBox || !btn) return;

  function showError(html) {
    errBox.innerHTML = html;
    errBox.hidden = false;
  }

  function clearError() {
    errBox.hidden = true;
    errBox.innerHTML = "";
    var marked = form.querySelectorAll(".field-invalid");
    for (var i = 0; i < marked.length; i++) marked[i].classList.remove("field-invalid");
  }

  function markInvalid(el) {
    var wrap = el.closest(".f");
    if (wrap) wrap.classList.add("field-invalid");
  }

  function failMessage() {
    return (
      '전송에 실패했습니다. <a href="tel:0269250517">' + TEL +
      "</a>으로 전화 주시면 바로 도와드리겠습니다."
    );
  }

  function setSending(sending) {
    btn.disabled = sending;
    btn.textContent = sending ? "보내는 중" : "문의 보내기";
  }

  function val(id) {
    var el = form.querySelector("#" + id);
    return el ? el.value.trim() : "";
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    clearError();

    // 허니팟 — 채워져 있으면 봇으로 보고 조용히 중단
    var hp = form.querySelector('input[name="website"]');
    if (hp && hp.value.trim() !== "") return;

    var name = form.querySelector("#name");
    var phone = form.querySelector("#phone");
    var agree = form.querySelector("#agree");

    if (name.value.trim() === "") {
      markInvalid(name);
      showError("이름을 입력해 주세요.");
      name.focus();
      return;
    }

    if (phone.value.replace(/[^0-9]/g, "").length < 9) {
      markInvalid(phone);
      showError("연락처를 정확히 입력해 주세요.");
      phone.focus();
      return;
    }

    if (!agree.checked) {
      showError("개인정보 수집·이용에 동의해 주세요.");
      agree.focus();
      return;
    }

    setSending(true);

    fetch("/api/contact", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({
        company: val("company"),
        name: val("name"),
        phone: val("phone"),
        email: val("email"),
        topic: val("topic"),
        message: val("message"),
        website: val("website"),
        agree: true,
      }),
    })
      .then(function (r) {
        return r.json().catch(function () { return {}; });
      })
      .then(function (body) {
        if (body && body.ok) {
          form.hidden = true;
          done.hidden = false;
          done.setAttribute("tabindex", "-1");
          done.focus();
          return;
        }
        setSending(false);
        // 서버가 이유를 알려준 경우엔 그대로 보여주고, 아니면 전화 안내
        showError(body && body.error && !body.detail ? body.error : failMessage());
      })
      .catch(function () {
        setSending(false);
        showError(failMessage());
      });
  });

  // 입력을 고치기 시작하면 오류 표시를 지운다
  form.addEventListener("input", function (e) {
    if (errBox.hidden) return;
    if (e.target.matches("input, textarea, select")) clearError();
  });
})();
