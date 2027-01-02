"""Consistency tests over the shipped agents, skills and shell scripts.

They read the real files. A renamed or removed component leaves its old name behind in
prose, where no linter looks, and an agent then tries to load something that is not there.
"""
import re
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
AGENTS = sorted((REPO_ROOT / "agents").glob("*.md"))
SKILLS = sorted((REPO_ROOT / "skills").glob("*/SKILL.md"))
SHELL_SCRIPTS = sorted((REPO_ROOT / "scripts").glob("*.sh"))
CATALOG = "the-skills-menu"
SKILL_NAMES = {path.parent.name for path in SKILLS}


def split_frontmatter(path):
    _, head, body = path.read_text(encoding="utf-8").split("---\n", 2)
    return head, body


def preloaded_skills(head):
    """The entries of the `skills:` list."""
    block = re.search(r"^skills:\n((?:  - .+\n)+)", head, re.MULTILINE)
    return re.findall(r"- (\S+)", block.group(1)) if block else []


def test_components_are_found():
    """Guards the other tests: with an empty list they would pass without checking."""
    assert AGENTS and SKILLS and SHELL_SCRIPTS


@pytest.mark.parametrize("path", AGENTS + SKILLS, ids=lambda p: p.relative_to(REPO_ROOT).as_posix())
def test_name_matches_the_file(path):
    head, _ = split_frontmatter(path)
    expected = path.parent.name if path.name == "SKILL.md" else path.stem
    assert re.search(r"^name: (\S+)$", head, re.MULTILINE).group(1) == expected


@pytest.mark.parametrize("path", AGENTS, ids=lambda p: p.stem)
def test_agent_preloads_only_the_catalog_and_mentions_it(path):
    """A preloaded skill is paid for in every run, so the body must say what it is for."""
    head, body = split_frontmatter(path)
    assert preloaded_skills(head) == [CATALOG]
    assert CATALOG in body


@pytest.mark.parametrize("path", AGENTS + SKILLS, ids=lambda p: p.relative_to(REPO_ROOT).as_posix())
def test_skill_calls_name_a_shipped_skill(path):
    called = set(re.findall(r"web-scenario-tester:([a-z-]+)", path.read_text(encoding="utf-8")))
    assert called <= SKILL_NAMES


def test_catalog_lists_every_other_skill():
    _, body = split_frontmatter(REPO_ROOT / "skills" / CATALOG / "SKILL.md")
    listed = re.findall(r"^\| \d+ \| `([a-z-]+)` \|", body, re.MULTILINE)
    assert sorted(listed) == sorted(SKILL_NAMES - {CATALOG})


def test_role_file_lists_every_skill():
    text = (REPO_ROOT / "web-scenario-tester.agent.toml").read_text(encoding="utf-8")
    bundled = re.search(r"^bundled = \[\n(.*?)^\]", text, re.MULTILINE | re.DOTALL)
    assert bundled is not None
    assert sorted(re.findall(r'"([a-z-]+)"', bundled.group(1))) == sorted(SKILL_NAMES)


@pytest.mark.parametrize("path", SHELL_SCRIPTS, ids=lambda p: p.name)
def test_shell_script_parses(path):
    proc = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr


def _cardinal_rule(relative_path: str) -> str:
    """The cardinal-rule section, without the closing sentences that differ per file."""
    text = (REPO_ROOT / relative_path).read_text(encoding="utf-8")
    section = text.split("## CARDINAL RULE: only the UI moves a scenario forward\n", 1)[1]
    last = "and to find the cause of a bug.\n"
    assert last in section
    return section.split(last, 1)[0]


def test_cardinal_rule_is_the_same_in_claude_md_and_the_shipped_rules() -> None:
    """Installed plugins do not load CLAUDE.md, so the shipped rules need the same text."""
    rule = _cardinal_rule("CLAUDE.md")
    assert "No exceptions" in rule
    assert rule == _cardinal_rule("references/SCENARIOS_TESTS_RULES.md")
