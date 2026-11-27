# Listing: AWS Marketplace — AI Agents & Tools / Agentic Commerce

> 状态：**材料就绪；阻塞在 AWS seller 账户注册（需 Kane 亲自做）+ quote-signing 工程改造**
> 核实日期：2026-11-28
> 来源：
> - https://docs.aws.amazon.com/marketplace/latest/userguide/listing-saas-ai-agents.html
> - https://docs.aws.amazon.com/marketplace/latest/userguide/agentic-commerce-products.md

## 关键结论（对照官方文档逐条核实）

Agentic Commerce 是「API delivery option」的一个 access model，**不是一个独立产品类型入口**：
创建产品时选 Product type = "AI agent or tool"、AI type = "API-based"，然后在 delivery
configuration 里 Access model 选 "Agentic Commerce"。

### 与我们 x402 架构的契合度 —— 有一个重大技术 gap

AWS 的 Agentic Commerce **不是**标准的 x402 协议直接使用，而是 x402 的扩展：

| AWS 要求（原文核实） | 我们的现状 | Gap |
|---|---|---|
| endpoint 是静态 HTTPS URL，未付费请求返回 402 + **签名的 x402 quote** | `/x402/mcp` 未付费返回 200 + isError 内的 x402 payload（MCP 形态），REST `/x402/s/{site}/v1/{ep}` 在 x402.opendata.best 上返回 402 | ⚠️ MCP 形态不返回 HTTP 402；REST 面在另一个主机。**需要确认 AWS 接受哪个形态** |
| quote 必须用注册的 **quote-signing key 签名**（JWKS URL 或 AWS KMS key） | 我们的 x402 quote 未签名（标准 x402 不需要签名） | ❌ **工程改造**：要加 quote 签名（`iss`、`aud=aws:marketplace`、`scheme=exact`、`network=aws:base`、`settlement.product_id` claim） |
| quote 里 `scheme=exact`、`network=aws:base` | 我们是 `upto`/`exact` + `eip155:84532`(Base Sepolia)/Base 主网 | ⚠️ `network` 必须是 `aws:base`（AWS 自己的结算通道，不是链上结算）——实际上是 AWS 代收，买家付 AWS 账单，quote 只是定价信令 |
| 买家 agent 拿 quote 去 AgentCore payments 换 AWS 签名的 payment token，endpoint 验证 token 后服务 | 我们目前验证的是链上 USDC 支付 | ❌ **工程改造**：要加 AWS payment token 验证路径 |
| 价格币种 USD，金额 ≤100,000，最多 8 位小数 | 符合（$0.005/row） | ✅ |
| 产品类型：MCP server 是 "AI tools" 的一种 | 我们是 MCP server | ✅ |
| OpenAPI spec ≤1MB（可选上传，给买家 agent 用） | 已备 568KB 聚合版（openapi.json） | ✅ |
| 区域：仅 us-east-1；只有 public usage offer；不支持免费试用/免费定价/private offer | — | ✅ 接受 |
| 官方提供 seller SDK（Python/TypeScript）+ agent skill `aws-marketplace-agentic-commerce` 辅助改造 | — | 可降低工作量 |

**结论：Agentic Commerce 需要一次专门的工程迭代（quote 签名 + payment token 验证 + 可能的 HTTP 402 形态），不是零成本接入。** AWS 提供 seller SDK 和 Claude/Cursor 用的 agent skill（aws/agent-toolkit-for-aws 仓库）可以大幅加速。estimated cost per request 填 `0.005 to 0.1`（1–20 行 × $0.005）。

## 提交入口

AWS Partner Central → Products and services → Create product
https://console.aws.amazon.com/partnercentral/products

## 前置条件逐项核对

| 条件 | 状态 | 说明 |
|---|---|---|
| AWS seller 账户（税务+银行信息） | ❌ **阻塞项，Kane 亲自注册** | 需要企业或个人税务信息、银行账户；调研报告标注「个人/非美主体可注册但需核实」仍未核实 |
| x402 endpoint 静态 HTTPS | ✅ | `https://x402.opendata.best/mcp`（MCP 形态）或 REST 面 |
| quote 签名（JWKS/KMS） | ❌ 工程改造 | 见上表 |
| OpenAPI spec ≤1MB | ✅ 已备 | 本仓 openapi.json（568KB，144 个 x402 操作的压缩版 + MCP 面；完整版在线 https://x402.opendata.best/openapi.json） |
| 图标 PNG | ✅ 已备 | assets/icon-512.png |
| 隐私/条款 URL | ✅ | https://shop.opendata.best/pages/privacy + /terms（注意：条款里的 AI 渠道段落还没发布，见 docs/terms.md 的 [NEW] 标记） |
| 退款政策文案 | ✅ 可引 | shop pages/refund + docs/terms.md |
| fulfillment URL | ✅ | https://shop.opendata.best （买家不需注册，可用 setup 说明页） |

## 表单字段文案（创建产品向导）

- **Product name**: `OpenData Best Web Intelligence`（28 字符，限 2–72）
- **Product type**: AI agent or tool
- **AI type**: API-based
- **Agent type**: AI tools → **MCP server**
- **Access model**: **Agentic Commerce**
- **Endpoint URL**: `https://x402.opendata.best/mcp`（或按 AWS 接受的形态定）
- **Estimated cost per request (USD)**: `0.005 to 0.1`
- **Public key source**: 建议 JWKS endpoint URL（需我们新部署 `/.well-known/jwks.json`）或 AWS KMS key（Kane 的 AWS 账户内创建，更简单）
- **Product categories**（最多 3 个，建议）: AI Agents & Tools 类目下选最接近的；外加 Data/Analytics 类
- **Short description**（草稿）:
  > Real-time structured web data for AI agents: 114 public sources (ecommerce, travel, jobs, real estate, food delivery, events) as MCP tools, pay-per-row. Zero rows and failures never charged.
- **MCP usage instructions**（≤4000 字符，草稿要点）:
  - 连接 URL、x402 支付流程（unpaid → 402 quote → AgentCore payment token → retry）
  - 5 个通用工具 vs `/x402/mcp` 的 200 个具体工具
  - 行计费语义、0 行不收费、maxRows 20
  - 示例：search_sources 查目录 → run_extraction 跑采集
- **EULA**: 可选 SCMP 标准合同或上传自定义（建议先用 SCMP 降低审核摩擦）
- **退款政策**（草稿）:
  > Charges are per delivered row only; zero-row results, collection failures and timeouts are never charged. Disputed charges are refunded through standard AWS Marketplace billing adjustments after ledger audit; contact kane@opendata.best with the job ID.

## 风险提示

- AWS 标准 SaaS public offer listing fee 适用（调研报告记约 3%；以 seller 协议为准）。
- 卖家审核：新 seller 的身份/税务/银行审核可能需要数周。
- allowlist 机制：新产品先 Limited 状态，可白名单测试后再 Public——正好适合做端到端验收。
- **不要同时挂 standard x402 和 AWS**：一个 endpoint 只能签一个 product_id 的 quote；文档明确一个 endpoint 服务一个产品。

## Kane 需要亲自做的步骤

1. 注册 AWS seller 账户（Partner Central，税务+银行）——最重的阻塞
2. 拍板工程改造排期（quote 签名 + payment token 验证；建议用 AWS 官方 seller SDK + agent skill）
3. 决定用 KMS key（简单）还是 JWKS endpoint（可轮换）
4. 创建产品、填表、提交审核
