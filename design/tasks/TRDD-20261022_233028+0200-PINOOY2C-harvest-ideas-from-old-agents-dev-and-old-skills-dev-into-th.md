---
trdd-id: PINOOY2C
title: Harvest ideas from old_agents_dev and old_skills_dev into the plugin
column: dev
status: tasked
created: 2026-10-22T23:30:28+0200
updated: 2026-10-22T23:30:28+0200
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

- PHASE: 1 of 3 (read-only comparison) — IN PROGRESS: six workers dispatched 2026-10-22 (groups runner, parallel, implementer, rules-step-capture, authoring, batch), one report each under `reports/harvest-old/`. Do NOT re-dispatch them.
- NEXT ACTION: integrity check first — the old folders are NOT git-tracked, so verify they are unchanged: `shasum -c`-style compare against `reports/harvest-old/old-folders-baseline.sha` (taken just after dispatch) plus `find old_agents_dev old_skills_dev -newer docs_dev/harvest-old-worker-spec.md` (catches edits before the baseline); `git status` must show no plugin changes. Then: confirm all six reports exist (re-run any missing group); then phase 2 — treat every worker "harvest" verdict as a lead, confirm absence with a plugin-wide search (`skills/`, `agents/`, `scripts/`, `references/`, commands, README) before it enters the checklist, spot-check one "moved" citation per report, and merge ideas two groups harvested into different files.
- No blocker. The previously uncommitted working-tree edits (amwst- renames, a 14→15 rule-count change) were committed in 504bcb8; the inconsistent 15 count was reverted to 14 in a27adba (canonical doc: Rule 0 preamble + Rules 1-14).
- `old_agents_dev/` and `old_skills_dev/` are READ-ONLY (user directive). Never edit, move or delete them.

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

(filled in phase 2)

## Approval log

- 2026-10-22T23:30:28+0200 — MANDATE issued by main-agent@ai-maestro-web-scenario-tester (min-approval-requirement: none). Pre-approved: issuer authority >= required approver. No approval request was sent.
