# Parliament data relay (Cloudflare Worker)

Lets the [Bill Tracker](../../tools/bill-tracker.html) read three public services live in a visitor's browser:

| Address | Reads from | What |
|---|---|---|
| `/bills/...` | `bills-api.parliament.uk/api/v1/...` | Bills, stages, sittings, amendments, documents |
| `/hansard/...` | `hansard-api.parliament.uk/...` | Debates and contributions in both Houses |
| `/nia/...` | `data.niassembly.gov.uk/...` | Business diary, plenary business, questions, Official Report |

None of the three lets other websites read it directly from a browser (tested from robertjpark.co.uk on 5 December 2026), so the page asks this Worker, which asks the service.

- **Read only.** GET requests to the paths listed in `ALLOW` in `src/index.js`; anything else is refused.
- **Only this site.** Answers are addressed to robertjpark.co.uk (and localhost for testing).
- **Cached.** Each answer is kept at Cloudflare's edge for 10 minutes.
- **Fallback.** On weekday evenings when either House or the Assembly sat, and every Sunday, the Worker saves the tracker's core requests. If a service is down, the page gets the saved copy, marked as such.
- **Nothing personal is stored.** No cookies, no counters, logging off.

Free plan limits (100,000 requests a day; 1,000 KV writes a day) are far above what the page needs.

## One-off set-up (about 10 minutes)

You need the Cloudflare account (created 6 December 2026) and Node.js on your Mac.

1. **Log in to Cloudflare** from this folder:
   ```
   cd workers/parliament-relay
   npx wrangler login
   ```
2. **Create the store for the saved copies** and paste the id it prints into `wrangler.toml` in place of `PASTE_KV_NAMESPACE_ID_HERE`:
   ```
   npx wrangler kv namespace create SNAPSHOT
   ```
3. **Deploy:**
   ```
   npx wrangler deploy
   ```
   Wrangler prints the address, e.g. `https://rjp-parliament-relay.<your-subdomain>.workers.dev`. Opening it should show `{"ok":true,...}`. The two schedules in `wrangler.toml` are set up by the same command.
4. **Test before switching on.** Open
   `https://robertjpark.co.uk/tools/bill-tracker.html?relay=https://rjp-parliament-relay.<your-subdomain>.workers.dev`
   and check the green "Live data" line at the top.
5. **Switch it on.** In `tools/bill-tracker.html`, set `relay:` in `CONFIG` to the address and merge.

No secrets are needed.

**Without Node.js:** in the Cloudflare dashboard, Workers & Pages → Create → Worker named `rjp-parliament-relay`; Edit code, paste `src/index.js`, Deploy. Then Storage & Databases → KV → create `SNAPSHOT`; in the Worker, Settings → Bindings → KV namespace, variable name `SNAPSHOT`; Settings → Trigger events → two cron triggers, `30 22 * * 1-5` and `0 6 * * 0`.

## Later: a subdomain

To move to `data.robertjpark.co.uk`, add it as a Custom Domain on the Worker (the domain's DNS must then be on Cloudflare, or use a CNAME from GoDaddy where Cloudflare allows), then change `relay:` in the page. Nothing else changes.

## Following another Bill

Add it to `CONFIG.bills` in `tools/bill-tracker.html` and its Bills API id to `BILL_IDS` in `src/index.js`, then redeploy.

Data: Contains Parliamentary information licensed under the Open Parliament Licence v3.0. Northern Ireland Assembly information under the Open Government Licence v3.0.
