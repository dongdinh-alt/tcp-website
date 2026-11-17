# Coursesnap — Style Reference
> A quiet editorial classroom: ink-black frames, square hairline cards, and pastel study-room panels.

**Theme:** light

**Source:** https://coursesnap.webflow.io — scanned pages: Home (`/home`), Courses (`/courses`), Course Detail (`/product/stakeholder-management-building-project-support`), Checkout (`/checkout`), Our Instructors (`/our-instructors`), Instructor Detail (`/our-instructor/benjamin-thompson`), Blog (`/blog`), Blog Post (`/post/exploring-the-world-of-online-certifications-and-degrees`). Values come from the template's shared stylesheet (`coursesnap.webflow.shared.*.min.css`) and computed styles.

Coursesnap sits on a pure white canvas held between two heavy bands of near-black ink (`#0d0f15`) — a fixed 57px navbar on top and a full-bleed footer at the bottom — so every page reads like a printed course catalogue with a dark cover and back. The single typeface, DM Sans, does all the work: 600-weight headlines pulled tight with −1px to −2px tracking give it a confident, geometric voice, while body copy relaxes into a cool slate grey (`#767b89`) at a generous 1.5625 line height. There is no brand hue in the usual sense; colour arrives as three whisper-soft pastel panels — blue `#f0f2f6`, beige `#f6f3f0`, green `#f0f6f1` — used to group whole sections (popular courses, testimonials, feature tiles, checkout) rather than to decorate. Depth is almost absent: cards are square-cornered boxes drawn with a 1px `#e8e8e8` hairline or a faint white-to-transparent gradient, and the only real shadows live on the dropdown menu and cart drawer. The rhythm break is shape: against all those hard 0px rectangles, every action — buttons, tags, the “Read more” chip, the newsletter field — is a fully rounded 64px pill. Interaction is understated too: links and buttons simply fade to 0.8 opacity on hover and 0.7 on press.

## Tokens — Colors

| Name | Value | Token | Role |
|------|-------|-------|------|
| Ink | `#0d0f15` | `--color-ink` | Headings, body-black text, navbar + footer background, primary button fill (site var `--main--black`) |
| Ink Muted | `#767b89` | `--color-ink-muted` | Paragraphs (`.p1---regular`), list items, instructor bios, compare-price, checkbox labels (`--secondary--grey`) |
| Ink Subtle | `#bdbfc6` | `--color-ink-subtle` | Inactive nav links on dark navbar, footer links, `.p2---regular` captions (`--secondary--grey-02`) |
| Canvas | `#ffffff` | `--color-canvas` | Page background, testimonial cards, CTA button fill on dark (`--main--white`) |
| Surface Blue | `#f0f2f6` | `--color-surface-blue` | Popular-courses panel, checkout page background, tag chips, 404 (`--main--light-blue`) |
| Surface Beige | `#f6f3f0` | `--color-surface-beige` | Info box, testimonials band, focused input fill, active course-category (`--main--light-beige`) |
| Surface Green | `#f0f6f1` | `--color-surface-green` | Feature tiles in the “why us” grid (`--main--light-green`) |
| Surface Muted | `#f4f4f4` | `--color-surface-muted` | Neutral highlight band behind hero media |
| Input Fill | `#fafafa` | `--color-input-fill` | Checkout input / select fill (Webflow commerce default) |
| Hairline | `#e8e8e8` | `--color-hairline` | Card outlines, dividers, outline button, text-field border |
| Hairline Strong | `#dfdfdf` | `--color-hairline-strong` | FAQ box, slider arrows, pagination buttons, course-detail instructor rules |
| Hairline Hover | `#d3d3d3` | `--color-hairline-hover` | Text-field hover + focus border |
| Hairline Inverse | `#ffffff3d` | `--color-hairline-inverse` | Footer dividers and newsletter input border on Ink |
| Deep Teal | `#1d3a3a` | `--color-ink-teal` | FAQ question + answer text only |
| Danger | `#ff3d00` | `--color-danger` | Cart “Remove” link (text + underline) |
| Error Soft | `#ff9797` | `--color-error` | Form error / reset-password messages |

### Decorative / Gradient

