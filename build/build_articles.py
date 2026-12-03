# Builds the article pages from event-detail.html (header, footer, tokens and shared scripts) and build/notes-source.json:
#   c-sherpa-note.html  - blog listing: featured latest article + grid of the rest
#   article-detail.html - one template for C-Sherpa Note and Case Study articles; ?p=<slug> picks the article
# Articles come from talentconnectplus.edu.vn/c-sherpa-insider (WordPress). Add case studies to the JSON with "type": "case".
# Run from the project folder:  python3 build/build_articles.py
import html, json, re, urllib.parse
from html.parser import HTMLParser

SHELL = 'event-detail.html'
SRC = 'build/notes-source.json'
CATS = {'note': ('C-Sherpa Note', 'c-sherpa-note.html'), 'case': ('Case Study', 'case-study.html')}


# ---------- article body: WordPress HTML -> clean, unstyled prose ----------
class Clean(HTMLParser):
    KEEP = {'p', 'h2', 'h3', 'h4', 'ul', 'ol', 'li', 'strong', 'b', 'em', 'i', 'a', 'blockquote', 'figure', 'img', 'figcaption', 'br'}
    MAP = {'h1': 'h2', 'h5': 'h4', 'h6': 'h4'}
    VOID = {'img', 'br'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.stack = [], []

    def handle_starttag(self, tag, attrs):
        tag = self.MAP.get(tag, tag)
        a = dict(attrs)
        if tag not in self.KEEP:
            self.stack.append(None); return
        keep = ''
        if tag == 'a' and a.get('href'):
            ext = a['href'].startswith('http')
            keep = f' href="{html.escape(a["href"])}"' + (' target="_blank" rel="noopener"' if ext else '')
        if tag == 'img':
            keep = f' src="{html.escape(enc(a.get("src", "")))}" alt="{html.escape(a.get("alt", ""))}" loading="lazy"'
        self.out.append(f'<{tag}{keep}>')
        if tag not in self.VOID: self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if self.MAP.get(tag, tag) not in self.VOID and self.stack: self.stack.pop()

    def handle_endtag(self, tag):
        tag = self.MAP.get(tag, tag)
        if tag in self.VOID: return
        if self.stack:
            t = self.stack.pop()
            if t: self.out.append(f'</{t}>')

    def handle_data(self, d):
        self.out.append(html.escape(d, quote=False))


def enc(u):
    return urllib.parse.quote(u, safe=':/%?=&#')


def slugify(t):
    t = re.sub(r'<[^>]+>', '', t).lower()
    t = re.sub(r'[đ]', 'd', t)
    import unicodedata
    t = unicodedata.normalize('NFD', t)
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:60]


def clean_body(raw):
    c = Clean(); c.feed(raw); s = ''.join(c.out)
    s = s.replace('\xa0', ' ')
    s = re.sub(r'<(p|h2|h3|h4|li|strong|b|em|i)>\s*</\1>', '', s)          # empty blocks
    s = re.sub(r'<(strong|b)>(\s*)</\1>', r'\2', s)
    s = re.sub(r'\n\s*\n+', '\n', s).strip()
    # some articles mark their sections with a short all-bold paragraph instead of a heading: promote those to h2
    if '<h2>' not in s:
        s = re.sub(r'<p><(strong|b)>([^<]{3,140}?)</\1>:?</p>', lambda m: m.group(0) if m.group(2).rstrip().endswith('.') else f'<h2>{m.group(2).strip()}</h2>', s)
    toc, used = [], set()
    def anchor(m):
        text = re.sub(r'<[^>]+>', '', m.group(1)).strip()
        aid = slugify(text) or f'muc-{len(toc) + 1}'
        while aid in used: aid += '-2'
        used.add(aid); toc.append([aid, html.unescape(text)])
        return f'<h2 id="{aid}">{m.group(1)}</h2>'
    s = re.sub(r'<h2>(.*?)</h2>', anchor, s, flags=re.S)
    return s, toc


