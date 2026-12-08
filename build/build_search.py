# Builds the site search:
#   assets/search-data.js - the index (courses, book, consulting, EduPartner, C-Sherpa profiles, podcast, C-Sherpa Note, events), read from the pages
#   search.html           - full results page with tabs, on the event-detail shell like the article pages
# The header search bar and quick-results panel live in assets/search.js + assets/search.css (loaded by every page).
# Run from the project folder after content changes:  python3 build/build_search.py
import html, json, re, sys
sys.path.insert(0, 'build')
import build_articles as ba

GROUPS = {'product': 'Sản phẩm', 'sherpa': 'C-Sherpa', 'article': 'Bài viết', 'event': 'Sự kiện'}
PILLAR_ANCHOR = {'People': 'pillar-people', 'Data': 'pillar-data', 'Marketing': 'pillar-commercial', 'Leadership': 'pillar-leadership'}


def data(page, did):
    s = open(page, encoding='utf-8').read()
    return json.loads(re.search(rf'<script type="application/json" id="{did}">(.*?)</script>', s, re.S).group(1).replace('<\\/', '</'))


def sherpas():
    s = open('assets/sherpa-data.js', encoding='utf-8').read()
    return json.loads(re.search(r'window\.TCP_SHERPAS = (\[.*?\]);', s, re.S).group(1))


def initials(name):
    # first and last word of each person (a pair gets both, joined by &), as on the C-Sherpa pages
    return ' & '.join((w[0][0] + (w[-1][0] if len(w) > 1 else '')).upper() for w in (p.split() for p in re.sub(r'^TS\.\s*', '', name).split('&')))


def text(t):
    return html.unescape(re.sub(r'<[^>]+>', ' ', t or '')).split()


def index():
    out = []
    add = lambda **k: out.append({f: html.unescape(v) if isinstance(v, str) and f != 'url' else v for f, v in k.items()})   # page data stores some names HTML-encoded (&amp;)
    # Courses (Training)
    for p in data('homepage-option-2.html', 'pg-data'):
        anchor = next(v for k, v in PILLAR_ANCHOR.items() if p['pillar'].startswith(k))
        for c in p['courses']:
            url = 'course-detail.html' if 'Story Telling' in c['name'] and 'Commercial' in c.get('sub', '') else f'training.html#{anchor}'   # the one course with its own page
            add(group='product', kind='Khóa học', title=c['name'], sub=c.get('sub', ''), desc=c.get('desc', ''), url=url, img=c.get('img') or p['img'], price=c.get('price', 0),
                kw=' '.join([p['pillar'], c.get('trainer', ''), c.get('who', '')]))
    # Book, consulting, EduPartner
    add(group='product', kind='Sách', title='Sách “Đỉnh”: Đối thoại độc quyền với 52 C-Sherpa', sub='Ấn bản từ TCP',
        desc='Những vết sẹo chưa từng được kể, những lần kiến tạo đỉnh cao mới.', url='sach-dinh.html', img='Sach-Dinh-CTA.png', kw='sach dinh book c-sherpa')
    add(group='product', kind='Consulting', title='Consulting', sub='Giải pháp kiến tạo năng lực tổ chức toàn diện',
        desc='Không mơ hồ về bản sắc. Không kiệt sức khi tăng trưởng. Hệ điều hành toàn diện giúp doanh nghiệp chuyển hóa chuyên môn thành tài sản thực sự.',
        url='consulting.html', img='https://talentconnectplus.edu.vn/wp-content/uploads/2026/04/DSC03057-scaled.jpg', kw='tu van doanh nghiep giai phap')
    for t, d in [('Đồng kiến tạo chiến lược', 'Cùng đội ngũ lãnh đạo làm rõ định hướng, chuyển chiến lược thành mục tiêu và lộ trình thực thi cụ thể cho từng khối.'),
                 ('Tái cấu trúc tổ chức', 'Thiết kế lại mô hình vận hành, cơ cấu và vai trò để tổ chức ra quyết định nhanh hơn và sẵn sàng cho giai đoạn tăng trưởng mới.'),
                 ('Phát triển đội ngũ lãnh đạo', 'Xây dựng khung năng lực và đội ngũ kế cận, giúp chiến lược được thực thi bởi những con người phù hợp ở mỗi vị trí then chốt.')]:
        add(group='product', kind='Consulting', title=t, sub='Consulting Solutions', desc=d, url='consulting.html#giai-phap',
            img='https://talentconnectplus.edu.vn/wp-content/uploads/2026/04/DSC03057-scaled.jpg', kw='consulting tu van')
    add(group='product', kind='EduPartner', title='EduPartner', sub='Đối tác chiến lược toàn diện',
        desc='Tích hợp từ giải pháp định vị, vận hành tuyển sinh đến chuẩn hóa năng lực thực tiễn cho thế hệ kế thừa.',
        url='edu-partner.html', img='https://talentconnectplus.edu.vn/wp-content/uploads/2025/08/hinh4.webp', kw='edu partner truong hoc dai hoc tuyen sinh')
    # C-Sherpa profiles (assets/sherpa-data.js, built from the C-Sherpa spreadsheet); no photo -> the row shows the initials
    for p in sherpas():
        add(group='sherpa', kind='C-Sherpa', title=p['name'], sub=' · '.join(x for x in [p['title'], p['company']] if x), desc=(p['bio'] or [''])[0],
            url=f'c-sherpa.html?p={p["slug"]}', img=p['img'] or '', ini=initials(p['name']), kw=' '.join(['c-sherpa chuyen gia', *p['bio'][1:]]))
    # Podcast
    for e in data('a-cup-of-leadership.html', 'pc-data'):
        add(group='article', kind='Podcast', title=e['title'], sub=f'A Cup of Leadership · {e["tag"]} · C-Sherpa {e["sherpa"]}', desc=f'Thời lượng {e["dur"]}',
            url=f'a-cup-of-leadership.html#tap-{e["n"]}', img=f'https://i.ytimg.com/vi/{e["yt"]}/hqdefault.jpg', kw=f'{e["sherpa"]} a cup of leadership podcast')
    # C-Sherpa Note
    for a in ba.load():
        add(group='article', kind=ba.CATS[a['type']][0], title=a['title'], sub=f'{a["day"]} · {a["mins"]} phút đọc', desc=a['excerpt'],
            url=f'article-detail.html?p={a["slug"]}', img=a['img'], kw=' '.join([t for _, t in a['toc']]))
    # Events
    for e in data('event-detail.html', 'ev-data'):
        add(group='event', kind=e['type'], title=e['title'], sub=f'{e["time"]} · {e["day"]}', desc=e.get('summary', ''), url=f'event-detail.html?e={e["id"]}',
            img=e['img'], kw=f'su kien event {e.get("place", "")} {e.get("audience", "")}', date=e['date'])
    return out


