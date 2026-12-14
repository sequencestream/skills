"""Keep both commands independently installable with identical execution rules."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKER = "## Shared execution rules\n"


def sync():
    source = (ROOT / "ss-sdd/SKILL.md").read_text()
    target = ROOT / "ss-sdd-auto/SKILL.md"
    header, _ = target.read_text().split(MARKER)
    _, rules = source.split(MARKER)
    target.write_text(header + MARKER + rules)


if __name__ == "__main__":
    sync()
