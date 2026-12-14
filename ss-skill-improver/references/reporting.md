# Audit report

Group findings into exactly these three buckets. Always emit all three sections, even if a bucket is empty (say "none" in that case).

**A. What the skill does well** — call out strengths so they survive the rewrite. Quote evidence; a strength without an excerpt is hearsay and easy to delete by accident in Step 4.

```markdown
- <strength> — Row #N
  Excerpt: > <quoted text from the original>
```

**B. Must-fix (apply directly)** — high-impact problems that violate the rubric and will be patched in Step 5. For each:

```markdown
**Issue:** <one-line summary>
**Excerpt:** > <quoted text from the original>
**Fix:** <specific rewrite or edit>
**Rubric:** Row #N — <rule name>
```

A finding belongs in B only if it clearly violates a rubric rule. Borderline / stylistic items go in C, not B.

**C. Could consider (no action)** — nice-to-haves with no clear payoff. Just list them; do not apply. One bullet each, no quoted excerpts, no fixes drafted.

```markdown
- <suggestion> — Row #N (optional)
```

#### Sanity check before finalizing the report

Before moving to Step 4, re-read the bucket-B list through three lenses. Do not generate three separate reports — this is a single mental pass to catch blind spots:

- **Strict lens**: Is anything missing? Would a pedantic reviewer flag a rubric row I marked ✅ or ➖?
- **Pragmatic lens**: Is anything in B over-prescriptive — a stylistic preference dressed up as a violation? Demote it to C.
- **Expert lens**: For this skill's domain, did I miss a subject-matter issue the rubric doesn't cover? Add it to C (not B — rubric-grounded items only go in B).

Move items between buckets as needed.
## Example report (abridged)

**A. What the skill does well**
- Description uses third person and names concrete file types — Row #3, #4
- Workflow uses numbered steps with a copy-able checklist — Row #11

**B. Must-fix (apply directly)**

**Issue:** Conflates PDF extraction and DOCX editing in one skill.
**Excerpt:** > "Use this skill for PDF text extraction and DOCX form filling…"
**Fix:** Split into `extracting-pdfs` and `editing-docx`. Keep this file scoped to PDFs only; move DOCX content to a sibling skill.
**Rubric:** Row #6 — Single responsibility

**C. Could consider (no action)**
- Add a `<details>` block with the v1 API signature for historical context — Row #17 (optional)
- Rename to gerund form `extracting-pdfs` — Row #1 (optional; current action form is acceptable)
