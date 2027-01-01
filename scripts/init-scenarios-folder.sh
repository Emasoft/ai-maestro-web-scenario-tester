#!/bin/sh
# ──────────────────────────────────────────────────────────────────────────
# init-scenarios-folder.sh — bootstrap a fresh consumer's scenarios folder.
#
# Idempotent: re-running never clobbers a file the user has already filled in
# (config, helpers stub, scenario files). It only CREATES what is missing and
# REFRESHES the engine scripts + the canonical rules doc (which the plugin owns).
#
# What it does in ${CLAUDE_PROJECT_DIR}/<scenariosDir>/ (default tests/scenarios):
#   1. Copy SCENARIOS_TESTS_RULES.md from ${CLAUDE_PLUGIN_ROOT}/references/.
#   2. Seed NEXT_SCEN_NUMBER=1 (only if absent).
#   3. Create state/, state-backups/, fixtures/git/, scripts/, and at the project
#      root reports/scenarios-runner/ + reports_dev/scenarios-runner/screenshots/.
#   4. Copy (default) or symlink (--link) the shared engine scripts from
#      ${CLAUDE_PLUGIN_ROOT}/scripts/.
#   5. Write a starter scenarios.config.json from the template (only if absent).
#   6. Stub a project helpers script from the template (only if absent).
#   7. Ensure the consumer .gitignore ignores reports_dev/ (screenshots and raw
#      output) and the write-guard's run sentinel (.claude/scenario_is_running.json).
#      The write-guard itself ships WITH the
#      plugin (hooks/hooks.json -> scripts/amwst_subagent-write-guard.sh) and is
#      sentinel-gated, so there is NOTHING to install into the consumer here.
#
# Usage:
#   sh init-scenarios-folder.sh                 # copy engine scripts (default)
#   sh init-scenarios-folder.sh --link          # symlink engine scripts instead
#   sh init-scenarios-folder.sh --scenarios-dir tests/e2e   # override scenariosDir
#
# Cross-platform POSIX sh — no bashisms.
# ──────────────────────────────────────────────────────────────────────────

set -eu

# ---- Resolve the plugin root (where this script + bundled content live) ----
# Prefer ${CLAUDE_PLUGIN_ROOT} (set when invoked inside Claude Code). Fall back
# to deriving it from this script's own location so the script also runs by hand.
if [ -n "${CLAUDE_PLUGIN_ROOT:-}" ]; then
	PLUGIN_ROOT="$CLAUDE_PLUGIN_ROOT"
else
	SELF_DIR=$(cd "$(dirname "$0")" && pwd)
	PLUGIN_ROOT=$(cd "$SELF_DIR/.." && pwd)
fi

# ---- Resolve the consumer project root ----
if [ -n "${CLAUDE_PROJECT_DIR:-}" ]; then
	PROJECT_DIR="$CLAUDE_PROJECT_DIR"
else
	PROJECT_DIR=$(pwd)
fi

# ---- Parse args ----
LINK_MODE=0
SCENARIOS_DIR_REL="tests/scenarios"
while [ $# -gt 0 ]; do
	case "$1" in
	--link)
		LINK_MODE=1
		shift
		;;
	--scenarios-dir)
		SCENARIOS_DIR_REL="$2"
		shift 2
		;;
	-h | --help)
		sed -n '2,30p' "$0"
		exit 0
		;;
	*)
		echo "init-scenarios-folder: unknown arg: $1" >&2
		exit 2
		;;
	esac
done

PLUGIN_SCRIPTS="$PLUGIN_ROOT/scripts"
PLUGIN_REFS="$PLUGIN_ROOT/references"
SCEN_DIR="$PROJECT_DIR/$SCENARIOS_DIR_REL"

echo "[init-scenarios] plugin root : $PLUGIN_ROOT"
echo "[init-scenarios] project root: $PROJECT_DIR"
echo "[init-scenarios] scenarios   : $SCEN_DIR"

# Sanity: the bundled content must exist.
if [ ! -d "$PLUGIN_SCRIPTS" ] || [ ! -d "$PLUGIN_REFS" ]; then
	echo "[init-scenarios] ERROR: plugin scripts/ or references/ not found under $PLUGIN_ROOT" >&2
	echo "[init-scenarios]        is CLAUDE_PLUGIN_ROOT set correctly?" >&2
	exit 1
