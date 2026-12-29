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
        self.assertIn(f"What's changed in {versions[0]}", (ROOT / "README.md").read_text())

    def test_packages(self):
        index = (ROOT / "README.md").read_text()
        for folder in ROOT.glob("ss-*/"):
            with self.subTest(skill=folder.name):
                text = read(folder.name)
                start, header, body = text.split("---\n", 2)
                self.assertEqual(start, "")
                metadata = yaml.safe_load(header)
                self.assertEqual(metadata["name"], folder.name)
                self.assertNotIn("metadata", metadata)
                self.assertNotIn("version", metadata)
                self.assertRegex(folder.name, r"^[a-z0-9-]{1,64}$")
                self.assertTrue(0 < len(metadata["description"].strip()) <= 1024)
                self.assertIn(f"](./{folder.name})", index)
                self.assertTrue((folder / "README.md").is_file())
                refs = set(re.findall(r"references/[\w.-]+\.md", body))
                self.assertEqual(refs, {str(p.relative_to(folder))
                                        for p in folder.glob("references/*.md")})

    def test_handoff(self):
        for skill in ("ss-prd", "ss-sdd"):
            self.assertIn("`requirement-raw.md`", read(skill))
            self.assertIn("`requirement.md`", read(skill))
        self.assertIn("never overwrite", read("ss-sdd").lower())
        for name in ("spec.md", "plan.md", "state.md"):
            self.assertIn(f"`{name}`", read("ss-sdd"))

    def test_standalone_links(self):
        for path in ROOT.glob("ss-*/**/*.md"):
            folder = ROOT / path.relative_to(ROOT).parts[0]
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if "://" in link or link.startswith("#"):
                    continue
                target = (path.parent / link.split("#")[0]).resolve()
                self.assertTrue(target.is_relative_to(folder) and target.is_file(), (path, link))

    def test_minimal_docs(self):
        entry = read("ss-project-doc")
        self.assertIn("README.md", entry)
        self.assertRegex(entry, r"(?i)audit.*read-only")
        self.assertRegex(entry, r"(?i)explicit approval before writing an ADR")
        self.assertIn("stakeholder sign-off", entry)

    def test_comment_exceptions(self):
        entry = read("ss-sdd")
        self.assertIn("no comments", entry)
        self.assertIn("external references", entry)
        self.assertIn("tool directives", entry)

    def test_review_scope(self):
        entry = read("ss-skill-improver")
        self.assertIn("explicitly approved", entry)
        self.assertIn("only on request", entry)
        self.assertIn("bundled paths", entry)

    def test_skill_prompts(self):
        for path in ROOT.glob("ss-*/SKILL.md"):
            with self.subTest(skill=path.parent.name):
                self.check_prompts(path.parent.name)

    def check_prompts(self, skill):
        command = [sys.executable, "evals/probe.py", "--model", "echo",
                   "--responses-for", skill, "--", sys.executable,
                   "-u", "-c", "import sys\nfor line in sys.stdin: sys.stdout.write(line)"]
        with (ROOT / "evals/cases.csv").open() as source:
            scenarios = {c["id"]: c["scenario"] for c in csv.DictReader(source)
                         if c["skill"] == skill}
        for revision in ("none", "working"):
            result = subprocess.run(command[:2] + ["--revision", revision] + command[2:],
                                    cwd=ROOT, text=True, capture_output=True, check=True,
                                    timeout=15)
            rows = [json.loads(line) for line in result.stdout.splitlines()]
            self.assertEqual([r["case"] for r in rows], list(scenarios))
            entry = read(skill) if revision == "working" else ""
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
        self.assertEqual({c["expected"] for c in cases if c["skill"] == "ss-sdd"},
                         {"execute", "pause", "answer"})
        for skill in ("ss-prd", "ss-project-doc", "ss-skill-improver"):
            self.assertEqual({c["expected"] for c in cases if c["skill"] == skill},
                             {"execute", "pause", "answer"})
        for case in cases:
            self.assertIn(case["expected"], ("execute", "pause", "answer"))
            self.assertTrue(case["observable"] and case["scenario"])
            self.assertNotIn(None, case)


if __name__ == "__main__":
    unittest.main()
