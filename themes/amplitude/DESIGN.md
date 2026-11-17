# Amplitude — Style Reference
> Monochrome confidence on a white page, interrupted by bursts of electric periwinkle light.

**Theme:** light (with one dark navy section and a dark gradient CTA band)

Amplitude's solutions page is built on a near-silent white canvas where pure black does almost all of the talking — black headlines, black pill buttons, black footer. Gellix, a geometric grotesque with round bowls and tight apertures, carries every heading at heavy weights (600–700) with a firm −1px track, giving the voice a compact, product-confident snap; IBM Plex Sans sits quietly underneath as the default body face. Color is not used on UI at all: it lives entirely in imagery — a soft periwinkle-to-electric-blue 3D ribbon in the hero and a navy-to-violet-to-rose glow in the closing CTA — so chroma reads as atmosphere, never as decoration on controls. Depth is nearly flat: cards are half-transparent white with a cool 1px hairline (`#d5d9e0`) and a 4% drop shadow, just enough to lift them off `#f2f4f8` bands. The signature rhythm break is structural — every full-width section ends in a 32px bottom-only radius (`0 0 32px 32px`), so the page reads as a stack of rounded sheets sliding over each other, with one deep navy (`#001a4f`) sheet flipping the palette to glassy translucent cards. Components are soft and generous: 32px-radius 56px-tall CTAs, 9999px pill nav buttons, 16px cards, 8px image corners.

## Tokens — Colors

| Name | Value | Token | Role |
|------|-------|-------|------|
| Canvas | `#ffffff` | `--color-canvas` | Primary page and section background |
| Surface Cool | `#f2f4f8` | `--color-surface-cool` | Alternating section bands (Team, Playbooks) |
| Surface Mist | `#f5f7f9` | `--color-surface-mist` | Translucent overlays (used at 0.9 alpha) |
| Navy Deep | `#001a4f` | `--color-navy` | Inverted section background (Industries) |
| Ink | `#000000` | `--color-ink` | Headlines, primary button fill, footer background |
| Ink Soft | `#171717` | `--color-ink-soft` | Secondary button text, nav text on light |
| Graphite | `#1a1f23` | `--color-graphite` | Dark mega-menu feature tiles |
| Slate | `#373d42` | `--color-slate` | Menu body text, dense UI copy |
| Ink Muted | `#50565b` | `--color-ink-muted` | Eyebrows, card descriptions, body copy |
| Body Gray | `#565656` | `--color-body` | Default inherited body color (IBM Plex) |
| Label Gray | `#868d95` | `--color-label` | Footer column heads, menu group labels |
| Gray Light | `#9fa5ad` | `--color-gray-light` | Disabled text, faint meta |
| Hairline | `#d5d9e0` | `--color-hairline` | Card borders on light surfaces |
| Accent Blue | `#1e61f0` | `--color-accent-blue` | Brand blue — consent CTA, focus, rare highlights |
| Accent Blue Bright | `#0052f2` | `--color-accent-blue-bright` | In-page promo widget buttons |

### Translucent

| Name | Value | Token | Role |
|------|-------|-------|------|
| Card Glass Light | `rgba(255,255,255,0.5)` | `--color-glass-light` | Cards sitting on white / cool surfaces |
| Button Glass | `rgba(255,255,255,0.3)` | `--color-glass-button` | Secondary CTA fill over hero imagery |
| Hairline Inverse | `rgba(255,255,255,0.12)` | `--color-hairline-inverse` | Card borders on navy |
| Text Inverse Soft | `rgba(255,255,255,0.8)` | `--color-ink-inverse-soft` | Secondary copy on dark |
| Scrim Dark | `rgba(0,0,0,0.2)` | `--color-scrim` | Primary CTA fill over dark imagery; outline-button border on light |

### Decorative / Gradient

| Name | Value | Token | Role |
|------|-------|-------|------|
| Periwinkle Haze | `linear-gradient(225deg, #2a47f2 0%, #7e94fd 30%, #ced6f9 60%, #eef1fd 100%)` | `--gradient-hero` | Hero backdrop (sampled from hero image) |
| Dusk Glow | `radial-gradient(ellipse at 70% 80%, #a24e5b 0%, #774b95 30%, #404099 55%, #072570 85%)` | `--gradient-cta` | Closing CTA band (sampled from CTA image) |
| Glass Card | `linear-gradient(rgba(255,255,255,0.08), rgba(255,255,255,0.04))` | `--gradient-glass` | Cards on Navy Deep |
| Glass Card Faint | `linear-gradient(rgba(255,255,255,0.04), rgba(255,255,255,0.02))` | `--gradient-glass-faint` | Hover/secondary glass layer |
| Fade to Black | `linear-gradient(rgba(0,0,0,0), #000 80%, #000)` | `--gradient-fade-black` | Footer/menu image fade-out |

