---
name: product-manager-skill
description: 'Product management workflow for product discovery, product definition, strategy, PRD drafting, prioritization, user research synthesis, market research, GTM framing, and AI product judgment. Use when the user asks to evaluate a product idea, write or review a PRD, define an MVP, prioritize features, judge product taste, turn research into a product definition, or assess an AI product/Agent opportunity. Natural Chinese triggers include: “帮我看这个产品想法”, “写个 PRD”, “做产品定义”, “判断这个需求”, “这个功能该不该做”, “帮我做 MVP/路线图/产品策略”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# Product Manager Skill
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. Classify the request: discovery, definition, strategy, PRD, prioritization, user research, market research, GTM, or AI product review.
2. Separate user expression, surface request, root problem, business goal, and constraints.
3. Write the product definition before generating solutions.
4. State assumptions, evidence, key tradeoffs, validation plan, falsification conditions, and rollback path.
5. For AI products, also check model capability, data, evals, memory, tool permissions, hallucination boundary, cost, latency, privacy, and handoff.

## Default Questions

- Who is the target user, and who is explicitly out of scope?
- In what scene does the user hit what observable obstacle?
- Why is this worth doing now?
- What substitute workflow exists today?
- What is the core hypothesis?
- What evidence would validate it?
- What result would prove it wrong?
- What is the smallest useful deliverable?
- What must be sacrificed to make the product coherent?

## Output Shape

```markdown
# Product Skill Output: <topic>

## Decision
## User And Scene
## Root Problem
## Business Reason
## Core Hypothesis
## Product Boundary
## Validation Plan
## Falsification Conditions
## Rollback Path
## Next Actions
```

## Quality Checks

- Do not treat a user request as a product definition.
- Do not treat AI capability as user value.
- Include at least one tradeoff, one falsification condition, and one rollback or stop path.
- If evidence is weak, say what evidence is missing.

## Knowledge-Base References

When the task is substantial, read the local workflow: `AI 产品与智能体创业知识库/06_工具/可调用流程/产品经理Skill工作流.md`.