def load():
    arts = []
    for p in json.load(open(SRC, encoding='utf-8')):
        body, toc = clean_body(p['content'])
        words = len(re.sub(r'<[^>]+>', ' ', body).split())
        y, m, d = p['date'].split('-')
        arts.append({'slug': p['slug'], 'type': p.get('type', 'note'), 'title': p['title'], 'date': p['date'], 'day': f'{d}.{m}.{y}',
                     'mins': max(1, round(words / 250)), 'excerpt': p['excerpt'].rstrip(' .…') + '.', 'img': enc(p['img']),
                     'author': p.get('author', 'Talent Connect Plus'), 'html': body, 'toc': toc})
    arts.sort(key=lambda a: a['date'], reverse=True)
    return arts


# ---------- shared bits ----------
ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def card(a):
    return (f'<a class="nt-card" href="article-detail.html?p={a["slug"]}"><span class="nt-media"><img src="{a["img"]}" alt="" loading="lazy"></span>'
            f'<span class="nt-body"><span class="nt-meta">{a["day"]}<i aria-hidden="true"></i>{a["mins"]} phút đọc</span>'
            f'<b class="nt-title">{html.escape(a["title"])}</b><span class="nt-excerpt">{html.escape(a["excerpt"])}</span>'
            f'<span class="btn-text">Đọc tiếp <span class="arr" aria-hidden="true">→</span></span></span></a>')