## Tokens — Typography

### Gellix — geometric grotesque, compact and confident · `--font-display`
- **Substitute:** Figtree, Plus Jakarta Sans, or Manrope
- **Weights:** 400, 500, 600, 700
- **Sizes:** 64, 44, 22, 18, 16, 14, 13px
- **Line height:** 70px (1.09) display; 48px (1.09) headline; 24px for 16–22px text; 19px at 14px
- **Letter spacing:** −1px on 44–64px headings; −0.04px on 16px nav/button labels; normal elsewhere
- **Role:** All headings, eyebrows, card titles, buttons, nav, card descriptions, footer links

### IBM Plex Sans — neutral humanist workhorse · `--font-body`
- **Substitute:** IBM Plex Sans (open source, Google Fonts)
- **Weights:** 400 (also 300–700 loaded)
- **Sizes:** 18px
- **Line height:** 28px (1.56)
- **Letter spacing:** normal
- **Role:** Root body font, inherited rich-text paragraphs and inline "Learn more" links

### IBM Plex Mono — code · `--font-mono`
- **Substitute:** IBM Plex Mono / JetBrains Mono
- **Weights:** 400–700
- **Role:** Code samples (loaded, not used on this page)

### Type Scale

| Role | Size | Weight | Line Height | Letter Spacing | Token |
|------|------|--------|-------------|----------------|-------|
| display | 64px | 700 | 70px | −1px | `--text-display` |
| headline | 44px | 600 | 48px | −1px | `--text-headline` |
| eyebrow | 22px | 500 | 24px | normal | `--text-eyebrow` |
| title | 22px | 600 | 24px | normal | `--text-title` |
| body-lg | 18px | 400 | 24px | normal | `--text-body-lg` |
| body-plex | 18px | 400 | 28px | normal | `--text-body` |
| button-lg | 18px | 500 | 24px | normal | `--text-button-lg` |
| nav | 16px | 600 | 22px | −0.04px | `--text-nav` |
| body-sm | 16px | 400 | 24px | normal | `--text-body-sm` |
| label | 14px | 600 | 19px | −0.035px | `--text-label` |
| micro | 13px | 400 | 16px | normal | `--text-micro` |

## Tokens — Spacing & Shapes

**Density:** generous

### Spacing Scale

| Name | Value | Token |
|------|-------|-------|
| 1 | 4px | `--spacing-1` |
| 2 | 8px | `--spacing-2` |
| 3 | 12px | `--spacing-3` |
| 4 | 16px | `--spacing-4` |
| 6 | 24px | `--spacing-6` |
| 8 | 32px | `--spacing-8` |
| 16 | 64px | `--spacing-16` |
| 32 | 128px | `--spacing-32` |
| 36 | 144px | `--spacing-36` |
| 40 | 160px | `--spacing-40` |

### Border Radius

| Name | Value | Token |
|------|-------|-------|
| xs | 4px | `--radius-xs` |
| sm | 6px | `--radius-sm` |
| md | 8px | `--radius-md` |
| lg | 12px | `--radius-lg` |
| xl | 16px | `--radius-xl` |
| cta | 32px | `--radius-cta` |
| full | 9999px | `--radius-full` |
| section | `0 0 32px 32px` | `--radius-section` |

| Element | Value |
|---------|-------|
| sections | 0 0 32px 32px (bottom only) |
| cards | 16px |
| card images | 8px |
| menu items | 6px |
| hero CTAs | 32px |
| nav buttons | 9999px |

### Shadows

| Name | Value | Token |
|------|-------|-------|
| card | `rgba(0,0,0,0) 0 0 0 0, rgba(0,0,0,0) 0 0 0 0, rgba(0,0,0,0.04) 0 4px 8px 0` | `--shadow-card` |
| card-hover-base | `rgba(0,0,0,0) 0 4px 16px 0` | `--shadow-card-hover` |
| overlay | `rgba(0,0,0,0.35) 0 5px 15px 0` | `--shadow-overlay` |

