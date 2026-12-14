---
name: ss-sdd
description: Guides coding with a human implementation checkpoint. Use for approval-led changes. Skip autonomous work, full delivery sessions and documentation-only tasks.
---

# Interactive SDD

**Execution policy:** Before implementation, present the checkpoint and wait for explicit approval unless already granted for this scope and approach. Renew approval for material changes to either. The safe mechanical exception below applies.

## Shared execution rules

1. **Check authority first.** Respect explicit limits, including plan-only requests. Pause before destructive, irreversible or high-risk operations, unclear cross-project work, or decisions that change the user's intent. Explain the impact and obtain specific authorization if missing. A one-line production config change can be high risk. Ask through an available interactive prompt or directly in chat. Without a reply channel, leave the blocked action pending.
2. **Use the smallest useful spec.** A purely mechanical, reversible, authorized edit such as a spelling correction can skip the spec, checkpoint and extra approval unless the user requires them. Verify and summarize it. Reassess if scope expands. For other tasks, state the goal, boundaries, affected components, risks and next action in one checkpoint. Include a Done Contract with observable acceptance criteria and the evidence needed to prove them. This checkpoint can double as the spec for a short task.
3. **Persist when needed.** For multi-turn work, handoff, substantial design choices or requested documentation, write `spec.md` in the supplied session or create the next unused `changes/YYYY/MM/DD/YYYY-MM-DD-NNN-short-name/` (daily sequence from 001, honor root overrides). Preserve existing requirements. Record material alternatives and decisions for changes to architecture, public interfaces, data models or migrations. Surface these impacts before execution.
4. **Check the spec** for completeness, consistency, testability, clarity and feasibility. Resolve gaps from available evidence. Pause for material ambiguity or conflict between spec and code. Apply the entry's execution policy. Choose implementation steps freely within the approved scope.
5. **Validate and sync.** Check each criterion against real tests, inspections, logs or feedback. On failure, diagnose, fix and recheck affected behavior. Report blocked checks and unproven criteria. Update the existing spec with changes, deviations and evidence, or summarize inline for short work. Before a pause or handoff, record remaining work and the next step. On resume, reconcile the spec with current files and validation results before continuing.

Honor legacy depth hints as preferences: `zero` requests the safe exception, `fast` a short spec, `standard` a persisted spec and `deep` a persisted decision analysis. No hint overrides risk checks or user limits.
