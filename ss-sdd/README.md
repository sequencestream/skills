# SDD(Spec-driven Development)

A lightweight, checkpoint-driven skill for high-input, multi-turn coding tasks.

The model drives progress — decomposing, exploring, and advancing on its own — while the human stays in control through a risk-based checkpoint, approvals, evidence-based validation, and reverse sync.

See [`SKILL.md`](./SKILL.md) for the full skill definition.

## Install

Installed via [skilladmin](https://github.com/sequencestream/skilladmin).

```bash
skilladmin install https://github.com/sequencestream/skills/ss-sdd
```

## Use

```
/ss-sdd implement OAuth refresh in the auth middleware
```

The checkpoint combines the goal, risks and acceptance evidence. Approve the proposed scope and approach before implementation. Existing approval counts. Authorized spelling fixes can proceed directly unless you request review.

For longer tasks, resume from `spec.md` in a supplied session or under `changes/`. Legacy hints `zero`, `fast`, `standard` and `deep` still work. Risk takes precedence over size.

Use `/ss-sdd-auto` for autonomous work or `/ss-specflow` for a resumable delivery workflow. Each command installs independently.
