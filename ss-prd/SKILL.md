---
name: ss-prd
description: Designs product behavior and updates PRDs for roles, models, workflows and pages. Skips technical design and implementation.
argument-hint: [requirement description or change request]
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Product requirements

For discussion or review, respond in chat. For a design change, update the current product documents in place and keep a traceable change record. Stay at the level of observable product behavior.

1. Resolve `<prd-dir>` and `<changes-dir>` independently from project configuration or user input. A supplied change folder identifies the record. Before writing, ask only for missing locations.
2. Follow [change records](references/change.md) for `requirement-raw.md` and `requirement.md`. Preserve originals and prior decisions on resume.
3. Update only affected [product rules](references/product.md) and [pages](references/page.md). Keep a small change in its owning document. Create separate files only for independently maintained topics.
4. Check permissions, transitions, outcomes and affected links or indexes. Resolve inconsistencies and flag missing business decisions without inventing values.
