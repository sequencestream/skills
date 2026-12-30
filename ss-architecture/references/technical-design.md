# Technical design

Lead with the decision and goal. Follow one representative operation through the diagrams, models and tables. Use consistent names and omit inapplicable sections.

## Diagrams

Follow project conventions, defaulting to Mermaid. For a full design include each applicable view.

- **Architecture** shows component responsibilities, boundaries, dependencies, external systems and data stores.
- **Flowchart** follows the trigger through decisions, failure paths and outcomes.
- **Sequence** shows who calls whom, in what order, including async work, transaction boundaries and retries where relevant.

## Core models

Identify the models that enforce the business rules. Describe responsibilities, meaningful attributes, relationships, state transitions and invariants. Diagram complex relationships. Show how models map to storage without assuming one table per model.

## Tables and fields

Start with each table's purpose, model and action. Verify existing definitions against available schemas or migrations. Distinguish proposed values from facts and mark gaps for verification.

| Action | Fields to show |
| --- | --- |
| Create | All proposed fields |
| Modify | All fields, marking additions, removals and before/after values |
| Reuse | Fields and constraints the operation relies on |
| Drop | All original fields, data destination and impact |

For each table, give one row per field with name, type, nullability, default, keys or constraints, business meaning and any change. Describe composite indexes, table relationships, migration and compatibility where relevant.

Close with consequential trade-offs, risks and open decisions. Ask the user to confirm the table and field lists together before dependent implementation. Identify unresolved choices explicitly.
