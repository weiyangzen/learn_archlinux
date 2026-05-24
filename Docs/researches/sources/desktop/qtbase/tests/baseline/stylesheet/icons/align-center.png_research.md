# Research: sources/desktop/qtbase/tests/baseline/stylesheet/icons/align-center.png

Source group: `group-016859-70f145b9a2f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/baseline/stylesheet/icons/align-center.png`
- **Purpose:** Baseline icon asset for stylesheet/widget rendering tests; used as a menu action icon labeled `"Center"` in `tst_baseline_stylesheet.cpp`.
- **Important symbols/config:** PNG, `512x512`, `8-bit RGBA`, non-interlaced, ~`1495` bytes; contains `tEXtSoftware=Adobe ImageReady`.
- **Dependencies:** Must be present in both resource manifests: `icons.qrc` and `CMakeLists.txt` (`qt6_add_resources`).
- **Integration role:** Loaded via Qt resource URL `:/icons/align-center.png` when constructing `QMenu` actions for `QToolButton` popup-mode baseline snapshots.
- **Risks:** If removed/renamed or omitted from either manifest, runtime icon loading silently degrades and baseline images can shift; binary diffs are hard to review semantically.
- **Study notes:** Small file size suggests a simple glyph with heavy compression; likely intentionally stable for visual baseline comparisons.

### `sources/desktop/qtbase/tests/baseline/stylesheet/icons/align-left.png`
- **Purpose:** Baseline icon asset used for `"Left"` menu action in the same `QToolButton` popup baseline scenario.
- **Important symbols/config:** PNG, `512x512`, `8-bit RGBA`, non-interlaced, ~`1496` bytes; includes `tEXtSoftware=Adobe ImageReady`.
- **Dependencies:** Declared in `icons.qrc` and in `qt6_add_resources(...)` in `CMakeLists.txt`.
- **Integration role:** Referenced as `QIcon(":/icons/align-left.png")` in `tst_baseline_stylesheet.cpp`; contributes to snapshot content for style regressions.
- **Risks:** Resource path coupling (`:/icons/...`) means filename/path changes require synchronized updates in C++, qrc, and CMake.
- **Study notes:** Nearly identical size to `align-center/right` indicates a coordinated icon set intended for deterministic rendering tests.

### `sources/desktop/qtbase/tests/baseline/stylesheet/icons/align-right.png`
- **Purpose:** Baseline icon asset used for `"Right"` menu action in stylesheet baseline tests.
- **Important symbols/config:** PNG, `512x512`, `8-bit RGBA`, non-interlaced, ~`1595` bytes; includes `tEXtSoftware=Adobe ImageReady`.
- **Dependencies:** Same resource pipeline (`icons.qrc` + `qt6_add_resources`).
- **Integration role:** Loaded by `QIcon(":/icons/align-right.png")` in `tst_baseline_stylesheet.cpp` during `QToolButton` visual snapshot generation.
- **Risks:** Slightly larger than left/center, so image-content changes are not obvious from size alone; visual baseline failures may appear far from the change site.
- **Study notes:** Part of a 3-icon alignment trio used to populate menu actions, ensuring menu/popup icon rendering is exercised.

### `sources/desktop/qtbase/tests/baseline/stylesheet/icons/arrow-up.png`
- **Purpose:** Core arrow image used by stylesheet pseudo-controls (`menu-indicator`, `menu-arrow`, `up/down/left/right-arrow`) in QToolButton QSS baseline cases.
- **Important symbols/config:** PNG, `512x512`, `8-bit RGBA`, non-interlaced, ~`5935` bytes; has `sBIT` and `pHYs` chunks (extra metadata beyond basic IHDR/IDAT).
- **Dependencies:** Packaged via `icons.qrc` and `qt6_add_resources`; referenced repeatedly in `qss/qtoolbutton/styled.qss` and `styled_no_border.qss`.
- **Integration role:** Bound through `image: url(:/icons/arrow-up.png);` across multiple pseudo-elements/states, driving baseline comparisons for subcontrol placement/sizing/background interactions.
- **Risks:** Single shared asset for many selectors creates high blast radius; edits can alter multiple baseline outputs at once and mask selector-specific regressions.
- **Study notes:** Despite name, intentionally reused for all arrow directions in QSS, indicating tests focus on stylesheet plumbing/layout behavior rather than directional icon semantics.

