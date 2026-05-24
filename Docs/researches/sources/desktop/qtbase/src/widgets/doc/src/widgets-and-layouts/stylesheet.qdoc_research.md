# Research: sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/stylesheet.qdoc

Source group: `group-014829-d874d9d64787`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/stylesheet.qdoc`

- **Purpose:** Canonical Qt Widgets documentation for style sheets: conceptual model, CSS-like syntax, selector semantics, subcontrols/pseudo-states, cascade/inheritance behavior, full property reference, and practical examples/common mistakes.
- **Important symbols/configuration:**
  - QDoc pages/anchors: `stylesheet.html`, `stylesheet-syntax.html`, `stylesheet-designer.html`, `stylesheet-customizing.html`, `stylesheet-reference.html`, `stylesheet-examples.html`.
  - Core APIs referenced: `QApplication::setStyleSheet()`, `QWidget::setStyleSheet()`, `QWidget::style()`, `QStyle`, `QPalette`, `QObject::objectName`, dynamic properties, `qproperty-*`, `Qt::AA_UseStyleSheetPropagationInWidgetStyles`.
  - Rule system details: selector specificity (CSS2-based), pseudo-state chaining/negation, subcontrol positioning (`subcontrol-origin`, `subcontrol-position`, `position`, offsets).
  - Large enumerations: stylable widgets, Qt-specific properties (`*`), property types, pseudo-states, subcontrols, icon mapping to `QStyle::StandardPixmap`.
- **Dependencies:** Heavy cross-links to Qt API docs (`QWidget`, `QStyle`, `QPalette`, `QAbstractItemView`, etc.), external CSS2/CSS3 specs, embedded snippets/images (`code/doc_src_stylesheet.*`, `stylesheet/*.cpp`, multiple PNG/WEBP assets).
- **Integration role:** Acts as the central reference hub for Qt Widget styling docs; other widget docs and examples rely on this for authoritative syntax/behavior, especially for theming and platform-consistent customization guidance.
- **Risks / maintenance concerns:**
  - High drift risk: massive property/widget matrices can desync from runtime behavior across Qt versions/platforms.
  - Behavior caveats easy to miss: style sheet precedence over API-set appearance, no `!important`, `qproperty` evaluated once on polish, dynamic-property changes may require style recomputation.
  - Complex widget warning repeated: partial subcontrol customization can break visuals if not fully specified.
  - Namespace type selector edge case (`::` vs `--`) is non-obvious and fragile for custom widgets.
- **Study notes:** Start with `Overview` + `Conflict Resolution` + `Cascading/Inheritance`, then use `List of Stylable Widgets` and `List of Properties` as lookup tables; use examples/common-mistakes section to validate real-world patterns (notably `border-image` vs `background-image` for buttons).

## `sources/desktop/qtbase/src/widgets/doc/src/widgets-and-layouts/widgets.qdoc`

- **Purpose:** Top-level catalog page for Qt Widget classes, grouping widget APIs into navigable categories rather than defining behavior.
- **Important symbols/configuration:**
  - QDoc page: `widget-classes.html`.
  - Category entry points via `\annotatedlist`: `basicwidgets`, `advanced`, `abstractwidgets`, `organizers`, `graphicsview-api`, `model-view`, `mainwindow-classes`, `appearance`, `geomanagement`.
  - Visual orientation through representative screenshots in tables.
- **Dependencies:** Depends on QDoc group metadata and annotated-list tags defined elsewhere; links to Qt Widget Gallery and image assets.
- **Integration role:** Documentation index/router for the Widgets module; directs readers from conceptual browsing to concrete class references by category.
- **Risks / maintenance concerns:**
  - Broken/renamed annotated-list groups will silently degrade navigation quality.
  - Screenshot staleness can misrepresent current platform/theme rendering.
- **Study notes:** Treat this file as map/navigation metadata; for implementation or behavior details, jump immediately to class-specific docs surfaced by each annotated list.

