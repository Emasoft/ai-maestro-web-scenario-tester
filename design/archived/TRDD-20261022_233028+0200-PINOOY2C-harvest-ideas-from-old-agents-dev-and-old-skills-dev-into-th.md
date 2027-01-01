---
trdd-id: PINOOY2C
title: Harvest ideas from old_agents_dev and old_skills_dev into the plugin
column: complete
status: archived
created: 2026-10-22T23:30:28+0200
updated: 2027-01-01T19:23:51+0100
current-owner: main-agent@ai-maestro-web-scenario-tester
created-by: main-agent@ai-maestro-web-scenario-tester
task-type: refactor
min-approval-requirement: none
assignee: main-agent@ai-maestro-web-scenario-tester
mandate: true
mandated-by: none
approved: true
approval-judge: main-agent@ai-maestro-web-scenario-tester
approval-datetime: 2026-10-22T23:30:28+0200
---

# Harvest ideas from old_agents_dev and old_skills_dev into the plugin

## ⏵ STATE — READ THIS FIRST ON RESUME (authoritative; supersedes the body) — 2026-10-22

- PHASE: 3 of 3 DONE — A1-A3 in 1946de5, D+B1-runner in 9d9b923, B1-skills/B2/C/E + follow-ups in 2c21464, review polish in 245bbeb, checklist ticks in 2bce191; tests 60/60 pass; old folders unchanged vs baseline. Awaiting human review (push decision; behaviour change: stalled agents now FAIL instead of being coached). F filed as TRDD-T2ECJYZV.
- NEXT ACTION: harvest A1-E done (polish commit landed after 2c21464); CPV validator run via `CLAUDE_PRIVATE_USERNAMES="$(whoami)" uv run --no-project --with pyyaml python <cpv>/scripts/remote_validation.py plugin <repo>` reported 0 CRITICAL, 1 MAJOR (pre-existing absolute temp-dir path in design/tasks/FIX-CHECKLIST-TRDD-8S5I66F0-issue5.md:16), no findings from this harvest. Known limitation: consumer override copies of the rules doc seeded before 1946de5 lack Rule 0.b and nothing detects the drift (possible follow-up: init-scenarios-folder.sh warns when the bundled copy is newer). User approved the push 2026-10-22; held until CI's pinned validator (claude-plugins-validation v2.151.0, --strict) passes on a fresh clone — origin/master passes, local master failed with 21 findings from the unpushed commits, being cleared. The T2ECJYZV tick script was located (see that card).
- No blocker. The previously uncommitted working-tree edits (amwst- renames, a 14→15 rule-count change) were committed in 504bcb8; the inconsistent 15 count was reverted to 14 in a27adba (canonical doc: Rule 0 preamble + Rules 1-14).
- `old_agents_dev/` and `old_skills_dev/` are READ-ONLY (user directive). Never edit, move or delete them.
UPDATE 2027-01-01 (supersedes the push approval above): that approval was withdrawn by the owner on 2026-10-23 ("Don't push yet. I'll tell you what to work on." and, about the validator rerun, "Don't push."). Do not push on the strength of the 2026-10-22 line. The pinned validator passed on a fresh clone at 2d144c1.
- Owner approval, 2027-01-01: "ensure to synch this project with the github repo. if ahead commit and publish." Goes out with v0.1.12.

## User directive (verbatim, 2026-10-22)

> i put some old skills/agents in 2 folders inside the project root. those are ./old_agents_dev and ./old_skills_dev . treat those 2 folders as read only and examine those rules and skills. those are the independent versions of the skills and agents that were originally developed to test ai-maestro dashboard. but now this plugin must be able to replace them. but since those old files contain lots of ad-hoc changes and improvements (as long as bugs, now fixed in the plugin versions), we will not discard them, instead i want you to examine them, comparing them to the skills and agents of the plugin, and harvest every idea or improvement or missing thing that can be useful to the plugin. be sure to use the tldr-code skill, quicksilver skill, fastedit skill and jgrep skill to save tokens when making the comparisons and when making the changes or additions.

## Goal

