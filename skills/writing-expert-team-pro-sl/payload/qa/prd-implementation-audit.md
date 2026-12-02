# PRD / 优化需求落地审计

对照优化前评审中的 P0–P2 清单。

| 需求 | 落地位置 | 状态 |
|---|---|---|
| 统一产品定位为写作全流程编辑部 | SKILL.md / README.md / AGENTS.md | 已覆盖 |
| 统一证据 L1–L3 | SKILL / AGENTS / evidence-policy / workflows§7 | 已覆盖 |
| 统一 13 角色 | SKILL / AGENTS / roles.md | 已覆盖 |
| 版本 name/slug 对齐 2.0.0 | package / skillhub / _meta / SKILL | 已覆盖 |
| 补齐法律医疗金融 HR | AGENTS §5.3 | 已覆盖 |
| SKILL 渐进加载路由 | SKILL §7 | 已覆盖 |
| description 含排除 | SKILL front matter | 已覆盖 |
| examples 完整成稿 | examples/* | 已覆盖 |
| 合并测试与 smoke 计数 | smoke-tests 10 + skillhub.json | 已覆盖 |
| 清除草案措辞 | references 标题与正文 | 已覆盖（以校验脚本扫描为准） |
| templates/ | templates/* | 已覆盖 |
| validate 脚本 | scripts/validate_skill.py | 已覆盖 |
| 正负触发 + before-after | examples/trigger-tests.md, before-after-diff-case.md | 已覆盖 |
| 话术库 | references/phrasebook.md | 已覆盖 |
| 职场短文次要路径 | SKILL §1/§5.1，ST-10 | 已覆盖（未拆独立包，报告中保留可选拆分） |
