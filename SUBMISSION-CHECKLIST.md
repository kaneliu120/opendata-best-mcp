# SUBMISSION-CHECKLIST — opendata-best MCP 平台上架总表

> 准备日期：2026-11-28。**所有平台一律未提交**——每项都需 Kane 过目拍板后亲自执行或批准执行。
> 详细单平台材料在 `listings/<platform>.md`。

## 总表

| 平台 | 状态 | 阻塞项 | 建议顺序 |
|---|---|---|---|
| API.market MCP 确认 | 🟢 可执行（后台确认，非提交） | 无 | **1**（15 分钟） |
| RapidAPI MCP 确认 | 🟢 可执行（后台确认，非提交） | 无 | **2**（15 分钟） |
| Coinbase Bazaar curated | 🟡 维护：补图标+确认主网 | ① `/icon.png` 未部署（分支 docs/ai-listing 已就绪）② **x402 主网/测试网待确认** | **3**（本周） |
| Circle Agent Marketplace | 🟢 材料齐，可提交 | 同上：主网确认 + 402 形态实测 | **4**（本周，intake form 1 小时） |
| GitHub MCP Registry | 🟡 材料齐，待决策+壳仓公开 | ① 单/双条目决策 ② 本仓建公开仓 ③ 若发 ai 条目需 mcp-publisher 发布 | **5**（下周） |
| AWS Marketplace Agentic Commerce | 🟠 需工程改造 | ① AWS seller 注册（税务+银行）② quote 签名 + payment token 验证（seller SDK 可加速） | **6**（工程排期后） |
| Claude Connectors Directory | 🔴 等 OAuth 2.1 | OAuth + 隐私/条款 AI 段落发布 + 付费 Claude 账号 | OAuth 后第一批 |
| ChatGPT Apps Directory | 🔴 等 Kane 拍板 + OAuth | **政策风险最高**（非官方连接器/未授权抓取条款几乎正面命中）+ 演示视频 + 组织验证 | 单独决策 |
| Google Connected Apps | 🔴 等 OAuth 2.1 | OAuth（硬要求）+ Search Console 域名验证 | OAuth 后第一批 |
| Microsoft Copilot | ⚪ 建议观望 | 企业验证 + 非 PKCE OAuth 适配，ROI 最低 | P2 暂缓 |

## 跨平台共同阻塞项（解决一个解锁一片）

### 1. OAuth 2.1 上线（最高优先，阻塞 Claude/Google/ChatGPT）
- 现状：授权服务器开发中；`/mcp` 对非 odk Bearer 已返回 OAuth challenge，但 `/.well-known/oauth-protected-resource` 未实现
- 解锁后第一批提交：Claude Directory、Google Connected Apps

### 2. x402 主网确认（阻塞 Circle/Coinbase/x402 生态的含金量）
- 实测 `/x402/mcp` accepts 网络为 `eip155:84532`（Base **Sepolia 测试网**）
- Circle/Coinbase curated 都要求主网实付；测试网会大幅降低审核通过率
- 需查生产配置（ns515786 `/data/channel-edge*/secrets/`，本仓无），必要时排期切主网

### 3. `/icon.png` 部署（阻塞 Coinbase curated + 各平台表单图标 URL）
- channel-edge `docs/ai-listing` 分支已加路由+静态文件，SHA `1fe47f3`，已 push origin，**未合 main、未部署**
- 走标准流程：ns515786 测试 → 合 main → 部署 ai+x402 两个 provider

### 4. 隐私/条款 AI 渠道段落发布（阻塞 Claude/ChatGPT/Google/AWS）
- 草稿：`docs/privacy.md`、`docs/terms.md`（[NEW — needs publishing] 标记的段落）
- 发布位置：opendata-shop `apps/web/app/i18n/static-docs.json` 的 privacy/terms 文档 + 18 语言至少英文
- 必须覆盖：钱包按行计费、试用额度不可退、API key 管理、24 小时行保留

### 5. 公开壳仓（阻塞 GitHub Registry + 后续 awesome 列表/Docker Catalog）
- 本仓（opendata-best-mcp）目前本地仓无 remote
- Kane 拍板后建公开仓 github.com/kaneliu120/opendata-best-mcp（或 org），push
- 公开前检查：仓内无私钥/无内部主机名/无红线站描述 ✅（本仓材料已遵守）

## 测试账号方案（审核员用，**未创建任何 key**）

统一方案，各平台共用或按平台分立：

| 项 | 方案 |
|---|---|
| key 形态 | 审核专用 `odk_review_<platform>`（shop 后台手动创建， Kane 操作） |
| 余额 | 每个 key 预充 $5（约 1000 行额度），足够审核 |
| 权限 | 与普通用户相同，无特权（审核要看真实体验） |
| 生命周期 | 审核结束后禁用；长期有效的平台（ChatGPT 硬要求长期）保留但每季度复审 |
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
