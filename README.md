# SequenceStream Skills

A collection of Agent skills for development.

All skills are installed via [skilladmin](https://github.com/sequencestream/skilladmin).

## Skills

| Skill | Intro | Install |
|-------|-------|---------|
| [ss-skill-improver](./ss-skill-improver) | Audits and rewrites a skill's `SKILL.md` against a best-practices rubric; rewriting applies only after user approval. | `skilladmin install https://github.com/sequencestream/skills/ss-skill-improver` |
| [ss-project-doc](./ss-project-doc) | Defines and maintains project-level documentation in a structured, DDD-aligned `doc/` layout (domain/design/models/api, ADRs, glossary). | `skilladmin install https://github.com/sequencestream/skills/ss-project-doc` |
| [ss-sdd](./ss-sdd) | Coding with a human implementation checkpoint and evidence-based validation. | `skilladmin install https://github.com/sequencestream/skills/ss-sdd` |
| [ss-sdd-auto](./ss-sdd-auto) | Runs authorized coding tasks autonomously with risk checks. | `skilladmin install https://github.com/sequencestream/skills/ss-sdd-auto` |
| [ss-prd](./ss-prd) | Product design skill — designs around system roles & responsibilities, dictionaries, models & attributes, states & transitions, processes & rules, applications, and page structures. No code involved. | `skilladmin install https://github.com/sequencestream/skills/ss-prd` |
| [ss-architecture](./ss-architecture) | Designs and reviews software architecture for extensibility, simplicity and elegance using concrete change scenarios. | `skilladmin install https://github.com/sequencestream/skills/ss-architecture` |
| [ss-specflow](./ss-specflow) | Delivers requirements with risk-based review, tests, documentation and session recovery. | `skilladmin install https://github.com/sequencestream/skills/ss-specflow` |

See each skill's `README.md` and `SKILL.md` for full details.

## Choosing a workflow

Use `ss-prd` for product decisions, `ss-architecture` for structural decisions and `ss-project-doc` for durable project knowledge. For implementation, choose one entry point. Use `ss-sdd` for approval-led work, `ss-sdd-auto` for authorized autonomous changes, or `ss-specflow` for structured delivery and session recovery.

To hand off from PRD, pass the change directory to Specflow. Keep verbatim `requirement-raw.md` and structured `requirement.md` intact. Specflow owns `spec.md`, optional `plan.md` and the full-session `state.md`. Existing raw-only `requirement.md` sessions remain readable.

Each skill installs on its own. Edit shared SDD rules in `ss-sdd/SKILL.md` and run `python3 scripts/sync_sdd.py` to refresh the autonomous copy. Edit each command's policy above the shared section.

See [regression checks](evals/README.md) for package validation and model comparisons.
