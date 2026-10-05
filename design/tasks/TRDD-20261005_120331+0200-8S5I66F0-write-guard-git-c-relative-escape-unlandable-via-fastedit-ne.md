---
trdd-id: 8S5I66F0
title: Write-guard git -C relative escape unlandable via fastedit - needs manual edit or mandate exemption
column: todo
status: tasked
created: 2026-10-05T12:03:31+0200
updated: 2026-10-05T12:04:02+0200
current-owner: main-agent@ai-maestro-web-scenario-tester
created-by: main-agent@ai-maestro-web-scenario-tester
task-type: bugfix
min-approval-requirement: none
assignee: main-agent@ai-maestro-web-scenario-tester
mandate: true
mandated-by: none
approved: true
approval-judge: main-agent@ai-maestro-web-scenario-tester
approval-datetime: 2026-10-05T12:03:31+0200
---

# Write-guard git -C relative escape unlandable via fastedit - needs manual edit or mandate exemption

## Approval log

- 2026-10-05T12:03:31+0200 — MANDATE issued by main-agent@ai-maestro-web-scenario-tester (min-approval-requirement: none). Pre-approved: issuer authority >= required approver. No approval request was sent.
- 2026-10-05T12:03:49+0200 — column → todo by user. Security defect parked on tooling mandate - surfaced to user

## STATE — why this is parked

The defect: scripts/amwst_subagent-write-guard.sh check 2 (~L320) filters git -C paths through grep -E '^/' so relative paths (git -C ../..) and ~ paths are skipped — a live escape from a worktree to the parent repo. Fix verified by MEASURE (A1/A2) but UNLANDABLE with the mandated fastedit tooling: no symbol spans the Bash) case arm, and fastedit's anchored editor cannot delete the grep -E '^/' line (deletion-in-snippet is refused by design). Two refusals reported verbatim in session 2026-10-05. NEXT ACTION: user hand-edits (replacement block in session proposal) or grants a one-line tooling-mandate exemption for this file. The proposed fix reuses looks_like_path + resolve_against_cwd exactly like checks 1 and 3; review round (2 forks + measure) approved the approach with the note that the hole is narrowed, not closed (bare-word and quoted-var git -C still escape extraction — pre-existing, shared with the cd check).