fi

# ---- Step 3 (do dirs first so later steps can write into them) ----
echo "[init-scenarios] creating folders"
for d in \
	"$SCEN_DIR" \
	"$SCEN_DIR/state" \
	"$SCEN_DIR/state-backups" \
	"$SCEN_DIR/fixtures/git" \
	"$SCEN_DIR/scripts" \
	"$SCEN_DIR/scripts/dev-browser-helpers" \
	"$PROJECT_DIR/reports/scenarios-runner" \
	"$PROJECT_DIR/reports_dev/scenarios-runner/screenshots" \
	"$PROJECT_DIR/.claude"; do
	if [ ! -d "$d" ]; then
		mkdir -p "$d"
		echo "[init-scenarios]   + $d"
	fi
done

# ---- Step 1: canonical rules doc (always refresh — the plugin owns it) ----
echo "[init-scenarios] installing SCENARIOS_TESTS_RULES.md"
if [ -f "$PLUGIN_REFS/SCENARIOS_TESTS_RULES.md" ]; then
	cp "$PLUGIN_REFS/SCENARIOS_TESTS_RULES.md" "$SCEN_DIR/SCENARIOS_TESTS_RULES.md"
	echo "[init-scenarios]   = $SCEN_DIR/SCENARIOS_TESTS_RULES.md (refreshed)"
else
	echo "[init-scenarios]   WARN: rules doc missing in plugin references/" >&2
fi

# ---- Step 2: NEXT_SCEN_NUMBER (seed only if absent) ----
if [ ! -f "$SCEN_DIR/NEXT_SCEN_NUMBER" ]; then
	printf '1\n' >"$SCEN_DIR/NEXT_SCEN_NUMBER"
	echo "[init-scenarios]   + NEXT_SCEN_NUMBER=1"
else
	echo "[init-scenarios]   = NEXT_SCEN_NUMBER kept ($(cat "$SCEN_DIR/NEXT_SCEN_NUMBER" 2>/dev/null))"
fi

# ---- Step 4: shared engine scripts (copy or symlink; always refresh) ----
echo "[init-scenarios] installing engine scripts ($([ "$LINK_MODE" -eq 1 ] && echo symlink || echo copy))"
for s in \
	scenario-setup.sh \
	scenario-restore.sh \
	state-machine-tick.sh \
	compress-screenshots.sh \
	master-cleanup.sh \
	generate-consolidated-proposals.sh; do
	src="$PLUGIN_SCRIPTS/$s"
	dst="$SCEN_DIR/scripts/$s"
	if [ ! -f "$src" ]; then
		echo "[init-scenarios]   WARN: engine script missing in plugin: $s" >&2
		continue
	fi
	if [ "$LINK_MODE" -eq 1 ]; then
		ln -sf "$src" "$dst"
	else
		cp "$src" "$dst"
		chmod +x "$dst" 2>/dev/null || true
	fi
	echo "[init-scenarios]   = $s"
done

# ---- Step 5: starter scenarios.config.json (only if absent) ----
CFG="$SCEN_DIR/scenarios.config.json"
if [ ! -f "$CFG" ]; then
	if [ -f "$PLUGIN_REFS/scenarios.config.template.json" ]; then
		cp "$PLUGIN_REFS/scenarios.config.template.json" "$CFG"
		echo "[init-scenarios]   + scenarios.config.json (starter — EDIT IT: see references/scenarios.config.README.md)"
	else
		echo "[init-scenarios]   WARN: config template missing in plugin references/" >&2
	fi
else
	echo "[init-scenarios]   = scenarios.config.json kept (already configured)"
fi

# ---- Step 6: project helpers stub (only if absent) ----
HELPERS_DST="$SCEN_DIR/scripts/dev-browser-helpers/project-helpers.sh"
if [ ! -f "$HELPERS_DST" ]; then
	if [ -f "$PLUGIN_REFS/project-helpers-template.sh" ]; then
		cp "$PLUGIN_REFS/project-helpers-template.sh" "$HELPERS_DST"
		chmod +x "$HELPERS_DST" 2>/dev/null || true
		echo "[init-scenarios]   + dev-browser-helpers/project-helpers.sh (STUB — implement the 3 helpers for your app)"
	else
		echo "[init-scenarios]   WARN: project-helpers template missing in plugin references/" >&2
	fi
