---
name: product-definition-reviewer
description: 'Review or create product definitions by separating research questions, business questions, and product hypotheses. Use when research, user feedback, market reports, competitor notes, or stakeholder requests need to become a PRD, MVP, experiment, product strategy, or clear product definition with validation, falsification, and rollback. Natural Chinese triggers include: “这个产品定义清楚吗”, “研究怎么转成产品定义”, “这个需求是不是伪需求”, “评审产品定义”, “把用户研究变成产品假设”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# Product Definition Reviewer
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. Split the material into research question, business question, and product hypothesis.
2. Identify mismatch: user expression as requirement, research consensus as strategy, correlation as causation, competitor features as evidence, AI capability as value, or more research as avoidance of tradeoff.
3. Write the minimum product definition: target user, scene/task, current obstacle, business reason, core hypothesis, key tradeoff, validation, falsification, rollback.
4. For AI products, add model fit, failure cost, eval set, user authorization, cost, latency, privacy, and fallback checks.
5. Return one of four conclusions: ready to validate, needs research, needs business judgment, pause definition.

## Output Shape

```markdown
# Product Definition Review: <topic>

## Review Conclusion
## Research Question
## Business Question
## Product Hypothesis
## Key Tradeoffs
## Validation Plan
## Falsification Conditions
## Rollback Path
## Missing Evidence
```

## Quality Checks

- Do not allow a PRD if target user, scene, obstacle, hypothesis, and proof are unclear.
- Include at least one explicit tradeoff.
- Include what result would prove the definition wrong.

## Knowledge-Base References

Use `06_工具/可调用流程/产品定义评审流程.md` and `02_知识/工具卡片/产品定义研究错配检查表.md` for detailed checks.
