---
name: product-house-builder
description: 'Use the Product House model to structure product positioning, user mind, user benefits, trust proof, selling points, messaging, and requirement tradeoffs. Use when the user asks for product positioning, concept refinement, value proposition, feature messaging, product narrative, or go-to-market clarity. Natural Chinese triggers include: “用产品屋梳理”, “帮我做产品定位”, “提炼价值主张”, “梳理用户心智/卖点/证据”, “这个产品怎么讲清楚”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# Product House Builder
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. Define the strategic positioning: target user, market frame, and why-now.
2. Define the user mind: what belief, anxiety, desire, or job the product must occupy.
3. Define user benefits: functional, emotional, economic, and risk-reduction benefits.
4. Define proof pillars: capability, evidence, cases, demos, data, trust, or distribution.
5. Map features to benefits; remove features that do not support the house.
6. Produce messaging and requirement implications.

## Output Shape

```markdown
# Product House: <product>

## Strategic Positioning
## User Mind
## User Benefits
## Proof Pillars
## Feature-To-Benefit Map
## Messaging
## Requirement Tradeoffs
## Evidence Gaps
```

## Quality Checks

- Do not confuse feature list with value proposition.
- Every selling point needs a proof pillar.
- Include what user mind the product will not try to occupy.

## Knowledge-Base References

Use `02_知识/方法论卡片/产品屋模型.md` for the source model.
