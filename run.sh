#!/bin/sh
set -e
SCRIPT_DIR="$(dirname "$0")"
ROOT_DIR="$(cd "$SCRIPT_DIR" && pwd)"
BACKEND_DIR="$ROOT_DIR/backend"
mkdir -p "$BACKEND_DIR/output"
cd "$BACKEND_DIR"
PYTHON_BIN="python3"
if [ -x "$BACKEND_DIR/.venv/bin/python3" ]; then PYTHON_BIN="$BACKEND_DIR/.venv/bin/python3"; elif [ -x "$ROOT_DIR/.venv/bin/python3" ]; then PYTHON_BIN="$ROOT_DIR/.venv/bin/python3"; fi
"$PYTHON_BIN" -c "import fpdf" 2>/dev/null || "$PYTHON_BIN" -m pip install fpdf2
echo "Starting SuperApp at http://127.0.0.1:8080"
exec "$PYTHON_BIN" -u "$BACKEND_DIR/server.py"
