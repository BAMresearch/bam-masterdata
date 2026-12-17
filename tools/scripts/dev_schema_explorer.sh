#!/usr/bin/env bash
set -euo pipefail

# Resolve the repository root independently of the working directory.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_ROOT"

echo "Generating the Schema Explorer JSON..."
uv run python .github/scripts/export_schemas.py

echo "Starting the Schema Explorer..."
cd frontend

exec pnpm dev