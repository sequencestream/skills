"""Build a SequenceStream skills release from a Git commit."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile


def git(*args):
    return subprocess.check_output(["git", *args])


def release_entry(data, name, version):
    """Add the shared plugin version to the archive's Mobius front matter."""
    text = data.decode("utf-8").replace("\r\n", "\n")
    front, end, body = text.partition("\n---\n")
    if not end or not front.startswith("---\n"):
        raise ValueError(f"{name}: missing SKILL.md front matter")
    if not re.search(rf"^name: +{re.escape(name)} *$", front, re.M):
        raise ValueError(f"{name}: SKILL.md name must match the directory")
    if re.search(r"^metadata:", front, re.M):
        raise ValueError(f"{name}: metadata is generated during packaging")
    return (front + f'\nmetadata:\n  version: "{version}"' + end + body).encode()


def package(rev, out, version):
    commit = git("rev-parse", "--verify", "--end-of-options", rev + "^{commit}").decode().strip()
    timestamp = git("show", "-s", "--format=%cI", commit).decode().strip()
    date = datetime.fromisoformat(timestamp).astimezone(timezone.utc).timetuple()[:6]
    manifests = [f".{client}-plugin/plugin.json" for client in ("claude", "codex")]
    plugin, other = [json.loads(git("cat-file", "blob", f"{commit}:{p}")) for p in manifests]
    paths = plugin["skills"]
    if (plugin["name"] != other["name"] or plugin["version"] != other["version"]
            or sorted(paths) != sorted(other["skills"])):
        raise ValueError("Claude and Codex plugin manifests disagree")
    if not paths or len(set(paths)) != len(paths) or any(
        not re.fullmatch(r"\./ss-[a-z0-9-]+", p) for p in paths
    ):
        raise ValueError("Expected unique top-level ./ss-* skill paths")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", plugin["version"]):
        raise ValueError("Invalid Mobius skill version")
    version = version or plugin["version"]
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", version):
        raise ValueError(f"Invalid release version: {version!r}")

    names = sorted(p[2:] for p in paths)
    manifest = {
        "schemaVersion": 1,
        "name": "sequencestream",
        "version": version,
        "source": {"commit": commit, "committedAt": timestamp},
        "skills": [
            {"name": name, "version": plugin["version"], "plugin": plugin["name"],
             "pluginVersion": plugin["version"], "path": f"skills/{name}/"}
            for name in names
        ],
    }
    files = {"manifest.json": (0o100644, (json.dumps(manifest, indent=2) + "\n").encode())}
    tree = git("ls-tree", "-rz", commit, "--", *names)
    for entry in tree.rstrip(b"\0").split(b"\0"):
        if not entry:
            continue
        meta, path = entry.decode().split("\t", 1)
        mode, _, oid = meta.split()
        if mode not in ("100644", "100755") or "\\" in path or ".." in path.split("/"):
            raise ValueError(f"Unsupported skill file: {path}")
        files["skills/" + path] = (int(mode, 8), git("cat-file", "blob", oid))
    for name in names:
        key = f"skills/{name}/SKILL.md"
        if key not in files or not files[key][1].strip():
            raise ValueError(f"Missing or empty {key}")
        mode, data = files[key]
        files[key] = (mode, release_entry(data, name, plugin["version"]))
        for ref in re.findall(r"references/[\w.-]+\.md", files[key][1].decode()):
            if f"skills/{name}/{ref}" not in files:
                raise ValueError(f"Missing {name}/{ref}")

    if (git("diff", "--name-only", commit, "--", *manifests, *names)
            or git("ls-files", "--others", "--exclude-standard", "--", *names)):
        print(f"Warning: working tree changes are excluded. Packaging {commit}.")

    out.mkdir(parents=True, exist_ok=True)
    target = out / f"sequencestream-{version}.zip"
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        archive = Path(tmp) / target.name
        with zipfile.ZipFile(archive, "w") as z:
            for path, (mode, data) in files.items():
                info = zipfile.ZipInfo(path, date)
                info.create_system = 3
                info.external_attr = mode << 16
                z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(archive) as z:
            if z.namelist() != list(files):
                raise ValueError("Unexpected ZIP contents")
            for path, (mode, data) in files.items():
                if z.read(path) != data or z.getinfo(path).external_attr >> 16 != mode:
                    raise ValueError(f"ZIP verification failed for {path}")
        digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        checksum = archive.with_suffix(".zip.sha256")
        checksum.write_text(f"{digest}  {target.name}\n", encoding="ascii")
        archive.replace(target)
        checksum.replace(out / checksum.name)
    print(f"Verified {len(names)} skills ({len(files)-1} files) from {commit}")
    print(f"{target}\n{out / checksum.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rev", default="HEAD")
    parser.add_argument("--out", type=Path, default=Path("dist"))
    parser.add_argument("--version")
    args = parser.parse_args()
    try:
        package(args.rev, args.out, args.version)
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError,
            zipfile.BadZipFile) as error:
        parser.error(str(error))
