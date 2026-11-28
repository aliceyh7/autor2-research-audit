#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -c 'import sys; assert sys.version_info >= (3, 10), "Python 3.10+ is required"'
bash scripts/check.sh
echo 'Ready. In Codex, ask: Read prompts/audit.md and execute the research audit, beginning with Section 1.'
