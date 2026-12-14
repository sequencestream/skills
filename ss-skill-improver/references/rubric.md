# Audit criteria

Fill in ✅ / ⚠️ / ❌ / ➖ + a one-sentence reason for each row. Use ➖ (N/A) when a row genuinely doesn't apply to this skill — e.g., Row #14 Safety on a pure read-only skill, Row #20 Common Pitfalls on a brand-new skill with no usage history yet, Row #15 References on a single-file skill with no linked docs. N/A rows never produce must-fix items; do not stretch a rule to fit when it doesn't.

| # | Dimension | Rule |
|---|---|---|
| 1 | **Name** | ≤64 chars; lowercase letters, digits, hyphens only; no "anthropic"/"claude"; gerund or action form preferred |
| 2 | **Description size** | Non-empty; ≤1024 chars; no XML tags |
| 3 | **Description voice** | Third person — never "I can…" or "You can…" |
| 4 | **Description specificity** | Names the activity AND concrete trigger phrases / file types / scenarios |
| 5 | **Skip clause** | Tells Agent when NOT to fire (so it doesn't fight adjacent skills) |
| 6 | **Single responsibility** | One job, not a kitchen-sink mega-skill |
| 7 | **Concise body** | ≤500 lines; nothing that explains what Agent already knows |
| 8 | **Consistent terminology** | One term per concept throughout (not "field/box/control" mixed) |
| 9 | **Concrete examples** | Use concrete input/output for ambiguous decisions. Mark familiar tasks N/A. |
| 10 | **Degrees of freedom** | Prescriptive for fragile ops, flexible for open-ended ones |
| 11 | **Workflow clarity** | Multi-step tasks use numbered steps or checklists; mandatory vs. optional labeled |
| 12 | **Feedback loops** | Quality-critical operations include validate → fix → repeat |
| 13 | **Failure modes** | States what to do when prerequisites are missing or a step fails |
| 14 | **Safety** | Destructive / irreversible actions gated by confirmation or `--dry-run` |
| 15 | **References one level deep** | Files linked from SKILL.md directly — no chains `a.md` → `b.md` → `c.md` |
| 16 | **Forward slashes** | All paths use `/`, never `\` |
| 17 | **No time-sensitive content** | No "before/after <date>" — legacy info moved to a collapsed block |
| 18 | **No option dumps** | Picks one default + escape hatch; doesn't list five libraries |
| 19 | **File hygiene** | All referenced files exist; YAML parses; required keys present |
| 20 | **Common Pitfalls** | Has a section capturing real mistakes Agent makes with this skill |
| 21 | **Expression economy** | Sentence-level prose carries no slack: no filler (just/very/really), no needless nominalization (make a decision→decide), instructions use active imperative, no big word where a small one fits (utilize→use), prepositional chains and throat-clearing trimmed. Token cost compounds per invocation. |
| 22 | **Unnecessary scaffolding** | What missing fact, decision or observed failure does this instruction address? |

## Testing the value of instructions

Check for eight common sources of overhead:

- Tutorials for familiar tasks that contain no local knowledge.
- Mandated reasoning rituals instead of observable results.
- Repeated emphasis or persuasion.
- Fixed tool sequences or repeated permission requests for authorized work.
- Duplicate rules, including host rules only if guaranteed across supported hosts.
- Examples that add no new boundary or exception.
- Blanket reading, testing or delegation independent of risk.
- Broad triggers and patches for unconfirmed historical behavior.

Preserve domain knowledge, user preferences, output contracts, thresholds, permissions, recovery paths and checks for known failures.
For each candidate, identify the affected decision and why the task contract would survive the edit.
Classify proven duplication or contradicting instructions as B. Keep behavior changes without evidence in C.
Where representative cases exist, compare unaided, original and revised behavior on the same model and inputs.
Report actual outcomes, errors, authorization handling and costs separately from predictions. A newer model name alone proves nothing.

## Common pitfalls

- Auto-rewriting and silently dropping a section the user added on purpose — read the body carefully before deleting.
- Flagging "consistent terminology" on intentional aliases (e.g., a glossary line) — check context before downgrading.
- Translating a Chinese skill into English because rubric examples are English — language is preserved.
- Adding a "Common Pitfalls" section that's empty or speculative — only add real ones; otherwise leave it out.
- Treating gerund form as mandatory — action-oriented and noun-phrase names are also acceptable per Anthropic's docs.
- Inflating the description with feature lists — discovery hinges on trigger phrases, not completeness.
- Over-simplifying in the name of Row #21 — rewriting a precise instruction (a threshold, a mandatory/optional label, a failure path) into a smooth-but-vague sentence. Expression economy trims wording, never semantics.
