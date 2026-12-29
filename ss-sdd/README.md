# ss-sdd

[One skill](./SKILL.md) handles routine fixes, PRD handoffs and resumed development. Implementation proceeds within the requested scope. Ask for approval before coding when you want to review the approach first.

## Install

```sh
skilladmin install https://github.com/sequencestream/skills/ss-sdd
```

## Examples

```text
/ss-sdd Fix the filter reset. Restore all rows and preserve sort order.
/ss-sdd Plan only. Explain how to migrate saved filters without losing user settings.
/ss-sdd Design the migration and wait for my approval before coding.
/ss-sdd Implement saved filters. Track the full delivery and require independent review before release.
/ss-sdd Continue from changes/2026/06/03/2026-06-03-001-saved-filters/
```

## Handoff and recovery

Pass the change directory from `ss-prd` or a previous session. The skill checks current files and validation evidence before resuming. Routine changes need no extra files.

| File | When used |
|---|---|
| `requirement-raw.md` | Original input from PRD or a new fully tracked session. Preserved verbatim. |
| `requirement.md` | Structured PRD or legacy raw input. Read in place. |
| `spec.md` | Acceptance criteria, decisions, evidence and open work for persisted changes. |
| `plan.md` | Separate implementation plan when useful or requested. |
| `state.md` | Milestones and review outcomes when tracking is requested or the log exists. |

## Migration from 1.1.0

Replace `/ss-sdd-auto` and `/ss-specflow` with `/ss-sdd`. Neither old command has an alias. Existing session directories need no conversion. If you relied on the former approval step, explicitly request it. Replace `zero`, `fast`, `standard` and `deep` with the desired outcome, such as “keep it inline” or “save a spec with design trade-offs”.
