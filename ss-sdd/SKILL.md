---
name: ss-sdd
description: Implements and verifies fixes and features from requests, PRD handoffs or saved sessions. Skips product drafting and architecture advice.
---

# Spec-driven development

Derive observable acceptance criteria, including behavior to preserve. Keep routine work in the conversation.

**Scope.** Plan only when asked for a plan alone. Honor approval gates and reuse approval while scope and approach match. Pause affected work for material conflicts or missing decisions. Explain the impact and obtain specific authorization before expanding scope or taking destructive, irreversible or high-risk actions.

**Database design.** When a design involves tables, show all fields for new, modified or dropped tables and relevant fields for reused tables. Include types, nullability, defaults, keys, constraints and meaning. Mark changes and unknowns. Wait for explicit user confirmation before schema changes or dependent code. Reuse confirmation for unchanged designs. Show material differences for reconfirmation and record approvals in `spec.md` when present.

**Implementation.** Prefer direct code with precise names and cohesive responsibilities. Avoid speculative abstractions, compatibility layers, configuration and defensive checks without a real failure case. Remove obsolete paths within scope.

Default to no comments or boilerplate docstrings. Preserve necessary exceptions such as external references, workarounds, non-obvious business or concurrency constraints, licenses, tool directives and required public API docs. Explain only what the code cannot convey.

**Recovery.** Reuse the supplied directory. Read `requirement-raw.md` (original) and `requirement.md` (structured or legacy raw input) when present. Never overwrite or reclassify either. Compare records with the diff, files and test evidence. Reopen stale results and dependent checks. Continue approved repairs at the first unmet criterion without asking again.

**Records.** Honor requested artifacts. For new persisted work use the next free `changes/YYYY/MM/DD/YYYY-MM-DD-NNN-short-name/` (daily from 001, honor root overrides).

- Keep criteria, decisions, deviations, evidence and remaining work in `spec.md` for handoffs, existing specs, complex decisions or requested persistence. Create `plan.md` only on request.
- For new fully tracked sessions save verbatim input in `requirement-raw.md` and maintain the spec. Append dated milestones, reviews and blockers to `state.md` when tracking is requested or the log exists.

**Delivery.** Update only affected durable documentation. Check migrations, resulting schema and code models against the confirmed fields. Verify criteria with relevant tests or inspection, run applicable lint and recheck after fixes or review edits. Evaluate independent findings. Self-checks cannot replace required independent review. Stop at unmet gates. Report evidence, review status and gaps before claiming completion.
