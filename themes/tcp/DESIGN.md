# Talent Connect Plus — Style Reference
> Indigo actions on calm white canvas: square hairline cards, pill-shaped controls and a quiet 10px rhythm.

**Theme:** light

**Files:** `preview.html` is the visual reference (sidebar layout, live component states). This document is the written spec. Logo source files live in `/Logo`.

Talent Connect Plus reads as a calm, trustworthy learning and career space. Pages sit on pure white, framed by a white sticky header with a soft shadow and closed by a near-black Ink (`#0d0f15`) footer. Inter carries every word: headings are bold (700) on an 8-step scale with slightly tightened tracking at large sizes, while 600 is reserved for buttons, navigation and labels, and body copy breathes at 16px/1.6. Colour comes from the logo: deep Indigo `#1f1f6d` for page-level actions, Primary Bright `#4f66fc` for card actions, tags and focus, and Primary Deep `#0b0b40` for full-bleed bands. Surfaces are barely tinted (`#f7f7fb` indigo, `#fffaf8` peach), so sections group without shouting. Depth is nearly flat: cards are square 0px boxes with a 1px hairline, and only floating layers (dropdown, drawer, header) cast shadows. The signature contrast is shape: square content against fully rounded 64px pills for every action.

## Logo

| Lockup | Use | Notes |
|--------|-----|-------|
| Horizontal | Default: header (32px tall), documents, slides | Wordmark `#212a75` |
| Horizontal · reversed | Footer and dark bands | Wordmark switches to white |
| Vertical | Square spaces: social avatars, splash screens | |
| Vertical · reversed | Square spaces on dark backgrounds | |
| Symbol only | Favicon, app icon, compact placements | |

The mark is an indigo gradient peak (`#201192` → `#ffffff`) with an orange `#f2552c` focal point. Source files: `Logo/Property 1=Horizontal.svg`, `Property 1=Vertical.svg`, `Property 1=Symbol only.svg`. In the preview each lockup is defined once in an SVG sprite with the wordmark set to `currentColor`, so the reversed versions only change `color`. Clear-space and minimum-size rules are not defined in the brand files yet.

## Tokens — Colors

### Brand

| Name | Value | Token | Role |
|------|-------|-------|------|
| Primary | `#1f1f6d` | `--primary` | Primary button fill, outline button text and hover stroke, eyebrows, card title hover, checked checkbox (14.2:1 on white) |
| Primary Bright | `#4f66fc` | `--primary-bright` | Card buttons, tags, chips, focus strokes, count badge (white text 4.53:1) |
| Primary Bright on Dark | `#8091fd` | `--primary-bright-on-dark` | Footer link hover on Ink (6.7:1) |
| Primary Wash | `#eef3ff` | `--primary-wash` | Hover fill for outline buttons and chips; soft tag fill; active sidebar link |
| Primary Deep | `#0b0b40` | `--primary-deep` | Full-bleed dark bands (newsletter, promos) |
| Primary Tint | `#dfe7fb` | `--primary-tint` | Outline button stroke at rest (outline, card outline, outline icon button, header Login); hover switches to Primary |
| Secondary | `#d1350d` | `--secondary` | Reserved for future use (white text 4.5:1) |
| Secondary Light | `#ff7155` | `--secondary-light` | Reserved; source of the peach tint |

### Ink & text

| Name | Value | Token | Role |
|------|-------|-------|------|
| Ink | `#0d0f15` | `--ink` | Headings, header links, footer band, ghost icons |
| Ink Secondary | `#3b3e48` | `--ink-secondary` | Card meta and fact lines, neutral badge text, sidebar links |
| Ink Muted | `#767b89` | `--ink-muted` | Paragraphs, bios, overlines, captions, placeholders |
| Ink Subtle | `#bdbfc6` | `--ink-subtle` | Footer links and newsletter text on Ink |
| Deep Teal | `#1d3a3a` | `--ink-teal` | FAQ question and answer text |
| Footer Ink | `#ffffffcc` | `--footer-ink` | Body text on the Ink footer and Primary Deep band |

