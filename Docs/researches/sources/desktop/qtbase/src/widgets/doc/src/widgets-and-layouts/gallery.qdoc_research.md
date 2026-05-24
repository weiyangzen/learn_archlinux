# Research: sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/gallery.qdoc

Source group: `group-014828-7df866714810`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/focus.qdoc`

- **Purpose**
  - Conceptual guide page (`\page focus.html`) for keyboard focus behavior in Qt Widgets across common user interactions (Tab, click, shortcuts, mouse wheel, window activation).
- **Important symbols / configuration**
  - Core APIs: `QWidget::setFocusPolicy()`, `QWidget::setTabOrder()`, `QWidget::setFocus()`, `QWidget::show()`, `QWidget::event()`.
  - Related mechanisms: event filters, buddy/accelerator patterns (`QLabel::setBuddy()`, `QGroupBox`, `QTabBar`).
  - Documents platform behavior differences (Windows vs macOS/X11 wheel focus handling).
- **Dependencies**
  - Depends on Qt Widgets focus system semantics and QDoc markup (`\section`, `\list`, `\uicontrol`, links).
  - External references to Microsoft and Apple keyboard/focus design guidelines.
- **Integration role**
  - Serves as behavioral guidance for app developers implementing focus flow and keyboard accessibility in widget UIs.
  - Complements API docs by explaining recommended usage patterns and exceptions (e.g., tab-inserting editors).
- **Risks / caveats**
  - Platform notes may age (especially OS/input conventions).
  - Guidance is narrative, not enforcement; misuse can still produce inconsistent UX.
  - Mentions `Ctrl+Tab` fallback limitations explicitly.
- **Study notes**
  - Key takeaway: focus behavior is policy-driven (`FocusPolicy`, tab order, explicit focus targeting) and should match platform/user expectations.
  - Distinguish “focus moves” vs “command invocation” widgets for click-to-focus decisions.

---

### `sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/gallery.qdoc`

- **Purpose**
  - Visual overview page (`\page gallery.html`) showing widget appearance across styles/platforms.
- **Important symbols / configuration**
  - Style identifiers and providers: `"windows"`/`QWindowsStyle`, `"windowsvista"`/`QWindowsVistaStyle`, `"macOS"`/`QMacStyle`, `"fusion"`/`QFusionStyle`.
  - Enumerates representative widgets from Styles and Calendar examples (`QCheckBox`, `QTabWidget`, `QCalendarWidget`, etc.).
- **Dependencies**
  - Relies on packaged screenshots (`\image ...`) and example apps (“Styles example”, “Calendar Widget example”).
  - Uses QDoc figure/caption formatting.
- **Integration role**
  - Acts as a cross-linkable documentation gallery validating “native look and feel” claims for Qt styles.
  - Helpful for onboarding and style comparison without running examples.
- **Risks / caveats**
  - Screenshot-based docs can drift from current platform themes/OS versions.
  - Minor text inconsistencies/typos in image annotation punctuation may affect doc polish.
- **Study notes**
  - This page is descriptive, not architectural; it points readers to examples rather than style internals.

---

### `sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/layout.qdoc`

- **Purpose**
  - Main guide page (`\page layout.html`) for Qt layout management, from built-in layouts to manual/custom layout managers.
- **Important symbols / configuration**
  - Core classes: `QLayout`, `QHBoxLayout`, `QVBoxLayout`, `QGridLayout`, `QFormLayout`.
  - Widget sizing contract: `QWidget::sizeHint()`, `minimumSizeHint()`, `setSizePolicy()`, `updateGeometry()`, `heightForWidth()`.
  - Custom layout contract: implement `addItem()`, `setGeometry()`, `sizeHint()`, `itemAt()`, `takeAt()`, often `minimumSize()`.
  - Operational constraints: spacing/margins, stretch factors, `QEvent::LayoutRequest`.
- **Dependencies**
  - Depends on code snippets (`layouts/layouts.cpp`, `code/doc_src_layout.cpp`) and example references (`Flow Layout`).
  - Uses Qt Designer references and QDoc cross-links.
- **Integration role**
  - Foundational conceptual doc for all QWidget UI composition and geometry behavior.
  - Bridges high-level usage, troubleshooting, and extension points (manual/custom managers).
- **Risks / caveats**
  - Mentions archived article link (`doc.qt.io/archives/...`) that may be stale.
  - Some advice is performance-sensitive (e.g., repeated `setGeometry()` calls) and easy to violate in custom layouts.
  - Notes specific ordering requirement for `QDockWidget::setWidget()` / `QScrollArea::setWidget()` with pre-set layouts.
- **Study notes**
  - Most practical sections: “Adding Widgets to a Layout” allocation algorithm and “Layout Issues” edge cases.
  - Strong emphasis on using standard layouts first, custom layout only when truly necessary.

---

### `sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/styles.qdoc`

- **Purpose**
  - Extensive reference page (`\page style-reference.html`) for `QStyle` architecture, custom style implementation, and widget-by-widget styling walkthrough.
- **Important symbols / configuration**
  - Core style APIs: `drawPrimitive()`, `drawControl()`, `drawComplexControl()`, `subElementRect()`, `subControlRect()`, `pixelMetric()`, `hitTestComplexControl()`, `polish()/unpolish()`.
  - Extensibility paths: `QProxyStyle` (customize existing), `QCommonStyle` (full custom base), `QStyleFactory::create()`, `QApplication::setStyle()`.
  - Central data model: `QStyleOption` family + state flags (`State_*`), element enums (`PE_*`, `CE_*`, `CC_*`), metrics/hints (`PM_*`, `SH_*`), palette roles/groups.
- **Dependencies**
  - Heavy dependency on many widget classes and style option subclasses (`QStyleOptionButton`, `QStyleOptionTab`, `QStyleOptionSlider`, etc.).
  - Depends on numerous snippets/images (`javastyle/*`, `doc_src_styles.cpp`, `customstyle/*`).
- **Integration role**
  - Canonical deep-dive connecting widget paint paths to style contracts; key for both custom styles and style-aware custom widgets.
  - Provides mapping from widget behavior to style options/states/elements for debugging and implementation.
- **Risks / caveats**
  - Very broad and legacy-heavy; some naming/text inconsistencies and typos exist (state names, spelling, minor enum text issues).
  - Java-style example is intentionally partial and not production-equivalent; readers may overgeneralize.
  - Behavior details can diverge across styles/platforms and Qt versions.
- **Study notes**
  - Most reusable mental model: widget builds `QStyleOption` -> style draws elements via enums -> geometry/metrics queried through style helpers.
  - For practical implementation, prioritize: state flags correctness, option casting safety (`qstyleoption_cast()`), and palette-respecting drawing.

