---
name: product-taste-reviewer
description: 'Evaluate product taste, product judgment, feature quality, user experience tradeoffs, product direction, or AI product experience. Use when deciding whether a feature feels right, what to keep/drop, how to judge product quality beyond aesthetics, or how to balance user value, technical possibility, and business value. Natural Chinese triggers include: “这个产品有没有品味”, “这个功能体验好不好”, “这个取舍对吗”, “帮我评审产品品味”, “这个 AI 体验别扭在哪里”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# Product Taste Reviewer
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. Identify the user task and emotional/functional promise.
2. Separate taste into four actions: see, rank, drop, validate.
3. Assess fit among user value, technical possibility, and business value.
4. Look for three forms of product greed:
   - feature greed: adding capabilities because competitors have them, AI can do them, or edge users requested them.
   - scenario greed: expanding to too many use cases before the core scenario is excellent.
   - safety greed: adding settings, modes, explanations, and fallback steps to avoid making a product judgment.
5. For AI products, check whether AI hides uncertainty, over-automates, removes user control, creates fake completeness, or turns a product decision into a prompt/configuration burden.
6. Recommend what to keep, simplify, remove, delay, or test.
7. Include at least one concrete removal, simplification, or delay recommendation unless the product is already extremely narrow.
8. For embodied robots or AI hardware, check embodiment necessity: whether physical presence, motion, orientation, distance, touch, or spatial awareness is necessary for the core task. If the same value works through a phone app, speaker, or web app, challenge the hardware.
9. For emotional, companion, child, eldercare, or mental-health-adjacent products, separate low-risk companionship rituals from therapy, diagnosis, crisis intervention, surveillance, and care responsibilities.
10. For recording, capture, memory, or knowledge-ingestion AI products, check capture-chain necessity and evidence governance: whether the dedicated capture flow beats generic phone/web/software capture, and whether raw evidence, derived summaries, embeddings, and low-confidence outputs remain inspectable and deletable.
11. For creative capture AI hardware, check the capture-to-output chain: capture, monitoring, control, raw material quality, AI-assisted rough cut, manual editability, and final sharing. Challenge specs, effects, and AI-chip claims that do not shorten the path from shooting to usable output.

## Output Shape

```markdown
# Product Taste Review: <topic>

## Taste Judgment
## What The Product Sees
## What It Prioritizes
## What It Should Drop
## Three Greeds Check
## AI Experience Risks
## Embodiment Necessity
## Emotional Safety Boundary
## Capture Chain / Evidence Governance
## Capture-to-Output Chain
## What Must Be Validated
## User Value / Technical Possibility / Business Value
## Risks
## Next Iteration
```

## Quality Checks

- Do not reduce taste to visual aesthetics.
- Include at least one removal or simplification recommendation.
- Include evidence or validation needed to prove the taste judgment.
- Do not let "AI can do it" count as a reason to include a feature.
- Do not give only additive recommendations; product taste must include prioritization and subtraction.

## Knowledge-Base References

Use `02_知识/方法论卡片/产品品味判断框架.md` and `02_知识/方法论卡片/AI时代产品经理能力重构.md` for deeper criteria.
