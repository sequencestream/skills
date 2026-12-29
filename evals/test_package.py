import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile


class Release(unittest.TestCase):
    def test_package(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
            for client in ("claude", "codex"):
                folder = repo / f".{client}-plugin"
                folder.mkdir()
                shutil.copy(root / folder.name / "plugin.json", folder)
            plugin = json.loads((repo / ".codex-plugin/plugin.json").read_text())
            for path in plugin["skills"]:
                shutil.copytree(root / path, repo / path)
            subprocess.run(["git", "add", "."], cwd=repo, check=True)
            subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                            "commit", "--no-gpg-sign", "-qm", "fixture"], cwd=repo, check=True)
            commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip()
            cmd = [sys.executable, str(root / "scripts/package_skills.py"),
                   "--rev", commit, "--out", tmp, "--version", "test"]
            subprocess.check_call(cmd, cwd=repo)
            archive = Path(tmp) / "sequencestream-test.zip"
            original = archive.read_bytes()
            digest = hashlib.sha256(original).hexdigest()
            self.assertEqual(archive.with_suffix(".zip.sha256").read_text(),
                             f"{digest}  {archive.name}\n")
            with zipfile.ZipFile(archive) as z:
                manifest = json.loads(z.read("manifest.json"))
                self.assertEqual(manifest["source"]["commit"], commit)
                self.assertEqual(manifest["version"], "test")
                for skill in manifest["skills"]:
                    front = z.read(skill["path"] + "SKILL.md").decode().split("\n---\n", 1)[0]
                    self.assertIn("name: " + skill["name"], front.splitlines())
                    self.assertEqual(skill["version"], plugin["version"])
                    self.assertEqual(skill["version"], skill["pluginVersion"])
                    self.assertIn('\nmetadata:\n  version: "' + skill["version"] + '"', front)
                paths = subprocess.check_output(
                    ["git", "ls-tree", "-r", "--name-only", "-z", commit], cwd=repo
                ).decode().split("\0")
                expected = {"skills/" + p for p in paths if p.startswith("ss-")}
                self.assertEqual(set(z.namelist()), expected | {"manifest.json"})
                self.assertEqual({s["path"] + "SKILL.md" for s in manifest["skills"]},
                                 {p for p in expected if p.endswith("/SKILL.md")})
            subprocess.check_call(cmd, cwd=repo)
            self.assertEqual(archive.read_bytes(), original)
