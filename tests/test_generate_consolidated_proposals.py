"""Functional check of the done/pending bucket logic in
generate-consolidated-proposals.sh, exercised through the real script CLI
with a synthetic state file (no mocked behaviour)."""

import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "generate-consolidated-proposals.sh"


def run_consolidation(tmp_path: Path, statuses: dict, verdicts: dict | None = None) -> str:
    state = {
        "batch_id": "test-batch",
        "started_at": "2026-10-04T00:00:00Z",
        "base_branch": "main",
        "scenario_list": list(statuses),
        "scenarios": {
            sid: {
                "status": status,
                "verdict": (verdicts or {}).get(sid),
                "bugs_fixed": 0,
                "bug_fix_commit_shas": [],
                "p0_proposals_count": 0,
                "p1_proposals_count": 0,
                "p2_proposals_count": 0,
                "p3_proposals_count": 0,
            }
            for sid, status in statuses.items()
        },
    }
    state_file = tmp_path / "state.json"
    state_file.write_text(json.dumps(state))
    # No --state flag exists; the script resolves the state path from the git
    # root, so run it inside a throwaway git-initialized project with the
    # state file at the path it expects.
    root = tmp_path / "proj"
    (root / "tests/scenarios/state").mkdir(parents=True)
    (root / "tests/scenarios/state/autonomous-batch-state.json").write_text(json.dumps(state))
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    result = subprocess.run(
        ["bash", str(SCRIPT), "--out", str(tmp_path / "out.md")],
        capture_output=True, text=True, cwd=str(root),
    )
    if result.returncode != 0:
        raise AssertionError(f"script failed: {result.stderr}")
    return (tmp_path / "out.md").read_text()


def test_done_counts_done_and_passed_not_failed(tmp_path):
    out = run_consolidation(
        tmp_path,
        {"SCEN-001": "done", "SCEN-002": "passed", "SCEN-003": "failed", "SCEN-004": "stuck", "SCEN-005": "pending"},
    )
    assert "**Done:** 2" in out
    assert "**Terminal-unsuccessful (failed/partial/stuck):** 2" in out
    assert "**Pending/Stalled:** 1" in out


def test_done_with_fail_verdict_not_reported_as_success(tmp_path):
    # status="done", verdict="FAIL" lands in Done (it left the queue) but the
    # FAIL tally beside it must expose it — Done must never read as "passed".
    out = run_consolidation(tmp_path, {"SCEN-001": "done"}, {"SCEN-001": "FAIL"})
    assert "**Done:** 1 (PASS: 0, PARTIAL: 0, FAIL: 1, STUCK: 0)" in out


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for t in tests:
        try:
            t(Path(subprocess.run(["mktemp", "-d"], capture_output=True, text=True).stdout.strip()))
            print(f"PASS {t.__name__}")
        except AssertionError as e:
            failed += 1
            print(f"FAIL {t.__name__}: {e}")
    sys.exit(1 if failed else 0)
