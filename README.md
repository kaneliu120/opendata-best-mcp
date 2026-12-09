# OpenData Shop — Real-time Web Data MCP Server

[![GitHub Wiki](https://img.shields.io/badge/docs-GitHub%20Wiki-0969da)](https://github.com/kaneliu120/opendata-best-mcp/wiki) [![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/kaneliu120/opendata-best-mcp)

**All Actors and Workers on every channel:** [docs/ACTORS_AND_CHANNELS.md](docs/ACTORS_AND_CHANNELS.md) · [Apify Store](https://apify.com/lentic_clockss) · [API.market store](https://api.market/store/opendata-best) · [Actor wiki directory](https://kaneliu120.github.io/wiki/apify-actors/)

**Live web data for AI agents from public sources, billed per delivered row. Live list: https://ai.opendata.best/packs**

`GET https://ai.opendata.best/packs` returns the live list of sources.

`opendata-best` is a remote MCP server (Streamable HTTP, stateless) that gives your AI assistant
direct access to structured, real-time data collected from public web sources: e-commerce
marketplaces, travel and hotel sites, job boards, real-estate portals, food delivery platforms,
event ticketing, business directories, app stores and more.

- **Server URL:** `https://ai.opendata.best/mcp`
- **Free discovery endpoint:** `https://ai.opendata.best/public/mcp` (browse the catalog without an account)
- **Sign up / API keys:** [shop.opendata.best/pages/account/ai](https://shop.opendata.best/pages/account/ai)
- **Top up your OpenData balance:** [shop.opendata.best/pages/account/balance](https://shop.opendata.best/pages/account/balance)
- **Protocol:** MCP `2025-06-18` / `2026-07-28`, Streamable HTTP, stateless (no session affinity needed)
- **Official MCP Registry:** [`best.opendata.ai/web-intelligence`](https://registry.modelcontextprotocol.io/v0.1/servers?search=best.opendata.ai) — published 2026-11-28 (`active`, `isLatest`)

## Why opendata-best

- **Real data, collected on demand.** Nothing is scraped in bulk up front: each tool call dispatches
  a live collection job and delivers rows as they are produced.
- **Pay per delivered row, nothing else.** Default pricing is **$0.005 per row**. Zero-row results,
  collection failures and timeouts are **never charged**. Re-reading rows you already received is free.
- **One row = one entity.** A row is one product, one listing, one job posting, one review — never a
  whole inventory packed into a single record.
- **Full catalog introspection.** The server tells your agent exactly what each source accepts:
  every endpoint ships its input schema, example call, price and row limits through the free
  discovery tools.

## Quick start

### 1. Get an API key (or skip this with OAuth)

Create an account at [shop.opendata.best](https://shop.opendata.best), top up your OpenData balance
on the [Balance page](https://shop.opendata.best/pages/account/balance) (PayPal, Wise, or supported stablecoins) and generate an `odk_...`
API key at [shop.opendata.best/pages/account/ai](https://shop.opendata.best/pages/account/ai). New
accounts can claim a US$1 free credit once on the Balance page (verified email needed) so you can
evaluate the service before spending. The same balance also pays for shop orders.

**OAuth clients need no key at all:** MCP clients with OAuth 2.1 support (Claude connectors,
ChatGPT developer-mode connectors) sign you in through the shop's authorization server on
first use — just add the server URL.

### 2. Connect your MCP client

<details open><summary><b>Claude Code</b></summary>

```bash
claude mcp add --transport http opendata-best https://ai.opendata.best/mcp \
  --header "Authorization: Bearer odk_YOUR_KEY"
```
</details>

<details><summary><b>Claude Desktop</b> (<code>claude_desktop_config.json</code>)</summary>

Remote MCP servers are added under **Settings → Connectors → Add custom connector**:

- Name: `OpenData Shop`
- Remote MCP server URL: `https://ai.opendata.best/mcp`

Claude Desktop signs you in with **OAuth 2.1** automatically: the first time you use the
connector a browser window opens to shop.opendata.best, you log in (or create the account)
and approve access — no API key handling at all. The same applies to Claude.ai connectors
and other MCP clients with OAuth support.

For clients that support header configuration in JSON (or if you prefer an API key):

```json
{
  "mcpServers": {
    "opendata-best": {
      "type": "http",
      "url": "https://ai.opendata.best/mcp",
      "headers": {
        "Authorization": "Bearer odk_YOUR_KEY"
      }
    }
  }
}
```
</details>

<details><summary><b>VS Code</b> (<code>mcp.json</code> / settings)</summary>

```json
{
  "servers": {
    "opendata-best": {
      "type": "http",
      "url": "https://ai.opendata.best/mcp",
      "headers": {
        "Authorization": "Bearer odk_YOUR_KEY"
      }
    }
  }
}
```
</details>

<details><summary><b>ChatGPT</b> (Developer mode connectors)</summary>

In ChatGPT with developer mode enabled, add a custom MCP server with URL
`https://ai.opendata.best/mcp`. ChatGPT connectors use OAuth: the first tool use opens
the shop.opendata.best sign-in and consent screen and no key handling is needed.
See `listings/chatgpt.md` in this repository for the directory-listing status.
</details>

<details open><summary><b>Agent plugins and skills</b> (Hermes, Claude Code, Factory, Codex, Gemini CLI, Antigravity, pi)</summary>

This repository is also a plugin marketplace. The [`plugins/opendata-best`](plugins/opendata-best)
package adds the MCP server plus a skill that teaches the agent the search → describe → run
workflow, the cost rules and the full source list. It contains no key: the client signs you in
with OAuth on first use.

| Client | Install |
|---|---|
| Hermes Agent | `hermes plugins install kaneliu120/opendata-best-mcp` |
| Claude Code | `claude plugin marketplace add kaneliu120/opendata-best-mcp` → `claude plugin install opendata-best@opendata-best` |
| Factory Droid | `droid plugin marketplace add kaneliu120/opendata-best-mcp`, then `/plugins` |
| Codex | `codex plugin marketplace add kaneliu120/opendata-best-mcp`, then `/plugins` |
| Gemini CLI | `gemini extensions install https://github.com/kaneliu120/opendata-best-mcp` |
| Antigravity | `agy plugin install https://github.com/kaneliu120/opendata-best-mcp/tree/main/plugins/opendata-best` |
| pi | `pi install npm:pi-opendata-mcp` |
| Any skills-compatible agent | `npx skills add kaneliu120/opendata-best-mcp` |

More clients: [plugins/opendata-best/skills/opendata-best/references/clients.md](plugins/opendata-best/skills/opendata-best/references/clients.md).
</details>

### 3. Try it

Ask your agent:

> Use opendata-best: what data sources are available for real estate?

> Search Indeed for "data engineer" jobs in Berlin, 5 rows.

> Compare hotel prices in Bangkok for next weekend across two travel sources.

## Tools

The main endpoint `https://ai.opendata.best/mcp` exposes five generic tools that cover the
whole catalog (sign-in required — for keyless browsing use `/public/mcp`):

| Tool | What it does | Billing |
|---|---|---|
| `search_sources` | Search the catalog of data sources by keyword and category. | Free |
| `describe_source` | Full detail for one source: endpoints, input schemas, examples, pricing. | Free |
| `run_extraction` | Start a collection job on one endpoint and wait for it synchronously. If the job outlasts the wait budget you get a `jobId` with `status=running`. | Per delivered row |
| `get_job_results` | Read more rows of a running job. Re-reading rows already delivered is free. | Per newly delivered row |
| `get_account_usage` | OpenData balance, held amount for running jobs, rows delivered in 24 h. | Free |

### Specialized endpoints

Beyond `/mcp`, the same service exposes concrete per-endpoint tools (e.g. `amazon_com__search`,
`indeed_com__search`) so clients that prefer static tool sets can pin exactly what they need:

| Endpoint | Content |
|---|---|
| `POST /pack/{vertical}/mcp` | Concrete tools of one vertical (`ecommerce`, `travel`, `jobs`, `food`, `events`, `business`, `data`, `social`, ...) — `GET /packs` lists them |
| `POST /s/{site}/mcp` | Concrete tools of a single source, e.g. `/s/google-maps-scraper/mcp` |
| `POST /public/mcp` | The 5 generic tools, restricted to public-compliance sources — **free, no account needed** (catalog evaluation entry) |

### No account: pay per call

Agents that pay from their own wallet can skip the account: `https://ai.opendata.best/x402/mcp`
serves the same 170+ sources, and each paid call is quoted per row and paid on the spot (x402).
It lists five entry tools; every endpoint as its own tool is at
`https://ai.opendata.best/x402/mcp/full`. How to pay, with Python and TypeScript examples:
[opendata-best-web-data-mcp](https://github.com/kaneliu120/opendata-best-web-data-mcp#how-to-pay).
It is not part of the account-based server described above; see also
`listings/circle-agent-marketplace.md` and `listings/coinbase-bazaar.md`.

## Data coverage

Grouped by vertical below with examples. `GET https://ai.opendata.best/packs` returns the live list;
`search_sources` queries it by keyword.

| Vertical | Sources (examples) |
|---|---|
| eCommerce | Amazon, eBay, Walmart, Etsy, Alibaba 1688, Allegro, Shopee, Lazada, Mercado Libre, Temu, Target, Costco, Coupang, Rakuten, SHEIN, DHgate, Faire, Global Sources, Mercari, Monotaro, OLX, Watsons, asos, cdiscount |
| Travel | Agoda, Airbnb, Booking.com, Expedia, Trip.com, Tripadvisor, Skyscanner, Traveloka, Travelstart, Despegar |
| Jobs | Indeed, Glassdoor, Seek, Upwork, Freelancer, Bayt |
| Real estate & data portals | Zillow, Realtor.com, Rightmove, Zoopla, Immobilienscout24, Idealista, Immobiliare, Fotocasa-class regional portals, app stores and public data |
| Food delivery | DoorDash, Uber Eats, Deliveroo, foodpanda, foodora, Grab, iFood, PedidosYa, Rappi, Talabat, Wolt, Instacart |
| Events & tickets | Ticketmaster, SeatGeek, StubHub, Eventbrite, Eventim, AXS |
| Business & services | Yelp, ThomasNet, Kompass, Europages, IndiaMART, Fiverr, TaskRabbit, Thumbtack-class local services, Xometry, iPros |
| Social & media | Reddit, Telegram public channels, Nextdoor, Hacker News |
| Other | Google Maps, IMDb, Hugging Face, GitHub, Douban, Polymarket, US permits & licenses |

Row pricing default: **5000 micro-USD per row ($0.005)**. Every source carries its own
`maxRows` per call (typically 10–20 rows); larger collections are paginated through
`get_job_results`.

## Authentication

| Method | Header | Status |
|---|---|---|
| OAuth 2.1 | authorization-code + PKCE flow (S256), dynamic client registration, scopes `ai:extract` / `ai:read` | **Live** — authorization server at [shop.opendata.best](https://shop.opendata.best), discovered through `/.well-known/oauth-protected-resource` |
| API key | `Authorization: Bearer odk_...` | Live |
| API key (alt) | `x-api-key: odk_...` | Live |

`/mcp` is a protected resource: every method — including `initialize` and `tools/list` —
requires sign-in (OAuth) or an API key, and unauthenticated requests are answered with
HTTP 401 + `WWW-Authenticate` so OAuth-capable clients start the sign-in flow automatically.
To browse the catalog without an account use the free discovery endpoint
`https://ai.opendata.best/public/mcp` instead (`initialize`, `tools/list`, `server/discover`,
`ping` and the read-only catalog tools `search_sources` / `describe_source` stay open there).

## Billing in detail

- Rows are priced per source in micro-USD; the default is $0.005/row.
- On dispatch the service reserves `rows × unit price` from your OpenData balance; the capture is a
  cumulative high-water mark of rows actually delivered; the unused hold is released when the
  job finishes.
- **Never charged:** zero-row results, collection failures, upstream timeouts, re-reading rows
  already delivered.
- Marketplace gateway users (AWS Marketplace, other aggregators) are metered by their platform
  instead; your OpenData balance is not involved.
- Hard safety limits: ≤3 concurrent jobs per account, ≤2,000 delivered+reserved rows per 24 h
  per account across all sources.

## Privacy, terms, acceptable use

- Privacy: [shop.opendata.best/pages/privacy](https://shop.opendata.best/pages/privacy) — AI-channel sections live since 2026-11-28; working copy in `docs/privacy.md`
- Terms: [shop.opendata.best/pages/terms](https://shop.opendata.best/pages/terms) — AI-channel sections live since 2026-11-28; working copy in `docs/terms.md`
- Acceptable use: [shop.opendata.best/pages/acceptable-use](https://shop.opendata.best/pages/acceptable-use)

Data is collected from publicly accessible pages in compliance with applicable law, robots.txt
directives and source terms. The service does not bypass logins, CAPTCHAs or paywalls, and
declines harassment, spam, doxxing, re-identification or resale of raw tables.

## Support

- Email: **kane@opendata.best**
- Contact page: [shop.opendata.best/pages/contact](https://shop.opendata.best/pages/contact)
- Status/health: `GET https://ai.opendata.best/healthz`

## License

This repository (documentation, listing materials, `server.json`) is MIT-licensed — see
`LICENSE`. The opendata-best service itself is a commercial hosted service; use of the service
is governed by the terms linked above, not by the MIT license of this documentation repository.
