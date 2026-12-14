# SequenceStream Skills

A collection of Agent skills for development.

## Install all skills

The `skills@sequencestream` plugin bundles all seven skills. Choose your client and run the commands in a terminal. Register the marketplace once per client.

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
| [ss-sdd](./ss-sdd) | Coding with a human implementation checkpoint and evidence-based validation. | `skilladmin install https://github.com/sequencestream/skills/ss-sdd` |
| [ss-sdd-auto](./ss-sdd-auto) | Runs authorized coding tasks autonomously with risk checks. | `skilladmin install https://github.com/sequencestream/skills/ss-sdd-auto` |
| [ss-prd](./ss-prd) | Product design skill — designs around system roles & responsibilities, dictionaries, models & attributes, states & transitions, processes & rules, applications, and page structures. No code involved. | `skilladmin install https://github.com/sequencestream/skills/ss-prd` |
| [ss-architecture](./ss-architecture) | Designs and reviews software architecture for extensibility, simplicity and elegance using concrete change scenarios. | `skilladmin install https://github.com/sequencestream/skills/ss-architecture` |
| [ss-specflow](./ss-specflow) | Delivers requirements with risk-based review, tests, documentation and session recovery. | `skilladmin install https://github.com/sequencestream/skills/ss-specflow` |

See each skill's `README.md` and `SKILL.md` for full details.

## Choosing a workflow

Use `ss-prd` for product decisions, `ss-architecture` for structural decisions and `ss-project-doc` for durable project knowledge. For implementation, choose one entry point. Use `ss-sdd` for approval-led work, `ss-sdd-auto` for authorized autonomous changes, or `ss-specflow` for structured delivery and session recovery.

To hand off from PRD, pass the change directory to Specflow. Keep verbatim `requirement-raw.md` and structured `requirement.md` intact. Specflow owns `spec.md`, optional `plan.md` and the full-session `state.md`. Existing raw-only `requirement.md` sessions remain readable.

Each skill installs on its own. Edit shared SDD rules in `ss-sdd/SKILL.md` and run `python3 scripts/sync_sdd.py` to refresh the autonomous copy. Edit each command's policy above the shared section.

See [regression checks](evals/README.md) for package validation and model comparisons.

## Maintaining the plugin

Keep each skill in its existing top-level directory. Add new skill paths to the `skills` arrays in [.claude-plugin/plugin.json](.claude-plugin/plugin.json) and [.codex-plugin/plugin.json](.codex-plugin/plugin.json). Bump both versions together for each release. Run `python3 evals/test_contracts.py` and `claude plugin validate .` before publishing.