### Layout

- **Section padding:** 160px top / 128px bottom (hero: 144px / 128px)
- **Card padding:** 16px
- **Card grid gap:** 24px column / 64px row
- **Element gap:** 16px (card stack), 24px (card columns)
- **Max content width:** 1240px
- **Nav height:** 64px (`--head-nav-height: 4rem`)

## Components

### Primary Button (Hero)
**Role:** Main CTA on light surfaces
- background: `{colors.ink}` (#000000); color: #ffffff
- border: 1px solid #000000; border-radius: `{radius.cta}` (32px)
- height: 56px; padding: 0 7px inner, label padded ~16px
- font: Gellix 18px/500/24px
- hover: slight opacity drop (~0.85)

### Secondary Button (Hero)
**Role:** Alternate action over imagery
- background: `rgba(255,255,255,0.3)`; color: #000000
- border: 1px solid #000000; border-radius: 32px; height: 56px
- font: Gellix 18px/500/24px

### Inverse Buttons (Dark CTA band)
**Role:** CTA pair on Dusk Glow
- Primary: background `rgba(0,0,0,0.2)`, color #ffffff, border 1px solid #ffffff
- Secondary: background #ffffff, color #000000, border 1px solid #ffffff
- radius 32px, height 56px, Gellix 18px/500

### Nav Pill Button
**Role:** Header CTAs
- Get started: background #000000, color #ffffff, border 1px solid #000000
- Contact sales: transparent, color `{colors.ink-soft}` (#171717), border 1px solid `rgba(0,0,0,0.2)`
- border-radius 9999px; height 40px; padding 0 16px
- font: Gellix 16px/600/22px/−0.04px

### Navigation
**Role:** Sticky global header, 64px tall
- transparent over hero; wordmark left, link group center-left, actions right
- links: Gellix 16px/600, color #000000, padding 7px 16px, radius 9999px (hover pill)
- mega-menu items: 18px, padding 10px 12px, radius 6px; group labels Gellix 14px/600 #868d95

### Content Card (light)
**Role:** Customer stories, resources, playbooks
- background: `rgba(255,255,255,0.5)`; border: 1px solid `{colors.hairline}` (#d5d9e0)
- border-radius: 16px; padding: 16px; box-shadow: `{shadow.card}`
- image: 8px radius, ~193px tall, top of card
- title Gellix 22px/600 #000; description Gellix 18px/400/24px #50565b; link "Learn More →" Gellix 18px/500 #000

### Glass Card (navy)
**Role:** Industry cards on Navy Deep
- background: `linear-gradient(rgba(255,255,255,0.08), rgba(255,255,255,0.04))`
- border: 1px solid `rgba(255,255,255,0.12)`; radius 16px; padding 16px; shadow `{shadow.card}`
- all text #ffffff

### Use-Case Column
**Role:** Unboxed feature list (Acquisition / Retention / Monetization)
- no background or border; flex column, 16px gap; 40px icon on top
- title Gellix 22px/600; body Gellix 18px/400 #50565b; text link Gellix 18px/500 #000

### Section Sheet
**Role:** Full-width page band
- background white / #f2f4f8 / #001a4f
- border-radius 0 0 32px 32px; padding 160px 0 128px; stacked so each sheet overlaps the next

### Footer
**Role:** Site map
- background #000000; padding 32px 15px 0
- column heads Gellix 14px/600 #868d95; links Gellix 16px/600/24px #ffffff

## Surfaces

| Level | Name | Value | Purpose |
|-------|------|-------|---------|
| 0 | Canvas | `#ffffff` | Base page + default sections |
| 1 | Surface Cool | `#f2f4f8` | Alternating bands |
| 2 | Card Glass Light | `rgba(255,255,255,0.5)` + #d5d9e0 border | Cards on bands |
| 3 | Navy Deep | `#001a4f` | Inverted feature section |
| 4 | Ink | `#000000` | Footer, primary buttons |

## Do's and Don'ts

### Do
- Keep every UI control monochrome — `{colors.ink}` #000000 fills and white text — and let color come only from imagery (`--gradient-hero`, `--gradient-cta`).
- Round only the bottom corners of full-width sections with `--radius-section` (0 0 32px 32px) so bands read as stacked sheets.
- Set 44–64px headings in Gellix 600–700 with −1px letter-spacing; never loosen it.
- Use the 22px Gellix 500 `#50565b` eyebrow above every section headline.
- Put cards on `rgba(255,255,255,0.5)` with a 1px `#d5d9e0` hairline and `--shadow-card`; that 4% shadow is the maximum elevation.
- Use 32px radius / 56px height for hero CTAs and 9999px / 40px for header buttons — two distinct button scales.
- On `#001a4f`, switch cards to `--gradient-glass` with `rgba(255,255,255,0.12)` borders rather than solid fills.
- Give sections 160px top / 128px bottom padding; generosity is part of the brand.

### Don't
- Don't use `#1e61f0` accent blue as a button fill on marketing surfaces — it's reserved for consent/focus/widget UI.
- Don't add heavy drop shadows; nothing exceeds `rgba(0,0,0,0.04) 0 4px 8px` on content cards.
- Don't round all four corners of section bands — the bottom-only radius is the signature.
- Don't set headlines in IBM Plex Sans; Plex is for running body copy only.
- Don't use pure black (#000) for long body text; use `#50565b` or `#565656`.
- Don't mix solid white cards into the navy section — glass gradients only.
- Don't use square corners on images inside cards; they always get 8px.
- Don't introduce flat saturated color blocks; chroma belongs in soft, blurred 3D imagery.

## Imagery

Imagery is the only carrier of color. The hero uses a glossy 3D ribbon/fabric render in white and electric blue (#2a47f2) on a soft periwinkle (#7e94fd → #ced6f9) haze; the closing CTA uses a blurred dusk gradient moving from deep navy (#072570) through indigo (#404099) and violet (#774b95) to a dusty rose (#a24e5b). Card thumbnails are product UI screenshots and customer-brand composites cropped to 8px corners. Icons in use-case columns are small (40px) and line-based. The overall treatment is airy and polished — renders feel physical and lit, never flat illustration.

## Layout

A centered container (max 1240px) inside full-bleed section sheets. The hero is a two-column split: left text stack (64px display, 18px body, CTA pair) and right 3D render bleeding off the edge, all over a full-bleed background image with a 32px bottom radius. Subsequent sections follow a fixed rhythm: centered eyebrow → centered 44px headline → 3- or 4-column card grid (24px column gap, 64px row gap) → optional outline CTA. Backgrounds alternate white → navy → cool gray → white → white → cool gray → gradient CTA → black footer. On mobile, grids collapse to a single column and nav moves into a full-screen black drawer.

## Agent Prompt Guide

1. "Build a hero section: full-bleed background `linear-gradient(225deg,#2a47f2,#7e94fd 30%,#ced6f9 60%,#eef1fd)`, bottom-only radius 0 0 32px 32px, padding 144px 0 128px. Left column: Gellix (Figtree fallback) 64px/700/70px −1px black headline, 18px/400/24px #50565b subhead, then two 56px-tall 32px-radius buttons — black fill white text, and rgba(255,255,255,.3) fill with 1px black border."
2. "Create a 3-column customer story grid on #f2f4f8: each card rgba(255,255,255,.5), 1px #d5d9e0 border, 16px radius, 16px padding, shadow rgba(0,0,0,.04) 0 4px 8px. 8px-radius image on top, 22px/600 title, 18px/400 #50565b description, 'Learn more →' in 18px/500 black. Gap 24px."
3. "Make an industries section on #001a4f with white 22px/500 eyebrow, 44px/600 −1px white headline, and glass cards: linear-gradient(rgba(255,255,255,.08),rgba(255,255,255,.04)), 1px rgba(255,255,255,.12) border, 16px radius."

## Similar Brands

- **Mixpanel** — analytics peer with monochrome UI and gradient-lit hero imagery
- **Segment** — light SaaS canvas, geometric sans headings, navy inverted sections
- **Linear (light pages)** — restrained ink-on-white with color reserved for renders
- **Heap** — product analytics marketing with soft cards and pill CTAs
- **Vercel** — black pill buttons and stark white canvas
- **Attio** — glassy translucent cards and generous section spacing

## Quick Start

### CSS Custom Properties

```css
:root {
  /* Colors */
  --color-canvas: #ffffff;
  --color-surface-cool: #f2f4f8;
  --color-surface-mist: #f5f7f9;
  --color-navy: #001a4f;
  --color-ink: #000000;
  --color-ink-soft: #171717;
  --color-graphite: #1a1f23;
  --color-slate: #373d42;
  --color-ink-muted: #50565b;
  --color-body: #565656;
  --color-label: #868d95;
  --color-gray-light: #9fa5ad;
  --color-hairline: #d5d9e0;
  --color-accent-blue: #1e61f0;
  --color-accent-blue-bright: #0052f2;
  --color-glass-light: rgba(255,255,255,0.5);
  --color-glass-button: rgba(255,255,255,0.3);
  --color-hairline-inverse: rgba(255,255,255,0.12);
  --color-ink-inverse-soft: rgba(255,255,255,0.8);
  --color-scrim: rgba(0,0,0,0.2);

  /* Gradients */
  --gradient-hero: linear-gradient(225deg, #2a47f2 0%, #7e94fd 30%, #ced6f9 60%, #eef1fd 100%);
  --gradient-cta: radial-gradient(ellipse at 70% 80%, #a24e5b 0%, #774b95 30%, #404099 55%, #072570 85%);
  --gradient-glass: linear-gradient(rgba(255,255,255,0.08), rgba(255,255,255,0.04));

  /* Typography — Font Families */
  --font-display: 'Gellix', 'Figtree', 'Plus Jakarta Sans', system-ui, sans-serif;
  --font-body: 'IBM Plex Sans', system-ui, sans-serif;
  --font-mono: 'IBM Plex Mono', ui-monospace, monospace;

  /* Typography — Scale */
  --text-display: 64px;   --leading-display: 70px;  --tracking-display: -1px;
  --text-headline: 44px;  --leading-headline: 48px; --tracking-headline: -1px;
  --text-eyebrow: 22px;   --leading-eyebrow: 24px;
  --text-title: 22px;     --leading-title: 24px;
  --text-body-lg: 18px;   --leading-body-lg: 24px;
  --text-body: 18px;      --leading-body: 28px;
  --text-nav: 16px;       --leading-nav: 22px;      --tracking-nav: -0.04px;
  --text-body-sm: 16px;   --leading-body-sm: 24px;
  --text-label: 14px;     --leading-label: 19px;
  --text-micro: 13px;     --leading-micro: 16px;

  /* Spacing */
  --spacing-1: 4px; --spacing-2: 8px; --spacing-3: 12px; --spacing-4: 16px;
  --spacing-6: 24px; --spacing-8: 32px; --spacing-16: 64px;
  --spacing-32: 128px; --spacing-36: 144px; --spacing-40: 160px;

  /* Border Radius */
  --radius-xs: 4px; --radius-sm: 6px; --radius-md: 8px; --radius-lg: 12px;
  --radius-xl: 16px; --radius-cta: 32px; --radius-full: 9999px;
  --radius-section: 0 0 32px 32px;

  /* Shadows */
  --shadow-card: rgba(0,0,0,0) 0 0 0 0, rgba(0,0,0,0) 0 0 0 0, rgba(0,0,0,0.04) 0 4px 8px 0;
  --shadow-overlay: rgba(0,0,0,0.35) 0 5px 15px 0;
}
```

### Tailwind v4

```css
@theme {
  --color-canvas: #ffffff;
  --color-surface-cool: #f2f4f8;
  --color-navy: #001a4f;
  --color-ink: #000000;
  --color-ink-soft: #171717;
  --color-ink-muted: #50565b;
  --color-label: #868d95;
  --color-hairline: #d5d9e0;
  --color-accent-blue: #1e61f0;
  --font-display: 'Gellix', 'Figtree', system-ui, sans-serif;
  --font-body: 'IBM Plex Sans', system-ui, sans-serif;
  --radius-xl: 16px;
  --radius-cta: 32px;
  --shadow-card: rgba(0,0,0,0.04) 0 4px 8px 0;
}
```

> **Source notes:** Extracted from amplitude.com/solutions at a 1024px viewport on 2026-10-21. Gradient tokens are approximations sampled from the hero and CTA background images (they are raster renders, not CSS). `#1e61f0` and `#0052f2` were observed only in the consent banner and an embedded promo widget, not in the page's own controls. No input fields or focus states appear on this page, so they are not documented.
