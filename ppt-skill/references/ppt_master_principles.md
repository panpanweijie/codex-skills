# ppt-master Delivery Principles

Use this reference for formal PowerPoint work: client decks, leadership updates, investor BP, teaching decks, sales decks, and any deck the recipient may edit.

## Why ppt-master Was Worth Learning

The local 2026-06-26 comparison article rated `AdamBear/ppt-master` highly because it emphasized delivery, not screenshots. The useful transferable idea is not a tool ranking; it is a quality bar:

- Generate a real `.pptx`.
- Preserve PowerPoint-native editable objects.
- Support speaker notes and office workflows.
- Keep output compatible with PowerPoint/WPS.
- Make the first generated file close enough for a colleague or client to continue editing.

Do not claim current GitHub status, performance, or exact feature support unless verified at task time.

## Delivery First, Visuals Second

For formal decks, judge quality in this order:

1. **Can it be edited?** Text, shapes, charts, and tables should be native objects.
2. **Can it be presented?** Each slide needs an action title and useful notes when appropriate.
3. **Can it survive office workflows?** PowerPoint/WPS users should be able to open and revise it.
4. **Can it handle complexity?** Long Chinese text, charts, tables, and multi-level logic should not collapse.
5. **Does it look clean enough?** Visual polish matters, but not at the cost of editability.

## Formal Deck Input Contract

When the user gives loose material, infer missing details conservatively. When the stakes are high, capture:

- Audience: client, leader, investor, internal team, students, public talk.
- Goal: decide, persuade, teach, summarize, sell, or align.
- Source material: notes, article, transcript, report, data, product idea.
- Required sections: cover, context, problem, insight, solution, evidence, risk, next step.
- Output constraints: slide count, tone, language, brand, deadline, notes.

## One-Pass Quality Bar

Assume the user does not want ten rounds of prompt repair. Before final handoff:

- The first slide sets context and promise clearly.
- Every title states a conclusion, not a topic label.
- Each slide has one dominant message.
- Dense material is summarized or split.
- Tables are short enough to read.
- Charts have a clear takeaway and editable data when possible.
- Speaker notes explain how to talk through the slide.
- Final file is checked, rendered, or inspected.

## Stress Tests

Use these cases to decide whether a deck is truly formal-delivery ready:

| Stress case | What to check |
| --- | --- |
| Chinese long titles | No awkward clipping or unreadable wrapping |
| Multi-level logic | Structure stays clear without tiny text |
| Data table | Table remains editable and legible |
| Chart | Chart can be edited or the source data is recoverable |
| Notes | Presenter notes are included and not just pasted slide text |
| WPS/PowerPoint workflow | Recipient can open, edit, and continue work |

## When To Use A Simpler Path

Use the bundled `scripts/create_pptx.py` fallback when the user needs a quick, basic, editable deck and visual sophistication is not the priority.

Use a richer presentation authoring/rendering workflow when the deck needs custom layouts, chart-heavy pages, high-stakes delivery, or visual QA.

Use HTML, image, or video only when the user explicitly asks for a visual-only or social distribution format.
