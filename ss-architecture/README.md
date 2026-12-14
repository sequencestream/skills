# ss-architecture

Use this skill to decide where a responsibility belongs, what should be easy to change and which complexity earns its place. It works independently with a problem statement, a proposal or an existing repository.

A review can conclude that the existing design is sound. Expect a recommendation tied to the evidence, the downside accepted and a check that could change the decision. A review alone leaves files untouched.

## Install

```sh
skilladmin install https://github.com/sequencestream/skills/ss-architecture
```

## Examples

```text
/ss-architecture Review our checkout path. Why does adding a payment provider change five callers?
/ss-architecture Three callers duplicate order cancellation rules. How can we simplify the contract?
```

### A decision that changes with the evidence

One team ships CSV exports with the application. Keep CSV encoding local to the exporter. Give callers one operation to request a report. A dynamic registry would add discovery and lifecycle management without removing a current obligation. If XLSX arrives, check whether both formats share the same report data and differ only in encoding before extracting a common interface.

Now suppose partners must deploy their own formats independently and their code must run outside the application process. A separate renderer behind a versioned contract earns its cost. The application still owns access checks and data selection. Verify that upgrading a renderer requires no application release and that a renderer crash leaves the application available. An in-process registry would fail the isolation requirement.

### Review example

Two callers read a booking, check cancellation eligibility and then write the new status. A confirmation can win between the read and write. Moving both checks into one function still permits a stale write. Enforce eligibility when the booking changes, for example with a conditional update that rejects a stale version. To test it, confirm the booking after the cancellation read and before its write. The cancellation must fail without undoing confirmation. If the existing write already guarantees this, verify its conflict handling before recommending a redesign.

See the [evaluation scenarios](../evals/cases.csv).
