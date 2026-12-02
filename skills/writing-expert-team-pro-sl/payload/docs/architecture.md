# 架构说明（3.0）

> 写作全流程助手 3.0 的架构组件与数据流。与 `SKILL.md` 双入口：本文服务开发者，SKILL.md 服务读者。

## 1. 分层

```text
┌─────────────────────────────────────────┐
│ 入口层  SKILL.md / AGENTS.md / README    │
├─────────────────────────────────────────┤
│ 调度层  分诊器 → 三档 SOP → 角色矩阵     │
├─────────────────────────────────────────┤
│ 能力层  13 角色提示词 + 8 工作流 + 长文档  │
├─────────────────────────────────────────┤
│ 质量层  反 AI 腔 + 质量门禁 + 冒烟回归     │
├─────────────────────────────────────────┤
│ 生态层  平台模板 + i18n + 导出 + 可观测    │
└─────────────────────────────────────────┘
```

## 2. 数据流

用户输入 → 分诊（轻/标/重）→ 选 SOP → 按角色矩阵调度 → 生成初稿 → 反 AI 腔闸门 → 质量门禁 → 可发布稿 + 续写胶囊

## 3. 核心组件

| 组件 | 文件 | 职责 |
|---|---|---|
| 入口 | SKILL.md | 定位、分诊、路由、输出契约 |
| 执行原则 | AGENTS.md | 安全、证据、恢复、终检 |
| 三档 SOP | references/workflows/{light,standard,heavy}.md | 按复杂度拆分的步骤 |
| 工作流索引 | references/workflows.md | 调度矩阵 + 组合建议 |
| 角色矩阵 | references/role-routing-matrix.md | 13×8 调度矩阵 |
| 角色提示词 | references/role-prompts/ | 13 角色可复用提示词 |
| 证据 | references/evidence-policy.md | L1–L3 + 知识库协议 |
| 反 AI 腔 | references/anti-ai-cliche.md | 12 类高危模式 |
| 风格画像 | references/style-profile.schema.json | 跨会话风格复用 |
| 质量门禁 | references/quality-gates.md | 18+ 项 |
| 可观测 | references/observability.md | 运行指标 |
| TRACE | references/trace-history.md | 五维分追踪 |
| 校验 | scripts/validate-skill.py | 包健康检查 |
| 回归 | scripts/run-smoke.py | 冒烟回归 |
| 质量扫描 | scripts/quality-lint.py | 单篇反 AI 腔扫描 |
| 打分 | scripts/trace-report.py | TRACE 自动打分 |

## 4. 扩展点

- 新增工作流：在 `references/workflows/{档位}.md` 加步骤，在 `workflows.md` 速查表登记。
- 新增角色：在 `references/roles.md` + `role-prompts/` + `role-routing-matrix.md` 三处同步。
- 新增平台：在 `templates/platform/` 加模板。
- 新增语种：在 `templates/i18n/` 加骨架。
