# Listing: Coinbase Bazaar / Agentic.Market（已收录，争取 curated）

> 状态：**已自动收录；维护任务 = 补 PNG 图标 + 确认 schema 完整 + 主网实付**
> 核实日期：2026-11-28
> 来源：
> - https://docs.cdp.coinbase.com/x402/docs/get-discovered（调研报告 2026-11-27 核实；本次 fetch 到的是新版 x402 docs 首页，get-discovered 页已并入新文档结构，具体要求以调研报告记录为准）
> - x402 端点实测（2026-11-28）

## 现状

x402.opendata.best 已被 Bazaar 自动收录（调研报告确认）。curated 精选要求：

| 要求 | 状态 | 说明 |
|---|---|---|
| 主网实付（非测试网） | ✅ **已核实主网（2026-11-28）** | 生产 `/data/channel-edge-x402/.env` `EDGE_X402_NETWORK=eip155:8453`（Base 主网）；mem0 项目状态记录 98/99 站主网实付结算闭环、收款地址实收 0.313 USDC |
| 30 天可用性 ≥99% | ✅（推断） | 服务持续在线；`tools/x402 Bazaar keep-alive payer and twice-monthly timer`（commit 7c6b1c6）说明已有保活机制 |
| 完整 input schema + 描述 | ✅ | 实测每个工具的 inputSchema 完整（见 /x402/mcp tools/list，200 工具） |
| 图标 resource.iconUrl（**PNG，不支持 SVG**） | ✅ ai 渠道已上线 / ⚠️ x402 渠道未上线 | `https://ai.opendata.best/icon.png` 200 image/png（2026-11-28）；`https://x402.opendata.best/icon.png` 仍 404——icon 路由代码在 main（provider in ai,x402 都有），**x402 渠道容器需重建到 main 7ef7270** |
| 描述 ≤500 字符（防注入筛查） | ✅（推断） | 实测工具描述约 200–300 字符 |
| 30 天内要有结算，否则移出索引 | ✅（机制已在） | keep-alive payer 双月定时器就是为此建的 |

## 需要核实/修复的项（按优先级）

1. ~~**主网 vs 测试网**~~ ✅ 已核实主网 eip155:8453（2026-11-28）
2. **iconUrl 接线**：查 `app/x402_payment.py` 的 `declare_discovery_extension` / `OutputConfig` 是否输出 iconUrl；没有则补上
3. **x402 渠道重建部署到 main 7ef7270**（当前镜像 3973254；icon 路由已在代码里，重建即上线 x402.opendata.best/icon.png）

## iconUrl 目标状态

`https://x402.opendata.best/icon.png`（512×512 PNG，1 天缓存）——代码已在分支上，部署即用。

## 风险提示

- Bazaar 描述防注入筛查：工具描述全英文、无指令性措辞 ✅
- 30 天无结算会被移出索引——keep-alive payer 已兜底，注意它真的在跑（systemd timer）
- curated 是人工审核，时间不可控；收益是 agentic.market 精选流量

## Kane 需要亲自做的步骤

1. ~~拍板/确认主网切换~~ ✅ 已是主网
2. 批准 x402 渠道重建部署（icon 路由随 main 上线）
3. 无表单要填——curated 是自动+人工的，不需要提交动作
