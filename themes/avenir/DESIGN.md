# Avenir — Style Reference
> A quiet consultancy on warm paper, rendered in deep-teal ink and soft glass

**Theme:** light (with one full-bleed dark band)

**Source:** https://avenir-template.webflow.io/ (homepage, Webflow template, inspected at 1440px, October 2026). The site ships a full Webflow variable system (`--_🎨-color--…`, `--_🔠-typography---…`, `--spacing--…`). Values below are resolved from those variables and checked against computed styles.

> **Capture note:** the cookie banner (`.master_cookies`) lays a fixed full-viewport scrim of `rgba(11,46,60,0.16)` over the page until it's dismissed, so screenshots look blue-gray. The true canvas is `#f7f6f5`.

Avenir reads like an annual report from a discreet strategy firm. The canvas is a warm off-white paper (`#f7f6f5`), and every piece of ink is one deep teal-navy (`#0b2e3c`) used at a ladder of opacities (88 / 64 / 48 / 32 / 16 / 8 / 4%) instead of separate grays. Type is an editorial pairing. Lora headlines sit at regular weight (400) with aggressive negative tracking (−3px at 52–64px), which makes the serif feel tight and modern. Inter Tight sets body and buttons, and Fragment Mono appears only in small uppercase labels ("OUR EXPERTISE", copyright), adding a technical counterpoint. Color is almost absent. The single chromatic accents are muted pastels: a dusty blue (`#b8cdd4`) for button hovers and the closing CTA band, and a stone (`#e4e1d8`) for testimonial cards. A yellow (`#ffe96f`) exists in the token set but is barely used. Depth comes from frosted glass, not shadow: captions float over photography on `rgba(247,246,245,0.16)` panels with `blur(32px)`, and buttons carry a 5px backdrop blur. The rhythm break is the deep-teal impact band (`#0b2e3c`) in the middle of the page, plus a cinematic, video-filled hero inset 8px from the viewport with 12px corners. Components are soft rectangles (8px controls, 12px cards) with no borders. Separation comes from 4% ink tints. Motion matches the print sensibility: damped smooth scrolling, one-time fades, and large statements that brighten character by character as you read. Hover feedback is restrained (an arrow slides into a button, sibling links dim), and nothing bounces.

## Tokens — Colors

### Base

| Name | Value | Token | Role |
|------|-------|-------|------|
| Canvas | `#f7f6f5` | `--color-canvas` | Page background, nav bar, light button fill, primary text on dark (Webflow: `base--light-100`) |
| Lift | `#ffffff` | `--color-lift` | Highest light surface (Webflow: `lift--light`) |
| Depth | `#e5e3e1` | `--color-depth` | Input background, recessed light surface (Webflow: `depth--light`) |
| Ink | `#0b2e3c` | `--color-ink` | All primary text, primary button fill, dark impact band (Webflow: `base--dark-100`, `colors--color5 / corpo`) |
| Ink Deep | `#08232f` | `--color-ink-deep` | Recessed dark surface (Webflow: `depth--dark`) |
| Lift Dark | `#36232b` | `--color-lift-dark` | Elevated dark surface (Webflow: `lift--dark`; not observed on the homepage) |

### Ink Opacity Ladder (`#0b2e3c` + alpha)

| Name | Value | Token | Role |
|------|-------|-------|------|
| Ink 88 | `#0b2e3ce0` | `--color-ink-88` | Medium tone: footer links, tertiary button hover |
| Ink 64 | `#0b2e3ca3` | `--color-ink-64` | Subtle tone: inactive tabs, input labels, copyright, social icons, strong borders |
| Ink 48 | `#0b2e3c7a` | `--color-ink-48` | Input placeholder text |
| Ink 32 | `#0b2e3c52` | `--color-ink-32` | Medium borders, focused input border |
| Ink 16 | `#0b2e3c29` | `--color-ink-16` | Subtle borders, faint tone, cookie-card border |
| Ink 8 | `#0b2e3c14` | `--color-ink-8` | Faint borders, secondary button fill, tab underline |
| Ink 4 | `#0b2e3c0a` | `--color-ink-4` | Feature-card fill, tinted section fill ("lift" background) |

### Light Opacity Ladder (`#f7f6f5` + alpha) — used on photography and the dark band

| Name | Value | Token | Role |
|------|-------|-------|------|
| Light 88 | `#f7f6f5e0` | `--color-light-88` | Secondary text on dark |
| Light 64 | `#f7f6f5a3` | `--color-light-64` | Muted text on dark |
| Light 16 | `#f7f6f529` | `--color-light-16` | Glass panel fill, glass border |
| Light 8 | `#f7f6f514` | `--color-light-8` | Primary button border, play-button fill |
| Light 6 | `#f7f6f50f` | `--color-light-6` | Stat-card fill on the dark band |

### Accent Washes

The Webflow token *names* don't match their hues (e.g. `sage-wash` is a mauve). Tokens here are named by appearance, with the source name listed.

| Name | Value | Token | Role |
|------|-------|-------|------|
| Blue Wash | `#b8cdd4` | `--color-blue-wash` | Primary/secondary button hover fill, closing CTA band (Webflow: `color4 / blue-wash`) |
| Stone Wash | `#e4e1d8` | `--color-stone-wash` | Testimonial card fill (Webflow: `color3 / yellow-wash`) |
| Lime Wash | `#d7e5a6` | `--color-lime-wash` | Pastel accent fill (Webflow: `color2 / plum-wash`) |
| Mauve Wash | `#e6cfe1` | `--color-mauve-wash` | Pastel accent fill (Webflow: `color1 / sage-wash`) |
| Accent Yellow | `#ffe96f` | `--color-accent` | Accent button fill (Webflow: `colors--accent`) |
| Accent Gold | `#f2c94c` | `--color-accent-2` | Secondary yellow (Webflow: `accent-2`) |

### Semantic

| Name | Value | Token | Role |
|------|-------|-------|------|
| Success | `#6fbf8a` | `--color-success` | Form success state |
| Warning | `#c9a24d` | `--color-warning` | Warning state |
| Error | `#d16c6c` | `--color-error` | Form error state |

### Decorative / Gradient

| Name | Value | Token | Role |
|------|-------|-------|------|
| Hero Lighten | `rgba(11,46,60,0.2)` + `mix-blend-mode: lighten` | `--overlay-hero-lighten` | Lifts video blacks into teal, unifying photography with the ink color |
| Hero Side Scrim | `linear-gradient(90deg, #000, rgba(0,0,0,0) 50%)` at opacity 0.3 | `--gradient-scrim-side` | Legibility for left-aligned hero copy |
| Hero Bottom Scrim | `linear-gradient(rgba(0,0,0,0) 50%, #000)` at opacity 0.7 | `--gradient-scrim-bottom` | Legibility for bottom captions on image cards |
| Ink Fade | `linear-gradient(90deg, #0b2e3c, rgba(11,46,60,0))` | `--gradient-ink-fade` | Edge fade on the logo marquee in the dark band |