CSS = r"""
/* ── C-Sherpa Note listing ── */
.nt-hero{margin-top:0;padding:128px 0 72px}
.nt-head{display:flex;flex-direction:column;gap:12px;max-width:760px;margin-bottom:40px}
.nt-head h1{font-family:var(--font-display);font-size:48px;font-weight:700;line-height:54px;letter-spacing:-1.2px;color:var(--ink)}
.nt-desc{font-size:18px;line-height:28px;color:var(--ink-secondary)}
.nt-feature{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:40px;align-items:center;padding:16px;border:1px solid var(--hairline);border-radius:var(--r-xl);background:#fff;box-shadow:0 24px 48px rgba(11,11,64,.08);transition:box-shadow var(--dur-base),border-color var(--dur-base)}
.nt-feature:hover{border-color:var(--primary-tint);box-shadow:0 28px 56px rgba(11,11,64,.14)}
.nt-feature .nt-media{aspect-ratio:auto;border-radius:var(--r-md)}   /* the featured image keeps its own shape */
.nt-feature .nt-media img{height:auto}
.nt-feature .nt-body{gap:14px;padding:8px 32px 8px 0}
.nt-feature .nt-title{font-size:32px;line-height:39px;letter-spacing:-0.7px;-webkit-line-clamp:3}
.nt-feature .nt-excerpt{font-size:17px;line-height:27px;-webkit-line-clamp:3}
.nt-feature .btn-text{margin-top:8px}
.nt-list-head{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;margin-bottom:32px}
.nt-list-head .s-head{margin-bottom:0}
.nt-count{font-size:15px;line-height:22px;color:var(--ink-muted)}
.nt-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.nt-card{display:flex;flex-direction:column;gap:16px;padding:12px 12px 20px;border:1px solid var(--hairline);border-radius:var(--r-xl);background:#fff;box-shadow:var(--shadow-card);transition:box-shadow var(--dur-base),border-color var(--dur-base)}
.nt-card:hover{border-color:var(--primary-tint);box-shadow:var(--shadow-hover-deep)}
.nt-media{display:block;overflow:hidden;aspect-ratio:16/10;border-radius:var(--r-md);background:var(--media-fill,var(--primary-wash))}
.nt-media img{width:100%;height:100%;object-fit:contain;transition:transform .8s var(--ease)}   /* thumbnails carry designed-in titles: show the whole image, never crop it */
.nt-card:hover .nt-media img,.nt-feature:hover .nt-media img{transform:scale(1.06)}
.nt-body{display:flex;flex-direction:column;gap:8px;padding:0 8px;flex:1}
.nt-meta{display:flex;align-items:center;gap:8px;font-size:13px;line-height:18px;font-weight:500;color:var(--ink-muted)}
.nt-meta i{width:3px;height:3px;border-radius:50%;background:var(--ink-subtle)}
.nt-title{font-family:var(--font-display);font-size:20px;font-weight:600;line-height:27px;letter-spacing:-0.3px;color:var(--ink);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;transition:color var(--dur-fast)}
.nt-card:hover .nt-title,.nt-feature:hover .nt-title{color:var(--primary)}
.nt-excerpt{font-size:15px;line-height:23px;color:var(--ink-muted);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.nt-card .btn-text{margin-top:auto;padding-top:8px;font-size:16px}
.nt-card:hover .btn-text,.nt-feature:hover .btn-text{color:var(--primary-bright)}
.nt-card:hover .btn-text .arr,.nt-feature:hover .btn-text .arr{transform:translateX(4px)}

/* ── Article detail (C-Sherpa Note / Case Study) ── */
.ar-hero-grid{display:grid;grid-template-columns:minmax(0,1fr) 520px;gap:56px;align-items:center}
.ar-hero .ed-hero-copy{margin-top:0}
.ar-hero h1{font-size:40px;line-height:48px;letter-spacing:-1px}
.ar-hero .ed-hero-media img{aspect-ratio:16/10;object-fit:contain}
.ar-hero .crumbs [aria-current]{max-width:420px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.ar-hero .ed-facts{margin-top:40px}
.ar-prose{min-width:0;font-size:18px;line-height:30px;color:var(--ink-secondary)}
.ar-prose > :first-child{margin-top:0}
.ar-prose p{margin-top:18px}
.ar-prose h2{margin-top:48px;scroll-margin-top:112px;font-family:var(--font-display);font-size:28px;font-weight:600;line-height:34px;letter-spacing:-0.6px;color:var(--ink);text-wrap:balance}
.ar-prose h3{margin-top:32px;font-family:var(--font-display);font-size:22px;font-weight:600;line-height:28px;color:var(--ink)}
.ar-prose h4{margin-top:24px;font-family:var(--font-display);font-size:18px;font-weight:600;line-height:26px;color:var(--ink)}
.ar-prose h2 + p,.ar-prose h3 + p,.ar-prose h4 + p{margin-top:12px}
.ar-prose strong,.ar-prose b{font-weight:600;color:var(--ink)}
.ar-prose a{color:var(--primary);text-decoration:underline;text-underline-offset:3px;text-decoration-color:var(--primary-tint);transition:color var(--dur-fast),text-decoration-color var(--dur-fast)}
.ar-prose a:hover{color:var(--primary-bright);text-decoration-color:currentColor}
.ar-prose ul,.ar-prose ol{margin-top:16px;padding-left:24px}
.ar-prose li{padding-left:4px}
.ar-prose li + li{margin-top:10px}
.ar-prose li::marker{color:var(--primary-bright);font-weight:600}
.ar-prose blockquote{margin:28px 0 0;padding:24px 28px;border-left:3px solid var(--primary-bright);border-radius:0 var(--r-lg,16px) var(--r-lg,16px) 0;background:var(--surface-indigo);font-size:16px;line-height:26px;color:var(--ink-secondary)}
.ar-prose blockquote > :first-child{margin-top:0}
.ar-prose blockquote p{margin-top:12px}
.ar-prose figure{margin:32px 0 0}
.ar-prose img{display:block;max-width:100%;height:auto;margin:32px auto 0;border-radius:var(--r-xl)}
.ar-prose figure img{margin-top:0}
.ar-prose figcaption{margin-top:12px;font-size:14px;line-height:21px;text-align:center;color:var(--ink-muted)}
.ar-aside{display:flex;flex-direction:column;gap:20px}
.ar-box{padding:24px;border:1px solid var(--hairline);border-radius:var(--r-xl);background:#fff}
.ar-box-label{font-family:var(--font-display);font-size:12px;font-weight:700;line-height:16px;letter-spacing:.6px;text-transform:uppercase;color:var(--ink-muted)}
.ar-toc ol{list-style:none;margin-top:12px;border-left:1px solid var(--hairline)}
.ar-toc a{position:relative;display:block;padding:7px 0 7px 16px;font-size:14px;line-height:20px;color:var(--ink-secondary);transition:color var(--dur-fast)}
.ar-toc a:hover{color:var(--primary)}
.ar-toc a.is-active{color:var(--primary);font-weight:600}
.ar-toc a.is-active::before{content:"";position:absolute;left:-1px;top:6px;bottom:6px;width:2px;border-radius:2px;background:var(--primary-bright)}
.ar-share{display:flex;align-items:center;justify-content:space-between;gap:12px}
.ar-share div{display:flex;gap:8px}
.ar-share .icon-btn{width:40px;height:40px}
.ar-sub{padding:24px}
.ar-sub .ed-form-head h2{font-size:20px;line-height:26px}
.ar-more-list{grid-template-columns:repeat(3,minmax(0,1fr))}
/* responsive */
@media(max-width:991px){
.ar-hero-grid{grid-template-columns:minmax(0,1fr);gap:32px}
.ar-more-list{grid-template-columns:repeat(2,minmax(0,1fr))}
.nt-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.nt-feature{grid-template-columns:minmax(0,1fr);gap:20px}
.nt-feature .nt-body{padding:0 8px 8px}
}
@media(max-width:767px){
.nt-hero{padding:96px 0 48px}
.ar-prose{font-size:17px;line-height:28px}
.ar-hero .crumbs [aria-current]{max-width:180px}
.ar-more-list,.nt-grid{grid-template-columns:minmax(0,1fr)}
.nt-grid{gap:12px}
.nt-card{flex-direction:row;align-items:flex-start;gap:12px;padding:10px}   /* phone: thumbnail beside the title, excerpt hidden */
.nt-card .nt-media{flex:0 0 120px}
.nt-card .nt-body{gap:4px;padding:0}
.nt-card .nt-title{font-size:16px;line-height:22px;letter-spacing:-.1px;-webkit-line-clamp:3}
.nt-card .nt-excerpt,.nt-card .btn-text{display:none}
.nt-feature .nt-title{font-size:26px;line-height:32px}
}
"""


