# Scenario Tests Rules — pointer

## Table of Contents

- [Where the canonical rules live](#where-the-canonical-rules-live)
- [Consumer override location](#consumer-override-location)

## Where the canonical rules live

This skill does **not** carry its own copy of the rules doc. The canonical,
full-length rules text is bundled once at the plugin root:

```text
${CLAUDE_PLUGIN_ROOT}/references/SCENARIOS_TESTS_RULES.md
```

Read that file for the complete spec (the 14 rules plus the Rule 0 preamble), the
scenario file format, the device-emulation presets, the phase/step templates,
the autonomous-batch cron protocol, and the non-negotiable cleanup order.

## Consumer override location

A consuming project MAY override the canonical doc with its own copy at:

```text
${CLAUDE_PROJECT_DIR}/tests/scenarios/SCENARIOS_TESTS_RULES.md
```

(seeded by `init-scenarios-folder.sh` from the bundled copy). Prefer the
consumer copy when it exists; otherwise read the bundled one. A consumer copy
seeded before a bundled update can lag behind it (for example, it may predate
Rule 0.b): diff it against the bundled copy and merge any new rules into it.

A short summary of all 14 rules lives in this skill's `SKILL.md`.
