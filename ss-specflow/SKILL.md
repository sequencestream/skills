---
name: ss-specflow
description: Delivers a requirement through implementation, tests and docs with optional independent review. Use for structured delivery or resuming a changes/ session. Skip PRD-only work and routine edits.
argument-hint: "requirement or session directory"
---

# Specflow

Work within authorization. Respect plan-only requests and approval gates. Pause for material ambiguity, unapproved scope expansion or destructive, irreversible or high-risk operations. Explain the impact and obtain missing authorization via an available prompt or chat. If blocked, report what remains.

## Choose the records

- For an isolated low-risk fix, verify the change and report inline. For an ordinary feature, keep acceptance criteria and results in `spec.md`. Add `plan.md` for significant trade-offs or dependencies. Use a full session for requested traceability, long work or handoff. Honor explicit artifact requests.
- Reuse the supplied directory. For new persisted work, use the next free `changes/YYYY/MM/DD/YYYY-MM-DD-NNN-short-name/` (daily sequence from 001, respect root overrides). Ask if neither a requirement nor a usable session is available.
- In full sessions save new verbatim input in `requirement-raw.md`. Preserve PRD-owned structured `requirement.md`. Older sessions may have only raw `requirement.md`. Read it in place, never overwrite or silently reclassify it. Record clarifications in `spec.md`.
- In full sessions or where `state.md` exists, append a timestamp, stage, status and evidence or blocker after each step. Include review outcomes and reasons for skips. For short sessions keep progress in the spec.

## Resume before changing files

Compare available requirements, spec, plan and state with the current diff, files and validation evidence. Missing state is recoverable from verified outputs. A filename or a `done` entry alone proves nothing. Reopen stale or incomplete work and dependent checks, preserve valid results and resume at the first unresolved criterion. Stop for conflicting intent.

## Deliver

1. Identify the user's goal, constraints and exclusions. Read only relevant project knowledge in the specified location or the existing `doc/` or legacy `specs/` tree. Resolve material conflicts before implementing.
2. Specify observable behavior and a Done Contract mapping acceptance criteria to evidence. Keep implementation choices separate. For complex changes, plan affected components, important alternatives, trade-offs, tests and documentation impact.
3. Implement focused changes in the existing style. Cover acceptance criteria and relevant edge cases, run applicable tests and lint, and sync affected project docs in place. Leave unrelated code and documents intact.
4. Verify the final result. After fixes or accepted review edits, rerun affected checks. Record deviations, evidence and remaining blockers in the spec or inline. Mark delivery done only when required outputs, reviews and validation are complete. Report review status and outstanding work.

## Independent review

Request independent review when required by the user or project. Consider it for unresolved high-impact questions about behavior, architecture, compatibility, security or concurrency. File count alone is insufficient.

Use a permitted independent reviewer with the relevant paths, criteria and a specific question. Ask for findings only. Review requirements for gaps, plans for risky assumptions or diffs for correctness as appropriate. Evaluate findings before adopting edits. If unavailable, disclose the gap. Pause at a required review gate. A self-check never counts as independent review.
