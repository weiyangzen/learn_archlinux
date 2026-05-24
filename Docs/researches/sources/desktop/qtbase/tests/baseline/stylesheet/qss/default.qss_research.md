# Research: sources/desktop/qtbase/tests/baseline/stylesheet/qss/default.qss

Source group: `group-016860-19003998d2b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/default.qss`

- **Purpose**: Empty baseline stylesheet used as a control case (no QSS overrides).
- **Important symbols/config**: None; file is intentionally blank.
- **Dependencies**: Qt stylesheet loader/parser in the test harness; behavior depends entirely on default widget style/theme.
- **Integration role**: Provides a “no custom style” reference point for baseline/visual or behavior comparisons against non-empty QSS files.
- **Risks**:
  - If test logic assumes non-empty content, this can mask setup bugs (false sense of “pass”).
  - Platform/default-style variance can still affect baseline outputs even with empty QSS.
- **Study notes**: Treat as the neutral control when diffing against `dummy.qss` outcomes.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/dummy.qss`

- **Purpose**: Dummy/repro stylesheet (comment references `QTBUG-100433`, mentioning `QToolButton`) used in stylesheet baseline testing.
- **Important symbols/config**:
  - Target selector: `QDummyView` (twice, sets:
    - `alternate-background-color: yellow;`
    - `show-decoration-selected: 1;`)
  - Item subcontrol/state selectors:
    - `QDummyView::item` base border config
    - `QDummyView::item:hover` hover gradient + border
    - `QDummyView::item:selected` selected border
    - `QDummyView::item:selected:active` active-selected gradient
    - `QDummyView::item:selected:!active` inactive-selected gradient
  - Uses `qlineargradient(...)` and stateful pseudo-classes (`:hover`, `:selected`, `:active`, `:!active`).
- **Dependencies**:
  - Qt Style Sheet engine support for item-view subcontrols and pseudo-state resolution.
  - A test widget/class matching `QDummyView` with `::item` support (item-view-like behavior).
- **Integration role**: Exercises parsing and rendering of layered rules, state precedence, and gradient/border transitions in baseline tests; likely tied to regression coverage for stylesheet-related bug behavior.
- **Risks**:
  - Comment says `QToolButton` but rules target `QDummyView`, which can confuse intent if test metadata is unclear.
  - Duplicate `QDummyView` blocks rely on additive behavior; future edits can accidentally override/fragment expectations.
  - Visual baselines may be sensitive to rendering/platform differences (gradients/AA).
- **Study notes**:
  - Verify selector match path (`QDummyView` class/object usage) in test code.
  - Check rule precedence between `selected`, `selected:active`, and `selected:!active`.
  - Confirm whether this file is strictly a parser regression repro vs. pixel-baseline oracle.

