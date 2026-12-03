# Production now deploys from GitHub: every push to main builds tcp-homepage-option-2 (see vercel.json / .vercelignore).
# This script is the manual fallback, for a deploy from this machine without pushing.
# Stages the Vercel deploy folder for tcp-homepage-option-2: every live page, index.html (= homepage), and only the
# local images/videos the pages actually reference. Never copies .env* or the Vercel token.
# Run from the project folder:  python3 build/stage_deploy.py <deploy folder>
# Then deploy from that folder:  npx -y vercel@latest deploy --prod --yes --scope team_AeqkIPXYSNg4GrbSpwkRUDYl
import glob, json, os, re, shutil, sys

PAGES = ['homepage-option-2.html', 'about.html', 'consulting.html', 'events.html', 'event-detail.html', 'event-template.html',
         'a-cup-of-leadership.html', 'course-detail.html', 'course-template.html', 'training.html',
         'c-sherpa-note.html', 'article-detail.html', 'search.html', 'terms.html', 'privacy.html', 'sach.html', 'sach-dinh.html', 'edu-partner.html', 'cart.html', 'checkout.html', 'payment.html', 'result.html', '404.html', 'certificate.html']
EXTRA = ['Sach-Dinh-CTA.png', 'assets/cert-lookup.jpg', 'assets/cert-sample.jpg', 'favicon.ico', 'assets/favicon.svg', 'assets/favicon-32.png', 'assets/apple-touch-icon.png', 'symbol.svg', 'assets/site.css', 'assets/search.css', 'assets/search.js', 'assets/search-data.js', 'assets/cart.css', 'assets/cart.js', 'assets/checkout.css', 'assets/checkout.js', 'assets/checkout-dev.js', 'assets/vn-admin.json', 'assets/select.css', 'assets/select.js', 'assets/aurora.js', 'assets/status-success.svg', 'assets/success-check.json', 'assets/failed-cross.json', 'assets/status-failed.svg', 'Books/_web/dinh/scc.jpg']
PROJECT = {'projectId': 'prj_ORGGOuLvfwkT5kjIM8wTUjwPLV9j', 'orgId': 'team_AeqkIPXYSNg4GrbSpwkRUDYl', 'projectName': 'tcp-homepage-option-2'}
VERCEL_JSON = {'cleanUrls': True, 'headers': [{'source': '/Partners/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}]}]}

D = sys.argv[1]
os.makedirs(os.path.join(D, '.vercel'), exist_ok=True)
json.dump(PROJECT, open(os.path.join(D, '.vercel', 'project.json'), 'w'))
open(os.path.join(D, '.vercelignore'), 'w').write('.env*\n.gitignore\n')
open(os.path.join(D, '.gitignore'), 'w').write('.vercel\n')
json.dump(VERCEL_JSON, open(os.path.join(D, 'vercel.json'), 'w'), indent=2)

refs, missing = set(), []
for f in PAGES:
    s = open(f, encoding='utf-8').read()
    shutil.copy(f, D)
    refs |= set(re.findall(r'''(?:src|href|poster|data-src)=["']([^"'#:?]+\.(?:jpg|jpeg|png|svg|mp4|webp|gif))''', s))
    refs |= set(re.findall(r'''["'`]((?:Courses|Testimonials|C-Sherpa|Partners|Images|Logo|Video)/[^"'`$]+?\.(?:jpg|jpeg|png|svg|webp|mp4))''', s))
shutil.copy('homepage-option-2.html', os.path.join(D, 'index.html'))
refs |= set(EXTRA) | {os.path.relpath(p) for p in glob.glob('Courses/_web/gallery/*.jpg')}   # gallery names are built in JS
for r in sorted(refs):
    if not os.path.exists(r): missing.append(r); continue
    os.makedirs(os.path.join(D, os.path.dirname(r)), exist_ok=True)
    shutil.copy(r, os.path.join(D, r))
print(f'staged {len(PAGES)} pages + {len(refs) - len(missing)} assets in {D}')
if missing: print('missing in project:', missing)
assert not glob.glob(os.path.join(D, '.env*')), 'token file in deploy folder'
