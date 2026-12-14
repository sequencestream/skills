---
name: ss-skill-improver
version: 1.1.0
description: Audits existing SKILL.md files for quality and unnecessary instructions. Revises approved findings only. Skip new skill creation.
---

# Skill Improver

1. Resolve a supplied file, directory, pasted text or installed name. Check the workspace and user skill directories (`.agents/skills`, `.claude/skills`, `.agent/skills`, `skills/`). Ask if ambiguous. Audit pasted text in memory.
2. Inspect the skill and its resources. Distinguish bundled references from files the skill creates at runtime. Score all 22 rows in [the rubric](references/rubric.md) with evidence. Use the bundled criteria without live research.
3. Follow [reporting](references/reporting.md) to group findings into strengths, must-fix and optional. Separate verified problems from model-dependent hypotheses.
4. For an audit request, answer with the report alone. No approval is needed to report findings. Require explicit approval before editing. Resolve requested changes to the report first. Never apply optional suggestions automatically.
5. For approved must-fix items only, follow [rewriting](references/rewriting.md). Confirm the output destination for pasted text if unknown. Validate the result before reporting completion.
