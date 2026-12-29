# SequenceStream Skills

Six independent skills for product design, software delivery and review.

- [ss-prd](./ss-prd) — Design product behavior, update a PRD and preserve a change record.
- [ss-project-doc](./ss-project-doc) — Maintain durable project knowledge with the fewest useful files.
- [ss-sdd](./ss-sdd) — Implement and verify changes, including PRD handoffs and resumed sessions.
- [ss-architecture](./ss-architecture) — Review boundaries and design choices against concrete changes.
- [ss-human-read](./ss-human-read) — Make summaries, comparisons and process explanations easy to skim.
- [ss-skill-improver](./ss-skill-improver) — Audit an existing skill and revise only explicitly approved findings.

## What's changed in 2.0.0

Small projects can use one README. Existing documentation stays in place. PRDs update only affected topics. Hand the same change directory from `ss-prd` to `ss-sdd` to preserve both requirement files. Routine fixes need no extra records. Code comments are reserved for information the code cannot convey or required directives.

## Install all skills

The `skills@sequencestream` plugin bundles all skills listed above. Choose your client and run the commands in a terminal. Register the marketplace once per client.

### Claude Code

```sh
claude plugin marketplace add sequencestream/skills
claude plugin install skills@sequencestream
claude plugin details skills@sequencestream
```

Start a new session and try `/skills:ss-prd`.

### Codex

```sh
codex plugin marketplace add sequencestream/skills
codex plugin add skills@sequencestream
codex plugin list --marketplace sequencestream
```

Start a new session and select `skills:ss-prd` from the skills menu. Restart the desktop app if it was already running.

### Local checkout

To test an unpublished version, run the commands from the repository root and replace `sequencestream/skills` in the first command with `"$PWD"`. The plugin source is the entire checkout. Use a clean checkout to keep unrelated local files out of the plugin cache.

## Install one skill

Replace `ss-prd` with any name above. Avoid installing the same skill twice.

```sh
skilladmin install https://github.com/sequencestream/skills/ss-prd
```

## Test and package

Keep the top-level skill directories and both plugin manifests in sync, including the shared version. Run [regression checks](evals/README.md) with Python 3.10+ and PyYAML 6.

```sh
make test
claude plugin validate .
make package
(cd dist && shasum -a 256 -c *.zip.sha256)
```

Packaging requires Git, Make and Python 3.8+. Commit changes first. The build reads `HEAD` and writes a ZIP and checksum under `dist/`. It generates `metadata.version` from the shared plugin version for every archived skill. Omit that block in source files.

Use `make package REV=<commit> DIST=build VERSION=<bundle-version>` to select a revision, output directory and bundle version. The override leaves skill versions unchanged. `make clean DIST=build` removes release archives and checksums there.
