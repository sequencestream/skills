# Review criteria

| Dimension | Question |
|---|---|
| Purpose | Does the skill own a distinct task with a clear outcome? |
| Routing | Can the description distinguish intended requests from nearby tasks? |
| Necessity | What decision, private fact or known failure justifies each instruction? |
| Brevity | Can tutorials, duplicate rules, fixed rituals or unused templates go? |
| Reliability | Are contracts, permissions, recovery paths and verification preserved? |
| Effectiveness | Does the skill improve representative outcomes over the baseline? |

Check YAML, a lowercase hyphenated name matching the directory (letters and digits allowed, 1–64 characters), and a nonempty description up to 1024 characters. Resolve bundled references relative to the skill. Runtime output files need not exist yet.

For uncertain cuts compare equivalent tasks with no skill, the original and the candidate on the same model. Check correctness, interruptions, files and tool use. Label untested assumptions. A newer model alone does not justify removing safeguards.
