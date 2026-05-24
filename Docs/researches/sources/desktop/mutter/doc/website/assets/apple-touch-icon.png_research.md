# Research: sources/desktop/mutter/doc/website/assets/apple-touch-icon.png

Source group: `group-011572-b60a179b630d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/doc/website/assets/404.png`
- **Purpose:** Raster 404-page brand image (likely logo/wordmark for not-found page).
- **Important config/symbols:** PNG, `IHDR` ≈ `120x41`, has `sRGB` + `eXIf` chunks.
- **Dependencies:** Browser/static-site image pipeline only; no code symbols.
- **Integration role:** Referenced by website templates/CSS for 404 UI.
- **Risks:** Binary-only diffs; easy to desync from vector source if edited directly.
- **Study notes:** Prefer updating corresponding SVG/source art and re-exporting PNG with same size.

### `sources/desktop/mutter/doc/website/assets/apple-touch-icon.png`
- **Purpose:** iOS/Apple home-screen icon raster asset.
- **Important config/symbols:** PNG `180x180` (matches Apple touch icon convention), includes `pHYs`, `Software=Inkscape`.
- **Dependencies:** Referenced from HTML `<link rel="apple-touch-icon">`.
- **Integration role:** Platform icon for pinned/home-screen web app shortcut.
- **Risks:** If regenerated from different source/size, iOS icon quality/cropping regressions.
- **Study notes:** Keep as export target of `apple-touch-icon.svg`.

### `sources/desktop/mutter/doc/website/assets/apple-touch-icon.svg`
- **Purpose:** Vector master for Apple touch icon.
- **Important symbols/config:**
  - `linearGradient` id `Gradient` (`#C061CB` → `#FFBE6F`).
  - Filter `alpha-to-white` (via `feColorMatrix`) used on icon glyph.
  - Reusable group `child-svg` contains 16x16 mutter mark paths.
  - Root canvas `180x180`; content scaled by `matrix(0.703125,...)`.
- **Dependencies:** Self-contained SVG defs (`use` + `xlink:href`); Inkscape metadata present.
- **Integration role:** Source-of-truth for exported touch icon PNG.
- **Risks:** ID collisions if inlined with other SVGs; heavy editor metadata.
- **Study notes:** Edit gradient/logo paths here, then re-export PNG at 180x180.

### `sources/desktop/mutter/doc/website/assets/card.png`
- **Purpose:** Large raster card/preview image for docs site branding.
- **Important config/symbols:** PNG `1200x800`, `pHYs` suggests ~192 DPI, `Software=Inkscape`.
- **Dependencies:** Static social/share/hero usage (exact template ref not shown).
- **Integration role:** Pre-rendered card for contexts where raster is preferred.
- **Risks:** Very large binary; expensive diffs and easy SVG/PNG drift.
- **Study notes:** Treat as generated artifact from `card.svg`.

### `sources/desktop/mutter/doc/website/assets/card.svg`
- **Purpose:** Vector source for branded card graphic.
- **Important symbols/config:**
  - Complex shadow filter `filter62647-5-1-29` (“Better Shadow”).
  - Gradient defs (`Gradient`, `linearGradient1`) for background.
  - Reused `child-svg` mark + text path for “mutter”.
  - Canvas `600x400` (`viewBox 158.75 x 105.83334` in mm-style units).
- **Dependencies:** SVG defs/filters; Inkscape-specific metadata and transform-heavy layout.
- **Integration role:** Master artwork for card exports (`card.png`).
- **Risks:** Many generated IDs and transforms reduce manual editability; text is path data (no easy copy edits).
- **Study notes:** Keep this as canonical design file; regenerate PNG after any change.

### `sources/desktop/mutter/doc/website/assets/favicon.png`
- **Purpose:** Browser tab/favicon raster.
- **Important config/symbols:** PNG `16x16`, `pHYs` present, `Software=Inkscape`.
- **Dependencies:** HTML favicon link and browser caching behavior.
- **Integration role:** Fallback/primary favicon bitmap.
- **Risks:** 16x16 size is sensitive to stroke/contrast changes; caching makes updates seem “stuck”.
- **Study notes:** Validate legibility at 1x and 2x after changes.

### `sources/desktop/mutter/doc/website/assets/favicon.svg`
- **Purpose:** Vector favicon source.
- **Important symbols/config:**
  - Gradient background (`Gradient`) and white-converted mark via `alpha-to-white`.
  - `child-svg` icon reused and scaled with `matrix(14,0,0,14,16,18.109368)`.
  - Root size `16x16`.
- **Dependencies:** SVG defs + `xlink:href`; Inkscape view metadata.
- **Integration role:** Source for `favicon.png` and possible direct SVG favicon usage.
- **Risks:** Browser support/caching differences for SVG favicon vs PNG fallback.
- **Study notes:** Keep icon geometry consistent with touch/card assets for brand coherence.

### `sources/desktop/mutter/doc/website/assets/page-logo-i.svg`
- **Purpose:** Inverted/light-on-dark page logo variant.
- **Important symbols/config:**
  - Wordmark path (`aria-label="mutter"`) with white fill.
  - White stroked icon drawn as `rect` + `path` (rounded linked-window motif).
  - Includes `alpha-to-white` filter def, though embedded `use3` group appears effectively empty.
- **Dependencies:** Likely used by dark backgrounds/themes.
- **Integration role:** Header/logo asset variant for dark surfaces.
- **Risks:** Duplicated logo geometry across files can drift; unused/empty embedded SVG group may confuse maintainers.
- **Study notes:** If updating logo shape, update both `page-logo.svg` and `page-logo-i.svg` together.

### `sources/desktop/mutter/doc/website/assets/page-logo.svg`
- **Purpose:** Default page logo variant.
- **Important symbols/config:**
  - Same wordmark path as inverse version, but dark fill/strokes (`#241f31`).
  - Same icon geometry (`rect1`, `rect2`) with dark stroke.
  - Contains same `alpha-to-white` def and placeholder embedded group.
- **Dependencies:** Likely used in standard/light backgrounds.
- **Integration role:** Primary site header/logo asset.
- **Risks:** Parallel-maintenance with inverse version; transform/path-heavy edits are error-prone.
- **Study notes:** Consider consolidating shared geometry or documenting source workflow to reduce drift.

### `sources/desktop/mutter/doc/website/assets/splash-dark.png`
- **Purpose:** Dark-theme splash/hero background image.
- **Important config/symbols:** PNG `1600x512`, `sRGB`, very high compression/large binary.
- **Dependencies:** Theme-aware page rendering (exact wiring not shown).
- **Integration role:** Dark variant for landing/splash visuals.
- **Risks:** Binary artifact only; hard to review; potential mismatch with light variant.
- **Study notes:** Keep paired updates with `splash.png` to preserve theme parity.

### `sources/desktop/mutter/doc/website/assets/splash.png`
- **Purpose:** Light/default splash/hero background image.
- **Important config/symbols:** PNG `1600x512`, `sRGB`, similar structure to dark variant.
- **Dependencies:** Website splash section styling/templates.
- **Integration role:** Default non-dark splash asset.
- **Risks:** Large binary; high chance of unnoticed visual regressions without screenshot review.
- **Study notes:** Verify both splash files together for composition, contrast, and responsive crop behavior.

