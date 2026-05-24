# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/marble.xpm

Source group: `group-016163-5720eab68c01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/marble.xpm`

- **Purpose**: Large XPM fixture image used to exercise Qt image read/write round-trips for XPM in `qimagewriter` tests.
- **Important symbols/configuration**:
  - C-style XPM payload: `static char *dummy[] = { ... }`.
  - Header line: `"240 240 86 2"` → width `240`, height `240`, `86` palette entries, `2` chars/pixel.
  - Palette is grayscale-heavy (`#959595` … `#f2f2f2`), keyed by 2-char tokens (e.g., `Qt`, `#t`, `.0`).
  - Pixel raster is encoded as quoted strings after the palette.
- **Dependencies**:
  - XPM parser/handler in Qt image I/O (`QImageReader`/`QImageWriter` path).
  - Test harness file discovery (`images/` fixture directory).
- **Integration role**:
  - Registered in `tst_QImageWriter::writeImage_data()` as row `"XPM: marble"` with format `"xpm"` and `lossy=false`; expected to survive read→write→read equality checks.
- **Risks**:
  - Manual edits can silently break XPM invariants (palette count, per-row length, chars/pixel).
  - Because it is large and dense text, merge/conflict resolution is error-prone.
  - Uses non-`const` pointer style (`char *`) in payload text; harmless as fixture text, but stylistically old.
- **Study notes**:
  - Treat as canonical golden data, not code to refactor.
  - If regeneration is needed, validate exact dimensions/palette count and run round-trip test immediately.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/ship63.pbm`

- **Purpose**: PBM fixture for 1-bit image format coverage in `qimagewriter` tests.
- **Important symbols/configuration**:
  - Magic number `P4` (binary PBM).
  - Size line `22 34` → width `22`, height `34`.
  - Binary bitmap payload follows header (not UTF-8 text; expected to look garbled in text viewers).
- **Dependencies**:
  - Qt PBM codec path for reading and writing.
  - Correct binary-safe file handling in repo/tooling.
- **Integration role**:
  - Registered as `"PBM: ship63"` with format `"pbm"` and `lossy=true`; test compares format/depth rather than exact pixel equality after round-trip.
- **Risks**:
  - Easy corruption if edited in text mode (newline conversion, encoding conversion, truncation of NUL/high-bit bytes).
  - Binary diff readability is poor; accidental changes are hard to review.
- **Study notes**:
  - Open/inspect with binary-safe tools (`xxd`, image viewers), not regular text editors.
  - Preserve exact header + raw payload layout when copying/moving.

Reference used for integration mapping: https://codebrowser.dev/qt5/qtbase/tests/auto/gui/image/qimagewriter/tst_qimagewriter.cpp.html

