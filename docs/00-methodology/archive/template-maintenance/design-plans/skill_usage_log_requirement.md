# Skill Usage Log Requirement

**Date:** 2026-05-01  
**Agent:** codex  
**Approved By:** human

---

## Decision

The AI-DLC methodology log will move from prompt usage tracking to skill usage tracking.

- Rename `docs/00-methodology/01-prompts/prompts.md` to `docs/00-methodology/01-skills/skills.md` during the approved folder migration.
- Update methodology instructions so agents choose and log skills instead of prompts.
- Preserve historical prompt content under `docs/00-methodology/01-skills/legacy-prompts/`.

---

## `skills.md` Structure

```md
# AI-DLC Skills Log

This file tracks skills used during the AI-DLC lifecycle in chronological order.

---

## Session <N> - <Short Label>

### Skill: <skill-name>
Date: <YYYY-MM-DD>
Used For: <short purpose>
Human Approval: <approved / pending>

<PASTE_OR_SUMMARIZE_SKILL_TRIGGER_AND_WORKFLOW_HERE>
```

---

## Usage Rule

Whenever an AI-DLC skill is used, append an entry to `docs/00-methodology/01-skills/skills.md` with:

- Date
- Short label
- Skill name
- Purpose
- Human approval status
- Skill trigger and workflow summary
