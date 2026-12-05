#!/usr/bin/env bash
# One bench run: a task, with or without the skill.
#
#   bench/harness/run.sh <task id> <condition> [skill dir]
#     condition: base (no skill), or a label for a skill version (e.g. v2e)
#
# Runs Claude Code headless (VR_MODEL / VR_EFFORT, default claude-opus-5-5 at xhigh)
# in a fresh workspace holding only the task's files, in safe mode (no CLAUDE.md,
# memory, skills, plugins, hooks or MCP servers) with only file and shell tools. The
# skill condition gets SKILL.md appended to the system prompt and the skill folder
# added as a readable directory; base gets neither. Everything else is the same.
#
# The published results were run inside a network-isolated sandbox (only the Claude
# API reachable, the agent seeing nothing but its workspace and the skill). This
# portable version has no sandbox, so the agent can read other files on the machine
# and reach the network; run it in a container or VM for a clean comparison.
#
# Needs: claude (Claude Code), python3, and Python Playwright with Chromium for the
# agents and for measure.py (pip install playwright && playwright install chromium).
# Results: bench/runs-local/<task>-<condition>/
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
task="${1:?task id}"
cond="${2:?condition}"
skill="${3:-}"
tdir="$here/tasks/$task"
[[ -f "$tdir/request.md" ]] || { echo "no task $task" >&2; exit 2; }
[[ "$cond" == base || -d "$skill" ]] || { echo "condition $cond needs a skill dir" >&2; exit 2; }
[[ -n "$skill" ]] && skill="$(cd "$skill" && pwd)"

run="$here/runs-local/$task-$cond"
rm -rf "$run"
ws="$(mktemp -d "${TMPDIR:-/tmp}/vr-$task-$cond-XXXX")"
mkdir -p "$run" "$ws/out" "$ws/tmp"
[[ -d "$tdir/files" ]] && cp -a "$tdir/files/." "$ws/"
note="$(sed 's#/home/scientist/project#the current folder#' "$here/harness/bench-note.md")"
prompt="$(cat "$tdir/request.md")

---
$note"

sysargs=() dirargs=()
if [[ "$cond" != base ]]; then
  body="$(python3 -c 'import re,sys;print(re.sub(r"\A---\n.*?\n---\n","",open(sys.argv[1]).read(),flags=re.S))' "$skill/SKILL.md")"
  sysargs=(--append-system-prompt "Use this skill for the request that follows. Its folder is $skill (read-only): paths in it are relative to that folder, and its scripts run from there, for example \`python3 $skill/scripts/pathfind.py data.csv\`.

<skill name=\"visual-representations\">
$body
</skill>")
  dirargs=(--add-dir "$skill")
fi

model="${VR_MODEL:-claude-opus-5-5}"
effort="${VR_EFFORT:-xhigh}"
printf '{"model": "%s", "effort": "%s", "condition": "%s"}\n' "$model" "$effort" "$cond" >"$run/run-settings.json"
(cd "$ws" && claude -p "$prompt" --model "$model" --effort "$effort" "${sysargs[@]}" "${dirargs[@]}" \
  --safe-mode --strict-mcp-config --disable-slash-commands \
  --tools Bash Read Write Edit Glob Grep --allowedTools Bash Read Write Edit Glob Grep \
  --permission-mode dontAsk --max-budget-usd "${VR_BUDGET:-12}" --no-session-persistence \
  --output-format stream-json --verbose </dev/null >"$run/transcript.jsonl" 2>"$run/stderr.log") || true

cp -a "$ws/out" "$run/out" 2>/dev/null || true
python3 - "$run" <<'EOF'
import json, sys, pathlib
run = pathlib.Path(sys.argv[1])
res = {}
for line in (run / "transcript.jsonl").read_text(errors="replace").splitlines():
    try:
        e = json.loads(line)
    except Exception:
        continue
    if e.get("type") == "result":
        res = e
(run / "result.json").write_text(json.dumps({k: res.get(k) for k in ("subtype", "is_error", "duration_ms", "num_turns", "total_cost_usd", "result")}, indent=1))
print(run.name, res.get("subtype"), res.get("total_cost_usd"), res.get("num_turns"))
EOF
