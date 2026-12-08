# Homepage image specs

Page: `homepage-option-2.html` (the live homepage). Measured in the browser on 2026-12-08.

**How to read the tables**
- **Shown at** is the box the image fills on screen, in CSS px, at each device width: desktop 1440, tablet 768, phone 375. Hero sizes for 1920 are worked out from the CSS.
- **Export** is the file size to supply. It is about 2× the largest box, so it stays sharp on retina screens. One file serves every device, so the export must work for every crop listed.
- **Crop:** "cover" means the image fills the box and the overflow is cut off evenly from the centre, unless a focus point is given. Keep the subject inside the **safe area**.
- **Ratios:** every photo is **16:9, 4:3 or 1:1**. Logos and transparent artwork keep their own shape.
- **Formats:** photos as JPG or WebP at quality ~80, under 300 KB each (hero under 400 KB). Use PNG only when the image needs a transparent background.

## Summary

| # | Slot (section) | Count | Ratio of the box | Desktop 1440 | Tablet 768 | Phone 375 | Export |
|---|---|---|---|---|---|---|---|
| 1 | Hero slide 1: video + poster | 1 | changes with width | 1440×720 | 768×600 | 375×600 | Video 1920×1080; poster 1920×1080 |
| 2 | Hero slides 2–4: photos | 3 | changes with width | 1440×720 | 768×600 | 375×600 | **2560×1440** (16:9) |
| 3 | Partner logos (Giải pháp, marquee) | 34 | logo's own | 22–54 px tall | same | same | transparent PNG/SVG, height ≥ 3× the shown height |
| 4 | Solution cards: Training, Consulting, EduPartner | 3 | 16:9, square on phones | 339×191 | 306×172, 678×381 | 104×104 | **1600×900** |
| 5 | Programme card (Chương trình) | 1 slot, 21 courses | 16:9 | 750×422 | 668×376 | 291×164 | **1600×900** |
| 6 | C-Sherpa cards | 6 | 4:3 | 381×286 | 348×261 | 279×209 | **1600×1200** |
| 7 | Sách Đỉnh book | 1 | 16:9 (transparent) | 684×383 | 624×350 | 295×165 | **1440×810** PNG |
| 8 | Testimonial photos (Khách hàng chia sẻ) | 15 | square, 16:9 on phones | 282–426 square | 282–426 square | 297×167 – 316×178 | **900×900** |
| 9 | Content Hub cards: Podcast, Event, C-Sherpa Notes | 3 | 16:9, square on phones | 339×191 | 306×172, 678×381 | 104×104 | **1600×900** |
| 10 | Contact photo (Kết nối) | 1 | 4:3 | 500×375 | 720×540 | 343×257 | **1600×1200** |
| 11 | Contact avatars (Kết nối, proof card) | 4 | 1:1 circle | 40×40 | 40×40 | 40×40 | **120×120** |

## Details

### 1–2. Hero banner (4 slides)
The hero box changes shape with the screen, so the same image is cropped very differently:

| Width | Box | Box ratio | What part of a 16:9 image shows |
|---|---|---|---|
| 1920 | 1920×800 | 2.4:1 | full width, about 26% cut from top and bottom together |
| 1440 | 1440×720 | 2:1 | full width, about 11% cut from top and bottom together |
| 1024 | 1024×600 | 1.7:1 | almost all of it |
| 768 | 768×600 | 1.28:1 | the middle 72% of the width |
| 375 | 375×600 | 0.63:1 (portrait) | the middle 35% of the width |

- **Copy and overlay:**
  - At 768 and wider, the text and a dark blue gradient cover the **left half**.
  - On phones, the text and gradient cover the **lower ~55%**.
