# Emeritus — Style Reference
> Ivy-league catalogue on clean white paper, signed in forest green

**Theme:** light

**Source:** https://emeritus.org/ (homepage, inspected at 1440px, October 2026). Values are computed styles from the live page plus rules from the site's `blueprint.min.css` and `app-optimized.css`.

Emeritus reads like a well-kept university prospectus: a pure-white canvas, near-black Roboto set at medium weight, and long, orderly shelves of program cards that let the partner universities' logos do the status-signalling. The type is plain and confident rather than expressive. Headings sit at weight 500 with normal tracking, body copy at a relaxed 1.6 line height, and an all-small-caps school name above each card title adds a quiet academic note. Color is rationed. Forest green (`#00824b`) belongs to the primary CTA, the eyebrow lines above section titles and small labels, and a deep navy (`#11435c`) carries the secondary "Download Brochure" actions and topic chips. Depth is almost absent: cards are flat white boxes defined by a 1px `#e5e5e5` hairline and a 8px radius, and interaction comes from color overlays and an image zoom instead of lifted shadows. The signature move is the green corner bracket. The logo's `[E` motif shows up again as an L-shaped bright-green (`#00be6d`) frame clipping the hero photo's top-right corner. A deep-navy newsletter band and a pure-black footer are the only full-bleed breaks in an otherwise white page.

## Tokens — Colors

| Name | Value | Token | Role |
|------|-------|-------|------|
| Canvas | `#ffffff` | `--color-canvas` | Page background, card background, white button fill |
| Surface Subtle | `#f8f8fa` | `--color-surface-subtle` | Light gray section fills (`.gray-lighter-background-color`) |
| Surface Muted | `#eeeeee` | `--color-surface-muted` | Image placeholder shadow strips, skeleton blocks |
| Ink | `#222222` | `--color-ink` | Headings, card titles, primary body text (`.gray-darker-color`) |
| Ink Secondary | `#444444` | `--color-ink-secondary` | Paragraphs, card meta, input text (`.gray-dark-color`) |
| Ink Muted | `#747474` | `--color-ink-muted` | School name above card titles, tertiary labels |
| Ink Black | `#000000` | `--color-ink-black` | Top-nav links and the Login label |
| Hairline | `#e5e5e5` | `--color-hairline` | Card borders, outline-button borders, section separators, carousel arrow rings |
| Border Strong | `#b1bac2` | `--color-border-strong` | Search input border; disabled button background |
| Primary | `#00824b` | `--color-primary` | Primary CTA fill, green text links, eyebrows, "Press Release" labels |
| Primary Bright | `#00be6d` | `--color-primary-bright` | Logo bracket, hero corner bracket, floating contact button, footer link hover |
| Primary Tint | `#d9ece4` | `--color-primary-tint` | White/outline button hover fill |
| Primary Wash | `#e5f9f0` | `--color-primary-wash` | Very light green background fills (`.primary-light-background-color`) |
| Secondary | `#11435c` | `--color-secondary` | Secondary button fill ("Download Brochure"), chip text, chip hover fill |
| Secondary Light | `#1f7ead` | `--color-secondary-light` | Card title hover color, form focus ring |
| Secondary Deep | `#0a2837` | `--color-secondary-deep` | Newsletter band and other full-bleed dark sections |
| Secondary Alpha 10 | `rgba(31,126,173,0.1)` | `--color-secondary-alpha-10` | Chip value background |
| Secondary Alpha 5 | `rgba(31,126,173,0.05)` | `--color-secondary-alpha-5` | Header search input background |
| Navy Alpha 10 | `rgba(17,67,92,0.1)` | `--color-navy-alpha-10` | Chip container background |
| Footer Ink | `rgba(255,255,255,0.8)` | `--color-footer-ink` | Body text on the black footer |
| Alert Red | `#ff4751` | `--color-alert` | Small red text accents (4 instances observed; exact role not confirmed) |

