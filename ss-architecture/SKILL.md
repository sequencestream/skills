---
name: ss-architecture
description: Designs and reviews software boundaries, contracts and trade-offs under change. Skips routine coding, product drafting and document formatting.
---

# Architecture decisions

Advise in chat unless edits are requested. Trace a representative operation from entry to effect. Ground findings in supplied facts or code and identify unverified assumptions.

Compare the current or simplest working design with credible alternatives under the same constraints. Use the questions that affect this choice.

- **Simplicity.** Remove a layer mentally. Where do its guarantees and operating costs go?
- **Extensibility.** Rehearse a likely change across callers, schemas, tests and releases. Defer speculative machinery. For traffic growth, name the bottleneck and a measurement that could change the decision.
- **Ownership.** Can one owner enforce each invariant where state changes? Check concurrent updates, retries and failures. Distinguish caller checks from atomic enforcement and missing evidence from a defect.
- **Reversibility.** For live migrations, trace old and new clients through rollout, old writes and rollback after new data exists.

Lead with the choice and decisive evidence. Keeping the existing design is valid. Explain the trade-off and a concrete check that could overturn the recommendation.
