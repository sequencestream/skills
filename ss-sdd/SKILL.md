---
name: ss-sdd
description: Implement and verify fixes and features from a request, PRD handoff or existing change session. Use for spec-driven development, delivery and recovery. Skip PRD-only work.
---

# Spec-driven development

Derive observable acceptance criteria from the request, requirements and tests. Cover intended changes and behavior to preserve. Keep routine work inline.

**Scope.** Proceed within authorization. For plan-only requests, stop at the plan. When pre-implementation approval is required, present the approach, trade-offs and checks, then wait for approval. Reuse prior approval while scope and approach still match. Pause affected work for unresolved material ambiguity or conflict. Explain the impact and obtain specific authorization before expanding scope or taking destructive, irreversible or high-risk actions.

**Handoff and recovery.** Reuse the supplied directory. Read `requirement-raw.md` (original) and `requirement.md` (structured PRD or legacy raw input) in place when present. Never overwrite or reclassify either. On resume, compare requirements and session records with the current diff, files and test evidence before editing. Reopen stale results and dependent checks even if marked done. Continue at the first unmet criterion.

**Records.** Honor requested artifacts. For new persisted work use the next free `changes/YYYY/MM/DD/YYYY-MM-DD-NNN-short-name/` (daily from 001, honor root overrides).

- Maintain `spec.md` for existing sessions, handoff, significant decisions or requested persistence. Record criteria, clarifications, trade-offs, deviations, evidence and remaining work. Use `plan.md` only when a separate plan helps.
- For new fully tracked sessions, save verbatim input in `requirement-raw.md`. When tracking is requested or the log already exists, append dated milestones, review outcomes and blockers to `state.md`.

**Independent review.** Follow user and project requirements. Consider review for unresolved high-impact risks. Give a permitted reviewer the relevant files, criteria and question. Evaluate findings. Disclose unavailable review and stop at mandatory gates. Self-checks cannot satisfy independent review.

**Delivery.** Sync affected project documentation. Verify each criterion with tests or inspection, run applicable lint and recheck after fixes or review edits. Report evidence, review status and gaps. Claim completion only after required outputs, checks and reviews are complete.
