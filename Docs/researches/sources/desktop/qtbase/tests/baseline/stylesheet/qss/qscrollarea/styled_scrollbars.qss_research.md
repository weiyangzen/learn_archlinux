# Research: sources/desktop/qtbase/tests/baseline/stylesheet/qss/qscrollarea/styled_scrollbars.qss

Source group: `group-016863-dc44c1e47bad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qscrollarea/no_border.qss`
- **Purpose**: Minimal baseline style input to verify a border-removal case in stylesheet rendering tests (likely for a `QScrollArea` target in the test harness).
- **Important symbols/configuration**: Single declaration `border: none`.
- **Dependencies**: Qt Style Sheet parser/interpreter and whatever test code applies this stylesheet to a widget instance.
- **Integration role**: Acts as a tiny control fixture in baseline comparisons; useful for isolating border painting behavior from other style effects.
- **Risks**:  
  - Context-dependent semantics: with no selector, effect depends on how the stylesheet is attached in test code.  
  - Very narrow coverage: only tests border suppression, not subcontrols or scrollbar visuals.
- **Study notes**: Confirm in corresponding test driver which widget receives this stylesheet and whether expected baseline checks frame width or pixel output.

### FILE: `sources/desktop/qtbase/tests/baseline/stylesheet/qss/qscrollarea/styled_scrollbars.qss`
- **Purpose**: Comprehensive scrollbar skin for baseline testing of horizontal/vertical `QScrollBar` subcontrols, likely within `QScrollArea` scenarios.
- **Important symbols/configuration**:  
  - Root selectors: `QScrollBar:horizontal`, `QScrollBar:vertical` with explicit border/background/size/margins.  
  - Handles: `QScrollBar::handle:*` with white fill and min size (`min-width`, `min-height`).  
  - Line buttons: `::add-line:*`, `::sub-line:*` with fixed dimensions and `subcontrol-position` + `subcontrol-origin: margin`.  
  - Arrows: `::left-arrow`, `::right-arrow`, `::up-arrow`, `::down-arrow` set to tiny `3x3` white elements with borders.  
  - Page regions: `::add-page`, `::sub-page` set to `background: none`.
- **Dependencies**: Qt widget style engine support for QSS pseudo-states and subcontrols of `QScrollBar`.
- **Integration role**: High-signal baseline fixture to catch regressions in subcontrol layout, sizing, and paint composition across orientations.
- **Risks**:  
  - Pixel-fragile expectations due to hardcoded sizes/margins/colors.  
  - Platform/style-engine differences can shift subcontrol geometry.  
  - Tiny arrow dimensions may expose aliasing/rendering variance.
- **Study notes**: Map each selector to expected rendered regions in baseline images; if failures appear, inspect geometry calculations for subcontrol origin/position first.

