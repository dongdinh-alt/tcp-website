#!/bin/sh
# Installs the ui-preview skill for Claude Code on this Mac:
#   1. copies ui-preview/ to ~/.claude/skills/ui-preview
#   2. adds the auto-sync PostToolUse hook to ~/.claude/settings.json (backup saved first; skipped if already there)
# Usage: sh install.sh            (or: sh install.sh --no-hook to skip step 2)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.claude/skills/ui-preview"
mkdir -p "$HOME/.claude/skills"
rm -rf "$DEST" && cp -R "$HERE/ui-preview" "$DEST"
chmod +x "$DEST"/scripts/*.py
echo "Skill installed: $DEST"

[ "$1" = "--no-hook" ] && { echo "Hook skipped."; exit 0; }
SETTINGS="$HOME/.claude/settings.json"
[ -f "$SETTINGS" ] && cp "$SETTINGS" "$SETTINGS.pre-ui-preview-$(date +%Y%m%d%H%M%S)"
python3 - "$SETTINGS" <<'PY'
import json, os, sys
p = sys.argv[1]
try:
    s = json.load(open(p))
except (OSError, ValueError):
    s = {}
cmd = 'python3 "$HOME/.claude/skills/ui-preview/scripts/sync.py"'
hooks = s.setdefault('hooks', {}).setdefault('PostToolUse', [])
if any(h.get('command') == cmd for e in hooks for h in e.get('hooks', [])):
    print('Hook already present.')
else:
    hooks.append({'matcher': 'Edit|Write|MultiEdit|NotebookEdit|Bash', 'hooks': [{'type': 'command', 'command': cmd, 'timeout': 10, 'async': True}]})
    json.dump(s, open(p, 'w'), indent=2, ensure_ascii=False)
    print('Hook added to', p)
PY
echo "Done. Start a new Claude Code session so the skill and hook load."
