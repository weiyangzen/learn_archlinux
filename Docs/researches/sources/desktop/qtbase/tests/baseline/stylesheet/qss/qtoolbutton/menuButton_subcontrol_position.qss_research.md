# Research: sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtoolbutton/menuButton_subcontrol_position.qss

Source group: `group-016865-bcc819424461`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtoolbutton/menuButton_no_border.qss`
- **Purpose:** Minimal rule to remove border from `QToolButton::menu-button` subcontrol in baseline rendering tests.
- **Important symbols/configuration:** `QToolButton::menu-button { border: none }`.
- **Dependencies:** Qt Style Sheet parser; `QToolButton` with menu-button subcontrol (typically split/tool menu behavior).
- **Integration role:** Isolates menu-button border behavior from other style variables for visual regression comparison.
- **Risks:** Very narrow scope; if parent `QToolButton` has visible border, only subcontrol border changes, which can create edge seams.
- **Study notes:** Good control case for verifying subcontrol-only styling precedence.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtoolbutton/menuButton_subcontrol_padding.qss`
- **Purpose:** Test interaction between button padding, popup-mode-specific right padding, and menu-indicator placement.
- **Important symbols/configuration:** Base `QToolButton` border/background/padding; attribute selector `QToolButton[popupMode=InstantPopup] { padding-right: 75px; }`; `QToolButton::menu-indicator { subcontrol-position: right; }`.
- **Dependencies:** Dynamic/property selector support (`popupMode`), subcontrol layout engine, padding box calculations.
- **Integration role:** Exercises layout allocation path for indicator/menu area in InstantPopup mode.
- **Risks:** Trailing `};` after `QToolButton::menu-indicator` block is syntactically suspicious and may rely on parser tolerance; large `padding-right` can mask real indicator alignment issues.
- **Study notes:** Useful for checking whether indicator positioning is computed from padded content area vs outer box.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtoolbutton/menuButton_subcontrol_position.qss`
- **Purpose:** Validate explicit menu-indicator anchoring with origin control.
- **Important symbols/configuration:** `subcontrol-position: right center;` plus `subcontrol-origin: padding;`.
- **Dependencies:** Subcontrol positioning/origin implementation in Qt style engine.
- **Integration role:** Focused baseline for geometric placement independent of color/border styling noise.
- **Risks:** Behavior can differ if padding is zero/default vs customized in test harness; may look unchanged in some themes.
- **Study notes:** Critical pair to study: `subcontrol-origin` determines reference rectangle, `subcontrol-position` determines anchor point.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtoolbutton/no_border.qss`
- **Purpose:** Minimal no-border baseline.
- **Important symbols/configuration:** Bare declaration `border: none` (no selector).
- **Dependencies:** How the test harness injects this snippet (must be scoped by caller/target widget context).
- **Integration role:** Likely used as an include/snippet-style baseline to strip borders globally for a test case.
- **Risks:** Invalid as a standalone stylesheet rule in standard QSS grammar (missing selector); meaning depends on external wrapping/context.
- **Study notes:** Confirm loader path: whether file is concatenated into a selector block elsewhere.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtoolbutton/styled.qss`
- **Purpose:** Comprehensive styled baseline for `QToolButton` menu subcontrols and directional arrow pseudo-elements.
- **Important symbols/configuration:**  
  - `QToolButton::menu-button` border/radius/width.  
  - `QToolButton::menu-indicator` custom image + size + `subcontrol-position`.  
  - `::menu-arrow`, `::down-arrow`, `::up-arrow`, `::left-arrow`, `::right-arrow` image/background overrides; right-arrow explicit size/position.
- **Dependencies:** Resource image `:/icons/arrow-up.png`; Qt pseudo-element support for tool button arrows and menu indicator.
- **Integration role:** Broad regression surface for subcontrol painting, sizing, and directional state rendering.
- **Risks:** Single image reused for all directions may hide orientation-specific rendering defects; fixed widths can clip in high-DPI/scaled contexts.
- **Study notes:** Good file to trace precedence/order interactions among related pseudo-elements.

### `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qtoolbutton/styled_no_border.qss`
- **Purpose:** Variant of `styled.qss` with base `QToolButton { border: none }` to isolate subcontrol styling without outer frame.
- **Important symbols/configuration:** Same menu-button/menu-indicator/arrow rules as `styled.qss`, plus top-level border removal.
- **Dependencies:** Same image resource and pseudo-element support as styled variant.
- **Integration role:** A/B baseline against `styled.qss` to verify how parent border removal affects subcontrol geometry/paint boundaries.
- **Risks:** Removing parent border can shift perceived alignment of menu-button border/radius; still depends on fixed pixel sizes.
- **Study notes:** Compare against `styled.qss` screenshots to detect coupling between parent frame metrics and subcontrol placement.