## Tokens — Typography

### Lora — Editorial serif, set light and tight · `--font-heading`
- **Substitute:** Lora is open-source (Google Fonts). Alternatives: Newsreader, Source Serif 4
- **Weights:** 400 (all headings; the variable system also defines `heading-main` = 300)
- **Sizes:** 24, 28, 32, 40, 52, 64, 88px
- **Line height:** 1.0 (88px) → ~1.06–1.15 for display, 1.17–1.21 for small heads
- **Letter spacing:** −3px (52/64px), −2px (40/88px), −1.5px (24/28px), −0.75px (32px)
- **Role:** Every heading, stat numbers, FAQ questions, footer column titles and footer links

### Inter Tight — Compact grotesque for reading and UI · `--font-body`
- **Substitute:** open-source (Google Fonts). Alternative: Inter
- **Weights:** 400 body, 500 "body-bold", buttons and tabs
- **Sizes:** 14, 16, 24px
- **Line height:** 20px / 24px / 28px
- **Letter spacing:** 0 (16/24px), +0.25px (14px)
- **Role:** Body copy, nav links, buttons, tabs, inputs, card descriptions

### Fragment Mono — Technical label voice · `--font-label`
- **Substitute:** open-source (Google Fonts). Alternatives: JetBrains Mono, IBM Plex Mono
- **Weights:** 500 requested (only the 400 face loads, so it renders at 400)
- **Sizes:** 12, 14px
- **Line height:** 12px / 16px
- **Letter spacing:** +0.75px
- **Transform:** uppercase
- **Role:** Section eyebrows ("OUR EXPERTISE", "TRUSTED IMPACT"), card overlines ("MEET AVENIR"), copyright line

### Raveo Display — Wordmark face · `--font-display`
- **Substitute:** Lora 500 or Fraunces (proprietary)
- **Weights:** 500
- **Role:** Only the oversized "Avenir™" wordmark in the hero. Not for UI text.

### Type Scale

| Role | Size | Line Height | Letter Spacing | Font / Weight | Token |
|------|------|-------------|----------------|---------------|-------|
| h0 | 88px | 88px | −2px | Lora 400 | `--text-h0` |
| h1 | 64px | 68px | −3px | Lora 400 | `--text-h1` |
| h2 (hero, section titles, stats) | 52px | 60px | −3px | Lora 400 | `--text-h2` |
| h3 (quotes, statements) | 40px | 44px | −2px | Lora 400 | `--text-h3` |
| h4 | 32px | 36px | −0.75px | Lora 400 | `--text-h4` |
| h5 (card titles, FAQ, footer heads) | 28px | 34px | −1.5px | Lora 400 | `--text-h5` |
| h6 (footer links) | 24px | 28px | −1.5px | Lora 400 | `--text-h6` |
| b1 (lead) | 24px | 28px | 0 | Inter Tight 400 | `--text-b1` |
| b2 (body) | 16px | 24px | 0 | Inter Tight 400/500 | `--text-b2` |
| b3 (small, nav) | 14px | 20px | +0.25px | Inter Tight 400 | `--text-b3` |
| button-1 | 16px | 20px | 0 | Inter Tight 500 | `--text-button-1` |
| button-2 (small, tabs) | 14px | 16px | 0 | Inter Tight 500 | `--text-button-2` |
| label-1 | 14px | 16px | +0.75px | Fragment Mono, uppercase | `--text-label-1` |
| label-2 | 12px | 12px | +0.75px | Fragment Mono, uppercase | `--text-label-2` |

## Tokens — Spacing & Shapes

**Base unit:** 4px (named scale from `hairline` 4px to `gigantic` 200px)

**Density:** generous

### Spacing Scale

| Name | Value | Token |
|------|-------|-------|
| hairline | 4px | `--spacing-hairline` |
| soft | 6px | `--spacing-soft` |
| minimal | 8px | `--spacing-minimal` |
| pico | 12px | `--spacing-pico` |
| nano | 16px | `--spacing-nano` |
| micro | 20px | `--spacing-micro` |
| tiny | 24px | `--spacing-tiny` |
| xx-small | 32px | `--spacing-xx-small` |
| xsmall | 40px | `--spacing-xsmall` |
| small | 48px | `--spacing-small` |
| medium | 64px | `--spacing-medium` |
| large | 80px | `--spacing-large` |
| extra-large | 120px | `--spacing-extra-large` |
| huge | 160px | `--spacing-huge` |
| gigantic | 200px | `--spacing-gigantic` |

### Section Padding

| Name | Value | Token |
|------|-------|-------|
| extra-small | 32px | `--section-padding-xs` |
| small | 80px | `--section-padding-sm` |
| medium | 120px | `--section-padding-md` (default on the homepage) |
| large | 160px | `--section-padding-lg` |
| extra-large | 200px | `--section-padding-xl` |

### Border Radius

| Name | Value | Token |
|------|-------|-------|
| line | 2px | `--radius-line` |
| button-circle | 6px | `--radius-button-circle` |
| default | 8px | `--radius-default` |
| medium | 12px | `--radius-medium` |
| large | 20px | `--radius-large` |
| circle | 50% | `--radius-circle` |
| full | 100vw | `--radius-full` |

| Element | Value |
|---------|-------|
| buttons | 8px |
| inputs | 8px |
| tags | 8px |
| nav bar | 8px |
| stat cards | 8px |
| content cards, glass panels, CTA band, hero frame | 12px |
| icon buttons (circle variant) | 6px |
| FAQ plus/minus strokes | 2px |

### Shadows

Shadows are rare. Elevation comes from glass blur and tint.

| Name | Value | Token |
|------|-------|-------|
| nav | `rgba(11,46,60,0.16) 0px 4px 10px 0px` | `--shadow-nav` |
| floating | `rgba(35,31,35,0.08) 0px 4px 80px 0px` | `--shadow-floating` |

### Blur

| Name | Value | Token |
|------|-------|-------|
| glass | `blur(32px)` | `--blur-glass` |
| nav overlay | `blur(8px)` | `--blur-overlay` |
| button | `blur(5px)` | `--blur-button` |

### Layout

