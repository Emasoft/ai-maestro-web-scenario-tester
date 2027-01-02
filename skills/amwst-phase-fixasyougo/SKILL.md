---
name: amwst-phase-fixasyougo
description: >-
  The FIX-AS-YOU-GO phase of a UI scenario run — when a step fails because the app
  under test has a real bug, diagnose from real data, fix the root cause, rebuild,
  and retry the same step, cheaply. The amwst-scenario-runner loads this when a
  step assertion fails. Covers scoped source reading, the amwst-leantool.py
  errors-only wrappers for test/lint/typecheck and for logs, and the
  diagnose→fix→rebuild→retry loop. Distinct from the proposals phase.
disable-model-invocation: false
---

# Phase: FIX-AS-YOU-GO — fix the app bug, then resume

A step failed. First re-read the scoped snapshot to rule out a flaky selector; if
the app genuinely has a bug, fix the ROOT cause — no workarounds, no skipped steps
(fail-fast). Keep diagnosis context-cheap (this runs mid-scenario, every retained
blob rides forward).

## 1. Diagnose from real data — scoped, never whole files
- Read ONLY the failing step's block: `amwst-scenario-step.sh <scen.md> S<NNN>`.
- Read server logs with the lean wrapper — error lines only, never `tail`/`cat`:
  ```bash
  python3 "${CLAUDE_PLUGIN_ROOT}/scripts/amwst-leantool.py" log <logfile>
  ```
- Read the relevant SOURCE scoped: locate the symbol (your editor's symbol search
  / grep → file:line), then Read just that range with offset/limit. A whole
  >300-line file read rides forward in context every turn. Do NOT add an MCP server
  just for reads.
- Re-take a fresh SCOPED snapshot of the failing region.
- Read the app's API (`GET` only) when it helps to find the cause. Never call it to
  produce the result that the broken step should have produced (Rule 6).

Then open a TRDD on the app bug, one per bug: `trddgrep <pattern>` to find an existing card,
else `trddgrep new --title "<symptom, no colon>" --task-type bugfix --body "<text>"`. Content and the
case without `trddgrep`: Rule 4. Then go on with the fix.

## 2. Fix the root cause
Edit the app source with the Edit tool. Check your fix with the lean wrappers
(errors-only — never the raw tool's pass/progress/banner flood):
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/amwst-leantool.py" tsc      # or: eslint | vitest | pytest
```
Each prints a count + one line per error and mirrors the tool's exit code (it never
swallows a real failure).

## 3. Rebuild + retry
If the fixed artifact is re-read at run time (a skill, rule, prompt or plugin
file), hot-swap it and retry the step without rebuild/restart; rebuild only
when the fix needs it. Fix only what blocks the current step — no gold-plating.

Run the project's build + restart commands (from `tests/scenarios/scenarios.config.json`
or the conventional command for the stack), wait for health, then retry the SAME
step from the same state. Loop diagnose→fix→rebuild→retry until it passes (no
attempt cap).

**Not fixable** (cause not found, fix too big for the current branch, needs a decision or
access you do not have): stop the whole scenario. Run no further step, never go around the
bug. Clean up, report `FAIL` with the blocked step and the TRDD (Rule 4).

## 4. Record it
- In the report: `file:line`, the root cause, the TRDD id, and the step id that verified the fix.
- In the TRDD: the fix commit.
- In the runner's MEMORY: a one-line pattern so the next run recognises it instantly.

Then return to `amwst-phase-execute` and continue with the next step.

## Not your job
The 11th-HOUR improvement PROPOSALS are written by a SEPARATE agent
(`amwst-scenario-proposer`, skill `amwst-phase-proposals`) AFTER the run — never
mix proposal-writing into this fix loop.

## Done when

- [ ] The previously failing step passes after the root-cause fix.
- [ ] A TRDD on the bug names the cause and the fix commit (without `trddgrep`: the report does).
- [ ] The fix is recorded (report `file:line` + verifying step id, and a one-line MEMORY pattern).
- [ ] Execution resumes at the next step (back in `amwst-phase-execute`), or the scenario stopped with `FAIL` because the bug cannot be fixed.
