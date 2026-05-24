# Research: sources/graphics/mesa/docs/mesa3d_theme/static/chevron-up.svg

Source group: `group-020604-722e169827c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/docs/mesa3d_theme/static/chevron-up.svg`
- Purpose: Small chevron icon used for collapsible menu state indication.
- Important symbols/configuration: Single `<path>` shape; `@media (prefers-color-scheme: dark)` sets `fill: white` for dark mode.
- Dependencies: Referenced by CSS via `background-image: url('chevron-up.svg')` in `menu.css`.
- Integration role: Visual affordance for expanded/collapsed sidebar captions.
- Risks: Icon color relies on media query and default fill behavior; if parent CSS forces fill/styling unexpectedly, visibility may degrade.
- Study notes: Size is `10x16` with `viewBox 0 0 10 16`, so CSS scaling drives final rendered size.

## `sources/graphics/mesa/docs/mesa3d_theme/static/link.svg`
- Purpose: Link-chain icon for section header permalinks.
- Important symbols/configuration: SVG uses stroke-based drawing (`stroke="#000"`, `stroke-width="2"`), dark-mode media query switches `stroke` to white.
- Dependencies: Used by `.headerlink` in `rst.css` as a `background-image`.
- Integration role: Provides low-emphasis anchor icon next to headings.
- Risks: Because `fill="none"` and thin strokes are used, very small rendering (`1ex`) can look faint on some displays.
- Study notes: Two `<path>` elements form the interlocking link motif; opacity control is handled in CSS, not SVG.

## `sources/graphics/mesa/docs/mesa3d_theme/static/logo.svg`
- Purpose: Theme/site logo asset with multicolor geometric emblem on rounded square background.
- Important symbols/configuration: Rounded `<rect>` base plus three complex colored `<path>` layers (`#cc1a00`, `#0c3`, `#33f`).
- Dependencies: No direct references shown in provided files, but intended for theme branding inclusion elsewhere.
- Integration role: Brand identity element in docs UI (likely navbar/header or favicon-like context).
- Risks: Dense path data is hard to edit manually; minor edits can easily corrupt geometry.
- Study notes: Uses `viewBox="-1 -1 15 15"` to include rounded border space and precise icon framing.

## `sources/graphics/mesa/docs/mesa3d_theme/static/menu.css`
- Purpose: Sidebar/menu behavior and presentation styling.
- Important symbols/configuration: `#menu` scope, `.caption`, `.collapse-icon`, `.collapsed`, `.current`; chevron pseudo-element on `.caption-text:after`; reduced-motion-aware transition; hash links styled via `a[href^="#"]`.
- Dependencies: Uses Bootstrap custom properties (`--bs-*`) and `chevron-up.svg`.
- Integration role: Controls hierarchy readability, current-page highlighting, and collapsible section affordance.
- Risks: Duplicate `padding-left` in `#menu ul` (`0` then `1rem`) may indicate leftover override noise; float-based pseudo-element clearing can be brittle.
- Study notes: Collapse indicator rotates 180° when `.collapsed` is present, so JS/template class toggling is expected upstream.

## `sources/graphics/mesa/docs/mesa3d_theme/static/rst.css`
- Purpose: Styling for reStructuredText/Sphinx-rendered content blocks.
- Important symbols/configuration: `.headerlink` icon rendering, `.highlight` code block shell, `.sig`/`dt.sig` signature styling, C-domain signature box (`dl > .sig.c`), paragraph margin normalization in list/table/alert contexts.
- Dependencies: Uses `link.svg`; relies heavily on Bootstrap variables (`--bs-*`).
- Integration role: Normalizes doc typography and technical block readability across generated pages.
- Risks: Small `1ex` icon sizing and low opacity may reduce discoverability of header links; fixed left margins for `dd` and signatures may be tight on narrow screens.
- Study notes: This file is content-focused while layout-level behavior is separated into `screen.css_t`.

## `sources/graphics/mesa/docs/mesa3d_theme/static/screen.css_t`
- Purpose: Top-level stylesheet template aggregating theme CSS and applying global/document-structure rules.
- Important symbols/configuration: `@import` of `menu.css` and `rst.css`; typography weight override for headings; footer/link styling; Jinja-templated branch on `docutils_version_info[:2] < (0, 18)` for footnote/citation markup compatibility.
- Dependencies: Jinja templating in build pipeline; Docutils version-dependent HTML structure; imported CSS modules.
- Integration role: Entry stylesheet that bridges base layout with version-specific generated markup differences.
- Risks: `@import` can defer stylesheet loading; maintaining both Docutils branches increases long-term drift risk if one path is untested.
- Study notes: This is not plain static CSS; it is a template (`.css_t`) rendered during docs build, so analysis/testing must consider generated output for both version branches.

