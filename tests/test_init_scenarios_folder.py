"""Real tests for scripts/init-scenarios-folder.sh and the screenshot default of
scripts/compress-screenshots.sh — where a scenario run puts its output (Rule 14).

Each test runs the real script in a subprocess against a real temporary git project.
"""
import os
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCREENSHOT = "reports_dev/scenarios-runner/screenshots/SCEN-001_X/S001_X_login.jpg"
REPORT = "reports/scenarios-runner/SCEN-001_X.report.md"


def git(project, *args):
    return subprocess.run(["git", "-C", str(project), *args], capture_output=True, text=True, timeout=30)


def run_script(name, project):
    return subprocess.run(
        ["bash" if name.startswith("compress") else "sh", str(REPO_ROOT / "scripts" / name)],
        cwd=project,
        env={
            "PATH": os.environ["PATH"],
            "CLAUDE_PROJECT_DIR": str(project),
            "CLAUDE_PLUGIN_ROOT": str(REPO_ROOT),
        },
        capture_output=True,
        text=True,
        timeout=60,
    )


@pytest.fixture
def project(tmp_path):
    path = tmp_path / "proj"
    path.mkdir()
    git(path, "init", "-q")
    return path


def test_screenshots_are_ignored_and_reports_are_tracked(project):
    """Screenshots can show a typed password: they must be uncommittable from the first run."""
    proc = run_script("init-scenarios-folder.sh", project)
    assert proc.returncode == 0, proc.stderr
    assert (project / SCREENSHOT).parent.parent.is_dir()
    assert git(project, "check-ignore", "-q", SCREENSHOT).returncode == 0
    assert git(project, "check-ignore", "-q", REPORT).returncode == 1


def test_gitignore_entry_survives_a_missing_final_newline_and_a_rerun(project):
    """Without the newline the entry would be glued to the last line and ignore nothing."""
    (project / ".gitignore").write_text("node_modules/")
    run_script("init-scenarios-folder.sh", project)
    run_script("init-scenarios-folder.sh", project)
    assert (project / ".gitignore").read_text().splitlines() == [
        "node_modules/",
        ".claude/scenario_is_running.json",
        "reports_dev/",
    ]


def test_ignored_reports_folder_is_reported_not_edited(project):
    """An older project ignores reports/: the script says so and leaves that line to the user."""
    (project / ".gitignore").write_text("/reports/\n")
    proc = run_script("init-scenarios-folder.sh", project)
    assert "ignores reports/" in proc.stdout
    assert "/reports/" in (project / ".gitignore").read_text().splitlines()

    assert "/reports/" in (project / ".gitignore").read_text().splitlines()
    assert "Remove that line" in proc.stdout


@pytest.mark.parametrize("leftover", ["helper", "screenshots"])
def test_old_screenshot_location_is_flagged_before_reports_is_unignored(project, leftover):
    """An already set-up project keeps its helper and its old screenshots. Un-ignoring
    reports/ then would expose them, so the script warns and withholds that advice."""
    (project / ".gitignore").write_text("/reports/\n")
    if leftover == "helper":
        helper = project / "tests/scenarios/scripts/dev-browser-helpers/project-helpers.sh"
        helper.parent.mkdir(parents=True)
        helper.write_text("ROOT=$(pwd)/reports/scenarios-runner/screenshots\n")
    else:
        (project / "reports/scenarios-runner/screenshots").mkdir(parents=True)
    proc = run_script("init-scenarios-folder.sh", project)
    assert "WARN" in proc.stderr and "reports_dev/scenarios-runner/screenshots" in proc.stderr
    assert "Remove that line" not in proc.stdout
def test_compress_screenshots_defaults_to_the_reports_dev_folder(project):
    """With no argument it must look where the runner saves, in the main checkout."""
    proc = run_script("compress-screenshots.sh", project)
    assert proc.returncode == 1
    expected = project.resolve() / "reports_dev" / "scenarios-runner" / "screenshots"
    assert f"target dir not found: {expected}" in proc.stderr


def test_compress_screenshots_in_a_worktree_uses_the_main_checkout(project):
    """Rule 14: output never lives in a worktree, so the default must not point there."""
    git(project, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "--allow-empty", "-m", "x")
    worktree = project / "wt"
    assert git(project, "worktree", "add", "-q", str(worktree)).returncode == 0
    proc = run_script("compress-screenshots.sh", worktree)
    assert f"target dir not found: {project.resolve()}/reports_dev/" in proc.stderr
