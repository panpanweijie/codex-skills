---
name: skill-to-codex-converter
description: 'Convert reusable knowledge-base workflows, method cards, prompts, checklists, or operating procedures into Codex skill folders with SKILL.md frontmatter, trigger descriptions, concise procedural instructions, optional references, validation notes, and install-ready structure. Use when the user asks to turn a knowledge card, workflow, method, template, or existing prompt into a Codex skill, optimize a skill, audit a skill, or decide whether a process is mature enough to become a skill. Natural Chinese triggers include: “把这个流程变成 skill”, “转成 Codex skill”, “这个方法能不能 skill 化”, “优化这个 skill”, “审一下这个 skill”. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.'
---

# Skill to Codex Converter
## Confirmation Gate

Before executing the workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

## Workflow

1. Identify the source workflow, card, prompt, or procedure. Prefer local knowledge-base files when provided.
2. Decide whether it is skill-ready. Require a repeated task, clear trigger, known input, expected output, completion standard, and failure handling.
3. Name the skill with lowercase hyphen-case under 64 characters.
4. Write `SKILL.md` with only required frontmatter fields: `name` and `description`.
5. Put all trigger language in the description. Keep the body procedural and concise.
6. Include these sections when useful: workflow, required inputs, output shape, quality checks, failure handling, and knowledge-base references.
7. Add `agents/openai.yaml` with display name, short description, and a useful default prompt.
8. Validate with `quick_validate.py` before installing.

## Skill-Readiness Checklist

- The task recurs or is likely to recur.
- The trigger can be described in natural language.
- The input and output are concrete.
- The workflow has steps, decision points, and completion checks.
- The skill does not depend on hidden chat context.
- Any external facts are either stable or have a verification instruction.

## Output Template

```markdown
# Skill Conversion: <name>

## Proposed skill

## Trigger description

## Core workflow

## Required references

## Output format

## Quality checks

## Install/validation notes
```

## Quality Checks

- Do not create README or extra docs unless they are directly used by the skill.
- Prefer references over bloating SKILL.md.
- Keep source-specific assumptions visible.
- If the source workflow is not mature enough, return a gap list instead of forcing a skill.
