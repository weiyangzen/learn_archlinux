# Research: sources/desktop/qtbase/tests/baseline/stylesheet/qss/qheaderview/selectedFontWeight.qss

Source group: `group-016861-0b891cef815a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qheaderview/selectedFontWeight.qss`

**Purpose**
- Baseline QSS test input for `QHeaderView` section styling, focused on how `font-weight` resolves across pseudo-states (`:checked`, `:first`) and overlapping font properties.

**Important symbols / configuration**
- `QHeaderView::section` (base rule):
  - `background-color: red`
  - `font-size: 10px`
- `QHeaderView::section:checked` (state rule):
  - `background-color: green`
  - `font-size: 20px`
  - `font-weight: bold`
- `QHeaderView::section:first` (positional pseudo-state):
  - `background-color: yellow`
  - `font-size: 20px`
  - `font-weight: normal`

**Dependencies**
- Qt Style Sheet engine support for:
  - `QHeaderView::section` subcontrol
  - pseudo-states `:checked` and `:first`
  - font property parsing (`font-size`, `font-weight`)
- Test harness/baseline comparison machinery in `qtbase/tests/baseline/stylesheet`.

**Integration role**
- Acts as a fixture used by stylesheet baseline tests to verify rendering/property precedence for header sections.
- Likely paired with expected visual outputs (images or reference baselines) to detect regressions in selector matching or font-weight application.

**Risks / edge cases**
- Ambiguity when a section is both `:first` and `:checked`; both rules have similar specificity, so effective style may depend on Qt’s selector resolution/order behavior.
- `font-size` and `font-weight` changes together can obscure whether a mismatch is due to weight handling or broader font recomputation.
- `:checked` behavior may vary with header/checkable state setup in test driver code (not shown here).

**Study notes**
- Verify expected precedence explicitly in associated baseline outputs, especially for first section if it can be checked.
- Cross-check whether Qt treats rule order as tiebreaker for equal-specificity pseudo-state selectors in this test family.
- Compare with neighboring `qheaderview` QSS cases to isolate intent (weight-only vs multi-property overrides).

