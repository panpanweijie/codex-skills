---
name: knowledge-index-updater
description: Update Markdown indexes for a local knowledge base after files, folders, collages, or image summaries change. Use when the user asks to update 资料索引, root indexes, keyword indexes, topic maps, link checks, or make local materials retrievable without reading every source file. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.
---

# Knowledge Index Updater
## Confirmation Gate

Before executing this skill's workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections or artifact.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, “马上跑”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

Use this skill after new materials are added, collages are generated, image folders are summarized, or folder structure changes.

## Workflow

1. Read root rules first, especially the preferred index names and query path.
2. Update the nearest local folder index first, such as `资料索引.md`.
3. Use a concise fixed structure for image folders: scope, count/range, material type, collage link, rough sections, key conclusions or reusable facts, suggested originals to open, retrieval keywords.
4. Update parent/root indexes only when structure, counts, reading routes, keywords, or major concepts changed.
5. Preserve existing user notes and only edit the relevant section.
6. Verify Markdown links in touched root/parent indexes before finishing.

## Indexing Rules

- Prefer relative links inside folder indexes.
- Use Chinese, English, abbreviations, and common aliases in keywords when useful.
- For light indexing, avoid per-image notes and full OCR.
- For detailed reads, write progress after each 10-20 images so work survives context compaction.
- If an index and source material disagree, treat source material as canonical and update the index.
