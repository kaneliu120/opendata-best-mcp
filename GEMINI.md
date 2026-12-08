# OpenData Shop

The `opendata-best` MCP server returns live, structured data from public websites
(ecommerce, travel, jobs, real estate, food delivery, events, local businesses, app stores) as
one row per entity. Rows are billed per delivered row from the user's prepaid OpenData balance
(default US$0.005 per row; zero rows, failures and timeouts are free).

Workflow:

1. `search_sources` with a site or category word (`amazon`, `hotels`, `jobs`, `maps`). It matches
   source names and categories, not the thing the user wants. An empty query lists all sources.
2. `describe_source` for the chosen site slug: read the endpoint inputs, example call, price per
   row and row limit before running.
3. `run_extraction` with a small `maxResults` (5 to 10) first. Ask the user before a run of more
   than about 100 rows or US$0.50.
4. If the result says `status=running`, call `get_job_results` with the `jobId` and next `offset`.
5. Show the rows as a table, name the source site, and say how many rows were delivered.

If a call fails with 401, the user needs to sign in (Gemini CLI runs the OAuth flow for this
server) or configure an API key from https://shop.opendata.best/pages/account/ai. Never ask the
user to paste a key into the chat. `get_account_usage` shows the OpenData balance.

Use it for public commercial information (products, prices, listings, jobs, businesses, events).
Do not use it to profile private individuals, collect personal contact details, or send spam.
