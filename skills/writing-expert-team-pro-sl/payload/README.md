# 写作全流程助手（writing-expert-team）

`writing-expert-team` 是面向 SkillHub 的 **AI 编辑部**技能：把模糊想法、零散素材、已有文本、用户授权知识库/读书笔记或公开资料，推进为结构清晰、观点鲜明、风格统一、事实可靠、适合发布的高质量内容。

它不是单一润色工具，而是按阶段调度选题、结构、初稿、风格、审稿、事实核查、标题与多平台发布的写作全流程助手。

- 英文名：`writing-expert-team`
- 显示名：写作全流程助手
- 版本：`3.0.0`
- slug：`writing-expert-team-pro-sl`
- 作者：小浣熊肖恩

## 适合谁用

- 需要写公众号、专栏、观点文、管理者表达的内容创作者
- 有会议纪要/访谈/笔记，想整理成文章的人
- 希望参考个人文风改写、做标题与多平台适配的作者
- 需要发布前事实与风险降级的编辑/运营
- 做小册、电子书、白皮书等长文档的非虚构作者

轻量职场短文（邮件、周报、通知）也可走「快速成文」路径；若长期只需极简职场模板，可另装轻量 Skill，本包主能力仍是内容创作全流程。

## 适用场景

- 选题策划、大纲设计、初稿写作
- 素材变文章、文章润色、个人风格参考改写
- 标题优化、事实核查、多平台改写（公众号 / 朋友圈 / 小红书 / 知乎 / LinkedIn / 视频号 / 邮件）
- 深度原创与商业/管理观点文
- 长文档（小册 / 电子书 / 白皮书）章节级生产
- 反 AI 腔重写：识别与去除 12 类机器写作痕迹

## 不适用

- 伪造事实、来源或「用户读过某书」
- 未授权复制私人/付费/书籍原文
- 合同法律意见终稿、医疗诊断/处方、投资建议终稿
- 无样本时声称完全复刻某人风格
- 违法、欺诈、侵权、歧视等违规内容

## 核心能力

1. **分诊调度**：按任务复杂度选择「轻量 / 标准 / 重」三档 SOP
2. **结构化成文**：从想法/素材到可发布稿
3. **风格参考**：基于授权样本提炼规则并改写，不复制原句；风格画像可跨会话复用
4. **证据分级**：L1 用户证据 > L2 可核验公开证据 > L3 方法论；缺证降级
5. **多平台适配**：同一主观点，五平台形态（公众号 / 小红书 / 知乎 / LinkedIn / 邮件）
6. **质量门禁**：主题、观点、结构、事实、风险、格式、AI 腔 18+ 项自检
7. **长文档生产**：章节大纲、章节生成、审稿、装帧、导出
8. **可观测**：交付耗时、token 消耗、TRACE 五维分追踪

## 快速开始

### 模糊想法成文

```text
我想写一篇关于"管理者要减少无效会议"的朋友圈长文，语气克制，不要鸡汤。
```

### 素材变文章

```text
任务：把以下会议纪要整理成公众号文章
目标读者：一线管理者
语气：专业、可执行
限制：不虚构数据
素材：……
```

### 风格参考改写

```text
以下是我的风格样本（3 段）。请参考风格写一段"减少无效会议"，不要照抄原句。
```

### 事实核查

```text
请核查下文事实与声誉风险，给出降级后的可发布版与风险表。
```

### 反 AI 腔重写

```text
请用 references/anti-ai-cliche.md 扫描并改写下面文章，避免 12 类高危模式。
```

更多完整样例见 `examples/`，交付模板见 `templates/`。

## 输入建议

```text
任务：
目标读者：
发布平台：
语气/风格：
素材：
限制：
```

## 默认输出

- 写作模式、目标读者、核心观点
- 标题与正文
- 发布建议
- 风险提示与下一步可优化

按任务也可能输出：素材提炼表、风格画像（style-profile-sample.json）、事实核查表、多平台版本、长文档章节稿。

