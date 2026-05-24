# Research: sources/desktop/gtk/testsuite/gtk/icons/16x16/twosize-fixed.svg

Source group: `group-010770-28d6b34e5ec7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/testsuite/gtk/icons/16x16/simple.png`

### Purpose
Small raster fixture used by GTK icon tests under `testsuite/gtk/icons`, likely as a baseline PNG icon at a fixed size.

### Important symbols / configuration
- PNG signature present.
- `IHDR`: `width=16`, `height=16`, `bit depth=8`, `color type=2` (truecolor RGB, no alpha).
- `pHYs`: DPI/physical pixel density chunk is set.
- `tIME`: embedded modification timestamp.
- `iTXt` comment: `Created with GIMP`.
- Single `IDAT` payload plus `IEND` (minimal/simple image structure).

### Dependencies
- Consumed by GTK test code that loads/decodes PNG icons (via image loader stack, typically GdkPixbuf path in GTK tests).
- No code-level symbols inside this file; behavior depends on decoder correctness.

### Integration role
Acts as deterministic icon input for tests that compare icon discovery/loading/render behavior at the `16x16` slot.

### Risks
- Binary fixture changes are opaque in review; accidental regeneration/compression changes can alter pixel output.
- No alpha channel may limit coverage for transparency-related icon handling.
- Embedded metadata (`tIME`, comment) can introduce nondeterministic diffs if re-exported.

### Study notes
- If tests are pixel-sensitive, keep a checksum/golden reference for this file.
- For broader coverage, pair with alpha PNG fixtures and non-square/HiDPI variants.

---

## FILE: `sources/desktop/gtk/testsuite/gtk/icons/16x16/twosize-fixed.svg`

### Purpose
Vector icon fixture with fixed canvas size (`32x32`) but placed in a `16x16` test directory; likely used to test size negotiation/scaling behavior and icon-theme lookup edge cases.

### Important symbols / configuration
- Root `<svg width="32" height="32" version="1.1">`.
- Contains one visible element:
  - `<text x="16" y="24" font-size="24" text-anchor:middle>16</text>`
- Includes Inkscape/sodipodi metadata and named view info (editor-generated, non-render-critical for tests).
- File name suggests “two size fixed” semantics despite explicit single canvas size in this snippet.

### Dependencies
- Requires SVG rendering pipeline used by GTK tests (commonly librsvg through icon loading stack).
- Text rendering outcome depends on font availability/render backend; may vary by environment.

### Integration role
Provides a vector fixture to verify how GTK resolves and rasterizes SVG icons when requested icon size may differ from document dimensions and directory naming conventions.

### Risks
- Text-based glyph rendering is less deterministic across systems (font fallback, hinting, antialiasing).
- Heavy editor metadata can obscure meaningful diffs.
- If test expects exact pixels, backend/font differences can cause flaky failures.

### Study notes
- Prefer shape primitives over `<text>` for fully deterministic pixel tests.
- Validate whether test asserts logical size selection only or exact rendered output.
- If this is meant to represent dual-size behavior, inspect paired fixtures/test code for how “twosize” is interpreted.

