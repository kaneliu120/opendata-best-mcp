# SUBMISSION-CHECKLIST — opendata-best MCP 平台上架总表

> 准备日期：2026-11-28；**2026-11-28 更新：Kane 已批准提交**。官方 MCP Registry 条目 `best.opendata.ai/web-intelligence` 已发布（active+isLatest），公开壳仓已建，shop 隐私/条款 AI 段落已上线，OAuth 2.1 已上线。
> **2026-11-28 二更（网页表单平台执行结果）**：API.market ✅ 平台级 MCP gateway 已自动生效无需动作；RapidAPI ✅ MCP 转换为平台级自动（`mcp.rapidapi.com` + `x-api-host` 头，无后台开关），allegro/ebay/amazon 三处抽查 tools/list 均返回工具；Circle ✅ intake form 已提交（2026-11-28 11:03 PST，表单回执"您的回复已记录"）；Claude ⏸ 卡在服务端 `/mcp` initialize 无令牌返 200 导致 Claude 误判 no_auth（另一个子任务在修，修完重走"连接并授权"）；Google ⏸ 卡在首问"是否有 Google Play 开发者账号"材料未覆盖，等 Kane 拍板。
> 详细单平台材料在 `listings/<platform>.md`。

## 总表

| 平台 | 状态 | 阻塞项 | 建议顺序 |
|---|---|---|---|
| API.market MCP 确认 | ✅ **已生效**（2026-11-28 核实） | 平台自动生成 `https://api.market/api/mcp/gateway`，seller 无逐产品开关；公开产品页含 "MCP Integration" 区块 | 完成 |
| RapidAPI MCP 确认 | ✅ **已生效**（2026-11-28 核实） | 平台级自动：`https://mcp.rapidapi.com` + `x-api-host: <api-slug>.p.rapidapi.com` + `x-api-key`，后台/Studio 全部 6 个设置 tab 无 MCP 开关；allegro/ebay/amazon 三处 curl tools/list 实测返回 6 工具 | 完成 |
| Coinbase Bazaar curated | 🟢 维护项已清 | ① 主网 ✅ eip155:8453 ② `x402.opendata.best/icon.png` ✅ 200（2026-11-28 实测） | **3**（本周可收尾） |
| Circle Agent Marketplace | ✅ **已提交**（2026-11-28 11:03 PST） | intake form 提交成功（Google Forms 回执"您的回复已记录"）；人工审核中；字段：端点 https://x402.opendata.best、文档 https://x402.opendata.best/openapi.json、联系 kane@opendata.best、类别 Web Search & Research、端点数 172、按行 USDC on Base 计费、Marketing Authorization=Yes；提交前实测未付费 POST 返 HTTP 402 + x402 v2 payload | 完成，待审核 |
| 官方 MCP Registry | ✅ **已发布** | `best.opendata.ai/web-intelligence` active+isLatest（2026-11-28，命名空间 best.opendata.ai HTTP 验证） | 完成 |
| AWS Marketplace Agentic Commerce | 🟠 需工程改造 | ① AWS seller 注册（税务+银行）② quote 签名 + payment token 验证（seller SDK 可加速） | **6**（工程排期后） |
| Claude Connectors Directory | 🟠 **卡在资源服务器缺 `/register` 端点**（2026-11-28 三轮） | CORS+DCR 放宽修复后（shop 7f9d1b8 / channel-edge 7f397a9），服务端日志证实完整链路：Claude 成功 POST /mcp 401 ✅ → GET protected-resource 200 ✅ → GET shop AS metadata 200 ✅×4（已拿到 `registration_endpoint`），但**把 DCR POST 发到了 `https://ai.opendata.best/register`（资源服务器 host）而非 registration_endpoint 指定的 shop URL**——ai 主机无此端点返 404。即 Claude 的 sdk 遵循 MCP spec「资源服务器可代理 DCR」模式，期望资源服务器暴露 `/register` 转发到 AS。修法：channel-edge 在 ai.opendata.best 加 `POST /register` 代理到 shop `/oauth/register`（或在 protected-resource metadata 里加 `registration_endpoint` 字段试试——但 sdk 可能仍按 host 拼接）。错误 refs：`ofid_2fbb4ff8f7b5ddec`/`ofid_5a7ebe4ed7bcf013` | 等 channel-edge 加 /register 代理端点 |
| ChatGPT Apps Directory | 🟠 等 Kane 拍板 | OAuth/隐私 ✅；**政策风险最高**未变 + 演示视频 + 组织验证；本轮不提交 | 单独决策 |
| Google Connected Apps | 🟠 **卡在材料缺失**（2026-11-28） | 打开 connected.google.com/console/help/?apply 首问即"您是否已有 Google Play 开发者账号？"——材料未覆盖；注册费 $25/年。等 Kane 拍板是否已有/愿注册 | 等 Kane 拍板 |
| Microsoft Copilot | ⚪ 建议观望 | 企业验证 + 非 PKCE OAuth 适配，ROI 最低 | P2 暂缓 |