### Surfaces

| Name | Value | Token | Role |
|------|-------|-------|------|
| Canvas | `#ffffff` | `--canvas` | Page background, cards, header |
| Surface Indigo | `#f7f7fb` | `--surface-indigo` | Popular-courses and testimonial panels, checkout page, search fill, active category filter, ghost hover |
| Surface Peach | `#fffaf8` | `--surface-peach` | Feature tiles, warm panels |
| Media Fill | `#eeeff3` | `--media-fill` | Image and avatar placeholders (with a `#b1b5c0` photo icon) |
| Input Fill | `#fafafa` | `--input-fill` | Checkout inputs and selects |
| Surface Muted | `#f4f4f4` | `--surface-muted` | Reserved |
| Surface Subtle | `#f8f8fa` | `--surface-subtle` | Reserved |

### Lines & feedback

| Name | Value | Token | Role |
|------|-------|-------|------|
| Hairline | `#e8e8e8` | `--hairline` | Card outlines, section rules, field borders |
| Hairline Strong | `#dfdfdf` | `--hairline-strong` | FAQ box, pagination, purchase-card rules |
| Hairline Hover | `#d3d3d3` | `--hairline-hover` | Field and search hover border, unchecked checkbox |
| Hairline Cool | `#e6eded` | `--hairline-cool` | Mega dropdown border |
| Border Strong | `#b1b5c0` | `--border-strong` | Search border, disabled fill and text |
| Hairline Inverse | `#ffffff3d` | `--hairline-inverse` | Footer divider and newsletter field on Ink |
| Hairline Inverse Hover | `#ffffff99` | `--hairline-inverse-hover` | Footer newsletter field hover |
| Danger | `#df3500` | `--danger` | Cart "Remove" link, danger badge (4.52:1) |
| Error | `#ee0000` | `--error` | Form error messages (4.53:1) |

### State overlays & gradient

| Name | Value | Token | Role |
|------|-------|-------|------|
| Darken 30 | `linear-gradient(0deg,rgba(0,0,0,.3),rgba(0,0,0,.3))` | `--overlay-darken` | Hover on filled buttons: Primary → `#16164c`, Primary Bright → `#3748b1` |
| Lighten 20 | `linear-gradient(0deg,rgba(255,255,255,.2),rgba(255,255,255,.2))` | `--overlay-lighten` | Reserved for focus/active on filled buttons |
| Card Fade | `linear-gradient(#ffffff,#ffffff3d)` | `--gradient-card-fade` | Cards sitting on a tinted panel |

## Tokens — Typography

### Inter — neutral, highly legible sans for everything · `--font-sans`
- **Source:** Google Fonts variable font (`opsz 14–32`, `wght 100–900`); fallback `system-ui`
- **Weights:** 400 body and captions · 500 small buttons and errors · 600 buttons, nav, labels, prices · 700 all headings, badges and emphasised values
- **Letter spacing:** display −1px, hero −0.5px, section −0.3px, headline −0.2px, overline +0.8px; everything else normal
- **OpenType:** `font-variant: all-small-caps` on overlines

### Type Scale

| Role | Size (mobile) | Weight | Line height | Tracking | Token |
|------|---------------|--------|-------------|----------|-------|
| Display | 56px (38) | 700 | 1.1 | −1px | `--text-display` |
| Hero / H1 | 42px (30) | 700 | 1.2 | −0.5px | `--text-hero` |
| Section / H2 | 32px (26) | 700 | 1.25 | −0.3px | `--text-section` |
| Headline / H3 | 22px (18) | 700 | 1.3 | −0.2px | `--text-headline` |
| Title / H4 | 18px (16) | 700 | 1.4 | normal | `--text-title` |
| Body | 16px | 400 | 1.6 | normal | `--text-body` |
| Button large | 14px | 600 | 1.4 | normal | — |
| Body small / UI | 14px | 400 / 600 | 1.4–1.6 | normal | `--text-sm` |
| Button small | 13px | 500 | 1.4 | normal | `--text-btn-sm` |
| Overline | 14px small-caps | 400 | 1.2 | +0.8px | `--text-overline` |
| Caption | 12px | 400 / 700 | 1.4 | normal | `--text-caption` |

