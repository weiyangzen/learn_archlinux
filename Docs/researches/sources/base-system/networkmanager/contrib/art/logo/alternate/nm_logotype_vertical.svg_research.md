# Research: sources/base-system/networkmanager/contrib/art/logo/alternate/nm_logotype_vertical.svg

Source group: `group-003888-f0bdfcd6678a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/contrib/art/logo/alternate/nm_logo_red.svg`
- **Purpose:** Alternate red variant of the standalone NetworkManager logo mark (icon only, no background rectangle).
- **Important symbols/config:**
  - Root canvas: `width/height=50mm`, `viewBox="0 0 49.999999 49.999999"`.
  - Main group `id="logo"` scaled via matrix transform.
  - Two key paths:
    - `inkscape:label="cable"` with fill `#cc0000` (red).
    - `inkscape:label="connector"` with fill `#ffffff` (white).
- **Dependencies:** Pure SVG; no runtime code deps. Inkscape-specific metadata (`sodipodi`, `inkscape:*`) is editor metadata.
- **Integration role:** Branding/art asset for contexts needing transparent-background red logo.
- **Risks:** Heavy path data is hard to hand-edit; duplicated geometry across variants can drift if one variant is updated independently.
- **Study notes:** This is effectively a colorway swap over shared geometry; keep geometry synchronized with sibling logo files.

## `sources/base-system/networkmanager/contrib/art/logo/alternate/nm_logo_red_reverse.svg`
- **Purpose:** Reverse red variant for boxed usage: red square background with inverted foreground treatment.
- **Important symbols/config:**
  - `rect#rect22` fills full `50x50` with `#cc0000`.
  - Nested `g#logo` scaled down (`matrix(0.01061199,...)`) relative to icon-only variant.
  - `cable` path is white; `connector` path is red (`#cc0000`) to create a knock-out/reverse effect.
- **Dependencies:** SVG renderer only; editable in Inkscape.
- **Integration role:** Ready-to-use logo tile for backgrounds where transparent logo is unsuitable.
- **Risks:** Background color hardcoded in-asset; reuse on similar red surfaces can reduce edge contrast.
- **Study notes:** Same core path geometry as other alternates; only palette/background structure changes.

## `sources/base-system/networkmanager/contrib/art/logo/alternate/nm_logo_reverse.svg`
- **Purpose:** Standard reverse boxed variant using NetworkManager blue background.
- **Important symbols/config:**
  - Full-size background `rect` fill `#32557d`.
  - `cable` path fill `#ffffff`.
  - `connector` path fill `#32557d` (matches background), creating internal negative-space effect.
  - Same `50x50` viewBox and scaling structure as `nm_logo_red_reverse.svg`.
- **Dependencies:** Pure SVG + optional Inkscape for source editing.
- **Integration role:** Likely primary reverse logo for dark/solid badge placement.
- **Risks:** If brand blue changes, this file and related variants need coordinated manual updates.
- **Study notes:** Closely paired with red reverse file; ideal candidate for templated color generation to avoid drift.

## `sources/base-system/networkmanager/contrib/art/logo/alternate/nm_logotype_vertical.svg`
- **Purpose:** Vertical lockup combining the logo mark with “Network Manager” wordmark.
- **Important symbols/config:**
  - Canvas `75mm x 85mm`, `viewBox="0 0 75 85"`.
  - Logo mark in `g#g1538` (blue/white paths).
  - Wordmark in `g#g1548`; letters are converted to `<path>` outlines (not live text).
  - Style metadata references Montserrat Bold, but glyphs are already path data.
- **Dependencies:** SVG renderer only; no runtime font dependency due to outlined text.
- **Integration role:** Branding asset where full product name is required (posters, docs, splash/marketing layouts).
- **Risks:** Outlined text is not semantically searchable/accessibility-friendly as text; edits to wording/font require re-authoring in design tooling.
- **Study notes:** Path-outlined typography improves portability but increases file complexity and reduces maintainability for copy changes.

