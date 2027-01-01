---
trdd-id: T2ECJYZV
title: Per-scenario fixture preflight with preflight_skipped status in the autonomous batch tick
column: backburner
status: tasked
created: 2026-10-22T23:38:42+0200
updated: 2027-01-01T21:53:13+0100
current-owner: main-agent@ai-maestro-web-scenario-tester
created-by: main-agent@ai-maestro-web-scenario-tester
task-type: feature
min-approval-requirement: none
assignee: main-agent@ai-maestro-web-scenario-tester
mandate: true
mandated-by: none
approved: true
approval-judge: main-agent@ai-maestro-web-scenario-tester
approval-datetime: 2026-10-22T23:38:42+0200
parent-trdd: PINOOY2C
---

# Per-scenario fixture preflight with preflight_skipped status in the autonomous batch tick

## ⏵ STATE — READ THIS FIRST ON RESUME (authoritative; supersedes the body) — 2026-10-22

- NEXT ACTION: port it. VERIFIED 2026-10-22: the original lives in the ai-maestro repo at `tests/scenarios/scripts/state-machine-tick.sh` (last touched 9f6d25755, ai-maestro TRDD-QE1J5C91) — helper `preflight_scenario` (git-fixture clone check, dir-fixture existence, rejects ~username), Step 2b flipping pending↔preflight_skipped with `preflight_reason`/`preflight_checked_at`, and the DONE check treating preflight_skipped as not-done. Port that logic, plus a real test of the tick script.
- Origin: TRDD-PINOOY2C harvest item F (batch group report, hunk 8).

## What the old skill described

Old `run-scenarios-batch/references/procedure-details.md:38` (read-only folder `old_skills_dev/`): during an autonomous cron batch, before dispatching a pending scenario, the tick checks that its git-fixtures / dir-fixtures exist on disk; if missing the scenario is marked `preflight_skipped` (skipped, not failed) and self-heals back to `pending` once the fixture appears.

## Gap evidence

grep for preflight / fixtures / preflight_skipped in `scripts/state-machine-tick.sh`, `scripts/generate-consolidated-proposals.sh`, Rule 13 of `references/SCENARIOS_TESTS_RULES.md`, skills and agents: 0 hits. The original implementation is not in the old folders, so porting would mean inventing behaviour.
The batch group report (hunk 8) was removed as finished work on 2027-01-01. Read it with: git show acda463:reports/harvest-old/20261022_233300+0200-batch.md

## Scope

state-machine-tick.sh per-scenario check + new status; generate-consolidated-proposals.sh status vocabulary; Rule 13 protocol steps; procedure-details.md note. Needs a real test of the tick script.

## Approval log

- 2026-10-22T23:38:42+0200 — MANDATE issued by main-agent@ai-maestro-web-scenario-tester (min-approval-requirement: none). Pre-approved: issuer authority >= required approver. No approval request was sent.
