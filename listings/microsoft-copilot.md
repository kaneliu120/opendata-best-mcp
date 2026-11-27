# Listing: Microsoft 365 Agent Store / Copilot（预备稿，阻塞多）

> 状态：**预备稿；门槛最高、个人/非美主体存疑，建议 P2 观望**
> 核实日期：2026-11-28
> 来源：调研报告 2026-11-27（https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/mcp-certification）

## 阻塞项（比其他平台都重）

| 条件 | 状态 | 说明 |
|---|---|---|
| Partner Center + 企业验证 | ❌ | 需要企业实体验证；个人/非美主体门槛高、未明确 |
| M365 Copilot program 成员 | ❌ | 需要加入计划 |
| OAuth 必需且 **Azure Key Vault 版本**、**不支持 PKCE** | ❌ 双重阻塞 | 我们 OAuth 2.1 还在开发；微软还要求 token 存 Azure Key Vault 且不支持 PKCE——与主流 OAuth 2.1 实践相反，需要单独适配 |
| manifest JSON | 未做 | 有模板可循，但前置条件不满足前不做 |

## 建议

**P2 观望**：等 OAuth 上线、且确认 Kane 主体能过 Partner Center 企业验证后再评估。微软无明文禁止加密，但审核较严。ROI 在当前阶段最低。

## Kane 需要亲自做的步骤（未来）

1. 评估 Partner Center 注册可行性（企业验证）
2. 确认是否接受其 OAuth 非 PKCE 要求的适配成本
3. 加入 M365 Copilot program