CSS = r"""
/* ── Search results page ── */
.sr-hero{margin-top:0;padding:128px 0 56px}
@media(max-width:767px){.sr-hero{padding:96px 0 40px}}
.sr-hero h1{font-family:var(--font-display);font-size:48px;font-weight:700;line-height:54px;letter-spacing:-1.2px;color:var(--ink)}
.sr-form{display:flex;align-items:center;gap:12px;max-width:760px;margin-top:24px;padding:8px 8px 8px 20px;border:1px solid var(--hairline);border-radius:var(--r-full);background:#fff;box-shadow:0 12px 32px rgba(11,11,64,.08);transition:border-color var(--dur-fast),box-shadow var(--dur-fast)}
.sr-form:focus-within{border-color:var(--primary-tint);box-shadow:0 0 0 4px var(--primary-wash),0 12px 32px rgba(11,11,64,.08)}
.sr-form svg{flex:none;color:var(--ink-muted)}
.sr-form input{flex:1;min-width:0;height:44px;border:0;outline:0;background:none;font:500 18px/26px var(--font-display);color:var(--ink)}
.sr-form input::placeholder{color:var(--ink-subtle)}
.sr-count{margin-top:16px;font-size:15px;line-height:22px;color:var(--ink-muted)}
.sr-count b{color:var(--ink);font-weight:600}
.sr-main{padding-top:64px}   /* clears the hero sheet's rounded bottom, which overlaps this section */
.sr-tabs{position:sticky;top:84px;z-index:5;display:flex;gap:28px;margin-bottom:32px;border-bottom:1px solid var(--hairline);background:var(--canvas)}
.sr-tab{position:relative;display:inline-flex;align-items:center;gap:8px;padding:18px 0 16px;border:0;background:none;font:600 16px/22px var(--font-display);color:var(--ink-muted);cursor:pointer;transition:color var(--dur-fast)}
.sr-tab:hover{color:var(--ink)}
.sr-tab span{min-width:24px;height:22px;padding:0 7px;border-radius:var(--r-full);background:var(--surface-indigo);font-size:12px;line-height:22px;text-align:center;color:var(--ink-muted)}
.sr-tab.is-active{color:var(--primary)}
.sr-tab.is-active span{background:var(--primary);color:#fff}
.sr-tab.is-active::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:2px;border-radius:2px;background:var(--primary)}
.sr-chips{display:flex;flex-wrap:wrap;gap:8px;margin:-12px 0 24px}
.sr-group + .sr-group{margin-top:48px}
.sr-group-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin-bottom:8px}
.sr-group-head h2{font-family:var(--font-display);font-size:24px;font-weight:600;line-height:30px;letter-spacing:-0.4px;color:var(--ink)}
.sr-more{display:inline-flex;align-items:center;gap:6px;border:0;background:none;font:600 15px/22px var(--font-display);color:var(--primary);cursor:pointer;transition:color var(--dur-fast)}
.sr-more:hover{color:var(--primary-bright)}
.sr-list{display:flex;flex-direction:column}
.sr-row{display:grid;grid-template-columns:200px minmax(0,1fr) auto;gap:24px;align-items:center;padding:20px 0;border-bottom:1px solid var(--hairline)}
.sr-row:last-child{border-bottom:0}
.sr-thumb{display:block;aspect-ratio:16/10;overflow:hidden;border-radius:var(--r-md);background:var(--media-fill,var(--surface-indigo))}
.sr-thumb img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--ease)}
.sr-row:hover .sr-thumb img{transform:scale(1.06)}
.sr-thumb.is-person img{object-position:center 25%}   /* C-Sherpa portraits: keep the face in the crop */
.sr-ini{display:flex;align-items:center;justify-content:center;font-family:var(--font-display);font-size:32px;font-weight:700;letter-spacing:-.8px;color:var(--primary);background:linear-gradient(180deg,var(--primary-wash) 0%,var(--primary-tint) 100%)}   /* C-Sherpa without a photo: initials */
.sr-body{display:flex;flex-direction:column;gap:6px;min-width:0}
.sr-kind{display:flex;align-items:center;gap:8px;font-size:13px;line-height:18px;color:var(--ink-muted)}
.sr-kind .ev-type{height:24px}
.sr-title{font-family:var(--font-display);font-size:20px;font-weight:600;line-height:27px;letter-spacing:-0.3px;color:var(--ink);transition:color var(--dur-fast)}
.sr-row:hover .sr-title{color:var(--primary)}
.sr-desc{font-size:15px;line-height:23px;color:var(--ink-muted);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.sr-go{flex:none;width:44px;height:44px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;border:1px solid var(--hairline);color:var(--primary);transition:background var(--dur-fast),border-color var(--dur-fast),color var(--dur-fast)}
.sr-row:hover .sr-go{background:var(--primary);border-color:var(--primary);color:#fff}
.sr-empty{display:flex;flex-direction:column;align-items:center;gap:12px;padding:72px 0 40px;text-align:center}
.sr-empty h2{font-family:var(--font-display);font-size:24px;font-weight:600;line-height:30px;color:var(--ink)}
.sr-empty p{font-size:16px;line-height:24px;color:var(--ink-muted)}
.sr-empty .sr-chips{justify-content:center;margin:12px 0 0}
.sr-tab{white-space:nowrap;flex:none}   /* a label never breaks onto two lines */
@media(max-width:767px){
.sr-main{padding-top:48px}
.sr-tabs{top:68px;gap:20px;margin:0 -16px 20px;padding:0 16px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}   /* one row that scrolls sideways, edge to edge */
.sr-tabs::-webkit-scrollbar{display:none}
.sr-tab{gap:6px;padding:14px 0 12px;font-size:15px;line-height:20px}
.sr-tab span{min-width:20px;height:20px;padding:0 6px;font-size:11px;line-height:20px}
.sr-chips{margin:-4px 0 20px}
.sr-group + .sr-group{margin-top:32px}
.sr-group-head{margin-bottom:4px}
.sr-group-head h2{font-size:22px;line-height:28px}
.sr-more{font-size:14px;line-height:20px}
.sr-row{grid-template-columns:104px minmax(0,1fr);gap:14px;align-items:start;padding:16px 0}   /* compact row: thumbnail + text, the arrow goes */
.sr-thumb{aspect-ratio:1/1;border-radius:var(--r-md)}
.sr-go{display:none}
.sr-body{gap:4px}
.sr-kind{flex-wrap:wrap;gap:4px 6px;font-size:12px;line-height:16px}
.sr-kind .ev-type{height:22px;padding:0 8px;font-size:11px}
.sr-title{font-size:16px;line-height:22px;letter-spacing:-.1px}
.sr-desc{font-size:14px;line-height:20px}
.sr-empty{padding:48px 0 24px}
.sr-empty h2{font-size:20px;line-height:26px}
}
"""

