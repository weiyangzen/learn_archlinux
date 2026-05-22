# Research: sources/arch-packaging/aurweb/static/css/archnavbar/aurlogo.png

## Purpose
Binary AUR-branded navbar logo asset used when the navbar is in AUR context/variant.

## Provenance and Metadata
- Path: `sources/arch-packaging/aurweb/static/css/archnavbar/aurlogo.png`
- Size: `5997` bytes
- Type: `PNG image data, 190 x 44, 8-bit/color RGBA, non-interlaced`
- Header signature: standard PNG magic (`89 50 4E 47 0D 0A 1A 0A`)
- Structural chunks visible in header region: `IHDR`, `bKGD`, `pHYs`, `tIME`, `IDAT`

## Dependencies
- Referenced by AUR-specific CSS overrides:
  - `sources/arch-packaging/aurweb/static/css/aurweb.css`
  - `sources/arch-packaging/aurweb/static/css/cgit.css`
- Also referenced in feed/router context (`sources/arch-packaging/aurweb/aurweb/routers/rss.py`) as static image URL.

## Integration Role
- Provides alternate branding for navbar blocks with AUR flavor (for example `#archnavbar.anb-aur` styling path).
- Complements shared navbar layout while changing identity from generic Arch logo to AUR logo.

## Risks
- Height is `44px` while common navbar logo boxes are frequently `40px`; mismatched CSS dimensions can crop or misalign.
- Same path-coupling risk as other static assets: relative URL assumptions must stay in sync with deployment/static routing.
- Multiple callsites (CSS + router URL emission) increase breakage surface if file name/location changes.

## Study Notes
- Slightly larger file than `archlogo.png`, consistent with alternate artwork and dimensions.
- Asset is part of a dual-logo strategy in navbar theming rather than a one-logo replacement.