| Name | Value | Token | Role |
|------|-------|-------|------|
| Card Fade | `linear-gradient(#ffffff, #ffffff3d)` | `--gradient-card-fade` | Course cards sitting on Surface Blue; 404 box — card dissolves into the panel |

## Tokens — Typography

### DM Sans — geometric, friendly, tightly tracked at display sizes · `--font-sans`
- **Substitute:** DM Sans is open-source (Google Fonts) — use it directly; fallback Inter.
- **Weights:** 400 (body), 500 (labels, field labels, log-in text), 600 (headings, buttons, prices), 700 (blog “Read more” chip, dropdown labels, `<strong>`)
- **Sizes:** 12, 14, 16, 18, 20, 22, 24, 36, 56, 136px
- **Line height:** 1.21 (h1) · 1.22 (h2) · 1.33 (h3) · 1.35 (h4) · 1.375 (buttons) · 1.5625 (body) · 1.43 (small) · 1.79 (small semibold) · 2.08 (micro)
- **Letter spacing:** −2px (h1, 404 numeral) · −1px (h2, h4, card titles) · 0 (body) · +0.3px (FAQ text)
- **OpenType features:** none observed
- **Role:** The only family — headings, UI, body, prices. Loaded as a variable font (`opsz, wght` 100–1000).

### Type Scale

| Role | Size | Weight | Line Height | Letter Spacing | Token |
|------|------|--------|-------------|----------------|-------|
| display (404 numeral) | 136px | 500 | 1.30 | −2px | `--text-display` |
| h1 / hero | 56px (40 tablet · 36 mobile) | 600 | 1.214 | −2px | `--text-h1` |
| h2 / section | 36px (24 mobile) | 600 | 1.222 | −1px | `--text-h2` |
| blog-title | 36px | 600 | 1.389 | −1px | `--text-blog-title` |
| h3 / card title | 24px (20 tablet) | 600 | 1.333 | 0 | `--text-h3` |
| price-lg | 22px | 600 | 1.5625 | 0 | `--text-price-lg` |
| h4 / item title | 20px | 600 | 1.3–1.4 | −1px | `--text-h4` |
| lead (blog intro) | 20px | 400 | 1.333 | 0 | `--text-lead` |
| price | 18px | 600 | 1.5625 | 0 | `--text-price` |
| body | 16px | 400 | 1.5625 | 0 | `--text-body` |
| button | 16px | 600 | 1.375 | 0 | `--text-button` |
| body-sm (`p2`) | 14px | 400 | 1.429 | 0 | `--text-body-sm` |
| label-sm (`p2 semibold`) | 14px | 600 | 1.786 | 0 | `--text-label-sm` |
| micro (`p3 semibold`) | 12px | 600 | 2.083 | 0 | `--text-micro` |

## Tokens — Spacing & Shapes

**Density:** comfortable — generous 36–44px card padding, but tight 12–24px gaps inside grids.

### Spacing Scale

