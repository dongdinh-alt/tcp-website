# Builds certificate.html (Tra cứu chứng chỉ) on the event-detail shell (nav, phone menu, footer, search, cart).
# One page, four views picked by the URL:
#   certificate.html                  search form
#   certificate.html?q=<name>         matching students (table + paging), or no results
#   certificate.html?hv=<student id>  the student's certificates
#   certificate.html?id=<cert id>     one certificate: image, download, copy link, share, details
# Layout from Figma (TCP-2026, section "Ceritficate"); every style uses the tcp-v2 tokens and components
# (.sheet, .crumbs, .text-field, .btn, .course-card, .data-table, .pager, .icon-btn, .overline, .toast).
# Sample data lives in CRT_DATA below until the real certificate service exists.
# Run from the project folder:  python3 build/build_certificate.py
import json, sys
sys.path.insert(0, 'build')
import build_articles as ba

CSS = r"""
/* ── Certificate lookup ── */
.crt-hero{margin-top:0;padding:128px 0 72px}
.crt-hero h1{font-family:var(--font-display);font-size:48px;font-weight:700;line-height:54px;letter-spacing:-1.2px;color:var(--ink);text-wrap:balance}
.crt-lead{max-width:560px;margin-top:12px;font-size:18px;line-height:27px;color:var(--ink-secondary);text-wrap:pretty}
.crt-help{font-size:15px;line-height:22px;color:var(--ink-muted)}
.crt-help a{color:var(--primary);font-weight:600;text-decoration:underline;text-underline-offset:3px;transition:color var(--dur-fast)}
.crt-help a:hover{color:var(--primary-bright)}
/* search view: form left, artwork right */
.crt-split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:64px;align-items:center}
.crt-form{display:flex;flex-direction:column;gap:20px;margin-top:32px;max-width:560px}
.crt-form .field{min-width:0}
.crt-form .btn{width:100%}
.crt-art{aspect-ratio:1/1;border-radius:var(--r-section);overflow:hidden;background:#f3f4f6}
.crt-art img{width:100%;height:100%;object-fit:cover}
/* results view: pill search field, like the site search page */
.crt-search{display:flex;align-items:center;gap:12px;max-width:760px;margin-top:24px;padding:8px 8px 8px 20px;border:1px solid var(--hairline);border-radius:var(--r-full);background:#fff;box-shadow:0 12px 32px rgba(11,11,64,.08);transition:border-color var(--dur-fast),box-shadow var(--dur-fast)}
.crt-search:focus-within{border-color:var(--primary-tint);box-shadow:0 0 0 4px var(--primary-wash),0 12px 32px rgba(11,11,64,.08)}
.crt-search > svg{flex:none;color:var(--ink-muted)}
.crt-search input{flex:1;min-width:0;height:44px;border:0;outline:0;background:none;font:500 18px/26px var(--font-display);color:var(--ink)}
.crt-search input::placeholder{color:var(--ink-subtle)}
.crt-count{margin-top:16px;font-size:15px;line-height:22px;color:var(--ink-muted)}
.crt-count b{color:var(--ink);font-weight:600}
.crt-main{padding-top:64px}   /* clears the hero sheet's rounded bottom */
/* DS data table */
.data-table{width:100%;border-collapse:separate;border-spacing:0;border:1px solid var(--hairline);border-radius:var(--r-xl);overflow:hidden;font-size:14px;line-height:20px;background:#fff}
.data-table th,.data-table td{padding:12px 16px;text-align:left;border-bottom:1px solid var(--hairline);vertical-align:middle}
.data-table th{font-family:var(--font-display);font-weight:600;color:var(--ink-muted);background:var(--surface-subtle);font-size:13px}
.data-table tr:last-child td{border-bottom:none}
.data-table td{color:var(--ink-secondary)}
.crt-table td{height:64px}
.crt-table .crt-n{width:72px;color:var(--ink-muted);font-variant-numeric:tabular-nums}
.crt-table .crt-phone{width:200px;font-variant-numeric:tabular-nums}
.crt-table .crt-go{width:72px;text-align:right}
.crt-table tbody tr{cursor:pointer;transition:background var(--dur-fast)}
.crt-table tbody tr:hover{background:var(--surface-indigo)}
.crt-name{font-family:var(--font-display);font-size:15px;font-weight:600;color:var(--ink);transition:color var(--dur-fast)}
.crt-table tbody tr:hover .crt-name{color:var(--primary)}
.crt-table .icon-btn{width:36px;height:36px}
.crt-table tbody tr:hover .icon-btn{background:var(--primary);border-color:var(--primary);color:#fff}
/* DS pager */
.crt-foot{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:24px}
.crt-foot p{font-size:14px;line-height:20px;color:var(--ink-muted)}
.pager{display:flex;gap:6px;align-items:center}
.pager a,.pager span{width:40px;height:40px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-family:var(--font-display);font-size:15px;font-weight:600;color:var(--ink);border:1px solid transparent;transition:border-color var(--dur-fast)}
.pager a:hover{border-color:var(--hairline)}
.pager a.on{background:var(--secondary);color:#fff}
.pager .is-off{color:var(--ink-subtle)}
/* empty state */
.crt-empty{display:flex;flex-direction:column;align-items:center;gap:12px;padding:56px 0 24px;text-align:center}
.crt-empty .uc-icon{width:56px;height:56px;margin-bottom:4px}
.crt-empty .uc-icon svg{width:24px;height:24px}
.crt-empty h2{font-family:var(--font-display);font-size:24px;font-weight:600;line-height:30px;color:var(--ink)}
.crt-empty p{max-width:520px;font-size:16px;line-height:24px;color:var(--ink-muted);text-wrap:pretty}
.crt-empty .btn{margin-top:12px}
/* student view */
.crt-student{display:flex;flex-wrap:wrap;gap:16px 48px;margin-top:32px;padding:24px 28px;background:#fff;border:1px solid var(--hairline);border-radius:var(--r-xl);box-shadow:var(--shadow-card)}
.crt-student h2{width:100%;font-family:var(--font-display);font-size:18px;font-weight:600;line-height:24px;color:var(--ink)}
.crt-stat{display:flex;flex-direction:column;gap:4px}
.crt-stat span{font-size:14px;line-height:20px;color:var(--ink-muted)}
.crt-stat b{font-family:var(--font-display);font-size:20px;font-weight:600;line-height:26px;color:var(--ink)}
.crt-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.crt-grid .course-card{width:auto}
.crt-grid .cc-media{aspect-ratio:99/70;background:var(--surface-subtle)}
.crt-date{margin-top:4px;font-size:14px;line-height:20px;color:var(--ink-muted)}
/* certificate view */
.crt-detail{display:grid;grid-template-columns:minmax(0,1fr) 384px;gap:40px;margin-top:8px;padding:24px;background:#fff;border:1px solid var(--hairline);border-radius:var(--r-xl);box-shadow:var(--shadow-card)}
.crt-doc{display:flex;align-items:center;justify-content:center;padding:24px;background:var(--surface-subtle);border:1px solid var(--hairline);border-radius:var(--r-lg)}
.crt-doc img{width:100%;height:auto;box-shadow:0 12px 32px rgba(11,11,64,.08)}
.crt-side{display:flex;flex-direction:column;gap:24px;padding:8px 8px 8px 0}
.crt-side h1{margin-top:8px;font-family:var(--font-display);font-size:28px;font-weight:600;line-height:34px;letter-spacing:-.5px;color:var(--ink);text-wrap:balance}
.crt-verified{gap:6px;margin-top:12px}
.crt-verified svg{flex:none;margin-left:-2px}
.crt-actions{display:flex;flex-direction:column;gap:12px}
.crt-actions .btn{width:100%}
.crt-share{display:flex;align-items:center;gap:12px;font-size:15px;line-height:22px;color:var(--ink-secondary)}
.crt-share span{margin-right:4px}
.crt-fields{display:flex;flex-direction:column;border-top:1px solid var(--hairline)}
.crt-fields div{display:flex;flex-direction:column;gap:4px;padding:14px 0;border-bottom:1px solid var(--hairline)}
.crt-fields dt{font-size:14px;line-height:20px;color:var(--ink-muted)}
.crt-fields dd{font-size:16px;line-height:24px;font-weight:600;color:var(--ink)}
.crt-fields .crt-id{font-family:var(--font-mono);font-size:15px;letter-spacing:.3px}
@media(max-width:1023px){
.crt-detail{grid-template-columns:minmax(0,1fr)}
.crt-side{padding:0}
.crt-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:767px){
.crt-hero{padding:96px 0 40px}
.crt-hero h1{font-size:30px;line-height:36px;letter-spacing:-.6px}
.crt-lead{margin-top:8px;font-size:16px;line-height:24px}
.crt-split{grid-template-columns:minmax(0,1fr);gap:32px}
.crt-form{margin-top:24px;gap:16px}
.crt-art{border-radius:var(--r-xl)}
.crt-search{margin-top:20px;padding:6px 6px 6px 16px;gap:8px}
.crt-search input{height:40px;font-size:16px;line-height:24px}
.crt-search .btn{padding:0 14px}
.crt-main{padding-top:48px}
.data-table th,.data-table td{padding:12px}
.crt-table .crt-n{display:none}
.crt-table .crt-phone{width:auto;white-space:nowrap}
.crt-table .crt-go{width:48px;padding-left:0}
.crt-table .icon-btn{width:32px;height:32px}
.crt-foot{flex-direction:column-reverse;gap:12px}
.crt-empty{padding:32px 0 8px}
.crt-empty h2{font-size:22px;line-height:28px}
.crt-empty p{font-size:15px;line-height:22px}
.crt-student{gap:12px 32px;margin-top:24px;padding:20px}
.crt-stat b{font-size:18px;line-height:24px}
.crt-grid{grid-template-columns:minmax(0,1fr);gap:16px}
.crt-detail{gap:24px;padding:12px;margin-top:0}
.crt-doc{padding:12px}
.crt-side{gap:20px;padding:0 4px 8px}
.crt-side h1{font-size:26px;line-height:32px}
}
/* "Tải xuống PDF" prints the certificate alone, on one landscape page (Save as PDF in the print dialog) */
@media print{
@page{size:A4 landscape;margin:0}
body{background:#fff!important}
body *{visibility:hidden}
.crt-doc,.crt-doc *{visibility:visible}
.crt-doc{position:fixed;inset:0;padding:0;border:0;background:#fff}
.crt-doc img{width:100%;height:100%;object-fit:contain;box-shadow:none}
}
"""

