# Research: sources/desktop/qtbase/tests/manual/qcursor/grab_override/data/monkey_on_64x64.png

Source group: `group-017227-3d5e8b53d95c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/qcursor/grab_override/data/monkey_on_64x64.png`

- **Purpose**
  - Binary image test asset for the Qt manual cursor test area (`qcursor/grab_override`), likely used as a visible cursor/pixmap sample during grab/override behavior checks.

- **Important symbols/configuration observed**
  - PNG signature present (`\x89PNG`).
  - `IHDR` shows **64x64** dimensions (`0x40 x 0x40`).
  - Bit depth/color type bytes indicate **8-bit RGBA** (color type `6`), consistent with alpha-capable cursor imagery.
  - Contains compressed `IDAT` payload and proper `IEND` terminator.

- **Dependencies**
  - Consumed by Qt test code via filesystem path (likely `QPixmap`/`QImage` load in the manual test harness).
  - Depends on PNG codec support in the Qt image stack at runtime.

- **Integration role**
  - Data fixture under `tests/manual`, so it supports **human-verified/manual behavior testing** rather than automated assertions.
  - The fixed `64x64` size suggests it is intentionally chosen to exercise cursor rendering/hotspot/grab visuals at a known resolution.

- **Risks**
  - Binary asset changes are hard to review in diffs; accidental corruption is easy to miss.
  - If test logic assumes this exact size/alpha profile, replacing with different dimensions or opaque image can invalidate manual test expectations.
  - Potential licensing/provenance risk if asset origin is not documented nearby.

- **Study notes**
  - For future validation, confirm width/height/alpha quickly with tools like `file`, `pngcheck`, or ImageMagick `identify`.
  - Cross-check the corresponding manual test source for hotspot coordinates and whether they are hard-coded relative to `64x64`.

