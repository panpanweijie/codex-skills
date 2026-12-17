#!/usr/bin/env python3
import json
import sys
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.util import Inches, Pt
except Exception as exc:
    raise SystemExit(
        "python-pptx is required. Try the bundled workspace Python from load_workspace_dependencies. "
        f"Original error: {exc}"
    )


def rgb(hex_color, default):
    value = (hex_color or default).strip().lstrip("#")
    if len(value) != 6:
        value = default
    return RGBColor(int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16))


def add_textbox(slide, text, x, y, w, h, size=24, bold=False, color=None, align=None):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    p = frame.paragraphs[0]
    p.text = text or ""
    if align:
        p.alignment = align
    run = p.runs[0] if p.runs else p.add_run()
    run.font.size = Pt(size)
    run.font.bold = bold
    if color:
        run.font.color.rgb = color
    return box


def add_bullets(slide, bullets, x, y, w, h, size=20, color=None):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.word_wrap = True
    frame.clear()
    for idx, bullet in enumerate(bullets or []):
        p = frame.paragraphs[0] if idx == 0 else frame.add_paragraph()
        p.text = str(bullet)
        p.level = 0
        run = p.runs[0] if p.runs else p.add_run()
        run.font.size = Pt(size)
        if color:
            run.font.color.rgb = color
    return box


def add_notes(slide, notes):
    if not notes:
        return
    text_frame = slide.notes_slide.notes_text_frame
    text_frame.clear()
    text_frame.text = str(notes)


def add_title(slide, title, text_color, accent):
    add_textbox(slide, title, 0.65, 0.35, 11.0, 0.65, size=28, bold=True, color=text_color)
    line = slide.shapes.add_shape(1, Inches(0.65), Inches(1.08), Inches(1.25), Inches(0.04))
    line.fill.solid()
    line.fill.fore_color.rgb = accent
    line.line.color.rgb = accent


def set_background(slide, bg):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = bg


def build_deck(plan):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    theme = plan.get("theme") or {}
    bg = rgb(theme.get("background"), "FFFFFF")
    text = rgb(theme.get("text"), "111827")
    accent = rgb(theme.get("accent"), "2F5BEA")

    blank = prs.slide_layouts[6]
    slides = plan.get("slides") or []
    if not slides:
        slides = [{"layout": "title", "title": plan.get("title", "Untitled Deck"), "subtitle": plan.get("subtitle", "")}]

    for item in slides:
        slide = prs.slides.add_slide(blank)
        set_background(slide, bg)
        layout = item.get("layout", "bullets")
        title = item.get("title", "")

        if layout == "title":
            add_textbox(slide, title or plan.get("title", ""), 0.9, 2.25, 11.5, 0.8, size=36, bold=True, color=text, align=PP_ALIGN.CENTER)
            add_textbox(slide, item.get("subtitle", plan.get("subtitle", "")), 1.5, 3.18, 10.2, 0.45, size=18, color=text, align=PP_ALIGN.CENTER)
        elif layout == "section":
            add_textbox(slide, title, 1.2, 2.6, 10.8, 0.7, size=34, bold=True, color=accent, align=PP_ALIGN.CENTER)
            add_textbox(slide, item.get("subtitle", ""), 1.9, 3.35, 9.4, 0.45, size=18, color=text, align=PP_ALIGN.CENTER)
        elif layout == "quote":
            add_textbox(slide, title, 1.2, 1.6, 10.8, 0.7, size=26, bold=True, color=text, align=PP_ALIGN.CENTER)
            add_textbox(slide, item.get("quote", ""), 1.8, 2.65, 9.6, 1.4, size=24, color=accent, align=PP_ALIGN.CENTER)
            add_textbox(slide, item.get("source", ""), 1.8, 4.15, 9.6, 0.4, size=14, color=text, align=PP_ALIGN.CENTER)
        elif layout == "two_column":
            add_title(slide, title, text, accent)
            add_textbox(slide, item.get("left_title", ""), 0.9, 1.55, 5.4, 0.45, size=20, bold=True, color=accent)
            add_bullets(slide, item.get("left_bullets", []), 0.9, 2.1, 5.4, 4.6, size=18, color=text)
            add_textbox(slide, item.get("right_title", ""), 7.0, 1.55, 5.4, 0.45, size=20, bold=True, color=accent)
            add_bullets(slide, item.get("right_bullets", []), 7.0, 2.1, 5.4, 4.6, size=18, color=text)
        else:
            add_title(slide, title, text, accent)
            add_bullets(slide, item.get("bullets", []), 1.0, 1.65, 11.4, 5.2, size=20, color=text)

        add_notes(slide, item.get("notes"))

    return prs


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: create_pptx.py input.json output.pptx")
    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])
    plan = json.loads(input_path.read_text(encoding="utf-8"))
    prs = build_deck(plan)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(output_path)
    print(f"saved {output_path}")


if __name__ == "__main__":
    main()