ICON = {
    'search': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
}

# Sample records: students and their certificates (course, category, date). Replace with the certificate service.
COURSES = {
    'hr': ('HR Analytics Cho Lãnh Đạo Nhân Sự', 'People'),
    'data': ('Thông Thạo Dữ Liệu Như Chuyên Gia', 'Data'),
    'mind': ('Phong Cách Làm Việc Tỉnh Thức', 'Leadership'),
    'mgr': ('Trở Thành Nhà Quản Lý Thực Thụ', 'Management'),
    'story': ('Data Story Telling Cho Khối Commercial', 'Marketing'),
    'ftm': ('First Time Manager', 'Management'),
}
STUDENTS = [
    ('1042', 'Nguyễn Văn A', '0901234567', [('88122-A', 'hr', '2025-12-30'), ('88123-B', 'data', '2025-12-30'), ('88124-C', 'mind', '2025-12-30'), ('88125-D', 'mgr', '2025-12-30')]),
    ('1043', 'Nguyễn Văn A', '0918765432', [('88201-A', 'ftm', '2025-10-18')]),
    ('1051', 'Nguyễn Văn An', '0987654321', [('88310-A', 'data', '2025-11-22'), ('88311-B', 'story', '2026-02-14')]),
    ('1057', 'Nguyễn Văn Anh', '0912345678', [('88402-A', 'hr', '2025-09-06')]),
    ('1060', 'Nguyễn Văn Ánh', '0934567890', [('88415-A', 'mgr', '2026-03-21')]),
    ('1064', 'Nguyễn Văn An', '0978123456', [('88420-A', 'ftm', '2025-08-09'), ('88421-B', 'mind', '2025-12-13')]),
    ('1071', 'Nguyễn Văn Ân', '0965432178', [('88433-A', 'story', '2026-01-17')]),
    ('1078', 'Nguyễn Văn Anh', '0903456789', [('88447-A', 'data', '2025-07-26')]),
    ('1082', 'Nguyễn Văn Ái', '0389123456', [('88452-A', 'hr', '2026-04-11')]),
    ('1086', 'Nguyễn Văn An', '0356789012', [('88460-A', 'mgr', '2025-11-08')]),
    ('1090', 'Nguyễn Văn Anh', '0767890123', [('88471-A', 'ftm', '2026-05-23'), ('88472-B', 'mgr', '2026-05-23')]),
    ('1093', 'Nguyễn Văn Ẩn', '0798901234', [('88480-A', 'mind', '2025-10-04')]),
    ('1097', 'Nguyễn Văn Ánh', '0823456789', [('88489-A', 'story', '2026-03-07')]),
    ('1102', 'Nguyễn Văn An', '0845678901', [('88495-A', 'data', '2026-06-20')]),
    ('1108', 'Trần Thị Bích Ngọc', '0906543210', [('88503-A', 'hr', '2025-12-30'), ('88504-B', 'story', '2026-02-14')]),
    ('1112', 'Lê Minh Quân', '0911222333', [('88517-A', 'mgr', '2025-11-08')]),
    ('1119', 'Phạm Thu Hà', '0933444555', [('88526-A', 'mind', '2026-01-17')]),
    ('1125', 'Hoàng Đức Huy', '0977888999', [('88538-A', 'data', '2025-09-06'), ('88539-B', 'ftm', '2026-04-11')]),
]


