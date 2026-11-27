# Listing: Circle Agent Marketplace (agents.circle.com)

> 状态：**可提交（前置条件基本满足）；等 Kane 拍板**
> 核实日期：2026-11-28
> 来源：
> - https://developers.circle.com/agent-stack/agent-marketplace/get-listed（官方 get-listed 页，2026-07-28 更新）
> - intake form: https://forms.gle/7YFzvdmMcn1JH5tF6

## 提交入口

Google Forms intake：https://forms.gle/7YFzvdmMcn1JH5tF6
人工审核（官方原文："Listings are reviewed and approved manually today. A self-serve,
automated submission flow is coming."）。

## 前置条件逐项核对（官方三条 + 推论）

| 条件 | 状态 | 说明 |
|---|---|---|
| service payable：未付费请求返回 `402 Payment Required`，付费后服务资源 | ⚠️ **形态风险** | 我们的 REST 面 `POST https://x402.opendata.best/x402/s/{site}/v1/{endpoint}` 未付费时——需实测确认返回 HTTP 402（x402 标准流程如此）；但 MCP 面 `/x402/mcp` 是 HTTP 200 + isError 内嵌 x402 payload。**intake 应填 REST 面**。注意：ai.opendata.best 主机上没有 REST x402 路径（实测 404/401），x402 REST 只在 x402.opendata.best |
| 已发布 OpenAPI spec（硬性要求，"so agents can read its inputs and outputs"） | ✅ | https://x402.opendata.best/openapi.json （3.1.0，271 paths，172 采集操作，1.3MB 在线可访问） |
| 确认收款钱包地址（随表单提交，会被制裁筛查） | ✅ | `0x5aDEcdcD11abD13Ab021B611C67929816C398d04`（x402 端点实返回的 payTo 地址，imToken；Kane 已确认在用的收款地址） |
| 持续健康检查（"stays listed only while it is reachable"） | ✅ | 服务在线，/healthz 200 |

## 需要实测确认的一件事（提交前必做）

```
curl -s -o /dev/null -w '%{http_code}' -X POST https://x402.opendata.best/x402/s/agoda-com/v1/search \
  -H 'content-type: application/json' -d '{"destination":"Bangkok","maxResults":1}'
```
预期 HTTP 402。若为其他码，需在 intake 里换写法或先修。（本材料准备期间未执行 POST 计费面探测以免触发计费逻辑——虽然 0 行不收费，但仍建议 Kane 或在下个测试窗口确认。注：x402 未付费请求本来就只返回 402 不执行采集，无费用。）

## 表单字段文案（Google Form 典型字段，按官方描述推定：endpoint URL、payout wallet、short description）

- **Endpoint URL**: `https://x402.opendata.best/openapi.json` 作为 spec；endpoint 本体 `https://x402.opendata.best`（172 个 POST /x402/s/{site}/v1/{endpoint} 资源）
  - 若表单只要一个 URL：填 `https://x402.opendata.best` 并在描述里给 openapi URL 和 `/.well-known/x402`
- **Payout wallet address**: `0x5aDEcdcD11abD13Ab021B611C67929816C398d04`（Base）
- **Short description**（草稿）:
  > Real-time structured web data APIs: 99 public sources / 172 endpoints (ecommerce, travel, jobs, real estate, food delivery, events ticketing) payable per delivered row in USDC on Base via x402 v2 (upto Permit2 + exact EIP-3009). One row = one entity; zero rows, failures and timeouts are never charged. MCP tools also available at POST /x402/mcp (200 tools). OpenAPI: https://x402.opendata.best/openapi.json
- **Category**（若有）: Data / Web intelligence / AI tooling
- **Network**（若有）: Base（主网 eip155:8453；当前 accepts 里同时出现 eip155:84532 Sepolia——**提交前需要确认主网生产配置**，见风险）

## 风险提示

1. **测试网 vs 主网**：实测 `/x402/mcp` 的 accepts 返回 `eip155:84532`（Base Sepolia 测试网）+ Sepolia USDC 合约地址。Coinbase Bazaar curated 要求主网实付，Circle 面向生产 agent 同样。**提交前必须确认生产是否已切主网，或 intake 里说明网络**。这是本批材料里最需要先核实的技术点。
2. 制裁筛查针对收款钱包：确认该钱包历史干净。
3. 持续健康检查：服务若下线会被摘出目录——目前单点部署在 ns515786，注意维护窗口。
4. Circle 目录是 compliance-first curated：描述里不要出现红线站（bet365/facebook/linkedin/tiktok/youtube scraper 系）——openapi.json 里本来就没有这些站 ✅（红线站不在 x402 面）。

## Kane 需要亲自做的步骤

1. 确认/拍板 x402 生产网络（主网 Base eip155:8453 是否已切）
2. 实测一次未付费 POST 确认 HTTP 402 形态（0 行不收费，无成本）
3. 用 Google 账号填 intake form
4. （可选但推荐）确认 `.well-known/x402` 里的 ownershipProofs 已配置，加速人工审核
