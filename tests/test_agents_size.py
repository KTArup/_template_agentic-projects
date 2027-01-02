# Created by: Kiet Tran
"""The always-loaded rules files stay a short index (shared rule, KT-agentic-html-toolkit/docs/multi-repo.md)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIMIT = 8_000  # characters, the same in every repo
ALWAYS_LOADED = ("AGENTS.md", "CLAUDE.md", ".github/copilot-instructions.md")


def test_always_loaded_rules_stay_short():
    for name in ALWAYS_LOADED:
        path = ROOT / name
        if path.is_file():
            size = len(path.read_text(encoding="utf-8"))
            assert size <= LIMIT, f"{name}: {size:,} characters, over {LIMIT:,}; move detail to docs/agent-rules.md"


def test_full_rules_file_exists():
    assert (ROOT / "docs" / "agent-rules.md").is_file()
