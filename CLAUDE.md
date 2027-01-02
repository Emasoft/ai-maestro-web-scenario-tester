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
