// Cart, shared by every page.
// - Store: localStorage "tcp-cart-v1", so the cart follows the visitor across pages and visits.
// - [data-add-cart] buttons add an item. The item is read from the button's data-* (data-title, data-price, data-was, data-img,
//   data-url, data-kind) or, when those are missing, from the surrounding card or the course page's buy bar.
// - Adding opens the drawer with the new line highlighted; the header cart icon shows the count and opens the drawer.
//   Phones (< 768px) skip the drawer: the icon and adding both go straight to cart.html.
// - cart.html renders the full page into #cart-page (see build/build_cart.py).
(() => {
  const KEY = 'tcp-cart-v1';
  const money = n => `${Math.round(n).toLocaleString('vi-VN')}₫`;
  const esc = t => String(t ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fold = s => (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/gi, 'd').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  const num = t => { const m = String(t || '').replace(/\s/g, '').match(/(\d{1,3}(?:\.\d{3})+|\d+)₫?/); return m ? +m[1].replace(/\./g, '') : 0; };
  const I = {
    close: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>',
    minus: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14"/></svg>',
    plus: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
    trash: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6h18M8 6V4h8v2M19 6l-1 14H6L5 6M10 11v6M14 11v6"/></svg>',
    lock: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
    doc: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/></svg>',
    phone: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    bag: '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="6" cy="19" r="1.6"/><circle cx="17" cy="19" r="1.6"/><path d="M17 17H6V3H4"/><path d="m6 5 14 1-1 7H6"/></svg>',
    arrow: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
  };

  // ---------- store ----------
  const read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } };
  let items = read();
  const subs = new Set();
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(items)); } catch (e) {} subs.forEach(f => f()); };
  addEventListener('storage', e => { if (e.key === KEY) { items = read(); subs.forEach(f => f()); } });   // another tab changed the cart
  const totals = () => {
    const count = items.reduce((n, i) => n + i.qty, 0);
    const sub = items.reduce((n, i) => n + (i.was || i.price) * i.qty, 0);
    const total = items.reduce((n, i) => n + i.price * i.qty, 0);
    return { count, sub, save: sub - total, total };
  };
  const catalog = () => (window.TCP_SEARCH || []).filter(r => r.group === 'product');
  const lookup = title => { const f = fold(title); return catalog().find(r => fold(r.title) === f) || catalog().find(r => f && (fold(r.title).includes(f) || f.includes(fold(r.title)))); };

  // Read an item from a button: its own data-* first, then the card around it, then the course page buy bar, then the catalog
  const fromButton = b => {
    const d = b.dataset, card = b.closest('.course-card, .cd-buybar, [data-cart-item]');
    const scope = card || document.querySelector('.cd-buybar') || document;
    const title = d.title || d.course || card?.querySelector('.cc-title, h3, h2')?.textContent || document.querySelector('h1')?.textContent || 'Khóa học';
    const priceEl = scope.querySelector('.cc-price, .cd-price b, [data-price]');
    const cat = lookup(title) || {};
    const price = num(d.price) || num(priceEl?.firstChild?.textContent || priceEl?.textContent) || cat.price || 0;
    const was = num(d.was) || num(scope.querySelector('.cc-price s, .cd-price s')?.textContent) || 0;
    return {
      id: fold(d.id || title).replace(/ /g, '-'), title: title.trim().replace(/\s+/g, ' '), kind: d.kind || cat.kind || 'Khóa học',
      price, was: was > price ? was : 0, img: d.img || card?.querySelector('img')?.getAttribute('src') || cat.img || '',
      url: d.url || (!card || card.matches('.cd-buybar') ? document.querySelector('.cd-buybar') && location.pathname.split('/').pop() : '') || card?.querySelector('a[href]:not([href="#"])')?.getAttribute('href') || cat.url || 'training.html',   // on a course page, the course page itself
    };
  };
  const add = it => { const ex = items.find(i => i.id === it.id); if (ex) ex.qty += 1; else items.unshift({ ...it, qty: 1 }); save(); return it.id; };
  const setQty = (id, q) => { const it = items.find(i => i.id === id); if (!it) return; it.qty = Math.max(1, Math.min(99, q)); save(); };
  let lastRemoved = null;
  const remove = id => { const k = items.findIndex(i => i.id === id); if (k < 0) return; lastRemoved = { item: items[k], at: k }; items.splice(k, 1); save(); };
  const undo = () => { if (!lastRemoved) return; items.splice(Math.min(lastRemoved.at, items.length), 0, lastRemoved.item); lastRemoved = null; save(); };
  window.TCPCart = { items: () => items, totals, add, setQty, remove, undo, money, esc, key: fold, icons: I, fromButton, onChange: f => subs.add(f) };

  // ---------- shared line-item markup (drawer and cart page) ----------
  const qtyLabel = it => it.kind === 'Sách' ? 'Số lượng' : 'Số học viên';
  const line = (it, big) => `
    <li class="ct-item${big ? ' is-big' : ''}" data-id="${esc(it.id)}">
      <a class="ct-thumb" href="${esc(it.url)}"><img src="${esc(it.img)}" alt="" loading="lazy"></a>
      <div class="ct-info">
        <span class="ct-kind">${esc(it.kind)}</span>
        <a class="ct-title" href="${esc(it.url)}">${esc(it.title)}</a>
        <div class="ct-row">
          <div class="ct-qty" role="group" aria-label="${qtyLabel(it)}"><button type="button" data-qty="-1" aria-label="Giảm ${qtyLabel(it).toLowerCase()}" ${it.qty <= 1 ? 'disabled' : ''}>${I.minus}</button><output aria-live="polite">${it.qty}</output><button type="button" data-qty="1" aria-label="Tăng ${qtyLabel(it).toLowerCase()}">${I.plus}</button></div>
        </div>
      </div>
      <div class="ct-side">
        <span class="ct-price">${money(it.price * it.qty)}</span>${it.was ? `<s>${money(it.was * it.qty)}</s>` : ''}
        <button type="button" class="ct-remove" data-remove aria-label="Xóa ${esc(it.title)} khỏi giỏ hàng">${I.trash}<span>Xóa</span></button>
      </div>
    </li>`;
  const undoBar = () => lastRemoved ? `<div class="ct-undo" role="status">Đã xóa “${esc(lastRemoved.item.title)}”<button type="button" data-undo>Hoàn tác</button></div>` : '';
  const trust = () => `<ul class="ct-trust"><li>${I.lock}Thanh toán bảo mật</li><li>${I.doc}Đã gồm VAT · Xuất hóa đơn theo yêu cầu</li><li>${I.phone}Hỗ trợ <a href="tel:0968043078">0968 043 078</a></li></ul>`;
  // Lines grouped by product type: courses are accessed online right away, books are shipped
  const GROUPS = [
    ['course', 'Khóa học', 'Truy cập ngay', 'is-access', '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>'],
    ['book', 'Sách', 'Vận chuyển', 'is-ship', '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5M12 13v8M7.5 5.5l9 5"/></svg>'],
  ];
  const groupOf = it => it.kind === 'Sách' ? 'book' : 'course';
  const groups = big => GROUPS.map(([k, name, label, cls, ic]) => {
    const list = items.filter(i => groupOf(i) === k); if (!list.length) return '';
    const n = list.reduce((a, i) => a + i.qty, 0);
    return `<section class="ct-group"><div class="ct-group-head"><h3>${name} <span>(${n})</span></h3><span class="ct-badge ${cls}">${ic}${label}</span></div><ul class="ct-list">${list.map(it => line(it, big)).join('')}</ul></section>`;
  }).join('');
  window.TCPCart.line = line; window.TCPCart.groups = groups; window.TCPCart.undoBar = undoBar; window.TCPCart.trust = trust;
  // quantity, remove and undo work the same in the drawer and on the cart page
  document.addEventListener('click', e => {
    const row = e.target.closest('.ct-item'), q = e.target.closest('[data-qty]');
    if (q && row) { const it = items.find(i => i.id === row.dataset.id); setQty(row.dataset.id, it.qty + +q.dataset.qty); return; }
    if (e.target.closest('[data-remove]') && row) { remove(row.dataset.id); clearTimeout(undoT); undoT = setTimeout(() => { lastRemoved = null; subs.forEach(f => f()); }, 6000); return; }
    if (e.target.closest('[data-undo]')) undo();
  });
  let undoT;

  // ---------- header icon ----------
  const icon = document.getElementById('cart'), badge = document.getElementById('cart-count');
  const syncIcon = () => {
    if (!icon) return;
    const { count } = totals();
    icon.hidden = false; icon.setAttribute('href', 'cart.html'); icon.setAttribute('aria-label', `Giỏ hàng, ${count} mục`);
    if (badge) { badge.hidden = !count; badge.textContent = count > 99 ? '99+' : count; }
  };
  subs.add(syncIcon); syncIcon();

  // ---------- drawer ----------
  document.body.insertAdjacentHTML('beforeend', `
    <div class="ct-drawer" id="ct-drawer" role="dialog" aria-modal="true" aria-labelledby="ct-d-title" hidden>
      <div class="ct-scrim" data-close></div>
      <aside class="ct-panel">
        <header class="ct-head"><h2 id="ct-d-title">Giỏ hàng <span id="ct-d-count"></span></h2><button type="button" class="ct-x" data-close aria-label="Đóng giỏ hàng">${I.close}</button></header>
        <div class="ct-body" id="ct-d-body"></div>
        <footer class="ct-foot" id="ct-d-foot"></footer>
      </aside>
    </div>`);
  const drawer = document.getElementById('ct-drawer'), body = document.getElementById('ct-d-body'), foot = document.getElementById('ct-d-foot');
  let fresh = null, opener = null, closeT;
  const renderDrawer = () => {
    const t = totals();
    document.getElementById('ct-d-count').textContent = t.count ? `(${t.count})` : '';
    if (!items.length) {
      body.innerHTML = `${undoBar()}<div class="ct-empty"><span class="ct-empty-ic">${I.bag}</span><h3>Giỏ hàng đang trống</h3><p>Khám phá các chương trình đào tạo dành cho quản lý và lãnh đạo.</p><a class="btn btn-primary btn-md" href="training.html">Khám phá khóa học</a></div>`;
      foot.innerHTML = ''; foot.hidden = true; return;
    }
    foot.hidden = false;
    body.innerHTML = `${undoBar()}${groups(false)}`;
    if (fresh) { const r = body.querySelector(`.ct-item[data-id="${CSS.escape(fresh)}"]`); if (r) { r.classList.add('is-new'); r.insertAdjacentHTML('afterbegin', '<span class="ct-added">Vừa thêm vào giỏ</span>'); } }
    foot.innerHTML = `
      <dl class="ct-sum"><div><dt>Tạm tính</dt><dd>${money(t.sub)}</dd></div>${t.save ? `<div class="is-save"><dt>Tiết kiệm</dt><dd>−${money(t.save)}</dd></div>` : ''}<div class="is-total"><dt>Tổng cộng</dt><dd>${money(t.total)}</dd></div></dl>
      <div class="ct-ctas"><a class="btn btn-primary btn-md" href="checkout.html">Thanh toán</a><a class="btn btn-secondary btn-md" href="cart.html">Xem giỏ hàng</a></div>`;   // VAT note and trust row only on the cart page, at checkout
  };
  subs.add(() => { if (!drawer.hidden) renderDrawer(); });
  const focusables = () => [...drawer.querySelectorAll('a[href], button:not([disabled]), input')].filter(el => el.offsetParent);
  const openDrawer = id => {
    fresh = id || null; renderDrawer();
    opener = document.activeElement; clearTimeout(closeT);
    drawer.hidden = false; document.documentElement.classList.add('ct-lock');
    requestAnimationFrame(() => requestAnimationFrame(() => drawer.classList.add('is-open')));
    setTimeout(() => drawer.querySelector('.ct-x').focus({ preventScroll: true }), 60);
  };
  const closeDrawer = () => {
    if (drawer.hidden) return;
    drawer.classList.remove('is-open'); document.documentElement.classList.remove('ct-lock'); fresh = null;
    closeT = setTimeout(() => { drawer.hidden = true; }, 420);
    if (opener && opener.focus) opener.focus({ preventScroll: true });
  };
  drawer.addEventListener('click', e => { if (e.target.closest('[data-close]')) closeDrawer(); });
  drawer.addEventListener('keydown', e => {
    if (e.key === 'Escape') { e.preventDefault(); closeDrawer(); }
    if (e.key === 'Tab') { const f = focusables(); if (!f.length) return; const a = f[0], z = f[f.length - 1];
      if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } }
  });
  const phone = matchMedia('(max-width: 767px)');   // phones use the full cart page, not the drawer
  if (icon) icon.addEventListener('click', e => { if (location.pathname.endsWith('cart.html') || phone.matches) return; e.preventDefault(); openDrawer(); });
  window.TCPCart.open = openDrawer; window.TCPCart.close = closeDrawer;

  // Add to cart. Capture phase, so the older per-page counter scripts never run on these clicks.
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-add-cart]'); if (!b) return;
    e.preventDefault(); e.stopImmediatePropagation();
    const id = add(fromButton(b));
    if (icon) { icon.classList.remove('bump'); void icon.offsetWidth; icon.classList.add('bump'); }
    if (document.getElementById('cart-page')) return;   // the cart page re-renders itself
    if (phone.matches) { location.href = 'cart.html'; return; }
    openDrawer(id);
  }, true);
})();
