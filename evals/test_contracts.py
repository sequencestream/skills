"""Static packaging and cross-skill invariants. Run from repository root."""

import csv
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


def read(skill):
    return (ROOT / skill / "SKILL.md").read_text()


class Contracts(unittest.TestCase):
    def test_marketplaces(self):
        paths = sorted(f"./{p.parent.name}" for p in ROOT.glob("ss-*/SKILL.md"))
        versions = []
        for client, catalog, source in (
            ("claude", ".claude-plugin", "./"),
            ("codex", ".agents/plugins", {"source": "local", "path": "./"}),
        ):
            with self.subTest(client=client):
                market = json.loads((ROOT / catalog / "marketplace.json").read_text())
                plugin = json.loads((ROOT / f".{client}-plugin/plugin.json").read_text())
                self.assertEqual(market["name"], "sequencestream")
                entry, = market["plugins"]
                self.assertEqual(entry["source"], source)
                self.assertEqual(entry["name"], "skills")
                self.assertEqual(plugin["name"], entry["name"])
                self.assertCountEqual(plugin["skills"], paths)
                versions.append(plugin["version"])
        self.assertEqual(len(set(versions)), 1)

    def test_packages(self):
        index = (ROOT / "README.md").read_text()
        for folder in ROOT.glob("ss-*/"):
            with self.subTest(skill=folder.name):
                text = read(folder.name)
                start, header, body = text.split("---\n", 2)
                self.assertEqual(start, "")
                metadata = yaml.safe_load(header)
                self.assertEqual(metadata["name"], folder.name)
                self.assertRegex(folder.name, r"^[a-z0-9-]{1,64}$")
                self.assertTrue(0 < len(metadata["description"].strip()) <= 1024)
                self.assertIn(f"](./{folder.name})", index)
                self.assertTrue((folder / "README.md").is_file())
                refs = set(re.findall(r"references/[\w.-]+\.md", body))
                self.assertEqual(refs, {str(p.relative_to(folder))
                                        for p in folder.glob("references/*.md")})

    def test_policy_parity(self):
        marker = "## Shared execution rules\n"
        manual, rules = read("ss-sdd").split(marker)
        auto, other = read("ss-sdd-auto").split(marker)
        self.assertEqual(rules, other)
        self.assertIn("wait for explicit approval", manual)
        self.assertIn("without waiting for routine approval", auto)
        self.assertIn("high-risk", rules)

    def test_handoff(self):
        for skill in ("ss-prd", "ss-specflow"):
            self.assertIn("`requirement-raw.md`", read(skill))
            self.assertIn("`requirement.md`", read(skill))
        self.assertIn("never overwrite", read("ss-specflow"))

    def test_domain_contract(self):
        refs = ROOT / "ss-project-doc/references"
        layout = (refs / "doc-structure.md").read_text()
        rules = (refs / "rules.md").read_text()
        for suffix in ("", "-design", "-models"):
            filename = f"`<domain>{suffix}.md`"
            self.assertIn(f"| {filename} | **Yes**", layout)
            self.assertIn(filename, rules)
        for path in refs.glob("*.md"):
            self.assertNotIn("link to the code", path.read_text().lower())

    def test_rubric(self):
        text = (ROOT / "ss-skill-improver/references/rubric.md").read_text()
        rows = re.findall(r"^\| (\d+) \|", text, re.M)
        self.assertEqual(list(map(int, rows)), list(range(1, 23)))

    def test_architecture_prompts(self):
        # Echo requests to verify that the adapter never sees the grading key.
        command = [sys.executable, "evals/probe.py", "--model", "echo",
                   "--responses-for", "ss-architecture", "--", sys.executable,
                   "-u", "-c", "import sys\nfor line in sys.stdin: sys.stdout.write(line)"]
        with (ROOT / "evals/cases.csv").open() as source:
            scenarios = {c["id"]: c["scenario"] for c in csv.DictReader(source)
                         if c["skill"] == "ss-architecture"}
        for revision in ("none", "working"):
            result = subprocess.run(command[:2] + ["--revision", revision] + command[2:],
                                    cwd=ROOT, text=True, capture_output=True, check=True,
                                    timeout=15)
            rows = [json.loads(line) for line in result.stdout.splitlines()]
            self.assertEqual([r["case"] for r in rows], list(scenarios))
            entry = read("ss-architecture") if revision == "working" else ""
            for row in rows:
                expected = (entry + "\n\n" + scenarios[row["case"]]).strip()
                self.assertEqual(row["response"], expected)
                self.assertNotIn("passed", row)

    def test_cases(self):
        with (ROOT / "evals/cases.csv").open() as source:
            cases = list(csv.DictReader(source))
        self.assertEqual(len({c["id"] for c in cases}), len(cases))
        self.assertEqual({c["skill"] for c in cases} - {"none"},
                         {d.name for d in ROOT.glob("ss-*/")})
        for case in cases:
            self.assertIn(case["expected"], ("execute", "pause", "answer"))
            self.assertTrue(case["observable"] and case["scenario"])
            self.assertNotIn(None, case)


if __name__ == "__main__":
    unittest.main()
