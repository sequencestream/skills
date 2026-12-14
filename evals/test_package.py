"""Integration checks for the release archive."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile


class Release(unittest.TestCase):
    def test_package(self):
        commit = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        with tempfile.TemporaryDirectory() as tmp:
            cmd = [sys.executable, "scripts/package_skills.py", "--rev", commit,
                   "--out", tmp, "--version", "test"]
            subprocess.check_call(cmd)
            archive = Path(tmp) / "sequencestream-test.zip"
            original = archive.read_bytes()
            digest = hashlib.sha256(original).hexdigest()
            self.assertEqual(archive.with_suffix(".zip.sha256").read_text(),
                             f"{digest}  {archive.name}\n")
            with zipfile.ZipFile(archive) as z:
                manifest = json.loads(z.read("manifest.json"))
                self.assertEqual(manifest["source"]["commit"], commit)
                self.assertEqual(manifest["version"], "test")
                paths = subprocess.check_output(
                    ["git", "ls-tree", "-r", "--name-only", "-z", commit]
                ).decode().split("\0")
                expected = {"skills/" + p for p in paths if p.startswith("ss-")}
                self.assertEqual(set(z.namelist()), expected | {"manifest.json"})
                self.assertEqual({s["path"] + "SKILL.md" for s in manifest["skills"]},
                                 {p for p in expected if p.endswith("/SKILL.md")})
            subprocess.check_call(cmd)
            self.assertEqual(archive.read_bytes(), original)