SEARCH_SVG = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'


def build_page():
    main = f'''
<section class="sheet indigo sr-hero" id="tim-kiem">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb" data-ab><a href="homepage-option-2.html">Trang chủ</a><span aria-hidden="true">/</span><span aria-current="page">Tìm kiếm</span></nav>
    <h1 data-ab>Kết quả tìm kiếm</h1>
    <form class="sr-form" id="sr-form" role="search" action="search.html" data-ab>{SEARCH_SVG}<input type="search" name="q" id="sr-q" placeholder="Tìm khóa học, bài viết, sự kiện…" autocomplete="off" aria-label="Từ khóa tìm kiếm"><button type="submit" class="btn btn-primary btn-md">Tìm kiếm</button></form>
    <p class="sr-count" id="sr-count" data-ab></p>
  </div>
</section>

<section class="sheet white sr-main">
  <div class="wrap">
    <div class="sr-tabs" role="tablist" id="sr-tabs"></div>
    <div id="sr-results"></div>
  </div>
</section>
'''
    js = '''  // Search results page: ?q=<keywords>&tab=<all|product|sherpa|article|event>; matching and highlighting come from assets/search.js
  const srQ = new URLSearchParams(location.search).get('q') || '';
  const srTabs = [['all', 'Tất cả'], ['product', 'Sản phẩm'], ['sherpa', 'C-Sherpa'], ['article', 'Bài viết'], ['event', 'Sự kiện']];
  const srKinds = { product: ['Khóa học', 'Sách', 'Consulting', 'EduPartner'], article: ['Podcast', 'C-Sherpa Note'] };
  let srTab = new URLSearchParams(location.search).get('tab') || 'all', srKind = '';
  const srEl = id => document.getElementById(id);
  srEl('sr-q').value = srQ;
  const srHits = window.TCPSearch ? TCPSearch.find(srQ) : [];
  document.title = srQ ? `“${srQ}” - Tìm kiếm - Talent Connect Plus` : 'Tìm kiếm - Talent Connect Plus';
  const srEsc = TCPSearch.esc, srMark = TCPSearch.mark;
  srEl('sr-count').innerHTML = srQ ? `<b>${srHits.length}</b> kết quả cho “<b>${srEsc(srQ)}</b>”` : 'Nhập từ khóa để tìm khóa học, C-Sherpa, bài viết và sự kiện.';
  const srArrow = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  const srRow = r => `<a class="sr-row" href="${r.url}">${r.img ? `<span class="sr-thumb${r.group === 'sherpa' ? ' is-person' : ''}"><img src="${r.img}" alt="" loading="lazy"></span>` : `<span class="sr-thumb sr-ini" aria-hidden="true">${srEsc(r.ini || '')}</span>`}<span class="sr-body"><span class="sr-kind"><span class="ev-type">${r.kind}</span>${srEsc(r.sub)}</span><span class="sr-title">${srMark(r.title, srQ)}</span><span class="sr-desc">${srMark(r.desc, srQ)}</span></span><span class="sr-go">${srArrow}</span></a>`;
  const srPopular = ['First Time Manager', 'Data Analytics', 'AI', 'Lãnh đạo', 'Podcast', 'Workshop'];
  const srEmpty = () => `<div class="sr-empty"><div class="icon-tile">${TCPSearch.icon}</div><h2>${srQ ? `Không tìm thấy kết quả cho “${srEsc(srQ)}”` : 'Bạn đang tìm gì?'}</h2><p>Thử từ khóa ngắn hơn, hoặc bắt đầu với một gợi ý:</p><div class="sr-chips">${srPopular.map(p => `<a class="chip" href="search.html?q=${encodeURIComponent(p)}">${p}</a>`).join('')}</div></div>`;
  const srRender = () => {
    const n = g => g === 'all' ? srHits.length : srHits.filter(r => r.group === g).length;
    srEl('sr-tabs').innerHTML = srTabs.map(([k, t]) => `<button type="button" class="sr-tab${k === srTab ? ' is-active' : ''}" role="tab" aria-selected="${k === srTab}" data-tab="${k}">${t}<span>${n(k)}</span></button>`).join('');
    const out = srEl('sr-results');
    if (!srHits.length) { out.innerHTML = srEmpty(); return; }
    if (srTab === 'all') {
      out.innerHTML = srTabs.slice(1).map(([g, t]) => { const list = srHits.filter(r => r.group === g); if (!list.length) return '';
        return `<section class="sr-group"><div class="sr-group-head"><h2>${t}</h2>${list.length > 4 ? `<button type="button" class="sr-more" data-tab="${g}">Xem tất cả ${list.length} ${srArrow}</button>` : ''}</div><div class="sr-list">${list.slice(0, 4).map(srRow).join('')}</div></section>`; }).join('');
      return;
    }
    let list = srHits.filter(r => r.group === srTab);
    const kinds = (srKinds[srTab] || []).filter(k => list.some(r => r.kind === k));
    const chips = kinds.length > 1 ? `<div class="sr-chips">${['', ...kinds].map(k => `<button type="button" class="chip${k === srKind ? ' is-selected' : ''}" data-kind="${k}" aria-pressed="${k === srKind}">${k || 'Tất cả'}</button>`).join('')}</div>` : '';
    if (srKind) list = list.filter(r => r.kind === srKind);
    out.innerHTML = list.length ? chips + `<div class="sr-list">${list.map(srRow).join('')}</div>` : srEmpty();
  };
  document.addEventListener('click', e => {
    const t = e.target.closest('[data-tab]'); if (t) { srTab = t.dataset.tab; srKind = ''; const u = new URL(location.href); u.searchParams.set('tab', srTab); history.replaceState(null, '', u); srRender(); scrollTo({ top: Math.min(scrollY, document.querySelector('.sr-main').offsetTop - 80), behavior: 'smooth' }); }
    const k = e.target.closest('[data-kind]'); if (k) { srKind = k.dataset.kind; srRender(); }
  });
  srRender();'''
    s = ba.common(ba.shell(), 'Tìm kiếm - Talent Connect Plus', 'Tìm khóa học, bài viết, podcast và sự kiện của Talent Connect Plus.')
    s = ba.rep(s, '</style>', CSS + '</style>')
    s = ba.set_main(s, main)
    s = s.replace('__PAGE_JS__', js)
    open('search.html', 'w', encoding='utf-8').write(s)


