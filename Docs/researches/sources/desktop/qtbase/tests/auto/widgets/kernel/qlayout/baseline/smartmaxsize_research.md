# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qlayout/baseline/smartmaxsize

Source group: `group-016764-2eca6d4fe59a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qlayout/baseline/smartmaxsize`

### Purpose
Golden baseline for `tst_QLayout::smartMaxSize()` in `tst_qlayout.cpp`.  
It stores expected `qSmartMaxSize(...).width()` results across a Cartesian grid of size-policy, alignment, min/sizeHint/max combinations.

### Data shape and symbols
- 1792 rows = `7 policies * 4 min * 4 max * 4 sizeHint * 4 alignments`.
- 7 columns per row:
  1. `expectedIndex` (0..1791)
  2. horizontal `QSizePolicy::Policy` numeric value
  3. alignment numeric value
  4. `minSize` test input
  5. `sizeHint` test input
  6. `maxSize` test input
  7. expected output width
- Encoded constants:
  - `16777215` = `QWIDGETSIZE_MAX` (unbounded widget max)
  - `524287` = `QLAYOUTSIZE_MAX` (`INT_MAX/256/16`)
- Policy values present (in loop order): `0,1,4,5,7,3,13`  
  (`Fixed, Minimum, Maximum, Preferred, Expanding, MinimumExpanding, Ignored`)
- Alignment values present: `0,1,2,4`  
  (`none, AlignLeft, AlignRight, AlignHCenter`)

### Dependency and integration role
- Consumed by `tst_QLayout::smartMaxSize()` via `QFINDTESTDATA("baseline/smartmaxsize")`.
- Test reads column 7 as expected width and compares against `qSmartMaxSize(...)` from `qlayoutengine.cpp`.
- This directly guards behavior of layout sizing used by `QLayout`, `QWidgetItem`, `QSplitter`, `QScrollArea`, etc.

### Behavioral signal captured
- With horizontal alignment mask set, expected width is typically forced to `QLAYOUTSIZE_MAX` (`524287`).
- With no horizontal alignment and finite `maxSize`, width follows `maxSize`.
- With `maxSize == QWIDGETSIZE_MAX` and non-grow horizontal policy, width collapses to expanded `sizeHint` (`sizeHint.expandedTo(minSize)`).

### Risks
- Baseline is brittle to intentional algorithm tweaks in `qSmartMaxSize`; updates are required after valid behavior changes.
- Only horizontal width is validated (height path and vertical-alignment branch are not covered here).
- Only four alignment cases are covered; mixed horizontal+vertical alignment and other flags are not represented.
- File is manually inspectable but effectively generated data; accidental edits can create noisy regressions.

### Study notes
- Index progression matches nested loop order in test: policy → min → max → sizeHint → alignment.
- Sanity check patterns:
  - Many `524287` rows indicate “alignment allows effectively unbounded layout width.”
  - Rows with policy `0` (`Fixed`) and no align typically mirror constrained `maxSize`/hint behavior.
- If extending coverage, pair this baseline with direct reading of `qSmartMaxSize` logic in `qlayoutengine.cpp` and policy flag definitions in `qsizepolicy.h`.