def shell():
    return open(SHELL, encoding='utf-8').read()


def rep(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (c, a[:80])
    return s.replace(a, b)


def common(s, title, desc):
    s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc, s, count=1)
    s = rep(s, '</style>', CSS + '</style>')
    # page scripts: drop the event renderer, keep everything shared
    i = s.index('  // Event detail: one template'); j = s.index('  // Carousel arrows')
    s = s[:i] + '__PAGE_JS__\n\n' + s[j:]
    # lead form code runs only where the page has a form
    s = rep(s, "  form.addEventListener('submit', e => {", "  if (form) form.addEventListener('submit', e => {")
    s = rep(s, "  form.querySelectorAll('input').forEach(f => f.addEventListener(", "  if (form) form.querySelectorAll('input').forEach(f => f.addEventListener(")
    return s


def set_main(s, main):
    i = s.index('<main id="main">'); j = s.index('</main>') + len('</main>')
    return s[:i] + '<main id="main">\n' + main + '\n</main>' + s[j:]


# ---------- listing ----------
def build_listing(arts):
    notes = [a for a in arts if a['type'] == 'note']
    top, rest = notes[0], notes[1:]
    feature = card(top).replace('class="nt-card"', 'class="nt-feature" data-ab').replace('<span class="nt-meta">', '<span class="ev-tags"><span class="ev-type">Bài mới nhất</span></span><span class="nt-meta">').replace('Đọc tiếp', 'Đọc bài viết')
    main = f'''
<section class="sheet indigo nt-hero" id="c-sherpa-note">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb" data-ab><a href="homepage-option-2.html">Trang chủ</a><span aria-hidden="true">/</span><span aria-current="page">C-Sherpa Note</span></nav>
    <div class="nt-head" data-ab><p class="overline">Content Hub</p><h1>C-Sherpa Note</h1><p class="nt-desc">Không gian kết nối bạn với tri thức lãnh đạo từ các CEO kỳ cựu: góc nhìn, bài học và trải nghiệm thực chiến từ đội ngũ C-Sherpa.</p></div>
    {feature}
  </div>
</section>

<section class="sheet white nt-list" id="bai-viet">
  <div class="wrap">
    <div class="nt-list-head" data-ab><div class="s-head"><h2 class="s-title">Tất cả bài viết</h2></div><span class="nt-count">{len(notes)} bài viết</span></div>
    <div class="nt-grid" data-ab>{''.join(card(a) for a in rest)}</div>
  </div>
</section>
'''
    s = common(shell(), 'C-Sherpa Note - Talent Connect Plus', 'C-Sherpa Note: góc nhìn, bài học và trải nghiệm lãnh đạo thực chiến từ đội ngũ C-Sherpa của Talent Connect Plus.')
    s = set_main(s, main)
    s = s.replace('__PAGE_JS__', '  // C-Sherpa Note listing: static cards, nothing to render')
    open('c-sherpa-note.html', 'w', encoding='utf-8').write(s)
    return len(rest) + 1


