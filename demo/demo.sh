#!/usr/bin/env bash
# Helper for a live demonstration of the checker. Every step prints the command
# it runs, so the audience sees the real tool.
#
# VAmPI (demo/vampi, port 5000):
#   ./demo/demo.sh start [secure|vulnerable]   start VAmPI
#   ./demo/demo.sh coverage                     run the policy coverage check
#   ./demo/demo.sh check                        run the access-control checker
#   ./demo/demo.sh report                       print the Markdown report of the last check
#   ./demo/demo.sh stop                         stop VAmPI
#
# MoMo Wallet Demo (demo/momo, port 5001), a synthetic mobile money API:
#   ./demo/demo.sh momo start [secure|flawed]   start the wallet API
#   ./demo/demo.sh momo coverage | check | report | stop
#
# Both:
#   ./demo/demo.sh guard                        show the refusal of a non-local target
#   ./demo/demo.sh restore                      undo edits to demo/ (git checkout)
#
# Set PYTHON to use another interpreter (default: python).

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT" || exit 2
PY="${PYTHON:-python}"

if [ "${1:-}" = "momo" ]; then
  shift
  APP="MoMo Wallet Demo"; DIR="demo/momo"; BASE="http://127.0.0.1:5001"
  FLAGVAR="flawed"; BAD="flawed"; NAME="momo"; PREFIX="$0 momo"
else
  APP="VAmPI"; DIR="demo/vampi"; BASE="http://127.0.0.1:5000"
  FLAGVAR="vulnerable"; BAD="vulnerable"; NAME="vampi"; PREFIX="$0"
fi
TARGET="targets/$NAME.yaml"
POLICY="policies/$NAME-policy.yaml"
OUT="out/demo/$NAME"
PIDFILE="/tmp/$NAME-demo.pid"
LOG="/tmp/$NAME-demo.log"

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
    curl -s -o /dev/null "$BASE/" || { echo "$APP is not running."; return 0; }
    sleep 1
  done
  echo "Something else is still answering at $BASE. Stop it before starting $APP."
  return 1
}

case "${1:-}" in
  start)
    mode="${2:-secure}"
    if [ "$mode" = "secure" ]; then flag=0
    elif [ "$mode" = "$BAD" ]; then flag=1
    else echo "usage: $PREFIX start [secure|$BAD]"; exit 2
    fi
    stop_api > /dev/null || { stop_api; exit 1; }
    (cd "$DIR" && env "$FLAGVAR=$flag" PORT="${BASE##*:}" nohup "$PY" app.py < /dev/null > "$LOG" 2>&1 & echo $! > "$PIDFILE")
    for i in $(seq 1 30); do
      if curl -sf "$BASE/" > /dev/null; then
        echo "$APP is running in $mode mode at $BASE (code from $DIR)."
        exit 0
      fi
      sleep 1
    done
    echo "$APP did not start. Log:"; cat "$LOG"; exit 1
    ;;
  stop)
    stop_api
    ;;
  coverage)
    show "$PY" -m checker.coverage --openapi "$BASE/openapi.json" \
      --policy "$POLICY" --out "$OUT/coverage"
    rc=$?; echo; echo "Exit code: $rc  (0 = every operation tested or exempt, 1 = gaps)"; exit $rc
    ;;
  check)
    show "$PY" -m checker.live --base-url "$BASE" --target "$TARGET" \
      --policy "$POLICY" --out "$OUT/report"
    rc=$?; echo; echo "Exit code: $rc  (0 = no violation, 1 = violation confirmed, 2 = refused)"
    echo "Reports: $OUT/report/report.md and $OUT/report/report.json"; exit $rc
    ;;
  guard)
    show "$PY" -m checker.live --base-url http://203.0.113.10 --target "$TARGET" \
      --policy "$POLICY" --out "$OUT/guard"
    rc=$?; echo; echo "Exit code: $rc  (2 = refused before sending any request)"; exit 0
    ;;
  report)
    if [ -f "$OUT/report/report.md" ]; then cat "$OUT/report/report.md"; else echo "Run $PREFIX check first."; fi
    ;;
  restore)
    show git checkout -- demo && echo "demo/ restored. Restart the API to load the code."
    ;;
  *)
    sed -n '2,21p' "$0" | sed 's/^# \{0,1\}//'; exit 2
    ;;
esac
