# codex-skills

个人 Codex / Agent Skill 备份合集。每个子目录是一个独立 skill，内含 `SKILL.md`（元信息 + 工作流）及配套脚本、参考文档。

- 整理时间：2026-12-17
- 运行时：Codex CLI / Codex Desktop，兼容其他读取 Agent Skills 协议的 runtime
- 目录结构：`<skill-name>/SKILL.md` + `references/`、`scripts/`、`agents/` 等配套资源

## 目录索引

### A. 产品 / 创业方法论

| Skill | 用途 |
|-------|------|
| ai-native-moat-checker | 评估 AI 产品/想法是否具备可持续的原生护城河 |
| ai-product-tech-selection | 模型 / RAG / Agent / 视觉语音等 AI 技术选型与评审 |
| competitive-analysis | 证据驱动的竞品分析，区分事实与推断，附反幻觉检查 |
| five-layer-product-designer | 用战略→范围→结构→骨架→表现五层模型拆解产品设计 |
| lean-product-decision | 不确定性下的精益产品决策 |
| product-definition-reviewer | 产品定义评审：区分研究问题与业务问题 |
| product-house-builder | Product House 模型梳理定位、用户心智、收益、信任证据 |
| product-manager-skill | 产品发现、定义、策略、PRD 起草的管理流程 |
| product-taste-reviewer | 产品品味与方案质量评审 |
| startup-topic-scorer | AI 创业选题 / 产品机会打分 |
| jtbd-emotion-value-extractor | 用 JTBD / ABR / FABE 提取材料中的产品价值与情感价值 |

### B. 内容创作与自媒体

| Skill | 用途 |
|-------|------|
| baokuan-article-analysis | 按赛道/关键词抓取并分析公众号爆款文章，输出日报 |
| baokuan-title-generator | 科技/AI/互联网向 10 万+ 爆款标题生成、评分与 A/B 建议 |
| gzh-explosive-content-detector | 公众号爆款文章数据洞察（低粉高阅读、增长中、原创靠前） |

### C. 知识库与图片管理

| Skill | 用途 |
|-------|------|
| knowledge-index-updater | 知识库文件、拼图、图片摘要变更后更新 Markdown 索引 |
| kb-quality-regression-checker | 知识库更新后审计断链、缺索引条目等质量回归 |
| image-knowledge-base | 本地图片型知识库维护，避免上下文过载 |
| image-batch-recognizer | 分批逐图识别文件夹，本地断点续跑、逐图笔记 |
| image-contact-sheet-qa | 生成并校验图片文件夹拼图，排查空白/缺页/HEIC 问题 |

### D. 通用工具

| Skill | 用途 | 来源 / 许可证 |
|-------|------|---------------|
| codex-desktop-diagnostics | Codex Desktop / CLI 本机故障诊断 | 本地整理 |
| drive-sync-auditor | 本地知识库与云盘副本比对，补齐缺失文件 | 本地整理 |
| email-draft-polish | 邮件起草、改写、按语气/篇幅压缩 | 本地整理 |
| meeting-notes-and-actions | 会议记录转摘要、决策、风险与负责人行动项 | 本地整理 |
| ppt-skill | 由结构化 JSON 大纲生成可编辑 `.pptx` | 本地整理 |
| spreadsheet-formula-helper | 表格公式 / 数据透视 / 数组公式编写调试 | 本地整理 |
| subagent-driven-development | 把实施计划拆成独立任务，分派给全新子代理执行 | 本地整理 |
| support-ticket-triage | 客服工单 / 邮件 / 对话分流、优先级与下一步 | 本地整理 |
| skill-to-codex-converter | 其他格式的 skill / 方法卡 / 清单转为 Codex 格式 | 本地整理 |
| brand-design-skill | 品牌识别设计的对话式流程（访谈→选图→VI 手册） | 上游 [ziguishian/brand-design-skill](https://github.com/ziguishian/brand-design-skill)；未含历史案例 `examples/` |

## 许可证与归属说明

- `brand-design-skill` 来自上游第三方仓库，权利归原作者所有，本仓库仅作个人备份与学习使用；其余为个人整理版本。
- 涉及外部服务的 skill，所需 Key 均通过环境变量或系统钥匙串读取，**仓库内不包含任何真实密钥**。

## 使用说明

1. 将需要的 skill 目录复制到本地 skills 目录（如 `~/.codex/skills/`）。
2. 按各 `SKILL.md` 顶部 frontmatter 的 `requires` 说明准备运行时依赖（Node / Python / 对应 CLI）。
3. 外部服务的 API Key 按对应文档配置到环境变量或钥匙串。
