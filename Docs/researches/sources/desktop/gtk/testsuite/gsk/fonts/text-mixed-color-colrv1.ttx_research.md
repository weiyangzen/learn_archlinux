# Research: sources/desktop/gtk/testsuite/gsk/fonts/text-mixed-color-colrv1.ttx

Source group: `group-010752-1f81cd3228fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gsk/fonts/boxes.ttx`
- **Purpose**: Source TTX for a synthetic test font (`boxes`) used to exercise GTK/GSK text rendering and hinting behavior with simple rectangular glyph shapes.
- **Important symbols/configuration**:
  - Core tables: `head`, `hhea`, `maxp`, `hmtx`, `cmap`, `glyf`, `name`, `gasp`.
  - Glyph set is tiny and explicit: `.notdef`, `A`, `B`, `C`, `T`; each glyph is box geometry (some with inner contour).
  - Heavy TrueType program content:
    - Large `fpgm` function library (`FDEF` ids spanning at least `0..139`).
    - `prep` program initializes CVT/store state and scan control.
    - `cvt` entries `0..17` with key constants (e.g., `14=1024`).
  - Per-glyph instruction streams call shared `fpgm` functions.
- **Dependencies**: TTX/FontTools for compile/decompile; runtime behavior depends on a TrueType interpreter (typically FreeType in GTK stack).
- **Integration role**: Provides deterministic hinted outlines for tests that need predictable grid-fitting and instruction execution paths.
- **Risks**:
  - Extremely complex bytecode makes maintenance/debugging hard.
  - Function-ID coupling from glyph instructions is brittle if `fpgm` changes.
  - `head`/`maxp` fields marked as compiler-recalculated; stale manual edits can mislead reviewers.
- **Study notes**: Treat as “instruction-stress” fixture, not design font. When debugging failures, trace `prep` state + called `FDEF` IDs from each glyph first.

---

### `sources/desktop/gtk/testsuite/gsk/fonts/fonts.conf`
- **Purpose**: Test-local Fontconfig configuration for GTK/GSK font tests.
- **Important symbols/configuration**:
  - Sets cache dir to `/tmp/cache`.
  - Two `match target="font"` rules for non-outline fonts:
    - Computes `pixelsizefixupfactor = pattern.pixelsize / font.pixelsize`.
    - Applies matrix scaling and size correction when factor != `1.0`.
  - Emoji routing:
    - Aliases `Noto Color Emoji` ↔ `emoji`.
    - Appends `emoji` family for `lang=und-zsye`.
  - Monospace alias prefers `DejaVu Sans Mono`.
  - Adds local test font directory via `<dir prefix="relative">.</dir>`.
- **Dependencies**: Fontconfig XML schema and runtime; availability of `Noto Color Emoji`/`DejaVu Sans Mono` affects fallback outcomes.
- **Integration role**: Stabilizes font selection and bitmap scaling behavior in tests; ensures local fixture fonts are discoverable.
- **Risks**:
  - `/tmp/cache` may collide across concurrent test runs.
  - Host-dependent installed fonts can still affect fallback branches.
- **Study notes**: For reproducibility issues, inspect resolved Fontconfig pattern and whether `und-zsye` path is taken.

---

### `sources/desktop/gtk/testsuite/gsk/fonts/text-mixed-color-colrv1.ttf`
- **Purpose**: Compiled binary test font artifact for mixed text/color rendering using COLR v1.
- **Important symbols/configuration**:
  - Binary includes `COLR`, `CPAL`, `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`.
  - Name string indicates `text-mixed-color-colrv1`.
- **Dependencies**: Loaded by FreeType/Harfbuzz/GTK rendering path with COLR v1 support.
- **Integration role**: Runtime fixture consumed directly by tests; validates behavior with real compiled font bytes.
- **Risks**:
  - Binary may drift from `.ttx` source if regenerated inconsistently.
  - Hard to review semantically without decompiling.
- **Study notes**: Use `.ttx` sibling as authoritative readable spec; use this file to catch compiler/runtime compatibility regressions.

---

### `sources/desktop/gtk/testsuite/gsk/fonts/text-mixed-color-colrv1.ttx`
- **Purpose**: Readable source for COLR v1 color-font fixture.
- **Important symbols/configuration**:
  - Glyph order defines `.notdef`, `A..F`.
  - `COLR` **Version 1**:
    - `BaseGlyphList`: `D`, `E`, `F` each map to one layer.
    - `LayerList` uses `PaintGlyph` (`Format=10`) wrapping `PaintSolid` (`Format=2`) with palette indices `0/1/2` and glyphs `A/B/C`.
  - `CPAL` palette has 3 colors: red, green, blue.
  - `cmap` maps `U+0041..U+0046` to `A..F`.
- **Dependencies**: FontTools TTX; COLR v1-capable shaping/rendering stack.
- **Integration role**: Tests COLR v1 paint-graph handling and mixed regular/color glyph runs.
- **Risks**:
  - Some table counts look placeholder-like (`maxp numGlyphs=4` while more glyphs declared), relying on recompilation fixups.
  - If renderer only supports COLR v0, expected outputs differ.
- **Study notes**: Compare against COLR v0 fixture to isolate version-specific regressions.

---

### `sources/desktop/gtk/testsuite/gsk/fonts/text-mixed-color.ttf`
- **Purpose**: Compiled binary test font artifact for mixed text/color rendering using COLR v0.
- **Important symbols/configuration**:
  - Binary includes `COLR` + `CPAL` with standard TrueType tables.
  - Name string indicates `text-mixed-color`.
- **Dependencies**: FreeType/Harfbuzz/GTK path with COLR v0 support.
- **Integration role**: Real-font fixture used in tests validating legacy COLR layering behavior.
- **Risks**:
  - Same source/binary drift risk as other `.ttf` fixture.
- **Study notes**: Pair with `.ttx` for human-readable intent; compare rendered output with COLR v1 fixture.

---

### `sources/desktop/gtk/testsuite/gsk/fonts/text-mixed-color.ttx`
- **Purpose**: Readable source for COLR v0 color-font fixture plus a few geometry edge-case glyphs.
- **Important symbols/configuration**:
  - Glyphs `.notdef`, `A..H`; mostly rectangular outlines.
  - Extra geometry cases:
    - `G` has outer + inner contour (ring-like box).
    - `H` is narrower with side bearings (`lsb/rsb` in `hmtx`).
  - `COLR` **Version 0**:
    - `D -> B` colorID 0, `E -> C` colorID 1, `F -> C` colorID 2.
  - `CPAL` palette: red/green/blue.
  - `cmap` includes space (`U+0020`) and `A..H`.
- **Dependencies**: FontTools TTX; COLR v0 support in renderer.
- **Integration role**: Baseline/legacy color glyph composition fixture; also exercises metrics/contour differences in mixed runs.
- **Risks**:
  - Like colrv1 TTX, declared `maxp numGlyphs=4` is inconsistent with glyph list and depends on compilation recalculation.
- **Study notes**: Useful control case when debugging whether regressions are generic color-font issues or COLR v1-specific.

