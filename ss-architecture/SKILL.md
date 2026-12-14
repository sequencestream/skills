---
name: ss-architecture
description: Designs or reviews software boundaries, contracts and evolution paths. Use for architecture trade-offs, coupling, extensibility or overengineering. Skip routine coding, product requirements and documentation formatting.
---

# Architecture design and review

For design and review requests, give architectural advice in chat. Leave files unchanged unless edits are explicitly requested.

Recommend the simplest structure that preserves required behavior and keeps likely changes local. Keeping the current design is a valid outcome.

## Ground the decision

Separate required behavior from proposed solutions and hypothetical needs. Treat a proposed mechanism as an option unless explicitly mandated. Use available requirements, prior decisions and relevant code or tests. Distinguish observations from assumptions. Ask only when a missing fact prevents a useful recommendation. Otherwise explain how the answer depends on it.

For a review, trace a representative operation from entry to effect. Locate the owner of each important rule and state transition. For each material finding, connect a source (path, proposal section or supplied fact) to a triggering condition and its consequence. Prioritize by impact. If evidence is missing, state what to inspect before treating a risk as a defect. If no material issue is supported, say so and name any unverified assumptions.

For a new design, sketch the smallest end-to-end path that works. Name responsibilities, dependency direction, data ownership and the contract callers rely on. Show a failure path where it affects the design. Add a diagram only if it clarifies a relationship.

## Compare designs

Compare credible options against the same operation and constraints. Start with the current design or a direct implementation. Use the relevant tests below without forcing three separate verdicts.

- **Extensibility — rehearse a change.** Pick a likely variation grounded in a requirement or recurring change. Walk through which rules, callers, schemas, tests and deployments would change and which stay stable. Place a boundary where it contains that variation. With only speculative demand, identify a reversible extraction point and defer the machinery. If the concern is traffic growth, examine workload, bottlenecks and measurable limits separately. Label unmeasured capacity claims as hypotheses.
- **Simplicity — remove something.** Mentally delete a layer, configuration axis, queue or other moving part. Trace where its obligations go. Recommend removal if the behavior survives and the whole system becomes easier to understand. Keep it if deletion scatters a rule, exposes failure handling to callers or breaks a required guarantee. Include coordination, migration and operating costs.
- **Elegance — explain the rule once.** State the domain invariant in ordinary language and point to where it is enforced. Look for caller-specific flags, order-dependent calls, duplicated decisions or impossible states. Try a smaller contract that hides those details. Where state can change between a check and its effect, trace a concurrent update or retry. Identify what enforces the rule at the point of change. A shared helper alone cannot guarantee atomicity. Preserve separate concepts when similar-looking operations have different rules.

When the tests disagree, eliminate options that violate a hard constraint. Compare the remaining cost today with the pain avoided in the credible change. Prefer the easier-to-reverse choice when evidence is weak. Avoid aggregate taste scores and pattern-based verdicts.

## Communicate the decision

Open with the specific design choice and the fact that decides it. For a contested choice, show the strongest alternative, its advantage and why it loses here. Name the cost accepted and the observable condition that would reopen the decision. Give a concrete check and the outcome that would disprove the recommendation. Distinguish proposed checks from observed results. For a live migration, cover old and new clients coexisting, rollout order and recovery after new data has been written.

Answer in the requested language and format. For a focused question, one paragraph can cover the decision, trade-off and verification.
