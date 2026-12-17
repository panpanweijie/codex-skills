---
name: five-layer-product-designer
description: 'Apply the five-layer product design model from strategy, scope, structure, skeleton, to surface for product design, feature definition, UX planning, app flows, SaaS workflows, AI product interfaces, or turning vague requirements into layered product decisions. Natural Chinese triggers include: “用五层模型拆一下”, “从战略到界面设计”, “把需求拆成产品结构”, “设计这个产品/功能的信息架构和页面层级”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# Five Layer Product Designer
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. Strategy: define user goal, business goal, success metric, and constraints.
2. Scope: decide what functions and content are included or excluded.
3. Structure: organize flows, information architecture, decision paths, and system states.
4. Skeleton: design page layout, controls, navigation, hierarchy, and interaction states.
5. Surface: define copy, visual priority, tone, empty/error/loading states, and polish.
6. For AI products, add uncertainty states, user control, explanations, confirmations, and recovery.

## Output Shape

```markdown
# Five-Layer Product Design: <topic>

## Strategy
## Scope
## Structure
## Skeleton
## Surface
## AI-Specific States
## Open Decisions
## Next Prototype
```

## Quality Checks

- Do not jump to UI before strategy and scope are clear.
- Mark exclusions explicitly.
- Include error, empty, loading, and recovery states when applicable.

## Knowledge-Base References

Use `02_知识/方法论卡片/产品设计五层模型.md` for the source framework.