Prices use 22px/600 (large) and 18px/600, with a 14px/600 Ink Muted compare price struck through.

## Tokens — Spacing & Shapes

**Base unit:** 10px utility rhythm (10, 20, 30, 40, 60) with 4px-grid component padding.
**Density:** comfortable — spacious sections, tight cards.

### Spacing Scale

| Value | Typical use |
|-------|-------------|
| 4px | Badge dot gap, tight gaps |
| 5px | Label gap, small chip padding |
| 8px | Chip icon gap, list gaps |
| 10px | Card internal gaps |
| 12px | Container gutter, chip x-padding |
| 16px | Button x-padding, list gaps |
| 20px | Card inset, text-card padding |
| 22px | Large button x-padding |
| 24px | Grid gutter (`--gutter`) |
| 30px | Mobile section padding |
| 40px | Panel x-padding |
| 60px | Section padding |

### Component padding

| Element | Padding | Height | Text |
|---------|---------|--------|------|
| Button large | 12px 20px | 46px | 14px/600 |
| Button mid | 10px 14px | 42px | 14px/600 |
| Button card | 6px 16px | ≈34px | 14px/600 |
| Button small | 3px 12px | 28px | 13px/500 |
| Icon button | — | 42 / 34 / 28px circle | 18px icon (14px small) |
| Tag / chip | 8px 12px + 1px border | 32px | 14px |
| Tag / chip small | 5px 10px + 1px border | 24px | 12px/600 |
| Badge | 4px 8px | 20px | 12px/700 |
| Count badge | 0 5px | 18px circle | 11px |
| Text field | 0 14px | 40px | 14px |
| Search | 10px 45px 10px 16px | 42px | 14px |
| Image card | 0 0 20px, image flush, details 0 20px | — | — |
| Text-only card | 20px | — | — |
| Tinted panel | 60px 40px (mobile 30px 16px) | — | — |

### Border Radius

| Value | Token | Element |
|-------|-------|---------|
| 0px | — | Cards, panels, content |
| 2px | `--r-xs` | Checkbox |
| 3px | `--r-sm` | Checkout input |
| 8px | `--r-md` | Pagination buttons, dropdown and sidebar links |
| 24px | `--r-xl` | Open mega dropdown |
| 40px | `--r-field` | Footer newsletter field |
| 64px | `--r-pill` | Buttons, icon buttons, tags, chips, badges, search |
| 100% | — | Avatars |

### Shadows

| Name | Value | Token |
|------|-------|-------|
| Header | `0 9px 38px rgba(0,0,0,.05), 0 5px 12px rgba(0,0,0,.1)` | `--shadow-header` |
| Dropdown | `0 22px 17px #00000012` | `--shadow-dropdown` |
| Drawer | `0 5px 25px #00000040` | `--shadow-drawer` |

Cards, buttons and inputs never carry a shadow.

### Layout

- **Container:** 1320px max, 12px gutters, 24px grid gutter
- **Header:** white, 70px, sticky, header shadow
- **Section rhythm:** 60px + 1px `#e8e8e8` rule + 60px (mobile 30 + 30)
- **Sticky columns:** `top: 80px` (category filter, purchase card, author, instructor profile, FAQ heading)
- **Reading column:** 608px
- **Breakpoints:** 991px (tablet), 767px (mobile), 479px (small)

## Components

### Buttons

**Primary Button** · `.btn.btn-primary` — main page-level CTA
- `#1f1f6d` fill, white text, 64px pill; sizes per the padding table
- Hover: Darken 30 overlay · Pressed: opacity 0.7 · Disabled: `#b1b5c0` fill, white text

