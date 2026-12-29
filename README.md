# SequenceStream Skills

A collection of Agent skills for development.

## Install all skills

The `skills@sequencestream` plugin bundles all skills listed below. Choose your client and run the commands in a terminal. Register the marketplace once per client.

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

Tested with Claude Code 2.1.287 and Codex CLI 0.172.0.

## Install individual skills

Use [skilladmin](https://github.com/sequencestream/skilladmin) for just the skills you need. Installing both the bundle and standalone copies can cause duplicate entries.

| Skill | Intro | Install |
|-------|-------|---------|
| [ss-skill-improver](./ss-skill-improver) | Audits and rewrites a skill's `SKILL.md` against a best-practices rubric; rewriting applies only after user approval. | `skilladmin install https://github.com/sequencestream/skills/ss-skill-improver` |
| [ss-project-doc](./ss-project-doc) | Defines and maintains project-level documentation in a structured, DDD-aligned `doc/` layout (domain/design/models/api, ADRs, glossary). | `skilladmin install https://github.com/sequencestream/skills/ss-project-doc` |
| [ss-sdd](./ss-sdd) | Implements and verifies changes, handles PRD handoffs and resumes delivery sessions. | `skilladmin install https://github.com/sequencestream/skills/ss-sdd` |
| [ss-human-read](./ss-human-read) | Leads with the answer, illustrates relationships with diagrams and summarizes comparisons in tables. | `skilladmin install https://github.com/sequencestream/skills/ss-human-read` |
| [ss-prd](./ss-prd) | Product design skill — designs around system roles & responsibilities, dictionaries, models & attributes, states & transitions, processes & rules, applications, and page structures. No code involved. | `skilladmin install https://github.com/sequencestream/skills/ss-prd` |
| [ss-architecture](./ss-architecture) | Designs and reviews software architecture for extensibility, simplicity and elegance using concrete change scenarios. | `skilladmin install https://github.com/sequencestream/skills/ss-architecture` |

See each skill's `README.md` and `SKILL.md` for full details.

## Choosing a workflow

Use `ss-prd` for product decisions, `ss-architecture` for structural decisions and `ss-project-doc` for durable project knowledge. Use `ss-sdd` for implementation, verification and delivery. Pass a change directory to continue a PRD handoff or resume a previous session. [Session files](./ss-sdd/README.md#handoff-and-recovery) are maintained as needed.

**SDD migration** — Replace `/ss-sdd-auto` and `/ss-specflow` with `/ss-sdd`. Implementation now proceeds within scope by default. See [migration notes](./ss-sdd/README.md#migration-from-110) for approval and documentation options.

See [regression checks](evals/README.md) for package validation and model comparisons.

## Package the skills

Run `make package` from the repository root with Git, Make and Python 3.8+.
The build reads the committed plugin manifests and skill directories at `HEAD`.
Commit any skill changes you want included first.

```sh
make package
(cd dist && shasum -a 256 -c *.zip.sha256)
make package REV=HEAD VERSION=1.0.0-rc1 DIST=build
```

The default output is `dist/sequencestream-<version>.zip` and its `.sha256` checksum.
The ZIP contains `manifest.json` and each registered skill under `skills/<name>/`.
The packager generates the `metadata` block in each archived `SKILL.md` and sets `metadata.version` to the shared plugin version. Leave this block out of source files. `VERSION` overrides only the bundle version.
Use `REV` to select a commit, tag or branch and `DIST` to change the output directory.
Run `make clean` with the same `DIST` to remove the release archives and checksums.

## Maintaining the plugin

Keep each skill in its existing top-level directory. Add new skill paths to the `skills` arrays in [.claude-plugin/plugin.json](.claude-plugin/plugin.json) and [.codex-plugin/plugin.json](.codex-plugin/plugin.json). Bump both versions together for each release. Run `python3 evals/test_contracts.py` and `claude plugin validate .` before publishing.
