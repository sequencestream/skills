---
name: ss-architecture
description: Drafts technical designs and reviews software boundaries, data models, contracts and trade-offs. Skips routine coding, product drafting and document formatting.
---

# Architecture decisions

Advise in chat unless edits are requested. Trace a representative operation from entry to effect. Ground findings in supplied facts or code and identify unverified assumptions.

For a [technical design](references/technical-design.md), show applicable architecture, flow and sequence diagrams first, then the core models and their relationships. Keep focused advice proportional to the question.

When a design involves database tables, list each table and its fields for explicit user confirmation, including relevant fields on reused tables. Flag unknowns. Carry confirmed decisions forward and resubmit material changes with a diff.

Compare the current or simplest working design with credible alternatives under the same constraints. Use the questions that affect this choice.

- **Simplicity.** Remove a layer mentally. Where do its guarantees and operating costs go?
- **Extensibility.** Rehearse a likely change across callers, schemas, tests and releases. Defer speculative machinery. For traffic growth, name the bottleneck and a measurement that could change the decision.
- **Ownership.** Can one owner enforce each invariant where state changes? Check concurrent updates, retries and failures. Distinguish caller checks from atomic enforcement and missing evidence from a defect.
- **Reversibility.** For live migrations, trace old and new clients through rollout, old writes and rollback after new data exists.

Lead with the choice and decisive evidence. Keeping the existing design is valid. Explain the trade-off and a concrete check that could overturn the recommendation.