**Outline Button** · `.btn.btn-border` — paired secondary CTA, "View all"
- No fill, `#1f1f6d` text, 1px `#dfe7fb` (Primary Tint) border, 64px pill, same sizes as Primary
- Hover: `#eef3ff` (Primary Wash) fill, border darkens to `#1f1f6d` (Primary) · Disabled: `#b1b5c0` fill, white text

**Card Button Pair** · `.btn-card.btn-bright` + `.btn-card.btn-border` — card-level conversion
- Filled: `#4f66fc` with white text (4.53:1); hover Darken 30 (`#3748b1`, 7.7:1)
- Outline: follows the Outline Button rule; both 6px 16px, 14px/600, split the card width equally

**Icon Button** · `.btn.btn-icon` — cart, save, close, carousel arrows
- Circles at 42 / 34 / 28px with 18px icons (14px small)
- Filled `#1f1f6d` · Outline: no fill, `#dfe7fb` border, `#1f1f6d` icon, wash fill and `#1f1f6d` border on hover · Ghost: transparent, Ink icon, `#f7f7fb` hover
- Always has an `aria-label`

**Text Button** · `.btn.btn-text` — low-emphasis inline action
- No fill, border or padding; 14px/600 `#1f1f6d` at every size
- Hover: `#4f66fc` with a 4px-offset underline · Disabled: `#b1b5c0`

### Cards

**Course Card** · `.p-card` — core catalogue unit
- White, 1px `#e8e8e8`, 0px radius, no shadow, padding 0 0 20px (card-fade gradient on a tinted panel)
- Flush 180px image with a white instructor plate (24px avatar, 12px/700 name) bottom-left
- Order: overline category → 18px/700 title → 12px `#3b3e48` meta row split by pipes → price → card button pair
- Hover: image zooms to 1.1 (0.5s), title turns `#1f1f6d` (0.3s)

**Instructor Card** · `.p-card` + `.p-media.tall` — same structure, 220px photo, subject plate, "Teaching since" fact line in place of price, View Courses + Profile buttons

**Blog Card** · `.p-card` / `.blog-h` — category plate, author overline, read-time meta, "Published on" date line, one full-width outline button. Horizontal item: 1px hairline, 20px padding, 150×100 image, 16px/700 title, outline card button pinned right

### Tags, chips & badges

**Tag** · `.tag` — non-interactive label
- 32px tall, 8px 12px + 1px transparent border, 64px pill
- Bright `#4f66fc` / white (4.53:1) · Primary `#1f1f6d` / white · Soft `#eef3ff` / `#1f1f6d` · Small 24px, 5px 10px, 12px/600

**Chip** · `.chip` — filters and removable selections
- Same 32px box: 1px `#4f66fc` border, `#4f66fc` 14px/600 text on white (4.53:1)
- Hover `#eef3ff` · Selected `#4f66fc` fill, white text, leading 14px check (left padding 10px) · Removable: trailing 14px close button with its own label (right padding 8px) · Small 24px

**Badge** · `.badge` — compact status or count
- 20px tall, 4px 8px, 12px/700 at line-height 1, 64px pill
- Bright `#4f66fc`/white · Primary `#1f1f6d`/white · Neutral `#f7f7fb`/`#3b3e48` with hairline · Danger white with `#df3500` ring and text
- Dot: 6px, 4px gap · Count: 18px Primary Bright circle, 11px numerals, pinned top-right of an icon button
- Outlines use an inset shadow so every badge stays 20px

**Section Header** · `.section-header` — 18px/600 `#1f1f6d` eyebrow above a 32px/700 Ink title, 20px to the grid; the section closes with a 1px rule and 60px either side

### Inputs

`.search` · `.text-field` · `.checkmark`
- **Search:** `#f7f7fb` fill, 1px `#b1b5c0` border, 64px pill, 42px; focus turns white with a `#4f66fc` border
- **Text field:** white, 1px `#e8e8e8`, 40px, 0 14px, 14px text, 14px/600 label 5px above; hover `#d3d3d3`; focus 2px `#4f66fc` (no glow)
- **Checkout variant:** `#fafafa` fill, 3px radius
- **Checkbox:** 18px, 2px radius; unchecked white with 1px `#d3d3d3`; checked `#1f1f6d` with a white tick
- **Error:** 14px/500 `#ee0000`

