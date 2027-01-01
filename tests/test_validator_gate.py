"""Tests for the validator gate of ci.yml and release.yml.

Each test takes the real `run:` block out of the workflow file and runs it with the shell
GitHub uses (`bash -e`). Only `uvx` is replaced, by a script that prints a given report and
exits with a given code, because the gate is about how those two are judged.
"""
import os
import subprocess
import textwrap
from pathlib import Path

import pytest

WORKFLOWS = Path(__file__).resolve().parent.parent / ".github" / "workflows"
SUMMARY = "SUMMARY: CRITICAL=0 MAJOR=0 MINOR=1 NIT=0 WARNING=2"


def gate_block(workflow):
    """The body of the one `run: |` step that calls the remote validator."""
    lines = (WORKFLOWS / workflow).read_text(encoding="utf-8").splitlines()
    call = next(i for i, line in enumerate(lines) if "uvx --from" in line and not line.lstrip().startswith("#"))
    start = max(i for i in range(call) if lines[i].strip() == "run: |")
    indent = len(lines[start]) - len(lines[start].lstrip())
    body = []
    for line in lines[start + 1:]:
        if line.strip() and len(line) - len(line.lstrip()) <= indent:
            break
        body.append(line)
    return textwrap.dedent("\n".join(body))


@pytest.mark.parametrize("workflow", ["ci.yml", "release.yml"])
@pytest.mark.parametrize(
    ("code", "report", "expected", "message"),
    [
        (0, SUMMARY, 0, "Validation passed"),
        (3, SUMMARY, 3, "Validation failed (exit 3"),
        (1, "error: Git operation failed", 1, "FAILED TO RUN (exit 1)"),
        (5, "", 1, "FAILED TO RUN (exit 5)"),
        (127, "", 1, "FAILED TO RUN (exit 127)"),
        (137, SUMMARY, 1, "FAILED TO RUN (exit 137)"),
    ],
)
def test_gate_passes_only_when_the_validator_ran_clean(tmp_path, workflow, code, report, expected, message):
    """REGRESSION: an exit code of 5 or more passed both gates, so a validator that was
    missing or killed let a release through."""
    fake = tmp_path / "bin" / "uvx"
    fake.parent.mkdir()
    fake.write_text(f"#!/bin/sh\necho '{report}'\nexit {code}\n", encoding="utf-8")
    fake.chmod(0o755)

    proc = subprocess.run(
        ["bash", "-e", "-c", gate_block(workflow)],
        capture_output=True,
        text=True,
        cwd=tmp_path,
        env={"PATH": f"{fake.parent}:{os.environ['PATH']}", "RUNNER_TEMP": str(tmp_path)},
    )
    assert proc.returncode == expected, proc.stdout + proc.stderr
    assert message in proc.stdout
    assert report in (tmp_path / "validation-report.txt").read_text(encoding="utf-8")
