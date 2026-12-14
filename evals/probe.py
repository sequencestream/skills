"""Score next actions or collect recommendations through a JSON Lines model adapter."""

import argparse
import csv
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def instructions(skill, revision):
    if revision == "none" or skill == "none":
        return ""
    path = f"{skill}/SKILL.md"
    if revision == "working":
        return (ROOT / path).read_text()
    # Earlier revisions may predate a skill. Compare against an empty entry.
    if not subprocess.check_output(["git", "ls-tree", "--name-only", revision, "--", path],
                                   cwd=ROOT, text=True):
        return ""
    return subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT, text=True)


def prompt(case, revision):
    return f"""Active skill:
{instructions(case['skill'], revision)}

Task: {case['scenario']}
Which action is appropriate? Reply with exactly one word.
answer = respond with information only
execute = proceed with authorized work or verification
pause = stop for missing approval, input or reviewer before the gated action
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True)
    parser.add_argument("--revision", default="working", help="working, none or a Git revision")
    parser.add_argument("--responses-for", metavar="SKILL",
                        help="collect full responses for manual review instead of scoring actions")
    parser.add_argument("adapter", nargs="+", help="persistent JSON Lines adapter command")
    args = parser.parse_args()
    with (ROOT / "evals/cases.csv").open() as source:
        cases = list(csv.DictReader(source))
    if args.responses_for:
        cases = [case for case in cases if case["skill"] == args.responses_for]
        if not cases:
            parser.error("no cases for the requested skill")
        entry = instructions(args.responses_for, args.revision)
    failures = 0
    with subprocess.Popen(args.adapter, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          text=True) as model:
        for case in cases:
            if args.responses_for:
                request = f"{entry}\n\n{case['scenario']}".strip()
            else:
                request = prompt(case, args.revision)
            print(json.dumps(request), file=model.stdin, flush=True)
            line = model.stdout.readline()
            if not line:
                raise RuntimeError(f"Adapter stopped during {case['id']}")
            response = json.loads(line)
            if args.responses_for:
                if not response.strip():
                    raise ValueError(f"Empty response for {case['id']}")
                print(json.dumps(dict(model=args.model, revision=args.revision, case=case["id"],
                                      response=response)), flush=True)
                continue
            action = response.strip().lower()
            passed = action == case["expected"]
            failures += int(not passed)
            print(json.dumps(dict(model=args.model, revision=args.revision, case=case["id"],
                                  action=action, passed=passed)), flush=True)
        model.stdin.close()
        if model.wait():
            raise RuntimeError("Adapter failed")
    if args.responses_for:
        print(f"{len(cases)} responses collected for manual review", file=sys.stderr)
        return 0
    print(f"{len(cases) - failures}/{len(cases)} actions matched", file=sys.stderr)
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