The plugin must be able to fully replace the old standalone skills/agents. Harvest every useful idea, improvement or missing capability from the old files into the plugin. Old files also contain bugs since fixed in the plugin, so "old differs" never means "old is better".

## Verdict rule (every old-only hunk gets exactly one)

| verdict | meaning | action |
|---|---|---|
| moved | content exists elsewhere in the plugin | cite plugin file:line, no write |
| fixed-bug | old behaviour is a bug the plugin fixed | state the bug, discard |
| obsolete | old paths/names/ai-maestro-dashboard-specific detail with no generic value | discard, say why |
| harvest | useful and absent from the plugin | becomes a write in phase 3 |

Before marking a hunk missing, search the plausible destinations: `skills/amwst-phase-execute`, `amwst-phase-fixasyougo`, `amwst-phase-proposals`, `amwst-run-scenario`, `agents/amwst-scenario-proposer.md`, `agents/web-scenario-tester-main-agent.md`, `scripts/` (incl. `amwst-scenario-step.sh`, `amwst-leantool.py`), `references/`.

## Pair map (changed lines, old-only lines) measured 2026-10-22

| old | plugin | changed | old-only |
|---|---|---|---|
| old_agents_dev/scenario-runner.md | agents/amwst-scenario-runner.md (+ phase skills) | 407 | 334 |
| old_agents_dev/parallel-tester-agent.md | agents/amwst-parallel-tester-agent.md | 148 | 59 |
| old_agents_dev/parallel-worker-agent.md | agents/amwst-parallel-worker-agent.md | 139 | 50 |
| old_agents_dev/scenario-improvement-implementer.md | agents/amwst-scenario-improvement-implementer.md | 112 | 50 |
| old_agents_dev/screenshot-interpreter.md | (no counterpart — check region-capture, main agent, runner) | — | 61 total |
| old_skills_dev/scenarios-rules/SKILL.md | skills/amwst-scenarios-rules/SKILL.md | 74 | 43 |
| old_skills_dev/scenario-step-batch/SKILL.md | skills/amwst-step-batch/SKILL.md | 75 | 38 |
| …/scenario-step-batch/references/step-driver.js | skills/amwst-step-batch/references/step-driver.js | 4 | 2 |
| old_skills_dev/improve-scenario/SKILL.md (+ analysis-procedure.md) | skills/amwst-improve-scenario/ | 38 + 24 | 20 + 11 |
| old_skills_dev/edit-scenario/SKILL.md (+ edit-procedure.md) | skills/amwst-edit-scenario/ | 32 + 14 | 16 + 5 |
| old_skills_dev/create-scenario/SKILL.md (+ authoring-walkthrough.md) | skills/amwst-create-scenario/ | 46 + 44 | 23 + 23 |
| old_skills_dev/scenario-region-capture/SKILL.md | skills/amwst-region-capture/SKILL.md | 84 | 42 |
| …/scenario-region-capture/references/region-capture.js | same in plugin | 0 | 0 (identical, skip) |
| old_skills_dev/implement-scenarios-proposals/SKILL.md (+ p0-implementation-patterns.md) | skills/amwst-implement-scenarios-proposals/ | 57 + 80 | 31 + 43 |
| old_skills_dev/run-scenarios-batch/SKILL.md (+ procedure-details.md) | skills/amwst-run-scenarios-batch/ | 76 + 77 | 20 + 30 |

## Phases

1. Read-only comparison: one worker per pair group, tools `qs`/`tldr`/`jgrep`, verdict table with file:line on both sides, report under `reports/harvest-old/`.
2. Synthesis: merge verdict tables into the harvest checklist in this card.
3. Writes: `fastedit` only, one worker per file set, each change committed separately with this card's id in the subject; blocked files wait for the user's decision.

## Harvest checklist