else
	echo "[init-scenarios]   = dev-browser-helpers/project-helpers.sh kept"
fi

# ---- Step 7: gitignore the run sentinel and the raw-output folder (idempotent) ----
# The write-guard is shipped BY THE PLUGIN (hooks/hooks.json wires it as a
# plugin-scoped PreToolUse hook -> scripts/amwst_subagent-write-guard.sh). It is
# SENTINEL-GATED: inert unless ${CLAUDE_PROJECT_DIR}/.claude/scenario_is_running.json
# exists, which the run owner (the amwst-run-scenario / amwst-run-scenarios-batch
# skills) creates at run start and deletes at run end. Nothing to install into
# the consumer — we only make sure that runtime sentinel is gitignored.
# reports_dev/ holds every screenshot and raw log, which can show a typed
# password, so it must be ignored BEFORE the first run writes into it (Rule 14).
echo "[init-scenarios] ensuring the run sentinel and reports_dev/ are gitignored"
GITIGNORE="$PROJECT_DIR/.gitignore"
for entry in .claude/scenario_is_running.json reports_dev/; do
	if [ -f "$GITIGNORE" ] && grep -qxF "$entry" "$GITIGNORE" 2>/dev/null; then
		echo "[init-scenarios]   = .gitignore already ignores $entry"
		continue
	fi
	# Append a trailing newline first if the file exists and lacks one, so the
	# new entry never glues onto the last line.
	if [ -f "$GITIGNORE" ] && [ -n "$(tail -c 1 "$GITIGNORE" 2>/dev/null)" ]; then
		printf '\n' >>"$GITIGNORE"
	fi
	printf '%s\n' "$entry" >>"$GITIGNORE"
	echo "[init-scenarios]   + .gitignore <- $entry"
done
# A project set up before the split keeps its helper (step 6) and its old screenshots.
# Un-ignoring reports/ then would make them committable, so warn first.
OLD_SHOTS="reports/scenarios-runner/screenshots"
OLD_LEFT=0
if grep -q "$OLD_SHOTS" "$HELPERS_DST" 2>/dev/null; then
	OLD_LEFT=1
	echo "[init-scenarios]   WARN: $HELPERS_DST still saves screenshots in $OLD_SHOTS; change it to reports_dev/scenarios-runner/screenshots" >&2
fi
if [ -d "$PROJECT_DIR/$OLD_SHOTS" ]; then
	OLD_LEFT=1
	echo "[init-scenarios]   WARN: old screenshots are in $OLD_SHOTS; move them to reports_dev/scenarios-runner/screenshots" >&2
fi
if git -C "$PROJECT_DIR" check-ignore -q reports/scenarios-runner/x.report.md 2>/dev/null; then
	echo "[init-scenarios]   NOTE: git ignores reports/, but final reports are meant to be tracked (Rule 14)."
	if [ "$OLD_LEFT" -eq 1 ]; then
		echo "[init-scenarios]         Keep that line until the screenshot warnings above are fixed."
	else
		echo "[init-scenarios]         Remove that line from .gitignore if you want to commit them."
	fi
fi

# NOTE: scenario .scen.md files are PROJECT-SCOPED artifacts and MUST stay
# git-tracked — this script never gitignores them.

cat <<'WIRING'

────────────────────────────────────────────────────────────────────────────
NEXT STEPS — configure your project
────────────────────────────────────────────────────────────────────────────
The write-guard needs NO wiring: the plugin's hooks/hooks.json already provides
it as a sentinel-gated PreToolUse hook (it is inert outside an active scenario
run; the run owner toggles it via .claude/scenario_is_running.json). See
references/write-guard-rule.md.

  1. Edit tests/scenarios/scenarios.config.json
     (doc: references/scenarios.config.README.md).
  2. Implement the 3 helpers in
     tests/scenarios/scripts/dev-browser-helpers/project-helpers.sh
     and point `helpersScript` in the config at it.
  3. Author your first scenario with the create-scenario skill.
────────────────────────────────────────────────────────────────────────────
WIRING

echo "[init-scenarios] done"
