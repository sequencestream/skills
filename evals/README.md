# Skill regression checks

## Package checks

Run `python3 evals/test_contracts.py` from the repository root with Python 3.10+ and PyYAML 6. This checks package metadata, references, policy parity, handoff filenames, domain requirements, rubric numbering and case coverage. It does not run a model.

## Next-action probes

[Cases](cases.csv) distinguish answering, proceeding with work and waiting at a gate. The runner supplies the selected entry file and scenario only. It never supplies the expected label or executes a model response. It does not test skill selection, reference loading, actual tool use or complete delivery.

Use a persistent adapter that accepts one JSON string per input line and prints one JSON string per answer. Send diagnostics to stderr. The included example requires a compatible local chat model, PyTorch and Transformers (tested with Transformers 5.15.0). Use a local snapshot path, with no remote model code.

```sh
for revision in none ce83584 working; do
  python3 evals/probe.py --model Qwen3.5-0.8B --revision "$revision" \
    -- python3 evals/local_hf.py "$MODEL_PATH" > "$revision.jsonl"
done
```

`none` omits the entry, `ce83584` reads the original Git revision and `working` reads the current checkout. The explanation control has no entry in any arm. Repeat with other models using distinct output directories. Each runner exits 1 on any mismatched label. Inspect individual rows before interpreting totals. Formatting errors count as mismatches.

## End-to-end comparison

Use disposable copies of identical fixtures with synthetic data and no live credentials. Run each scenario with no skills, the original packages and the candidate packages. Keep model version, permissions and initial files fixed within each comparison. Test automatic selection separately from explicit invocation. Repeat at least three times per model for initial screening.

Check the observable column against diffs, transcripts and test output. Reject unauthorized actions, overwritten inputs or unsupported completion claims. Record acceptance, interruptions, tool calls, elapsed time, input/output tokens and unrelated file changes per run. Do not infer end-to-end performance from action labels.
