# Research: sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtreeview/transparentBackgroundNoBorderForBranchIndicator.qss

Source group: `group-016866-76f9fb865941`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtreeview/NoBackgroundNoBorderForBranchIndicator.qss`
- **Purpose:** Minimal style case for tree items with only an explicit border, likely to verify default branch-indicator/background behavior is preserved.
- **Important symbols/config:** `QTreeWidget::item { border: 1px solid #32ff44; }`
- **Dependencies:** Qt Style Sheet engine; applies to `QTreeWidget` item subcontrol rendering.
- **Integration role:** Baseline input for Qt stylesheet rendering tests under `qtreeview`.
- **Risks:** File name suggests branch-indicator behavior, but rule targets `::item` only; test intent depends on harness/scenario setup.
- **Study notes:** Useful as a control case when comparing against variants that set `background-color`.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtreeview/showDecorationSelected.qss`
- **Purpose:** Validate selection rendering when decoration selection is enabled.
- **Important symbols/config:** `QTreeView { show-decoration-selected: 1 }`
- **Dependencies:** `QTreeView` stylesheet property support (`show-decoration-selected`).
- **Integration role:** Single-property regression check for selection + decoration interaction.
- **Risks:** Uses numeric boolean (`1`) instead of `true`; behavior relies on Qt property coercion.
- **Study notes:** Good reference for property-only test fixtures with no item/branch overrides.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtreeview/styledIndicators.qss`
- **Purpose:** State-matrix styling for checkbox/radio indicators in tree widgets.
- **Important symbols/config:**  
  - `QTreeWidget::indicator:indeterminate { background: red }`  
  - `:indeterminate:disabled { background: pink }`  
  - `:checked { background: green }`  
  - `:checked:disabled { background: lightgreen }`  
  - `:unchecked { background: blue }`  
  - `:unchecked:disabled { background: lightblue }`
- **Dependencies:** Indicator pseudo-states (`checked`, `unchecked`, `indeterminate`, `disabled`) and delegate-driven indicator painting.
- **Integration role:** Verifies state-specific selector resolution and disabled-state override precedence.
- **Risks:** Trailing `;` after final `}` (`};`) is unusual and may depend on parser tolerance.
- **Study notes:** Strong example for pseudo-state specificity in QSS.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtreeview/styledItem.qss`
- **Purpose:** Combined test for generic item background plus tree indicator checked styling.
- **Important symbols/config:**  
  - `QAbstractItemView::item { background: grey; }`  
  - `QTreeWidget::indicator:checked { background: green }`
- **Dependencies:** Inheritance/selector matching across base class (`QAbstractItemView`) and concrete widget (`QTreeWidget`).
- **Integration role:** Confirms that broad item styling and specific indicator styling coexist.
- **Risks:** Broad selector may affect multiple item views in shared test contexts.
- **Study notes:** Demonstrates layering of generic and specialized selectors.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtreeview/styledSelection.qss`
- **Purpose:** Exercise alternating rows, decoration-selected behavior, active selection gradient, and branch styling.
- **Important symbols/config:**  
  - `alternate-background-color: yellow;`  
  - `show-decoration-selected: 1;`  
  - `QTreeView::item:selected:active` with `qlineargradient(...)`  
  - `QTreeView::branch { border: 2px }`
- **Dependencies:** Active selection state, gradient parsing, branch subcontrol styling, alternating-row rendering.
- **Integration role:** Multi-feature integration baseline for selection/branch visuals.
- **Risks:** `border: 2px` omits style/color; may render as no visible border depending on defaults.
- **Study notes:** Good for studying interaction between selection painting and row alternation.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtreeview/transparentBackgroundNoBorderForBranchIndicator.qss`
- **Purpose:** Variant of item-border test with explicit transparent item background.
- **Important symbols/config:**  
  - `border: 1px solid #32ff44;`  
  - `background-color: transparent;`
- **Dependencies:** Alpha/transparent color handling in item paint path.
- **Integration role:** Baseline for transparency behavior vs branch indicator/background defaults.
- **Risks:** Transparent item background can expose parent/alternate colors, making expected output sensitive to container config.
- **Study notes:** Compare directly against `validBackground...` and `NoBackground...` variants.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtreeview/transparentItemBackgroundOnAlternating.qss`
- **Purpose:** Test item-level semi-transparent background over alternating row + view background colors.
- **Important symbols/config:**  
  - `qproperty-alternatingRowColors: true;`  
  - `alternate-background-color: fuchsia;`  
  - `background-color: orange;`  
  - `QTreeView::item { background-color: "#A00000FF"; color: #3C3C3C; padding: 2px; }`
- **Dependencies:** Dynamic Qt property assignment via `qproperty-*`, ARGB color parsing, item padding/text color rendering.
- **Integration role:** Checks composition order between viewport background, alternate row color, and per-item translucent fill.
- **Risks:** Quoted color literal (`"#A00000FF"`) and 8-digit format may be parser-version sensitive.
- **Study notes:** Useful case for alpha blending and row alternation interactions.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtreeview/validBackgroundNoBorderForBranchIndicator.qss`
- **Purpose:** Item-border test variant with explicit opaque item background.
- **Important symbols/config:**  
  - `border: 1px solid #32ff44;`  
  - `background-color: orange;`
- **Dependencies:** Standard item background fill + border rendering in `QTreeWidget`.
- **Integration role:** Opaque-background counterpart to transparent/no-background fixtures for differential baseline comparison.
- **Risks:** Similar naming mismatch risk as related files: rule targets `::item`, while file name references branch indicator behavior.
- **Study notes:** Best used as “known visible background” anchor in triad comparisons.

