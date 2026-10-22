# Fix-landing checklist — TRDD-8S5I66F0 / issue #5 (write-guard git -C relative escape)

> CONDITIONAL on the user's disposition: if issue #5 is closed wontfix or the fix is abandoned, the Land/Probe/Close-out sections are dead text — do not execute them. Corpus-inert by design (non-TRDD, verified: trddgrep lint exit 0, no findings name this file).

Assembled 2026-10-05 from nine review rounds; single list so the fixer meets one artifact, not three.
Card: `design/tasks/TRDD-20261005_120331+0200-8S5I66F0-*.md` (frozen). Issue: Emasoft/ai-maestro-web-scenario-tester#5.

## Decide first (user)

- [ ] Fix shape: **2b additive** (issue's prescribed shape; leaves `grep -E '^/'` in check 2) or **delete-and-replace** (card's inlined block). Both close the relative/`~` hole.
- [ ] Who lands it: user hand-edit, or session with a one-line fastedit-mandate exemption.

## Land

- [ ] Apply the chosen shape to `scripts/amwst_subagent-write-guard.sh` (replacement block inlined in the card; 2b spec on issue #5).
- [ ] Add pin test to `tests/test_write_guard.py` — mirror `test_bash_cd_relative_escape_is_blocked`'s `outside_root` pattern (the same `outer/inner/proj` cwd under the `outside_root` that test uses — its source pins the exact directory, which lies outside every allowlist root); assert block message fires. Do NOT use `.claude/worktrees/` — vacuous (its `../..` is the allowed project root), and that nesting is one tool's convention, not where all worktrees live.
- [ ] `bash -n` on the guard; `uv run pytest tests/ -q` full suite.

## Probe (blocker-probe on the card)

- [ ] Delete-and-replace shape: probe clears naturally (grep -c returns 0, exit 1).
- [ ] 2b shape: re-target the needle (count 2b marker-comment occurrences) or retire the probe — otherwise it reads "holding" forever.
- [ ] When trusting a "cleared" reading, check grep's EXIT CODE: 1 = fix landed, 2 = probe broken. Never the word "cleared" alone.

## Close out

- [ ] Commit body: state the fix NARROWS the hole (bare-word and quoted-var `git -C` still escape extraction — pre-existing, shared with the cd check); scope the card's "(measured)" probe-failure claim honestly (one host observed; the `/scripts`-exists case is extrapolated).
- [ ] Close issue #5 with the fix commit reference — the closeout, not the landing, is the card's binding unblock condition.
- [ ] Unfreeze card TRDD-8S5I66F0 only to record the landing + move column; expect review-gate fire, that's fine.
