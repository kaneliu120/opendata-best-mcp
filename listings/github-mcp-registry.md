# Listing: GitHub MCP Registry (github.com/mcp)

> 状态：**材料就绪，等 Kane 拍板后手动提交**
> 核实日期：2026-11-28
> 来源：
> - https://github.com/github/github-mcp-server/discussions/1257 （onboarding 流程，trent-j 官方答复 2026-05-19）
> - https://registry.modelcontextprotocol.io/v0.1/servers?search=opendata （已发布的 x402 条目，2026-11-26 active+isLatest）
> - https://modelcontextprotocol.io/registry/quickstart + /remote-servers + /authentication （schema 2025-12-11）

## 提交入口

在 https://github.com/github/github-mcp-server/discussions/1257 评论请求 onboarding
（调研报告写的 modelcontextprotocol/registry#1257 链接重定向到同一讨论串；最新评论都发在这里）。
**注意**：这是公开评论，Kane 用自己的 GitHub 账号发。

## 流程（已核实）

1. 先发布到官方 MCP Registry，条目必须 `active` + `isLatest` ✅（`best.opendata.x402/web-intelligence` 已在，2026-11-26 发布）
2. 在 discussion #1257 评论请求人工 onboarding（人工精选，FAF 案例：2026-05 请求 → 2026-06-30 上架，约 6 周）
3. onboard 后新版本自动从官方 Registry 同步

## 前置条件逐项核对

| 条件 | 状态 | 说明 |
|---|---|---|
| 官方 Registry active+isLatest | ✅ 已有 x402 条目 / ✅ AI 条目本轮发布 | 现有条目是 x402 面（`best.opendata.x402/web-intelligence`）。本轮（2026-11-28）发布 `best.opendata.ai/web-intelligence`（ai.opendata.best 钱包+OAuth 面，命名空间用 HTTP 验证，复用同一把 ed25519 密钥） |
| 公开 GitHub 壳仓 | ✅ 已公开（2026-11-28） | github.com/kaneliu120/opendata-best-mcp（Kane 已批准提交） |
| LICENSE（非 GPL） | ✅ 已备 | MIT（本仓） |
| PNG 图标 | ✅ 已上线 | `https://ai.opendata.best/icon.png` 200 image/png（2026-11-28，channel-edge main 7ef7270 部署后） |
| 描述 ≤100 字符 | ✅ | "180+ real-time structured web data sources for AI agents, billed per delivered row."（89 字符） |
| server.json 符合 2025-12-11 schema | ✅ 已备 | 见本仓 server.json |
| 域名验证 | ✅ HTTP 验证已在 ai.opendata.best 上线 | `https://ai.opendata.best/.well-known/mcp-registry-auth` 200（2026-11-28，与 x402 同一把 ed25519 密钥，签名私钥留在部署服务器上不出机）——命名空间 `best.opendata.ai/*` 可直接发布；`best.opendata/*`（apex）需另加 DNS TXT 或 apex HTTP |

## 需要 Kane 决策的关键点

**双条目还是单条目**：observed practice 允许同一 URL 多个条目，但我们的 x402 和 ai 是不同计费面：

- 方案 A（推荐）：GitHub 目录先只推 **x402 条目**（已在 Registry，零额外动作），因为 github.com/mcp 受众偏开发者，x402 无需注册即可用，转化阻力最小；但 FAF 先例说明审核慢，内容话术仍是人工挑。
- 方案 B：发 `best.opendata/ai` 第二条目（钱包面，server.json 已备好），GitHub 目录同时申请两个。
- ~~注意：`/mcp` 主端点目前需要 `odk_` key~~ **已过时：OAuth 2.1 已于 2026-11-28 上线**，一键安装后走浏览器登录授权即可，无需处理 key。`/mcp` 全方法（含 initialize/tools/list）需要登录或 API key（2026-11-28 起按 MCP 授权规范前置 401）；无账号浏览目录用免费发现入口 `/public/mcp`。

## 表单文案（评论草稿，Kane 过目后自己发）

```
### Onboarding request: OpenData Best (`best.opendata.x402/web-intelligence`)

Requesting initial onboarding to github.com/mcp, following the registry-first
process in this thread. Values read from the official MCP Registry on 2026-11-28.

| Field | Value |
| --- | --- |
| Registry name | `best.opendata.x402/web-intelligence` (DNS-verified namespace on opendata.best) |
| Version | 1.0.0, `active`, `isLatest: true` |
| Transport | Remote, streamable HTTP at `https://x402.opendata.best/mcp` |
| Auth | None required for discovery; paid tool calls use x402 v2 (USDC on Base) — no account, no API key |
| Repository | https://github.com/kaneliu120/opendata-best-mcp (MIT; listing docs + server.json; the service itself is hosted) |
| License | MIT (repository); the service is commercial, pay-per-row |
| Docs | https://shop.opendata.best |

**What it does:** 180+ real-time structured web data sources (ecommerce, travel,
jobs, real estate, food delivery, events) as MCP tools, billed per delivered row
in USDC on Base via x402 v2 — zero rows and failures are never charged.
initialize and tools/list answer without payment (200 tools).

Verification:

    curl "https://registry.modelcontextprotocol.io/v0.1/servers?search=best.opendata.x402"
    curl "https://api.mcp.github.com/v0.1/servers?search=opendata"   # currently 0 results
```

若走双条目方案，再附一段同样的表给 `best.opendata/ai`（URL `https://ai.opendata.best/mcp`，Auth 写 `Authorization: Bearer odk_... API key, OAuth 2.1 rolling out`）。

## 风险提示

- 审核周期数天到数周（FAF 6 周；最近 nstdata/checkleaked 等 11 月底的请求尚无回复，排队中）。
- 评论是公开的，文案里不要出现内部信息；x402 条目不涉及合规红线措辞问题（GitHub 无加密禁令）。
- github.com/mcp 的 VS Code 一键安装按钮会自动跟随——对 x402 无需注册是加分项。

## Kane 需要亲自做的步骤

1. ~~拍板单条目还是双条目~~ ✅ Kane 2026-11-28 批准提交（AI 条目已发 `best.opendata.ai/web-intelligence`）
2. ~~把本仓建成公开 GitHub 仓~~ ✅ 已公开
3. ~~若用 icons 字段：部署 icon~~ ✅ 已上线
4. ~~发布第二条目~~ ✅ mcp-publisher login http（--domain ai.opendata.best）+ publish 已完成
5. 用自己的 GitHub 账号在 discussion #1257 发评论（**这是 github.com/mcp 目录的人工 onboarding，Kane 亲自发**）
