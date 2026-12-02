# writing-expert-team 技能评分表（100 分制）

用于发布前自检与复评。映射 SkillHub / TRACE 与结构门禁。

| 维度 | 分值 | 本包证据 |
|---|---:|---|
| 触发与适用边界 | 15 | SKILL description 含场景与排除；§2；examples/trigger-tests.md |
| 结构完整性 | 15 | YAML、README、AGENTS、package/skillhub/_meta、references/examples/templates/tests/scripts |
| 渐进式加载 | 15 | SKILL §7 资源加载路由 |
| 可执行性 | 20 | workflows、roles、templates、examples 完整成稿 |
| 可审计性 | 10 | evidence-policy、quality-gates、validate-skill.py、本评分表 |
| 异常处理 | 10 | SKILL §9、AGENTS §6、phrasebook |
| 交付契约 | 15 | SKILL §6/§10、templates、打包与验证规则 |
| **合计** | **100** | |

## 等级

- 90–100：建议上架  
- 80–89：可试运行  
- 70–79：暂缓，结构化整改  
- 70 分以下：不建议上架  

## 发布前命令

```bash
python3 scripts/validate-skill.py .
```
