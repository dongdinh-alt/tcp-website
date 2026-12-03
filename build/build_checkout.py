# Builds the checkout flow from the TCP 2026 Figma ("Flow thanh toán"): checkout.html -> payment.html -> result.html.
# Pages reuse the site <head> (design tokens, components) from event-detail.html but use a focused layout:
# logo-only header, no nav or footer. Behaviour: assets/checkout.js, styles: assets/checkout.css.
# Run from the project folder:  python3 build/build_checkout.py
import re

SHELL = 'event-detail.html'
DEV_TOOLS = '<!-- DEV_TOOLS: testing panel, remove for production -->\n<script src="assets/checkout-dev.js"></script>\n'   # DEV_TOOLS: set to '' for production
ARROW_L = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
ALERT = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>'
DOWNLOAD = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'


def field(label, name, fid, kind='text', ph='', req=True, wide=False, extra=''):
    star = ' <span class="req" aria-hidden="true">*</span>' if req else ''
    attrs = f'id="{fid}" name="{name}" {"required " if req else ""}{extra}'
    if kind == 'select':
        ctrl = f'<select class="text-field select" {attrs}><option value="">{ph}</option></select>'   # options come from assets/vn-admin.json
    elif kind == 'textarea':
        ctrl = f'<textarea class="text-field" {attrs} placeholder="{ph}"></textarea>'
    else:
        auto = {'email': 'email', 'tel': 'tel'}.get(kind, 'name' if name.endswith('name') else 'off')
        ctrl = f'<input class="text-field" type="{kind}" {attrs} placeholder="{ph}" autocomplete="{auto}">'
    return f'<div class="field{" is-wide" if wide else ""}"><label class="field-label" for="{fid}">{label}{star}</label>{ctrl}</div>'


def page(kind, title, main):
    s = open(SHELL, encoding='utf-8').read()
    head = s[:s.index('</head>')]
    head = re.sub(r'<title>.*?</title>', f'<title>{title} - Talent Connect Plus</title>', head, count=1)
    head += '<link rel="stylesheet" href="assets/select.css">\n<link rel="stylesheet" href="assets/checkout.css">\n<meta name="robots" content="noindex">\n'
    sprite = re.search(r'<svg class="sprite".*?</svg>', s, re.S).group(0)
    return (f'{head}</head>\n<body class="ck" data-ck="{kind}">\n{sprite}\n'
            '<header class="ck-top"><a href="homepage-option-2.html" aria-label="Talent Connect Plus - Trang chủ"><svg class="logo" viewBox="0 0 598.04 127.19" aria-hidden="true"><use href="#tcp-logo-h"/></svg></a></header>\n'
            f'<main class="ck-main" id="main">\n{main}\n</main>\n'
            '<script src="assets/search-data.js"></script>\n<script src="assets/cart.js"></script>\n<script src="assets/checkout.js"></script>\n<script src="assets/select.js"></script>\n'
            + DEV_TOOLS + '</body>\n</html>\n')


