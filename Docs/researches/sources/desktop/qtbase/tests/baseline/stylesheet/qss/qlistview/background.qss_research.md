# Research: sources/desktop/qtbase/tests/baseline/stylesheet/qss/qlistview/background.qss

Source group: `group-016862-a148c9d41c6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qlistview/background.qss`

**Purpose**
- Minimal Qt stylesheet baseline case to verify `QAbstractItemView` item styling when the item matches the `:only-one` pseudo-state.
- Expected visual outcome: a lone item in the view renders with a red background.

**Important symbols / configuration**
- `QAbstractItemView::item`: targets delegate-painted item subcontrols in item views (e.g., `QListView`-like classes).
- `:only-one`: pseudo-state indicating exactly one item is present/eligible in the view.
- `background-color: red;`: test assertion surface for style engine behavior.

**Dependencies**
- Qt Style Sheet engine support for item-view pseudo-states.
- Baseline test harness that loads this `.qss` and compares rendered output.
- Underlying item model/view state must produce a single-item condition to activate rule.

**Integration role**
- Acts as a focused regression/behavior fixture in `qtbase` stylesheet baseline tests.
- Complements other QSS baseline files by isolating one selector/state combination for deterministic rendering checks.

**Risks / edge cases**
- `:only-one` behavior can vary if test data accidentally includes hidden/filtered items.
- Rendering differences across platforms/styles may affect baseline image comparisons if antialiasing/theme interactions are not controlled.
- Color keyword `red` is unambiguous, but baseline diffs may still be sensitive to color management or compositor differences.

**Study notes**
- Useful as a canonical example of item pseudo-state targeting in QSS.
- When debugging failures, first verify the model truly contains one visible item and that selector specificity is not overridden by another rule.