## 证据与隐私

- 优先使用用户授权材料（L1），再核验公开来源（L2），最后用方法论辅助结构（L3）
- 搜索命中 ≠ 已验证 ≠ 用户认可
- 私人原文只可概括脱敏，不可大段复制
- 不包含密钥；示例均为虚构/通用场景

详见 `references/evidence-policy.md`。

## 目录说明

```text
writing-expert-team/
├── SKILL.md                 # 入口与总控
├── AGENTS.md                # Agent 执行原则（与 SKILL 角色一致）
├── README.md
├── package.json / skillhub.json / _meta.json
├── CHANGELOG.md             # 版本演进记录
├── references/
│   ├── workflows/           # 三档 SOP（light / standard / heavy）
│   ├── workflows.md         # 工作流索引与调度矩阵
│   ├── roles.md             # 13 角色职责与链路
│   ├── role-routing-matrix.md # 13×8 调度矩阵
│   ├── role-prompts/        # 13 角色的提示词模板
│   ├── style-profile.schema.json # 风格画像 JSON Schema
│   ├── anti-ai-cliche.md    # 12 类 AI 腔清单
│   ├── evidence-policy.md   # L1–L3 与外部入口
│   ├── quality-gates.md     # 18+ 项发布前检查
│   ├── phrasebook.md        # 灰区话术
│   ├── observability.md     # 运行指标
│   ├── trace-history.md     # TRACE 五维分追踪
│   ├── skill-scorecard.md
│   └── skillhub-listing-review-pack.md
├── templates/               # 交付模板
│   ├── platform/            # 5 平台模板
│   ├── long-document/       # 长文档装帧
│   └── i18n/                # 多语种骨架
├── examples/                # 完整样例
│   ├── style-profile-sample.json
│   └── (多场景样例 ×10)
├── tests/
│   ├── cases/               # ST-01..ST-10 JSON 用例
│   ├── smoke-tests.md
│   └── evaluation.md
├── scripts/
│   ├── validate-skill.py
│   ├── run-smoke.py
│   ├── quality-lint.py
│   └── trace-report.py
└── docs/
    ├── usage-guide.md
    ├── architecture.md
    ├── runbook-failure-modes.md
    └── publishing-export-guide.md
```

## FAQ

**Q：只会润色吗？**
A：润色、从零起草、素材成文、风格改写、核查、多平台、长文档、反 AI 腔都支持。

**Q：能保证事实正确吗？**
A：不能替代人工核验。无来源时会标注待核查或降级，不会伪造出处。

**Q：如何更像我？**
A：先跑 §12 风格档案建模抽取风格画像存档；后续改写自动调用该画像；样例见 `examples/style-profile-sample.json`。

**Q：知识库读不到怎么办？**
A：技能会说明卡点，给出框架或资料清单，不假装已读取；详见 `references/evidence-policy.md` 末尾的降级模板。

**Q：怎么避免「AI 腔」？**
A：写完后跑 `scripts/quality-lint.py` 扫描 12 类高危模式；模式清单见 `references/anti-ai-cliche.md`。

## 发布注意

1. 无隐私、密钥、真实客户细节进入示例
2. 高风险领域标明需专业审核
3. 不承诺「保证事实正确」或「替代法务/医疗/投资顾问」
4. 发布前运行：`python3 scripts/validate-skill.py .`
5. 冒烟回归：`python3 scripts/run-smoke.py`
6. 单篇质量扫描：`python3 scripts/quality-lint.py <article.md>`

## 版本

见 `CHANGELOG.md`。当前发布版：**3.0.0**（P0+P1+P2 全量升级：作者署名统一为小浣熊肖恩、反 AI 腔 + 风格画像 + SOP 三档 + 冒烟自动化、角色调度矩阵 + 5 平台模板 + 3 新工作流 + 失败 Runbook、13 角色提示词模板 + 长文档 + 多语种骨架 + 可观测指标）。
