"""Check template structure only; does not certify application security."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    ".claude/rules/trust-engineering.md",
    ".claude/agents/coordinator.md",
    ".claude/agents/verifier.md",
    ".claude/skills/inner-loop/SKILL.md",
    ".claude/skills/outer-loop/SKILL.md",
    ".claude/skills/blast-radius/SKILL.md",
    ".claude/skills/create-verification/SKILL.md",
    "docs/verification/feature-map.md",
)

def missing_files(root):
    return [p for p in REQUIRED if not (root / p).is_file()]

if __name__ == "__main__":
    missing = missing_files(ROOT)
    for path in missing:
        print("MISSING:", path)
    print("FAIL" if missing else "PASS: template structure only")
    raise SystemExit(bool(missing))