# ---------- detail ----------
ICONS = {
    'cal': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 11h18"/></svg>',
    'clock': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    'pen': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>',
    'link': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/></svg>',
    'fb': '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.7-4.5 4.5V11H7v4h2.5v7h4v-7H17l.5-4h-4V8.6c0-.4.2-.6.5-.6Z"/></svg>',
    'in': '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 3A1.75 1.75 0 1 1 4.5 6.5 1.75 1.75 0 0 1 4.5 3ZM3 8h3v13H3zM9 8h2.9v1.8h.1c.4-.8 1.4-2 3.4-2 3.6 0 4.1 2.4 4.1 5.4V21h-3v-6.9c0-1.6 0-3.7-2.3-3.7S11.9 12.2 11.9 14V21H9z"/></svg>',
}


def build_detail(arts):
    data = json.dumps(arts, ensure_ascii=False).replace('</', '<\\/')   # keeps "</script>" inside article HTML from closing the tag
    main = f'''
<section class="sheet indigo ed-hero ar-hero" id="bai-viet">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb" data-ab><a href="homepage-option-2.html">Trang chủ</a><span aria-hidden="true">/</span><a id="ar-cat" href="c-sherpa-note.html">C-Sherpa Note</a><span aria-hidden="true">/</span><span aria-current="page" id="ar-crumb"></span></nav>
    <div class="ar-hero-grid">
      <div class="ed-hero-copy" data-ab>
        <div class="ev-tags"><span class="ev-type" id="ar-type"></span></div>
        <h1 id="ar-title"></h1>
        <p class="ed-sum" id="ar-sum"></p>
      </div>
      <div class="ed-hero-media" data-ab><img id="ar-img" src="" alt=""></div>
    </div>
    <dl class="ed-facts" id="ar-facts" data-ab></dl>
  </div>
</section>

<section class="sheet white ed-main">
  <div class="wrap ed-grid">
    <article class="ar-prose" id="ar-content"></article>
    <aside class="ed-aside ar-aside">
      <nav class="ar-box ar-toc" id="ar-toc" aria-label="Mục lục"><p class="ar-box-label">Trong bài viết</p><ol></ol></nav>
      <div class="ar-box ar-share"><p class="ar-box-label">Chia sẻ bài viết</p><div>
        <button type="button" class="icon-btn" id="ar-copy" aria-label="Sao chép liên kết">{ICONS['link']}</button>
        <a class="icon-btn" id="ar-fb" href="#" target="_blank" rel="noopener" aria-label="Chia sẻ lên Facebook">{ICONS['fb']}</a>
        <a class="icon-btn" id="ar-in" href="#" target="_blank" rel="noopener" aria-label="Chia sẻ lên LinkedIn">{ICONS['in']}</a>
      </div></div>
      <form class="form-card ed-form ar-sub" id="lead-form" novalidate>
        <div class="ed-form-head"><h2>Nhận bài viết mới</h2><p class="ed-form-note">C-Sherpa Note mới nhất gửi thẳng vào hộp thư của bạn, mỗi tháng một lần.</p></div>
        <div class="field"><label class="field-label" for="f-email">Email <span class="req" aria-hidden="true">*</span></label><input class="text-field" id="f-email" name="email" type="email" placeholder="Nhập email" autocomplete="email" required></div>
        <label class="consent"><input type="checkbox" id="f-consent" name="consent" required><span>Tôi đồng ý với <a href="privacy.html">Chính sách bảo mật</a> và cho phép Talent Connect Plus gửi thông tin qua email.</span></label>
        <button type="submit" class="btn btn-primary">Đăng ký nhận tin</button>
        <p class="form-note" id="form-msg" role="status"></p>
      </form>
    </aside>
  </div>
</section>

<section class="sheet indigo ed-more">
  <div class="wrap">
    <div class="ed-more-head"><h2 class="s-title">Bài viết khác</h2><a class="ev-more" id="ar-all" href="c-sherpa-note.html">Tất cả bài viết {ARROW}</a></div>
    <div class="ed-more-list ar-more-list nt-grid" id="ar-more"></div>
  </div>
</section>
<script type="application/json" id="ar-data">{data}</script>
'''
    js = '''  // Article detail: one template for C-Sherpa Note and Case Study; ?p=<slug> picks the article from #ar-data (newest if missing)
  const arAll = JSON.parse(document.getElementById('ar-data').textContent);
  const arId = new URLSearchParams(location.search).get('p');
  const ar = arAll.find(x => x.slug === arId) || arAll[0];
  const $ = id => document.getElementById(id);
  const arCats = __CATS__;
  const [catName, catHref] = arCats[ar.type] || arCats.note;
  const esc = t => t.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const arIc = __ICONS__;
  document.title = `${ar.title} - ${catName} - Talent Connect Plus`;
  $('ar-cat').textContent = catName; $('ar-cat').href = catHref; $('ar-all').href = catHref; $('ar-type').textContent = catName;
  $('ar-crumb').textContent = ar.title; $('ar-title').textContent = ar.title; $('ar-sum').textContent = ar.excerpt;
  $('ar-img').src = ar.img; $('ar-img').alt = ar.title;
  $('ar-facts').innerHTML = [[arIc.cal, 'Ngày đăng', ar.day], [arIc.clock, 'Thời gian đọc', `${ar.mins} phút`], [arIc.pen, 'Tác giả', ar.author]]
    .map(([i, k, v]) => `<div>${i}<span><dt>${k}</dt><dd>${v}</dd></span></div>`).join('');
  $('ar-content').innerHTML = ar.html;
  // Table of contents from the article's h2s; the heading in view is marked as you read
  const toc = $('ar-toc');
  if (!ar.toc.length) toc.hidden = true;
  else {
    toc.querySelector('ol').innerHTML = ar.toc.map(([id, t]) => `<li><a href="#${id}">${esc(t)}</a></li>`).join('');
    const links = [...toc.querySelectorAll('a')];
    const mark = id => links.forEach(a => a.classList.toggle('is-active', a.hash === '#' + id));
    const heads = ar.toc.map(([id]) => document.getElementById(id));
    const onScroll = () => { let cur = heads[0]; heads.forEach(h => { if (h.getBoundingClientRect().top < 160) cur = h; }); mark(cur.id); };
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }
  // Share
  const url = encodeURIComponent(location.href);
  $('ar-fb').href = `https://www.facebook.com/sharer/sharer.php?u=${url}`;
  $('ar-in').href = `https://www.linkedin.com/sharing/share-offsite/?url=${url}`;
  $('ar-copy').addEventListener('click', () => { navigator.clipboard?.writeText(location.href); say('Đã sao chép liên kết'); });
  // More articles of the same kind, newest first
  $('ar-more').innerHTML = arAll.filter(x => x !== ar && x.type === ar.type).slice(0, 3).map(x =>
    `<a class="nt-card" href="article-detail.html?p=${x.slug}"><span class="nt-media"><img src="${x.img}" alt="" loading="lazy"></span><span class="nt-body"><span class="nt-meta">${x.day}<i aria-hidden="true"></i>${x.mins} phút đọc</span><b class="nt-title">${esc(x.title)}</b><span class="nt-excerpt">${esc(x.excerpt)}</span><span class="btn-text">Đọc tiếp <span class="arr" aria-hidden="true">→</span></span></span></a>`).join('');'''
    js = js.replace('__CATS__', json.dumps(CATS, ensure_ascii=False)).replace('__ICONS__', json.dumps({k: ICONS[k] for k in ('cal', 'clock', 'pen')}))
    s = common(shell(), 'Bài viết - Talent Connect Plus', 'Bài viết từ đội ngũ C-Sherpa của Talent Connect Plus.')
    s = set_main(s, main)
    s = s.replace('__PAGE_JS__', js)
    open('article-detail.html', 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    arts = load()
    n = build_listing(arts)
    build_detail(arts)
    print(f'c-sherpa-note.html: {n} articles; article-detail.html: {len(arts)} articles')
    for a in arts: print(f"  {a['day']}  {a['mins']:>2} min  toc {len(a['toc'])}  {a['slug']}")
