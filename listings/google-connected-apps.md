# Listing: Google Connected Apps Platform（预备稿，硬阻塞在 OAuth 2.1）

> 状态：**可提交准备就绪——OAuth 2.1 已上线（2026-11-28）**；剩 Search Console 域名验证与 Kane 账号操作
> 核实日期：2026-11-28
> 来源：调研报告 2026-11-27（https://developers.google.com/connected-apps + connected.google.com/console/help/?apply）

## 提交入口

预览期申请：https://connected.google.com/console/help/?apply
正式 console：connected.google.com（分阶段放行）

## 前置条件逐项核对

| 条件 | 状态 | 说明 |
|---|---|---|
| **OAuth 2.1（必需）** | ✅ 已上线 | OAuth 2.1 + PKCE S256 + DCR 全部实现（shop 授权服务器，2026-11-28） |
| domain token（域名验证） | 🔶 | Search Console 验证 opendata.best，Kane 做 |
| 测试账号 | 🔶 方案已备 | 同其他平台 |
| 3+ 示例 prompts | ✅ 已备 | 见下 |
| 隐私政策 | ✅ AI 段落已发布 2026-11-28 | |

## 表单文案草稿

- **Name**: OpenData Best Web Data
- **Description**:
  > Real-time structured web data from public web sources for Gemini-powered agents: ecommerce prices and listings, travel rates, job postings, real-estate listings, food delivery, events and business directories. Metered per delivered row; empty results are never charged.
- **Example prompts**（3+）:
  1. "Find available data sources for flight prices."
  2. "Extract 5 product rows for 'wireless earbuds' from Amazon via opendata-best."
  3. "List job postings for a product manager in Toronto and summarize salary mentions."
  4. "What is my remaining opendata-best balance?"
- **类别**: Data / Developer tools（以实际选项为准）

## 风险提示

- Google 对数据采集成类服务无公开明文禁令，但审核标准不透明
- 分阶段放行，时间不可控

## Kane 需要亲自做的步骤

1. ~~等 OAuth 2.1 上线~~ ✅ 已上线
2. Search Console 验证域名（Kane）
3. 提交 preview 申请
