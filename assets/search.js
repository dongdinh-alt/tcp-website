// Site search, shared by every page.
// - Header: the search icon opens a search bar inside the header pill (the pill grows downward with an ease-out),
//   typing shows up to 6 quick results in a mega-menu style panel with the keywords highlighted, Enter opens search.html.
// - window.TCPSearch.find / mark / esc are also used by search.html for the full results.
// Matching ignores case and Vietnamese accents ("lanh dao" finds "Lãnh đạo"). Index: assets/search-data.js (build/build_search.py).
(() => {
  const DATA = window.TCP_SEARCH || [];
  const ICON = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>';
  const CLOSE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>';
  const ARROW = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  const POPULAR = ['First Time Manager', 'Data Analytics', 'AI', 'Lãnh đạo', 'Podcast', 'Workshop'];

  // ---------- matching ----------
  // fold() keeps one output character per input character, so match positions map straight back onto the original text
  const fold = s => { s = (s || '').normalize('NFC'); let f = ''; for (let i = 0; i < s.length; i++) { const c = s[i].normalize('NFD')[0].toLowerCase(); f += c === 'đ' ? 'd' : c; } return [s, f]; };
  const tokens = q => fold(q)[1].split(/[^\p{L}\p{N}]+/u).filter(Boolean);
  const esc = t => (t || '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const prepared = DATA.map((r, i) => ({ r, i, title: fold(r.title)[1], kind: fold(r.kind)[1], sub: fold(r.sub)[1], desc: fold(r.desc)[1], kw: fold(r.kw)[1] }));
  const find = q => {
    const ts = tokens(q); if (!ts.length) return [];
    const phrase = ts.join(' ');
    return prepared.map(p => {
      let score = 0;
      for (const t of ts) {
        const s = (p.title.includes(t) ? 6 : 0) + (p.kind.includes(t) ? 3 : 0) + (p.sub.includes(t) ? 2 : 0) + (p.desc.includes(t) ? 1 : 0) + (p.kw.includes(t) ? 1 : 0);
        if (!s) return null;                                                        // every keyword has to match somewhere
        score += s + (new RegExp(`(^|[^\\p{L}\\p{N}])${t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`, 'u').test(p.title) ? 2 : 0);   // word start in the title
      }
      if (p.title.includes(phrase)) score += 8;
      return { p, score };
    }).filter(Boolean).sort((a, b) => b.score - a.score || a.p.i - b.p.i).map(x => x.p.r);
  };
  // wrap every keyword hit in <mark>, escaping the rest
  const mark = (text, q) => {
    const [s, f] = fold(text), ts = tokens(q), hit = new Array(s.length).fill(false);
    for (const t of ts) { let k = f.indexOf(t); while (k !== -1) { hit.fill(true, k, k + t.length); k = f.indexOf(t, k + t.length); } }
    let out = '', open = false;
    for (let i = 0; i < s.length; i++) { if (hit[i] !== open) { out += hit[i] ? '<mark>' : '</mark>'; open = hit[i]; } out += esc(s[i]); }
    return open ? out + '</mark>' : out;
  };
  window.TCPSearch = { find, mark, esc, icon: ICON };

  // ---------- header search bar ----------
  const nav = document.querySelector('.nav'), row = nav && nav.querySelector('.nav-row');
  const btn = row && row.querySelector('.nav-icon[aria-label="Tìm kiếm"]');
  if (!btn) return;
  btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-controls', 'nav-search');
  row.insertAdjacentHTML('beforeend', `
    <div class="nav-search" id="nav-search" inert>
      <form class="ns-form" action="search.html" role="search">${ICON}<input type="search" name="q" id="ns-q" placeholder="Tìm khóa học, bài viết, podcast, sự kiện…" autocomplete="off" aria-label="Tìm kiếm" aria-controls="ns-panel" aria-autocomplete="list"><kbd>Enter ↵</kbd><button type="button" class="ns-close" aria-label="Đóng tìm kiếm">${CLOSE}</button></form>
    </div>
    <div class="ns-panel" id="ns-panel" aria-live="polite"></div>`);
  const box = row.querySelector('#nav-search'), input = row.querySelector('#ns-q'), panel = row.querySelector('#ns-panel');
  let active = -1;
  const items = () => [...panel.querySelectorAll('.ns-item')];
  const setActive = n => { const list = items(); active = list.length ? (n + list.length) % list.length : -1; list.forEach((a, i) => a.classList.toggle('is-active', i === active)); if (active > -1) list[active].scrollIntoView({ block: 'nearest' }); };
  const chips = () => `<div class="ns-chips">${POPULAR.map(p => `<a class="chip" href="search.html?q=${encodeURIComponent(p)}">${p}</a>`).join('')}</div>`;
  const render = () => {
    const q = input.value.trim();
    active = -1;
    if (!q) { panel.innerHTML = `<p class="ns-label">Gợi ý tìm kiếm</p>${chips()}`; return; }
    const hits = find(q), all = `search.html?q=${encodeURIComponent(q)}`;
    if (!hits.length) { panel.innerHTML = `<p class="ns-empty">Không tìm thấy kết quả cho “<b>${esc(q)}</b>”. Thử một gợi ý:</p>${chips()}`; return; }
    panel.innerHTML = `<p class="ns-label">Kết quả nhanh</p><div class="ns-list" role="listbox">${hits.slice(0, 6).map((r, i) =>
      `<a class="ns-item" href="${r.url}" role="option" id="ns-opt-${i}">${r.img ? `<span class="ns-thumb"><img src="${r.img}" alt="" loading="lazy"></span>` : `<span class="ns-thumb ns-ini" aria-hidden="true">${esc(r.ini || '')}</span>`}<span class="ns-body"><span class="ns-title">${mark(r.title, q)}</span><span class="ns-sub">${mark(r.sub || r.desc, q)}</span></span><span class="ns-kind">${r.kind}</span></a>`).join('')}</div>
      <a class="ns-all" href="${all}">Xem tất cả ${hits.length} kết quả cho “${esc(q)}” <span class="ns-enter">Enter ↵</span></a>`;
  };
  const open = () => {
    if (nav.classList.contains('searching')) return;
    row.querySelectorAll('.dd.open').forEach(d => d.classList.remove('open'));
    nav.classList.add('searching'); box.inert = false; btn.setAttribute('aria-expanded', 'true');
    render(); setTimeout(() => input.focus({ preventScroll: true }), 120);
  };
  const close = () => {
    if (!nav.classList.contains('searching')) return;
    nav.classList.remove('searching'); box.inert = true; btn.setAttribute('aria-expanded', 'false'); input.blur();
  };
  btn.addEventListener('click', e => { e.preventDefault(); nav.classList.contains('searching') ? close() : open(); });
  row.querySelector('.ns-close').addEventListener('click', () => { input.value ? (input.value = '', render(), input.focus()) : close(); });
  input.addEventListener('input', render);
  input.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown') { e.preventDefault(); setActive(active + 1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(active - 1); }
    else if (e.key === 'Escape') { e.preventDefault(); close(); btn.focus(); }
    else if (e.key === 'Enter' && active > -1) { e.preventDefault(); items()[active].click(); }
  });
  row.querySelector('.ns-form').addEventListener('submit', e => { if (!input.value.trim()) { e.preventDefault(); input.focus(); } });
  document.addEventListener('pointerdown', e => { if (nav.classList.contains('searching') && !row.contains(e.target)) close(); });
  document.addEventListener('keydown', e => {   // "/" opens search from anywhere outside a text field
    if (e.key === '/' && !e.target.closest('input, textarea, select, [contenteditable]')) { e.preventDefault(); open(); }
  });
})();
