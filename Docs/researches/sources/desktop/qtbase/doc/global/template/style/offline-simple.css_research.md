# Research: sources/desktop/qtbase/doc/global/template/style/offline-simple.css

Source group: `group-013405-decc80c4aa5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/doc/global/template/style/cookie-confirm.css`
- **Purpose:** Overrides/defaults for a cookie-consent banner (`#cookie-confirmation`) used in docs pages.
- **Important symbols/config:** Aggressive selector scope (`body div#cookie-confirmation...`) and pervasive `!important`; flex layout for `#cookie-confirmation-inner`; green CTA (`a#confirmation-button`), custom pseudo-elements for angular button corners.
- **Dependencies:** Assumes exact DOM IDs from a third-party/embedded cookie widget; font dependency on `"Titillium Web"`.
- **Integration role:** Forces Qt-branded styling over embedded default cookie CSS (the lower `/*! CSS Used from: Embedded */` block appears to preserve original baseline).
- **Risks:** Fragile to upstream widget markup changes; `!important` saturation makes future theme overrides hard; mixed legacy (`-ms-`) and modern CSS may hide layout bugs.
- **Study notes:** Check whether both override and embedded blocks are intentionally shipped together; verify mobile behavior (banner height fixed at `60px`).

### `sources/desktop/qtbase/doc/global/template/style/cookiebar-x.png`
- **Purpose:** Raster asset likely related to cookie bar visuals (name suggests close/cross/sprite element).
- **Important symbols/config:** PNG with Adobe XMP metadata (Photoshop CC 2014 origin).
- **Dependencies:** Consumed by CSS/HTML image references elsewhere (not directly visible in provided CSS block).
- **Integration role:** Branding/support asset in the docs style bundle.
- **Risks:** Binary-only asset, no semantic fallback; potential dead asset if no active reference.
- **Study notes:** Confirm actual usage via global search for `cookiebar-x.png`.

### `sources/desktop/qtbase/doc/global/template/style/doc_search.png`
- **Purpose:** Search button icon for docs search UI.
- **Important symbols/config:** PNG image; referenced in `online.css` as `input.gsc-search-button` background.
- **Dependencies:** Google Custom Search (GSC) input/button DOM classes.
- **Integration role:** Visual affordance for site search in online docs.
- **Risks:** Raster scaling blur on HiDPI; tightly coupled to fixed button sizing.
- **Study notes:** Candidate to replace with SVG for sharper rendering and easier theming.

### `sources/desktop/qtbase/doc/global/template/style/gsc.css`
- **Purpose:** Full visual override for Google Custom Search output.
- **Important symbols/config:** `.gsc-*` and `.gs-*` class overrides, heavy `!important`, pagination/result/title styling, custom dropdown arrow URL.
- **Dependencies:** Google CSE generated markup/class names; remote arrow image from `ssl.gstatic.com`.
- **Integration role:** Makes embedded search results match Qt docs typography/colors.
- **Risks:** Breakage if Google class structure changes; external asset dependency; accessibility risk from forced font sizes and hidden elements.
- **Study notes:** Audit for obsolete selectors and remove duplicate/invalid rules (e.g., duplicated `!important` in width declaration).

### `sources/desktop/qtbase/doc/global/template/style/htmltabs.css`
- **Purpose:** Pure-CSS tab component styling using radio inputs + labels.
- **Important symbols/config:** `input[type="radio"] ~ .tabcontent` hide/show pattern; checked/hover states; polygonal tab shape via `clip-path`.
- **Dependencies:** Requires specific HTML ordering (`input + label + .tabcontent` relationships).
- **Integration role:** Enables interactive tabbed content in static documentation without JS.
- **Risks:** `clip-path` compatibility/accessibility concerns; hidden radio controls can be problematic for keyboard/screen-reader flow if markup isn’t authored carefully.
- **Study notes:** Verify authoring guidelines for required DOM pattern and ARIA semantics.

