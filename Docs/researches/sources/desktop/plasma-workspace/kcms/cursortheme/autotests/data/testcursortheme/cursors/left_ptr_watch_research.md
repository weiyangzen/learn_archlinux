# Research: sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/left_ptr_watch

Source group: `group-012555-b4622e5a53d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/left_ptr`

- **Purpose**: Primary pointer cursor asset in the dummy test theme; also the key sample cursor KDE uses to detect theme sizes and generate preview icons.
- **Important symbols/config**:
  - Xcursor magic: `Xcur`
  - One TOC entry, image chunk type `0xfffd0002`, subtype (nominal size) `32`
  - Image frame: `width=32`, `height=32`, `xhot=0`, `yhot=0`, `delay=50ms`
  - Pixel payload is uniform (`0xFFFF0000` style ARGB word), effectively solid opaque red.
- **Dependencies**:
  - Generated from `cursors/source/left_ptr.cursor` + `left_ptr.png` via `xcursorgen` (`generate.sh`).
  - Loaded by libXcursor (`XcursorLibraryLoadImage(s)`) in `xcursortheme.cpp`.
- **Integration role**:
  - `XCursorTheme` constructor probes `cursors/left_ptr` to derive available cursor sizes.
  - Preview/icon code falls back to `left_ptr` if other sample cursors are missing.
  - Appium test checks for a red patch in the KCM screenshot; this file is the strongest signal for that assertion.
- **Risks**:
  - Missing/renamed `left_ptr` can break theme size detection and degrade preview behavior.
  - Color/shape changes can make screenshot-based preview tests flaky.
- **Study notes**:
  - Keep filename stable (`left_ptr`) and regenerate via `source/generate.sh` rather than hand-editing binary bytes.

---

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/left_ptr_watch`

- **Purpose**: “Busy + pointer” cursor variant used by preview and runtime cursor replacement paths.
- **Important symbols/config**:
  - Xcursor single-frame image chunk, subtype `32`
  - Frame: `32x32`, hotspot `(0,0)`, `50ms` delay
  - Uniform pixel word pattern corresponds to solid opaque green (`0xFF00FF00`).
- **Dependencies**:
  - Built from `source/left_ptr_watch.cursor` + `left_ptr_watch.png` via `xcursorgen`.
  - Consumed through libXcursor APIs and KDE fallback-name/MD5 mapping logic.
- **Integration role**:
  - Explicitly listed in preview cursor set (`previewwidget.cpp`) and cursor reapply list (`themeapplicator.cpp`).
  - `xcursortheme.cpp` includes a compatibility alternative hash for `left_ptr_watch`.
- **Risks**:
  - If absent, compatibility fallback may mask errors but preview/runtime parity can drift.
  - Wrong hotspot would be visually obvious during busy-pointer transitions.
- **Study notes**:
  - This file is useful for validating Qt/Xcursor name-alternative handling in KDE.

---

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/pointer`

- **Purpose**: Secondary pointer cursor asset for preview coverage of additional standard cursor names.
- **Important symbols/config**:
  - Xcursor image chunk subtype remains nominal `32`
  - Actual frame: `width=30`, `height=30`, hotspot `(0,0)`, `delay=50ms`
  - Pixel payload is uniform and decodes as opaque yellow-like ARGB (`0xFFFFFF00`).
- **Dependencies**:
  - Generated from `source/pointer.cursor` + `pointer.png` (PNG is 30x30 though nominal size line says `32`).
  - Loaded via the same `XCursorTheme::loadImages` path.
- **Integration role**:
  - Included in `PreviewWidget` cursor name list, helping verify non-`left_ptr` cursor loading for the test theme.
- **Risks**:
  - Nominal size (`32`) vs actual bitmap size (`30`) can expose assumptions in code that conflates those fields.
  - Removal may silently fall back to inherited theme cursors (`Inherits=breeze_cursors`), reducing test strictness.
- **Study notes**:
  - Good fixture for testing size-selection semantics (nominal vs actual dimensions).

---

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/wait`

- **Purpose**: Busy/wait cursor asset for preview and runtime cursor reload coverage.
- **Important symbols/config**:
  - Single Xcursor image chunk, subtype `32`
  - Frame: `30x30`, hotspot `(0,0)`, `50ms` delay
  - Uniform pixel payload corresponds to opaque blue (`0xFF0000FF`).
- **Dependencies**:
  - Generated from `source/wait.cursor` + `wait.png` through `xcursorgen`.
  - Loaded by libXcursor; may participate in name fallback (`wait` ↔ `watch`) in KDE.
- **Integration role**:
  - Referenced in both preview cursor list and `themeapplicator.cpp` standard cursor refresh list.
  - Helps validate KDE’s cursor-name compatibility map (`wait` alternative handling in `xcursortheme.cpp`).
- **Risks**:
  - If `wait` is malformed/missing, fallback to `watch` can hide fixture regressions.
  - Hotspot or size changes can cause subtle preview misalignment.
- **Study notes**:
  - Together with `left_ptr_watch`, this is the main fixture for busy-cursor compatibility behavior.

