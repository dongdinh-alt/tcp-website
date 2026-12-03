# Builds assets/vn-admin.json: Vietnam's administrative units after the 1 July 2025 reform (34 provinces/cities, ~3,300 wards/communes),
# used by the checkout address dropdowns. Source: provinces.open-api.vn API v2 (two-level structure, no districts).
# Run from the project folder:  python3 build/build_vn_admin.py   (re-run when the official list changes)
# Output: [[province name, province type, [[ward name, ward type], ...]], ...]
import json, urllib.request

URL = 'https://provinces.open-api.vn/api/v2/?depth=2'
PINNED = ['Thành phố Hồ Chí Minh', 'Thành phố Hà Nội']   # most orders ship here; listed first

data = json.load(urllib.request.urlopen(URL, timeout=60))
key = lambda s: s.lower()
out = []
for p in data:
    wards = sorted(([w['name'], w['division_type']] for w in p.get('wards') or []), key=lambda w: key(w[0]))
    out.append([p['name'], p['division_type'], wards])
out.sort(key=lambda p: (PINNED.index(p[0]) if p[0] in PINNED else len(PINNED), key(p[0])))
json.dump(out, open('assets/vn-admin.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'provinces,', sum(len(p[2]) for p in out), 'wards')
