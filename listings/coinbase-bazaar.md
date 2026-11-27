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
| 主网实付（非测试网） | ⚠️ **待确认** | 实测 `/x402/mcp` accepts 网络是 `eip155:84532`（Base **Sepolia 测试网**），USDC 合约 `0x036CbD53842c5426634e7929541eC2318f3dCF7e` 也是 Sepolia 测试币。若生产确实在测试网，curated 无望且会影响所有 x402 平台——**这是最高优先核实项**。注意：也可能是多网络并存（mem0 记录过多链 builder 代码分支 feat/x402-multichain-builder-code），需查生产 x402 渠道配置 |
| 30 天可用性 ≥99% | ✅（推断） | 服务持续在线；`tools/x402 Bazaar keep-alive payer and twice-monthly timer`（commit 7c6b1c6）说明已有保活机制 |
| 完整 input schema + 描述 | ✅ | 实测每个工具的 inputSchema 完整（见 /x402/mcp tools/list，200 工具） |
| 图标 resource.iconUrl（**PNG，不支持 SVG**） | ⚠️ 代码就绪未部署 | channel-edge `docs/ai-listing` 分支已加 `/icon.png` 路由 + 静态文件，**未合并未部署**；且需要确认 bazaar discovery extension 输出里 iconUrl 是否引用了它 |
| 描述 ≤500 字符（防注入筛查） | ✅（推断） | 实测工具描述约 200–300 字符 |
| 30 天内要有结算，否则移出索引 | ✅（机制已在） | keep-alive payer 双月定时器就是为此建的 |

## 需要核实/修复的项（按优先级）

1. **主网 vs 测试网**：查 channel-edge 生产 x402 配置（secrets 在 ns515786 `/data/channel-edge*/secrets/`，不在本仓）。
   - 若已支持主网但默认返回 Sepolia：修 priority/ordering
   - 若只有 Sepolia：排期切主网（这是 Circle/Coinbase/x402scan 共同的硬门槛）
2. **iconUrl 接线**：查 `app/x402_payment.py` 的 `declare_discovery_extension` / `OutputConfig` 是否输出 iconUrl；没有则在部署 `/icon.png` 后补上
3. 部署 `docs/ai-listing` 分支（走正常流程：ns515786 测试 → 合 main → 部署）

## iconUrl 目标状态

`https://x402.opendata.best/icon.png`（512×512 PNG，1 天缓存）——代码已在分支上，部署即用。

## 风险提示

- Bazaar 描述防注入筛查：工具描述全英文、无指令性措辞 ✅
- 30 天无结算会被移出索引——keep-alive payer 已兜底，注意它真的在跑（ns515786 systemd timer）
- curated 是人工审核，时间不可控；收益是 agentic.market 精选流量

## Kane 需要亲自做的步骤

1. 拍板/确认主网切换（或确认现状已主网）
2. 批准合并部署 `docs/ai-listing`（icon 路由）
3. 无表单要填——curated 是自动+人工的，不需要提交动作
