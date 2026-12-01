#!/usr/bin/env bash
# Helper for a live demonstration of the checker against VAmPI in demo/vampi.
# Every step prints the command it runs, so the audience sees the real tool.
#
#   ./demo/demo.sh start [secure|vulnerable]   start VAmPI on 127.0.0.1:5000
#   ./demo/demo.sh coverage                     run the policy coverage check
#   ./demo/demo.sh check                        run the access-control checker
#   ./demo/demo.sh guard                        show the refusal of a non-local target
#   ./demo/demo.sh report                       print the Markdown report of the last check
#   ./demo/demo.sh restore                      undo edits to demo/vampi (git checkout)
#   ./demo/demo.sh stop                         stop VAmPI
#
# Set PYTHON to use another interpreter (default: python).

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT" || exit 2
PY="${PYTHON:-python}"
BASE="http://127.0.0.1:5000"
OUT="out/demo"
PIDFILE="/tmp/vampi-demo.pid"
LOG="/tmp/vampi-demo.log"

show() { printf '\n\033[1m$ %s\033[0m\n\n' "$*"; "$@"; }

stop_api() {
  # VAmPI runs Flask's reloader, which starts a child process: stop both.
  if [ -f "$PIDFILE" ]; then
    pid="$(cat "$PIDFILE")"
    pkill -P "$pid" 2>/dev/null
    kill "$pid" 2>/dev/null
    rm -f "$PIDFILE"
  fi
  for i in $(seq 1 10); do
    curl -s -o /dev/null "$BASE/" || { echo "VAmPI is not running."; return 0; }
    sleep 1
  done
  echo "Something else is still answering at $BASE. Stop it before starting VAmPI."
  return 1
}

case "${1:-}" in
  start)
    mode="${2:-secure}"
    case "$mode" in
      secure) flag=0 ;;
      vulnerable) flag=1 ;;
      *) echo "usage: $0 start [secure|vulnerable]"; exit 2 ;;
    esac
    stop_api > /dev/null || { stop_api; exit 1; }
    (cd demo/vampi && vulnerable=$flag nohup "$PY" app.py > "$LOG" 2>&1 & echo $! > "$PIDFILE")
    for i in $(seq 1 30); do
      if curl -sf "$BASE/" > /dev/null; then
        echo "VAmPI is running in $mode mode at $BASE (code from demo/vampi)."
        exit 0
      fi
      sleep 1
    done
    echo "VAmPI did not start. Log:"; cat "$LOG"; exit 1
    ;;
  stop)
    stop_api
    ;;
  coverage)
    show "$PY" -m checker.coverage --openapi "$BASE/openapi.json" \
      --policy policies/vampi-policy.yaml --out "$OUT/coverage"
    rc=$?; echo; echo "Exit code: $rc  (0 = every operation tested or exempt, 1 = gaps)"; exit $rc
    ;;
  check)
    show "$PY" -m checker.live --base-url "$BASE" --target targets/vampi.yaml \
      --policy policies/vampi-policy.yaml --out "$OUT/report"
    rc=$?; echo; echo "Exit code: $rc  (0 = no violation, 1 = violation confirmed, 2 = refused)"
    echo "Reports: $OUT/report/report.md and $OUT/report/report.json"; exit $rc
    ;;
  guard)
    show "$PY" -m checker.live --base-url http://203.0.113.10 --target targets/vampi.yaml \
      --policy policies/vampi-policy.yaml --out "$OUT/guard"
    rc=$?; echo; echo "Exit code: $rc  (2 = refused before sending any request)"; exit 0
    ;;
  report)
    if [ -f "$OUT/report/report.md" ]; then cat "$OUT/report/report.md"; else echo "Run ./demo/demo.sh check first."; fi
    ;;
  restore)
    show git checkout -- demo/vampi && echo "demo/vampi restored. Restart VAmPI to load the code: ./demo/demo.sh start"
    ;;
  *)
    sed -n '2,13p' "$0" | sed 's/^# \{0,1\}//'; exit 2
    ;;
esac
