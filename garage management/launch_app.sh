#!/usr/bin/env bash
# Garage Management - One-click App Launcher

set -e

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
URL="http://localhost:8001"
HEALTH_URL="http://127.0.0.1:8001/api/health"

is_server_up() {
  python3 -c "import urllib.request; urllib.request.urlopen('$HEALTH_URL', timeout=1)" >/dev/null 2>&1
}

if ! is_server_up; then
  cd "$DIR"
  nohup python3 -m uvicorn garage_management:app --host 0.0.0.0 --port 8001 > "$DIR/server.log" 2>&1 &
  for _ in $(seq 1 25); do
    if is_server_up; then
      break
    fi
    sleep 0.2
  done
fi

if command -v code >/dev/null 2>&1; then
  nohup code "$DIR" "$DIR/garage_management.py" "$DIR/static/index.html" >/dev/null 2>&1 &
fi

if command -v brave-browser >/dev/null 2>&1; then
  nohup brave-browser --app="$URL" >/dev/null 2>&1 &
elif command -v google-chrome >/dev/null 2>&1; then
  nohup google-chrome --app="$URL" >/dev/null 2>&1 &
else
  nohup xdg-open "$URL" >/dev/null 2>&1 &
fi

