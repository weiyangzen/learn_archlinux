# Research: sources/arch-packaging/aurweb/static/css/archnavbar/archlogo.png

## Purpose
Binary branding asset for the Arch global navigation bar logo used by default navbar styling.

## Provenance and Metadata
- Path: `sources/arch-packaging/aurweb/static/css/archnavbar/archlogo.png`
- Size: `5359` bytes
- Type: `PNG image data, 190 x 40, 8-bit/color RGBA, non-interlaced`
- Header signature: standard PNG magic (`89 50 4E 47 0D 0A 1A 0A`)
- Structural chunks visible in header region: `IHDR`, `gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`, `IDAT`

## Dependencies
- Referenced by CSS rule in `sources/arch-packaging/aurweb/static/css/archnavbar/archnavbar.css` via `#archnavbarlogo { background: url('archlogo.png') no-repeat !important; }`.
- Equivalent logo reference also appears in broader theme files (`static/css/archweb.css`, `static/css/cgit.css`).

## Integration Role
- Supplies the rendered identity for `#archnavbarlogo` inside navbar markup (`templates/partials/navbar.html`, `static/html/cgit/header.html`).
- Works with fixed link box dimensions (`190x40`) in CSS so click target and image size align.

## Risks
- Pixel-raster dependency: scaling beyond native `190x40` can blur on high-density displays.
- Hardcoded relative URL in CSS means moving file or CSS without coordinated path updates breaks logo render.
- Multiple CSS files define navbar logo behavior; drift can create inconsistent logos across routes/views.

## Study Notes
- Asset is intentionally small and optimized for navbar layout constraints.
- Navbar system has an AUR-specific variant (`aurlogo.png`), so logo selection depends on which stylesheet/class combination is active.
