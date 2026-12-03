# Builds the legal pages from build/legal-source.json (content of talentconnectplus.edu.vn/dieu-khoan-su-dung and /chinh-sach-bao-mat):
#   terms.html   - Điều khoản sử dụng
#   privacy.html - Chính sách bảo mật
# Layout: each numbered section is one row, number + heading on the left, body on the right. Shell: event-detail.html.
# Run from the project folder:  python3 build/build_legal.py
import html, json, re, sys
sys.path.insert(0, 'build')
import build_articles as ba

CSS = r"""
/* ── Legal pages (terms, privacy) ── */
.lg-hero{margin-top:0;padding:128px 0 64px}
.lg-hero h1{font-family:var(--font-display);font-size:48px;font-weight:700;line-height:54px;letter-spacing:-1.2px;color:var(--ink)}
.lg-meta{margin-top:12px;font-size:15px;line-height:22px;color:var(--ink-muted)}
.lg-switch{display:inline-flex;gap:4px;margin-top:28px;padding:4px;border:1px solid var(--hairline);border-radius:var(--r-full);background:#fff}
.lg-switch a{padding:9px 18px;border-radius:var(--r-full);font:600 15px/21px var(--font-display);color:var(--ink-secondary);transition:background var(--dur-fast),color var(--dur-fast)}
.lg-switch a:hover{background:var(--surface-indigo);color:var(--ink)}
.lg-switch a[aria-current]{background:var(--primary);color:#fff}
.lg-main{padding-top:72px}
.lg-sec{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:48px;padding:48px 0;border-top:1px solid var(--hairline)}
.lg-sec:first-child{border-top:0;padding-top:16px}
.lg-num{display:block;margin-bottom:10px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:14px;line-height:20px;letter-spacing:.5px;color:var(--ink-subtle)}
.lg-sec h2{font-family:var(--font-display);font-size:26px;font-weight:600;line-height:32px;letter-spacing:-0.5px;color:var(--ink);text-wrap:balance}
.lg-body{font-size:17px;line-height:28px;color:var(--ink-secondary)}
.lg-body > :first-child{margin-top:0}
.lg-body p{margin-top:14px}
.lg-body ul{margin-top:14px;padding-left:22px}
.lg-body li + li{margin-top:10px}
.lg-body li::marker{color:var(--primary-bright)}
.lg-body strong,.lg-body b{font-weight:600;color:var(--ink)}
.lg-body a{color:var(--primary);text-decoration:underline;text-underline-offset:3px;text-decoration-color:var(--primary-tint)}
.lg-body{overflow-wrap:anywhere}
@media(max-width:991px){.lg-sec{grid-template-columns:minmax(0,1fr);gap:16px;padding:40px 0}}
@media(max-width:767px){.lg-hero{padding:96px 0 40px}.lg-sec h2{font-size:22px;line-height:28px}.lg-body{font-size:16px;line-height:26px}}
"""


def sections(raw):
    body = re.sub(r'<hr[^>]*>', '', raw)
    body = re.sub(r'<li[^>]*>\s*<p[^>]*>(.*?)</p>\s*</li>', r'<li>\1</li>', body, flags=re.S)   # list items wrapped in <p>
    out = []
    for m in re.finditer(r'<h2[^>]*>(.*?)</h2>(.*?)(?=<h2|\Z)', body, re.S):
        head = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()
        num, title = re.match(r'(\d+)\.\s*(.*)', head).groups()
        clean, _ = ba.clean_body(m.group(2))
        clean = re.sub(r'(<p>.*?)(?:\s*</div>)+\s*$', r'\1', clean.strip(), flags=re.S)
        out.append((f'{int(num):02d}', title, clean))
    return out


# Page names and headings use sentence case like the rest of the site (the source keeps the original WordPress title case;
# capitalised defined terms inside the legal text are left as written).
NAMES = {'terms.html': 'Điều khoản sử dụng', 'privacy.html': 'Chính sách bảo mật'}
KEEP = {'Talent', 'Connect', 'Plus', 'TCP'}


def sentence(t):
    w = t.split(' ')
    return ' '.join([w[0]] + [x if x in KEEP or not x[:1].isupper() else x[:1].lower() + x[1:] for x in w[1:]])


def build(doc, docs):
    title = NAMES.get(doc['file'], html.unescape(doc['title']))
    y, m, d = doc['modified'].split('-')
    cur = ' aria-current="page"'
    switch = ''.join(f'<a href="{o["file"]}"{cur if o is doc else ""}>{NAMES.get(o["file"], html.unescape(o["title"]))}</a>' for o in docs)
    rows = ''.join(f'<section class="lg-sec" id="muc-{n}"><div><span class="lg-num">{n}</span><h2>{html.escape(sentence(t))}</h2></div><div class="lg-body">{b}</div></section>' for n, t, b in sections(doc['content']))
    main = f'''
<section class="sheet indigo lg-hero" id="dieu-khoan">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb" data-ab><a href="homepage-option-2.html">Trang chủ</a><span aria-hidden="true">/</span><span aria-current="page">{title}</span></nav>
    <h1 data-ab>{title}</h1>
    <p class="lg-meta" data-ab>Cập nhật lần cuối: {d}.{m}.{y}</p>
    <nav class="lg-switch" aria-label="Chính sách" data-ab>{switch}</nav>
  </div>
</section>

<section class="sheet white lg-main">
  <div class="wrap">{rows}</div>
</section>
'''
    s = ba.common(ba.shell(), f'{title} - Talent Connect Plus', f'{title} của Talent Connect Plus.')
    s = ba.rep(s, '</style>', CSS + '</style>')
    s = ba.set_main(s, main)
    s = s.replace('__PAGE_JS__', '  // Legal page: static content, nothing to render')
    open(doc['file'], 'w', encoding='utf-8').write(s)
    return len(sections(doc['content']))


if __name__ == '__main__':
    docs = json.load(open('build/legal-source.json', encoding='utf-8'))
    for doc in docs: print(doc['file'], build(doc, docs), 'sections')
