// Designed dropdown for every <select class="text-field select">, replacing the browser's own option list.
// The native <select> stays in the page (hidden) and keeps the value, so forms, validation and page scripts work unchanged:
// picking an option sets select.value and fires "change"; options, disabled state and "is-error" are mirrored live.
// Long lists (more than 12 options) get a search box; matching ignores Vietnamese accents.
(() => {
  const CHEVRON = '<svg class="dsel-chev" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
  const CHECK = '<svg class="dsel-check" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12 5 5L20 7"/></svg>';
  const SEARCH = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>';
  const fold = s => (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/gi, 'd').toLowerCase();
  const esc = t => String(t ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let uid = 0, openOne = null;

  const enhance = sel => {
    if (sel.dataset.dsel) return;
    sel.dataset.dsel = '1';
    const id = `dsel-${++uid}`;
    const wrap = document.createElement('div');
    wrap.className = 'dsel';
    sel.parentNode.insertBefore(wrap, sel);
    wrap.appendChild(sel);
    sel.classList.add('dsel-native'); sel.tabIndex = -1; sel.setAttribute('aria-hidden', 'true');
    const label = sel.id && document.querySelector(`label[for="${CSS.escape(sel.id)}"]`);
    if (label) label.id = label.id || `${id}-label`;
    wrap.insertAdjacentHTML('beforeend', `
      <button type="button" class="dsel-trigger text-field" role="combobox" aria-haspopup="listbox" aria-expanded="false" aria-controls="${id}-list"${label ? ` aria-labelledby="${label.id}"` : ''}><span class="dsel-value"></span>${CHEVRON}</button>
      <div class="dsel-panel" id="${id}-panel" hidden>
        <div class="dsel-search" hidden>${SEARCH}<input type="text" placeholder="Tìm kiếm…" aria-label="Tìm trong danh sách" autocomplete="off" aria-controls="${id}-list"></div>
        <div class="dsel-list" id="${id}-list" role="listbox"${label ? ` aria-labelledby="${label.id}"` : ''}></div>
      </div>`);
    const trig = wrap.querySelector('.dsel-trigger'), val = wrap.querySelector('.dsel-value'), panel = wrap.querySelector('.dsel-panel');
    const list = wrap.querySelector('.dsel-list'), sBox = wrap.querySelector('.dsel-search'), sIn = sBox.querySelector('input');
    document.body.appendChild(panel);   // popover: lives at page level so no section (overflow, stacking) can clip it
    if (label) label.addEventListener('click', e => { e.preventDefault(); if (!trig.disabled) trig.focus(); });
    let active = -1;
    const opts = () => [...list.querySelectorAll('.dsel-opt:not([hidden])')];

    const syncTrigger = () => {
      const o = sel.options[sel.selectedIndex];
      const empty = !o || o.value === '';
      val.textContent = o ? o.textContent : '';
      trig.classList.toggle('is-placeholder', empty);
      trig.disabled = sel.disabled;
      trig.classList.toggle('is-error', sel.classList.contains('is-error'));
      if (sel.hasAttribute('aria-invalid')) trig.setAttribute('aria-invalid', sel.getAttribute('aria-invalid'));
    };
    const build = () => {
      let html = '', n = 0;
      const optHtml = (o, i) => o.value === '' ? '' : (n++, `<div class="dsel-opt${o.disabled ? ' is-disabled' : ''}" role="option" id="${id}-o${i}" data-i="${i}" aria-selected="${o.selected}"${o.disabled ? ' aria-disabled="true"' : ''}><span>${esc(o.textContent)}</span>${CHECK}</div>`);
      let i = 0;
      [...sel.children].forEach(ch => {
        if (ch.tagName === 'OPTGROUP') {
          const inner = [...ch.children].map(o => optHtml(o, i++)).join('');
          if (inner) html += `<div class="dsel-group" role="group" aria-label="${esc(ch.label)}"><p class="dsel-group-label">${esc(ch.label)}</p>${inner}</div>`;
        } else html += optHtml(ch, i++);
      });
      list.innerHTML = html + '<p class="dsel-empty" hidden>Không có kết quả</p>';
      sBox.hidden = n <= 12;
      syncTrigger();
    };
    const setActive = k => {
      const o = opts(); if (!o.length) { active = -1; return; }
      active = (k + o.length) % o.length;
      o.forEach((el, j) => el.classList.toggle('is-active', j === active));
      const el = o[active]; el.scrollIntoView({ block: 'nearest' });
      (sBox.hidden ? trig : sIn).setAttribute('aria-activedescendant', el.id);
    };
    const filter = () => {
      const q = fold(sIn.value.trim());
      list.querySelectorAll('.dsel-opt').forEach(el => { el.hidden = !!q && !fold(el.textContent).includes(q); });
      list.querySelectorAll('.dsel-group').forEach(g => { g.hidden = !g.querySelector('.dsel-opt:not([hidden])'); });
      list.querySelector('.dsel-empty').hidden = !!opts().length;
      setActive(0);
    };
    // open upward when there is not enough room below (re-checked while the page scrolls)
    const place = () => {
      const r = trig.getBoundingClientRect(), need = Math.min(panel.scrollHeight, 360) + 12, up = innerHeight - r.bottom < need && r.top > need;
      wrap.classList.toggle('is-up', up); panel.classList.toggle('is-up', up);
      Object.assign(panel.style, { left: `${r.left}px`, width: `${r.width}px`, top: up ? 'auto' : `${r.bottom + 6}px`, bottom: up ? `${innerHeight - r.top + 6}px` : 'auto' });
    };
    addEventListener('scroll', () => { if (!panel.hidden) place(); }, { passive: true, capture: true });
    addEventListener('resize', () => { if (!panel.hidden) place(); });
    const open = () => {
      if (trig.disabled || !panel.hidden) return;
      if (openOne && openOne !== close) openOne();
      openOne = close;
      panel.hidden = false; trig.setAttribute('aria-expanded', 'true'); wrap.classList.add('is-open');
      place();
      sIn.value = ''; filter();
      const sel_ = list.querySelector('.dsel-opt[aria-selected="true"]');
      setActive(sel_ ? opts().indexOf(sel_) : 0);
      if (!sBox.hidden) sIn.focus({ preventScroll: true });
    };
    const close = (refocus) => {
      if (panel.hidden) return;
      panel.hidden = true; trig.setAttribute('aria-expanded', 'false'); wrap.classList.remove('is-open', 'is-up'); panel.classList.remove('is-up');
      trig.removeAttribute('aria-activedescendant'); if (openOne === close) openOne = null;
      if (refocus) trig.focus({ preventScroll: true });
    };
    const pick = el => {
      if (!el || el.classList.contains('is-disabled')) return;
      sel.selectedIndex = +el.dataset.i;
      list.querySelectorAll('.dsel-opt').forEach(o => o.setAttribute('aria-selected', o === el));
      syncTrigger(); close(true);
      sel.dispatchEvent(new Event('input', { bubbles: true }));
      sel.dispatchEvent(new Event('change', { bubbles: true }));
    };

    trig.addEventListener('click', () => panel.hidden ? open() : close(true));
    list.addEventListener('click', e => pick(e.target.closest('.dsel-opt')));
    list.addEventListener('mousemove', e => { const el = e.target.closest('.dsel-opt'); if (el && !el.classList.contains('is-active')) setActive(opts().indexOf(el)); });
    sIn.addEventListener('input', filter);
    let typed = '', typedT;
    const keys = e => {
      const isOpen = !panel.hidden;
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); if (!isOpen) open(); else setActive(active + (e.key === 'ArrowDown' ? 1 : -1)); }
      else if (e.key === 'Enter' || (e.key === ' ' && e.target === trig)) { e.preventDefault(); if (!isOpen) open(); else pick(opts()[active]); }
      else if (e.key === 'Escape' && isOpen) { e.preventDefault(); close(true); }
      else if (e.key === 'Tab' && isOpen) close();
      else if (e.target === trig && e.key.length === 1 && !e.metaKey && !e.ctrlKey) {   // type-ahead on short lists
        typed += fold(e.key); clearTimeout(typedT); typedT = setTimeout(() => { typed = ''; }, 600);
        if (!isOpen) open();
        const k = opts().findIndex(o => fold(o.textContent).startsWith(typed));
        if (k > -1) setActive(k);
      }
    };
    trig.addEventListener('keydown', keys); sIn.addEventListener('keydown', keys);
    document.addEventListener('pointerdown', e => { if (!wrap.contains(e.target) && !panel.contains(e.target)) close(); });
    // the page may refill the options (checkout wards), disable the field or mark it invalid
    new MutationObserver(() => { build(); if (!panel.hidden) filter(); }).observe(sel, { childList: true, subtree: true, attributes: true, attributeFilter: ['disabled', 'class', 'aria-invalid'] });
    sel.addEventListener('change', syncTrigger);
    sel.addEventListener('focus', () => trig.focus());   // page scripts focusing the field (e.g. first invalid one) land on the trigger
    build();
  };

  const scan = root => (root.querySelectorAll ? root : document).querySelectorAll('select.select').forEach(enhance);
  scan(document);
  // selects added later (cart drawer, injected forms)
  new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(n => { if (n.nodeType === 1) { if (n.matches('select.select')) enhance(n); else scan(n); } }))).observe(document.body, { childList: true, subtree: true });
  // programmatic value changes (e.g. sample-data buttons) fire "change" on the native select, which re-syncs the trigger
})();
