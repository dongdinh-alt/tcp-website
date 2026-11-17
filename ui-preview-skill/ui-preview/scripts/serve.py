#!/usr/bin/env python3
"""ui-preview server: serves a site folder plus the viewport frame.

  /                      -> redirects to the frame
  /__preview/            -> the frame (page menu + viewport buttons)
  /__preview/pages.json  -> every .html page under the root, found fresh on each request
  /__preview/version     -> change stamp for ?src=<page>; the frame polls it to live-reload
Everything else is served from --root with caching disabled.
"""
import argparse, html, json, os, re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, unquote

SKIP_DIRS = {'node_modules', '.git', '.claude', '.vercel', '__pycache__', 'dist', 'build'}
BACKUP = re.compile(r'(\.pre-|backup|\.bak\b|\.v\d+[\w-]*\.html$|-original\.html$|\.old\.html$|^preview-\d+\.html$)', re.I)   # backups and old viewport frames stay out of the menu
HERE = os.path.dirname(os.path.abspath(__file__))


def list_pages(root, max_depth=4):
    pages = []
    for d, dirs, files in os.walk(root):
        rel = os.path.relpath(d, root)
        depth = 0 if rel == '.' else rel.count(os.sep) + 1
        dirs[:] = sorted(x for x in dirs if not x.startswith('.') and x not in SKIP_DIRS and depth < max_depth)
        for f in sorted(files):
            if not f.endswith('.html') or BACKUP.search(f):
                continue
            path = f if rel == '.' else os.path.join(rel, f).replace(os.sep, '/')
            title = ''
            try:
                with open(os.path.join(d, f), 'r', encoding='utf-8', errors='ignore') as fh:
                    m = re.search(r'<title>(.*?)</title>', fh.read(6000), re.S | re.I)
                    title = html.unescape(re.sub(r'\s+', ' ', m.group(1)).strip()) if m else ''
            except OSError:
                pass
            pages.append({'path': path, 'title': title, 'group': '' if rel == '.' else rel.split(os.sep)[0]})
    return pages


def make_handler(root, stamp, frame):
    class H(SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=root, **k)

        def log_message(self, *a):
            pass

        def end_headers(self):
            self.send_header('Cache-Control', 'no-store')
            super().end_headers()

        def _send(self, body, ctype):
            data = body.encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', ctype)
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            u = urlparse(self.path)
            if u.path in ('/', '/__preview'):
                self.send_response(302); self.send_header('Location', '/__preview/' + ('?' + u.query if u.query else '')); self.end_headers(); return
            if u.path == '/__preview/':
                with open(frame, encoding='utf-8') as fh:
                    return self._send(fh.read(), 'text/html; charset=utf-8')
            if u.path == '/__preview/pages.json':
                return self._send(json.dumps(list_pages(root), ensure_ascii=False), 'application/json')
            if u.path == '/__preview/version':
                src = unquote(parse_qs(u.query).get('src', [''])[0]).split('?')[0].lstrip('/')
                v = 0.0
                for p in (os.path.join(root, src) if src else None, stamp):
                    try:
                        v = max(v, os.path.getmtime(p)) if p else v
                    except OSError:
                        pass
                return self._send(json.dumps({'v': v}), 'application/json')
            return super().do_GET()
    return H


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--port', type=int, default=int(os.environ.get('PORT', 8790)))
    ap.add_argument('--stamp', default='')
    ap.add_argument('--frame', default=os.path.join(HERE, 'frame.html'))
    a = ap.parse_args()
    ThreadingHTTPServer(('127.0.0.1', a.port), make_handler(os.path.abspath(a.root), a.stamp, a.frame)).serve_forever()
