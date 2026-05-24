# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagereader/baseline/semitransparent.png

Source group: `group-016152-e08c693f4b51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/baseline/35floppy.png`

- **Purpose**
  - Golden baseline image for `35floppy.ico` in `pixelCompareWithBaseline` (`tst_qimagereader.cpp` rows at lines 1835, 1841+).
  - Used to verify deterministic ICO decode output after conversion to `QImage::Format_ARGB32_Premultiplied` (lines 1857, 1864-1866).

- **Important symbols/config**
  - Baseline path is synthesized as `baseline/<ico-base>.png` (line 1858), so this file must stay named `35floppy.png`.
  - Build includes all `baseline/*` via CMake `TESTDATA` glob (`CMakeLists.txt` lines 19-22, 32).

- **Dependencies**
  - Runtime: `QImage::load()` for both ICO input and PNG baseline, plus image format plugins.
  - Test harness data lookup starts from `QFINDTESTDATA("images/")` (line 205); baseline is loaded by relative path during test execution.

- **Integration role**
  - Acts as pixel oracle for ICO plugin regression detection.
  - Metadata: PNG RGBA, 32x32, non-interlaced; size 329 bytes; sha256 `55dbc2654ad7a2eb255bbc6351d99a67088bdee7ecc1aaf06cf6478349c9eadd`.

- **Risks**
  - Local tree currently lacks `.ico` fixtures under this `qimagereader/images` directory, so this test path can fail/skip depending on plugin/data availability.
  - Any silent baseline refresh (the disabled `icoImg.save(...)` block at lines 1859-1861) can mask decoder regressions if done without review.

- **Study notes**
  - Small baseline likely emphasizes palette/mask edge behavior from legacy ICO content (`"16px,32px - 16 colors"` row label).


## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/baseline/connect.png`

- **Purpose**
  - Golden baseline for `connect.ico` (`pixelCompareWithBaseline_data` line 1838).

- **Important symbols/config**
  - Filename coupling is strict through `fi.baseName()` mapping (line 1858), so `connect.png` is contract-bound to `connect.ico`.
  - Included as testdata through `baseline/*` CMake glob (lines 19-22).

- **Dependencies**
  - ICO decoder plugin output is compared bytewise-as-image after ARGB32 premultiply conversion.
  - Depends on Qt image IO stack and exact composition semantics.

- **Integration role**
  - High-resolution oracle likely stress-testing large-icon decode path.
  - Metadata: PNG RGBA, 256x256, non-interlaced; size 12,943 bytes; sha256 `fd7db74cde1c0c0738bd566eeac8be7a554e8cee79dd7008787c5f8383d4a5c1`.

- **Risks**
  - Large baseline can produce fragile diffs across decoder behavior changes (e.g., alpha premultiplication, mask handling).
  - Missing source ICO in this local directory suggests cross-module data dependency or incomplete checkout; impacts reproducibility.

- **Study notes**
  - Row label typo `"sightlybrokenIconHeader"` indicates this case targets malformed/quirky ICO header handling, not just nominal decode.


## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/baseline/kde_favicon.png`

- **Purpose**
  - Golden baseline for `kde_favicon.ico` (`pixelCompareWithBaseline_data` line 1837).

- **Important symbols/config**
  - Loaded and compared in `pixelCompareWithBaseline()` under ARGB32 premultiplied format normalization.
  - Test packaging via CMake `TESTDATA` baseline glob.

- **Dependencies**
  - Requires ICO plugin behavior compatible with historical favicon quirks.
  - Comparison is strict `QCOMPARE(baseImg, icoImg)` (line 1866), no tolerance.

- **Integration role**
  - Regression guard for slightly broken BMP-header-in-ICO scenario (`"slightlybrokenBMPHeader"` label).
  - Metadata: PNG RGBA, 16x16, non-interlaced; size 514 bytes; sha256 `3013f2bb585cadc4d5b8b44e02c504abc6e0110db852344e295e9f765af72439`.

- **Risks**
  - Tiny icon cases can hide off-by-one alpha or channel order bugs if baseline is replaced casually.
  - Same local fixture-availability issue as other ICO baseline pairs.

- **Study notes**
  - Good candidate when auditing decoder tolerance for malformed-but-common desktop icon files.


## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/baseline/semitransparent.png`

- **Purpose**
  - Golden baseline for `semitransparent.ico` (`pixelCompareWithBaseline_data` line 1836).

- **Important symbols/config**
  - Name-bound via `baseline/<base>.png` construction; must remain `semitransparent.png`.
  - Included in test bundle via `baseline/*`.

- **Dependencies**
  - Depends on correct alpha decode and premultiplied conversion consistency.
  - Requires ICO support in runtime image plugins.

- **Integration role**
  - Explicit alpha-behavior oracle for semitransparent icon decoding.
  - Metadata: PNG RGBA, 48x48, non-interlaced; size 545 bytes; sha256 `6e145ce5345aff62e1b88d3da3410cab746c1dbff5cf77765db721c8de241874`.

- **Risks**
  - Most sensitive case to premultiply/rounding differences between plugin implementations.
  - If plugin missing, test logic can only warn until mixed success occurs (see `enteredCount/loadFailCount` logic lines 1845-1849, 1868-1872).

- **Study notes**
  - Prioritize this file when investigating alpha regressions in ICO reader changes.

