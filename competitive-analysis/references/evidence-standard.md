# Evidence And Anti-Hallucination Standard

## Evidence Hierarchy

| Grade | Source | Use |
| --- | --- | --- |
| A | Official documentation, product UI, pricing, release notes, filings, regulator records, APIs, policies | Product facts and current capabilities |
| B | Reputable independent research, established reporting, named expert interviews | Market context and external validation |
| C | Context-rich user reviews, forums, communities, support threads | Friction, perception, edge cases; not population estimates |
| D | Aggregators, SEO comparisons, reposts, search snippets, AI summaries | Discovery only; confirm elsewhere |

Prefer A for facts controlled by the company. Combine A with B or C when evaluating quality, adoption, or user experience.

## Claim Types

- `事实`: Directly supported and narrowly worded.
- `推断`: Reasoned interpretation from cited facts.
- `假设`: Testable proposition requiring future evidence.
- `建议`: Action for the user's product or business.

Never let a source's existence turn an inference into a fact.

## Evidence Ledger

Record decision-critical claims using this schema:

| ID | Claim | Type | Competitor | Source grade | Source title/publisher | URL | Published/effective | Accessed | Supporting passage or observation | Confidence | Freshness/conflict notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one row per atomic claim. Split claims joined by “and” when different evidence supports each part.

## Freshness Rules

- Pricing, packaging, availability, leadership, integrations, policies, model capabilities, and market figures are volatile. Verify them at task time.
- Use the date the fact became effective when different from the page publication date.
- Label older evidence when it is used to establish history rather than current state.
- If current and historical pages conflict, preserve both and explain the transition.

## Conflict Resolution

1. Check whether definitions, geography, period, and denominator match.
2. Prefer direct records and newer evidence only after confirming comparable definitions.
3. Do not average conflicting figures merely to produce one number.
4. Report the range or disagreement and explain which figure is fit for the decision.

## User Evidence

- Capture the user's plan, device, company size, region, version, and task when available.
- Seek patterns across multiple independent reports before generalizing.
- Separate product defects from onboarding, configuration, policy, or support issues.
- Do not infer market share or overall satisfaction from review counts or a handful of comments.

## Forbidden Shortcuts

- Inferring a private technical stack from visual inspection without evidence.
- Treating marketing language as measured performance.
- Treating “not mentioned on the website” as proof a capability does not exist.
- Copying comparison-site matrices without verifying key rows.
- Using a company-wide number for one product or geography.
- Converting forecasts, targets, rumors, or roadmap statements into shipped facts.

## Final Audit

Sample every number, superlative, causal claim, absence claim, and forecast. Confirm that its ledger row supports the exact wording. Remove decorative precision that does not affect the decision.
