# Changelog

## 3.0.0

**P0 基础与核心功能**
- 作者署名统一改为「小浣熊肖恩」，全包 metadata 对齐（package / skillhub / _meta / SKILL.md）
- 全包品牌中立：经扫描确认无外部品牌字符串引用
- 新增反 AI 腔文档 `references/anti-ai-cliche.md`（12 类高危模式）与 `quality-gates.md` 18+ 项扩展
- 新增 `references/style-profile.schema.json` 与 `examples/style-profile-sample.json`，支持跨会话风格画像
- 工作流骨架分档：`workflows/light.md`、`standard.md`、`heavy.md`；`workflows.md` 改为索引
- 冒烟测试自动化：`tests/cases/{st-01..st-10}.json` + `scripts/run-smoke.py` + `scripts/quality-lint.py`

**P1 扩展能力**
- 新增 `references/role-routing-matrix.md`（13×8 角色调度矩阵）
- 新增 `templates/platform/{wechat-official,xiaohongshu,zhihu,linkedin,email}.md` 五平台模板
- 新增工作流 §11 反 AI 腔重写、§12 风格档案建模、§13 平台发布对接
- 新增 `docs/runbook-failure-modes.md` 失败恢复 Runbook

**P2 高级优化与生态集成**
- 新增 `references/role-prompts/` 13 个角色提示词模板
- 新增长文档工作流 §16 + `templates/long-document/{book-cover-brief,chapter-export}.md`
- 新增 `references/trace-history.md` 与 `observability.md`
- 扩展 `references/evidence-policy.md` 增加知识库协议与降级模板
- 新增 `templates/i18n/` 多语种骨架（en / zh-CN）
- examples 多场景扩充（文学 / 科普 / 品牌故事 / 书评 / 海外平台）
- 新增 `docs/publishing-export-guide.md` 装帧与导出指引

## 2.0.0

- P0：统一「AI 编辑部 / 写作全流程」定位；README、AGENTS、评测与 SKILL 对齐。
- P0：统一证据体系为 L1–L3；统一 13 专家角色；补齐法律/医疗/金融/HR 风险条款。
- P0：对齐 name / slug / version（2.0.0）；SKILL 增加渐进式资源加载路由。
- P1：重写 description（含排除场景）；examples 升级为完整成稿样例；合并冒烟与评测清单。
- P1：清除「草案」措辞；工作流事实分级与 L1–L3 对齐说明。
- P2：新增 templates/、scripts/validate_skill.py；正/负触发用例与 before-after 案例；职场短文明确为次要轻量路径。

## 1.1.0

- Optimized for SkillHub publication.
- Removed personal-project-specific wording from public package.
- Strengthened evidence hierarchy, privacy boundaries, failure recovery and output contracts.

## 1.0.1 / 1.0.0

- Initial installable writing expert team skill package and early meta revisions.
