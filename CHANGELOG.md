# Changelog

All notable changes to this project will be documented in this file.

## [0.1.16] — 2027-01-02

### Documentation

- **changelog:** Name the minimum Claude Code version of 0.1.15 ([#19](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/19)) (e91511c)
- **rules:** Let scenarios read the app's API, next to the UI check ([#11](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/11)) (19b9697)
- **rules:** Cardinal rule, only the UI moves a scenario forward ([#11](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/11)) (095cd95)
- **rules:** Close the soft endings around the cardinal rule ([#11](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/11)) (a33c6e8)
- **skills:** Keep the run skill under the validator token limit ([#11](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/11)) (ab498dc)
## [0.1.15] — 2027-01-02

**Requires Claude Code 2.1.295 or later** (before: 2.1.110): the write-guard uses the hook setting `onFailure`.

### Bug Fixes

- **publish:** Scan for secrets, commit only known files, block every validator failure ([#14](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/14)) (e26c6fe)
- **publish:** Let a retry pass when only an untracked file is left ([#14](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/14)) (8bf451c)
- **write-guard:** Block the command when the guard fails or times out ([#17](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/17)) (e7cb3e6)

### Documentation

- List every skill in the role file, close the pipeline comparison ([#14](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/14)) (4745cbe)
- **agents:** Say how to handle a write-guard timeout ([#17](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/17)) (ee6a3cc)
- **agents:** Remove the closed relative-path gap from the main agent ([#17](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/17)) (dc3b5e8)
- **agents:** Cover every agent and failure kind of the write-guard ([#17](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/17)) (003e91d)

### Miscellaneous Tasks

- Add the spelling words of the publish script and its tests ([#14](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/14)) (8ed5dbe)
## [0.1.14] — 2027-01-01

### Bug Fixes

- **agents:** Say what the preloaded skill catalog is for ([#12](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/12)) (68ed9c1)

### Documentation

- State the supported systems, reduce the open pipeline items ([#12](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/12)) (93620e6)

### Miscellaneous Tasks

- Fail the gates when the validator did not run ([#12](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/12)) (1884bb5)
- One ruff and bandit configuration, correct changelog links ([#12](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/12)) (d5ef039)
- Undo the .mega-linter.yml declaration, add spelling words ([#12](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/12)) (260d09a)
## [0.1.13] — 2027-01-01

### Bug Fixes

- **write-guard:** Resolve paths with python3, not GNU realpath (2992d79)
- **write-guard:** Resolve allowlist roots, check odd /dev/fd paths ([#10](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/10)) (0ddd2ae)

### Documentation

- **reports:** Add the final audit and comparison reports (124d865)
- Keep only current documents, add the lessons learned (33e05a0)

### Miscellaneous Tasks

- Run the validator tamper check, drop the release build cache (d07c78b)
- Fix the spelling and final-newline failures of PR #8 (acda463)
- Clear the validator finding on the write-guard comment (28484c0)
## [0.1.12] — 2027-01-01

### Bug Fixes

- Apply code-review round — consolidation vocab, Rule-12 credential leak, skills-menu placeholders, README keys, sentinel race (TRDD n/a, review round) (e53281d)
- **rules:** Restore the 14-rule count in the scenarios-rules skill (a27adba)
- **agents:** Write-guard ships with the plugin; runner points to Rule 0.b (TRDD-PINOOY2C) (9d9b923)
- Clear CI strict-validator findings before push (TRDD-PINOOY2C) (2d144c1)
- **write-guard:** Check relative and ~ paths in git -C (TRDD-8S5I66F0) (e92050c)
- **write-guard:** Close two fail-open paths on large input (TRDD-8S5I66F0) (c6a7a5a)
- **reports:** Protect projects set up before the reports_dev split (TRDD-WY5X8LYD) (e3a25ab)
- **publish:** Give the validator and the tests the shared time limits (2e1dcc1)

### Documentation

- **design:** TRDD-8S5I66F0 — write-guard git -C relative escape parked on tooling mandate (761e607)
- **design:** TRDD-8S5I66F0 repairs from review — approver record corrected, blocked with decision unblock-when, replacement block inlined (5366912)
- **design:** TRDD-8S5I66F0 blocker fields conform to graph grammar — external-issue blocked-by, probe+canary, restore point (4f69a7e)
- **design:** TRDD-8S5I66F0 — real issue filed, blocked-by re-pointed, probe hardened (9161293)
- **design:** TRDD-8S5I66F0 — probe limitation disclosed, unblock paths completed (57a8b99)
- **design:** TRDD-8S5I66F0 — probe remedy made actionable, unblock-when reconciled with prose (38fad18)
- **design:** TRDD-8S5I66F0 — measured probe failure mode recorded; card FROZEN (01d529c)
- **design:** Assembled fix-landing checklist for TRDD-8S5I66F0 / issue #5 (33f6d27)
- **design:** Checklist repairs from round-10 review — corpus-inertness verified, test pattern pinned to existing fixture, conditional disposition marked (9a3e623)
- **design:** Commit the janitor's H0AW1OFV proposal card (GHCFG-001 NO_PR_REVIEW) (4f1f01b)
- **design:** Add TRDD-PINOOY2C — harvest old standalone skills/agents into the plugin (82ed267)
- **design:** TRDD-PINOOY2C — STATE: phase 1 in progress, phase-2 verification rules (d179bc8)
- **design:** TRDD-PINOOY2C — STATE: read-only integrity check on the untracked old folders (4edb295)
- **design:** TRDD-PINOOY2C — phase 2 harvest checklist from the six comparison reports (b83189d)
- **design:** TRDD-PINOOY2C — file item F as TRDD-T2ECJYZV (fixture preflight) (3631d12)
- **rules:** Rule 0.b observe-don't-drive; fix How-To that coached agents (TRDD-PINOOY2C) (1946de5)
- **design:** TRDD-PINOOY2C — STATE: phase 3 landed (1946de5, 9d9b923, 2c21464) (76336f6)
- **skills:** Polish harvest wording from review (TRDD-PINOOY2C) (245bbeb)
- **design:** TRDD-PINOOY2C — tick A1-E, record validator result and consumer-copy limitation (2bce191)
- **design:** TRDD-PINOOY2C — phase 3 done, move to human_review (bcd0313)
- **design:** TRDD-T2ECJYZV — original preflight implementation located (7582553)
- **design:** TRDD-8S5I66F0 — fix landed in e92050c, move to human_review (4d8ab6a)
- **design:** TRDD-8S5I66F0 — record c6a7a5a, clear blocker fields, retire the landing checklist (7d7b9de)
- **rules:** Split output into reports/ and reports_dev/, sanitize before commit (TRDD-WY5X8LYD) (b645a71)
- **design:** Add TRDD-WY5X8LYD ([#6](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/6)), record the withdrawn push approval on TRDD-PINOOY2C (ee78bf5)
- **design:** TRDD-WY5X8LYD — record the migration fix (3701261)
- **rules:** Stop mandating the literal credential — name the ref, never the value (825a209)
- **rules:** The Rule 12 one-liner said 'Re-enter the credential' (88436d3)
- **rules:** The SECOND literal — the step-format table mandated spelling it (d51e040)
- **design:** Close TRDD-8S5I66F0, TRDD-WY5X8LYD and TRDD-PINOOY2C (7db2731)

### Features

- **consolidation:** Terminal-unsuccessful detail table; rename example prose appUrl to dashboardUrl (e63e3bf)
- **skills:** Wire Rule 0.b into the skills that act on it; hot-swap, vision format (TRDD-PINOOY2C) (2c21464)
- **reports:** Save screenshots under the ignored reports_dev/ (TRDD-WY5X8LYD) (675ac56)

### Miscellaneous Tasks

- Use amwst- prefixed names in prose; janitor withdrew H0AW1OFV (504bcb8)
- Track reports/ in this repo (TRDD-WY5X8LYD) (6323437)
- **publish:** Validator v5.39.8 and a bandit gate (16d692e)
- Merge fix/credential-mandate-in-scenario-rules (already in through PR #4) (e0fe1b0)

### Refactor

- **write-guard:** Test scratch paths in both macOS spellings with one pattern (6ca7d0a)

### Testing

- **consolidation:** Functional bucket tests for done/pending split (adversarial-review round 2 follow-up) (9befc64)
- **consolidation:** Review-round-3 cleanups — dead write, broken __main__, weak substring (246b34c)
## [0.1.11] — 2026-09-29

### Testing

- **guard:** Pin quoted-literal-plus-comment as an error (review round 3 follow-up) (fa08644)
## [0.1.10] — 2026-09-29

### Bug Fixes

- **validate:** Strip trailing YAML comments before the password dequote (review round 2) (f6e4285)
## [0.1.9] — 2026-09-29

### Bug Fixes

- **validate:** Close the unquoted-literal bypass in the password guard (review finding 1) (6713438)

### Documentation

- **design:** Persist the CPV pipeline recommendations in-tree (38b4549)
## [0.1.8] — 2026-09-29

### Bug Fixes

- **publish:** Create and push the {plugin}--v{version} resolver tag — dual-tag atomic release (17cc7a6)

### Documentation

- **rules:** Stop mandating the literal credential — name the ref, never the value ([#4](https://github.com/Emasoft/ai-maestro-web-scenario-tester/issues/4)) (923e880)
- **design:** Work spec for issues #2/#3 fixes + 3-pillars adoption (b336d28)
- **agents:** Cite 3-pillars governance — reports are never TRDD cards (3857506)
- **readme:** Rule 1 and Rule 12 rows match the amended rules (eb7e030)
- **rules:** Rule 14 — a scenario report is never converted into a TRDD card (cd9ec69)
- **rules:** Cleanup is owed when the RUN ends — every exit path, with verify-by-absence (e479c27)
- **skill:** Amwst-validate-scenario lists the Rule-12 password guard (396eadd)
- **design:** Scrub private paths from the work spec (CPV validator CRITICAL) (da7a8e4)

### Features

- **validate:** Rule-12 password guard — governance_password must carry an env-var NAME (c20bfa3)
## [0.1.7] — 2026-08-29

### Bug Fixes

- **publish:** Make stage_changelog idempotent — a resumed publish duplicated the release section (2099afa)

### Miscellaneous Tasks

- Bump version to 0.1.6 (97af467)
## [0.1.6] — 2026-08-29

### Bug Fixes

- **write-guard:** Unblock macOS $TMPDIR — the `/var/folders/*` pattern was dead (8b94a30)
- **lint:** Write scratch roots as glob patterns, not bare paths (fe4dfd0)

### Documentation

- **write-guard:** List both macOS spellings wherever the roots are documented (049475b)

### Miscellaneous Tasks

- **lint:** Make the CI Lint job green for the new test file (435e235)
## [0.1.5] — 2026-08-29

### Bug Fixes

- Adapt to Claude Code 2.1.218/2.1.233 tool + skill-fork changes (b55bed0)
- **write-guard:** Close the relative-path Bash escape (4494ace)
- Adapt to Claude Code 2.1.248 + fix worktree-root path truncation (d449b5b)

### Documentation

- **write-guard:** 2.1.222 closed the worktree escape — fix stale rationale, keep the guard (980a8e5)
- **write-guard:** Restore the hedge — 2.1.222 NARROWED the escape, closure untested (497b3a5)
- **write-guard:** Record measured KNOWN GAP — Bash checks are absolute-path only (1213f8c)
- **write-guard:** Say what was observed — 'guard did not block', not 'ALLOWED' (6878f08)
## [0.1.4] — 2026-08-25

### Bug Fixes

- **hooks:** Branch-aware pre-push — allow secret-scanned feature pushes (6WTIA4ZT) (dd966ca)
- **publish:** Git-cliff --prepend instead of -o — stop erasing changelog history (5856fd7)
- **lint:** Drop unused 'monkeypatch' from cspell words — cleared CPV MAJOR (d21ee29)

### Documentation

- Refuse TRDD-KYWZN17D — GHCFG finding already cleared (d0d7132)

### Miscellaneous Tasks

- Land pending lint configs and README badge restyle (a2e1913)
## [0.1.3] — 2026-07-08

### Bug Fixes

- **ci:** Notify-marketplace never fired — trigger listed only [main], default branch is master (78804a3)

### Miscellaneous Tasks

- Bump version to 0.1.3 (9721636)

## [0.1.2] — 2026-07-08

### Bug Fixes

- **ci:** Add pytest-split to dev deps — CI shard flags had no provider (15d110e)

### Miscellaneous Tasks

- **lock:** Capture pytest-split in uv.lock (cffd2ec)
- Bump version to 0.1.2 (5780d21)

## [0.1.1] — 2026-07-08

### Bug Fixes

- **cpv:** Pass validate_plugin --strict — explicit bash interpreter + timeout=10 on write-guard hook, safe path expansion (drop eval-echo RC-120), MIT LICENSE, trim skill desc, context:fork; write-guard block/allow/inert behavior preserved (16620ea)
- **cpv:** Clear all MAJOR/MINOR/NIT introduced by the restructure (TRDD-74ZS7P9U P7) (e1cac6f)
- **cpv:** Clear all strict-validation findings — link, drift pin, lockfile, agent caps, examples (cad831e)
- **ci-parity:** Shfmt-format all shell scripts + make helper template linter-parseable (270a3e1)
- **security:** Devitalize docstring-backtick FP flagged CRITICAL by the security scan (f8e5882)

### Documentation

- **main-agent:** Add Token discipline section — 8 mandatory token-saving techniques (TRDD-TBGGUA2V) (7efe0b4)
- **readme:** Document 13 skills, 2-agent flow, helper scripts, 14 scenario rules (TRDD-74ZS7P9U P6) (7553f10)

### Features

- Scaffold web-scenario-tester role-plugin (WAVE 1 — agents, skills, scripts, refs, main-agent, README, examples) (8c462e1)
- **hooks:** Sentinel-gated plugin write-guard (hooks/hooks.json + active script) + SC2088 fixes; retire .template (b3a01f5)
- **sentinel:** Wire run-owner sentinel lifecycle + reconcile write-guard docs/init (WAVE 2) (ec8157a)
- **scripts:** Add lean tool-output wrapper, per-step reader, scenario validator (TRDD-74ZS7P9U P2) (c24570f)
- **skills:** Port region-capture + step-batch helper skills (TRDD-74ZS7P9U P3) (89c076d)
- **skills:** Add per-phase + validate skills, load-on-demand (TRDD-74ZS7P9U P4) (ffe9112)
- **agents:** Split proposals into amwst-scenario-proposer; token-discipline runner (TRDD-74ZS7P9U P5a) (2c9ab98)
- **orchestration:** Wire runner→proposer 2-agent flow + validator + tooling map (TRDD-74ZS7P9U P5b/P5c) (00fe41a)
- **pipeline:** Wire the CPV canonical publish pipeline (remote-validation profile) (ede636d)
- **pipeline:** The-skills-menu agent migration + network-resilience helper (498597b)

### Miscellaneous Tasks

- **gitignore:** Ignore uv.lock + python build artifacts (TRDD-74ZS7P9U) (cd68adb)
- Bump version to 0.1.1 (37ced70)
---
*Generated by [git-cliff](https://git-cliff.org)*
