# Listing: RapidAPI（Nokia API Hub）— MCP 转换确认

> 状态：**零开发；需要 Kane 登录 provider 后台确认 MCP 转换已开启**
> 核实日期：2026-11-28
> 来源：调研报告 2026-11-27（RapidAPI 自动将 REST 端点转为 MCP tools，`mcp.rapidapi.com`）

## 背景

RapidAPI 上我们的 REST API 已上架（channel-edge 的 rapidapi provider 就是为此建的，`rapid.opendata.best`）。
RapidAPI 自动把已上架 REST API 的端点转换为 MCP tools——**零开发成本**，只需确认开关状态。

## 动作清单（Kane 亲自做，约 15 分钟）

1. 登录 RapidAPI provider 后台（rapidapi.com/provider 或 Nokia API Hub 对应入口）
2. 对每个已上架 API 检查 MCP 转换开关（可能在 API 设置或 "AI/MCP" 面板）
3. 若平台提供测试入口，验证生成的 MCP tools 能 list/call
4. 确认计费：MCP 调用是否走相同的 RapidAPI 订阅计费（行数计费 header `X-RapidAPI-Billing: Rows=` 已被我们的 gateway 正确返回，MCP 通道理论上复用同一计量）
5. 未开则打开；找不到开关就查 RapidAPI docs 或问平台支持

## 注意

- RapidAPI 的 MCP 转换是把 REST 端点暴露成 MCP tools，用户仍走 RapidAPI 订阅——**与我们的 x402/钱包渠道无冲突**，各渠道独立计费。
- 我们 gateway 的幂等/计费设计（`Rows=` 高水位）对 MCP 转换后的多次读取同样友好：重复读不计费。

## 前置条件

| 条件 | 状态 |
|---|---|
| REST API 已上架并通过 RapidAPI 审核 | ✅（channel-edge rapidapi provider 生产在跑） |
| 平台自动转换 | 待后台确认 |

## 未核实项

- 是否所有已上架 API 默认参与转换，还是要逐个 opt-in
- MCP 通道调用的计费粒度（每次调用 vs 行数）——建议 Kane 在后台用一个小 maxResults 测试确认 `Rows=` header 语义是否被 MCP 通道正确传导
