---
name: jtbd-emotion-value-extractor
description: 'Extract product value from user materials using JTBD, ABR, FABE, emotional value, decision factors, product questions, and knowledge-card methods. Use when analyzing consumer needs, product concepts, selling points, emotional value, user interviews, marketing claims, or feature benefits. Natural Chinese triggers include: “提炼 JTBD”, “提炼情绪价值”, “这个卖点怎么写”, “从用户需求里提炼 FABE/ABR”, “挖决策因子”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# JTBD Emotion Value Extractor
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. Extract the situation, user, job, desired progress, current barrier, and substitute solution.
2. Translate features into FABE: feature, advantage, benefit, evidence.
3. Add ABR: audience, behavior, result.
4. Identify emotional value: security, identity, control, belonging, surprise, relief, pride, or status.
5. Extract decision factors: why this user chooses this product now.
6. Return claims, evidence, gaps, and reusable product language.

## Output Shape

```markdown
# Value Extraction: <topic>

## JTBD
## Barriers And Substitutes
## FABE
## ABR
## Emotional Value
## Decision Factors
## Evidence
## Product Messaging
## Knowledge Card Candidate
```

## Quality Checks

- Do not accept demographic labels as insight.
- Every benefit should link to a job or emotional value.
- Separate user evidence from copywriting speculation.

## Knowledge-Base References

Use `02_知识/方法论卡片/产品提问与知识卡片质量方法.md` and `02_知识/方法论卡片/决策因子用户洞察.md`.
