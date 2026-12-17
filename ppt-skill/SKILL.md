---
name: ppt-skill
description: 'Create editable, delivery-ready PowerPoint decks (.pptx) from raw notes, outlines, articles, reports, meeting notes, product ideas, business plans, or user-provided content. Use when the user asks to generate PPT, slides, deck, presentation, BP, pitch deck, report deck, keynote-style outline, or convert materials into a PowerPoint that can be edited in PowerPoint/WPS. Integrates ppt-master-style delivery principles: native editable objects, speaker notes, compatibility checks, action-title storylines, and one-pass client-ready QA. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# PPT Skill
## Confirmation Gate

Before executing this skill's workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections or artifact.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, “马上跑”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Goal

Create a real `.pptx` deck that can be opened and edited in PowerPoint/WPS. Optimize for delivery: clear story, one idea per slide, editable text/shapes/charts, and useful speaker notes. Treat `ppt-master` as a benchmark for delivery quality: native PowerPoint objects, compatibility with real office workflows, and enough quality after one generation pass that a colleague can continue editing.

## Workflow

1. Clarify only if required: audience, goal, slide count, tone, and source material. If absent, infer conservative defaults.
2. Classify the delivery mode:
   - **Formal delivery deck**: client, leader, investor, sales, teaching, or anything the recipient will edit. Must be native editable PPTX.
   - **Visual showcase**: social, launch, poster-like, video, or HTML-first. Only use non-editable formats when explicitly requested.
3. Convert the source into a slide plan:
   - Cover
   - Problem / context
   - Key insight
   - Solution / proposal
   - Evidence / data
   - Risks / tradeoffs
   - Next steps
4. Keep one core conclusion per slide. Use action-title slide headings, not vague labels.
5. Read `references/ppt_delivery.md` for schema, structures, and QA. For formal decks, also read `references/ppt_master_principles.md`.
6. Generate a structured JSON plan using the schema in `references/ppt_delivery.md`.
7. Create an editable PPTX:
   - Prefer the platform's high-fidelity presentation tooling when available because it can render/inspect slides and preserve native objects.
   - Use `scripts/create_pptx.py` as the simple deterministic fallback for basic editable decks.
8. Inspect the resulting file: file exists, slide count matches, text is not empty, action titles are present, notes are present, and dense slides have no obvious overflow.
9. For formal decks, render or visually inspect every slide before final handoff. Fix overlaps, clipping, tiny text, and broken charts.
10. Tell the user the deck path, summarize the structure, and mention validation performed.

## Defaults

- Audience: internal stakeholder or business reader.
- Slide count: 8-10 unless the source is tiny.
- Style: clean business deck, restrained colors, no decorative clutter.
- Output folder: current workspace unless the user gives a path.
- Filename: descriptive Chinese or English title plus date if useful.
- Delivery target: editable PPTX by default, not HTML/images/video.

## Delivery Standards

Use `references/ppt_delivery.md` when building or reviewing decks. Use `references/ppt_master_principles.md` for formal delivery decks, BP, client decks, and complex content. Minimum standards:

- PPTX must be editable: no full-slide screenshots as the primary content.
- Each slide title should state the takeaway.
- Dense source material should be summarized, not pasted.
- Tables should be short; split overloaded slides.
- Charts should have editable source data when possible.
- Speaker notes should capture what to say, not duplicate the slide.
- The deck should survive normal office editing: PowerPoint/WPS open, title edits, shape moves, and chart/table changes.
- One generation pass should get close to handoff quality; avoid workflows that require many prompt rounds for basic usability.

## Script

Use the bundled script:

```bash
python3 ~/.codex/skills/ppt-skill/scripts/create_pptx.py input.json output.pptx
```

The script accepts a structured JSON deck plan and creates a basic editable PPTX. If the bundled Python lacks `python-pptx`, use the workspace Python from `load_workspace_dependencies` when available.

## Red Lines

- Do not claim a deck is client-ready if it is only HTML, images, or video.
- Do not invent facts, financials, customer names, or citations.
- Do not preserve time-sensitive tool rankings as stable truth; mark them as dated.
- Do not over-design. For business decks, clarity beats decoration.
- Do not bury the core point in subtitles or notes. The slide title must carry the takeaway.
- Do not leave a generated deck uninspected when the user expects a formal PPTX.
