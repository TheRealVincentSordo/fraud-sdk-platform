#!/usr/bin/env bash
set -euo pipefail
cd backend
python manage.py spectacular --file ../openapi/openapi.yaml
