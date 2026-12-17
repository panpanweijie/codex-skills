---
name: competitive-analysis
description: Perform evidence-driven competitive analysis for products, companies, brands, technologies, or markets. Use when the user asks for 竞品分析、竞争格局、产品对比、功能/定价/体验对比、横纵分析、竞品报告、市场玩家比较、替代方案研究、差异化机会、竞争策略 or competitor research. Require traceable sources, separate facts from inference, and run anti-hallucination checks before delivery. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.
---

# Competitive Analysis
## Confirmation Gate

Before executing this skill's workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections or artifact.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, “马上跑”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

Produce decision-oriented competitive analysis, not feature inventories. Build an evidence ledger before writing conclusions and make uncertainty visible.

## Workflow

1. Define the decision.
   - State the decision this analysis supports, audience, geography, customer segment, time cutoff, and expected depth.
   - If details are missing, infer conservative defaults from context and label them.
2. Select comparison samples.
   - Include direct competitors, substitutes, and at most one cross-category benchmark when useful.
   - Explain why each sample belongs; do not select only famous companies.
3. Choose dimensions.
   - Use only dimensions relevant to the decision: positioning, target users, jobs, workflow, capability depth, UX, pricing, distribution, ecosystem, technology, trust, or business model.
   - Compare capability depth, constraints, and task completion rather than simple feature presence.
4. Collect evidence before prose.
   - Search current information when facts may have changed.
   - Prefer primary sources: product documentation, pricing pages, release notes, filings, official announcements, APIs, policies, and direct product observation.
   - Add independent reporting and contextualized user evidence only where they answer a defined question.
   - Record every decision-critical claim in an evidence ledger. Use [references/evidence-standard.md](references/evidence-standard.md).
5. Analyze horizontally and longitudinally.
   - Horizontal: compare current positioning, users, capabilities, experience, price, channel, and ecosystem.
   - Longitudinal: identify meaningful releases, pricing changes, acquisitions, strategic statements, and product direction.
   - Combine both to form bounded hypotheses about likely moves; never present forecasts as facts.
6. Resolve conflicts and gaps.
   - Prefer direct and newer evidence when definitions match.
   - Preserve material disagreement instead of averaging incompatible numbers.
   - Mark missing evidence as `暂缺`; do not fill gaps with plausible text.
7. Write decision conclusions.
   - Separate `事实`, `推断`, `假设`, and `建议`.
   - Tie every recommendation to evidence, a user or business consequence, and a validation step.
8. Run final QA.
   - Apply the anti-hallucination gate below.
   - Use [references/report-template.md](references/report-template.md) for substantial reports.

## Research Depth

- **Quick**: 2-3 competitors, 2-4 dimensions, enough evidence to support a near-term product decision.
- **Standard**: 3-5 competitors, horizontal comparison plus 12-24 months of meaningful changes.
- **Deep**: broader evidence, source conflict review, longitudinal strategy, user evidence, and explicit validation plan.

Do not use word count as a quality target. Increase depth only when it improves the decision.

## Evidence Rules

- Attach a source and access date to every volatile or decision-critical fact.
- Use exact publication or effective dates when available; do not rely on relative dates.
- For pricing, limits, availability, and product capabilities, check the official current page first.
- For user sentiment, preserve platform, date, plan/device/version, and relevant context. Do not generalize from isolated reviews.
- Treat search snippets, AI summaries, aggregators, and unsourced comparison pages as discovery aids, not final evidence.
- Keep quotations short and use paraphrase by default.
- If a source cannot be opened or verified, say so and lower confidence.

## Anti-Hallucination Gate

Before delivery, verify all of the following:

- No invented feature, metric, customer, quote, date, price, market share, integration, certification, or technical architecture.
- No current claim supported only by an old source without an explicit freshness warning.
- No inference written in factual voice.
- No source cited for a claim it does not actually support.
- No incompatible metrics compared without aligning definitions, period, geography, and denominator.
- No absence claim such as “competitor lacks X” unless the search scope and evidence justify it; otherwise write “未发现公开证据”.
- No recommendation based only on competitor behavior without connecting it to user needs, own capabilities, and constraints.
- All important gaps, contradictions, and low-confidence judgments are visible.

If any check fails, revise or downgrade the claim before delivery.

## Output Contract

Return, in order:

1. Decision and scope
2. Executive findings
3. Competitor selection rationale
4. Evidence-backed comparison
5. Longitudinal changes when relevant
6. Opportunities, risks, and bounded hypotheses
7. Recommended actions and validation plan
8. Evidence ledger and known gaps

Keep the main narrative readable. Put detailed URLs and evidence metadata in the ledger rather than cluttering every sentence.