### Navigation

**Header** · `.site-header` + `.dropdown` — white, 70px, header shadow. Logo (32px) → 462px search → 14px/600 Ink menu triggers with chevrons → 110×42 outline Login pill → ghost cart icon button. Mega dropdown: white, `#e6eded` border, 24px radius, dropdown shadow. Mobile: search wraps to its own row, menu collapses behind a hamburger.

**Category Filter & Pagination** · `.cat-item` + `.pager-btn` — sticky rail, items 12px 16px at 14px/600 with 1px hairline, 10px apart, current item `#f7f7fb`. Pagination: 28×28, 8px radius, `#dfdfdf` border, Ink fill on hover.

### Page modules

- **Purchase Card** · `.purchase` — white, 20px padding, max 400px, sticky; 22px price, `#dfdfdf` rules, checklist, full-width large Primary button
- **Feature Tiles** · `.feature-card` — 20px padding, 18px/700 title, 14px/1.6 copy; fills rotate `#f7f7fb`, `#fffaf8` or white with hairline; 6-column grid, tiles span 2
- **Testimonial Card** · `.testimonial` — white card, 20px padding, on a `#f7f7fb` band; arrows are filled 42px icon buttons, 10px apart
- **FAQ Accordion** · `.faq-box` — 1px `#dfdfdf`, 40px padding, 40/60 columns with 60px gap; questions 16px/600 `#1d3a3a`, answers 14px/1.6
- **Blog Post Layout** · `article` + `.author` — sticky 200px author column, 608px article, 32px title, 18px lead, 16px/1.6 body
- **Checkout Blocks** · `.co-block` — `#f7f7fb` page, 60px vertical padding, white borderless blocks with 20px header and 0 20px 20px content
- **Cart Drawer Item** · `.cart-item` — drawer max 593px, 40px padding, drawer shadow; Remove link `#df3500` with 1px underline

### Bands & footer

`.band-demo` · `.footer-demo`
- **Newsletter band:** `#0b0b40`, 60px 40px, white 32px/700 title, `#ffffffcc` text, 40px field + mid Primary Bright button
- **Footer:** Ink `#0d0f15`, 30px padding, reversed horizontal logo, 42px pill newsletter field (`#ffffff3d` border, small white button), 14px/1.6 `#bdbfc6` links hovering to `#8091fd`, `#ffffffcc` body text

## Surfaces

| Level | Name | Value | Purpose |
|-------|------|-------|---------|
| 0 | Canvas | `#ffffff` | Base page |
| 1 | Tinted panel | `#f7f7fb` / `#fffaf8` | Section grouping, 60px 40px padding |
| 2 | Card on panel | `#ffffff` or card fade | Cards inside a panel |
| 3 | Floating | `#ffffff` + dropdown shadow | Mega dropdown |
| Sticky | Header | `#ffffff` + header shadow | Global navigation |
| Frame | Ink footer / Primary Deep band | `#0d0f15` / `#0b0b40` | Closing and promo bands |

## Do's and Don'ts

### Do
- Use Primary `#1f1f6d` for page-level buttons and Primary Bright `#4f66fc` (white text) for card buttons, tags and chips.
- Keep cards square (0px) with a 1px `#e8e8e8` hairline, images flush and a 20px detail inset.
- Make every action a 64px pill at the defined sizes: 12px 20px, 10px 14px, 6px 16px, 3px 12px.
- Leave outline buttons unfilled with a 1px Primary Tint `#dfe7fb` stroke; on hover add Primary Wash `#eef3ff` and darken the stroke to Primary `#1f1f6d`.
- Set every heading in Inter 700 (56, 42, 32, 22, 18px) with the tracking in the type scale; use 600 for buttons, nav, labels and prices.
- Show focus as a 2px Primary Bright `#4f66fc` border.
- Separate sections with 60px, a hairline rule, then 60px; pad tinted panels 60px 40px (30px 16px on mobile).
- Use the reversed (white) logo on Ink and Primary Deep surfaces.