- **Safe area:** keep the main subject between **50% and 65% of the width**, in the **upper half** of the height. That keeps it clear of the text on desktop, and inside the 35% that phones show.
- **Slide 1, video:**
  - `Video/hero-own-your-dinh-1080.mp4` (1920×1080) plays at 768 and up.
  - `Video/hero-own-your-dinh-720.mp4` plays on phones.
  - The poster `Video/hero-own-your-dinh-poster.jpg` (1920×1080) shows while the video loads.
  - Keep each video short and looping, with no sound: currently 5.4 MB and 2.7 MB.
- **Slides 2–4:** these are currently remote files on talentconnectplus.edu.vn. The same three photos are reused in the solution cards (#4), so replacing one replaces both, unless you supply separate files.

### 3. Partner logos
- There are 34 logos in two marquee rows. Each logo's height is set one by one in the HTML (`style="--h:…px"`, 22–54 px), so logos look the same visual weight. The height is the same on every device.
- **Supply:** a transparent PNG or SVG, trimmed tight to the artwork with no padding. Make it at least 3× the shown height (e.g. 160 px tall for a 54 px logo); the current files are ~640 px wide.
- New logos go in `Partners/_web/`. Tell me the file and I'll set its height.

### 4 and 9. Solution cards and Content Hub cards
- **Box:**
  - Desktop: three 16:9 cards in a row.
  - Tablet: two cards, then the third card full width (678×381).
  - Phone: a 104×104 **square** thumbnail beside the text.
- **Safe area:** keep the subject in the **centre square** so the phone crop still works.
- **Content Hub:** its three images are still Unsplash placeholders (1000×667) and need real photos.

### 5. Programme card
- One big 16:9 card. Its photo changes with the course picked in the accordion. There are 21 courses (15 distinct photos), listed in the `pg-data` JSON block in the page.
- **Safe area:** a centred subject; the crop is the same on all devices.
- **Files:**
  - Local photos are in `Courses/_web/` and `Courses/_web/gallery/`.
  - The rest are remote files on talentconnectplus.edu.vn.

### 6. C-Sherpa cards
- **Box:** 4:3. The crop focus is **30% from the top**, and the name plate covers the **bottom-left ~35%**.
- **Same photo on other pages:**
  - The list page (`c-sherpas.html`) uses the same 4:3 box.
  - The profile page (`c-sherpa.html`) shows it as a **square** on every device.
- **Supply:** 1600×1200 with the head in the upper third and centred, so the square crop keeps head and shoulders.
- **Files:** `C-Sherpa/_web/<name-slug>.jpg` (e.g. `tran-hung-thien.jpg`). Only 6 of the 55 people have photos so far; the others show their initials.

### 7. Sách Đỉnh book
- A transparent PNG of the book cover plus the open pages: `Sach-Dinh-CTA.png`, 1440×807.
- **Desktop:** drawn at 120% of its column and allowed to spill past the panel edge.
- **Tablet and phone:** sits above the text at full width.
- **Supply:** 1440×810 (16:9) with transparent edges. Keep the file under ~400 KB; it is 570 KB now.

### 8. Testimonial photos
- **Desktop and tablet:** a square column on the left of each card. The centre card is the largest (426), the side cards 282–400.
- **Phone:** the photo becomes a 16:9 band on top of the card.
- **Safe area:** the face in the **middle 56% of the height**, so the 16:9 crop keeps it.
- **Files:**
  - Local photos are in `Testimonials/_web/`.
  - The remote ones on tcp.edu.vn are circle cut-outs that the page zooms 1.42× to fill the square. Replace them with normal square photos when you can.

### 10. Contact photo
- `Images/_web/contact-team.webp`, under the proof card in the contact section, now shown at **4:3**. On tablet the layout stacks and the photo runs 720 px wide, so the current 766×539 file is too small for retina there.
- **Supply:** **1600×1200** (4:3), with the subject centred.

### 11. Contact avatars
- The four 40 px circles in the "1.200+ học viên" proof card. They are currently remote 96×96 files. **Supply:** a square crop of each face, 120×120.

## Not covered
The "Khóa học nổi bật" section (`#khoa-hoc`) is in the HTML but hidden, so it is not listed. Icons and the logo are SVG and need no export.