### `sources/desktop/qtbase/doc/global/template/style/icomoon.eot`
- **Purpose:** Embedded OpenType font for icon glyphs (`Qt Icons` fallback for legacy IE).
- **Important symbols/config:** Font family metadata indicates `icomoon`, version 1.0.
- **Dependencies:** Referenced by `@font-face` in `online.css`.
- **Integration role:** One format in multi-format icon font delivery chain (`.eot/.woff/.ttf/.svg`).
- **Risks:** Legacy format bloat; icon fonts can have accessibility issues versus inline SVG.
- **Study notes:** Keep only if old-browser support is still required.

### `sources/desktop/qtbase/doc/global/template/style/icomoon.svg`
- **Purpose:** SVG font definition for icon glyphs (IcoMoon-generated).
- **Important symbols/config:** Glyph codepoints `e600`+ define icons used by UI elements (`Qt Icons` family).
- **Dependencies:** Loaded via `@font-face` in `online.css`.
- **Integration role:** Legacy/compat font format for icon rendering.
- **Risks:** SVG fonts are obsolete in modern stacks; codepoint-based icons are opaque to maintainers.
- **Study notes:** Map glyph codepoints to semantic icon names for maintainability.

### `sources/desktop/qtbase/doc/global/template/style/icomoon.ttf`
- **Purpose:** TrueType icon font distribution.
- **Important symbols/config:** Same glyph set/version family as other `icomoon` formats.
- **Dependencies:** `@font-face` declarations in `online.css`.
- **Integration role:** Cross-browser fallback for icon rendering.
- **Risks:** Duplicate payload across formats; no color/theming flexibility compared to SVG sprites/components.
- **Study notes:** Track actual browser targets before retaining all formats.

### `sources/desktop/qtbase/doc/global/template/style/icomoon.woff`
- **Purpose:** WOFF icon font (typically primary web delivery format).
- **Important symbols/config:** Encapsulates same `icomoon` glyph tables.
- **Dependencies:** `@font-face` in `online.css`.
- **Integration role:** Likely primary icon font file for modern browsers in this template.
- **Risks:** Icon-font anti-patterns (a11y, discoverability, rendering quirks).
- **Study notes:** If modernizing, migrate icon usage toward SVG symbols/components.

### `sources/desktop/qtbase/doc/global/template/style/list_arrow.png`
- **Purpose:** Bullet/list marker icon.
- **Important symbols/config:** Small PNG; used in `online.css` (`list-style-image:url("list_arrow.png")`).
- **Dependencies:** Applied to `.context ul > li, .doc-column ul > li`.
- **Integration role:** Custom branded bullets in online docs content lists.
- **Risks:** Raster marker can blur on HiDPI and is hard to recolor.
- **Study notes:** Good candidate for CSS/SVG marker replacement.

### `sources/desktop/qtbase/doc/global/template/style/list_expand.png`
- **Purpose:** Expand/collapse toggle sprite/icon for sidebar and TOC on smaller layouts.
- **Important symbols/config:** Used as background image for `#sidebar-toggle` and `#toc-toggle`; `background-position` changes for collapsed state.
- **Dependencies:** JS/class toggling must add/remove `.collapsed`.
- **Integration role:** Mobile/responsive navigation affordance.
- **Risks:** Sprite-state coupling via background positioning is brittle; no textual fallback.
- **Study notes:** Validate contrast and tap-target behavior on touch devices.

### `sources/desktop/qtbase/doc/global/template/style/offline-dark.css`
- **Purpose:** Dark-theme stylesheet for offline-generated Qt docs.
- **Important symbols/config:** Full-page typography/layout, dark palette, nav/footer/table/list/admonition styling; external-link icon injection; mirrored structure with `offline.css`.
- **Dependencies:** Assumes docs generator emits stable class/id taxonomy (`.navigationbar`, `.toc`, `.mainContent`, `.qmldoc`, etc.) and image assets in `../images/`.
- **Integration role:** Offline dark variant of documentation presentation.
- **Risks:** Legacy properties (`marker-offset`, old vendor prefixes), potential syntax issue in `.admonition.warning` (`background: ... no-repeat);` has extra `)`), high maintenance duplication with light theme.
- **Study notes:** Diff against `offline.css` to identify candidates for shared base + theme variables.