### Don't
- Use off-scale type sizes (20, 24, 36px); pick from 12/13/14/16/18/22/32/42/56.
- Add drop shadows to cards or buttons; shadows are for the header, dropdown and drawer only.
- Round cards or panels; it breaks the square/pill contrast.
- Put white text on Primary Bright on Dark `#8091fd` (3.0:1) — that tint is for links on dark backgrounds only.
- Use Secondary orange, Surface Muted or Surface Subtle in components until a role is agreed.
- Rely on colour alone for selected chips; keep the check icon.
- Add glow or offset focus rings.
- Exceed the 1320px container or the 608px reading column.

## Imagery

Photography is candid and people-first: learners, instructors and teams at work. Images are cropped into fixed-height rectangles (180px course cards, 220px instructor cards, 212px blog cards, 150×100 list items) with `object-fit: cover`, flush to square card edges. Until real photography is supplied, placeholders use Media Fill `#eeeff3` with a centred 32px `#b1b5c0` photo icon (14px in small thumbnails). Avatars are the only circular images (24px plates, 44px rows, 60px authors). Icons are simple 1.6–2px line glyphs in Ink or Indigo.

## Layout

Content sits in a 1320px container under a 70px white sticky header and above the Ink footer. Page heads use 60px top padding with a split layout (H1 left, copy and a large pill right). Listing pages use 3-column grids with a 24px gutter, collapsing to 2 columns at 767px and 1 at 479px. Detail pages pair the content with a sticky column at `top: 80px` (purchase card right; profile or author left). Sections follow 60px + rule + 60px, tinted panels add 60px 40px, and on mobile everything compresses to 30px rhythm, 16px panel sides and the mobile type sizes.

## Agent Prompt Guide

1. *"Build a Talent Connect Plus course card: white, 1px #e8e8e8 border, 0px radius, padding 0 0 20px. Flush 180px image with a white plate (24px avatar + 12px/700 instructor name) 10px from the bottom-left. Details inset 20px: overline 14px all-small-caps +0.8px #767b89, title Inter 18px/700 #0d0f15, meta 12px #3b3e48 with pipes, price 18px/600 with a 14px struck #767b89 compare price, then two equal pills: #4f66fc with white 'Enroll Now' and an unfilled #dfe7fb-bordered 'View Course' in #1f1f6d (6px 16px, 14px/600)."*
2. *"Create a section on a #f7f7fb panel with 60px 40px padding: eyebrow 18px/600 #1f1f6d, H2 Inter 32px/700/1.25, 20px gap, then a 3-column grid with 24px gutters. Close with a 1px #e8e8e8 rule and 60px of space."*
3. *"Make a form: 40px fields with a 1px #e8e8e8 border and 0 14px padding, 14px/600 labels 5px above, hover #d3d3d3, focus 2px #4f66fc. Submit with a #1f1f6d pill (12px 20px, 14px/600, white)."*

## Quick Start

### CSS Custom Properties

