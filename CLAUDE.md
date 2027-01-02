# ai-maestro-web-scenario-tester

Claude Code plugin that tests web apps with UI scenarios. This file is for work on the plugin itself. Installed plugins do not load it, so a rule for scenario runs must also stand in `references/SCENARIOS_TESTS_RULES.md`, which is the full text of all rules.

## CARDINAL RULE: only the UI moves a scenario forward

**A scenario goes on to the next step only through UI interaction, simulating the user.** Never through direct API manipulation, and never by bypassing a bug in any way. **If a bug prevents the normal UI execution of a step, the step is never forced through the API. No exceptions: this tests the UI, not the API.**

When a bug blocks a step in the UI:

1. **Write it in a TRDD.** The API may be read to find the cause.
2. **Fix it.** If it cannot be fixed, the whole scenario stops with an error and no further step runs.
3. **Only when it is fixed**, go on with the same step in the UI, as the scenario planned it. Never skip, reorder, rewrite or drop a step to get past the bug.

The API may be read for two purposes only: to verify that a UI action took effect, and to find the cause of a bug.

Every rule, agent, skill and script in this repository must agree with this. Full text: Rules 4 and 6 in `references/SCENARIOS_TESTS_RULES.md`.

## Setup in a fresh clone

- Publishing needs `uv`, `git-cliff`, `trufflehog` and `gh`, logged in with push rights.
- Run `uv sync --extra dev` once. Without it the tests, the linters and a release cannot run.
- Run `uv run python scripts/publish.py --install-hook` once, before the first push.
- This repository is complete. The gitignored `*_dev` folders, caches and logs of an older checkout are not needed.

## Working on the plugin

- Changes reach `master` only through a pull request or `scripts/publish.py`. Run the tests with `uv run pytest`.
- Merge a pull request when all checks pass and no review thread is open. Use merge commits: documents cite commit hashes.
- GitHub sometimes cancels a macOS job after 15 minutes without giving it a machine. Rerun it: `gh run rerun <run-id> --failed`.
- The spelling check reads every file that a pull request changes, old lines included. Add new words to `.cspell.json`.
- A `SKILL.md` body may have at most about 5000 tokens, or the validator blocks. `amwst-run-scenario` is close to the limit: move detail to `references/`.
- Do not write the file name of the MegaLinter configuration in this file or in the plugin manifest. The validator follows it to the tests and then reports them as blocking findings (`Emasoft/claude-plugins-validation` issue 409).
- Put nothing private in tracked files: the repository is public.

## Releasing

1. On an up-to-date `master`, run `uv run python scripts/publish.py --patch`. Change nothing in the folder while it runs.
2. If it stops, look at how far it came:
   - The tag is on GitHub: do not run it again. Check step 3 and finish what is missing.
   - The release commit exists only locally: run it again, it continues.
   - No release commit, but changed files: these are the started version bump (`plugin.json`, `CHANGELOG.md`, `README.md`, `pyproject.toml`, `uv.lock`). Check with `git diff` that nothing else is in them, restore them with `git restore <files>`, then run it again.
   - No changed files: fix the cause and run it again.
3. Check both tags (`v<version>` and `web-scenario-tester--v<version>`), the GitHub release page, the release workflow, the CI on `master`, and the version in the `Emasoft/ai-maestro-plugins` marketplace.

More background: `docs/lessons-learned.md`. Open work and decisions: the GitHub issues.
