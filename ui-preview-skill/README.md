# ui-preview — Claude Code skill

A viewport preview frame for static HTML/CSS design work:

- **Page dropdown** listing every `.html` page in the project, built automatically (backups hidden).
- **Viewport buttons**: 1920 / 1440 / 1280 / 1024 / 768 / 375, scaled to fit the Browser pane.
- **Live reload**: the page reloads within ~1 s of a file change and keeps its scroll position.
- **Auto-sync** for projects in Google Drive / Dropbox / OneDrive: a PostToolUse hook mirrors each edit Claude makes into `~/.cache/ui-preview/`, since the preview server can't read cloud folders directly.

## Install

```bash
sh install.sh
```

This copies `ui-preview/` to `~/.claude/skills/ui-preview` and adds the hook to `~/.claude/settings.json` (a dated backup of that file is saved first). Use `sh install.sh --no-hook` to install the skill without auto-sync. Start a new Claude Code session afterwards.

## Use

In any project, ask Claude to "open the preview". The first time, it runs:

```bash
python3 ~/.claude/skills/ui-preview/scripts/setup.py "<project folder>"
```

which registers the project, picks a free port (8790+), and adds a `ui-preview` entry to the project's `.claude/launch.json`. Then Claude opens it with `preview_start {name: "ui-preview"}`.

URL options: `/__preview/?src=<page>&w=<width>&live=0|1`.

## Uninstall

```bash
rm -rf ~/.claude/skills/ui-preview ~/.cache/ui-preview
```

and remove the `ui-preview/scripts/sync.py` entry under `hooks.PostToolUse` in `~/.claude/settings.json`.

## Files

| File | Purpose |
|---|---|
| `ui-preview/SKILL.md` | Instructions Claude follows |
| `ui-preview/scripts/serve.py` | Server: frame, page list, live-reload endpoint, no-cache files |
| `ui-preview/scripts/frame.html` | The frame UI |
| `ui-preview/scripts/setup.py` | One-time setup per project |
| `ui-preview/scripts/sync.py` | The auto-sync hook |
| `install.sh` | Installer |