```css
:root {
  /* Brand */
  --primary: #1f1f6d;
  --primary-bright: #4f66fc;
  --primary-bright-on-dark: #8091fd;
  --primary-wash: #eef3ff;
  --primary-deep: #0b0b40;
  --primary-tint: #dfe7fb;      /* outline button stroke */
  --secondary: #d1350d;         /* reserved */
  --secondary-light: #ff7155;   /* reserved */

  /* Ink & text */
  --ink: #0d0f15;
  --ink-secondary: #3b3e48;
  --ink-muted: #767b89;
  --ink-subtle: #bdbfc6;
  --ink-teal: #1d3a3a;
  --footer-ink: #ffffffcc;

  /* Surfaces */
  --canvas: #ffffff;
  --surface-indigo: #f7f7fb;
  --surface-peach: #fffaf8;
  --media-fill: #eeeff3;
  --input-fill: #fafafa;

  /* Lines & feedback */
  --hairline: #e8e8e8;
  --hairline-strong: #dfdfdf;
  --hairline-hover: #d3d3d3;
  --hairline-cool: #e6eded;
  --border-strong: #b1b5c0;
  --hairline-inverse: #ffffff3d;
  --hairline-inverse-hover: #ffffff99;
  --danger: #df3500;
  --error: #ee0000;

  /* Overlays & gradient */
  --overlay-darken: linear-gradient(0deg, rgba(0,0,0,.3), rgba(0,0,0,.3));
  --overlay-lighten: linear-gradient(0deg, rgba(255,255,255,.2), rgba(255,255,255,.2));
  --gradient-card-fade: linear-gradient(#ffffff, #ffffff3d);

  /* Typography */
  --font-sans: 'Inter', system-ui, -apple-system, sans-serif;
  --text-display: 56px;  --lh-display: 1.1;  --ls-display: -1px;
  --text-hero: 42px;     --lh-hero: 1.2;     --ls-hero: -0.5px;
  --text-section: 32px;  --lh-section: 1.25;  --ls-section: -0.3px;
  --text-headline: 22px; --lh-headline: 1.3; --ls-headline: -0.2px;
  --text-title: 18px;    --lh-title: 1.4;
  --text-body: 16px;     --lh-body: 1.6;
  --text-sm: 14px;       --lh-sm: 1.6; --lh-ui: 1.4;
  --text-overline: 14px; --lh-overline: 1.2; --ls-overline: 0.8px;
  --text-btn-sm: 13px;
  --text-caption: 12px;  --lh-caption: 1.4;

  /* Component padding */
  --pad-btn-lg: 12px 20px;
  --pad-btn-md: 10px 14px;
  --pad-btn-card: 6px 16px;
  --pad-btn-sm: 3px 12px;
  --pad-chip: 8px 12px;
  --pad-field: 0 14px;
  --pad-card-text: 20px;
  --pad-panel: 60px 40px;
  --gutter: 24px;

  /* Radius */
  --r-xs: 2px; --r-sm: 3px; --r-md: 8px; --r-xl: 24px; --r-field: 40px; --r-pill: 64px;

  /* Shadows */
  --shadow-header: 0 9px 38px rgba(0,0,0,.05), 0 5px 12px rgba(0,0,0,.1);
  --shadow-dropdown: 0 22px 17px #00000012;
  --shadow-drawer: 0 5px 25px #00000040;
}
```

### Tailwind v4

```css
@theme {
  --color-primary: #1f1f6d;
  --color-primary-bright: #4f66fc;
  --color-primary-wash: #eef3ff;
  --color-primary-deep: #0b0b40;
  --color-ink: #0d0f15;
  --color-ink-secondary: #3b3e48;
  --color-ink-muted: #767b89;
  --color-surface-indigo: #f7f7fb;
  --color-surface-peach: #fffaf8;
  --color-hairline: #e8e8e8;
  --color-border-strong: #b1b5c0;
  --color-danger: #df3500;
  --color-error: #ee0000;
  --font-sans: 'Inter', system-ui, sans-serif;
  --text-display: 56px;  --text-display--line-height: 1.1;  --text-display--letter-spacing: -1px;
  --text-hero: 42px;     --text-hero--line-height: 1.2;     --text-hero--letter-spacing: -0.5px;
  --text-section: 32px;  --text-section--line-height: 1.25;  --text-section--letter-spacing: -0.3px;
  --text-headline: 22px; --text-headline--line-height: 1.3; --text-headline--letter-spacing: -0.2px;
  --text-title: 18px;    --text-title--line-height: 1.4;
  --text-body: 16px;     --text-body--line-height: 1.6;
  --text-sm: 14px;       --text-sm--line-height: 1.6;
  --text-caption: 12px;  --text-caption--line-height: 1.4;
  --radius-pill: 64px;
  --shadow-header: 0 9px 38px rgba(0,0,0,.05), 0 5px 12px rgba(0,0,0,.1);
}
```
