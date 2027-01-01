# Open pipeline recommendations

From the comparison with the canonical CPV pipeline of 2026-09-29, reduced on 2027-01-01 to
the items that are still open. Tracked in issue #12. The numbers are those of the original
comparison, which is in the git history of this file.

| # | Open item | Where | Canonical form |
|---|---|---|---|
| 4 | An exit code of 5 or more passes as "only warnings". Such a code means that the validator did not run | `ci.yml`, Validate job | Pass on 0 only. Fail on everything else |
| 5 | Same fault, and worse: a release continues when the validator did not run | `release.yml`, validation step | Same |
| 6 | `ls tests/test_*.py` misses nested test folders | `ci.yml`, Test job | `find tests -name 'test_*.py' -type f -print -quit` |
| 7 | `PLUGIN_REPO_LINT_PHASE_TIMEOUT: "600"` is not set | validate steps of `ci.yml` and `release.yml` | Set it in both |
| 8 | `git add -A` in the release commit can pick up untracked files | `publish.py`, `stage_commit_and_push` | `git add -u` plus the generated files by name |
| 9 | The release commit has no `Agent:` trailer | `publish.py`, same place | `-m "Agent: <plugin-name>"` |
| 10 | The release notes are the whole `CHANGELOG.md`, which will exceed GitHub's 125,000-character limit | `publish.py`, `stage_gh_release` | Notes for one release only |
| 11 | No secret scan, Linux parity or CI preflight stage | `publish.py`, stage sequence | Adopt with the standard refresh, not by hand |
| 12 | One release job instead of three | `release.yml` | Separate validate, test and release jobs |
| 13 | The changelog fallback copies the whole file | `release.yml` | Git log since the previous tag |
