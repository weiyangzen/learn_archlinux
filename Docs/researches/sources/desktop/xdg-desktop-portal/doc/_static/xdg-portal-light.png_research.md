# Research: sources/desktop/xdg-desktop-portal/doc/_static/xdg-portal-light.png

Source group: `group-017746-d62276396407`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal/doc/_static/bullet.svg`
- **Purpose:** Small custom bullet icon for list items in docs theme.
- **Important symbols/config:** Single `<path>` in a 16x16 SVG; fill color `#9a9996`; right-pointing chevron-like shape.
- **Dependencies:** Referenced by CSS (`ul.simple li { list-style-image: url(bullet.svg); }`).
- **Integration role:** Replaces default list bullets for “simple” lists to align docs visual style.
- **Risks:** Hardcoded color may have weak contrast in some themes/backgrounds.
- **Study notes:** Tiny static asset, no scripting/animation; safe to optimize/minify further if needed.

## `sources/desktop/xdg-desktop-portal/doc/_static/card.png`
- **Purpose:** Static PNG graphic asset used by docs UI (likely card/tile artwork).
- **Important symbols/config:** PNG with `IHDR` indicating ~`1200x800` and RGBA (`bit depth 8`, color type `6`).
- **Dependencies:** Used as an image resource from documentation HTML/CSS (exact reference not shown in provided chunk).
- **Integration role:** Provides richer visual content for themed docs pages (likely tiled TOC/cards).
- **Risks:** Large raster image can increase page weight and slow initial load.
- **Study notes:** Source metadata includes `tEXt Software=www.inkscape.org`, so likely author-edited in Inkscape.

## `sources/desktop/xdg-desktop-portal/doc/_static/toc_bullet.svg`
- **Purpose:** TOC-specific bullet icon for nested toctree items.
- **Important symbols/config:** 16x16 SVG; has Inkscape/Sodipodi metadata; visible shape in `<path id="path2">` with fill `#deddda`.
- **Dependencies:** Referenced by CSS (`.toctree-wrapper li.toctree-l2 { list-style-image: url(toc_bullet.svg); }`).
- **Integration role:** Distinguishes level-2 TOC entries from normal lists.
- **Risks:** Contains editor metadata/noise; can be stripped if size cleanliness matters.
- **Study notes:** Path is an Inkscape offset derivative of the base chevron form (related visually to `bullet.svg`).

## `sources/desktop/xdg-desktop-portal/doc/_static/xdg-portal-dark.png`
- **Purpose:** Dark-theme portal graphic/banner asset.
- **Important symbols/config:** Indexed PNG (`bit depth 8`, color type `3`) with palette (`PLTE`), approx `800x256`.
- **Dependencies:** Consumed by docs markup/CSS (likely theme-aware image usage).
- **Integration role:** Branding/hero visual for dark presentation.
- **Risks:** Indexed palette can band gradients; if scaled aggressively may show artifacts.
- **Study notes:** Palette-based format suggests size-conscious export for web docs.

## `sources/desktop/xdg-desktop-portal/doc/_static/xdg-portal-light.png`
- **Purpose:** Light-theme counterpart of the portal graphic/banner.
- **Important symbols/config:** Indexed PNG (`8-bit`, color type `3`), approx `800x256`, similar structure to dark variant.
- **Dependencies:** Paired with dark asset for color-scheme-appropriate rendering.
- **Integration role:** Keeps branding readable in light mode without runtime filters.
- **Risks:** Theme mismatch if references are incorrect; requires correct conditional selection in templates/CSS.
- **Study notes:** Maintaining both pre-rendered variants avoids client-side recoloring complexity.

## `sources/desktop/xdg-desktop-portal/doc/_static/xdg.css`
- **Purpose:** Custom Sphinx/Furo theme stylesheet for xdg-desktop-portal docs.
- **Important symbols/config:**
  - Defines extensive GNOME-like palette CSS variables (`--blue1..5`, `--dark1..5`, etc.).
  - Declares `@font-face` for `"Inter var"` from `inter.woff2`.
  - Uses `prefers-color-scheme` to switch key vars (`--tocbg`, `--tocfg`, link colors, selection colors).
  - Customizes typography, tables, sidebar tree, related-page nav, tiled TOC grid, and search styling.
  - Asset links: `bullet.svg`, `toc_bullet.svg`; class hooks match Furo/Sphinx (`.sidebar-tree`, `.toctree-wrapper`, `.docutils`).
- **Dependencies:** Sphinx HTML structure + Furo class names/variables; local static assets (`inter.woff2`, SVG bullets, PNGs likely in content).
- **Integration role:** Primary visual layer overriding Furo defaults to project-specific docs branding and layout behavior.
- **Risks:**
  - `h1 { margin-top: '0'; }` uses quoted value (invalid CSS token), so margin-top likely ignored.
  - Some rules are placeholders/no-op (e.g., empty `ul.simple li:hover::marker {}`).
  - Tight coupling to Furo internals/class names may break on upstream theme changes.
- **Study notes:** Good map of project’s docs UX decisions; start here when tracing visual regressions or dark/light mode issues.

