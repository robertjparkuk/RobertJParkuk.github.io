/**
 * Robert J. Park — Parliament data relay (Cloudflare Worker)
 *
 * Read-only relay for three public data services, so the Bill Tracker page on
 * robertjpark.co.uk can read them live in a visitor's browser:
 *   /bills/...   -> https://bills-api.parliament.uk/api/v1/...
 *   /hansard/... -> https://hansard-api.parliament.uk/...
 *   /nia/...     -> https://data.niassembly.gov.uk/...   (JSON methods only)
 *
 * Rules
 * - GET only. Only the paths in ALLOW below. Nothing is written upstream.
 * - Answers are cached at Cloudflare's edge for 10 minutes.
 * - If a service fails, the last saved copy (from the scheduled refresh) is
 *   served instead, marked X-RJP-Source: snapshot.
 * - The scheduled refresh saves the tracker's core requests:
 *     every weekday evening, only if the Commons, the Lords or the Assembly sat
 *     that day; and every Sunday regardless (the weekly fallback).
 *
 * Data: Contains Parliamentary information licensed under the Open Parliament
 * Licence v3.0. Northern Ireland Assembly data: Open Government Licence v3.0.
 */

const UPSTREAM = {
  bills: "https://bills-api.parliament.uk/api/v1",
  hansard: "https://hansard-api.parliament.uk",
  nia: "https://data.niassembly.gov.uk",
};

// Path patterns allowed after the prefix (checked before any request goes out).
const ALLOW = {
  bills: [
    /^\/Bills$/,
    /^\/Bills\/\d+$/,
    /^\/Bills\/\d+\/Stages$/,
    /^\/Bills\/\d+\/Stages\/\d+$/,
    /^\/Bills\/\d+\/Stages\/\d+\/Amendments$/,
    /^\/Bills\/\d+\/Stages\/\d+\/Amendments\/\d+$/,
    /^\/Bills\/\d+\/Stages\/\d+\/PingPongItems$/,
    /^\/Bills\/\d+\/Publications$/,
    /^\/Bills\/\d+\/NewsArticles$/,
    /^\/Sittings$/,
  ],
  hansard: [
    /^\/search\.json$/,
    /^\/search\/(debates|divisions|committeedebates)\.json$/,
    /^\/search\/contributions\/(Spoken|Written)\.json$/,
    /^\/overview\/(lastsittingdate|calendar|sectionsforday)\.json$/,
    /^\/debates\/debate\/[0-9A-Fa-f-]{36}\.json$/,
  ],
  nia: [
    /^\/(plenary|hansard|questions|members)\.asmx\/[A-Za-z_]+_JSON$/,
  ],
};

// Pages allowed to read the relay.
const ORIGINS = [
  "https://robertjpark.co.uk",
  "https://www.robertjpark.co.uk",
  "https://robertjparkuk.github.io",
  "http://localhost:4000",
  "http://127.0.0.1:4000",
];

const EDGE_TTL = 600; // seconds

// Requests saved by the scheduled refresh (the page's opening view).
// Edit BILL_IDS when the tracker follows another Westminster Bill.
const BILL_IDS = [4337]; // 4337 = European Partnership Bill (Bill 193, 2026-27)

function corsHeaders(origin) {
  const ok = ORIGINS.includes(origin);
  return {
    "Access-Control-Allow-Origin": ok ? origin : ORIGINS[0],
    "Access-Control-Allow-Methods": "GET, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Expose-Headers": "X-RJP-Source, X-RJP-Saved",
    "Access-Control-Max-Age": "86400",
    Vary: "Origin",
  };
}

function route(url) {
  const m = url.pathname.match(/^\/(bills|hansard|nia)(\/.*)$/);
  if (!m) return null;
  const [, svc, rest] = m;
  if (!ALLOW[svc].some((re) => re.test(rest))) return null;
  if (url.search.length > 600) return null;
  return { svc, target: UPSTREAM[svc] + rest + url.search };
}