def data():
    year = lambda d: d[:4]
    return {
        'courses': {k: {'title': t, 'cat': c} for k, (t, c) in COURSES.items()},
        'students': [{'id': i, 'name': n, 'phone': p, 'certs': [{'id': f'TCP-{year(d)}-{c}', 'course': k, 'date': d} for c, k, d in certs]}
                     for i, n, p, certs in STUDENTS],
    }


# The view renders inline, right where it sits in <main>, so its sections are in place (main > section) before the shell's
# entrance animation and other page scripts run.
MAIN = """<script type="application/json" id="crt-data">__DATA__</script>
<div class="toast" id="crt-toast" role="status" aria-live="polite"></div>
<div id="crt-view"></div>
<script>
(() => {
__JS__
})();
</script>"""

JS = r'''  // Certificate lookup: certificate.html (search) · ?q= (matching students) · ?hv= (a student's certificates) · ?id= (one certificate)
  const crtData = JSON.parse(document.getElementById('crt-data').textContent);
  const crtP = new URLSearchParams(location.search), crtView = document.getElementById('crt-view');
  const crtEsc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const crtFold = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase().replace(/\s+/g, ' ').trim();
  const crtMask = p => p.slice(0, 3) + '***' + p.slice(-4);
  const crtDate = d => { const [y, m, day] = d.split('-'); return `${+day} tháng ${+m}, ${y}`; };
  const crtPage = 'certificate.html', crtHome = 'homepage-option-2.html', crtContact = 'homepage-option-2.html#ket-noi';
  const crtIco = {
    search: '__SEARCH__',
    arrow: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    prev: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg>',
    next: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>',
    download: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>',
    link: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1 1"/><path d="M14 10a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1-1"/></svg>',
    fb: '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5H16l.5-3h-3V8.6c0-.9.3-1.6 1.6-1.6h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.3H8v3h2.5V21h3z"/></svg>',
    li: '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.9 8.6H3.8V20h3.1V8.6zM5.3 3.6a1.8 1.8 0 1 0 0 3.6 1.8 1.8 0 0 0 0-3.6zM20.2 13.5c0-3.1-1.7-4.6-4-4.6-1.8 0-2.6 1-3.1 1.7V8.6H10V20h3.1v-5.6c0-1.5.3-2.9 2.1-2.9 1.8 0 1.8 1.7 1.8 3V20h3.2v-6.5z"/></svg>',
    mail: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    seal: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76Z"/><path d="m9 12 2 2 4-4"/></svg>',
    none: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4M9 9l6 4M15 9l-6 4"/></svg>',
  };
  const crtCrumbs = (...items) => `<nav class="crumbs" aria-label="Breadcrumb" data-ab><a href="${crtHome}">Trang chủ</a>${items.map(([t, h]) => `<span aria-hidden="true">/</span>${h ? `<a href="${h}">${crtEsc(t)}</a>` : `<span aria-current="page">${crtEsc(t)}</span>`}`).join('')}</nav>`;
  const crtHelp = `<p class="crt-help" data-ab>Không tìm thấy chứng chỉ? <a href="${crtContact}">Liên hệ hỗ trợ</a></p>`;
  const crtEmpty = (title, text) => `<div class="crt-empty"><span class="uc-icon">${crtIco.none}</span><h2>${title}</h2><p>${text}</p><a class="btn btn-primary btn-md" href="${crtContact}">Liên hệ hỗ trợ</a></div>`;
  const crtSheet = (hero, main) => `<section class="sheet indigo crt-hero"><div class="wrap">${hero}</div></section>` + (main ? `<section class="sheet white crt-main"><div class="wrap">${main}</div></section>` : '');
  const crtStudent = id => crtData.students.find(s => s.id === id);
  const crtFind = id => { for (const s of crtData.students) { const c = s.certs.find(c => c.id === id); if (c) return [s, c]; } return []; };
  const crtTitle = t => { document.title = `${t} - Talent Connect Plus`; };

  // 1 · search form
  const crtSearchView = () => {
    crtTitle('Tra cứu chứng chỉ');
    return crtSheet(`<div class="crt-split"><div>${crtCrumbs(['Chứng chỉ đào tạo'])}
      <h1 data-ab>Truy xuất chứng chỉ đào tạo</h1>
      <p class="crt-lead" data-ab>Nhập thông tin bên dưới để tìm chứng chỉ của bạn tại Talent Connect Plus.</p>
      <form class="crt-form" action="${crtPage}" data-ab>
        <label class="field"><span class="field-label">Họ và tên</span><input class="text-field" type="search" name="q" required minlength="2" autocomplete="name" placeholder="Nhập họ tên, không dấu (Vd. NGUYEN VAN A)"></label>
        <button type="submit" class="btn btn-primary">Tìm chứng chỉ</button>
        ${crtHelp}
      </form></div>
      <div class="crt-art" data-ab><img src="assets/cert-lookup.jpg" alt="Chứng chỉ Talent Connect Plus" width="1208" height="1208"></div></div>`);
  };

  // 2 · matching students
  const crtResultsView = q => {
    const fq = crtFold(q), hits = fq.length < 2 ? [] : crtData.students.filter(s => crtFold(s.name).includes(fq));
    const per = 10, pages = Math.max(1, Math.ceil(hits.length / per)), page = Math.min(pages, Math.max(1, +crtP.get('page') || 1));
    const list = hits.slice((page - 1) * per, page * per), two = n => String(n).padStart(2, '0');
    crtTitle(`“${q}” - Tra cứu chứng chỉ`);
    const url = p => `${crtPage}?q=${encodeURIComponent(q)}${p > 1 ? `&page=${p}` : ''}`;
    const hero = `${crtCrumbs(['Chứng chỉ đào tạo', crtPage], ['Kết quả tìm kiếm'])}
      <h1 data-ab>Truy xuất chứng chỉ đào tạo</h1>
      <form class="crt-search" action="${crtPage}" role="search" data-ab>${crtIco.search}<input type="search" name="q" value="${crtEsc(q)}" required minlength="2" placeholder="Nhập họ tên, không dấu (Vd. NGUYEN VAN A)" aria-label="Họ và tên học viên"><button type="submit" class="btn btn-primary btn-md">Tìm kiếm</button></form>
      <p class="crt-count" data-ab>${hits.length ? `Hiển thị <b>${two(list.length)}</b> trên <b>${two(hits.length)}</b> kết quả cho “<b>${crtEsc(q)}</b>”` : `Không có kết quả cho “<b>${crtEsc(q)}</b>”`}</p>`;
    if (!hits.length) return crtSheet(hero, crtEmpty('Không có kết quả phù hợp', 'Không tìm thấy học viên nào với họ tên bạn nhập. Hãy kiểm tra lại họ tên đầy đủ, hoặc liên hệ để nhận được sự hỗ trợ tốt nhất.'));
    const rows = list.map((s, i) => `<tr data-href="${crtPage}?hv=${s.id}"><td class="crt-n">${two((page - 1) * per + i + 1)}</td><td><a class="crt-name" href="${crtPage}?hv=${s.id}">${crtEsc(s.name)}</a></td><td class="crt-phone">${crtMask(s.phone)}</td><td class="crt-go"><span class="icon-btn" aria-hidden="true">${crtIco.arrow}</span></td></tr>`).join('');
    const pager = pages < 2 ? '' : `<nav class="pager" aria-label="Phân trang">${page > 1 ? `<a href="${url(page - 1)}" aria-label="Trang trước">${crtIco.prev}</a>` : `<span class="is-off" aria-hidden="true">${crtIco.prev}</span>`}${Array.from({ length: pages }, (_, i) => i + 1).map(p => `<a href="${url(p)}"${p === page ? ' class="on" aria-current="page"' : ''}>${p}</a>`).join('')}${page < pages ? `<a href="${url(page + 1)}" aria-label="Trang sau">${crtIco.next}</a>` : `<span class="is-off" aria-hidden="true">${crtIco.next}</span>`}</nav>`;
    return crtSheet(hero, `<table class="data-table crt-table"><thead><tr><th class="crt-n" scope="col">STT</th><th scope="col">Họ và tên</th><th class="crt-phone" scope="col">Số điện thoại</th><th class="crt-go" scope="col" aria-label="Chi tiết"></th></tr></thead><tbody>${rows}</tbody></table>
      <div class="crt-foot">${crtHelp}${pager}</div>`);
  };

  // 3 · a student's certificates
  const crtStudentView = s => {
    if (!s) return crtNotFound();
    crtTitle(`${s.name} - Chứng chỉ đào tạo`);
    const cards = s.certs.map(c => { const k = crtData.courses[c.course];
      return `<a class="course-card" href="${crtPage}?id=${c.id}" data-ab><span class="cc-media"><img src="assets/cert-sample.jpg" alt="" loading="lazy" width="1584" height="1120"></span><span class="cc-body"><span class="overline">${k.cat}</span><span class="cc-title">${crtEsc(k.title)}</span><span class="crt-date">Ngày cấp: ${crtDate(c.date)}</span></span></a>`; }).join('');
    return crtSheet(`${crtCrumbs(['Chứng chỉ đào tạo', crtPage], [`Học viên ${s.name}`])}
      <h1 data-ab>Chứng chỉ đào tạo</h1>
      <div class="crt-student" data-ab><h2>Thông tin học viên</h2><div class="crt-stat"><span>Họ và tên học viên</span><b>${crtEsc(s.name)}</b></div><div class="crt-stat"><span>Số khóa học đã hoàn thành</span><b>${s.certs.length}</b></div></div>`,
      `<div class="s-head" data-ab><h2 class="s-title">Danh sách chứng chỉ</h2></div><div class="crt-grid">${cards}</div>`);
  };

  // 4 · one certificate
  const crtCertView = (s, c) => {
    if (!c) return crtNotFound();
    const k = crtData.courses[c.course], link = encodeURIComponent(location.href);
    crtTitle(`${k.title} - Chứng chỉ của ${s.name}`);
    return crtSheet(`${crtCrumbs(['Chứng chỉ đào tạo', crtPage], [`Học viên ${s.name}`, `${crtPage}?hv=${s.id}`], ['Chi tiết chứng chỉ'])}
      <article class="crt-detail" data-ab>
        <div class="crt-doc"><img src="assets/cert-sample.jpg" alt="Chứng chỉ ${crtEsc(k.title)} cấp cho ${crtEsc(s.name)}" width="1584" height="1120"></div>
        <div class="crt-side">
          <div><p class="overline">${k.cat}</p><h1>${crtEsc(k.title)}</h1><span class="tag tag-wash crt-verified">${crtIco.seal}Chứng chỉ hợp lệ</span></div>
          <div class="crt-actions"><button type="button" class="btn btn-primary btn-md" data-crt="print">${crtIco.download}Tải xuống PDF</button><button type="button" class="btn btn-secondary btn-md" data-crt="copy">${crtIco.link}Sao chép đường dẫn</button></div>
          <div class="crt-share"><span>Chia sẻ qua:</span><a class="icon-btn" href="https://www.facebook.com/sharer/sharer.php?u=${link}" target="_blank" rel="noopener" aria-label="Chia sẻ qua Facebook">${crtIco.fb}</a><a class="icon-btn" href="https://www.linkedin.com/sharing/share-offsite/?url=${link}" target="_blank" rel="noopener" aria-label="Chia sẻ qua LinkedIn">${crtIco.li}</a><a class="icon-btn" href="mailto:?subject=${encodeURIComponent('Chứng chỉ ' + k.title)}&body=${link}" aria-label="Chia sẻ qua email">${crtIco.mail}</a></div>
          <dl class="crt-fields"><div><dt>ID chứng chỉ</dt><dd class="crt-id">${c.id}</dd></div><div><dt>Ngày cấp</dt><dd>${crtDate(c.date)}</dd></div><div><dt>Tên khóa học</dt><dd>${crtEsc(k.title)}</dd></div><div><dt>Họ tên học viên</dt><dd>${crtEsc(s.name)}</dd></div></dl>
        </div>
      </article>`);
  };

  const crtNotFound = () => { crtTitle('Không tìm thấy chứng chỉ');
    return crtSheet(`${crtCrumbs(['Chứng chỉ đào tạo', crtPage], ['Không tìm thấy'])}<h1 data-ab>Truy xuất chứng chỉ đào tạo</h1>`,
      crtEmpty('Không tìm thấy chứng chỉ', 'Đường dẫn này không khớp với chứng chỉ nào. Hãy tìm lại theo họ tên, hoặc liên hệ để nhận được sự hỗ trợ.').replace('</div>', `<a class="btn btn-secondary btn-md" href="${crtPage}">Tìm lại theo họ tên</a></div>`)); };

  crtView.outerHTML = crtP.has('id') ? crtCertView(...crtFind(crtP.get('id')))
    : crtP.has('hv') ? crtStudentView(crtStudent(crtP.get('hv')))
    : crtP.get('q') ? crtResultsView(crtP.get('q').trim()) : crtSearchView();

  const crtToast = msg => { const t = document.getElementById('crt-toast'); t.textContent = msg; t.classList.add('show'); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('show'), 2400); };
  document.addEventListener('click', e => {
    const a = e.target.closest('[data-crt]');
    if (a && a.dataset.crt === 'print') window.print();
    if (a && a.dataset.crt === 'copy') {
      const legacy = () => { const t = document.createElement('textarea'); t.value = location.href; t.style.cssText = 'position:fixed;opacity:0'; document.body.appendChild(t); t.select(); const ok = document.execCommand('copy'); t.remove(); return ok; };
      (navigator.clipboard ? navigator.clipboard.writeText(location.href) : Promise.reject()).catch(() => { if (!legacy()) throw 0; })
        .then(() => crtToast('Đã sao chép đường dẫn'), () => crtToast('Không sao chép được, hãy copy từ thanh địa chỉ'));
    }
    const row = e.target.closest('tr[data-href]'); if (row && !e.target.closest('a')) location.href = row.dataset.href;   // the whole row opens the student
  });'''


if __name__ == '__main__':
    s = ba.common(ba.shell(), 'Tra cứu chứng chỉ - Talent Connect Plus', 'Tra cứu và xác thực chứng chỉ đào tạo của học viên Talent Connect Plus.')
    s = ba.rep(s, '</style>', CSS + '</style>')
    s = ba.set_main(s, MAIN.replace('__DATA__', json.dumps(data(), ensure_ascii=False).replace('</', '<\\/')).replace('__JS__', JS.replace('__SEARCH__', ICON['search'])))
    s = s.replace('__PAGE_JS__', '  // certificate views render inline in <main> (see build/build_certificate.py)')
    open('certificate.html', 'w', encoding='utf-8').write(s)
    print('wrote certificate.html')
