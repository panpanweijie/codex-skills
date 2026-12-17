---
name: lean-product-decision
description: 'Make lean product decisions under uncertainty using user benefit, single-point breakthrough, reversibility, validation, review timing, and stop conditions. Use when choosing between product options, cutting scope, prioritizing a feature, avoiding overbuild, or deciding whether to proceed, pause, or test. Natural Chinese triggers include: “用极简决策法”, “这个要不要做”, “怎么做最小验证”, “帮我砍范围”, “这个决策怎么可回滚”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# Lean Product Decision
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. State the decision and options.
2. Identify the user benefit for each option.
3. Find the smallest point of breakthrough.
4. Check reversibility: what can be undone, degraded, or stopped?
5. Define the smallest validation and review time.
6. Decide: do, test, defer, or kill.
7. Record what would change the decision.

## Output Shape

```markdown
# Lean Product Decision: <topic>

## Decision
## Options
## User Benefit
## Single-Point Breakthrough
## Reversibility
## Smallest Validation
## Review Time
## Decision And Rationale
## Stop Conditions
```

## Quality Checks

- Prefer reversible tests over large irreversible commitments.
- Include what not to build.
- Include review date or trigger.

## Knowledge-Base References

Use `02_知识/方法论卡片/极简产品决策法.md` for the source framework.
