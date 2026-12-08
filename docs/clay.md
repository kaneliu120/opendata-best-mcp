# Using OpenData Shop in Clay

OpenData Shop returns live public web data as structured rows: job postings, local businesses,
marketplace sellers and B2B company directories (live list: https://ai.opendata.best/packs). Each call collects fresh data
on demand and bills **$0.005 per delivered row**. Calls that return zero rows, fail upstream or time
out are not charged.

This page shows how to call OpenData Shop from a Clay table today with Clay's **HTTP API**
enrichment, and lists the field mappings we propose for a native Clay integration.

## 1. What you need

- An OpenData API key (`odk_...`). Create an account and a key at
  [shop.opendata.best/pages/account/ai](https://shop.opendata.best/pages/account/ai). New accounts
  can claim a US$1 free credit once on the [Balance page](https://shop.opendata.best/pages/account/balance).
- In Clay, store the key as a secret or paste it into the header field. Never put the key in a
  table column or a shared template.

## 2. One request shape for every source

Every source is reached through one HTTPS endpoint with JSON-RPC 2.0:

| Setting | Value |
|---|---|
| Method | `POST` |
| URL | `https://ai.opendata.best/mcp` |
| Headers | `Authorization: Bearer odk_YOUR_KEY` · `Content-Type: application/json` · `Accept: application/json` |
| Body | see below |

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "run_extraction",
    "arguments": {
      "site": "google-maps-scraper",
      "endpoint": "search",
      "arguments": { "searchQuery": "{{Category}} in {{City}}" },
      "maxResults": 5
    }
  }
}
```

`{{Category}}` and `{{City}}` stand for Clay columns: insert them with Clay's column picker.

The rows are in `result.structuredContent.rows` (one object per entity). The same object also
carries `jobId`, `status`, `done`, `hasMore`, `nextOffset`, `rowCount` and `rowsBilled`. If a
source needs longer than the synchronous window, the response has a `jobId` and `done: false`
but no rows yet; read them with a second HTTP API column that calls `get_job_results` with that
`jobId` and `offset` set to `nextOffset` (or `0` the first time). Re-reading rows is free:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": { "name": "get_job_results", "arguments": { "jobId": "{{jobId}}", "offset": 0 } }
}
```

To check what a source accepts before you build a column, call `describe_source` with
`{"site": "<site>"}`. It is free and needs no key at `https://ai.opendata.best/public/mcp`.

## 3. Recipes and field mappings

Keep `maxResults` small (3 to 10). Each source has a per-call maximum (10 or 20 rows).

### Hiring signals: open roles at a company

| | |
|---|---|
| Source | `indeed-com` / `search` (60+ country sites) |
| Arguments | `{"keyword": "{{Company Name}}", "location": "{{City}}", "country": "us"}` |
| Output columns | `title`, `company`, `location_text`, `salary_text`, `posted_relative`, `url`, `jobKey` |
| Use | flag accounts that are hiring for a role, count open roles, route by location |

### Local businesses by category and city

| | |
|---|---|
| Source | `google-maps-scraper` / `search` (United States) |
| Arguments | `{"searchQuery": "{{Category}} in {{City}}"}` |
| Output columns | `name`, `category`, `address`, `addressParts`, `phone`, `website`, `rating`, `review_count`, `latitude`, `longitude` |
| Alternative | `yelp-com` / `search` with `{"findDesc": "{{Category}}", "findLoc": "{{City}}", "market": "us"}` → `name`, `url`, `rating`, `phones`, `address.full` |

### E-commerce sellers

| | |
|---|---|
| Source | `etsy-com` / `shops` |
| Arguments | `{"mode": "search_shops", "query": "{{Niche}}"}` or `{"shopName": "{{Etsy Shop}}"}` |
| Output columns | `shopName`, `url`, and the shop's `org` and `web` objects |
| Source | `ebay-com` / `sellers` |
| Arguments | `{"seller": "{{eBay Seller ID}}", "market": "US"}` |
| Output columns | `title`, `price`, `currency`, `condition`, `shipping`, `rating`, `itemUrl` (the seller's live listings) |

### B2B companies and suppliers

| | |
|---|---|
| Source | `kompass-com` / `search` (70+ country directories) |
| Arguments | `{"mode": "company_search", "country": "de", "query": "{{Product Keyword}}"}` |
| Output columns | `companyName`, `website`, `phones`, `address.full`, `naceCodes`, `employees`, `certifications`, `url` |
| Source | `thomasnet-com` / `search` (US industrial suppliers) |
| Arguments | `{"query": "{{Product Keyword}}"}` |
| Output columns | `name`, `website`, `annualSales`, `numberEmployees`, `yearFounded`, `primaryPhone`, `address.full`, `url` |

Thomasnet phone numbers are redacted unless you set `"redactPhones": false`.

Other sources follow the same pattern. The full list with every endpoint and its inputs is in
[llms.txt](https://ai.opendata.best/llms.txt) and the [OpenAPI document](https://ai.opendata.best/openapi.json).

## 4. Limits

- Per API key: up to 3 collection jobs running at the same time and 2,000 delivered rows per rolling
  24 hours across all sources. Ask us if you need more.
- Rows per call: 10 or 20 depending on the source (`maxRows` in `describe_source`).
- Data is collected from public pages only. We do not use end-user logins and do not return
  private account data.

## 5. Errors

| Response | Meaning | Charged |
|---|---|---|
| HTTP 401 | missing, invalid or revoked key | no |
| `result.isError: true`, error code `no_results` | the query matched nothing | no |
| `result.isError: true`, input error | an argument is not accepted by that endpoint; check `describe_source` | no |
| `result.isError: true`, `upstream_failed` or `upstream_timeout` | the source failed this time; retry later | no |

## Contact

See [Support](../README.md#support) or the [contact page](https://shop.opendata.best/pages/contact).
