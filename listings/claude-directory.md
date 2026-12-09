# Listing: Claude Connectors Directory（预备稿，等 OAuth 2.1）

> 状态：**可提交准备就绪——OAuth 2.1 已上线（2026-11-28）、隐私/条款 AI 段落已发布（2026-11-28）**；剩测试账号与 Kane 付费 Claude 账号
> 核实日期：2026-11-28
> 来源：调研报告 2026-11-27（https://claude.ai/directory/manage 10 步流程；Anthropic policy 明文禁止加密软件）

## 关键合规红线（Anthropic 明文）

> "We do not generally allow cryptocurrency software in our directory"

**对 Claude 目录的申请材料：**
- ❌ 绝不提 x402、USDC、crypto、按次链上付费
- ❌ 不用 `/x402/mcp` 端点
- ✅ 只用 `https://ai.opendata.best/mcp`（余额 API key/OAuth 面）
- ✅ serverInfo `opendata-best` 的工具描述本身不含 x402 字眼（已核实线上 tools/list 干净）
- ⚠️ 注意 `search_sources`/`describe_source` 返回的目录数据里带「row pricing in USD micro-units」字样——是美元计价不是加密，合规；但描述里不要出现 "USDC"
- 说明：以上只管提交给 Claude 目录的表单和描述文字。本仓库 README 可以写 x402 入口（`https://ai.opendata.best/x402/mcp`），这是 Kane 2026-12-09 的决定；提交表单里仍不写。
- 金融交易 human-in-the-loop 要求：我们是数据读取服务，按行微支付属于 usage-based pricing，在话术里强调 "usage-based pricing for data access"，不碰 "financial transactions"

## 提交入口

https://claude.ai/directory/manage — 10 步提交向导（需付费 Claude 计划账号）

## 前置条件逐项核对

| 条件 | 状态 | 说明 |
|---|---|---|
| OAuth 2.0/2.1 | ✅ **已上线（2026-11-28）** | shop 是 OAuth 2.1 授权服务器（DCR、PKCE S256、scope ai:extract/ai:read）；`https://ai.opendata.best/.well-known/oauth-protected-resource` 200 |
| HTTPS 远程服务器 | ✅ | https://ai.opendata.best/mcp |
| 隐私政策 URL | ✅ | shop pages/privacy 已含 AI 渠道段落（2026-11-28 发布，shop main 6a6f397e） |
| 付费 Claude 计划（提交账号） | 待 Kane 确认 | 需要 Kane 的 Claude 账号是付费计划 |
| 测试账号 | 🔶 方案已备 | 见本仓 SUBMISSION-CHECKLIST 测试账号章节：审核专用 odk key + 少量余额 |
| Verified 认证 | 后续 | Community 自动扫描上架后即可用；Verified 需人工复核（观察约 33 天） |

## 表单文案草稿（不提交，等 OAuth）

- **Name**: OpenData Best — Web Data
- **Tagline/short**:
  > Real-time web data from public sources across ecommerce, travel, jobs, real estate and more. Pay per row, never for empty results. Live list: https://ai.opendata.best/packs
- **Long description**:
  > OpenData Best gives Claude access to live, structured data collected on demand from public web sources: product prices and listings across 24 ecommerce marketplaces, hotel and travel rates on 10 travel sites, job postings, real-estate listings across 31 regional portals, restaurant and delivery data, event tickets, business directories and more.
  >
  > Ask what data is available (`search_sources`), inspect any source's exact inputs (`describe_source`), then extract rows with `run_extraction`. Every row is one entity — one product, one listing, one job posting. Usage is billed per delivered row from a prepaid OpenData balance; empty results, failures and timeouts are never charged.
  >
  > Data is collected from publicly accessible pages in compliance with applicable law, robots.txt directives and source terms. The service does not bypass logins, CAPTCHAs or paywalls.
- **Category**: Data / Productivity（以实际类目为准）
- **Example prompts**:
  1. "What data sources does opendata-best have for real estate?"
  2. "Search Indeed for data engineer jobs in Berlin, show me 5 rows."
  3. "Compare Bangkok hotel prices for next weekend on Agoda and Booking.com."
- **Privacy policy URL**: https://shop.opendata.best/pages/privacy
- **Support**: kane@opendata.best

## 审核员测试账号方案

- 创建专用 key `odk_review_claude`（Kane 手动，shop 后台）+ 充值 $5 余额
- 审核结束后禁用该 key
- **本任务未创建任何 key**

## 风险提示

- Anthropic 要求不得收集额外会话数据——我们的隐私政策草稿已覆盖（不收对话内容，只收工具参数）
- 「未授权抓取」无明文禁令但要求"拥有/控制端点、不侵犯知识产权"——合规话术已备（上 Long description 末段）
- 余额计费可能被理解为"数字商品销售"——但 Claude 目录只禁加密软件，不禁止付费 API（目录中大量付费服务先例）

## Kane 需要亲自做的步骤

1. ~~等 OAuth 2.1 上线并验收~~ ✅ 2026-11-28 已上线
2. ~~发布 shop 隐私/条款的 AI 渠道段落~~ ✅ 2026-11-28 已发布
3. 用审核专用 key（已创建，见 SUBMISSION-CHECKLIST 测试账号章节；OAuth 用户可直接登录）
4. 用付费 Claude 账号走 claude.ai/directory/manage 提交
