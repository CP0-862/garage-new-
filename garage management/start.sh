#!/usr/bin/env bash
# Garage Management System - Start Script

set -e

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
cd "$DIR"

# Stop any previous instance on port 8001 so restarting in VS Code works cleanly
pkill -f "uvicorn garage_management:app" >/dev/null 2>&1 || true
sleep 0.3

LOCAL_IP=$(hostname -I | awk '{print $1}')

echo "=========================================================="
echo " Starting Garage Management API (Login Module)"
echo "=========================================================="
echo " Desktop Link:   http://localhost:8001"
echo " API Docs Link:  http://localhost:8001/docs"
if [ -n "$LOCAL_IP" ]; then
  echo " Network Link:   http://${LOCAL_IP}:8001"
fi
echo "=========================================================="

python3 -m uvicorn garage_management:app --host 0.0.0.0 --port 8001 --reload