### State Overlays

Emeritus does not define separate hover hex values. It stacks a translucent layer over the base color with a `linear-gradient`. Use the same technique to stay on-brand.

| Name | Value | Token | Role |
|------|-------|-------|------|
| Darken 30 | `linear-gradient(0deg, rgba(0,0,0,.3), rgba(0,0,0,.3))` | `--overlay-darken` | Hover on filled buttons (primary → ≈`#005b35`, secondary → ≈`#0c2f40`) |
| Lighten 20 | `linear-gradient(0deg, rgba(255,255,255,.2), rgba(255,255,255,.2))` | `--overlay-lighten` | Focus/active on filled buttons (primary → ≈`#339b6f`) |
| Wash 85 | `linear-gradient(0deg, rgba(255,255,255,.85), rgba(255,255,255,.85))` | `--overlay-wash` | Hover on outline buttons (green → `#d9ece4`, navy → ≈`#dbe3e7`) |

## Tokens — Typography

### Roboto — Neutral, institutional grotesque for everything · `--font-roboto`
- **Substitute:** Roboto is open-source (Google Fonts). Inter is a fallback.
- **Weights:** 400, 500, 600 (requested in CSS; only 400/500/700 faces are loaded, so 600 renders as the 700 face)
- **Sizes:** 12, 14, 16, 18, 22, 32, 42, 56px
- **Line height:** 1.2, 1.25, 1.3, 1.4, 1.6
- **Letter spacing:** normal on rendered headings (the stylesheet declares −1px on h1–h3 but the homepage computes `normal`); +0.8px on small-caps school names
- **OpenType features:** `font-variant: all-small-caps` on school names
- **Role:** Every piece of UI text: headings, body, buttons, nav, footer.

### FontAwesome — Icon font · `--font-icon`
- **Substitute:** Lucide or Font Awesome 6 Free
- **Role:** Chevrons, social icons and small UI glyphs. Not used for text.

### Type Scale

| Role | Size | Line Height | Letter Spacing | Weight | Token |
|------|------|-------------|----------------|--------|-------|
| display | 56px (38px mobile) | 1.1 | normal | 500 | `--text-display` |
| hero | 42px (30px mobile) | 1.2 | normal | 500 | `--text-hero` |
| section-title | 32px (26px mobile) | 1.25 | normal | 500 | `--text-section-title` |
| headline | 22px (18px mobile) | 1.3 | −0.2px | 500 | `--text-headline` |
| card-title / eyebrow | 18px (16px mobile) | 1.4 | normal | 600 | `--text-title` |
| body-lg | 16px | 1.6 | normal | 400 | `--text-body` |
| button-lg | 16px | 1.4 | normal | 600 | `--text-button-lg` |
| body-sm / nav / button | 14px | 1.4–1.6 | normal | 400/600 | `--text-body-sm` |
| overline (school name) | 14px, all-small-caps | 1.2 | 0.8px | 400 | `--text-overline` |
| caption | 12px | 1.4 | normal | 400/700 | `--text-caption` |

## Tokens — Spacing & Shapes

**Base unit:** 10px utility rhythm (`m-b-10`, `m-b-20`, `m-b-30`, `p-b-60`) with 4px-grid component padding (8, 12, 16)

**Density:** comfortable

### Spacing Scale

| Name | Value | Token |
|------|-------|-------|
| 4 | 4px | `--spacing-4` |
| 5 | 5px | `--spacing-5` |
| 8 | 8px | `--spacing-8` |
| 10 | 10px | `--spacing-10` |
| 12 | 12px | `--spacing-12` |
| 16 | 16px | `--spacing-16` |
| 20 | 20px | `--spacing-20` |
| 22 | 22px | `--spacing-22` |
| 24 | 24px | `--spacing-24` |
| 30 | 30px | `--spacing-30` |
| 40 | 40px | `--spacing-40` |
| 60 | 60px | `--spacing-60` |

