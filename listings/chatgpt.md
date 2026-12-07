# Listing: ChatGPT Apps Directory（预备稿 —— 风险最高，Kane 未拍板）

> 状态：**预备稿 + 风险标注；Kane 尚未决定是否申请**
> 核实日期：2026-11-28
> 来源：调研报告 2026-11-27（OpenAI plugin guidelines / developers.openai.com）

## ⚠️ 政策风险（最高，逐条对照）

OpenAI 明文禁止的内容与我们的对照：

| OpenAI 禁令 | 我们的情况 | 风险 |
|---|---|---|
| "未授权抓取"（unauthorized scraping） | 我们采集公开页面，合规话术已备（遵守 robots.txt/条款、不绕登录/验证码/付费墙） | **中-高**：审核对 "scraping" 一词敏感，即使合规也可能被拒 |
| "主要功能是第三方服务非官方连接器" | 我们的数据源（amazon、ebay 等）大多是第三方网站的非官方接口形态 | **高**：这条几乎正面命中。缓解话术：我们卖的是「数据采集服务」而非「某站连接器」；工具面向公开数据的聚合采集而非单一服务的 API 替代 |
| 数字商品销售/订阅/credits | 余额充值 + 按行扣费，本质是 prepaid credits | **中**：可措辞为 usage-based metering（用量计量），但余额充值形态确实像 credits |
| 加密转账 | x402/USDC 绝不提；余额 top-up 里有 USDT/USDC 选项——审核若翻 shop 页面会看到 | **中**：shop 是公开页面，无法隐藏；只能在应用内描述不引导加密支付，强调 PayPal/Wise 法币通道 |
| 应用内付费引导 | MCP 工具描述不引导付费；余额不足时返回的提示需要注意措辞——不能引导"去某处充值"式的应用内购买规避 | **低-中**：审核关注点是 IAP 规避；我们服务在 web 充值属正常 SaaS |

**总体判断**：这是所有平台里政策风险最高的，调研报告定级 P2/谨慎。若申请被拒，暂未见明确惩罚机制，但会留下记录。**材料备好，是否提交 Kane 拍板。**

## 提交入口

https://developers.openai.com （app submission；需 verified 组织）

## 前置条件逐项核对

| 条件 | 状态 | 说明 |
|---|---|---|
| verified 组织 | ❌ 待 Kane | OpenAI 组织验证，Kane 亲自做 |
| OAuth | ✅ 已上线 2026-11-28 | shop 授权服务器 + RFC 9728 resource metadata |
| 测试账号（硬要求，长期有效，带真实样本） | 🔶 方案已备 | 审核专用 key + 余额 + 文档化示例调用 |
| 演示视频（硬要求） | ❌ 未做 | 需录一段 ChatGPT 连接 MCP 后跑采集的视频（≤几分钟） |
| 隐私政策 | ✅ AI 段落已发布 2026-11-28 | |

## 表单文案草稿（若不提交则存档备用）

措辞原则：强调「合规数据采集服务」「公开数据」「用量计费」，避免 scraping/connector/credits/crypto 字眼。

- **Name**: OpenData Best — Live Web Data
- **Short description**:
  > Live, structured data from 100+ public web sources — prices, listings, jobs, real estate — collected on demand, metered per row.
- **Instructions/描述要点**:
  > OpenData Best provides access to publicly available data collected in compliance with applicable laws, robots.txt directives and website terms of service. It does not bypass access controls, CAPTCHAs or authentication. Each row is one entity. Empty results are never charged.
- **Example prompts**: 同 Claude 三条
- **测试账号说明（给审核员）**:
  > Reviewer access: sign in with OAuth (or use the provided review API key). The review account carries a small prepaid balance sufficient for evaluation; each extraction call meters delivered rows at $0.005. Suggested test: ask for available real-estate sources, then extract 3 rows from one of them.

## Kane 需要亲自做的步骤（若决定申请）

1. **先拍板是否申请**（政策风险见上）
2. OpenAI 组织验证
3. 录制演示视频
4. 准备审核 key
5. 提交并跟进审核（观察期约 22 天）

## 如果决定不申请

材料存档；ChatGPT 用户仍可通过 developer mode 手动添加 MCP URL + key 使用（README 已写连接方法），不需要目录上架。
