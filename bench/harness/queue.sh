#!/usr/bin/env bash
# queue.sh <jobs file> [parallel]: run a list of jobs, each line "task condition [skill dir]".
# Three at a time by default; each run holds a Claude Code session and, at times, a browser.
here="$(cd "$(dirname "$0")" && pwd)"
xargs -P "${2:-3}" -L 1 "$here/run.sh" < "${1:?jobs file}"
