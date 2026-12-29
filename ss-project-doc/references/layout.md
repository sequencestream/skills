# Project layout

Follow existing paths first. For new documentation, split a topic out of the README when it has a distinct audience or changes independently.

| Need | Default location |
|---|---|
| Setup, usage and project purpose | `README.md` |
| System boundaries, dependencies and failure behavior | `doc/architecture.md` |
| Stable domain rules, ownership and state transitions | `doc/domains/<domain>.md` |
| Terms shared across domains | `doc/glossary.md` |
| Published API without an existing specification | `doc/api/<name>-api.yaml` for OpenAPI 3.x |

Keep business meaning, design rationale and model semantics together unless independent maintenance warrants a split. Use stable rule IDs when other documents need to cite them. Reference existing schemas for field definitions.

Document cross-domain flows only when their ordering or failure behavior adds information. Keep feature acceptance criteria in the delivery record unless they become durable rules. Add indexes only when they help navigation.

For existing multi-file domains, update the relevant owner and check dependent contracts. A missing design file, model catalog or index alone is no defect.
