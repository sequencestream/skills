---
name: ss-project-doc
description: Maintains project READMEs, domain rules, architecture decisions and API documentation. Skips PRD drafting and implementation.
---

# Project documentation

Keep the smallest durable record of intent, boundaries, invariants and external commitments. Omit implementation details recoverable from code, source links, schemas copied from code and empty sections.

Update the existing source of truth in place. Preserve local conventions and links. Audit requests are read-only. Never reorganize a project just to match a layout.

## Where to write

- Start with `README.md` for a small project. Create no directories by default.
- When a topic needs separate maintenance, use [project layout](references/layout.md). Start with one file per domain.
- For architecture decisions and lifecycle changes follow [decision records](references/decisions.md). Present the ADR draft in chat. Pause until explicit approval before writing an ADR file. Constitution changes require stakeholder sign-off.

## What to keep

- State the business rule once. Include exceptions, prohibited outcomes or measurable limits when they affect behavior. Flag unknown targets instead of inventing numbers.
- Preserve public contracts and compatibility guarantees. Reference the authoritative specification.
- Keep confirmed architecture boundaries, core model relationships and the reasons for lasting data constraints.
- Record consequential trade-offs and conditions for revisiting them.

Check changed claims against available evidence and verify affected links. Fix inconsistencies within scope. Report unresolved conflicts and missing inputs. Archive deprecated material instead of deleting it.