### Border Radius

| Name | Value | Token |
|------|-------|-------|
| xs | 2px | `--radius-xs` |
| sm | 4px | `--radius-sm` |
| md | 8px | `--radius-md` |
| full | 50% | `--radius-full` |

| Element | Value |
|---------|-------|
| buttons | 4px |
| inputs | 4px |
| chips | 4px |
| school-logo plate | 4px |
| cards | 8px |
| card image | 8px 8px 0 0 |
| carousel arrows, FAB | 50% |

### Shadows

Shadows are rare. Cards and buttons use none.

| Name | Value | Token |
|------|-------|-------|
| header-fixed | `0 9px 38px rgba(0,0,0,.05), 0 5px 12px rgba(0,0,0,.1)` | `--shadow-header` |
| float | `rgba(0,0,0,0.2) 0px 0px 10px 0px` | `--shadow-float` |
| loader | `0 1px 10px rgba(0,0,0,.1)` | `--shadow-loader` |

### Layout

- **Section gap:** 120px desktop (60px padding-bottom + 1px hairline + 60px margin-bottom); 60px mobile (30 + 30)
- **Card padding:** 0 0 10px on the card, 10px horizontal on the details block
- **Element gap:** 24px grid gutter (12px column padding on each side)
- **Max content width:** 1320px container (1296px content)

## Components

### Header / Navigation
**Role:** Global navigation

White (`#ffffff`) bar, 70px tall, full width, sticky. When fixed it picks up `--shadow-header`. Left: Emeritus logo, 144×40. Center: search input (see below), 462px wide. Right: mega-menu triggers "Topics / Universities / Resources / Enterprise" in Roboto 14px/600, color `#000000`, with chevrons, then a Login button.

### Search Input
**Role:** Primary program search in the header

