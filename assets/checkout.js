// Checkout flow (from the TCP 2026 Figma "Flow thanh toán"): checkout.html -> payment.html (QR) -> result.html.
// Reads the cart from assets/cart.js (window.TCPCart). The order in progress is kept in localStorage "tcp-order-v1".
// Prototype: there is no payment backend yet. The QR is an illustration, the voucher TCP20 is the one from the design,
// and result.html is reached by the Sepay confirmation (webhook still to build); result.html?status=failed shows the failure state.
(() => {
  const C = window.TCPCart; if (!C) return;
  const KEY = 'tcp-order-v1', page = document.body.dataset.ck;
  const $ = id => document.getElementById(id), esc = C.esc, money = C.money;
  const VOUCHERS = { TCP20: 500000 };   // design sample
  const I2 = {
    copy: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg>',
  };
  const readOrder = () => { try { return JSON.parse(localStorage.getItem(KEY)); } catch (e) { return null; } };
  const saveOrder = o => { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {} };
  const isBook = i => i.kind === 'Sách';
  const groupOf = i => isBook(i) ? 'book' : /sự kiện|workshop|webinar/i.test(i.kind) ? 'event' : 'course';
  const GROUPS = [
    ['course', 'Khóa học', 'Truy cập ngay', 'is-access', '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>'],
    ['book', 'Sách', 'Vận chuyển', 'is-ship', '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5M12 13v8M7.5 5.5l9 5"/></svg>'],
    ['event', 'Sự kiện', 'Vé tham dự', 'is-ship', '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 9a2 2 0 0 0 0 4v5h18v-5a2 2 0 0 0 0-4V5H3z"/><path d="M13 5v2M13 11v2M13 17v1"/></svg>'],
  ];
  const totals = (items, voucher) => {
    const sub = items.reduce((n, i) => n + i.price * i.qty, 0), off = voucher ? Math.min(voucher.off, sub) : 0;
    return { sub, off, total: sub - off, books: items.some(isBook) };
  };

  // shown only when the order has physical books to ship
  const SHIP_NOTE = '<p class="ck-ship-note">*Phí vận chuyển sẽ do người nhận thanh toán, theo giá cước của đơn vị vận chuyển tại thời điểm giao hàng. Thời gian nhận hàng sẽ từ 5-7 ngày kể từ khi thanh toán thành công.</p>';
  const INVOICE_NOTE = '<p class="ck-note">*TCP sẽ xuất hóa đơn theo thông tin đã đăng ký. Trường hợp cần thay đổi thông tin xuất hóa đơn, vui lòng liên hệ hotline <a href="tel:0968043078">096 804 30 78</a>.</p>';

  // ---------- order summary (right column on every step) ----------
  const summary = (items, voucher, label) => {
    const t = totals(items, voucher);
    const rows = GROUPS.map(([k, name, badge, cls, ic]) => {
      const list = items.filter(i => groupOf(i) === k); if (!list.length) return '';
      return `<section class="ck-group"><div class="ct-group-head"><h3>${name}</h3><span class="ct-badge ${cls}">${ic}${badge}</span></div>${list.map(i => `
        <div class="ck-line"><img src="${esc(i.img)}" alt="" loading="lazy"><div><b>${esc(i.title)}</b><span>${isBook(i) ? `x${i.qty} Bìa cứng thường` : i.qty > 1 ? `${i.qty} học viên` : ''}</span></div>
        <div class="ck-line-price">${i.was ? `<s>${money(i.was * i.qty)}</s>` : ''}${i.price ? money(i.price * i.qty) : '<em>Miễn phí</em>'}</div></div>`).join('')}</section>`;
    }).join('');
    return `<h2 class="ck-sum-title">Thông tin đơn hàng</h2>${rows}
      <dl class="ck-totals">${label ? '' : `<div><dt>Tạm tính</dt><dd>${money(t.sub)}</dd></div>${t.off ? `<div class="is-off"><dt>Mã giảm giá</dt><dd>−${money(t.off)}</dd></div>` : ''}`}<div class="is-total"><dt>${label || 'Tổng cộng'}</dt><dd>${money(t.total)}</dd></div></dl>
      ${t.books ? SHIP_NOTE : ''}`;
  };

  // ---------- step 1: checkout ----------
  if (page === 'checkout') {
    const items = C.items();
    if (!items.length) { location.replace('cart.html'); return; }
    const prev = readOrder() || {};
    let voucher = prev.voucher || null;
    const hasBook = items.some(isBook);
    $('ck-ship').hidden = !hasBook;
    $('ck-ship').querySelectorAll('[data-ship-req]').forEach(f => { f.required = hasBook; });
    // refill what the visitor typed before (coming back from the QR step)
    Object.entries({ ...(prev.buyer || {}), ...(prev.ship || {}) }).filter(([k]) => k !== 'city' && k !== 'ward').forEach(([k, v]) => { const f = document.querySelector(`[name="${k}"]`); if (f && v) f.type === 'checkbox' ? f.checked = !!v : f.value = v; });
    const renderSum = () => {
      $('ck-sum').innerHTML = summary(items, voucher);
      $('ck-voucher').innerHTML = voucher
        ? `<div class="ck-voucher-on">${I.ticket}<span><b>${esc(voucher.code)}</b> - Giảm ${money(voucher.off)}</span><button type="button" id="ck-v-x" aria-label="Bỏ mã giảm giá">${I.x}</button></div>`
        : `<form class="ck-voucher-form" id="ck-v-form">${I.ticket}<input id="ck-v-in" placeholder="Nhập mã giảm giá" aria-label="Mã giảm giá" autocomplete="off"><button type="submit" class="btn btn-secondary btn-sm">Áp dụng</button></form><p class="ck-v-msg" id="ck-v-msg" role="status"></p>`;
    };
    const I = {
      ticket: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 9a2 2 0 0 0 0 4v5h18v-5a2 2 0 0 0 0-4V5H3z"/><path d="m9 15 6-6M9.5 9.5h.01M14.5 14.5h.01"/></svg>',
      x: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m15 9-6 6M9 9l6 6"/></svg>',
    };
    renderSum();
    document.addEventListener('submit', e => {
      if (e.target.id !== 'ck-v-form') return;
      e.preventDefault();
      const code = $('ck-v-in').value.trim().toUpperCase();
      if (VOUCHERS[code]) { voucher = { code, off: VOUCHERS[code] }; renderSum(); }
      else { $('ck-v-msg').textContent = code ? 'Mã giảm giá không hợp lệ hoặc đã hết hạn.' : 'Vui lòng nhập mã giảm giá.'; $('ck-v-in').focus(); }
    });
    document.addEventListener('click', e => { if (e.target.closest('#ck-v-x')) { voucher = null; renderSum(); } });
    // Province and ward dropdowns from assets/vn-admin.json (34 provinces/cities and their wards after the July 2025 reform).
    // Options show the name without its "Tỉnh/Thành phố/Phường/Xã" prefix, grouped by type, so typing a name jumps to it.
    const city = $('ck-city'), ward = $('ck-ward');
    const short = n => n.replace(/^(Thành phố|Tỉnh|Phường|Xã|Đặc khu)\s+/, '');
    const groups = (list, order, label) => order.map(t => { const g = list.filter(x => x[1] === t); return g.length ? `<optgroup label="${label[t]}">${g.map(x => `<option value="${esc(x[0])}">${esc(short(x[0]))}</option>`).join('')}</optgroup>` : ''; }).join('');
    let admin = [];
    const fillWards = keep => {
      const p = admin.find(x => x[0] === city.value);
      ward.innerHTML = '<option value="">Chọn phường/xã</option>' + (p ? groups(p[2], ['phường', 'xã', 'đặc khu'], { 'phường': 'Phường', 'xã': 'Xã', 'đặc khu': 'Đặc khu' }) : '');
      ward.disabled = !p; ward.value = keep && p && p[2].some(w => w[0] === keep) ? keep : '';
    };
    if (hasBook) fetch('assets/vn-admin.json').then(r => r.json()).then(d => {
      admin = d;
      city.innerHTML = '<option value="">Chọn tỉnh/thành phố</option>' + groups(d, ['thành phố trung ương', 'tỉnh'], { 'thành phố trung ương': 'Thành phố', 'tỉnh': 'Tỉnh' });
      const pc = prev.ship || {}; if (pc.city) city.value = pc.city;
      fillWards(pc.ward);
      document.dispatchEvent(new Event('ck-admin-ready'));
    });
    city.addEventListener('change', () => { fillWards(); city.classList.remove('is-error'); });
    ward.addEventListener('change', () => ward.classList.remove('is-error'));
    // "same as buyer" copies the buyer's name, email and phone into the recipient fields
    $('ck-same').addEventListener('change', e => {
      ['name', 'email', 'phone'].forEach(k => { const t = $(`ck-r-${k}`); t.value = e.target.checked ? $(`ck-${k}`).value : ''; t.readOnly = e.target.checked; t.classList.remove('is-error'); });
    });
    ['name', 'email', 'phone'].forEach(k => $(`ck-${k}`).addEventListener('input', () => { if ($('ck-same').checked) $(`ck-r-${k}`).value = $(`ck-${k}`).value; }));
    const form = $('ck-form'), msg = $('ck-msg');
    const valid = f => {
      if (!f.required && !f.value.trim()) return true;
      if (f.type === 'email') return /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(f.value.trim());
      if (f.type === 'tel') return /^(0|\+84)\d{9,10}$/.test(f.value.replace(/[\s.-]/g, ''));
      return !!f.value.trim();
    };
    form.addEventListener('input', e => e.target.classList.remove('is-error'));
    $('ck-pay').addEventListener('click', () => {
      let bad = null;
      form.querySelectorAll('input[required], select[required], input[type="email"], input[type="tel"]').forEach(f => {
        if (f.closest('[hidden]')) return;
        const ok = valid(f); f.classList.toggle('is-error', !ok); f.setAttribute('aria-invalid', !ok); if (!ok && !bad) bad = f;
      });
      if (bad) { msg.textContent = 'Vui lòng kiểm tra lại các thông tin được đánh dấu.'; bad.focus(); return; }
      const v = n => (form.elements[n] && form.elements[n].value.trim()) || '';
      const order = {
        code: prev.code && prev.items && JSON.stringify(prev.items) === JSON.stringify(items) ? prev.code : 'TCP' + String(Math.floor(10000 + Math.random() * 90000)),
        created: Date.now(), items, voucher,
        buyer: { name: v('name'), email: v('email'), phone: v('phone'), news: form.elements.news.checked },
        ship: hasBook ? { r_name: v('r_name'), r_email: v('r_email'), r_phone: v('r_phone'), address: v('address'), city: v('city'), ward: v('ward'), note: v('note') } : null,
      };
      order.total = totals(items, voucher).total;
      saveOrder(order); location.href = 'payment.html';
    });
  }

  // ---------- step 2: QR payment ----------
  if (page === 'payment') {
    const o = readOrder();
    if (!o || !o.items || !o.items.length) { location.replace('checkout.html'); return; }
    $('ck-sum').innerHTML = summary(o.items, o.voucher, 'Tổng cộng');
    const BANK = { name: 'Ngân hàng Thương mại Cổ phần Á Châu - ACB', account: '983293982' };   // from the design, to confirm
    const amount = o.total.toLocaleString('vi-VN');
    $('ck-bank').innerHTML = [['Ngân hàng', BANK.name, false], ['Số tài khoản', BANK.account, true], ['Nội dung', o.code, true], ['Số tiền', amount, true]]
      .map(([k, v, copy]) => `<div class="ck-bank-row"><dt>${k}:</dt><dd><span>${esc(v)}</span>${copy ? `<button type="button" class="btn btn-secondary btn-sm ck-copy" data-copy="${esc(String(v).replace(/\./g, k === 'Số tiền' ? '' : '.'))}">${I2.copy}<span>Copy</span></button>` : ''}</dd></div>`).join('');
    // illustration QR: a fixed pattern seeded by the order code (the real code comes from Sepay / VietQR)
    const qr = (() => {
      let seed = [...o.code].reduce((a, c) => a * 31 + c.charCodeAt(0), 7) >>> 0; const rnd = () => (seed = (seed * 1103515245 + 12345) >>> 0) / 4294967296;
      const n = 25, cell = 8, finder = (x, y) => `<rect x="${x * cell}" y="${y * cell}" width="${7 * cell}" height="${7 * cell}" fill="#0d0f15"/><rect x="${(x + 1) * cell}" y="${(y + 1) * cell}" width="${5 * cell}" height="${5 * cell}" fill="#fff"/><rect x="${(x + 2) * cell}" y="${(y + 2) * cell}" width="${3 * cell}" height="${3 * cell}" fill="#0d0f15"/>`;
      let dots = '';
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
        const inF = (x < 8 && y < 8) || (x > n - 9 && y < 8) || (x < 8 && y > n - 9);
        if (!inF && rnd() < 0.48) dots += `<rect x="${x * cell}" y="${y * cell}" width="${cell}" height="${cell}"/>`;
      }
      return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${n * cell} ${n * cell}" role="img" aria-label="Mã QR thanh toán ${o.code}"><rect width="100%" height="100%" fill="#fff"/><g fill="#0d0f15">${dots}</g>${finder(0, 0)}${finder(n - 7, 0)}${finder(0, n - 7)}</svg>`;
    })();
    $('ck-qr').innerHTML = qr;
    $('ck-qr-dl').addEventListener('click', () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([qr], { type: 'image/svg+xml' })); a.download = `QR-${o.code}.svg`; a.click(); });
    document.addEventListener('click', e => {
      const b = e.target.closest('[data-copy]'); if (!b) return;
      navigator.clipboard?.writeText(b.dataset.copy); b.classList.add('is-done'); b.lastElementChild.textContent = 'Đã copy';
      setTimeout(() => { b.classList.remove('is-done'); b.lastElementChild.textContent = 'Copy'; }, 1800);
    });
    // 30-minute window for the transfer
    const end = o.created + 30 * 60 * 1000, tick = () => {
      const s = Math.max(0, Math.round((end - Date.now()) / 1000));
      $('ck-timer').textContent = `Còn lại ${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
      $('ck-qr-box').classList.toggle('is-expired', !s);
      if (!s) clearInterval(timer);
    };
    const timer = setInterval(tick, 1000); tick();
    $('ck-renew').addEventListener('click', () => { o.created = Date.now(); saveOrder(o); location.reload(); });
    // recap of what was entered
    const dl = rows => rows.filter(r => r[1]).map(([k, v]) => `<div><dt>${k}:</dt><dd>${esc(v)}</dd></div>`).join('');
    $('ck-recap').innerHTML = `<h2>Thông tin người mua</h2><dl class="ck-dl">${dl([['Họ và tên', o.buyer.name], ['Email', o.buyer.email], ['Số điện thoại', o.buyer.phone]])}</dl>`
      + (o.ship ? `<hr><h2>Thông tin giao hàng</h2><h3>Thông tin người nhận</h3><dl class="ck-dl">${dl([['Họ và tên', o.ship.r_name], ['Email', o.ship.r_email], ['Số điện thoại', o.ship.r_phone]])}</dl><h3>Địa chỉ giao hàng</h3><dl class="ck-dl">${dl([['Địa chỉ', [o.ship.address, o.ship.ward, o.ship.city].filter(Boolean).join(', ')], ['Ghi chú', o.ship.note]])}</dl>` : '');
  }

  // ---------- step 3: result ----------
  if (page === 'result') {
    const o = readOrder();
    if (!o || !o.items) { location.replace('cart.html'); return; }
    const ok = new URLSearchParams(location.search).get('status') !== 'failed';
    const books = o.items.some(isBook), courses = o.items.some(i => !isBook(i));
    // receipt: who ordered, what, how much was paid, then the invoice / shipping notes
    const t = totals(o.items, o.voucher), b = o.buyer || {}, sh = o.ship;
    const dl = rows => rows.filter(r => r[1]).map(([k, v]) => `<div><dt>${k}:</dt><dd>${esc(v)}</dd></div>`).join('');
    $('ck-sum').innerHTML = `<h2 class="ck-sum-title">Thông tin đặt hàng</h2>
      <dl class="ck-dl ck-receipt-dl">${dl([['Họ và tên', b.name], ['Email', b.email], ['Số điện thoại', b.phone],
        ...(sh ? [['Địa chỉ', [sh.address, sh.ward, sh.city].filter(Boolean).join(', ')], ['Ghi chú', sh.note]] : [])])}</dl>
      <div class="ck-receipt-lines">${o.items.map(i => `
        <div class="ck-line"><img src="${esc(i.img)}" alt="" loading="lazy"><div><b>${esc(i.title)}</b><span>${isBook(i) ? `x${i.qty} Bìa cứng thường` : i.qty > 1 ? `${i.qty} học viên` : ''}</span></div>
        <div class="ck-line-price">${i.was ? `<s>${money(i.was * i.qty)}</s>` : ''}${i.price ? money(i.price * i.qty) : '<em>Miễn phí</em>'}</div></div>`).join('')}</div>
      <dl class="ck-totals">${t.off ? `<div class="is-off"><dt>Mã giảm giá</dt><dd>−${money(t.off)}</dd></div>` : ''}<div class="is-paid"><dt>${ok ? 'Đã thanh toán:' : 'Chưa thanh toán:'}</dt><dd>${money(t.total)}</dd></div></dl>
      ${ok ? `<div class="ck-receipt-notes">${INVOICE_NOTE}${books ? SHIP_NOTE : ''}</div>` : ''}`;   // failed payment: no notes
    const msg = books && courses
      ? 'Chúng tôi sẽ gửi email xác nhận thanh toán và thông tin đăng nhập khóa học, đồng thời cung cấp thông tin vận chuyển sách trong 24 giờ tới.'
      : books ? 'Chúng tôi sẽ nhanh chóng xác nhận và cung cấp thông tin vận chuyển trong 24 giờ tới.'
      : 'Chúng tôi sẽ gửi email xác nhận thanh toán và thông tin đăng nhập tài khoản khóa học. Hãy kiểm tra hộp thư đến của bạn để không bỏ lỡ thông tin này!';
    $('ck-result').innerHTML = ok
      ? `<div class="ck-state ck-lottie" id="ck-lottie" aria-hidden="true"><img src="assets/status-success.svg" width="80" height="80" alt=""></div><p class="overline">Đơn hàng · ${esc(o.code)}</p><h1>Thanh toán thành công</h1><p>${msg}</p><a class="btn btn-secondary btn-md" href="homepage-option-2.html">Trở về</a>`
      : `<div class="ck-state ck-lottie" id="ck-lottie" aria-hidden="true"><img src="assets/status-failed.svg" width="80" height="80" alt=""></div><p class="overline">Đơn hàng · ${esc(o.code)}</p><h1>Thanh toán không thành công</h1><p>Đã xảy ra lỗi khi xử lý thanh toán của bạn. Vui lòng thử lại hoặc liên hệ hotline <a href="tel:0968043078">096 804 30 78</a> để được hỗ trợ.</p><a class="btn btn-secondary btn-md" href="payment.html">Thử lại</a>`;
    $('ck-thanks').hidden = !(ok && books);
    playState(ok ? 'assets/success-check.json' : 'assets/failed-cross.json');
    if (ok) { C.items().slice().forEach(i => C.remove(i.id)); }   // paid: the cart starts empty again
  }
})();

// Result icon: a Lottie animation (assets/success-check.json from "Success Check.lottie"; assets/failed-cross.json, the same motion
// in red with a cross) replaces the static SVG once lottie-web has loaded; the SVG stays if the script or file can't load.
// Reduced motion shows the finished frame.
function playState(path) {
  const box = document.getElementById('ck-lottie'); if (!box) return;
  const run = () => {
    const anim = window.lottie.loadAnimation({ container: box, renderer: 'svg', loop: false, autoplay: false, path });
    anim.addEventListener('DOMLoaded', () => {
      box.querySelector(':scope > img')?.remove();
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) anim.goToAndStop(anim.totalFrames - 1, true); else anim.play();
    });
  };
  if (window.lottie) return run();
  const sc = document.createElement('script');
  sc.src = 'https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie_light.min.js';
  sc.onload = run; document.head.appendChild(sc);
}
