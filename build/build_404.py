# Builds 404.html on the event-detail shell (nav, phone menu, footer, search, cart). Vercel serves it for any unknown URL.
# It can be served at any depth (/a/b/c), so a <base href="/"> keeps every relative asset and link pointing at the site root.
# Run from the project folder:  python3 build/build_404.py
import sys
sys.path.insert(0, 'build')
import build_articles as ba

CSS = r"""
/* ── 404 ── */
.nf{position:relative;overflow:hidden;padding:168px 0 104px;text-align:center;border-radius:0 0 var(--r-section) var(--r-section);background:radial-gradient(640px 420px at 50% 0%,rgba(79,102,252,.10),rgba(79,102,252,0) 70%),#fff}   /* white sheet over the dark page, like every other page top */
.nf-wrap{display:flex;flex-direction:column;align-items:center}
.nf-code{position:relative;font-family:var(--font-display);font-size:160px;font-weight:800;line-height:1;letter-spacing:-6px;background:var(--gradient-twilight);-webkit-background-clip:text;background-clip:text;color:transparent}
.nf-code::after{content:'';position:absolute;top:10px;right:-22px;width:28px;height:28px;border-radius:50%;background:var(--secondary)}   /* the brand sun beside the number */
.nf .overline{margin-top:24px}
.nf h1{margin-top:8px;font-family:var(--font-display);font-size:40px;font-weight:600;line-height:46px;letter-spacing:-1px;color:var(--ink);text-wrap:balance}
.nf-lead{max-width:520px;margin-top:12px;font-size:18px;line-height:27px;color:var(--ink-secondary);text-wrap:pretty}
.nf-ctas{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin-top:32px}
.nf-more{margin-top:48px;padding-top:28px;border-top:1px solid var(--hairline);width:min(100%,560px)}
.nf-more p{font-size:14px;line-height:20px;color:var(--ink-muted)}
.nf-links{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:14px}
@media(max-width:767px){
.nf{padding:128px 0 64px;border-radius:0 0 24px 24px}
.nf-code{font-size:104px;letter-spacing:-4px}
.nf-code::after{top:6px;right:-16px;width:20px;height:20px}
.nf .overline{margin-top:16px}
.nf h1{font-size:30px;line-height:36px;letter-spacing:-.6px}
.nf-lead{font-size:16px;line-height:24px}
.nf-ctas{width:100%;flex-direction:column;gap:8px;margin-top:24px}
.nf-ctas .btn{justify-content:center}
.nf-more{margin-top:36px;padding-top:24px}
}
"""

MAIN = """<section class="nf">
  <div class="wrap nf-wrap">
    <p class="nf-code" aria-hidden="true">404</p>
    <p class="overline">Lỗi 404</p>
    <h1>Không tìm thấy trang này</h1>
    <p class="nf-lead">Trang bạn tìm có thể đã được đổi địa chỉ hoặc không còn tồn tại. Hãy quay về trang chủ hoặc khám phá các chương trình của Talent Connect Plus.</p>
    <div class="nf-ctas">
      <a class="btn btn-primary btn-md" href="homepage-option-2.html">Về trang chủ</a>
      <a class="btn btn-secondary btn-md" href="training.html">Xem chương trình đào tạo</a>
    </div>
    <div class="nf-more">
      <p>Hoặc ghé thăm</p>
      <nav class="nf-links" aria-label="Trang gợi ý">
        <a class="chip" href="consulting.html">Consulting</a>
        <a class="chip" href="edu-partner.html">EduPartner</a>
        <a class="chip" href="events.html">Sự kiện</a>
        <a class="chip" href="sach.html">Sách</a>
        <a class="chip" href="c-sherpa-note.html">C-Sherpa Note</a>
        <a class="chip" href="search.html">Tìm kiếm</a>
      </nav>
    </div>
  </div>
</section>"""

if __name__ == '__main__':
    s = ba.common(ba.shell(), 'Không tìm thấy trang - Talent Connect Plus', 'Trang bạn tìm không tồn tại hoặc đã được đổi địa chỉ.')
    s = ba.rep(s, '</style>', CSS + '</style>')
    s = ba.rep(s, '<meta charset="UTF-8">', '<meta charset="UTF-8">\n<base href="/">\n<meta name="robots" content="noindex">')
    s = ba.set_main(s, MAIN)
    s = s.replace('__PAGE_JS__', '  // 404: static page, nothing to render')
    open('404.html', 'w', encoding='utf-8').write(s)
    print('wrote 404.html')
