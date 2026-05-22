# Research: sources/base-system/btrfs-progs/Documentation/_static/style.css

## Purpose
This stylesheet customizes the generated documentation UI for `btrfs-progs` under Sphinx/Read the Docs themes. It primarily widens content layout, improves table wrapping behavior, and defines semantic status color classes used in docs content.

## Important Symbols and Config
- `.wy-nav-content`: sets `max-width: 1200px !important;` to override default narrow docs column width.
- `.wy-table-responsive`: sets `white-space: normal !important;` so table content wraps.
- `.wy-table-responsive table td, .wy-table-responsive table th`: also forces `white-space: normal !important;` at cell level.
- `.green`, `.statusok`: both render text in green.
- `.statusmok`: sets `color: darkorange;` with commented-out alternative colors (`orange`, `#ffae42`).
- `.statusunstable`: red status color.
- `.statusunsupp`: dark orange status color.
- `.statusincompat`: goldenrod status color.
- `table.main-table`: `border: 1px; width: 100%;` for full-width main tables.
- `td.main-table-col`: `width: 33%;` for three-column layout balance.

## Dependencies
- Depends on HTML class names from the Sphinx Read the Docs theme (`wy-*` selectors).
- Depends on documentation authors using the semantic status classes (`statusok`, `statusunstable`, etc.) in rst/html markup.
- No runtime JS or build-time code dependency; pure static CSS asset.

## Integration Role
- Acts as a local override layer on top of base theme CSS in `Documentation/_static`.
- Improves readability for long table cells that would otherwise overflow or stay non-wrapping.
- Provides consistent visual encoding for support/stability matrix tables likely used across btrfs documentation pages.

## Risks and Observations
- Heavy use of `!important` increases override strength but can make later theming/customization harder.
- `table.main-table { border: 1px; }` omits border style/color; some browsers may not show visible border without additional declarations.
- There is a trailing `;` after the `.statusincompat` rule block (`};`), which is non-idiomatic and can be treated as a parse anomaly depending on strict tooling.
- Color-only status encoding may reduce accessibility for color-vision-impaired readers unless paired with text labels.

## Study Notes
- If styling inconsistencies appear after theme upgrades, first validate whether `.wy-*` class names changed upstream.
- Prefer adding explicit `border-style` and `border-color` for deterministic table borders.
- Consider centralizing status colors as CSS variables if future palette changes are expected.
