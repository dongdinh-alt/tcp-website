# Builds cart.html (full cart page) on the event-detail shell. The cart itself (store, drawer, line items) is assets/cart.js.
# Layout: line items on the left, a sticky order summary on the right, suggested courses underneath.
# Run from the project folder after build/build_search.py:  python3 build/build_cart.py
import sys
sys.path.insert(0, 'build')
import build_articles as ba

DEV_TOOLS = '<!-- DEV_TOOLS: testing panel, remove for production -->\n<script src="assets/checkout-dev.js"></script>\n'   # DEV_TOOLS: set to '' for production

CSS = r"""
/* ── Cart page ── */
.cp-hero{margin-top:0;padding:128px 0 56px}
.cp-hero h1{font-family:var(--font-display);font-size:48px;font-weight:700;line-height:54px;letter-spacing:-1.2px;color:var(--ink)}
.cp-main{padding-top:72px}
.cp-grid{display:grid;grid-template-columns:minmax(0,1fr) 400px;gap:56px;align-items:start}
.cp-list-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px;padding-bottom:16px;border-bottom:1px solid var(--hairline)}
.cp-list-head h2{font-family:var(--font-display);font-size:24px;font-weight:600;line-height:30px;letter-spacing:-0.4px;color:var(--ink)}
.cp-list-head h2 span{color:var(--ink-muted);font-weight:500}
.cp-list-head a{display:inline-flex;align-items:center;gap:6px;font:600 15px/22px var(--font-display);color:var(--primary)}
.cp-list-head a:hover{color:var(--primary-bright)}
#cart-page .ct-item.is-big{grid-template-columns:160px minmax(0,1fr) auto;gap:24px;padding:24px 0}
#cart-page .ct-item.is-big .ct-title{font-size:18px;line-height:25px}
#cart-page .ct-item.is-big .ct-price{font-size:18px;line-height:25px}
#cart-page .ct-row{margin-top:12px}
.cp-side{position:sticky;top:96px;display:flex;flex-direction:column;gap:16px}
.cp-sum{padding:28px;border:1px solid var(--hairline);border-radius:var(--r-xl);background:#fff;box-shadow:var(--shadow-menu)}
.cp-sum h2{margin-bottom:16px;font-family:var(--font-display);font-size:22px;font-weight:600;line-height:24px;color:var(--ink)}
.cp-sum .btn{width:100%;justify-content:center;margin-top:20px}
/* corporate box: its own card under the summary, in a light indigo tone */
.cp-b2b{display:flex;gap:16px;padding:24px;border:1px solid var(--primary-tint);border-radius:var(--r-xl);background:var(--primary-wash);color:var(--ink-secondary)}
.cp-b2b-ic{flex:none;width:44px;height:44px;border-radius:12px;display:inline-flex;align-items:center;justify-content:center;background:#fff;color:var(--primary)}
.cp-b2b b{display:block;font-family:var(--font-display);font-size:16px;font-weight:600;line-height:22px;color:var(--ink)}
.cp-b2b p{margin-top:4px;font-size:14px;line-height:21px;color:var(--ink-secondary)}
.cp-b2b a{display:inline-flex;align-items:center;gap:6px;margin-top:12px;font:600 15px/21px var(--font-display);color:var(--primary);transition:color var(--dur-fast)}
.cp-b2b a:hover{color:var(--primary-bright)}
.cp-b2b a .arr{transition:transform var(--dur-fast)}
.cp-b2b a:hover .arr{transform:translateX(4px)}
.cp-empty{padding:24px 0}
.cp-more{margin-top:96px}
.cp-more-head{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;margin-bottom:24px}
.cp-more-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.cp-more-grid .course-card{width:auto}
.cp-more-grid .cc-media{height:auto;aspect-ratio:16/10}
.cp-more-grid .cc-media img{width:100%;height:100%;object-fit:cover}
/* responsive: the summary drops under the list on tablet and phone */
@media(max-width:991px){
.cp-grid{grid-template-columns:minmax(0,1fr);gap:40px}
.cp-side{position:static}
.cp-more-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:767px){
.cp-hero{padding:96px 0 40px}
.cp-main{padding-top:48px}
#cart-page .ct-item.is-big{grid-template-columns:88px minmax(0,1fr) auto;gap:14px;padding:16px 0}   /* same row as the cart drawer */
#cart-page .ct-item.is-big .ct-title,#cart-page .ct-item.is-big .ct-price{font-size:16px;line-height:22px}
.cp-sum{padding:20px}
.cp-more{margin-top:64px}
.cp-more-head{flex-direction:column;align-items:flex-start;gap:12px}
.cp-more-grid{grid-template-columns:minmax(0,1fr)}
}
"""


