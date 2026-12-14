# Approved edits

Apply **only bucket B** to the draft. Preserve:

- Everything called out in bucket A — do not refactor strengths.
- The skill's stated purpose. Improving ≠ expanding scope.
- The original language — if the source is Chinese, write the revision in Chinese.
- The original tone where it works.

For skills with executable code, also enforce: scripts handle errors rather than punt, no unjustified magic numbers, dependencies listed and verified.

**Simplification pass (Row #21).** When a bucket-B item targets expression economy, trim slack at the sentence level only: cut filler words, swap big words for small (utilize→use, in order to→to), de-nominalize (provide validation→validate), prefer active imperative, drop prepositional chains and throat-clearing intros. Guardrail: simplification touches wording, never meaning. Do not drop constraints, threshold values, mandatory/optional labels, or failure-handling. Ask of each cut word, "does the instruction change if this is gone?" — if yes, keep it.

For row 22, remove only approved redundancy. Recheck that required outcomes and fallback behavior survive.
Use a targeted edit where possible. For one or two failures, show a focused diff. Preserve the author's voice. After verification, summarize the edits.

```
Updated <path>: applied <n> must-fix items (rows: <comma-separated row numbers>). <m> optional items listed but not applied.
```

**Never auto-apply bucket C.** Items in C are signals, not directives — leave them to the user.

### Verify

Re-read the file. Confirm: YAML parses, `name` and `description` are present and within limits, all referenced paths exist. If verification fails, fix and re-write before reporting done.
