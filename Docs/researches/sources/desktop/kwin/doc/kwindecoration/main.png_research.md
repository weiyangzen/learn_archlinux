# Research: sources/desktop/kwin/doc/kwindecoration/main.png

Source group: `group-010922-66d8e8d27524`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/doc/kwindecoration/main.png`

### Purpose
Primary screenshot asset for the KWin “Window Decorations” documentation section, used to visually show the configuration module UI.

### Important symbols / configuration
- PNG metadata (verified):
  - Dimensions: `1313 x 982`
  - Color: `8-bit RGBA` (PNG color type `6`)
  - Compression/filter/interlace: standard PNG (`comp=0`, `filter=0`, `interlace=0`)
  - `pHYs`: `3780 x 3780`, unit `1` (meter) → ~96 DPI
- Chunk layout: `IHDR`, `pHYs`, single `IDAT`, `IEND` (no text/ICC chunks found).

### Dependencies
- Referenced by DocBook in:
  - `sources/desktop/kwin/doc/kwindecoration/index.docbook:44`
  - `<imagedata fileref="main.png" format="PNG"/>`
- Consumed by the KDE documentation build/render toolchain that resolves DocBook `imagedata` assets.

### Integration role
- Acts as the screenshot inside:
  - `<screenshot>` block with screeninfo “Window Decoration Configuration Module”
  - Supports explanatory text in the “Window Decorations” section.
- If missing/renamed, DocBook renderers will likely show broken/missing image in generated docs.

### Risks
- Binary asset drift: image can become stale vs current UI while text remains updated.
- Large bitmap maintenance cost vs vector/auto-generated screenshots.
- No embedded metadata (authoring/source/version) to trace provenance.

### Study notes
- This file is a pure binary documentation artifact; behavior is defined by where it is referenced, not executable code paths.
- For future audits, treat it together with neighboring assets like `configure.png` in the same section to keep visual docs consistent.