## 跨平台共同阻塞项（解决一个解锁一片）

### 1. ~~OAuth 2.1 上线~~ ✅ 已完成（2026-11-28）
- shop 是 OAuth 2.1 授权服务器（DCR、PKCE S256、scope ai:extract/ai:read）
- `https://ai.opendata.best/.well-known/oauth-protected-resource` 200

### 2. ~~x402 主网确认~~ ✅ 已核实（2026-11-28）
- 生产 `EDGE_X402_NETWORK=eip155:8453`（Base 主网）；mem0 记录 98/99 站主网实付结算闭环、实收 0.313 USDC

### 3. `/icon.png` 部署
- ✅ `https://ai.opendata.best/icon.png` 已上线（2026-11-28，channel-edge main 7ef7270）
- ✅ `https://x402.opendata.best/icon.png` 也已 200（2026-11-28 实测，icon 路由早已在 3973254 镜像里）

### 4. ~~隐私/条款 AI 渠道段落发布~~ ✅ 已发布（2026-11-28）
- shop main 6a6f397e：`apps/web/app/i18n/static-docs.json` privacy/terms 各加 4 个 AI 段落（英文全文，17 语言镜像结构占位句待翻译流程）
- 已核实与实现一致：按行计费、零行/失败不收费、赠送 1 美元不可退不可转、退款上限为未消费充值额度、24 小时行保留、key 哈希存储、OAuth 令牌
- 公网验证：https://shop.opendata.best/pages/privacy 与 /pages/terms 可见全部新段落

### 5. ~~公开壳仓~~ ✅ 已公开（2026-11-28）
- github.com/kaneliu120/opendata-best-mcp，description+homepage+topics 已设置
- 公开前红线 grep 自查已过

## 测试账号（审核员用，✅ 已创建 2026-11-28）

四个 review 用户已在 shop 生产建好（claude / chatgpt / google / shared 共用）：

| 项 | 现状 |
|---|---|
| 账号 | `review-<platform>@opendata.best` 密码登录（OAuth 授权流同样可用），邮箱均标记已验证 |
| key 形态 | 每账号一个 `odk_...` key（名称 `review-<platform>-r3`），前缀：`odk_8NTT37WM`(claude) / `odk_myTeyScY`(chatgpt) / `odk_efGtBMrq`(google) / `odk_zo3ZKKEU`(shared) |
| 余额 | 每账号 $5.00（约 1000 行额度），已端到端验证 `get_account_usage` 返回 balanceMicrousd 5000000 |
| 权限 | 与普通用户相同，无特权 |
| 明文存放 | Mac `~/.factory/secrets/ai-review-keys.env`（0600，不进任何仓库）；r1/r2 钥匙已撤销 |
| 生命周期 | 审核结束后禁用；ChatGPT 等要求长期有效的平台保留但每季度复审 |
| 文档 | 随申请表单附：示例 prompt 3 条 + 预期结果 + 计费说明（每行 $0.005，空结果不收费） |
| 安全 | key 只通过平台审核表单的安全字段提交，不写进任何公开材料/仓库 |

## 建议执行顺序（供 Kane 拍板）

**本周（零/低成本）**：
1. API.market + RapidAPI 后台确认 MCP（30 分钟）
2. 核实 x402 主网状态 ← 最重要技术核实
3. 部署 icon 路由（合 docs/ai-listing）

**下周**：
4. Circle intake form（若主网已通）
5. 公开壳仓 + GitHub Registry 评论
6. shop 发布隐私/条款 AI 段落

**OAuth 上线后**：
7. Claude Directory、Google Connected Apps
8. （若拍板）ChatGPT —— 需先录演示视频

**工程排期后**：
9. AWS Agentic Commerce（quote 签名改造）

## 红线自查（每份材料提交前过一遍）

- [ ] 无 bet365/facebook/linkedin/tiktok-ads/tiktok-shop/youtube-research-scraper/youtube-shorts-scraper/google-ads-transparency-vn
- [ ] Claude/ChatGPT/Google/微软材料无 x402/USDC/crypto 字眼
- [ ] 无 mcp.opendata.best（Kane 私人 Portal），一律 ai.opendata.best
- [ ] 无内部主机名（ns515786、100.96.x.x）、无密钥、无控制面细节
