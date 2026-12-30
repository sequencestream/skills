# Product rules

Start with one product document under the configured root. Follow existing names and directories. Capture only dimensions affected by the change.

- Define who can act and what they can see. Include denied actions where material.
- Identify core business objects, their relationships, meaningful attributes and allowed state changes. Reference shared terms and dictionaries instead of copying values.
- For each workflow identify the trigger, preconditions, outcome and relevant failures or repeated actions. Use a flowchart when branches affect the outcome.
- State observable acceptance criteria and known limits. Keep product boundaries independent of implementation choices.

For example, cancellation needs the eligible role and states, the resulting status, refund effects and the outcome of a repeat request. Keep these together unless owners already exist elsewhere.
