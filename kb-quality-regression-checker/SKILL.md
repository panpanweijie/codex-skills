---
name: kb-quality-regression-checker
description: 'Audit a local Obsidian/Markdown knowledge base after updates for broken links, missing index entries, duplicate notes, stale claims, action-item status drift, orphaned nodes, attachment visibility, generated artifact sidecars, and sync integrity. Use when the user asks to lint, check, audit, clean up, verify, or regress the knowledge base. Natural Chinese triggers include: “检查知识库”, “跑一下知识库回归”, “看看有没有断链/漏索引/重复/游离节点”, “Obsidian 里没显示”, “检查同步和索引”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# KB Quality Regression Checker
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. Identify touched or target files and the relevant root indexes.
2. Check links: absolute links, wiki links, renamed files, attachment references, and generated sidecars.
3. Check index coverage: root content index, section index, source index, tool index, review index.
4. Check duplicates and orphaned nodes, especially image notes and generated artifacts.
5. Check freshness for laws, prices, product capabilities, market numbers, people, dates, and policies; browse primary sources if needed.
6. Check action-item status consistency across daily review, weekly review, topic pages, and output pages.
7. Check sync or visibility issues when the user mentions Obsidian, Drive, Remotely Save, or missing files.
8. Report issues first with file links and suggested fixes; implement fixes when requested or clearly safe.

## Output Shape

```markdown
# Knowledge Base Regression Check

## Findings
## Fixed
## Still Needs User Input
## Indexes Checked
## Link/Sync Notes
## Suggested Rule Updates
```

## Quality Checks

- Do not silently delete user files.
- Do not rewrite unrelated notes.
- Mark facts that require current verification.
- Prefer targeted fixes over broad restructuring.

## Knowledge-Base References

Use `02_知识/工具卡片/知识库质量与回归检查表.md`, `06_工具/知识库迭代/Karpathy式知识库迭代机制方案.md`, and section indexes.
