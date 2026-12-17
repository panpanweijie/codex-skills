---
name: startup-topic-scorer
description: 'Score AI startup topics, product opportunities, article topics, long-term research questions, or product ideas for relevance, novelty, user pain, market timing, defensibility, evidence, output potential, and next validation. Use when deciding whether a topic should enter the topic pool, become a startup idea, become content, or be dropped. Natural Chinese triggers include: “这个选题值不值得追”, “这个创业方向怎么样”, “打分这个机会”, “放进选题池吗”, “这个产品机会要不要验证”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# Startup Topic Scorer
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. State the opportunity in one sentence.
2. Score relevance to AI products, Agents, entrepreneurship, hardware, creative production, or product work.
3. Score user pain, urgency, market timing, differentiation, evidence strength, defensibility, and output potential.
4. Identify strongest evidence, biggest unknown, and smallest validation.
5. Decide: current, observe, content-only, experiment, or drop.

## Output Shape

```markdown
# Startup Topic Score: <topic>

## One-Sentence Opportunity
## Scorecard
## Strongest Evidence
## Biggest Unknown
## Moat / Defensibility
## Content Potential
## Smallest Validation
## Decision
## Suggested Topic Page
```

## Quality Checks

- Do not equate trend heat with opportunity.
- Include why now and why this user.
- Include what evidence would kill the topic.

## Knowledge-Base References

Use `03_主题/03_主题资料索引.md`, `02_知识/工具卡片/AI原生护城河检查表.md`, and relevant topic pages.
