#!/usr/bin/env bash
set -euo pipefail

python -m coverage run -m pytest tests/ -v "$@"
python -m coverage report --include="django_live_fragments/*"