PAGES = ['homepage-option-2.html', 'about.html', 'consulting.html', 'events.html', 'event-detail.html', 'event-template.html',
         'a-cup-of-leadership.html', 'course-detail.html', 'course-template.html', 'training.html',
         'sach.html', 'sach-dinh.html', 'edu-partner.html']
# shared site features loaded on every page: (stylesheet, scripts). Scripts go just before the page script, in this order.
SHARED = [('assets/search.css', ['assets/search-data.js', 'assets/search.js']), ('assets/cart.css', ['assets/cart.js']), ('assets/select.css', ['assets/select.js'])]


def inject(page):
    # load the shared features on a page (search, cart): styles after the page CSS, scripts just before the page script
    s = open(page, encoding='utf-8').read(); added = False
    for css, scripts in SHARED:
        if f'href="{css}"' in s: continue
        link = f'<link rel="stylesheet" href="{css}">'
        k = s.index('</head>'); s = s[:k] + link + '\n' + s[k:]
        k = s.rindex('\n<script>'); s = s[:k + 1] + ''.join(f'<script src="{js}"></script>\n' for js in scripts) + s[k + 1:]
        added = True
    if added: open(page, 'w', encoding='utf-8').write(s)
    return added


if __name__ == '__main__':
    print('shared features added to:', [p for p in PAGES if inject(p)])
    import subprocess; subprocess.run([sys.executable, 'build/build_articles.py'], check=True)   # article pages inherit it from event-detail
    items = index()
    open('assets/search-data.js', 'w', encoding='utf-8').write(
        '// Site search index, generated by build/build_search.py - do not edit by hand\nwindow.TCP_SEARCH = ' + json.dumps(items, ensure_ascii=False, indent=0) + ';\n')
    build_page()
    from collections import Counter
    print('index:', len(items), dict(Counter(i['kind'] for i in items)))
