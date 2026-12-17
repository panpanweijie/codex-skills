# PPT Delivery Reference

## JSON Schema

Use this shape for `scripts/create_pptx.py`:

```json
{
  "title": "Deck title",
  "subtitle": "Optional subtitle",
  "theme": {
    "accent": "2F5BEA",
    "background": "FFFFFF",
    "text": "111827"
  },
  "slides": [
    {
      "layout": "title",
      "title": "Action title",
      "subtitle": "Short subtitle",
      "bullets": [],
      "notes": "Speaker notes"
    },
    {
      "layout": "bullets",
      "title": "Action title",
      "bullets": ["Point 1", "Point 2"],
      "notes": "Speaker notes"
    },
    {
      "layout": "two_column",
      "title": "Action title",
      "left_title": "Left",
      "left_bullets": ["Point"],
      "right_title": "Right",
      "right_bullets": ["Point"],
      "notes": "Speaker notes"
    }
  ]
}
```

Supported layouts: `title`, `bullets`, `two_column`, `section`, `quote`.

## Slide Quality

- Use action titles: "PPT Skill 的分水岭是可编辑交付" beats "结论".
- Keep 3-5 bullets per slide.
- Prefer nouns and verbs over slogans.
- Put evidence and caveats in notes if the slide would become dense.
- Split overloaded slides instead of shrinking text.
- Keep each slide to one job: decide, compare, explain, prove, or ask.
- Use native text, shapes, tables, and charts whenever the deck is meant for office editing.
- Speaker notes should help the presenter talk through the slide; do not duplicate all visible text.
- After generation, inspect the deck like a recipient: can you edit the title, move a shape, and understand the story without reading the source document?

## Delivery QA Checklist

Use this checklist before handing off formal decks:

| Area | Pass signal |
| --- | --- |
| Editability | Titles, body text, shapes, tables, and charts are not flattened full-slide images |
| Storyline | Slide titles can be read as a coherent executive summary |
| Density | No slide depends on tiny text, long pasted paragraphs, or overloaded tables |
| Notes | Speaker notes exist when the deck is meant to be presented |
| Compatibility | The file opens as `.pptx` and is suitable for PowerPoint/WPS editing |
| Visual QA | Rendered or inspected slides show no clipping, overlap, or broken layout |

## Suggested Deck Structures

### Business Proposal

1. Cover
2. Why now
3. User / market problem
4. Proposed solution
5. Differentiation
6. Evidence or traction
7. Risks and mitigations
8. Ask / next steps

### Product Review

1. Cover
2. Goal and decision needed
3. Current situation
4. User evidence
5. Options considered
6. Recommendation
7. Tradeoffs
8. Next steps

### Learning Summary

1. Cover
2. One-sentence takeaway
3. Key concepts
4. Framework
5. Examples
6. How to apply
7. Pitfalls
8. Practice plan
