# Open pipeline recommendations

From the comparison with the canonical CPV pipeline of 2026-09-29, reduced on 2027-01-01 to
the items that are still open. Tracked in issue #14; items 4 to 7 and 13 were done in #12. The numbers are those of the original
comparison, which is in the git history of this file.

| # | Open item | Where | Canonical form |
|---|---|---|---|
| 8 | `git add -A` in the release commit can pick up untracked files | `publish.py`, `stage_commit_and_push` | `git add -u` plus the generated files by name |
| 9 | The release commit has no `Agent:` trailer | `publish.py`, same place | `-m "Agent: <plugin-name>"` |
| 10 | The release notes are the whole `CHANGELOG.md`, which will exceed GitHub's 125,000-character limit | `publish.py`, `stage_gh_release` | Notes for one release only |
| 11 | No secret scan, Linux parity or CI preflight stage | `publish.py`, stage sequence | Adopt with the standard refresh, not by hand |
| 12 | One release job instead of three | `release.yml` | Separate validate, test and release jobs |
