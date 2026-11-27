# Listing: API.market — MCP 端点确认

> 状态：**零开发；需要 Kane 登录后台确认 MCP endpoint 已生效**
> 核实日期：2026-11-28
> 来源：https://api.market/sell（调研报告 2026-11-27 核实：平台自动为每个 API 生成 MCP endpoint `api.market/api/mcp/gateway`）

## 背景

API.market 上我们的 REST API 已上架（channel-edge 有 `config/apimarket.json` 与 `listing/apimarket/` 全套物料）。
平台自动为每个已上架 API 生成 MCP endpoint——**零开发成本**，只需要确认它已生效并在 listing 中可见。

## 动作清单（Kane 亲自做，约 15 分钟）

1. 登录 API.market seller 后台
2. 逐个打开已上架 API 的 listing，确认 MCP endpoint 存在且可见
3. 用平台给的 MCP 测试入口跑一次 tools/list（如果后台有），确认工具数与端点数一致
4. 若未生效：找后台的 MCP 开关或联系平台支持开通
5. 顺便核对：API.market 的定价与我们成本（$0.005/行 + 平台抽成 20%）是否仍有毛利

## 物料（如需更新 listing 文案）

- 现有 `listing/apimarket/*.md` 单站物料在 channel-edge 仓
- 描述模板沿用现有 REST listing，只需在末尾加一行：
  > This API is also available as MCP tools — connect your AI agent through the API.market MCP gateway endpoint shown on this page.

## 前置条件

| 条件 | 状态 |
|---|---|
| REST API 已上架 | ✅（调研报告确认） |
| 平台自动生成 MCP | ✅（平台侧零动作，只需确认） |

## 风险

- 平台分成 80/20，注意 MCP 通道的计费是否与 REST 一致（需后台确认 MCP 调用的计费单位）
- API.market 的 MCP gateway 是平台代理，用户认证走平台 key——我们端不需要改动

## 未核实项

- MCP endpoint 的计费粒度（按调用 vs 按行）——需 Kane 在后台看或问平台
- 是否每个 API 都要单独开 MCP 开关，还是全局默认开