- background: `{colors.secondary-alpha-5}` rgba(31,126,173,0.05)
- border: 1px solid `{colors.border-strong}` (#b1bac2)
- border-radius: 4px
- padding: 10px 45px 10px 16px (room for the trailing search icon)
- height: 42px
- font: 14px/400, color `#444444`, placeholder "What would you like to learn?"
- transition: 0.25s cubic-bezier(0.25, 0.8, 0.25, 1)

### Primary Button (`.btn--primary`)
**Role:** Main CTA ("Programs for Individuals", "Subscribe", "About Enterprise")

- background: `{colors.primary}` (#00824b)
- color: `#ffffff`
- border: 1px solid transparent
- border-radius: 4px
- large: padding 15px 22px, height 52px, font 16px/600/1.4
- transition: 0.4s
- hover: `linear-gradient(0deg, rgba(0,0,0,.3), rgba(0,0,0,.3)), #00824b` (≈#005b35)
- focus / active: `linear-gradient(0deg, rgba(255,255,255,.2), rgba(255,255,255,.2)), #00824b` (≈#339b6f)
- disabled: background `#b1bac2`, color `#e5e5e5`, pointer-events none

### Outline Button (`.btn--white` / `.btn--primary-border`)
**Role:** Paired secondary CTA ("Programs for Teams", "View all programs →")

- background: `#ffffff`
- color: `{colors.primary}` (#00824b)
- border: 1px solid `{colors.hairline}` (#e5e5e5)
- border-radius: 4px
- large: 15px 22px, 16px/600; mid: 8px 16px, 14px/500, height 38px
- hover: background `#d9ece4`, border `#00824b`, color `#00824b`
- focus / active: background `#00824b`, color `#ffffff`, border `#00824b`
- disabled: background `#b1bac2`, color `#e5e5e5`

### Secondary Button (`.btn--secondary`)
**Role:** Card-level conversion ("Download Brochure")

- background: `{colors.secondary}` (#11435c)
- color: `#ffffff`
- border: 1px solid transparent; border-radius: 4px
- padding: 6px 16px; height ≈34px; font 14px/600/1.4; nowrap
- hover: `linear-gradient(0deg, rgba(0,0,0,.3), rgba(0,0,0,.3)), #11435c`
- focus / active: `linear-gradient(0deg, rgba(255,255,255,.2), rgba(255,255,255,.2)), #11435c`

### Secondary Outline Button (`.btn--secondary-border`)
**Role:** Card-level navigation ("View Program")

- background: `#ffffff`; color: `#11435c`; border: 1px solid `#e5e5e5`; radius 4px
- padding 6px 16px; font 14px/600
- hover: `linear-gradient(0deg, rgba(255,255,255,.85), rgba(255,255,255,.85)) #11435c` (≈#dbe3e7), border `#11435c`, color `#11435c`
- focus / active: background `#11435c`, color `#ffffff`

### Login Button
**Role:** Account entry in the header

White background, 1px `#e5e5e5` border, 4px radius, 110×42px, Roboto 14px/600 in `#000000`. Hover: `rgba(255,255,255,.85)` wash over `#00824b`, border `#00824b`, text `#00824b`. Transition: background/color/border 0.2s linear.

### Button Sizes

| Size | Padding | Font | Height |
|------|---------|------|--------|
| large | 15px 22px | 16px/600 | 52px |
| mid | 10px 14px (card override: 6px 16px) | 14px/500–600 | 42px |
| small | 5px 12px | 13px/500 | 32px |

### Program Card (`.program-card--box`)
**Role:** Core catalogue unit, laid out in a 3-column grid

- background: `#ffffff`; border: 1px solid `#e5e5e5`; border-radius: 8px; padding: 0 0 10px; box-shadow: none
- image: 200px tall, `object-fit: cover`, radius 8px 8px 0 0; card hover → `transform: scale(1.1)` over 0.5s ease-in-out (clipped by `overflow:hidden`)
- school logo plate: absolute, bottom 10px / left 10px; white background, 10px white border, radius 4px, height 65px, max-width 194px
- details (10px horizontal padding):
  - school name: 14px/400, `#747474`, `font-variant: all-small-caps`, letter-spacing 0.8px, line-height 1.2
  - program title: 18px/600/1.4, `#222222`; hover on card → `#1f7ead` (0.3s ease-in-out)
  - meta: duration | format | level, 12px, separated by `|` glyphs in `#222`
  - date: 12px/400 `#444444`, value in 700 ("Starts on: **14 Oct 2026**")
- CTA row: Secondary Button + Secondary Outline Button side by side

### Topic Chip (`.chip`)
**Role:** Trending-topic filters

- container background: rgba(17,67,92,.1); value background rgba(31,126,173,.1)
- color: `#11435c`; font 14px/400/1.0; padding 8px 12px; border-radius 4px; nowrap
- hover: background `#11435c`, color `#ffffff`
- focus / focus-visible: background rgba(17,67,92,.3)

### Section Header (Eyebrow + Title)
**Role:** Introduces each catalogue shelf

Eyebrow ("Accelerate your C-suite readiness with") in 18px/600/1.4 `#00824b`, then the H2 directly below in 32px/500/1.25 `#222222`, followed by a 20px gap to the grid. Sections are closed by a 1px `#e5e5e5` bottom border with 60px padding below the content.

### Form Input
**Role:** Newsletter and lead forms

White background, 1px solid `#e5e5e5`, 4px radius, height 40px, padding 0 14px, 14px/400 text in `#343434`. Focus (`.form--text--input`): border 2px solid `#1f7ead`, padding reduced by 1px to prevent layout shift, outline 0.

### Newsletter Band
**Role:** Full-bleed dark interruption ("Let's Stay in Touch!")

Background `#0a2837`, padding 60px 0 (30px mobile). Centered white 32px/500 title. White form inputs and a large Primary Button (padding 15px 49px).

### Carousel Controls
**Role:** Topic and logo sliders

Arrows: 40px circles, transparent fill, 2px solid `#e5e5e5` border. Dots: 10px circles.

### Floating Contact Button
**Role:** Persistent call/contact shortcut

Fixed bottom-right, circular, `#00be6d` background with a white phone glyph.

### Footer
**Role:** Site map

Background `#000000`, padding 30px 0. Four columns (Programs / Universities / Student Resources / Emeritus). Column headings 16px/600 white uppercase with 10px bottom padding. Links 14px/400/1.6 white. Hover → `#00be6d`, no underline, no shadow.

## Surfaces

| Level | Name | Value | Purpose |
|-------|------|-------|---------|
| 0 | Canvas | `#ffffff` | Base page, cards, header |
| 1 | Surface Subtle | `#f8f8fa` | Light gray content sections |
| 2 | Secondary Deep | `#0a2837` | Full-bleed newsletter / promo bands |
| 3 | Footer Black | `#000000` | Footer, the page's terminal surface |

## Do's and Don'ts

### Do
- Use Primary `#00824b` for exactly one filled CTA per view, and pair it with the white Outline Button (`#00824b` text on `#e5e5e5` border) for the second choice.
- Route card-level conversion through Secondary `#11435c` ("Download Brochure") so the green stays reserved for page-level CTAs.
- Define cards with a 1px `#e5e5e5` hairline and 8px radius. Keep elevation for the fixed header (`--shadow-header`).
- Build hover and focus with the overlay technique (`rgba(0,0,0,.3)` darken, `rgba(255,255,255,.2)` lighten, `rgba(255,255,255,.85)` wash) so states stay derived from the base color.
- Lead each shelf with an 18px/600 `#00824b` eyebrow above a 32px/500 `#222222` title.
- Keep a 4px radius on every interactive control (buttons, inputs, chips, logo plates). 8px is for cards only.
- Separate stacked sections with a 1px `#e5e5e5` rule and 60px of space on each side.
- Let partner-university logos sit on white 4px-radius plates. They provide the visual prestige; the UI chrome stays neutral.

### Don't
- Don't use Primary Bright `#00be6d` for button fills or text on white. It's a decorative/brand accent (logo bracket, FAB, footer hover) and fails contrast as text on white.
- Don't add drop shadows to program cards or buttons. The system is flat, and the motion lives in the 1.1× image zoom and the `#1f7ead` title color shift.
- Don't use pill or large radii (>8px). They break the squared, institutional feel set by 4px controls.
- Don't set headings in 700 weight. Titles are 500, and 600 is reserved for card titles, eyebrows, buttons and nav.
- Don't put navy `#11435c` and green `#00824b` filled buttons side by side at the same size. They compete; pair a filled button with its own outline variant instead.
- Don't use pure black `#000000` for body copy. Black is for nav labels and the footer surface; text is `#222222` / `#444444`.
- Don't introduce a second typeface. Roboto at 400/500/600 covers every role, and the small-caps school name gives enough variety.
- Don't tint whole sections with green. Light green (`#e5f9f0`, `#d9ece4`) is for hover and wash states only.

## Imagery

Imagery is warm, candid stock photography of professionals in offices, classrooms and video calls, framed as 2:1 crops (200px tall on cards) with 8px top corners. Each program image carries a white logo plate in the lower-left corner, so the partner institution (Wharton, MIT xPRO, INSEAD, Harvard Medical School) gets as much weight as the photo. The hero uses a single bright, shallow-depth-of-field portrait with a bright-green L-bracket clipping its top-right corner, which repeats the logo's `[E` motif. A university logo strip in full brand colors sits directly beneath the hero as social proof. Icons are simple line glyphs at 20–24px in ink or green. Illustration is essentially absent; credibility comes from photography and institutional marks.

## Layout

The page uses a Bootstrap 5.2.3 grid inside a 1320px container with 12px gutters, producing 416px cards in a 3-column grid on desktop that turns into a horizontal swipe slider on mobile. The hero is a 2-column split: copy and two CTAs on the left (~636px), photo on the right. Below it, the page is a long vertical catalogue of repeated "eyebrow + title + 3 cards + View all" shelves (Senior Executive, Emerging Executive, Certificate, Professional Certificates, Learning Journeys), each separated by a 1px hairline and 120px of combined space. The rhythm is broken by a topic-chip row, an icon grid of topics, an impact section with an image and a checklist, an enterprise promo, blog and news card rows, the deep-navy newsletter band, and the black footer. Navigation is a sticky white header with a mega-menu and a prominent search field.

## Agent Prompt Guide

Quick Color Reference:
text: #222222
secondary text: #444444
background: #ffffff
border: #e5e5e5
primary action: #00824b (filled CTA)
secondary action: #11435c (card CTA)
accent/hover: #1f7ead

Example Component Prompts:
1. Create a hero: two columns inside a 1320px container. Left: H1 "Learn. From the world's best." in Roboto 42px/500/1.2, `#222222`; paragraph 16px/400/1.6 `#444444`, 20px below; then a Primary Button (`#00824b`, white, 4px radius, 15px 22px, 16px/600) next to an Outline Button (white, `#00824b` text, 1px `#e5e5e5` border). Right: a photo with a 6px `#00be6d` L-shaped bracket on its top-right corner.
2. Create a program card: white, 1px `#e5e5e5` border, 8px radius, no shadow. 200px cover image (radius 8px 8px 0 0) that scales to 1.1 on card hover. White 4px-radius logo plate bottom-left. Below: school name 14px all-small-caps `#747474` +0.8px tracking; title 18px/600 `#222222` (hover `#1f7ead`); meta 12px `#444444`; then a "Download Brochure" button (`#11435c`, white, 6px 16px, 14px/600) and a "View Program" outline button (`#11435c` text, `#e5e5e5` border).
3. Create a section header: eyebrow "Upskill with" in 18px/600 `#00824b`, H2 "Certificate Programs" in 32px/500/1.25 `#222222`, 20px margin below, and close the section with a 1px `#e5e5e5` bottom border plus 60px padding.

## Similar Brands

- **Coursera** — White catalogue of university-branded course cards with logos as the main status signal.
- **edX** — Institutional palette on white, partner-university marks prominent, flat card grids.
- **GetSmarter** — Executive-education positioning, photo-led program cards with brochure-download CTAs.
- **upGrad** — Edtech catalogue shelves with university co-branding and lead-capture CTAs.
- **Simplilearn** — Dense program listings, green/navy-style dual CTA hierarchy, flat bordered cards.

## Quick Start

### CSS Custom Properties

```css
:root {
  /* Colors */
  --color-canvas: #ffffff;
  --color-surface-subtle: #f8f8fa;
  --color-surface-muted: #eeeeee;
  --color-ink: #222222;
  --color-ink-secondary: #444444;
  --color-ink-muted: #747474;
  --color-ink-black: #000000;
  --color-hairline: #e5e5e5;
  --color-border-strong: #b1bac2;
  --color-primary: #00824b;
  --color-primary-bright: #00be6d;
  --color-primary-tint: #d9ece4;
  --color-primary-wash: #e5f9f0;
  --color-secondary: #11435c;
  --color-secondary-light: #1f7ead;
  --color-secondary-deep: #0a2837;
  --color-secondary-alpha-10: rgba(31, 126, 173, 0.1);
  --color-secondary-alpha-5: rgba(31, 126, 173, 0.05);
  --color-navy-alpha-10: rgba(17, 67, 92, 0.1);
  --color-footer-ink: rgba(255, 255, 255, 0.8);
  --color-alert: #ff4751;

  /* State overlays */
  --overlay-darken: linear-gradient(0deg, rgba(0,0,0,.3), rgba(0,0,0,.3));
  --overlay-lighten: linear-gradient(0deg, rgba(255,255,255,.2), rgba(255,255,255,.2));
  --overlay-wash: linear-gradient(0deg, rgba(255,255,255,.85), rgba(255,255,255,.85));

  /* Typography — Font Families */
  --font-roboto: 'Roboto', 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif;

  /* Typography — Scale */
  --text-display: 56px;   --leading-display: 1.1;
  --text-hero: 42px;      --leading-hero: 1.2;
  --text-section-title: 32px; --leading-section-title: 1.25;
  --text-headline: 22px;  --leading-headline: 1.3; --tracking-headline: -0.2px;
  --text-title: 18px;     --leading-title: 1.4;
  --text-body: 16px;      --leading-body: 1.6;
  --text-body-sm: 14px;   --leading-body-sm: 1.6;
  --text-overline: 14px;  --leading-overline: 1.2; --tracking-overline: 0.8px;
  --text-caption: 12px;   --leading-caption: 1.4;

  /* Typography — Weights */
  --font-weight-regular: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;

  /* Spacing */
  --spacing-4: 4px;
  --spacing-5: 5px;
  --spacing-8: 8px;
  --spacing-10: 10px;
  --spacing-12: 12px;
  --spacing-16: 16px;
  --spacing-20: 20px;
  --spacing-22: 22px;
  --spacing-24: 24px;
  --spacing-30: 30px;
  --spacing-40: 40px;
  --spacing-60: 60px;

  /* Layout */
  --container-max: 1320px;
  --section-gap: 120px;
  --grid-gutter: 24px;

  /* Border Radius */
  --radius-xs: 2px;
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-full: 50%;

  /* Shadows */
  --shadow-header: 0 9px 38px rgba(0,0,0,.05), 0 5px 12px rgba(0,0,0,.1);
  --shadow-float: rgba(0,0,0,0.2) 0px 0px 10px 0px;
  --shadow-loader: 0 1px 10px rgba(0,0,0,.1);

  /* Surfaces */
  --surface-canvas: #ffffff;
  --surface-subtle: #f8f8fa;
  --surface-band: #0a2837;
  --surface-footer: #000000;
}
```

### Tailwind v4

```css
@theme {
  /* Colors */
  --color-canvas: #ffffff;
  --color-surface-subtle: #f8f8fa;
  --color-surface-muted: #eeeeee;
  --color-ink: #222222;
  --color-ink-secondary: #444444;
  --color-ink-muted: #747474;
  --color-ink-black: #000000;
  --color-hairline: #e5e5e5;
  --color-border-strong: #b1bac2;
  --color-primary: #00824b;
  --color-primary-bright: #00be6d;
  --color-primary-tint: #d9ece4;
  --color-primary-wash: #e5f9f0;
  --color-secondary: #11435c;
  --color-secondary-light: #1f7ead;
  --color-secondary-deep: #0a2837;
  --color-alert: #ff4751;

  /* Typography */
  --font-roboto: 'Roboto', 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif;
  --text-display: 56px;
  --text-hero: 42px;
  --text-section-title: 32px;
  --text-headline: 22px;
  --text-title: 18px;
  --text-body: 16px;
  --text-body-sm: 14px;
  --text-caption: 12px;

  /* Spacing */
  --spacing-4: 4px;
  --spacing-8: 8px;
  --spacing-10: 10px;
  --spacing-12: 12px;
  --spacing-16: 16px;
  --spacing-20: 20px;
  --spacing-24: 24px;
  --spacing-30: 30px;
  --spacing-40: 40px;
  --spacing-60: 60px;

  /* Border Radius */
  --radius-xs: 2px;
  --radius-sm: 4px;
  --radius-md: 8px;

  /* Shadows */
  --shadow-header: 0 9px 38px rgba(0,0,0,.05), 0 5px 12px rgba(0,0,0,.1);
  --shadow-float: rgba(0,0,0,0.2) 0px 0px 10px 0px;
}
```
