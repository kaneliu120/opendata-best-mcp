# Installing the OpenData Shop MCP server

Instructions for an AI agent (Cline, Roo Code, Kilo Code and similar) setting up this server for a user.

OpenData Shop is a hosted remote MCP server. There is nothing to clone, build or run locally.

- URL: `https://ai.opendata.best/mcp`
- Transport: Streamable HTTP
- Auth: OAuth 2.1 (preferred) or an API key sent as `Authorization: Bearer <key>`

## Steps

1. Open the client's MCP settings file (Cline: `cline_mcp_settings.json`, from the MCP Servers panel →
   Configure; Cline CLI: `~/.cline/data/settings/cline_mcp_settings.json`).
2. Add this entry under `mcpServers`, keeping any existing servers:

   ```json
   "opendata-best": {
     "type": "streamableHttp",
     "url": "https://ai.opendata.best/mcp",
     "disabled": false,
     "autoApprove": ["search_sources", "describe_source", "get_account_usage"]
   }
   ```

   Only the three free catalog tools are auto-approved. Leave `run_extraction` and
   `get_job_results` out of `autoApprove`: they are billed per delivered row.
3. Save. If the client supports MCP OAuth, it shows a sign-in prompt for the server; the user signs in
   or creates an account at shop.opendata.best in the browser. New accounts can claim a US$1 free credit once at https://shop.opendata.best/pages/account/balance.
4. If the client has no OAuth support, or the server stays disconnected with a 401 error, ask the user
   to create an API key at https://shop.opendata.best/pages/account/ai and to paste it into the
   settings file themselves as a header (never ask for the key in the chat):

   ```json
   "headers": { "Authorization": "Bearer odk_..." }
   ```

5. Verify: call `search_sources` with the query `jobs`. It returns a list of sources (for example
   `indeed-com`) and costs nothing.

## Using it

Follow search → describe → run: `search_sources` (site or category word) → `describe_source` (slug)
→ `run_extraction` with a small `maxResults` first. If the result says `status=running`, call
`get_job_results` with the `jobId`. Ask the user before large runs. Full guide:
[plugins/opendata-best/skills/opendata-best/SKILL.md](plugins/opendata-best/skills/opendata-best/SKILL.md).
