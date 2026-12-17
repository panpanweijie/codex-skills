---
name: email-draft-polish
description: Draft, rewrite, or condense emails with target tone, length, and audience; use for cold outreach, replies, status updates, or escalations where clarity and brevity matter. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.
---

# Email Draft & Polish
## Confirmation Gate

Before executing this skill's workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections or artifact.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, “马上跑”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

Create or refine emails with precise tone and constraints.

## Inputs to ask for
- Goal (inform, persuade, apologize, escalate), audience, tone (warm/formal/direct), desired length, must-include points, taboo topics, and call-to-action.
- If replying: include full thread and whether to quote or paraphrase.

## Workflow
1) Outline: list the key points, questions, and CTA; confirm any missing facts.
2) Draft: write a concise body with subject line; keep paragraphs short; surface CTA early.
3) Variants: offer 2–3 tone/length variants if the ask is vague (e.g., “concise,” “detailed,” “bullet-only”).
4) QA: check for hedging vs. directness as requested, remove jargon, ensure names/links are correct, and guard against over-promising.

## Output format
- Subject line, greeting, body, closing/signature placeholder.
- Optional TL;DR (1–2 sentences) and bullet summary for chat channels.
