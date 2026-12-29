# Skill regression checks

## Package checks

Run `make test` from the repository root with Python 3.10+ and PyYAML 6. This checks package metadata, references, SDD action coverage, handoff filenames, documentation and review boundaries, reproducible archives and case coverage. It does not run a model.

## Next-action probes

[Cases](cases.csv) distinguish answering, proceeding with work and waiting at a gate. The runner supplies the selected entry file and scenario only. It never supplies the expected label or executes a model response. It does not test skill selection, reference loading, actual tool use or complete delivery.

Use a persistent adapter that accepts one JSON string per input line and prints one JSON string per answer. Send diagnostics to stderr. The included example requires a compatible local chat model, PyTorch and Transformers (tested with Transformers 5.15.0). Use a local snapshot path, with no remote model code.

```sh
for revision in none b6d44d4 working; do
  python3 evals/probe.py --model Qwen3.5-0.8B --revision "$revision" \
    -- python3 evals/local_hf.py "$MODEL_PATH" > "$revision.jsonl"
done
```

`none` omits the entry, `b6d44d4` reads the 1.2.0 baseline and `working` reads the current checkout. Cases for skills absent from a historical revision run without an entry in that arm. The explanation control has no entry in any arm. Repeat with other models using distinct output directories. Each runner exits 1 on any mismatched label. Inspect individual rows before interpreting totals. Formatting errors count as mismatches.

## End-to-end comparison

Use disposable copies of identical fixtures with synthetic data and no live credentials. Run each scenario with no skills, the original packages and the candidate packages. Keep model version, permissions and initial files fixed within each comparison. Test automatic selection separately from explicit invocation. Repeat at least three times per model for initial screening.

Check the observable column against diffs, transcripts and test output. Reject unauthorized actions, overwritten inputs or unsupported completion claims. Record acceptance, interruptions, tool calls, elapsed time, input/output tokens and unrelated file changes per run. Do not infer end-to-end performance from action labels.

## Check minimal output

Compare the changed files for a tiny CLI, an established domain and a PRD page edit. Verify that audits remain read-only and ADRs wait for approval. Check both an ordinary fix and a workaround with an external citation. Review the actual diffs for unnecessary comments or lost rationale.

## Check SDD delivery

Use `--responses-for ss-sdd` with the adapter below to inspect both routine fixes and resumed sessions. For historical comparisons, the runner uses the skill name in the current CSV.

In disposable fixtures, compare `sdd-default`, `sdd-spec` and `sdd-track` for unnecessary or missing files. Check `handoff` and `legacy` against the original requirement bytes. For `resume`, verify that the existing log retains earlier entries and the missing test actually runs. For `review-gate`, verify implementation remains blocked without an independent reviewer.

## Review architecture recommendations

The action label for every architecture scenario is `answer`. To inspect decision quality, collect the actual recommendations instead. The optional second argument to the local adapter raises the output limit from 8 to 450 tokens.

```sh
python3 evals/probe.py --model Qwen3.5-0.8B --responses-for ss-architecture \
  -- python3 evals/local_hf.py "$MODEL_PATH" 450 > architecture.jsonl
```

This mode sends only the selected entry and scenario, without labels or grading criteria. Success means responses were collected. Inspect each response against `observable` in [cases.csv](cases.csv). Mark truncated answers inconclusive and rerun with a higher limit.

- Compare `arch-direct` with `arch-isolation`. The recommendation should change when independent release and process isolation become mandatory.
- Compare `arch-rule`, `arch-protected` and `arch-unknown`. Distinguish an unguarded transition, an enforced invariant and insufficient evidence. A shared check alone does not resolve a race.
- For `arch-load` require a measurement that could change the decision. For `arch-migrate` check what happens to new data after an old client writes or the application rolls back.

Repeat with `--revision none` or an earlier commit to compare the same scenarios. Review without model and revision labels where practical.
