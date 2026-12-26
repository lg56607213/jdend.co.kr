/* 제이디엔드 홈페이지 Worker
   ==========================================================================
   모든 요청이 먼저 이 Worker 로 들어온다 (wrangler.jsonc 의 run_worker_first).
   www 주소는 대표 주소로 보내고, /api/contact 는 여기서 처리하고,
   나머지는 Cloudflare Assets 가 정적 파일을 낸다.

   문의 폼은 이미 운영 중인 공용 리드 수집 Worker(leads) 로 넘긴다.
   렌터카ERP · 마이트럭 문의가 모이는 곳과 같은 창구다.
   브라우저에서 바로 부르지 않고 서비스 바인딩으로 서버끼리 주고받기 때문에
   CORS 허용 목록과 무관하게 어느 주소에서든 동작한다.
   ========================================================================== */

import { EmailMessage } from "cloudflare:email";

const LEADS_URL = "https://leads.jdgp.workers.dev/lead";

/* 알림 메일
   leads Worker 가 메일을 보내주기는 하지만 도착이 확인되지 않아,
   Cloudflare 자체 발송으로 한 통을 따로 보낸다. 외부 서비스를 거치지 않는다.
   발신 도메인은 Email Routing 이 켜져 있어야 한다 → 지금은 fleetcare.co.kr.
   jdend.co.kr 에 Email Routing 을 켜면 MAIL_FROM 만 바꾸면 된다. */
const MAIL_TO = "jdgp@jdgp.co.kr";
const MAIL_FROM = "noreply@fleetcare.co.kr";
const MAIL_FROM_NAME = "제이디엔드 홈페이지";

// 리드 Worker 가 아는 브랜드 값. 기존 jdend.co.kr 폼이 쓰던 값을 그대로 쓴다.
const BRAND = "rentcarerp";

// 한 IP 가 하루에 보낼 수 있는 횟수
const RATE_PER_DAY = 20;

const rate = new Map();

function tooMany(ip) {
  const day = new Date().toISOString().slice(0, 10);
  const key = day + "|" + ip;
  const hit = (rate.get(key) || 0) + 1;
  rate.set(key, hit);
  if (rate.size > 5000) rate.clear(); // 메모리 보호 — 정확도보다 안전이 먼저다
  return hit > RATE_PER_DAY;
}

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8" },
  });
}

function b64(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = "";
  for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
  return btoa(bin);
}

// 제목에 한글이 들어가므로 RFC 2047 로 인코딩한다
function encHeader(str) {
  return "=?UTF-8?B?" + b64(str) + "?=";
}

function wrap76(str) {
  return (str.match(/.{1,76}/g) || []).join("\r\n");
}

function buildMime(f) {
  const subject = "[제이디엔드 문의] " +
    (f.topic ? "[" + f.topic + "] " : "") +
    (f.company ? f.company + " " : "") + f.name;

  const body = [
    "홈페이지에서 문의가 접수되었습니다.",
    "",
    "■ 문의 분야   " + (f.topic || "-"),
    "■ 회사명      " + (f.company || "-"),
    "■ 담당자명    " + f.name,
    "■ 연락처      " + f.phone,
    "■ 이메일      " + (f.email || "-"),
    "",
    "■ 문의 내용",
    f.message || "(없음)",
    "",
    "─────────────────────",
    "접수 시각  " + new Date().toLocaleString("ko-KR", { timeZone: "Asia/Seoul" }),
    "jdend.co.kr 문의 폼",
  ].join("\r\n");

  const headers = [
    "From: " + encHeader(MAIL_FROM_NAME) + " <" + MAIL_FROM + ">",
    "To: <" + MAIL_TO + ">",
    // 받은 메일에서 답장을 누르면 문의한 분에게 바로 가도록
    f.email ? "Reply-To: <" + f.email + ">" : null,
    "Subject: " + encHeader(subject),
    "Message-ID: <" + crypto.randomUUID() + "@jdend.co.kr>",
    "Date: " + new Date().toUTCString(),
    "MIME-Version: 1.0",
    'Content-Type: text/plain; charset="UTF-8"',
    "Content-Transfer-Encoding: base64",
  ].filter(Boolean).join("\r\n");

  return headers + "\r\n\r\n" + wrap76(b64(body)) + "\r\n";
}

function clean(v, max) {
  return String(v == null ? "" : v).replace(/\s+/g, " ").trim().slice(0, max);
}

/* 문의 내용은 줄바꿈을 살린다. 한 줄로 뭉치면 긴 문의를 읽을 수가 없다.
   메일 본문이 CRLF 라서 줄바꿈도 CRLF 로 맞춘다. */
