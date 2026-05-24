# Research: sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/source/left_ptr_watch.cursor

Source group: `group-012556-15547f7f56ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/source/generate.sh`
- **Purpose**: Batch-convert all `*.cursor` spec files in this directory into compiled X cursor files for test data.
- **Important symbols/config**:
  - `find . -type f -name "*.cursor"`: discovers cursor spec inputs recursively.
  - `xcursorgen {} "../$(basename {} .cursor)"`: builds output one level up, named after spec basename.
- **Dependencies**: `bash`, `find`, `sh`, and `xcursorgen` (from Xcursor tooling).
- **Integration role**: Build helper for autotest fixture generation under `testcursortheme/cursors`.
- **Risks**:
  - Assumes `xcursorgen` is installed and in `PATH`.
  - Writes to `../`; running from unexpected cwd can place outputs incorrectly.
  - No strict error handling (`set -e` absent).
- **Study notes**: This script encodes the fixture production contract: `.cursor` text specs + PNGs are source-of-truth, compiled cursor binaries are derived artifacts.

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/source/left_ptr.cursor`
- **Purpose**: Cursor spec for `left_ptr`.
- **Important symbols/config**: `32 0 0 left_ptr.png` (size `32`, hotspot `(0,0)`, image file).
- **Dependencies**: Parsed by `xcursorgen`; depends on `left_ptr.png`.
- **Integration role**: Provides test mapping for a standard pointer cursor name.
- **Risks**: Hotspot or size mismatch vs image would create inaccurate click point behavior in tests.
- **Study notes**: Format is minimal, single-frame spec.

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/source/left_ptr.png`
- **Purpose**: Raster source image for `left_ptr.cursor`.
- **Important symbols/config** (from PNG header):
  - `IHDR`: `32x32`, bit depth `8`, color type `2` (RGB, no alpha channel in header).
  - Contains embedded `iCCP` profile chunk.
- **Dependencies**: Consumed by `xcursorgen` via `left_ptr.cursor`.
- **Integration role**: Visual asset used to compile cursor fixture.
- **Risks**: If transparency is expected by tests, RGB-only encoding can matter.
- **Study notes**: Binary content; behavioral relevance is mainly dimensions + availability.

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/source/left_ptr_watch.cursor`
- **Purpose**: Cursor spec for `left_ptr_watch`.
- **Important symbols/config**: `32 0 0 left_ptr_watch.png`.
- **Dependencies**: `xcursorgen`; `left_ptr_watch.png`.
- **Integration role**: Test fixture for hybrid pointer/busy cursor aliasing behavior.
- **Risks**: Same hotspot/size consistency concerns as other specs.
- **Study notes**: Mirrors `left_ptr` spec shape, likely for name-resolution testing.

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/source/left_ptr_watch.png`
- **Purpose**: Raster source image for `left_ptr_watch.cursor`.
- **Important symbols/config**:
  - `IHDR`: `32x32`, bit depth `8`, color type `2` (RGB).
  - Includes `iCCP` profile.
- **Dependencies**: Used by `xcursorgen` through the `.cursor` spec.
- **Integration role**: Visual fixture paired to the `left_ptr_watch` cursor name.
- **Risks**: Image/header inconsistencies could break generation or produce unintended cursor output.
- **Study notes**: Structurally similar metadata footprint to `left_ptr.png`.

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/source/pointer.cursor`
- **Purpose**: Cursor spec for `pointer`.
- **Important symbols/config**: `32 0 0 pointer.png`.
- **Dependencies**: `xcursorgen`; `pointer.png`.
- **Integration role**: Adds alternate pointer-name fixture to test theme name coverage.
- **Risks**: Declared size `32` with non-32 image dimensions may rely on generator scaling/handling.
- **Study notes**: Good candidate to verify how tests treat declared size vs actual bitmap size.

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/source/pointer.png`
- **Purpose**: Raster source image for `pointer.cursor`.
- **Important symbols/config**:
  - `IHDR`: `30x30` (`0x1e`), bit depth `8`, color type `2` (RGB).
  - Includes `iCCP` profile.
- **Dependencies**: Consumed by `xcursorgen`.
- **Integration role**: Pointer visual asset in autotest fixture set.
- **Risks**: Dimension mismatch with `.cursor` declared size (`32`) may be intentional edge-case coverage.
- **Study notes**: Compare generation output against `left_ptr` path to confirm scaling/padding behavior.

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/source/wait.cursor`
- **Purpose**: Cursor spec for `wait`.
- **Important symbols/config**: `32 0 0 wait.png`.
- **Dependencies**: `xcursorgen`; `wait.png`.
- **Integration role**: Busy/wait cursor fixture for theme lookup tests.
- **Risks**: Same declared-size vs actual-image-size concern as `pointer.cursor`.
- **Study notes**: Together with `pointer`, likely tests cursor-name substitution/alias groups.

### `sources/desktop/plasma-workspace/kcms/cursortheme/autotests/data/testcursortheme/cursors/source/wait.png`
- **Purpose**: Raster source image for `wait.cursor`.
- **Important symbols/config**:
  - `IHDR`: `30x30`, bit depth `8`, color type `2` (RGB).
  - Includes `iCCP` profile.
- **Dependencies**: Input to `xcursorgen`.
- **Integration role**: Wait-cursor visual fixture.
- **Risks**: If downstream expects alpha or exact 32x32, this file can expose handling differences.
- **Study notes**: Metadata pattern matches `pointer.png`; likely intentionally parallel test assets.

