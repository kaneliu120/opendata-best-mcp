# opendata-best agent plugin

Portable plugin for coding agents that connects them to the
[OpenData Shop](https://ai.opendata.best) remote MCP server and teaches them how to use it.
Ask your agent for live product prices, hotel rates, job postings, property listings, restaurant
menus, event tickets or Google Maps places, and it returns structured rows from public web
data sources (live list: https://ai.opendata.best/packs).

The package follows the [Agent Plugins v1.0.0](https://agent-plugins.org) format and also ships a
Claude Code layout for Claude Code and Factory Droid:

```text
plugins/opendata-best/
├── plugin.json                 # Agent Plugins manifest (Hermes, Codex, Kiro, OpenClaw, Antigravity)
├── mcp.json                    # Agent Plugins MCP config: Streamable HTTP, https://ai.opendata.best/mcp
├── mcp_config.json             # Antigravity native MCP config (same server)
├── .claude-plugin/plugin.json  # Claude Code / Factory Droid manifest
├── .mcp.json                   # Claude Code / Factory Droid MCP config
└── skills/opendata-best/       # Agent Skill: workflow, client setup, source catalog
```

## Install

| Client | Command |
|---|---|
| Hermes Agent | `hermes plugins install kaneliu120/opendata-best-mcp` then `hermes plugins enable opendata-best` |
| Claude Code | `claude plugin marketplace add kaneliu120/opendata-best-mcp` then `claude plugin install opendata-best@opendata-best` |
| Factory Droid | `droid plugin marketplace add kaneliu120/opendata-best-mcp`, then install `opendata-best` from `/plugins` |
| Codex | `codex plugin marketplace add kaneliu120/opendata-best-mcp`, then install `opendata-best` from `/plugins` |
| Gemini CLI | `gemini extensions install https://github.com/kaneliu120/opendata-best-mcp` |
| Antigravity | `agy plugin install https://github.com/kaneliu120/opendata-best-mcp/tree/main/plugins/opendata-best` |
| pi | `pi install npm:pi-opendata-mcp` |
| Skill only (40+ agents) | `npx skills add kaneliu120/opendata-best-mcp` |

Other clients: see [skills/opendata-best/references/clients.md](skills/opendata-best/references/clients.md).

## Sign-in and billing

The plugin contains no API key. On first use your client signs you in to
[shop.opendata.best](https://shop.opendata.best) with OAuth 2.1 (PKCE, dynamic client
registration). Clients without MCP OAuth can send an `odk_...` API key as
`Authorization: Bearer ...` from their own secret settings.

Catalog tools (`search_sources`, `describe_source`, `get_account_usage`) are free. Collection
(`run_extraction`, `get_job_results`) is billed per delivered row from your prepaid OpenData balance: US$0.005
per row by default, at most 20 rows per call; zero rows, failures and timeouts are never charged.
New accounts can claim a US$1 free credit once on the [Balance page](https://shop.opendata.best/pages/account/balance) (verified email needed).

In Hermes the server is marked `trust: untrusted`, so every billable call asks for approval and
shows its declared cost, with a default budget of US$1 per chat (`spend_limit`). Change both in your
`config.yaml` if you prefer.

## What it does on your machine

- No local code, no scripts, no background process. The plugin is configuration (JSON) and
  Markdown instructions only.
- Network: every tool call goes to `https://ai.opendata.best`, which runs the collection on the
  source website and returns rows. Sign-in goes to `https://shop.opendata.best`.
- Credentials: OAuth tokens are stored by your agent client, not by the plugin.
- The tool list is served by the remote server at runtime and is not covered by a pinned commit.

## Policies

- Privacy: https://shop.opendata.best/pages/privacy
- Terms: https://shop.opendata.best/pages/terms
- Acceptable use: https://shop.opendata.best/pages/acceptable-use
- Support: kane@opendata.best

MIT licensed. The OpenData Shop service itself is a commercial hosted service governed by its terms.
