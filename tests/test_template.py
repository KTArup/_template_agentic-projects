# Created by: Kiet Tran
"""The project template holds every part a new project needs, and no project data."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "projects" / "_TEMPLATE"


def test_template_has_every_part():
    for name in (
        "README.md",
        "hierarchy.md",
        "decisions.yaml",
        "friction.yaml",
        "paths.local.example.yaml",
        "evidence/README.md",
        "scripts/README.md",
        "workflows/README.md",
        "connections/README.md",
        "case-studies/buckling-case-study-template.md",
    ):
        assert (TEMPLATE / name).is_file(), name


def test_rules_point_to_agents_md():
    assert (ROOT / "CLAUDE.md").read_text(encoding="utf-8").strip() == "@AGENTS.md"
    assert "AGENTS.md" in (ROOT / ".github" / "copilot-instructions.md").read_text(encoding="utf-8")
