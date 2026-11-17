#!/usr/bin/env python3
"""PostToolUse hook for ui-preview: after an edit inside a registered project, refresh its preview.

Edit/Write/MultiEdit/NotebookEdit: copies just that file into the mirror (copy mode) and bumps the stamp.
Bash: the command may have touched anything, so a full incremental rsync runs in the background
(one at a time; a request that arrives mid-sync makes the running sync go round once more).
Always exits 0 and prints nothing, so it never gets in the way of the tool call.
"""
import fcntl, json, os, shutil, subprocess, sys

CACHE = os.path.expanduser('~/.cache/ui-preview')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def touch(p):
    open(p, 'a').close(); os.utime(p)


def full_sync(src, proj):
    """Run rsync until no further request came in while it ran."""
    from setup import rsync_cmd
    lock = open(os.path.join(proj['base'], 'sync.lock'), 'w')
    dirty = os.path.join(proj['base'], 'sync.dirty')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        touch(dirty); return
    while True:
        if os.path.exists(dirty):
            os.remove(dirty)
        subprocess.run(rsync_cmd(src, proj['root']), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        touch(proj['stamp'])
        if not os.path.exists(dirty):
            break


def main():
    if len(sys.argv) == 3 and sys.argv[1] == '--full':   # background worker
        reg = json.load(open(os.path.join(CACHE, 'projects.json')))
        return full_sync(sys.argv[2], reg[sys.argv[2]])
    try:
        ev = json.load(sys.stdin)
        reg = json.load(open(os.path.join(CACHE, 'projects.json')))
    except (OSError, ValueError):
        return
    ti = ev.get('tool_input') or {}
    target = ti.get('file_path') or ti.get('notebook_path') or ev.get('cwd') or ''
    target = os.path.realpath(target) if target else ''
    src = next((s for s in reg if target == s or target.startswith(s + os.sep)), None)
    if not src:
        return
    proj = reg[src]
    if ev.get('tool_name') == 'Bash':
        if proj['mode'] == 'copy':
            subprocess.Popen([sys.executable, os.path.abspath(__file__), '--full', src], start_new_session=True,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            touch(proj['stamp'])
        return
    if proj['mode'] == 'copy':
        dest = os.path.join(proj['root'], os.path.relpath(target, src))
        if os.path.isfile(target) and os.path.getsize(target) <= 100 * 1024 * 1024:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy2(target, dest)
        elif not os.path.exists(target) and os.path.exists(dest):
            os.remove(dest)
    touch(proj['stamp'])


if __name__ == '__main__':
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
