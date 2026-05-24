# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_noshadow_1_2.png

Source group: `group-016807-cc753c6eb145`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_noshadow_0_0.png`
- Purpose: Golden 16x16 RGB baseline for `tst_QFrame::testPainting` row `box_noshadow_0_0`.
- Symbols/config: `basename=box_noshadow`, `lineWidth=0`, `midLineWidth=0`, `shape=QFrame::Box`, `shadow=(QFrame::Shadow)0`.
- Dependencies/integration role: Loaded by `QFINDTESTDATA("images/<basename>_<lineWidth>_<midLineWidth>.png")`, compared against `QFrame::grab()` rendered with Fusion style and `qt_fusionPalette()`.
- Risks/study notes: High duplication can mask width-related regressions. Byte group `sha256 26b4ca5a3252...` shared by 8 fixtures.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_noshadow_0_1.png`
- Purpose: Golden baseline for row `box_noshadow_0_1`.
- Symbols/config: `box_noshadow`, `lineWidth=0`, `midLineWidth=1`, `QFrame::Box`, shadow `0`.
- Dependencies/integration role: Same Fusion-style pixel-compare path in `tst_qframe.cpp`.
- Risks/study notes: Same duplicated group as `_0_0`; parameter coverage is weak when bytes are identical. `26b4ca5a3252...` (8 fixtures).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_noshadow_0_2.png`
- Purpose: Golden baseline for row `box_noshadow_0_2`.
- Symbols/config: `box_noshadow`, `lineWidth=0`, `midLineWidth=2`, `QFrame::Box`, shadow `0`.
- Dependencies/integration role: Test-data image consumed by `testPainting()` compare.
- Risks/study notes: Same duplicate set; midline changes are not visually distinguished here. `26b4ca5a3252...` (8 fixtures).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_noshadow_1_0.png`
- Purpose: Golden baseline for row `box_noshadow_1_0`.
- Symbols/config: `lineWidth=1`, `midLineWidth=0`, `shape=Box`, shadow `0`.
- Dependencies/integration role: Fusion-rendered `QFrame` snapshot equality check.
- Risks/study notes: Shared bytes across all `box_noshadow_1_*` and `box_plain_1_*`. `a3c799464c6b...` (6 fixtures).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_noshadow_1_1.png`
- Purpose: Golden baseline for row `box_noshadow_1_1`.
- Symbols/config: `lineWidth=1`, `midLineWidth=1`.
- Dependencies/integration role: Same fixture-loading and pixmap equality path.
- Risks/study notes: Duplicate with `_1_0/_1_2` and plain variants. `a3c799464c6b...` (6 fixtures).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_noshadow_1_2.png`
- Purpose: Golden baseline for row `box_noshadow_1_2`.
- Symbols/config: `lineWidth=1`, `midLineWidth=2`.
- Dependencies/integration role: Used by Fusion baseline compare.
- Risks/study notes: Same shared-byte group; weak sensitivity to `midLineWidth`. `a3c799464c6b...` (6 fixtures).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_noshadow_2_0.png`
- Purpose: Golden baseline for row `box_noshadow_2_0`.
- Symbols/config: `lineWidth=2`, `midLineWidth=0`.
- Dependencies/integration role: Compared directly to rendered `QFrame`.
- Risks/study notes: Very large cross-family duplicate group. `a46a6ef42602...` (24 fixtures).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_noshadow_2_1.png`
- Purpose: Golden baseline for row `box_noshadow_2_1`.
- Symbols/config: `lineWidth=2`, `midLineWidth=1`.
- Dependencies/integration role: Same `QFINDTESTDATA` + `QCOMPARE(pixmap, referencePixmap)` path.
- Risks/study notes: In same 24-file duplicate group; parameter regressions may pass unnoticed. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_noshadow_2_2.png`
- Purpose: Golden baseline for row `box_noshadow_2_2`.
- Symbols/config: `lineWidth=2`, `midLineWidth=2`.
- Dependencies/integration role: Fusion paint output equality check.
- Risks/study notes: Same 24-file duplicate group. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_plain_0_0.png`
- Purpose: Golden baseline for `box_plain_0_0`.
- Symbols/config: `basename=box_plain`, `lineWidth=0`, `midLineWidth=0`, `shape=QFrame::Box`, `shadow=QFrame::Plain`.
- Dependencies/integration role: Fixture for Fusion-style compare in `testPainting()`.
- Risks/study notes: Identical to `box_noshadow_0_*`, plus some raised/sunken zero-width cases. `26b4ca5a3252...` (8).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_plain_0_1.png`
- Purpose: Golden baseline for `box_plain_0_1`.
- Symbols/config: `lineWidth=0`, `midLineWidth=1`, shadow `Plain`.
- Dependencies/integration role: Same rendering test pipeline.
- Risks/study notes: In same 8-file duplicate set; low differential coverage. `26b4ca5a3252...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_plain_0_2.png`
- Purpose: Golden baseline for `box_plain_0_2`.
- Symbols/config: `lineWidth=0`, `midLineWidth=2`.
- Dependencies/integration role: Loaded by computed filename convention.
- Risks/study notes: Duplicate with other width-0 plain/noshadow peers. `26b4ca5a3252...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_plain_1_0.png`
- Purpose: Golden baseline for `box_plain_1_0`.
- Symbols/config: `lineWidth=1`, `midLineWidth=0`.
- Dependencies/integration role: Fusion pixel baseline in `tst_qframe`.
- Risks/study notes: Shared 6-file group with `box_noshadow_1_*`. `a3c799464c6b...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_plain_1_1.png`
- Purpose: Golden baseline for `box_plain_1_1`.
- Symbols/config: `lineWidth=1`, `midLineWidth=1`.
- Dependencies/integration role: Same compare mechanism.
- Risks/study notes: Duplicate group reduces sensitivity to midline variation. `a3c799464c6b...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_plain_1_2.png`
- Purpose: Golden baseline for `box_plain_1_2`.
- Symbols/config: `lineWidth=1`, `midLineWidth=2`.
- Dependencies/integration role: Reference image loaded via naming pattern.
- Risks/study notes: Same 6-file duplicate group. `a3c799464c6b...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_plain_2_0.png`
- Purpose: Golden baseline for `box_plain_2_0`.
- Symbols/config: `lineWidth=2`, `midLineWidth=0`.
- Dependencies/integration role: Fusion output compare.
- Risks/study notes: Part of broad 24-fixture duplicate set crossing `box_*` and `winpanel_*` plain/noshadow. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_plain_2_1.png`
- Purpose: Golden baseline for `box_plain_2_1`.
- Symbols/config: `lineWidth=2`, `midLineWidth=1`.
- Dependencies/integration role: Same pixel-equality integration role.
- Risks/study notes: Same large duplicate set. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_plain_2_2.png`
- Purpose: Golden baseline for `box_plain_2_2`.
- Symbols/config: `lineWidth=2`, `midLineWidth=2`.
- Dependencies/integration role: Same test fixture mechanism.
- Risks/study notes: Same 24-file duplicate set. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_raised_0_0.png`
- Purpose: Golden baseline for `box_raised_0_0`.
- Symbols/config: `shape=QFrame::Box`, `shadow=QFrame::Raised`, widths `0/0`.
- Dependencies/integration role: Baseline compare against Fusion `QFrame` paint.
- Risks/study notes: Shares bytes with generic zero-width baseline group, so raised semantics are weakly isolated. `26b4ca5a3252...` (8).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_raised_0_1.png`
- Purpose: Golden baseline for `box_raised_0_1`.
- Symbols/config: widths `0/1`, `shadow=Raised`.
- Dependencies/integration role: `testPainting()` reference image.
- Risks/study notes: Shared only with `box_sunken_0_1`; easy to accidentally desync raised/sunken expectation pair. `c3ae1e013ee6...` (2).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_raised_0_2.png`
- Purpose: Golden baseline for `box_raised_0_2`.
- Symbols/config: widths `0/2`, `shadow=Raised`.
- Dependencies/integration role: Fusion reference compare.
- Risks/study notes: Shared with `box_sunken_0_2` only; paired maintenance required. `939aecb0408d...` (2).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_raised_1_0.png`
- Purpose: Golden baseline for `box_raised_1_0`.
- Symbols/config: widths `1/0`, `shadow=Raised`.
- Dependencies/integration role: Unique raised baseline for Box shape at this config.
- Risks/study notes: Style/palette shifts will break strict pixel compare. `22140a3eeecc...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_raised_1_1.png`
- Purpose: Golden baseline for `box_raised_1_1`.
- Symbols/config: widths `1/1`, raised.
- Dependencies/integration role: Distinct baseline image consumed by painting test.
- Risks/study notes: Unique bytes; any anti-alias/raster tweak may fail test. `31b5fec456f6...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_raised_1_2.png`
- Purpose: Golden baseline for `box_raised_1_2`.
- Symbols/config: widths `1/2`, raised.
- Dependencies/integration role: Per-row expected result for Box/Raised.
- Risks/study notes: Unique fixture; regenerate coherently with neighboring raised states when style changes. `c345e0b5bf3e...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_raised_2_0.png`
- Purpose: Golden baseline for `box_raised_2_0`.
- Symbols/config: widths `2/0`, raised.
- Dependencies/integration role: Used in Fusion paint regression check.
- Risks/study notes: Unique and pixel-sensitive. `c615aca09d2b...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_raised_2_1.png`
- Purpose: Golden baseline for `box_raised_2_1`.
- Symbols/config: widths `2/1`, raised.
- Dependencies/integration role: One expected image for this exact row.
- Risks/study notes: Unique bytes; strict compare fragility to rendering backend changes. `26f54b66c232...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_raised_2_2.png`
- Purpose: Golden baseline for `box_raised_2_2`.
- Symbols/config: widths `2/2`, raised.
- Dependencies/integration role: Final raised-row fixture in width grid.
- Risks/study notes: Unique fixture; update with full raised matrix, not in isolation. `ffe0133ed6c6...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_sunken_0_0.png`
- Purpose: Golden baseline for `box_sunken_0_0`.
- Symbols/config: `shape=Box`, `shadow=Sunken`, widths `0/0`.
- Dependencies/integration role: Compared to Fusion `QFrame` capture.
- Risks/study notes: Shares generic zero-width bytes; sunken-specific distinction is minimal here. `26b4ca5a3252...` (8).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_sunken_0_1.png`
- Purpose: Golden baseline for `box_sunken_0_1`.
- Symbols/config: widths `0/1`, sunken.
- Dependencies/integration role: Baseline image referenced by row-name convention.
- Risks/study notes: Paired duplicate with `box_raised_0_1`; verify both when editing. `c3ae1e013ee6...` (2).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_sunken_0_2.png`
- Purpose: Golden baseline for `box_sunken_0_2`.
- Symbols/config: widths `0/2`, sunken.
- Dependencies/integration role: Used in strict pixmap compare.
- Risks/study notes: Paired duplicate with `box_raised_0_2`. `939aecb0408d...` (2).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_sunken_1_0.png`
- Purpose: Golden baseline for `box_sunken_1_0`.
- Symbols/config: widths `1/0`, sunken.
- Dependencies/integration role: Unique sunken reference for this width pair.
- Risks/study notes: Pixel-sensitive unique fixture. `588b73960da7...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_sunken_1_1.png`
- Purpose: Golden baseline for `box_sunken_1_1`.
- Symbols/config: widths `1/1`, sunken.
- Dependencies/integration role: Reference in Fusion compare.
- Risks/study notes: Unique bytes, strict rendering-coupled baseline. `4a39e19c7707...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_sunken_1_2.png`
- Purpose: Golden baseline for `box_sunken_1_2`.
- Symbols/config: widths `1/2`, sunken.
- Dependencies/integration role: One row in Box/Sunken 3x3 matrix.
- Risks/study notes: Unique fixture; keep sunken matrix internally consistent. `9a63d9e835e0...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_sunken_2_0.png`
- Purpose: Golden baseline for `box_sunken_2_0`.
- Symbols/config: widths `2/0`, sunken.
- Dependencies/integration role: Compared to current render output.
- Risks/study notes: Unique fixture, sensitive to style painting changes. `66a6f51a93c5...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_sunken_2_1.png`
- Purpose: Golden baseline for `box_sunken_2_1`.
- Symbols/config: widths `2/1`, sunken.
- Dependencies/integration role: Per-row expected image in `testPainting`.
- Risks/study notes: Unique bytes; backend raster differences may cause failures. `1c49f0924d69...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/box_sunken_2_2.png`
- Purpose: Golden baseline for `box_sunken_2_2`.
- Symbols/config: widths `2/2`, sunken.
- Dependencies/integration role: Last Box/Sunken baseline in the matrix.
- Risks/study notes: Unique fixture; update together with related sunken cases. `1beb953922f9...` (1).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_noshadow_0_0.png`
- Purpose: Golden baseline for `winpanel_noshadow_0_0`.
- Symbols/config: `shape=QFrame::WinPanel`, shadow `0`, widths `0/0`.
- Dependencies/integration role: Fusion style paint regression fixture.
- Risks/study notes: In huge duplicate set spanning winpanel/plain/noshadow and some box entries. `a46a6ef42602...` (24).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_noshadow_0_1.png`
- Purpose: Golden baseline for `winpanel_noshadow_0_1`.
- Symbols/config: widths `0/1`, WinPanel + no shadow.
- Dependencies/integration role: Loaded via same filename formula.
- Risks/study notes: Same 24-file duplicate group; weak param discrimination. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_noshadow_0_2.png`
- Purpose: Golden baseline for `winpanel_noshadow_0_2`.
- Symbols/config: widths `0/2`.
- Dependencies/integration role: Used by `QCOMPARE(pixmap, referencePixmap)`.
- Risks/study notes: Same broad duplicate set. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_noshadow_1_0.png`
- Purpose: Golden baseline for `winpanel_noshadow_1_0`.
- Symbols/config: widths `1/0`.
- Dependencies/integration role: Expected output fixture for this row.
- Risks/study notes: Same duplicate set across many configs. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_noshadow_1_1.png`
- Purpose: Golden baseline for `winpanel_noshadow_1_1`.
- Symbols/config: widths `1/1`.
- Dependencies/integration role: Fusion paint compare resource.
- Risks/study notes: Duplicate bytes reduce regression sensitivity. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_noshadow_1_2.png`
- Purpose: Golden baseline for `winpanel_noshadow_1_2`.
- Symbols/config: widths `1/2`.
- Dependencies/integration role: Same image-compare harness role.
- Risks/study notes: Same 24-file duplicate pool. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_noshadow_2_0.png`
- Purpose: Golden baseline for `winpanel_noshadow_2_0`.
- Symbols/config: widths `2/0`.
- Dependencies/integration role: Expected fixture for WinPanel/no-shadow.
- Risks/study notes: Same extensive duplicate group. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_noshadow_2_1.png`
- Purpose: Golden baseline for `winpanel_noshadow_2_1`.
- Symbols/config: widths `2/1`.
- Dependencies/integration role: Loaded/compared in painting test.
- Risks/study notes: Same 24-fixture duplicate group. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_noshadow_2_2.png`
- Purpose: Golden baseline for `winpanel_noshadow_2_2`.
- Symbols/config: widths `2/2`.
- Dependencies/integration role: Same baseline-compare integration.
- Risks/study notes: Same duplicate set; poor separation of width effects. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_plain_0_0.png`
- Purpose: Golden baseline for `winpanel_plain_0_0`.
- Symbols/config: WinPanel + `QFrame::Plain`, widths `0/0`.
- Dependencies/integration role: Compared against Fusion-rendered frame pixmap.
- Risks/study notes: Shared with all `winpanel_noshadow_*` and other files. `a46a6ef42602...` (24).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_plain_0_1.png`
- Purpose: Golden baseline for `winpanel_plain_0_1`.
- Symbols/config: widths `0/1`, shadow `Plain`.
- Dependencies/integration role: Fixture loaded by naming convention.
- Risks/study notes: Same 24-fixture duplicate group. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_plain_0_2.png`
- Purpose: Golden baseline for `winpanel_plain_0_2`.
- Symbols/config: widths `0/2`, plain shadow.
- Dependencies/integration role: Same `testPainting` compare path.
- Risks/study notes: Same duplicate group; low differential power. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_plain_1_0.png`
- Purpose: Golden baseline for `winpanel_plain_1_0`.
- Symbols/config: widths `1/0`.
- Dependencies/integration role: Fusion style expected image.
- Risks/study notes: Same 24-file duplicate group. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_plain_1_1.png`
- Purpose: Golden baseline for `winpanel_plain_1_1`.
- Symbols/config: widths `1/1`.
- Dependencies/integration role: Strict pixel-compare fixture.
- Risks/study notes: Same duplicate group. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_plain_1_2.png`
- Purpose: Golden baseline for `winpanel_plain_1_2`.
- Symbols/config: widths `1/2`.
- Dependencies/integration role: Used by row-specific expected-image lookup.
- Risks/study notes: Same duplicate group. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_plain_2_0.png`
- Purpose: Golden baseline for `winpanel_plain_2_0`.
- Symbols/config: widths `2/0`.
- Dependencies/integration role: Reference for Fusion output equality.
- Risks/study notes: Same duplicate group. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_plain_2_1.png`
- Purpose: Golden baseline for `winpanel_plain_2_1`.
- Symbols/config: widths `2/1`.
- Dependencies/integration role: Same integration mechanism.
- Risks/study notes: Same duplicate group. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_plain_2_2.png`
- Purpose: Golden baseline for `winpanel_plain_2_2`.
- Symbols/config: widths `2/2`.
- Dependencies/integration role: Loaded by generated file name and compared.
- Risks/study notes: Same duplicate group. `a46a6ef42602...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_raised_0_0.png`
- Purpose: Golden baseline for `winpanel_raised_0_0`.
- Symbols/config: `shape=WinPanel`, `shadow=Raised`, widths `0/0`.
- Dependencies/integration role: Fusion paint regression fixture.
- Risks/study notes: Entire family (`*_raised_*_*`) is byte-identical, so width parameters are not visually validated. `4c1ba984c64f...` (9).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_raised_0_1.png`
- Purpose: Golden baseline for `winpanel_raised_0_1`.
- Symbols/config: widths `0/1`, raised.
- Dependencies/integration role: Same compare path.
- Risks/study notes: Same 9-file identical family set. `4c1ba984c64f...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_raised_0_2.png`
- Purpose: Golden baseline for `winpanel_raised_0_2`.
- Symbols/config: widths `0/2`, raised.
- Dependencies/integration role: Per-row reference image.
- Risks/study notes: Same 9-file identical set. `4c1ba984c64f...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_raised_1_0.png`
- Purpose: Golden baseline for `winpanel_raised_1_0`.
- Symbols/config: widths `1/0`.
- Dependencies/integration role: Expected output for row lookup.
- Risks/study notes: Same 9-file identical set. `4c1ba984c64f...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_raised_1_1.png`
- Purpose: Golden baseline for `winpanel_raised_1_1`.
- Symbols/config: widths `1/1`.
- Dependencies/integration role: Pixel compare fixture.
- Risks/study notes: Same 9-file identical set. `4c1ba984c64f...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_raised_1_2.png`
- Purpose: Golden baseline for `winpanel_raised_1_2`.
- Symbols/config: widths `1/2`.
- Dependencies/integration role: Loaded and compared by `testPainting`.
- Risks/study notes: Same 9-file identical set. `4c1ba984c64f...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_raised_2_0.png`
- Purpose: Golden baseline for `winpanel_raised_2_0`.
- Symbols/config: widths `2/0`.
- Dependencies/integration role: Same fixture role in painting regression.
- Risks/study notes: Same 9-file identical set. `4c1ba984c64f...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_raised_2_1.png`
- Purpose: Golden baseline for `winpanel_raised_2_1`.
- Symbols/config: widths `2/1`.
- Dependencies/integration role: Row-matched expected image.
- Risks/study notes: Same 9-file identical set. `4c1ba984c64f...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_raised_2_2.png`
- Purpose: Golden baseline for `winpanel_raised_2_2`.
- Symbols/config: widths `2/2`.
- Dependencies/integration role: Same compare flow.
- Risks/study notes: Same 9-file identical set. `4c1ba984c64f...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_sunken_0_0.png`
- Purpose: Golden baseline for `winpanel_sunken_0_0`.
- Symbols/config: `shape=WinPanel`, `shadow=Sunken`, widths `0/0`.
- Dependencies/integration role: Fusion paint expected image.
- Risks/study notes: Entire `winpanel_sunken` family is byte-identical across all width combos. `e968704e687d...` (9).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_sunken_0_1.png`
- Purpose: Golden baseline for `winpanel_sunken_0_1`.
- Symbols/config: widths `0/1`, sunken.
- Dependencies/integration role: Loaded from filename pattern and compared.
- Risks/study notes: Same family-wide 9-file identity. `e968704e687d...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_sunken_0_2.png`
- Purpose: Golden baseline for `winpanel_sunken_0_2`.
- Symbols/config: widths `0/2`, sunken.
- Dependencies/integration role: Same row-specific compare path.
- Risks/study notes: Same 9-file identity set. `e968704e687d...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_sunken_1_0.png`
- Purpose: Golden baseline for `winpanel_sunken_1_0`.
- Symbols/config: widths `1/0`.
- Dependencies/integration role: Expected image in Fusion baseline test.
- Risks/study notes: Same 9-file identity set. `e968704e687d...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_sunken_1_1.png`
- Purpose: Golden baseline for `winpanel_sunken_1_1`.
- Symbols/config: widths `1/1`.
- Dependencies/integration role: Strict pixmap equality fixture.
- Risks/study notes: Same 9-file identity set. `e968704e687d...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_sunken_1_2.png`
- Purpose: Golden baseline for `winpanel_sunken_1_2`.
- Symbols/config: widths `1/2`.
- Dependencies/integration role: Loaded by computed row filename.
- Risks/study notes: Same 9-file identity set. `e968704e687d...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_sunken_2_0.png`
- Purpose: Golden baseline for `winpanel_sunken_2_0`.
- Symbols/config: widths `2/0`.
- Dependencies/integration role: Same Fusion-render compare role.
- Risks/study notes: Same 9-file identity set. `e968704e687d...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_sunken_2_1.png`
- Purpose: Golden baseline for `winpanel_sunken_2_1`.
- Symbols/config: widths `2/1`.
- Dependencies/integration role: Compared directly with current render output.
- Risks/study notes: Same 9-file identity set. `e968704e687d...`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qframe/images/winpanel_sunken_2_2.png`
- Purpose: Golden baseline for `winpanel_sunken_2_2`.
- Symbols/config: widths `2/2`.
- Dependencies/integration role: Final sunken WinPanel fixture in this matrix.
- Risks/study notes: Same 9-file identity set; width-parameter assertions rely more on `testInitStyleOption()` than these pixels. `e968704e687d...`.