def build():
    checkout = f'''
  <form class="ck-col" id="ck-form" novalidate>
    <a class="ck-back" href="cart.html">{ARROW_L}Trở về giỏ hàng</a>
    <h1 class="ck-h1">Thanh toán</h1>
    <section class="ck-card" aria-labelledby="ck-buyer-t">
      <h2 id="ck-buyer-t">Thông tin người mua</h2>
      <div class="ck-fields">
        {field('Họ và tên', 'name', 'ck-name', ph='Nhập họ và tên')}
        {field('Email', 'email', 'ck-email', 'email', 'Nhập địa chỉ email')}
        {field('Số điện thoại', 'phone', 'ck-phone', 'tel', 'Nhập số điện thoại', wide=True)}
      </div>
      <label class="ck-check"><input type="checkbox" name="news" checked>Cập nhật cho tôi về tiến độ khóa học và các sách mới phát hành.</label>
    </section>
    <section class="ck-card" id="ck-ship" aria-labelledby="ck-ship-t" hidden>
      <h2 id="ck-ship-t">Thông tin giao hàng</h2>
      <p class="ck-sub">Địa chỉ giao hàng cho sách vật lý</p>
      <h3>Thông tin người nhận</h3>
      <label class="ck-check"><input type="checkbox" id="ck-same">Tương tự thông tin người mua</label>
      <div class="ck-fields">
        {field('Họ và tên người nhận', 'r_name', 'ck-r-name', ph='Nhập họ và tên', extra='data-ship-req')}
        {field('Email', 'r_email', 'ck-r-email', 'email', 'Nhập địa chỉ email', req=False)}
        {field('Số điện thoại', 'r_phone', 'ck-r-phone', 'tel', 'Nhập số điện thoại', wide=True, extra='data-ship-req')}
      </div>
      <h3>Địa chỉ giao hàng</h3>
      <div class="ck-fields">
        {field('Địa chỉ chi tiết', 'address', 'ck-address', ph='Điền số nhà, tên đường', wide=True, extra='data-ship-req')}
        {field('Tỉnh/thành phố', 'city', 'ck-city', 'select', 'Chọn tỉnh/thành phố', extra='data-ship-req')}
        {field('Phường/xã', 'ward', 'ck-ward', 'select', 'Chọn phường/xã', extra='data-ship-req disabled')}
        {field('Ghi chú', 'note', 'ck-note', 'textarea', 'Nhập ghi chú cho đơn hàng của bạn', req=False, wide=True)}
      </div>
    </section>
  </form>
  <aside class="ck-side" aria-label="Đơn hàng">
    <div class="ck-sum" id="ck-sum"></div>
    <div id="ck-voucher"></div>
    <button type="button" class="btn btn-primary ck-pay" id="ck-pay">Thanh toán ngay</button>
    <p class="ck-msg" id="ck-msg" role="alert"></p>
    <p class="ck-terms">Khi click thanh toán, bạn sẽ đồng ý với các <a href="privacy.html">Chính sách</a> và <a href="terms.html">Điều khoản</a> của chúng tôi.</p>
  </aside>'''
    payment = f'''
  <div class="ck-col">
    <section class="ck-card">
      <div class="ck-pay-head"><p class="overline">Thanh toán</p><h1>Quét mã QR bên dưới để xác nhận đặt hàng</h1><p>Sử dụng ứng dụng ngân hàng hoặc ví điện tử hỗ trợ VietQR để quét mã và thanh toán nhanh chóng.</p></div>
      <div class="ck-pay-body">
        <div class="ck-qr-box" id="ck-qr-box">
          <span class="ck-timer" id="ck-timer" aria-live="off">Còn lại 30:00</span>
          <div class="ck-qr" id="ck-qr"></div>
          <button type="button" class="btn btn-secondary btn-md" id="ck-qr-dl">{DOWNLOAD}Tải QR code</button>
          <div class="ck-expired">Mã QR đã hết hạn<button type="button" class="btn btn-primary btn-sm" id="ck-renew">Tạo mã mới</button></div>
        </div>
        <dl class="ck-bank" id="ck-bank"></dl>
      </div>
      <p class="ck-warn" role="note">{ALERT}Lưu ý không tắt trình duyệt cho đến khi nhận được kết quả giao dịch.</p>
    </section>
    <section class="ck-card ck-recap" id="ck-recap"></section>
  </div>
  <aside class="ck-side" aria-label="Đơn hàng"><div class="ck-sum" id="ck-sum"></div></aside>'''
    result = '''
  <div class="ck-col">
    <section class="ck-card ck-result" id="ck-result" aria-live="polite"></section>
    <section class="ck-card ck-thanks" id="ck-thanks" hidden><img src="Books/_web/dinh/scc.jpg" alt="Các em nhỏ được Saigon Children's Charity hỗ trợ" loading="lazy"><div><h2>Cảm ơn bạn!</h2><p>Toàn bộ lợi nhuận từ việc bán cuốn sách “Đỉnh” sẽ được Talent Connect Plus dành để trao học bổng cho Saigon Children's Charity (SCC) trong giai đoạn 2026–2027, góp phần tạo thêm cơ hội học tập cho các em nhỏ có hoàn cảnh khó khăn.</p></div></section>
    <p class="ck-foot-note"><a class="ck-policy" href="terms.html">Chính sách mua hàng</a></p>
  </div>
  <aside class="ck-side" aria-label="Đơn hàng"><div class="ck-sum" id="ck-sum"></div></aside>'''
    for f, kind, title, main in (('checkout.html', 'checkout', 'Thanh toán', checkout), ('payment.html', 'payment', 'Quét mã QR thanh toán', payment), ('result.html', 'result', 'Kết quả thanh toán', result)):
        open(f, 'w', encoding='utf-8').write(page(kind, title, main))
        print(f, 'built')


if __name__ == '__main__':
    build()
