"""Tests for the parts of scripts/publish.py that decide what goes into a release.

They call the real functions on real git repositories. Only programs that reach the network
(trufflehog, uvx) are replaced, by small scripts on PATH.
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def load_publish():
    sys.path.insert(0, str(SCRIPTS))
    spec = importlib.util.spec_from_file_location("publish", SCRIPTS / "publish.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


publish = load_publish()


def git(repo, *args):
    return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "plugin"
    (root / ".claude-plugin").mkdir(parents=True)
    (root / ".claude-plugin" / "plugin.json").write_text('{"name": "demo-plugin", "version": "1.0.0"}')
    (root / "README.md").write_text("demo\n")
    git(root, "init", "-q")
    for key, value in (("user.name", "Test"), ("user.email", "test@example.invalid"), ("commit.gpgsign", "false"),
                       ("core.hooksPath", str(tmp_path / "no-hooks"))):
        git(root, "config", key, value)
    git(root, "add", "README.md", ".claude-plugin/plugin.json")
    git(root, "commit", "-q", "-m", "first")
    return root


def install_program(monkeypatch, folder, name, output="", code=0):
    """Put a script called `name` first on PATH."""
    folder.mkdir(exist_ok=True)
    (folder / "output.txt").write_text(output)
    program = folder / name
    program.write_text(f'#!/bin/sh\ncat "{folder}/output.txt"\nexit {code}\n')
    program.chmod(0o755)
    monkeypatch.setenv("PATH", f"{folder}:/usr/bin:/bin")


# ── Release commit ───────────────────────────────────────────────────────────


def test_release_commit_leaves_untracked_files_out(repo, capsys):
    """REGRESSION: `git add -A` took in whatever the tests or the validator left behind."""
    (repo / "README.md").write_text("changed\n")
    (repo / "CHANGELOG.md").write_text("new on a first release\n")
    (repo / "leftover.txt").write_text("private\n")

    publish._commit_release(repo, "chore: bump version to 1.0.1")

    assert git(repo, "show", "--name-only", "--format=", "HEAD").split() == ["CHANGELOG.md", "README.md"]
    assert git(repo, "status", "--porcelain").split() == ["??", "leftover.txt"]
    assert "leftover.txt" in capsys.readouterr().out


def test_release_commit_names_the_plugin_and_keeps_its_subject(repo):
    (repo / "README.md").write_text("changed\n")
    publish._commit_release(repo, "chore: bump version to 1.0.1")
    assert git(repo, "log", "-1", "--format=%B").strip() == "chore: bump version to 1.0.1\n\nAgent: demo-plugin"
    # A publish that was interrupted after the commit is recognized by this subject.
    assert publish._head_commit_message(repo) == "chore: bump version to 1.0.1"


def test_retry_with_a_leftover_file_keeps_the_release_commit(repo):
    """The first attempt committed and then failed to push. The tests leave their file behind
    again, so the tree is dirty although there is nothing to commit."""
    (repo / "README.md").write_text("changed\n")
    publish._commit_release(repo, "chore: bump version to 1.0.1")
    first = git(repo, "rev-parse", "HEAD")
    (repo / "leftover.txt").write_text("private\n")

    publish._commit_release(repo, "chore: bump version to 1.0.1")

    assert git(repo, "rev-parse", "HEAD") == first


def test_release_without_any_change_fails(repo):
    """Nothing to commit and no release commit: something went wrong before, so stop."""
    with pytest.raises(SystemExit):
        publish._commit_release(repo, "chore: bump version to 1.0.1")


# ── Release notes ────────────────────────────────────────────────────────────

CHANGELOG = """# Changelog

## [1.0.10] — 2027-01-02

- newest

## [1.0.1] — 2027-01-01

### Bug Fixes

- the fix
## [1.0.0] — 2026-12-31

- first
"""


@pytest.mark.parametrize(
    ("version", "expected"),
    [
        ("1.0.1", "## [1.0.1] — 2027-01-01\n\n### Bug Fixes\n\n- the fix"),
        ("1.0.0", "## [1.0.0] — 2026-12-31\n\n- first"),
        ("2.0.0", ""),
    ],
)
def test_release_notes_hold_one_section(tmp_path, version, expected):
    (tmp_path / "CHANGELOG.md").write_text(CHANGELOG, encoding="utf-8")
    assert publish._release_notes(tmp_path, version) == expected


def test_release_notes_without_a_changelog(tmp_path):
    assert publish._release_notes(tmp_path, "1.0.1") == ""


# ── Secret scan ──────────────────────────────────────────────────────────────

FINDING = json.dumps({
    "DetectorName": "Github",
    "Raw": "the-secret-value",
    "SourceMetadata": {"Data": {"Git": {"file": "config.py", "commit": "0123456789abcdef"}}},
})


@pytest.mark.parametrize(
    ("output", "code", "passed", "message"),
    [
        ("", 0, True, ""),
        (FINDING, 183, False, "Github in config.py (commit 0123456)"),
        ("", 1, False, "the result is unknown"),
    ],
)
def test_secret_scan(tmp_path, monkeypatch, capsys, output, code, passed, message):
    install_program(monkeypatch, tmp_path / "bin", "trufflehog", output, code)
    assert publish._secret_scan(tmp_path) is passed
    printed = capsys.readouterr().out
    assert message in printed
    assert "the-secret-value" not in printed


def test_secret_scan_blocks_when_the_scanner_is_missing(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("PATH", str(tmp_path))
    assert publish._secret_scan(tmp_path) is False
    assert "nothing was scanned" in capsys.readouterr().out


# ── Validator result in the pre-push gate ────────────────────────────────────


@pytest.mark.parametrize(
    ("code", "message"),
    [(3, "MINOR issues found"), (5, "did not run (exit 5)"), (137, "did not run (exit 137)")],
)
def test_gate_blocks_on_every_validator_failure(repo, tmp_path, monkeypatch, capsys, code, message):
    """REGRESSION: a code of 5 or more was taken for "only warnings" and passed."""
    (repo / "scripts").mkdir()
    for name in ("uv", "mypy", "jscpd", "actionlint"):
        install_program(monkeypatch, tmp_path / "bin", name)
    # bandit runs through uvx too, so only the validator call may fail.
    uvx = tmp_path / "bin" / "uvx"
    uvx.write_text(f'#!/bin/sh\ncase "$*" in *cpv-remote-validate*) exit {code};; esac\n')
    uvx.chmod(0o755)
    monkeypatch.setattr(publish, "_called_by_publish_orchestrator", lambda root: True)

    assert publish.run_gate(repo) == 1
    printed = capsys.readouterr().out
    assert message in printed
    assert "[G4]" not in printed
