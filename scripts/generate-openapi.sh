#!/usr/bin/env bash
set -euo pipefail
cd backend
PYTHON="${PYTHON:-python}"
if [ -x ".venv/bin/python" ]; then
  PYTHON=".venv/bin/python"
fi
"$PYTHON" manage.py spectacular --file ../openapi/openapi.yaml