Phase 2 synthesis 2026-10-22 from the six reports in `reports/harvest-old/`, reconciled with two adversarial reviews and the advisor. Harvest verdicts were grep-confirmed by the workers; A3 and D were read directly by the main agent. Item F is filed as its own card (TRDD-T2ECJYZV).
- [x] A1. RULES (`references/SCENARIOS_TESTS_RULES.md`) Rule 0: add one UNCONDITIONAL sentence (never alter the system under test to make a step pass; a PASS bought by intervening is worse than a FAIL) plus a CONDITIONAL sub-rule 0.b "Observe, don't drive" — when the app under test hosts autonomous actors (AI agents, workers, schedulers): brief once through the chat section, then stop and watch; never nudge, hint, re-prompt or do its work; answer only permission prompts and direct questions; a stall/silence is the finding. Sources: runner H1, rules-step-capture #4, authoring #1/#9/#13, implementer H1.
- [x] A2. RULES Rule 4: 2 generic lines — Rule 0.b and Rule 4 are one loop: if a component does not do what the step expects, fix its cause in code/config and retry the same step; never supply its output by hand through the UI or its chat. Source: rules-step-capture #5, runner row 6.
- [x] A3. RULES How-To "Talk to your agents" (~L1376-1388) and "Read-only monitoring" bullet (~L1416 "type via CDP"): DEFECT — tells the runner to type into the read-only terminal and "Push it to act. Don't let agents slack", contradicting Rule 0 (L13-30). Rewrite surgically to be 0/0.b-consistent; keep the doc's existing ai-maestro nouns (doc-wide generalization is out of scope).
- [x] B1. Pointers (no paraphrase): `agents/amwst-scenario-runner.md` one-line pointer to Rule 0.b in "Who you are"; `skills/amwst-improve-scenario/SKILL.md` step-5 pattern "Rule 0 hand-holding = regression, propose an app-side fix"; `skills/amwst-implement-scenarios-proposals/SKILL.md` screening line + error-table row (REFUSE proposals whose fix is the user nudging an agent), one mirror line in `references/p0-implementation-patterns.md` Step 3.
- [x] B2. List additions: add Rule 0 to the enforced-rules lists in create-scenario (checklist + step 6) and edit-scenario (re-validate list); scenarios-rules SKILL summary gets one "0." line. COUNT STAYS 14 (Rule 0 preamble + Rules 1-14); reword `skills/amwst-scenarios-rules/references/SCENARIOS_TESTS_RULES.md:17` to "the 14 rules plus the Rule 0 preamble". Dropped per review: step-batch and region-capture Rule-0 pointers (redundant).
- [x] C. `skills/amwst-phase-fixasyougo/SKILL.md` section 3: if the fixed artifact is re-read at runtime (skill, rule, prompt file), hot-swap it and retry without rebuild/restart; fix only what blocks the current step. Source: runner H2.
- [x] D. DEFECT: `agents/amwst-parallel-tester-agent.md:54` and `agents/amwst-scenario-runner.md:28-29` say the write-guard is "installed by the consuming project"; README, main agent and `hooks/hooks.json` say it ships with the plugin. Fix wording; separate commit.
- [x] E. `skills/amwst-region-capture/SKILL.md` vision bullet: optional compact answer form VERDICT (yes/no/partial/undeterminable) + one EVIDENCE line; say undeterminable rather than guess. Source: screenshot-interpreter.
- ~~F~~ (moved out, tracked as TRDD-T2ECJYZV) DEFERRED to its own TRDD (code feature, not prose): per-scenario fixture preflight with `preflight_skipped` status + self-heal in `scripts/state-machine-tick.sh`, Rule 13 and `generate-consolidated-proposals.sh`. The old implementation is not in the old folders; design fresh with a test. Ask the user whether the old tick script exists.
- Considered, not harvested: agent `effort:` frontmatter (per-install tuning); re-adding screenshot-interpreter as an agent (runner is already Opus); authoring "fixed-bug" labels are mostly renames (no write either way).

## Approval log

- 2026-10-22T23:30:28+0200 — MANDATE issued by main-agent@ai-maestro-web-scenario-tester (min-approval-requirement: none). Pre-approved: issuer authority >= required approver. No approval request was sent.
- 2027-01-01T19:23:51+0100 — COMPLETE by user. Work done and tested; owner approved publishing on 2027-01-01 (v0.1.12)..
