# Research: sources/arch-packaging/aurweb/static/images/favicon.ico

## Purpose
Site favicon asset served for browser tab/bookmark identification.

## Important symbols/config
- File size: 575 bytes.
- Type detection: PNG image data, `16 x 16`, RGBA, non-interlaced (despite `.ico` extension).
- Header/provenance: begins with PNG signature `89 50 4E 47`; includes `tEXtSoftware=www.inkscape.org`.

## Dependencies
- Browser favicon discovery via `<link rel="icon">` or default path conventions.
- Rendering compatibility for PNG-based favicon payload.

## Integration role
Brand/identity icon in the `aurweb` static image set.

## Risks
- Extension/type mismatch (`.ico` name, PNG content) can confuse tooling or strict validators.
- Single 16x16 size may appear blurry on high-density displays versus multi-resolution icon sets.

## Study notes
Treat as binary provenance case; if regenerated, verify both MIME behavior and browser fallback handling.