### `sources/desktop/qtbase/doc/global/template/style/offline-simple.css`
- **Purpose:** Minimal offline layout override (simpler spacing/typography profile).
- **Important symbols/config:** Lightweight rules for `pre`, headings, tables, nav/footer, toc; largely spacing-focused.
- **Dependencies:** Same generated HTML semantics as other offline styles.
- **Integration role:** Alternative “simple” offline theme, probably for readability/printing or constrained environments.
- **Risks:** Incomplete standalone style (appears intended to layer with a base stylesheet); fixed widths/margins may be less responsive.
- **Study notes:** Verify load order and base stylesheet assumptions.

### `sources/desktop/qtbase/doc/global/template/style/offline.css`
- **Purpose:** Primary light-theme stylesheet for offline docs.
- **Important symbols/config:** Comprehensive structure for content, navigation, toc, tables, lists, admonitions, landing page blocks, QML/C++ doc constructs, technical-preview badge support.
- **Dependencies:** Static image assets (`../images/*`) and template-generated class structure.
- **Integration role:** Baseline offline rendering style for packaged Qt documentation.
- **Risks:** Large monolithic CSS with repeated patterns; legacy CSS constructs; duplicated logic with `offline-dark.css`.
- **Study notes:** Central candidate for refactor into shared base + theme tokens.

### `sources/desktop/qtbase/doc/global/template/style/online.css`
- **Purpose:** Main online docs stylesheet (layout, navigation, typography, code blocks, search integration, footer/social, responsive behavior).
- **Important symbols/config:** Imports `cookie-confirm.css`; extensive responsive breakpoints (`1279/1120/980`), custom `@font-face` blocks (remote Titillium, Droid Sans Mono, local icon fonts), GSC search customization, sticky sidebar/header/footer patterns, list/toggle icons.
- **Dependencies:** Numerous local assets (`*.png`, `*.svg`, icon fonts), remote font/CDN hosts, Google CSE DOM classes, JS/class toggles for collapse and fixed-header states.
- **Integration role:** Core web presentation layer for Qt online documentation.
- **Risks:** Very high coupling and rule density; remote font/CDN availability risk; heavy selector complexity and `!important` pockets; mixed old/new CSS may complicate future changes.
- **Study notes:** Prioritize modularization (navbar/search/content/footer), dependency inventory, and removal of dead/legacy declarations.

### `sources/desktop/qtbase/doc/global/template/style/tech_preview.svg`
- **Purpose:** Badge icon indicating “technical preview” status.
- **Important symbols/config:** Inline SVG triangle/warning motif; referenced in CSS as background for `span.status.technical-preview`.
- **Dependencies:** Consumed by `offline.css` and `online.css`.
- **Integration role:** Semantic status marker in API/member tables.
- **Risks:** Background-image usage can hide meaning from assistive tech unless text alternative exists nearby.
- **Study notes:** Ensure textual “Technical Preview” label is present in markup.

### `sources/desktop/qtbase/doc/global/template/style/theqtcompany.png`
- **Purpose:** Footer branding logo for “The Qt Company”.
- **Important symbols/config:** PNG with Adobe metadata; referenced in `online.css` (`#footerbar .theqtcompany` background).
- **Dependencies:** Footer block dimensions in CSS expect this specific image ratio.
- **Integration role:** Corporate branding in online docs footer.
- **Risks:** Raster-only branding can blur on HiDPI; tightly coupled fixed-size container.
- **Study notes:** Consider SVG logo variant for sharp scaling and smaller payload.