async function fetchUpstream(target) {
  const r = await fetch(target, {
    headers: { Accept: "application/json", "User-Agent": "robertjpark.co.uk bill tracker relay" },
    cf: { cacheTtl: EDGE_TTL, cacheEverything: true },
  });
  if (!r.ok) throw new Error("upstream " + r.status);
  const body = await r.text();
  // The Assembly's services answer errors as plain text with status 200.
  if (!/^\s*[\[{"]/.test(body)) throw new Error("upstream returned non-JSON");
  return body;
}

function json(body, origin, source, saved, status = 200) {
  const h = {
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": "public, max-age=" + EDGE_TTL,
    "X-RJP-Source": source,
    ...corsHeaders(origin),
  };
  if (saved) h["X-RJP-Saved"] = saved;
  return new Response(body, { status, headers: h });
}

export default {
  async fetch(request, env, ctx) {
    const origin = request.headers.get("Origin") || "";
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: corsHeaders(origin) });
    if (request.method !== "GET") return json('{"error":"GET only"}', origin, "relay", null, 405);

    const url = new URL(request.url);
    if (url.pathname === "/" || url.pathname === "/health") {
      return json(JSON.stringify({ ok: true, services: Object.keys(UPSTREAM) }), origin, "relay");
    }
    const r = route(url);
    if (!r) return json('{"error":"path not allowed"}', origin, "relay", null, 404);

    try {
      const body = await fetchUpstream(r.target);
      return json(body, origin, "live");
    } catch (err) {
      if (env.SNAPSHOT) {
        const saved = await env.SNAPSHOT.getWithMetadata(r.target);
        if (saved && saved.value) return json(saved.value, origin, "snapshot", saved.metadata && saved.metadata.saved);
      }
      return json(JSON.stringify({ error: "service unavailable", detail: String(err) }), origin, "relay", null, 502);
    }
  },

  async scheduled(event, env, ctx) {
    if (!env.SNAPSHOT) return;
    const today = new Date().toISOString().slice(0, 10);
    const weekly = new Date().getUTCDay() === 0; // Sunday
    if (!weekly && !(await satToday(today))) return;

    const urls = [];
    for (const id of BILL_IDS) {
      urls.push(`${UPSTREAM.bills}/Bills/${id}`, `${UPSTREAM.bills}/Bills/${id}/Stages`, `${UPSTREAM.bills}/Bills/${id}/Publications`);
      try {
        const st = JSON.parse(await fetchUpstream(`${UPSTREAM.bills}/Bills/${id}/Stages`));
        for (const s of st.items || []) urls.push(`${UPSTREAM.bills}/Bills/${id}/Stages/${s.id}/Amendments?Take=200`);
      } catch (e) { /* keep the rest */ }
    }
    const from = new Date(Date.now() - 60 * 864e5).toISOString().slice(0, 10);
    const to = new Date(Date.now() + 21 * 864e5).toISOString().slice(0, 10);
    urls.push(`${UPSTREAM.nia}/plenary.asmx/GetBusinessDiary_JSON?startDate=${today}&endDate=${to}`);
    urls.push(`${UPSTREAM.nia}/plenary.asmx/GetPlenaryItemsPlenaryDate_JSON?startDate=${from}&endDate=${to}`);
    urls.push(`${UPSTREAM.nia}/hansard.asmx/GetAllHansardReports_JSON`);

    for (const u of urls) {
      try {
        const body = await fetchUpstream(u);
        await env.SNAPSHOT.put(u, body, { metadata: { saved: new Date().toISOString() } });
      } catch (e) { /* leave the older copy in place */ }
    }
  },
};

// Did the Commons, the Lords or the Assembly sit today?
async function satToday(today) {
  for (const house of ["Commons", "Lords"]) {
    try {
      const d = JSON.parse(await fetchUpstream(`${UPSTREAM.hansard}/overview/lastsittingdate.json?house=${house}`));
      if (String(d).slice(0, 10) === today) return true;
    } catch (e) {}
  }
  try {
    const d = JSON.parse(await fetchUpstream(`${UPSTREAM.nia}/plenary.asmx/GetBusinessDiary_JSON?startDate=${today}&endDate=${today}`));
    const items = (d.BusinessDiary && d.BusinessDiary.DiaryItem) || [];
    if ([].concat(items).some((i) => /Sitting of the Assembly/i.test(i.EventType))) return true;
  } catch (e) {}
  return false;
}
