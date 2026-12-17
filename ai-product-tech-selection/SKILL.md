---
name: ai-product-tech-selection
description: 'Create or review AI technology selection decisions for models, RAG, Agents, vision, voice, video, multimodal, edge AI, or deployment architecture. Use when choosing between AI vendors/models/tools, defining evaluation sets, comparing cost/latency/quality/safety, writing a technical selection report, or creating fallback and rollback plans. Natural Chinese triggers include: “帮我做模型选型”, “这个 AI 技术方案怎么选”, “RAG/Agent/视觉/语音方案选型”, “比较这些模型/工具”, “写技术选型报告”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# AI Product Tech Selection
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. Define the business goal, user task, input distribution, expected output, error cost, current baseline, and non-AI alternative.
2. List hard constraints. Eliminate candidates that fail compliance, data boundary, deployment, language, latency, cost, license, or team constraints.
3. Build a candidate ledger with version/date, deployment mode, known limits, and evidence source.
4. Design an evaluation set with core tasks, boundary samples, high-risk adversarial cases, long-tail failures, and regression cases.
5. Define metrics and kill lines: task success, quality, hallucination, format adherence, latency, cost, security, stability.
6. Separate observed facts, inference, and unverified assumptions.
7. Recommend a primary path, backup path, degradation mode, rollback triggers, and review date.

## Output Shape

```markdown
# AI Tech Selection: <scenario>

## Decision Summary
## Scenario And Task
## Hard Constraints
## Candidate Ledger
## Evaluation Set
## Metrics And Kill Lines
## Experiment Results
## Architecture And Data Flow
## Cost Budget
## Risks And Debt
## Launch, Degrade, Rollback
## Review And Replacement Conditions
```

## Quality Checks

- Every recommendation traces back to a constraint, evaluation, or measured result.
- Include real tasks, risky samples, and regression samples in evals.
- Include main, backup, fallback, and rollback plans.
- Mark model versions, prices, and source dates; browse official/primary sources if they may have changed.

## Knowledge-Base References

Use `02_知识/工具卡片/AI产品技术选型标准输出物模板.md` and `02_知识/方法论卡片/AI产品技术选型漏斗.md` for detailed templates.