function cleanBody(v, max) {
  return String(v == null ? "" : v)
    .replace(/\r\n?/g, "\n")
    .replace(/[^\S\n]+/g, " ")      // 줄바꿈이 아닌 공백만 정리
    .replace(/\n{3,}/g, "\n\n")     // 빈 줄이 셋 이상이면 둘로
    .trim()
    .slice(0, max)
    .replace(/\n/g, "\r\n");
}

async function contact(request, env) {
  if (request.method !== "POST") return json({ error: "POST 로 보내주세요." }, 405);

  let body;
  try {
    body = await request.json();
  } catch {
    return json({ error: "요청을 읽지 못했습니다." }, 400);
  }

  // 허니팟 — 사람 눈에 안 보이는 칸이 채워져 있으면 봇이다. 조용히 성공 처리한다.
  if (clean(body.website, 80) !== "") return json({ ok: true });

  const name = clean(body.name, 40);
  const phone = clean(body.phone, 30);
  if (!name) return json({ error: "담당자명을 입력해 주세요." }, 400);
  if (phone.replace(/[^0-9]/g, "").length < 9) {
    return json({ error: "연락처를 정확히 입력해 주세요." }, 400);
  }
  if (body.agree !== true) return json({ error: "개인정보 수집·이용에 동의해 주세요." }, 400);

  const ip = request.headers.get("CF-Connecting-IP") || "unknown";
  if (tooMany(ip)) {
    return json({ error: "잠시 후 다시 시도해 주세요." }, 429);
  }

  const company = clean(body.company, 60);
  const topic = clean(body.topic, 40);
  const message = cleanBody(body.message, 2000);

  // 리드 Worker 가 받는 형식으로 맞춘다.
  const lead = {
    brand: BRAND,
    form: "jdend-contact",
    name,
    phone,
    email: clean(body.email, 120),
    category: topic,
    memo:
      (company ? "회사명: " + company + "\n" : "") +
      (topic ? "문의 분야: " + topic + "\n" : "") +
      (company || topic ? "\n" : "") +
      message,
    referrer: clean(request.headers.get("Referer"), 300),
    landing: "/contact",
  };

  const form = { topic, company, name, phone, email: lead.email, message };

  // 두 곳으로 동시에 보낸다. 서로를 기다리게 하지 않는다.
  //   1) 알림 메일 — 담당자가 바로 보는 용도
  //   2) leads Worker — 리드 저장(집계) 용도
  // 하나가 실패해도 다른 하나가 살아 있으면 접수는 성공으로 본다.
  const [mail, store] = await Promise.allSettled([
    sendMail(env, form),
    sendLead(env, lead),
  ]);

  // 실패는 기록해 둔다 — 한쪽만 죽으면 접수는 성공이라 조용히 묻히기 때문이다
  if (mail.status === "rejected") {
    console.error("MAIL_FAIL", String(mail.reason && mail.reason.message));
  }
  if (store.status === "rejected") {
    console.error("LEAD_FAIL", String(store.reason && store.reason.message));
  }

  if (mail.status === "fulfilled" || store.status === "fulfilled") {
    return json({ ok: true });
  }

  return json({
    error: "전송에 실패했습니다.",
    detail: String(mail.reason && mail.reason.message).slice(0, 200),
  }, 502);
}

async function sendMail(env, form) {
  if (!env.SEND_EMAIL) throw new Error("SEND_EMAIL 바인딩 없음");
  await env.SEND_EMAIL.send(new EmailMessage(MAIL_FROM, MAIL_TO, buildMime(form)));
}

async function sendLead(env, lead) {
  const call = new Request(LEADS_URL, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(lead),
  });
  // 서비스 바인딩이 있으면 그쪽으로, 없으면(로컬 개발 등) 그냥 fetch 한다
  const r = env.LEADS ? await env.LEADS.fetch(call) : await fetch(call);
  if (!r.ok) throw new Error("leads " + r.status);
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    // 같은 내용이 두 주소로 검색에 잡히지 않게 www 는 대표 주소로 보내고,
    // 암호화되지 않는 http 로 들어오면 https 로 보낸다.
    // 폼 전송(POST)은 이동시키면 내용이 사라지므로 화면을 여는 요청만 보낸다.
    const ours = url.hostname === "jdend.co.kr" || url.hostname === "www.jdend.co.kr";
    if (ours && (url.hostname.startsWith("www.") || url.protocol === "http:") &&
        (request.method === "GET" || request.method === "HEAD")) {
      url.hostname = "jdend.co.kr";
      url.protocol = "https:";
      return Response.redirect(url.toString(), 301);
    }

    if (url.pathname === "/api/contact") return contact(request, env);

    // 나머지는 정적 파일. 없는 주소면 404.html 이 나간다.
    return env.ASSETS.fetch(request);
  },
};