- **Section gap:** 120px vertical padding per section (160px for the intro statement)
- **Card padding:** 24px
- **Element gap:** 16px grid gutter; 32px / 64px between content groups
- **Max content width:** 1800px (`container-large`); 1440px (medium) and 912px (small) also defined
- **Page padding:** 32px each side; 12-column grid

## Components

### Floating Navigation
**Role:** Global navigation

- position: sticky top, `.navbar` padding 16px 32px 0
- bar: background `{colors.canvas}` (#f7f6f5), border-radius 8px, height 68px, inset 32px from viewport edges
- shadow (scrolled / inverted state): `rgba(11,46,60,0.16) 0px 4px 10px 0px`
- scroll states: at the top of the page the bar is transparent and floats over the hero in light text. Once the body has scrolled 1.5%, `.is-inverted-nav` toggles on (ink text) and the `#f7f6f5` bar with its shadow fades in (opacity 0 → 1, scrubbed 0.8s). See **Motion → Nav Scroll State**.
- layout: links left (Home, Pages ▾, Blog ▾, Overview, Contact ▾) · logo centered · "Explore pages" tertiary + "Get Template" small primary right
- link: Inter Tight 14px/400/20px, +0.25px, color `#0b2e3c`
- menu-open overlay: `.nav_bg` fixed full-screen, `rgba(11,46,60,0.08)` + `backdrop-filter: blur(8px)`
- mobile: links become Lora 28px/34px/−1.5px rows with 8px vertical padding

### Primary Button (`.cta_primary`)
**Role:** Main CTA ("Get Template")

Built from layers: a link wrapper, an absolutely-positioned `.btn-bg` fill, and a `.button-inner` holding a hidden left-icon slot plus the label (`.button_text-mask` clips the label to its 20px line height).
- `.btn-bg`: background `{colors.ink}` (#0b2e3c), border 1px `rgba(247,246,245,0.08)`, radius 8px, `backdrop-filter: blur(5px)`, transition background-color .3s
- text: `#f7f6f5`, Inter Tight 16px/500/20px, transition color .3s
- inner padding: 12px 20px → height 44px (134px wide for "Get Template")
- hover: `.btn-bg` background `{colors.blue-wash}` (#b8cdd4), border transparent; text `#0b2e3c`
- hover icon: a 16px right arrow (→, 1.5px round stroke) slides in from the left (`x: −2rem → 0`) as its wrapper opens from 0 to auto width, so the button widens (134 → 158px) and pushes the label right. Timing is 0.635s `power2.inOut`, and on mouse-leave it plays in reverse with a flipped ease. See **Motion → Button Hover**.

### Primary Button — on Photography
**Role:** CTA over the hero video

- `.btn-bg`: background `#f7f6f5`, border 1px `rgba(11,46,60,0.08)`, blur 5px
- text: `#0b2e3c`
- hover: background `#b8cdd4` (verified live), text `#0b2e3c`, plus the same arrow slide-in as the Primary Button

### Secondary Button
**Role:** Lower-emphasis filled action

- `.btn-bg`: background `rgba(11,46,60,0.08)`, border 1px `rgba(11,46,60,0.08)`, radius 8px
- text: `#0b2e3c`
- hover: background `#b8cdd4`, border transparent

### Accent Button
**Role:** Highlight action (in the variable system, rarely used on the homepage)

- `.btn-bg`: background and border `#ffe96f`; text `#0b2e3c`; hover unchanged fill

### Small Button (`.cta_small`)
**Role:** Nav CTA and inline CTAs ("Get Template" in nav, "Get Started" in CTA band)

Same layers as Primary. Inter Tight 14px/500/16px, height 40px, inner gap 4px.

### Tertiary Link Button (`.cta_tertiary`)
**Role:** Text action paired with a primary ("Explore pages", "Request demo")

- Inter Tight 14–16px/500, color `#0b2e3c` (or `#f7f6f5` on photo), no fill or padding
- underline: `.cta_fill-line`, a 1px bar in the text color spanning the label width
- hover: color `rgba(11,46,60,0.88)` (transition color .3s), and the underline wipes out to the right (`x: 0 → 100%`, 0.4s linear) inside its overflow-hidden track. It wipes back in on leave.

### Glass Caption Panel (`.content_expertise`, `.hero_demo-link`, `.widget_search`)
**Role:** Text floating over photography

- background: `rgba(247,246,245,0.16)`
- backdrop-filter: `blur(32px)`
- border: none (panels) or 1px `rgba(247,246,245,0.16)` (hero demo link) / 1px `rgba(247,246,245,0.08)` (dropdown widget)
- border-radius: 12px (8px for the dropdown widget); padding 24px (12px for the compact hero link)
- content: 32px icon tile, Lora 28px title, Inter Tight 14–16px body in `#f7f6f5`

### Image Card (`.card_expertise`)
**Role:** Sticky stacked photo cards in the expertise section

Full-bleed photo, radius 12px, padding 24px, height 34rem, `position: sticky; top: 120px`, `overflow: hidden`, content aligned to the bottom with a Glass Caption Panel. Cards stack over each other as you scroll.

### Feature Card (`.card_feature`, `.card_feature-small`)
**Role:** Service / benefit tiles

- background: `rgba(11,46,60,0.04)`; no border; no shadow
- border-radius: 12px; padding: 24px
- title: Lora 28px/34px/−1.5px; body Inter Tight 16px/24px; icon 32–48px line art in ink
- hover (desktop only, `.card_feature`): the card flips to the dark theme by re-pointing its color variables (`tone-strong` → `#f7f6f5`, `background-base` → `#0b2e3c`). The text color crossfades over 0.35s `ease-out` while a full-bleed `.feature-image` photo fades in (opacity 0 → 1, 0.35s `sine.inOut`).

### Stat Card (`.card_stats`)
**Role:** Metrics on the dark impact band

- background: `rgba(247,246,245,0.06)` on `#0b2e3c`; radius 8px; padding 24px
- number: Lora 52px/60px/−3px `#f7f6f5`; label Inter Tight 16px/500 `#f7f6f5`

### Testimonial Card (`.card_partnership-testimonial`)
**Role:** Client quote

Background `#e4e1d8`, radius 12px, padding 24px. Avatar (circle) + name in Inter Tight 16px/500 + Fragment Mono 12px uppercase role.

### Stats Widget (`.widget_stats`)
**Role:** Small floating metric card overlaid on imagery ("Success story")

Background `#f7f6f5`, radius 12px, padding 24px 48px.

### Underline Tabs (`.link_tab`)
**Role:** Content switching (Planning / Strategy / Leadership / Operations; FAQ categories)

- Inter Tight 14px/500/16px; min-width 125px; padding 0 24px 16px; transparent fill
- default: color `rgba(11,46,60,0.64)`, border-bottom 1px `rgba(11,46,60,0.08)`
- current: color `#0b2e3c`, border-bottom color `rgba(11,46,60,0.64)`

### FAQ Accordion
**Role:** Q&A list

- question: Lora 28px/34px/−1.5px `#0b2e3c`; items separated by 32px gap
- toggle: plus built from two 16×1.5px bars in `#0b2e3c` with 2px radius. When open, the vertical bar rotates 90° onto the horizontal one to form a minus (0.3s).
- answer: Inter Tight 16px/24px, padding-top 16px. It expands from height 0 to auto over 0.3s, and every other open item snaps shut, so only one stays open at a time.
- row: 32px bottom padding, 1px `rgba(11,46,60,0.08)` bottom border, background-color transition .3s

### Input Field (`.text-field`)
**Role:** Newsletter / form input

- background: `{colors.depth}` (#e5e3e1); border 1px transparent (`rgba(11,46,60,0)`); radius 8px
- padding: 12px 16px; Inter Tight 16px/24px; height 50px
- placeholder: `rgba(11,46,60,0.48)`
- focus / focus-visible: border `rgba(11,46,60,0.32)`, text `#0b2e3c`, background unchanged

### CTA Band (`.master_cta`)
**Role:** Closing conversion block

Background `#b8cdd4`, radius 12px, padding 120px 32px, centered. Label-2 eyebrow, Lora 52px title, avatar + "Need assistance?" text, small dark Primary Button. Decorative halftone-stripe images (`.cta-decoration`) fill the left and right 3 columns.

### Footer
**Role:** Site map and newsletter

On the canvas (`#f7f6f5`), padding 80px 0 32px. Large "Reach out to us / hello@avenir.com" in Lora. Column titles in Lora 28px. Links in Lora 24px/28px/−1.5px, color `rgba(11,46,60,0.88)`. Social icons are 16px, color `rgba(11,46,60,0.64)` → `#0b2e3c` on hover (.4s). The copyright line is Fragment Mono 14px uppercase in `rgba(11,46,60,0.64)`.

### Cookie Card
**Role:** Consent notice

Background `#f7f6f5`, 1px `rgba(11,46,60,0.16)` border, radius 8px, padding 24px, shadow `rgba(35,31,35,0.08) 0px 4px 80px 0px`. It sits on a fixed full-viewport `rgba(11,46,60,0.16)` scrim.

## Motion

**Personality:** slow, editorial and scroll-led. Motion reads like turning the pages of a printed report. Elements fade in once (opacity only, no travel), statements brighten letter by letter as you scroll, and smooth scrolling slightly damps the wheel. Hover motion is small (an arrow slides in, siblings dim, a card flips to dark). Nothing bounces or overshoots, and no easing past `power4` is used.

**Engine:** Webflow Interactions IX3 (GSAP **3.15** + ScrollTrigger + SplitText) for timelines, legacy Webflow IX2 for the nav dropdowns and sliders, plain CSS transitions for color and background swaps, and **Lenis 1.2.3** for smooth scrolling. Values below come from the site's published interaction registry (`webflow.*.js`) and its inline scripts, and were checked live where noted.

**Source note:** IX3 stores easing as a numeric index. Decoded with the bundle's own table: `0` none · `2` power1.out · `3` power1.inOut · `4` power2.in · `5` power2.out · `6` power2.inOut · `8` power3.out · `11` power4.out · `30` sine.inOut. When an action has no `duration`, IX3 uses **0.5s** (`DEFAULTS.DURATION`). When it has no `ease`, GSAP's default **power1.out** applies.

### Tokens — Duration

| Name | Value | Token | Used for |
|------|-------|-------|----------|
| instant | 0s | `--duration-instant` | `set` steps: display toggles, class swaps, FAQ siblings snapping shut |
| fast | 0.2s | `--duration-fast` | Tooltip fade, sales-card lift (`transform .2s`) |
| quick | 0.25s | `--duration-quick` | Card sibling dim, dropdown content fade-in |
| base | 0.3s | `--duration-base` | Button color & fill (`.3s`), FAQ expand, dropdown chevron, popup fade |
| medium | 0.4s | `--duration-medium` | Sibling dim on links, underline wipe, cookie dismiss, scrub char tween, social icon color (`.4s`) |
| default | 0.5s | `--duration-default` | IX3 default for split-text reveals; slider transition (500ms); dropdown panel height |
| slow | 0.6s | `--duration-slow` | Section fade-ins (`opacity-01/02/03`), dropdown overlay |
| button | 0.635s | `--duration-button` | Button arrow slide-in |
| reveal | 0.75s | `--duration-reveal` | Inline headline images opening, cookie banner fade-in |
| preloader | 1.5s | `--duration-preloader` | Preloader logo fill |
| count | 2s / 2.25s | `--duration-count` | Count-up number / blur clear |
| marquee | 20–25s | `--duration-marquee` | Logo marquee loop (linear, infinite) |

### Tokens — Easing

GSAP names are what the site uses. The CSS `cubic-bezier` values are the standard Penner equivalents, for use outside GSAP; they are approximations, not values read from the site.

| Name | GSAP | CSS equivalent | Token | Used for |
|------|------|----------------|-------|----------|
| linear | `none` | `linear` | `--ease-linear` | Opacity dims, underline wipe, marquees, parallax, scroll scrubs |
| out (default) | `power1.out` | `cubic-bezier(0.25, 0.46, 0.45, 0.94)` | `--ease-out` | Fade-ins, split-text reveals, FAQ, inline images, cookie banner |
| in-out-soft | `power1.inOut` | `cubic-bezier(0.455, 0.03, 0.515, 0.955)` | `--ease-in-out-soft` | Sales menu slide-up |
| in-strong | `power2.in` | `cubic-bezier(0.55, 0.055, 0.675, 0.19)` | `--ease-in-strong` | Preloader fill (accelerates into the exit) |
| out-strong | `power2.out` | `cubic-bezier(0.215, 0.61, 0.355, 1)` | `--ease-out-strong` | Count-up, media zoom, CTA text slide |
| in-out | `power2.inOut` | `cubic-bezier(0.645, 0.045, 0.355, 1)` | `--ease-in-out` | Button arrow slide-in |
| out-expo-ish | `power4.out` | `cubic-bezier(0.23, 1, 0.32, 1)` | `--ease-out-quint` | Popup entrance |
| sine | `sine.inOut` | `cubic-bezier(0.445, 0.05, 0.55, 0.95)` | `--ease-sine` | Feature-card image crossfade, circle button |
| circ-out (IX2) | `outCirc` | `cubic-bezier(0.075, 0.82, 0.165, 1)` | `--ease-out-circ` | Dropdown panel height, mobile accordion |
| css-ease | — | `ease` | — | All CSS transitions without an explicit curve (button fill/color, slider) |

### Tokens — Stagger

| Name | Value | Token | Used for |
|------|-------|-------|----------|
| char-scrub | 0.01s | `--stagger-char` | Character-by-character brightening on scroll |
| word | 0.05s | `--stagger-word` | Heading word reveals |
| line | 0.1s | `--stagger-line` | Paragraph line reveals and numeric character reveals |
| image | 0.2s | `--stagger-image` | Inline headline images opening one after another |

### Smooth Scroll (Lenis)

```js
new Lenis({ lerp: 0.1, wheelMultiplier: 0.7, gestureOrientation: "vertical", normalizeWheel: false, smoothTouch: false });
```
The wheel is slowed to 70% and interpolated (lerp 0.1), which gives the page its heavy, unhurried feel. Touch scrolling stays native.

### Motion Patterns

#### Preloader — on load
Fixed full-screen panel in `#0b2e3c` (z-index 999999) with the striped circle logo centered. A 72%-opacity ink overlay (`.animation_preloader`) covering the logo shrinks from 100% to 0% height over **1.5s** (`power2.in`, starting at 0.3s), so the white stripes appear to fill in. The panel then fades out (**0.4s** at 1.8s) and is removed at **2.2s**. Total is about 2.2s before content shows.

#### Fade-in on Enter — scroll into view, plays once
Blocks marked `animation="opacity-01|02|03"` go from opacity 0 to 1 over **0.6s** (`power1.out`) when their top crosses the bottom of the viewport. The delay steps up per tier: `01` at 0.3s (hero headline), `02` at 0.4s (hero footer, section intro columns), `03` at 0.5s (right-hand columns, tabs). This gives a gentle left-to-right reading order. There's no y-offset, only opacity.

#### Scroll-Scrubbed Character Reveal — `animation="scrub"`
SplitText splits the statement into characters. Each one goes from **48% to 100%** opacity (0.4s, linear, 0.01s stagger), scrubbed to scroll position (scrub 0.8) from "top bottom" to "bottom center". The text brightens as you read down. Used on the impact statement (dark band) and the video-testimonial quote, which are the two largest Lora statements. *Verified live.*

#### Masked Split-Text Reveal — services/other pages
Text slides up from below a mask (`y: −105% → 0`, `mask` = the split unit). Headings split by **words** (0.05s stagger, starts at 0.2s), paragraphs by **lines** (0.1s stagger, at 0.4s), numbers by **chars** (0.1s stagger, at 0s). Duration is the 0.5s default with `power1.out`. Defined site-wide; not used on the homepage.

#### Inline-Image Headline — `.heading_with-images`
Small photos sit inside the Lora intro statement ("Strategic guidance across [img] business operations, [img] …"). Each `.wrap_text-image` opens from **0 to 96px** wide (0.75s, `power1.out`, 0.2s stagger, starting at 0.5s) once the heading enters, pushing the words apart. *Verified live.*

#### Nav Scroll State
After 1.5% of page scroll, the nav toggles `.is-inverted-nav` (ink text) and the `#f7f6f5` bar with `0 4px 10px rgba(11,46,60,.16)` fades in, scrubbed (0.8) to the scroll position. Scrolling back to the top reverses it, and the nav becomes transparent over the hero again. *Verified live: links `#f7f6f5` with bar opacity 0 at top → `#0b2e3c` with bar opacity 1 after scrolling → reverted on return.*

#### Nav Dropdown — desktop (IX2)
Open: chevron rotates 0 → 180° (0.3s easeInOut). The full-screen overlay (`rgba(11,46,60,0.08)` + `blur(8px)`) fades in (0.6s ease). The panel grows 0 → 100% height (0.5s `outCirc`, 0.3s delay), then its links fade in (0.25s, 0.6s delay). Close runs faster: chevron back 0.3s, links out 0.1s, panel collapses 0.2s, overlay out 0.1s. Opening is about 0.85s and closing about 0.4s.

#### Sibling Dim — footer links & dropdown links (desktop)
Hovering one link fades its **siblings** to 50% opacity (0.4s, linear). Mouse-leave restores them at 2× speed. The hovered link stays at full ink, so focus comes from subtraction instead of highlight.

#### Button Hover — `[button]` (19 instances)
- fill: `#0b2e3c` → `#b8cdd4`, text → ink (CSS, 0.3s)
- arrow: a 16px → icon slides from `x: −2rem` to 0 while its wrapper grows 0 → auto, so the button widens by 24px (0.635s `power2.inOut`)
- tertiary underline: wipes out to the right (`x: 0 → 100%`, 0.4s linear)
- leave: `reverseFlipEase` (plays backward with the ease mirrored, so the exit decelerates as softly as the entry)
*Verified live: 134 → 158px wide, fill `rgb(184,205,212)`.*

#### Feature Card Theme Flip — `.card_feature` hover (desktop)
The card swaps its color variables to the dark theme. Text crossfades to `#f7f6f5` (0.35s `ease-out`) while a background photo fades in (0.35s `sine.inOut`). Leave reverses with a flipped ease.

#### FAQ Accordion — click
The vertical stroke rotates 90° to form a minus (0.3s). The answer expands from height 0 to auto (0.3s `power1.out`). Every other item snaps closed instantly, so only one is open at a time.

#### Sticky Card Stack — CSS only
The left copy column and each `.card_expertise` use `position: sticky; top: 120px`. Each 34rem image card slides up over the previous one as you scroll. There's no JS, just stacking order.

#### Logo Marquee — loop
The client-logo row translates `x: −100% → 0` over **25s**, linear, infinite (left-moving variant 0 → −100%; footer marquee 20s). The ends fade into the ink band with `linear-gradient(90deg, #0b2e3c, transparent)`.

#### Background Video
Eight `<video>` backgrounds autoplay, muted and looped (hero, menu, testimonial, covers). The hero video sits under a `lighten`-blend teal layer and black scrims.

#### Cookie Banner
Appears 1s after load (display flex, opacity 0 → 1 over 0.75s `power1.out`). Accept fades it out over 0.4s, then removes it.

#### Other Defined Patterns (not on the homepage)
- **Count-up** `[count-up]`: ScrollTrigger "top 80%", once. The number tweens 0 → target (2s `power2.out`, snapped to integers, locale-formatted) while `filter: blur(6px) → 0` runs over 2.25s.
- **Parallax image** `[parallax-image]`: the inner image moves `y: −25% → 0%` across the element's full pass through the viewport (scrub 0.9, linear).
- **Media zoom** `[cms-item]` hover: image scales to 1.1 (0.4s `power2.out`).
- **Popup**: `y: 48px → 0` with fade (0.3s, `power4.out` autoAlpha); closes in 0.4s.
- **Tooltip**: `y: −25px → −15px` (0.3s) with opacity 0 → 1 (0.2s).
- **Sales card**: `translateY(-4px)` on hover (CSS 0.2s); siblings dim to 50% (0.25s).
- **Slider** (Webflow): `slide` animation, 500ms `ease`, no autoplay, infinite. Active slide image scales 1.1 (0.5s), inactive cards drop to 60% / 48% opacity (0.3s).
- **Rotating badge**: a single element rotates 360° every 10s, linear, infinite.

### Responsive & Accessibility

- **Hover motion is desktop-only.** Every hover interaction (buttons with circles, cards, link dimming, dropdown links) is set to `dont-animate` on the medium, small and tiny breakpoints. Touch devices get the static end state through CSS (fill/color swaps still work).
- **Gap: no reduced-motion support.** The site has no `prefers-reduced-motion` rules and no checks in its interaction setup. Lenis, the preloader, scrub reveals and marquees all run regardless. When implementing, gate them:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```
```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
if (!reduce) { /* init Lenis, preloader, scrub + marquee timelines */ }
```

## Surfaces

| Level | Name | Value | Purpose |
|-------|------|-------|---------|
| 0 | Canvas | `#f7f6f5` | Base page, nav bar, footer |
| 1 | Ink Tint | `rgba(11,46,60,0.04)` | Feature cards, tinted partnership section |
| 2 | Depth | `#e5e3e1` | Inputs (recessed) |
| 3 | Glass | `rgba(247,246,245,0.16)` + `blur(32px)` | Captions and widgets over photography |
| 4 | Ink Band | `#0b2e3c` | Full-bleed impact / statistics section |

## Do's and Don'ts

### Do
- Use `#0b2e3c` with the alpha ladder (88/64/48/32/16/8/4) for every gray. Text hierarchy, borders and fills are all opacities of the one ink.
- Set headlines in Lora 400 with negative tracking that scales with size (−3px at 52–64px, −2px at 40px, −1.5px at 24–28px). The tight serif is the brand's voice.
- Mark sections with a Fragment Mono 12–14px uppercase eyebrow at +0.75px tracking before the Lora headline.
- Put text over photography on glass: `rgba(247,246,245,0.16)` with `backdrop-filter: blur(32px)` and 12px radius.
- Use `#b8cdd4` as the hover fill for filled buttons. It's the system's one interaction color, and it reappears as the CTA band background.
- Separate cards from the canvas with a 4% ink tint (`rgba(11,46,60,0.04)`) instead of borders or shadows.
- Keep controls at 8px radius and content cards at 12px. The hero frame uses 12px inside an 8px inset.
- Give sections 120px of vertical padding and use the named spacing scale (24px card padding, 32/64px group gaps).
- Reveal content with opacity only (0 → 1, 0.6s `power1.out`), stepping the delay 0.3 / 0.4 / 0.5s across columns. Play it once and don't reverse on scroll-up.
- Scrub the largest Lora statements from 48% to 100% opacity per character, tied to scroll position, so reading speed drives the reveal.
- Use `power2.inOut` at 0.635s for the button arrow and `reverseFlipEase` (mirrored exit) so hover-out feels as soft as hover-in.

### Don't
- Don't use pure black or neutral grays for text. `#000` appears only inside photo scrims.
- Don't bold Lora headlines. Weight stays 400; emphasis comes from size and tracking.
- Don't use Fragment Mono for sentences or buttons. It's for short uppercase labels only.
- Don't add drop shadows to cards. The only shadows are the nav (`0 4px 10px` at 16% ink) and floating notices (`0 4px 80px` at 8%).
- Don't apply the pastel washes (`#b8cdd4`, `#e4e1d8`, `#d7e5a6`, `#e6cfe1`) as text colors. They're large-area fills with ink text on top.
- Don't use the yellow `#ffe96f` as a general highlight. It's reserved for the accent button variant.
- Don't put white glass panels on the light canvas. `rgba(247,246,245,0.16)` only reads over photography or `#0b2e3c`.
- Don't use pill shapes. The `100vw` radius exists but buttons and tags stay 8px rectangles.
- Don't use `back`, `elastic` or `bounce` eases, or scale-up hover effects on buttons. The strongest curve in use is `power4.out` (popups only), and buttons never scale.
- Don't slide sections in with large y-offsets. Entrance motion is opacity-only, and vertical movement is reserved for masked split-text (`y: −105%`) inside its own clip.
- Don't run hover timelines on touch breakpoints. The site disables all hover interactions below desktop.
- Don't ship without a `prefers-reduced-motion` fallback. The source template has none, so add one for the preloader, Lenis, scrubs and marquees.

## Imagery

Photography is the main visual material: cinematic, desaturated, cool-toned office and boardroom scenes with shallow depth of field, often shot from above or through glass. The hero is a full-bleed looping video with a teal `lighten` blend (`rgba(11,46,60,0.2)`), so the blacks shift toward the ink color, plus left and bottom black scrims for legibility. Photos sit in 12px-radius frames with glass captions anchored to the bottom. Supporting graphics are monochrome ink line icons (1.5px stroke, 16–48px) and halftone/stripe abstractions (a striped circle mark, horizontal-line fields on the CTA band). Client logos appear as a muted single-color marquee on the dark band. There are no illustrations, no gradients-as-decoration and no bright color in imagery.

## Layout

A 12-column grid with a 16px gutter inside a 1800px max container and 32px page padding. The hero is a near-full-viewport video frame inset 8px from the edges with 12px corners. A floating 8px-radius nav bar sits on top of it, with headline and CTAs bottom-left and a giant wordmark bottom-right. After it comes a centered Lora statement section with 160px padding, then a horizontal feature slider, then the signature split: left column copy (sticky) beside a stack of sticky 12px image cards that overlap as you scroll. A full-bleed `#0b2e3c` impact band carries stats and a logo marquee. The page then returns to the canvas for a video testimonial, two-column feature/services blocks with underline tabs, a tinted partnerships section with mixed testimonial cards, a two-column FAQ, the `#b8cdd4` CTA band, and a large editorial footer. Rhythm is slow and generous: 120px per section, wide line lengths for statements, and few elements per screen.

## Agent Prompt Guide

Quick Color Reference:
text: #0b2e3c
secondary text: rgba(11,46,60,0.64)
background: #f7f6f5
card fill: rgba(11,46,60,0.04)
border: rgba(11,46,60,0.08)
primary action: #0b2e3c (filled) → hover #b8cdd4
accent band: #b8cdd4

Example Component Prompts:
1. Create a section header: eyebrow "OUR EXPERTISE" in Fragment Mono 14px/16px, uppercase, +0.75px, color #0b2e3c; 16px below it a Lora 52px/60px heading at weight 400 with −3px letter-spacing reading "Simplify complexity and move with clarity."; then Inter Tight 16px/24px body in #0b2e3c, max-width 448px.
2. Create a photo card with glass caption: 12px radius, full-bleed image, 24px padding, content aligned bottom. Caption panel: rgba(247,246,245,0.16) background, backdrop-filter blur(32px), 12px radius, 24px padding, a 32px icon tile, title "Smarter Decisions" in Lora 28px/34px −1.5px #f7f6f5, body 14px Inter Tight in rgba(247,246,245,0.88).
3. Create a primary button: 44px tall, 12px 20px padding, 8px radius, background #0b2e3c with 1px rgba(247,246,245,0.08) border and backdrop-filter blur(5px), label "Get Template" in Inter Tight 16px/500 #f7f6f5. On hover transition background to #b8cdd4 and text to #0b2e3c over 0.3s, and slide a 16px → arrow (1.5px stroke) in from x −2rem while its wrapper opens from 0 width (0.635s cubic-bezier(0.645,0.045,0.355,1)), widening the button by 24px. Pair it with a text link "Explore pages" (14px/500) whose 1px underline wipes out to the right on hover (0.4s linear).
4. Create a scroll-scrubbed statement: a Lora 40px/44px −2px quote split into characters, each starting at opacity 0.48. Drive per-character opacity to 1 with GSAP ScrollTrigger (`scrub: 0.8`, start "top bottom", end "bottom center", stagger 0.01, ease none), and wrap the page in Lenis (`lerp: 0.1, wheelMultiplier: 0.7`). Skip both when `prefers-reduced-motion: reduce`.

## Similar Brands

- **McKinsey.com** — Editorial serif headlines, restrained navy ink, consultancy photography.
- **Linear (marketing)** — Single-ink opacity ladders and glassy overlays, though on a dark canvas.
- **Pitch.com** — Warm off-white canvas, soft pastel blocks, generous section rhythm.
- **Mercury** — Tight serif display paired with a neutral grotesque and muted, premium palette.
- **Arc / The Browser Company** — Frosted-glass UI over imagery and pastel washes as accents.

## Quick Start

### CSS Custom Properties

```css
:root {
  /* Colors — Base */
  --color-canvas: #f7f6f5;
  --color-lift: #ffffff;
  --color-depth: #e5e3e1;
  --color-ink: #0b2e3c;
  --color-ink-deep: #08232f;
  --color-lift-dark: #36232b;

  /* Colors — Ink ladder */
  --color-ink-88: #0b2e3ce0;
  --color-ink-64: #0b2e3ca3;
  --color-ink-48: #0b2e3c7a;
  --color-ink-32: #0b2e3c52;
  --color-ink-16: #0b2e3c29;
  --color-ink-8: #0b2e3c14;
  --color-ink-4: #0b2e3c0a;

  /* Colors — Light ladder */
  --color-light-88: #f7f6f5e0;
  --color-light-64: #f7f6f5a3;
  --color-light-16: #f7f6f529;
  --color-light-8: #f7f6f514;
  --color-light-6: #f7f6f50f;

  /* Colors — Washes & accents */
  --color-blue-wash: #b8cdd4;
  --color-stone-wash: #e4e1d8;
  --color-lime-wash: #d7e5a6;
  --color-mauve-wash: #e6cfe1;
  --color-accent: #ffe96f;
  --color-accent-2: #f2c94c;

  /* Colors — Semantic */
  --color-success: #6fbf8a;
  --color-warning: #c9a24d;
  --color-error: #d16c6c;

  /* Gradients & overlays */
  --overlay-hero-lighten: rgba(11, 46, 60, 0.2); /* mix-blend-mode: lighten */
  --gradient-scrim-side: linear-gradient(90deg, #000, rgba(0, 0, 0, 0) 50%);
  --gradient-scrim-bottom: linear-gradient(rgba(0, 0, 0, 0) 50%, #000);
  --gradient-ink-fade: linear-gradient(90deg, #0b2e3c, rgba(11, 46, 60, 0));

  /* Typography — Font Families */
  --font-heading: 'Lora', 'Newsreader', Georgia, serif;
  --font-body: 'Inter Tight', 'Inter', system-ui, -apple-system, sans-serif;
  --font-label: 'Fragment Mono', 'JetBrains Mono', ui-monospace, monospace;
  --font-display: 'Raveo Display', 'Lora', Georgia, serif;

  /* Typography — Scale */
  --text-h0: 88px;  --leading-h0: 88px;  --tracking-h0: -2px;
  --text-h1: 64px;  --leading-h1: 68px;  --tracking-h1: -3px;
  --text-h2: 52px;  --leading-h2: 60px;  --tracking-h2: -3px;
  --text-h3: 40px;  --leading-h3: 44px;  --tracking-h3: -2px;
  --text-h4: 32px;  --leading-h4: 36px;  --tracking-h4: -0.75px;
  --text-h5: 28px;  --leading-h5: 34px;  --tracking-h5: -1.5px;
  --text-h6: 24px;  --leading-h6: 28px;  --tracking-h6: -1.5px;
  --text-b1: 24px;  --leading-b1: 28px;  --tracking-b1: 0px;
  --text-b2: 16px;  --leading-b2: 24px;  --tracking-b2: 0px;
  --text-b3: 14px;  --leading-b3: 20px;  --tracking-b3: 0.25px;
  --text-button-1: 16px; --leading-button-1: 20px;
  --text-button-2: 14px; --leading-button-2: 16px;
  --text-label-1: 14px;  --leading-label-1: 16px; --tracking-label-1: 0.75px;
  --text-label-2: 12px;  --leading-label-2: 12px; --tracking-label-2: 0.75px;

  /* Typography — Weights */
  --font-weight-light: 300;
  --font-weight-regular: 400;
  --font-weight-medium: 500;

  /* Spacing */
  --spacing-hairline: 4px;
  --spacing-soft: 6px;
  --spacing-minimal: 8px;
  --spacing-pico: 12px;
  --spacing-nano: 16px;
  --spacing-micro: 20px;
  --spacing-tiny: 24px;
  --spacing-xx-small: 32px;
  --spacing-xsmall: 40px;
  --spacing-small: 48px;
  --spacing-medium: 64px;
  --spacing-large: 80px;
  --spacing-extra-large: 120px;
  --spacing-huge: 160px;
  --spacing-gigantic: 200px;

  /* Layout */
  --section-padding-xs: 32px;
  --section-padding-sm: 80px;
  --section-padding-md: 120px;
  --section-padding-lg: 160px;
  --section-padding-xl: 200px;
  --container-large: 1800px;
  --container-medium: 1440px;
  --container-small: 912px;
  --grid-gutter: 16px;
  --page-padding: 32px;

  /* Border Radius */
  --radius-line: 2px;
  --radius-button-circle: 6px;
  --radius-default: 8px;
  --radius-medium: 12px;
  --radius-large: 20px;
  --radius-circle: 50%;
  --radius-full: 100vw;

  /* Shadows */
  --shadow-nav: rgba(11, 46, 60, 0.16) 0px 4px 10px 0px;
  --shadow-floating: rgba(35, 31, 35, 0.08) 0px 4px 80px 0px;

  /* Blur */
  --blur-glass: blur(32px);
  --blur-overlay: blur(8px);
  --blur-button: blur(5px);

  /* Motion — Duration */
  --duration-instant: 0s;
  --duration-fast: 0.2s;
  --duration-quick: 0.25s;
  --duration-base: 0.3s;
  --duration-medium: 0.4s;
  --duration-default: 0.5s;
  --duration-slow: 0.6s;
  --duration-button: 0.635s;
  --duration-reveal: 0.75s;
  --duration-preloader: 1.5s;
  --duration-count: 2s;
  --duration-marquee: 25s;

  /* Motion — Easing (CSS equivalents of the GSAP eases in use) */
  --ease-linear: linear;
  --ease-out: cubic-bezier(0.25, 0.46, 0.45, 0.94);          /* power1.out — default */
  --ease-in-out-soft: cubic-bezier(0.455, 0.03, 0.515, 0.955); /* power1.inOut */
  --ease-in-strong: cubic-bezier(0.55, 0.055, 0.675, 0.19);   /* power2.in */
  --ease-out-strong: cubic-bezier(0.215, 0.61, 0.355, 1);    /* power2.out */
  --ease-in-out: cubic-bezier(0.645, 0.045, 0.355, 1);       /* power2.inOut — button arrow */
  --ease-out-quint: cubic-bezier(0.23, 1, 0.32, 1);          /* power4.out — popup */
  --ease-sine: cubic-bezier(0.445, 0.05, 0.55, 0.95);        /* sine.inOut */
  --ease-out-circ: cubic-bezier(0.075, 0.82, 0.165, 1);      /* IX2 outCirc — dropdown */

  /* Motion — Stagger */
  --stagger-char: 0.01s;
  --stagger-word: 0.05s;
  --stagger-line: 0.1s;
  --stagger-image: 0.2s;

  /* Motion — Values */
  --reveal-scrub-from-opacity: 0.48;
  --dim-sibling-opacity: 0.5;
  --button-icon-offset: -2rem;
  --inline-image-width: 96px;

  /* Surfaces */
  --surface-canvas: #f7f6f5;
  --surface-tint: rgba(11, 46, 60, 0.04);
  --surface-depth: #e5e3e1;
  --surface-glass: rgba(247, 246, 245, 0.16);
  --surface-band: #0b2e3c;
}
```

### Tailwind v4

```css
@theme {
  /* Colors */
  --color-canvas: #f7f6f5;
  --color-lift: #ffffff;
  --color-depth: #e5e3e1;
  --color-ink: #0b2e3c;
  --color-ink-deep: #08232f;
  --color-ink-88: #0b2e3ce0;
  --color-ink-64: #0b2e3ca3;
  --color-ink-48: #0b2e3c7a;
  --color-ink-32: #0b2e3c52;
  --color-ink-16: #0b2e3c29;
  --color-ink-8: #0b2e3c14;
  --color-ink-4: #0b2e3c0a;
  --color-light-16: #f7f6f529;
  --color-light-8: #f7f6f514;
  --color-blue-wash: #b8cdd4;
  --color-stone-wash: #e4e1d8;
  --color-lime-wash: #d7e5a6;
  --color-mauve-wash: #e6cfe1;
  --color-accent: #ffe96f;
  --color-success: #6fbf8a;
  --color-warning: #c9a24d;
  --color-error: #d16c6c;

  /* Typography */
  --font-heading: 'Lora', 'Newsreader', Georgia, serif;
  --font-body: 'Inter Tight', 'Inter', system-ui, sans-serif;
  --font-label: 'Fragment Mono', 'JetBrains Mono', ui-monospace, monospace;
  --text-h0: 88px;
  --text-h1: 64px;
  --text-h2: 52px;
  --text-h3: 40px;
  --text-h4: 32px;
  --text-h5: 28px;
  --text-h6: 24px;
  --text-b1: 24px;
  --text-b2: 16px;
  --text-b3: 14px;
  --text-label-2: 12px;

  /* Spacing */
  --spacing-hairline: 4px;
  --spacing-minimal: 8px;
  --spacing-pico: 12px;
  --spacing-nano: 16px;
  --spacing-micro: 20px;
  --spacing-tiny: 24px;
  --spacing-xx-small: 32px;
  --spacing-small: 48px;
  --spacing-medium: 64px;
  --spacing-large: 80px;
  --spacing-extra-large: 120px;
  --spacing-huge: 160px;

  /* Border Radius */
  --radius-line: 2px;
  --radius-default: 8px;
  --radius-medium: 12px;
  --radius-large: 20px;

  /* Shadows */
  --shadow-nav: rgba(11, 46, 60, 0.16) 0px 4px 10px 0px;
  --shadow-floating: rgba(35, 31, 35, 0.08) 0px 4px 80px 0px;

  /* Motion */
  --ease-out: cubic-bezier(0.25, 0.46, 0.45, 0.94);
  --ease-out-strong: cubic-bezier(0.215, 0.61, 0.355, 1);
  --ease-in-out: cubic-bezier(0.645, 0.045, 0.355, 1);
  --ease-sine: cubic-bezier(0.445, 0.05, 0.55, 0.95);
  --ease-out-circ: cubic-bezier(0.075, 0.82, 0.165, 1);
  --animate-marquee: marquee 25s linear infinite;
  --animate-fade-in: fade-in 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94) both;

  @keyframes marquee { from { transform: translateX(-100%); } to { transform: translateX(0); } }
  @keyframes fade-in { from { opacity: 0; } to { opacity: 1; } }
}
```
