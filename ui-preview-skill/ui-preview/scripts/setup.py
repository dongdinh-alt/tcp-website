#!/usr/bin/env python3
"""Set up the ui-preview frame for a project folder.

  python3 setup.py [PROJECT_DIR] [--port N]

- Projects inside cloud-synced folders (Google Drive, Dropbox, OneDrive under ~/Library/CloudStorage)
  can't be served directly, so they are mirrored to ~/.cache/ui-preview/<slug>/site (files over 100 MB skipped).
  Other projects are served in place.
- Registers the project in ~/.cache/ui-preview/projects.json, which the PostToolUse hook (sync.py) reads
  to keep the mirror current and to bump the live-reload stamp after every edit.
- Adds or replaces a "ui-preview" entry in PROJECT_DIR/.claude/launch.json and prints the result as JSON.
"""
import argparse, hashlib, json, os, re, shutil, socket, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.expanduser('~/.cache/ui-preview')
REGISTRY = os.path.join(CACHE, 'projects.json')
EXCLUDES = ['.git', '.claude', '.vercel', '.env*', 'node_modules', '*.ai', '*.psd', '*.sketch', '*.fig', '.DS_Store']


def is_cloud(path):
    return '/Library/CloudStorage/' in path or '/Google Drive/' in path or '/Dropbox/' in path


def rsync_cmd(src, dest):
    cmd = ['rsync', '-a', '--delete', '--max-size=100m']
    for e in EXCLUDES:
        cmd += ['--exclude', e]
    return cmd + [src.rstrip('/') + '/', dest.rstrip('/') + '/']


def free(port):
    with socket.socket() as s:
        return s.connect_ex(('127.0.0.1', port)) != 0


def load_registry():
    try:
        with open(REGISTRY) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('project', nargs='?', default=os.getcwd())
    ap.add_argument('--port', type=int)
    a = ap.parse_args()
    src = os.path.realpath(a.project)
    slug = re.sub(r'[^a-z0-9]+', '-', os.path.basename(src).lower()).strip('-')[:40] + '-' + hashlib.sha1(src.encode()).hexdigest()[:6]
    base = os.path.join(CACHE, slug)
    os.makedirs(base, exist_ok=True)
    for f in ('serve.py', 'frame.html'):   # the server runs from the cache copy, which the preview process can always read
        shutil.copy2(os.path.join(HERE, f), os.path.join(base, f))

    mode = 'copy' if is_cloud(src) else 'direct'
    root = os.path.join(base, 'site') if mode == 'copy' else src
    if mode == 'copy':
        os.makedirs(root, exist_ok=True)
        subprocess.run(rsync_cmd(src, root), check=True)
    stamp = os.path.join(base, 'stamp')
    open(stamp, 'a').close(); os.utime(stamp)

    reg = load_registry()
    old = reg.get(src, {})
    port = a.port or old.get('port') or next(p for p in range(8790, 8890) if free(p) and all(r.get('port') != p for r in reg.values()))
    reg[src] = {'mode': mode, 'root': root, 'stamp': stamp, 'port': port, 'base': base}
    with open(REGISTRY, 'w') as fh:
        json.dump(reg, fh, indent=2, ensure_ascii=False)

    launch = os.path.join(src, '.claude', 'launch.json')
    os.makedirs(os.path.dirname(launch), exist_ok=True)
    try:
        with open(launch) as fh:
            cfg = json.load(fh)
    except (OSError, ValueError):
        cfg = {'version': '0.0.1', 'configurations': []}
    cfg['configurations'] = [c for c in cfg.get('configurations', []) if c.get('name') != 'ui-preview'] + [{
        'name': 'ui-preview',
        'runtimeExecutable': 'python3',
        'runtimeArgs': [os.path.join(base, 'serve.py'), '--root', root, '--port', str(port), '--stamp', stamp],
        'port': port,
    }]
    with open(launch, 'w') as fh:
        json.dump(cfg, fh, indent=2, ensure_ascii=False)

    print(json.dumps({'project': src, 'mode': mode, 'root': root, 'port': port, 'url': f'http://localhost:{port}/', 'launch': 'ui-preview'}, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    sys.exit(main())
