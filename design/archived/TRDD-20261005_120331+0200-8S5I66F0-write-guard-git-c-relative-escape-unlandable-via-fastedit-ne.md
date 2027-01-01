---
trdd-id: 8S5I66F0
title: Write-guard git -C relative escape unlandable via fastedit - needs manual edit or mandate exemption
column: complete
status: archived
created: 2026-10-05T12:03:31+0200
updated: 2027-01-01T19:23:42+0100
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
unblock-when: []

pre-block-column: 
blocked-by: []

implementation-commits: [e92050c, c6a7a5a]
---

# Write-guard git -C relative escape unlandable via fastedit - needs manual edit or mandate exemption

## Approval log

- 2026-10-05T12:03:31+0200 — MANDATE issued by main-agent@ai-maestro-web-scenario-tester (min-approval-requirement: none). Pre-approved: issuer authority >= required approver. No approval request was sent.
- 2026-10-05T12:03:49+0200 — column → todo by main-agent@ai-maestro-web-scenario-tester (session-initiated; recorded as 'user' in error and corrected 2026-10-05 — no user approval took place). Security defect parked on tooling mandate - awaiting user decision
- 2026-10-05T12:06:43+0200 — column → blocked by main-agent@ai-maestro-web-scenario-tester. Session-initiated: awaiting user hand-edit or mandate exemption; no agent can pull this
- 2027-01-01T18:00:42+0100 — column → human_review by main-agent@ai-maestro-web-scenario-tester. User asked on 2027-01-01 to fix the next open issue; fix landed in e92050c. Waits for the user push decision. Cleared blocked-by (--clear-blocker override).
- 2027-01-01T19:23:42+0100 — COMPLETE by user. Work done and tested; owner approved publishing on 2027-01-01 (v0.1.12)..

## STATE — why this is parked

The defect: scripts/amwst_subagent-write-guard.sh check 2 (~L320) filters git -C paths through grep -E '^/' so relative paths (git -C ../..) and ~ paths are skipped — a live escape from a worktree to the parent repo. Fix verified by MEASURE (A1/A2) but UNLANDABLE with the mandated fastedit tooling: no symbol spans the Bash) case arm, and fastedit's anchored editor cannot delete the grep -E '^/' line (deletion-in-snippet is refused by design). Two refusals reported verbatim in session 2026-10-05. NEXT ACTION: user hand-edits (replacement block in session proposal) or grants a one-line tooling-mandate exemption for this file. The proposed fix reuses looks_like_path + resolve_against_cwd exactly like checks 1 and 3; review round (2 forks + measure) approved the approach with the note that the hole is narrowed, not closed (bare-word and quoted-var git -C still escape extraction — pre-existing, shared with the cd check).
UPDATE 2026-10-05: a real GitHub issue now tracks this defect (blocked-by gh:...#5); the previously recorded gh:...#1 ref was fabricated (issue #1 is FLEET-STATUS) and is corrected. The blocker-probe is anchored to the git repo root and keys on exit-0 of grep -cF (any count >0 exits 0); it tracks the file at its current path — if the guard file is renamed or restructured, the probe must be re-targeted, not silenced. LIMITATION (review 2026-10-05): the exit-0 predicate CANNOT distinguish 'fix landed' (grep exit 1, count 0) from 'probe broken' (missing file, grep exit 2) — both read cleared — a cleared reading is ambiguous: check grep's EXIT CODE (1 = fix landed, 2 = probe broken), never the word 'cleared' alone. Failure mode (measured): outside a git repo the probe resolves b to /scripts/amwst_subagent-write-guard.sh — if that root path exists on a host, grep reads the WRONG file and could exit 0 (fail-into-holding, the safe direction, by accident). CARD FROZEN until the fix lands or the user decides — wording polish has hit diminishing returns (review round 6). The probe only clears under the DELETE-AND-REPLACE fix shape (removing the grep -E '^/' line from check 2). If the fix lands as the additive check-2b shape prescribed on gh:...#5, that line survives and the probe reads holding forever — re-target the needle (e.g. count occurrences of the 2b marker comment) or retire the probe at fix time. Unblock paths: (a) user hand-edit, (b) user grants a fastedit-mandate exemption, (c) the fix lands per gh:...#5 and closes that issue with the fix commit reference (the binding condition is the closeout, not the landing).
UPDATE 2027-01-01 (supersedes everything above): FIXED in e92050c, delete-and-replace shape, applied with fastedit 0.8.0 (--lines), so the tooling blocker no longer exists. New tests failed before the fix and pass after; full suite 64 passed. NEXT ACTION: none in code; issue #5 closes by itself when the commit is pushed (Fixes #5), and the push waits for the user. Then move to complete. Still unchecked by the guard: quoted or variable git -C targets, -C after another git option, bare words.
UPDATE 2027-01-01 (2): c6a7a5a closes two more fail-open paths found by the review of e92050c (long commands skipped the cp/mkdir/sed checks; payloads over the OS argument limit crashed the guard). Guard tests: 51 pass. The known misses are listed in references/write-guard-rule.md.
- Owner approval, 2027-01-01: "ensure to synch this project with the github repo. if ahead commit and publish." Goes out with v0.1.12.

## Replacement block (land this in place of check 2's `grep -E '^/'` filter; survives session loss)

<!-- markdownlint-disable MD010 -->

```
	# 2b. `git -C ../..` — relative and `~` paths are skipped by check 2's absolute-only
	#     filter; they were unchecked until 2026-10-05 and were a live escape (a worktree
	#     subagent could reach the parent repo). Resolved against the payload's cwd
	#     exactly like the cd check.
	while IFS= read -r git_path; do
		[ -z "$git_path" ] && continue
		looks_like_path "$git_path" || continue
		resolved=$(resolve_against_cwd "$git_path") ||
			block "Bash 'git -C' to unresolvable relative dir (no cwd in hook payload): $git_path"
		is_allowed_path "$resolved" || block "Bash 'git -C' references forbidden dir: $resolved"
	done < <(
		echo "$CMD_SCAN" |
			grep -oE 'git[[:space:]]+-C[[:space:]]+[^[:space:]&|;()"'"'"']+' |
			sed -E 's/^git[[:space:]]+-C[[:space:]]+//' |
			grep -vE '^/' ||
			true
	)
```

<!-- markdownlint-enable MD010 -->

Option A (hand-edit): delete the `grep -E '^/' ||` line from check 2's pipeline, add the `looks_like_path`/`resolve_against_cwd` loop above as check 2b inside the `Bash)` case arm after check 2's `done < <(...)`. Option B (session agent with exemption): same content.
Verified by an independent measure agent (session 2026-10-05): extraction yields `../..` from `git -C ../.. status`; helpers at L146/L161; resolution blocks when HOOK_CWD absent.

## Acceptance checklist

- [x] Relative and ~ paths after git -C are blocked outside the project (e92050c; tests failed before, pass after)
- [x] Long commands and oversized payloads no longer skip the checks (c6a7a5a, tested)
- [x] Known misses are listed in references/write-guard-rule.md
