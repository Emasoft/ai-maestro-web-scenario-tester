---
trdd-id: WY5X8LYD
title: Scenario screenshots and raw output to reports_dev, final reports tracked and sanitized
column: complete
status: archived
created: 2027-01-01T18:10:41+0100
updated: 2027-01-01T19:23:46+0100
current-owner: main-agent@ai-maestro-web-scenario-tester
created-by: main-agent@ai-maestro-web-scenario-tester
task-type: refactor
min-approval-requirement: none
assignee: main-agent@ai-maestro-web-scenario-tester
mandate: true
mandated-by: none
approved: true
approval-judge: main-agent@ai-maestro-web-scenario-tester
approval-datetime: 2027-01-01T18:10:41+0100
implementation-commits: [675ac56, b645a71, 6323437, e3a25ab]
---

# Scenario screenshots and raw output to reports_dev, final reports tracked and sanitized

GitHub issue #6 (owner decision, 2026-10-29).

## Approval log

- 2027-01-01T18:10:41+0100 — MANDATE issued by main-agent@ai-maestro-web-scenario-tester (min-approval-requirement: none). Pre-approved: issuer authority >= required approver. No approval request was sent.
- 2027-01-01T18:18:33+0100 — column → human_review by main-agent@ai-maestro-web-scenario-tester. Implemented and tested; waits for the owner push decision.
- 2027-01-01T19:23:46+0100 — COMPLETE by user. Work done and tested; owner approved publishing on 2027-01-01 (v0.1.12)..

## STATE — READ THIS FIRST ON RESUME (authoritative) — 2027-01-01

DONE in 675ac56 (scripts, tests), b645a71 (rules, agents, skills, README), 6323437 (this repo stops ignoring reports/).
- Owner request (2027-01-01): "Continue with the open GitHub issues: take the next issue, fix it and finish it." Issue #6 carries the owner decision of 2026-10-29.
- Decision: screenshots and raw output go to reports_dev/<component>/ (ignored), final reports and proposals stay in reports/<component>/ (tracked). Every commit under reports/ goes through the Rule 14 sanitize gate, which fails closed.
- Decision: the sanitizer URL in the issue is dead (404), so the rule names the reports-sanitizer plugin instead. It is not vendored: it needs bun and a TypeScript core.
- Decision: report names stay SCEN-NNN_<ts>.report.md, not the timestamp-first form of the issue, because the improve and implement skills glob that pattern.
- The 27 files of this repo that were under reports/ are now under reports_dev/ with the same names (TRDD-PINOOY2C cites reports/harvest-old/, now reports_dev/harvest-old/).
- NEXT ACTION: none in code. Push needs the owner; issue #6 is closed after the push.
- e3a25ab: projects set up before the split are warned about an old helper path or old screenshots before reports/ is un-ignored; the runner and smoke tester check the ignore line themselves. The sanitize gate is a rule agents follow, not an enforced hook.
- Owner approval, 2027-01-01: "ensure to synch this project with the github repo. if ahead commit and publish." Goes out with v0.1.12.

## Acceptance checklist

- [x] Screenshots and raw output go to the ignored reports_dev/ (675ac56, b645a71, tested)
- [x] Reports pass the sanitize gate before a commit (Rule 14, exercised in a scratch repo)
- [x] Projects set up earlier are warned before reports/ is un-ignored (e3a25ab, tested)
