# Differences from the canonical pipeline that stay

The comparison with the canonical CPV pipeline of 2026-09-29 listed 13 differences. All are
closed: in #12, in #14, or by the decisions below. The full list is in the git history of
this file.

| Canonical part | Why it is not here |
|---|---|
| Linux parity stage in `publish.py` | It looks for deadlocks of process pools. The plugin has none, and CI runs the tests on Linux |
| CI preflight stage in `publish.py` | It repeats the Lint job. `master` takes changes through a pull request, where that job is required |
| Three jobs in `release.yml` | They save time only. The one job runs the same checks before it publishes, and stops at the first failure |
| `PLUGIN_SKIP_GITHUB_INTEGRITY` in the workflows | It switches off the validator's own tamper check |

Look at the first two again if the plugin starts to use process pools, or if changes reach
`master` without a pull request.
