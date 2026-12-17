---
name: ai-native-moat-checker
description: 'Evaluate whether an AI product, startup idea, company, feature, or case has a durable AI-native moat after model capabilities commoditize. Use for startup screening, case analysis, investment-style product judgment, competitive defensibility, data flywheel, workflow embed, action permissions, trust, distribution, unit economics, and model substitution risk. Natural Chinese triggers include: “这个 AI 项目有没有护城河”, “这个创业机会稳不稳”, “这个产品会不会被大模型替代”, “评估 AI 原生护城河”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# AI Native Moat Checker
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

Score each dimension 0-2 and attach evidence.

- User dependency: high-frequency, high-value, or high-responsibility task.
- Data flywheel: legal, proprietary, improving data loop.
- Workflow embed: position in critical action and responsibility chain.
- Action permissions: system, identity, payment, device, or business permissions.
- Physical fulfillment: sensors, hardware, supply chain, stores, or offline network.
- Trust chain: durable authorization of key data/actions.
- Distribution and ecosystem: stable channel or partner network.
- Unit economics: value grows while cost remains controllable.
- Model substitutability: survives stronger general models.
- Verifiability and recovery: eval, audit, degradation, rollback.

## One-Vote Veto Signals

- The main value is a wrapper around a general model.
- Growth relies on subsidy, public data, or model-vendor features.
- More usage does not improve product or switching cost.
- Key actions cannot be audited or reversed.
- Evidence is mostly launch demos, predictions, or funding news.

## Output Shape

```markdown
# AI Native Moat Review: <project>

## Conclusion
## Score: __/20
## Strongest Evidence
## Key Counterevidence
## Dimension Scores
## Model Upgrade Substitution Risk
## Biggest Evidence Gap
## Next Smallest Validation
## Decision: Pass / Observe / Reject
```

## Quality Checks

- Do not let score replace judgment.
- Separate fact, inference, and hypothesis.
- If evidence is missing, say exactly what would change the decision.

## Knowledge-Base References

Use `02_知识/工具卡片/AI原生护城河检查表.md` for the full scoring rubric.