Base unit 4px (with Webflow's 15px container gutter as the one off-grid value).

| Name | Value | Token |
|------|-------|-------|
| 3xs | 4px | `--spacing-4` |
| 2xs | 8px | `--spacing-8` |
| xs | 12px | `--spacing-12` |
| sm | 16px | `--spacing-16` |
| md | 24px | `--spacing-24` |
| lg | 32px | `--spacing-32` |
| card | 36px | `--spacing-36` |
| xl | 40px | `--spacing-40` |
| panel | 44px | `--spacing-44` |
| 2xl | 48px | `--spacing-48` |
| 3xl | 64px | `--spacing-64` |
| section-sm | 50px | `--spacing-50` |
| section | 100px | `--spacing-100` |

### Border Radius

| Name | Value | Token |
|------|-------|-------|
| none | 0px | `--radius-none` |
| xs | 2px | `--radius-xs` |
| sm | 3px | `--radius-sm` |
| md | 8px | `--radius-md` |
| lg | 10px | `--radius-lg` |
| xl | 24px | `--radius-xl` |
| field | 40px | `--radius-field` |
| pill | 64px | `--radius-pill` |
| full | 100% | `--radius-full` |

| Element | Value |
|---------|-------|
| cards, panels, course/blog/instructor items | 0px |
| buttons, tags, chips, hashtags | 64px |
| text fields (contact/checkout) | 0px / 3px (commerce) |
| footer newsletter input | 40px |
| pagination buttons, dropdown links | 8px |
| slider arrows, dropdown (closed) | 10px |
| dropdown mega-menu (open) | 24px |
| checkbox | 2px |
| avatars | 100% |

### Shadows

| Name | Value | Token |
|------|-------|-------|
| dropdown | `0 22px 17px #00000012` | `--shadow-dropdown` |
| drawer | `0 5px 25px #00000040` | `--shadow-drawer` |

No shadows on cards, buttons or inputs — elevation is expressed with hairlines and pastel panels.

### Layout

- **Container:** max-width 1270px, 15px side padding
- **Navbar height:** 57px, fixed; `.navbar-placeholder` 57px spacer
- **Section padding:** 50px default · 100px for page heads/checkout · 24px on mobile
- **Panel padding:** 44px (popular courses, info box, FAQ box) → 16–24px tablet
- **Card padding:** 36px (feature/testimonial cards) · 24px (course, blog, instructor items)
- **Grid gaps:** 24px (3-col grids) · 16px (course lists) · 12px (category list)
- **Sticky sidebars:** `top: 80px` (course filter, course-detail purchase card, author, instructor profile, FAQ heading)
- **Reading column:** blog post max-width 608px

## Components

### Navbar
**Role:** Global navigation, fixed on all pages
- background: `{colors.ink}` (#0d0f15); height 57px; container 1270px
- menu item: color `{colors.ink-subtle}` (#bdbfc6), 16px/400/1.5625, padding 16px 14px; current page → #ffffff
- “All Pages” mega dropdown: white, border 1px #e6eded, radius 24px when open, padding 16px, shadow `{shadow.dropdown}`, 3-column link grid, links 14px/500 radius 8px
- right side: “Login” (CTA secondary — white text, transparent) + “Sign Up” (CTA — white pill) + cart icon 24px
- mobile (≤991px): menu drops to full-height Ink sheet below the bar; hamburger icon 18px

### Primary Button
**Role:** Main action — “Join the Community”, “Enroll Now”, “Place Order”
- background: `{colors.ink}` (#0d0f15); color #ffffff
- border-radius: `{rounded.pill}` (64px); padding 10px 16px; height ≈42px
- font: 16px / 600 / 1.375
- hover: opacity 0.8 · active: opacity 0.7 (transition opacity .2s)

### CTA Button (on dark)
**Role:** “Sign Up” in navbar, “Subscribe” in footer
- background `{colors.canvas}` #ffffff; color `{colors.ink}`; radius 64px; padding 8px 16px; 16px/600/1.375
- `.secondary`: transparent background, white text (navbar “Login”)

### Outline / Transparent Button
**Role:** Secondary actions
- `.button.border`: transparent, color Ink, border 1px `{colors.hairline}` (#e8e8e8), radius 64px, padding 10px 16px
- `.button.transparent`: transparent, Ink text, no border

### Read-more Chip
**Role:** Card footer link on blog cards and empty cart
- border 1px #e8e8e8; radius 64px; padding 4px 10px; 16px/700/1.786; gap 10px with arrow icon; pinned to card bottom (`margin-top:auto`)

### Tag
**Role:** Category / metadata chip
- background `{colors.surface-blue}` (#f0f2f6); radius 64px; padding 2px 8px; 16px/1.25
- career hashtag variant: 14px/600/1.786, padding 2px 8px, pill

### Course Card (home)
**Role:** Popular course tile inside Surface Blue panel
- background `{gradient.card-fade}`; padding 36px; gap 24px; radius 0
- image 180px object-fit cover; title h3 24px/600; description Ink Muted

### Course Item (catalogue / instructor detail)
**Role:** Product card in grids
- border 1px #e8e8e8; padding 24px; radius 0; image 180px with 16px bottom margin
- price row: price 18px/600 Ink + compare-price 14px/600 Ink Muted line-through, gap 8px
- footer: instructor row with 1px #dfdfdf top rule, padding-top 16px, avatar 44px circle

### Course Category Filter
**Role:** Sticky left rail on /courses (16% width)
- item: border 1px #e8e8e8, padding 16px, 600 weight; current: background `{colors.surface-beige}`
- tablet: becomes horizontal scroll row, items min-width 200px

### Course Detail Purchase Card
**Role:** Sticky right column, max-width 400px
- price-lg 22px/600 + compare 18px line-through; “This course includes” checklist (24px left padding, checkmark icon); full-width primary button “Enroll Now”
- checklist pattern also used for “What you'll learn”: items Ink Muted, 8px apart

### Feature Card
**Role:** “Why choose us” bento grid (6-col, spans 2)
- padding 36px; gap 8px; fills Surface Green / Beige / Blue or white with 1px #e8e8e8 border

### Testimonial Card
**Role:** Slider on Surface Beige band
- background #ffffff; padding 36px; gap 24px; name 600 + title `p2` grey; 1px #e8e8e8 divider
- slider arrows: 56×42px, white, 1px #dfdfdf border, radius 10px; hover → Ink fill

### FAQ Accordion
**Role:** Home FAQ
- box: border 1px #dfdfdf, padding 44px, two columns (40% sticky heading / 60% list), gap 64px
- question: `{colors.ink-teal}` #1d3a3a, 600, +0.3px tracking, plus/minus 24px icon
- answer: 14px/1.571, +0.3px, #1d3a3a

### Instructor Card
**Role:** /our-instructors grid (3-col → 2 → 1)
- border 1px #e8e8e8; padding 24px 24px 60px; gap 12px; name 20px/600/1.3; “Instructor of **Subject**” (subject 600); bio Ink Muted; social icons absolutely pinned bottom-left 24px

### Instructor Detail Layout
**Role:** Profile page
- left sticky profile max-width 400px; right column: course item grid + horizontal blog list
- horizontal blog item: border 1px #e8e8e8, padding 24px, image 150×100px, title 16px/600/−1px, pill “Read more” chip at right

### Blog Card
**Role:** /blog 3-col grid (gap 24px, margin-top 40px)
- border 1px #e8e8e8; padding 24px; gap 12px; image 212px cover; title 20px/600/1.3/−1px; date/category `p2`; read-more chip
- pagination: 28×28px buttons, radius 8px, border #dfdfdf, arrow icon; hover → Ink fill; page count 600

### Blog Post
**Role:** Article layout
- sticky author column (max 200px): avatar 60px circle, name + date
- article column max 608px, gap 32px; title 36px/1.389; lead 20px/1.333; body Ink; “Other blogs” 3-col grid below

### Text Field
**Role:** Contact, sign-up, checkout
- border 1px #e8e8e8; min-height 49px; padding 12px 16px; margin-bottom 12px; placeholder Ink Muted
- hover: border #d3d3d3 · focus: background `{colors.surface-beige}` + border #d3d3d3 (no ring)
- checkout variant: fill #fafafa, radius 3px; field label 14px/500 margin-bottom 4px
- checkbox: 18×18, 1px #e8e8e8, radius 2px; checked → Ink fill with white check

### Checkout Block
**Role:** /checkout panels on Surface Blue page (padding 100px 0)
- block header: white, padding 24px, no border, title 20px/600, “* Required” `p2`
- block content: white, padding 0 24px 24px; blocks 24px apart
- right column: “Items in Order” + “Order Summary” + full-width primary “Place Order”

### Cart Drawer
**Role:** Right sidebar cart
- container max-width 593px, padding 44px, shadow `{shadow.drawer}`; title 24px; item image 230px; price 20px/600; Remove link #ff3d00 with 1px underline

### Footer
**Role:** Global footer
- background Ink; padding 36px 0; logo + newsletter row, menu row, bottom row separated by 1px `#ffffff3d`
- newsletter input: transparent, border 1px #ffffff3d, radius 40px, height 58px, width 410px; hover #fff9; focus #fff; embedded white pill “Subscribe” at right 8px
- links: `{colors.ink-subtle}` 14px/1.43; copyright name white 600

## Surfaces

| Level | Name | Value | Purpose |
|-------|------|-------|---------|
| 0 | Canvas | `#ffffff` | Base page |
| 1 | Pastel Panel | `#f0f2f6` / `#f6f3f0` / `#f0f6f1` | Section-level grouping (courses, testimonials, features, checkout) |
| 2 | Card on Panel | `linear-gradient(#fff,#ffffff3d)` or `#ffffff` | Cards that sit inside a pastel panel |
| 3 | Floating | `#ffffff` + `0 22px 17px #00000012` | Dropdown mega-menu |
| 4 | Drawer | `#ffffff` + `0 5px 25px #00000040` over `#000c` scrim | Cart drawer |
| — | Ink Frame | `#0d0f15` | Navbar and footer bands |

## Do's and Don'ts

### Do
- Use `--color-ink` (#0d0f15) for every primary button, the navbar and the footer — it is the brand's only “strong” colour.
- Keep cards at `--radius-none` (0px) with a 1px `--color-hairline` (#e8e8e8) outline; the square card is the system's structural signature.
- Make every clickable action a `--radius-pill` (64px) shape — buttons, tags, read-more chips — so actions stand out from the square content.
- Group whole sections with one pastel panel (`--color-surface-blue`, `-beige` or `-green`) and 44px padding instead of adding borders or shadows.
- Set headlines in DM Sans 600 with negative tracking (−2px at 56px, −1px at 36px and 20px).
- Write paragraphs in `--color-ink-muted` (#767b89) at 16px/1.5625 and keep Ink for headings and prices.
- Show discounts as price 18px/600 Ink next to compare-price 14px/600 Ink Muted with `line-through`.
- Use opacity (0.8 hover / 0.7 active, 200ms) as the default interactive feedback.

### Don't
- Don't introduce a saturated accent colour — the palette is ink plus pastels; `--color-danger` (#ff3d00) is reserved for the cart's Remove link.
- Don't add drop shadows to cards or buttons; `--shadow-dropdown` and `--shadow-drawer` are for floating layers only.
- Don't round cards or panels — a 12px-radius card breaks the square/pill contrast.
- Don't use `--color-ink-subtle` (#bdbfc6) for body text on white; it is meant for text on the Ink navbar/footer and small captions.
- Don't mix two pastel panels inside one section; one panel per section keeps the rhythm.
- Don't add a coloured focus ring on text fields — focus is a beige fill (`--color-surface-beige`) plus a #d3d3d3 border.
- Don't use weights above 600 for headings; 700 is only for small chips, dropdown labels and `<strong>`.
- Don't let content run wider than the 1270px container, or blog body text wider than 608px.

## Imagery

Photography is warm, candid and people-first — students at laptops, instructors in soft natural light — cropped hard into fixed-height rectangles (180px on course cards, 212px on blog cards, 150×100 for horizontal list items) with `object-fit: cover` and no rounded corners. Partner logos in the sponsor strip are forced to `grayscale()` so they never compete with the content. Iconography is thin-line and monochrome (checkmarks, arrows, cart, plus/minus) in Ink, and avatars are the only circular images (44px in cards, 60px for blog authors). The CTA band is the one place where a full-bleed photographic background carries text.

## Layout

All pages share a 1270px container with 15px gutters, a fixed 57px Ink navbar and an Ink footer. Page heads use 100px top padding and a split header (h1 left at 49% width, supporting copy + button right at 41%). Listing pages use 3-column grids (24px gap) that collapse to 2 columns at ≤767px and 1 column at ≤479px. Detail pages (course, instructor, blog post) use a two-column layout with a sticky sidebar at `top: 80px`: purchase card on the right for courses, profile on the left for instructors, author on the left for posts. Sections step 50px apart, pastel panels add 44px internal padding, and on mobile everything compresses to 24px section padding and 16px card padding.

## Agent Prompt Guide

1. *“Build a Coursesnap course card: square 0px card with 1px #e8e8e8 border and 24px padding; 180px cover image; title DM Sans 20px/600/1.3 with −1px tracking in #0d0f15; price row with `$249.00 USD` at 18px/600 and `$449.00 USD` at 14px/600 #767b89 line-through; bottom instructor row with 1px #dfdfdf top border, 44px circular avatar, ‘Instructor’ label 14px #767b89 and name 16px/600.”*
2. *“Create a home ‘Most Popular Courses’ section: full-width #f0f2f6 panel with 44px padding and 44px row gap, centered h2 36px/600/−1px and 16px #767b89 subtitle, then a 3-col grid (24px gap) of cards with `linear-gradient(#fff,#ffffff3d)` background and 36px padding.”*
3. *“Make a checkout form: page background #f0f2f6 with 100px vertical padding; white blocks with 24px padding, header title 20px/600, inputs with #fafafa fill, 1px #e8e8e8 border, 3px radius, 49px height; right summary column ending in a full-width #0d0f15 pill button ‘Place Order’ (64px radius, 10px 16px, 16px/600).”*

## Similar Brands

- **Skillshare** — light canvas, black pill CTAs, photography-led course cards
- **Maven** — editorial black/white course marketplace with restrained colour
- **Domestika** — square course thumbnails with price/discount rows
- **Notion marketing pages** — pastel section panels on white with ink typography
- **Cal.com** — ink buttons, pill shapes, hairline-bordered cards

## Quick Start

### CSS Custom Properties

```css
:root {
  /* Colors */
  --color-ink: #0d0f15;
  --color-ink-muted: #767b89;
  --color-ink-subtle: #bdbfc6;
  --color-ink-teal: #1d3a3a;
  --color-canvas: #ffffff;
  --color-surface-blue: #f0f2f6;
  --color-surface-beige: #f6f3f0;
  --color-surface-green: #f0f6f1;
  --color-surface-muted: #f4f4f4;
  --color-input-fill: #fafafa;
  --color-hairline: #e8e8e8;
  --color-hairline-strong: #dfdfdf;
  --color-hairline-hover: #d3d3d3;
  --color-hairline-inverse: #ffffff3d;
  --color-danger: #ff3d00;
  --color-error: #ff9797;
  --gradient-card-fade: linear-gradient(#ffffff, #ffffff3d);

  /* Typography — Font Families */
  --font-sans: 'DM Sans', 'Inter', sans-serif;

  /* Typography — Scale */
  --text-display: 136px; --leading-display: 1.30147; --tracking-display: -2px;
  --text-h1: 56px;  --leading-h1: 1.21429; --tracking-h1: -2px;
  --text-h2: 36px;  --leading-h2: 1.22222; --tracking-h2: -1px;
  --text-h3: 24px;  --leading-h3: 1.33333;
  --text-h4: 20px;  --leading-h4: 1.35;    --tracking-h4: -1px;
  --text-price-lg: 22px;
  --text-price: 18px;
  --text-body: 16px; --leading-body: 1.5625;
  --text-button: 16px; --leading-button: 1.375;
  --text-body-sm: 14px; --leading-body-sm: 1.42857;
  --text-micro: 12px; --leading-micro: 2.08333;

  /* Spacing */
  --spacing-4: 4px; --spacing-8: 8px; --spacing-12: 12px; --spacing-16: 16px;
  --spacing-24: 24px; --spacing-32: 32px; --spacing-36: 36px; --spacing-40: 40px;
  --spacing-44: 44px; --spacing-48: 48px; --spacing-64: 64px; --spacing-100: 100px;

  /* Border Radius */
  --radius-none: 0; --radius-xs: 2px; --radius-sm: 3px; --radius-md: 8px;
  --radius-lg: 10px; --radius-xl: 24px; --radius-field: 40px; --radius-pill: 64px;
  --radius-full: 100%;

  /* Shadows */
  --shadow-dropdown: 0 22px 17px #00000012;
  --shadow-drawer: 0 5px 25px #00000040;

  /* Layout */
  --container-max: 1270px;
  --navbar-height: 57px;
}
```

### Tailwind v4

```css
@theme {
  --color-ink: #0d0f15;
  --color-ink-muted: #767b89;
  --color-ink-subtle: #bdbfc6;
  --color-canvas: #ffffff;
  --color-surface-blue: #f0f2f6;
  --color-surface-beige: #f6f3f0;
  --color-surface-green: #f0f6f1;
  --color-hairline: #e8e8e8;
  --color-hairline-strong: #dfdfdf;
  --color-danger: #ff3d00;
  --font-sans: 'DM Sans', 'Inter', sans-serif;
  --radius-pill: 64px;
  --radius-md: 8px;
  --shadow-dropdown: 0 22px 17px #00000012;
}
```
