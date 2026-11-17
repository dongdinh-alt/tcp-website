---
name: ui-preview
description: Open and use the viewport preview frame (page dropdown + 1920/1440/1280/1024/768/375 buttons, live reload) for any static HTML/CSS UI or UX design work. Use whenever designing, building or reviewing web pages, landing pages, design-system previews or HTML mockups in a project folder, when the user asks to "open the preview", "open the viewport", "show the page", or wants to check a page at a given width — including projects stored in Google Drive.
---

# ui-preview

A local preview frame for static HTML projects. It shows any page of the project inside a fixed-width viewport scaled to fit the Browser pane, so media queries and `vw` behave as on a real screen of that width.

- **Trang** dropdown: every `.html` page in the project, found automatically (backups like `*.pre-*.html`, `*.v2.html`, `*backup*` and old `preview-1440.html` frames are hidden). New pages appear without any setup.
- **Viewport** buttons: 1920 / 1440 / 1280 / 1024 / 768 / 375.
- **Live**: the frame reloads the page by itself within ~1 s of a file change and keeps the scroll position. **↻** forces a reload.
- URL state: `/__preview/?src=<page>&w=<width>&live=0|1`.

## Set up a project (once per project)

```bash
python3 ~/.claude/skills/ui-preview/scripts/setup.py "<project folder>"
```

It prints JSON with `mode`, `root`, `port` and adds a `ui-preview` entry to `<project>/.claude/launch.json`.

- `mode: copy` — the project is in Google Drive / Dropbox / OneDrive (`~/Library/CloudStorage/...`), which the preview server cannot read. The project is mirrored to `~/.cache/ui-preview/<slug>/site` (files over 100 MB, `.ai`, `.psd`, `.git`, `.claude`, `.vercel`, `.env*`, `node_modules` are skipped).
- `mode: direct` — any other folder is served in place, no copy.

Re-running setup is safe: it keeps the same port and re-syncs everything. Run it again if the preview looks out of date or after files were changed outside Claude.

## Open it

Call `preview_start` with `{name: "ui-preview"}`. The pane opens on the frame. To show a specific page or width, navigate to `http://localhost:<port>/__preview/?src=<page>&w=1440`.

## Keeping it current

A user-level PostToolUse hook (`~/.claude/settings.json`, matcher `Edit|Write|MultiEdit|NotebookEdit|Bash`) runs `scripts/sync.py` after every edit:

- Edit/Write in a registered project → that one file is copied into the mirror and the live-reload stamp is bumped.
- Bash run from inside a registered project → a background incremental rsync of the whole project, then the stamp is bumped.

So after editing, do not copy files by hand and do not ask the user to refresh: the frame reloads on its own. Projects are registered in `~/.cache/ui-preview/projects.json`.

## Checking a page from Claude's side

The framed page is same-origin, so inspect it through the iframe:

```js
const doc = document.getElementById('frame').contentDocument;   // the page
const win = document.getElementById('frame').contentWindow;
```

Scroll with `win.scrollTo(...)`, measure with `doc.querySelector(...).getBoundingClientRect()`, and take screenshots of the pane as usual. Follow the user's width rules (e.g. check at 1440 only unless asked for a responsive pass).

## Files

- `scripts/serve.py` — the server (frame, page list, version endpoint, no-cache static files).
- `scripts/frame.html` — the frame UI. Edit here, then re-run setup so the project's cache copy updates.
- `scripts/setup.py` — per-project setup.
- `scripts/sync.py` — the hook.
