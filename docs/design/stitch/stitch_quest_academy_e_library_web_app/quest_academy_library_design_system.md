---
name: "Quest Academy Library"
description: "Flat, scholarly, RTL-first design system for the private theological e-library of Quest Academy in Persian and Arabic."
---

## Overview

Quest Academy Library is a quiet, scholarly working application for theological study, opened from Quest Academy Learn. It serves learners in Persian (`fa`) and Arabic (`ar`), both right-to-left (`dir="rtl"`), with original-script titles, author names, and book passages preserved intact.

The visual language is **Minimalism / Utilitarian Editorial**: crisp white panels on a cool pale ground, 1px hairline dividers, generous line-height for sustained reading, and zero decorative clutter.

### Do's and Don'ts

- **Do** set `dir="rtl"` on `<html>` for both Persian and Arabic screens, and use logical CSS properties (`ps-*`, `pe-*`, `ms-*`, `me-*`, `text-start`, `text-end`).
- **Do** isolate mixed-script titles, author names, and English category names with `<bdi>` or `dir="auto"` so bidirectional text renders cleanly.
- **Do** render book lists, search results, favorites, and recent items as **rows**, never as card grids.
- **Do** use Brand Blue (`#003889`) **only** on the primary action button and the active header navigation link.
- **Don't** use any drop shadows, box shadows, gradients, blurs, mascots, chat bubbles, robot icons, or sparkles anywhere in the UI.
- **Don't** merge the library-wide librarian search with the in-book reading question assistant.

## Colors

The palette is strictly light-mode, anchored by Quest Academy's institutional blue (`#003889`) reserved exclusively for the primary button and the active header link. All other surfaces rely on neutral contrast and 1px hairline borders.

```yaml
colors:
  primary: "#003889"
  on-primary: "#FFFFFF"
  surface: "#F5F7FB"
  on-surface: "#17263E"
  surface-container: "#FFFFFF"
  on-surface-container: "#17263E"
  on-surface-variant: "#475569"
  surface-muted: "#EDF1F7"
  on-surface-muted: "#17263E"
  outline: "#DCE3EE"
  outline-strong: "#64748B"
  danger: "#B91C1C"
  on-danger: "#FFFFFF"
```

## Typography

Two Google Fonts serve the bilingual RTL interface: **Vazirmatn** for Persian (`fa`) UI and reading, and **Noto Naskh Arabic** for Arabic (`ar`) UI and Arabic theological passages. Every text element pairs one `font-*` family token with one `text-*` scale token.

```yaml
typography:
  headline-lg:
    fontFamily: "Vazirmatn"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 38px
    letterSpacing: 0px
  headline-md:
    fontFamily: "Vazirmatn"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: 0px
  title-md:
    fontFamily: "Vazirmatn"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Vazirmatn"
    fontSize: 17px
    fontWeight: 400
    lineHeight: 30px
    letterSpacing: 0px
  body-md:
    fontFamily: "Vazirmatn"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Vazirmatn"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Vazirmatn"
    fontSize: 15px
    fontWeight: 500
    lineHeight: 22px
    letterSpacing: 0px
  label-sm:
    fontFamily: "Vazirmatn"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0px
  arabic-headline:
    fontFamily: "Noto Naskh Arabic"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 40px
    letterSpacing: 0px
  arabic-title:
    fontFamily: "Noto Naskh Arabic"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 34px
    letterSpacing: 0px
  arabic-lg:
    fontFamily: "Noto Naskh Arabic"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 32px
    letterSpacing: 0px
  arabic-md:
    fontFamily: "Noto Naskh Arabic"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: 0px
  arabic-sm:
    fontFamily: "Noto Naskh Arabic"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  arabic-label:
    fontFamily: "Noto Naskh Arabic"
    fontSize: 15px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0px
```

## Layout & Spacing

Desktop screens are designed for `1440px` width with a `1200px` max-width centered content container (`px-6`). Mobile screens are designed for `390px` width with single-column stacking and `px-4` horizontal padding. Reading views split into a primary reading column and a start-side study panel (`notes`, `review`, `book question`) on desktop, stacking vertically on mobile with collapsible study sections.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 40px
  page-margin: 24px
```

## Elevation & Depth

All surfaces are **strictly flat**. Hierarchy is communicated solely through surface contrast (`#FFFFFF` panels over `#F5F7FB` ground) and `1px` hairline borders (`#DCE3EE`). Zero shadows (`shadow-none`) and zero gradients are permitted.

## Shapes

Restrained, utilitarian corner radii keep the scholarly tone intact without feeling harsh or overly rounded.

```yaml
rounded:
  none: 0px
  sm: 4px
  DEFAULT: 6px
  md: 8px
  lg: 10px
  full: 9999px
```

## Motion & Micro-interaction

State transitions are instant and quiet: subtle border-color and background-color shifts on hover/focus without scale bounces or decorative animations.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  panel-toggle:
    duration: 180ms
    delay: 0ms
    timingFunction: ease-out
```

## Voice & Content Strategy

Copy is direct, plain-spoken, and academic without marketing fluff.

- **Bilingual rule:** UI chrome switches between Persian (`fa`) and Arabic (`ar`). Book titles, author names, and quoted passages remain in their original language and script. The six subject categories always remain in English.
- **Empty states:** State the absence plainly and offer one concrete next action (e.g., `پاک کردن فیلترها` or `رفتن به جستجو`).
- **Reading assistant:** Answers strictly from the open book, never mentions other books, and states `در این کتاب پاسخی پیدا نشد` when the text does not contain the answer.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Chip** → `@components/chip.html` — `chip-action`, `chip-input`, `chip-with-icon`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
- **List** → `@components/list.html` — `list-single`, `list-two-line`, `list-leading-icon`, `list-trailing-action`, `list-interactive`, `list-interactive-2`
- **Table** → `@components/table.html` — `table-standard`, `table-interactive`, `table-selectable`
