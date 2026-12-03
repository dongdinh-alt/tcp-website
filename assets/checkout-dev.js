// DEV ONLY - remove before production.
// Testing panel in the bottom-left corner of the cart and checkout pages: add sample items, fill the checkout form,
// simulate the bank transfer result. To remove: delete this file and the lines marked DEV_TOOLS in
// build/build_cart.py and build/build_checkout.py, then rebuild.
(() => {
  const C = window.TCPCart; if (!C) return;
  const page = document.body.dataset.ck || (document.getElementById('cart-page') ? 'cart' : '');
  if (!page) return;
  const SAMPLE_ITEMS = [
    { id: 'first-time-manager-level-2', title: 'First Time Manager Level 2', kind: 'Khóa học', price: 3825000, was: 4500000, img: 'https://talentconnectplus.edu.vn/wp-content/uploads/2026/03/74_04615-1536x1024.jpg', url: 'training.html#pillar-people' },
    { id: 'sach-dinh', title: 'Sách Đỉnh: Đối thoại độc quyền với 52 C-Sherpa', kind: 'Sách', price: 423000, was: 0, img: 'Sach-Dinh-CTA.png', url: 'sach-dinh.html' },
  ];
  const SAMPLE_FORM = { 'ck-name': 'Nguyễn Văn A', 'ck-email': 'nguyenvana@example.com', 'ck-phone': '0930920490', 'ck-address': '5 Trương Quốc Dung', 'ck-city': 'Thành phố Hồ Chí Minh', 'ck-ward': 'Phường Phú Nhuận', 'ck-note': 'Gửi cho bảo vệ nếu không gọi được' };
  const actions = {
    cart: [['Thêm sản phẩm mẫu', () => SAMPLE_ITEMS.forEach(it => { if (!C.items().some(i => i.id === it.id)) C.add(it); })]],
    checkout: [['Điền dữ liệu mẫu', () => {
      Object.entries(SAMPLE_FORM).forEach(([id, v]) => { const f = document.getElementById(id); if (!f || f.closest('[hidden]')) return; f.value = v; f.dispatchEvent(new Event(f.tagName === 'SELECT' ? 'change' : 'input', { bubbles: true })); });   // city before ward: the city change fills the ward list
      const same = document.getElementById('ck-same'); if (same && !same.checked && !same.closest('[hidden]')) same.click();
    }]],
    payment: [['Giả lập chuyển khoản thành công', () => { location.href = 'result.html'; }], ['Giả lập thất bại', () => { location.href = 'result.html?status=failed'; }]],
    result: [['Quay lại bước QR', () => { location.href = 'payment.html'; }]],
  }[page];
  if (!actions) return;
  // plain buttons stacked in the bottom-left corner
  const box = document.createElement('div');
  box.style.cssText = 'position:fixed;left:16px;bottom:16px;z-index:250;display:flex;flex-direction:column;align-items:flex-start;gap:6px';
  actions.forEach(([label, fn]) => {
    const b = document.createElement('button');
    b.type = 'button'; b.textContent = label;
    b.style.cssText = 'height:32px;padding:0 12px;border:1px solid #e8e8e8;border-radius:8px;background:#fff;color:#3b3e48;font:500 13px/18px "Plus Jakarta Sans",system-ui,sans-serif;box-shadow:0 2px 6px rgba(13,15,21,.08);cursor:pointer';
    b.addEventListener('click', fn);
    box.appendChild(b);
  });
  document.body.appendChild(box);
})();