def build():
    main = '''
<section class="sheet indigo cp-hero" id="gio-hang">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb" data-ab><a href="homepage-option-2.html">Trang chủ</a><span aria-hidden="true">/</span><span aria-current="page">Giỏ hàng</span></nav>
    <h1 data-ab>Giỏ hàng</h1>
  </div>
</section>

<section class="sheet white cp-main">
  <div class="wrap">
    <div class="cp-grid">
      <div id="cart-page" aria-live="polite"></div>
      <div class="cp-side">
        <aside class="cp-sum" id="thanh-toan" aria-labelledby="cp-sum-title"></aside>
        <div class="cp-b2b"><span class="cp-b2b-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21h18M5 21V7l7-4 7 4v14M9 9h1M9 13h1M9 17h1M14 9h1M14 13h1M14 17h1"/></svg></span><div><b>Đăng ký cho doanh nghiệp?</b><p>Nhận báo giá cho nhóm và lịch học riêng cho đội ngũ của bạn.</p><a href="homepage-option-2.html#ket-noi">Liên hệ tư vấn <span class="arr" aria-hidden="true">→</span></a></div></div>
      </div>
    </div>
    <section class="cp-more" aria-labelledby="cp-more-title">
      <div class="cp-more-head"><h2 class="s-title" id="cp-more-title">Có thể bạn quan tâm</h2><a class="ev-more" href="training.html">Tất cả khóa học <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>
      <div class="cp-more-grid" id="cp-more"></div>
    </section>
  </div>
</section>
'''
    js = '''  // Cart page: renders the cart from assets/cart.js into #cart-page and the summary; re-renders on every change
  const C = window.TCPCart, $c = id => document.getElementById(id);
  const cartSvg = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="6" cy="19" r="1.6"/><circle cx="17" cy="19" r="1.6"/><path d="M17 17H6V3H4"/><path d="m6 5 6 .43M19.14 12l-.14 1H6"/><path d="M15 6h6M18 3v6"/></svg>';
  const renderCart = () => {
    const items = C.items(), t = C.totals();
    $c('cart-page').innerHTML = items.length
      ? `${C.undoBar()}${C.groups(true)}`
      : `${C.undoBar()}<div class="cp-empty"><div class="ct-empty"><span class="ct-empty-ic">${C.icons.bag}</span><h3>Giỏ hàng đang trống</h3><p>Chọn một chương trình bên dưới, hoặc xem toàn bộ khóa học.</p><a class="btn btn-primary btn-md" href="training.html">Khám phá khóa học</a></div></div>`;
    $c('thanh-toan').innerHTML = `<h2 id="cp-sum-title">Tóm tắt đơn hàng</h2>
      <dl class="ct-sum"><div><dt>Tạm tính (${t.count} ${t.count === 1 ? 'mục' : 'mục'})</dt><dd>${C.money(t.sub)}</dd></div>${t.save ? `<div class="is-save"><dt>Tiết kiệm</dt><dd>−${C.money(t.save)}</dd></div>` : ''}${items.some(i => i.kind === 'Sách') ? '<div class="is-ship"><dt>Phí vận chuyển</dt><dd>Tính khi thanh toán</dd></div>' : ''}<div class="is-total"><dt>Tổng cộng</dt><dd>${C.money(t.total)}</dd></div></dl>
      <button type="button" class="btn btn-primary btn-md" id="cp-checkout" ${items.length ? '' : 'disabled'}>Tiến hành thanh toán ${C.icons.arrow}</button>
      ${C.trust()}`;
    // suggestions: courses not in the cart, first ones of the catalog with a price
    const inCart = new Set(items.map(i => C.key(i.title)));   // same course can be named with or without a dash
    $c('cp-more').innerHTML = (window.TCP_SEARCH || []).filter(r => r.kind === 'Khóa học' && r.price && !inCart.has(C.key(r.title))).slice(0, 3).map(r =>
      `<article class="course-card"><div class="cc-media"><img src="${C.esc(r.img)}" alt="" loading="lazy"></div><div class="cc-body"><p class="overline">${C.esc(r.kw.split(' ').slice(0, 3).join(' '))}</p><h3 class="cc-title">${C.esc(r.title)}</h3><p class="cc-sherpa">${C.esc(r.sub)}</p><p class="cc-price">${C.money(r.price)}</p></div><div class="cc-ctas"><a href="${C.esc(r.url)}" class="btn btn-secondary btn-md">Xem chi tiết</a><button type="button" class="btn btn-primary btn-md btn-round" data-add-cart data-title="${C.esc(r.title)}" data-price="${r.price}" data-img="${C.esc(r.img)}" data-url="${C.esc(r.url)}" aria-label="Thêm vào giỏ hàng: ${C.esc(r.title)}">${cartSvg}</button></div></article>`).join('');
  };
  C.onChange(renderCart); renderCart();
  document.addEventListener('click', e => { if (e.target.closest('#cp-checkout')) location.href = 'checkout.html'; });'''
    s = ba.common(ba.shell(), 'Giỏ hàng - Talent Connect Plus', 'Giỏ hàng của bạn tại Talent Connect Plus.')
    s = ba.rep(s, '</style>', CSS + '</style>')
    s = ba.set_main(s, main)
    s = s.replace('__PAGE_JS__', js)
    s = s.replace('</body>', DEV_TOOLS + '</body>', 1)
    open('cart.html', 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    build()
    print('cart.html built')
