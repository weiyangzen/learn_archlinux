# Research: sources/desktop/qtbase/src/widgets/widgets/qstackedwidget.cpp

Source group: `group-014865-2c1d39adf5b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/widgets/qspinbox.cpp`
- **Purpose:** Implements `QSpinBox`/`QDoubleSpinBox` behavior (value model, text formatting/parsing, validation, stepping, signals, event handling).
- **Key symbols/config:** `QSpinBoxPrivate`, `QDoubleSpinBoxPrivate`, `validateAndInterpret()`, `calculateAdaptiveDecimalStep()`, `displayIntegerBase`, `decimals`, `actualMin/actualMax`, `Q_STATIC_LOGGING_CATEGORY(...)`.
- **Dependencies:** `QAbstractSpinBoxPrivate`, `QLocale`, `QValidator`, style/layout APIs, math (`log10`, `pow`), `DBL_MAX_10_EXP + DBL_DIG`.
- **Integration role:** Core numeric input engine for Widgets; exposes overridable conversion points (`textFromValue`, `valueFromText`, `validate`, `fixup`) used by subclasses/custom formats.
- **Risks:** Complex locale/group-separator parsing paths; many edge-case branches for sign/decimal/grouping; double rounding via `QString::number(...).toDouble()` can cause precision surprises; adaptive-step math near boundaries is easy to regress.
- **Study notes:** Focus on `validateAndInterpret()` state transitions (`Invalid/Intermediate/Acceptable`) and how non-acceptable input is mapped to fallback min/max cached value.

### `sources/desktop/qtbase/src/widgets/widgets/qspinbox.h`
- **Purpose:** Public API for integer and double spin boxes.
- **Key symbols/config:** `QSpinBox`, `QDoubleSpinBox`, `Q_PROPERTY` declarations, signals (`valueChanged`, `textChanged`), overridable conversion/validation methods.
- **Dependencies:** `QAbstractSpinBox`; guarded by `QT_REQUIRE_CONFIG(spinbox)`.
- **Integration role:** Defines widget contract used by Qt Designer/meta-object/property system and user subclasses.
- **Risks:** API allows subclass parsers/formatters that can diverge from validator behavior if not coordinated.
- **Study notes:** Property layout shows intended customization points vs. framework-managed behavior.

### `sources/desktop/qtbase/src/widgets/widgets/qsplashscreen.cpp`
- **Purpose:** Implements startup splash window with pixmap + status text rendering and lifecycle helpers.
- **Key symbols/config:** `QSplashScreenPrivate`, `showMessage()`, `clearMessage()`, `drawContents()`, `finish()`, `waitForWidgetMapped()`, custom `event()` handling (`Paint`, `Show`).
- **Dependencies:** `QPainter`, `QTextDocument` (rich text path), `QScreen/QWindow`, `QElapsedTimer`, platform sleep (`Sleep`/`nanosleep`).
- **Integration role:** UX feedback during app startup; coordinates “show now” semantics by forcing repaint/processEvents.
- **Risks:** `repaint()` calls `processEvents()` (reentrancy risk); map-wait loop is polling-based with timeout; rich-text rendering path can add overhead.
- **Study notes:** `setPixmap()` recenters on current screen and toggles translucent background based on alpha.

### `sources/desktop/qtbase/src/widgets/widgets/qsplashscreen.h`
- **Purpose:** Public splash screen API.
- **Key symbols/config:** Constructors (default/specific `QScreen*`), `showMessage`, `clearMessage`, `finish`, `drawContents` override point, `messageChanged` signal.
- **Dependencies:** `QWidget`, `QPixmap`; `QT_REQUIRE_CONFIG(splashscreen)`.
- **Integration role:** Simple app-startup utility widget interface.
- **Risks:** Caller may misuse blocking/finish timing; behavior depends on event processing during startup.
- **Study notes:** `drawContents()` is the extension seam for custom overlay rendering.

### `sources/desktop/qtbase/src/widgets/widgets/qsplitter.cpp`
- **Purpose:** Implements splitter container and draggable handles, including layout math, constraints, collapsing, persistence.
- **Key symbols/config:** `QSplitter`, `QSplitterHandle`, `QSplitterPrivate`, `QSplitterLayoutStruct`, `recalc()`, `doResize()`, `moveSplitter()`, `getRange()/adjustPos()`, `saveState()/restoreState()`.
- **Dependencies:** layout engine (`qGeomCalc`), style metrics/hints, optional `QRubberBand`, frame/widget internals.
- **Integration role:** Core container for resizable panes; mediates child sizing policies, orientation/RTL handling, interactive drag UX.
- **Risks:** Dense geometry logic (collapse/min/max/range thresholds) is regression-prone; state restore compatibility/versioning; child event compatibility mode can surprise when children are parented directly.
- **Study notes:** Understand two-phase model: compute legal ranges first, then propagate widths/positions with `doMove()`.

### `sources/desktop/qtbase/src/widgets/widgets/qsplitter.h`
- **Purpose:** Public API for `QSplitter` and `QSplitterHandle`.
- **Key symbols/config:** properties (`orientation`, `opaqueResize`, `handleWidth`, `childrenCollapsible`), insertion/replacement APIs, movement/range APIs, `createHandle()` customization.
- **Dependencies:** `QFrame`, `QWidget`; `QT_REQUIRE_CONFIG(splitter)`.
- **Integration role:** Exposes runtime pane management and custom-handle extensibility.
- **Risks:** Misuse of indices in mutating calls; replacing/reparenting widgets changes ownership/geometry timing.
- **Study notes:** `createHandle()` is the intended subclass hook for custom splitter UX.

### `sources/desktop/qtbase/src/widgets/widgets/qsplitter_p.h`
- **Purpose:** Private data structures and algorithms backing splitter behavior.
- **Key symbols/config:** `QSplitterLayoutStruct` (`rect`, `sizer`, `collapsed`, `collapsible`), `QSplitterPrivate` fields (`list`, `orient`, `opaqueResizeSet`, etc.), helper transforms `pick()/trans()`.
- **Dependencies:** private Qt widget/frame headers, optional `QRubberBand`.
- **Integration role:** Encapsulates non-API layout state and policy decisions used throughout `qsplitter.cpp`.
- **Risks:** Bitfield/state coupling makes invariants subtle (e.g., `collapsed` vs `sizer` vs widget hidden state).
- **Study notes:** `Default` collapsible mode defers to global `childrenCollapsible`, enabling per-child override layering.

### `sources/desktop/qtbase/src/widgets/widgets/qstackedwidget.cpp`
- **Purpose:** Thin wrapper widget around `QStackedLayout` with convenience API/signals.
- **Key symbols/config:** `QStackedWidgetPrivate::layout`, `addWidget/insertWidget/removeWidget`, `setCurrentIndex/setCurrentWidget`, signal forwarding (`currentChanged`, `widgetRemoved`, `widgetAdded`).
- **Dependencies:** `QStackedLayout`, `QFramePrivate`.
- **Integration role:** Page-stack container for one-visible-page-at-a-time UI patterns.
- **Risks:** `removeWidget()` does not reparent; callers may assume ownership/state cleanup incorrectly.
- **Study notes:** Most behavior delegated to `QStackedLayout`; class mainly enforces widget-level convenience and warnings.

### `sources/desktop/qtbase/src/widgets/widgets/qstackedwidget.h`
- **Purpose:** Public API for stacked-page widget.
- **Key symbols/config:** properties `currentIndex`, `count`; slots for switching page; signals for page lifecycle.
- **Dependencies:** `QFrame`; `QT_REQUIRE_CONFIG(stackedwidget)`.
- **Integration role:** Declarative/Designer-friendly interface over stacked layout.
- **Risks:** Setting current widget not in stack is runtime warning path.
- **Study notes:** Minimal surface area; good entry point before diving into `QStackedLayout` internals.

### `sources/desktop/qtbase/src/widgets/widgets/qstatusbar.cpp`
- **Purpose:** Implements status bar with temporary text plus normal/permanent widget items.
- **Key symbols/config:** `QStatusBarPrivate::SBItem` with `ItemCategory`, `showMessage()/clearMessage()`, `hideOrShow()`, `reformat()`, `messageRect()`, optional `QSizeGrip`.
- **Dependencies:** layouts, style painting primitives, optional accessibility + mainwindow + sizegrip modules, timer for message timeout.
- **Integration role:** MainWindow status presentation layer balancing transient text against embedded status widgets.
- **Risks:** Frequent `reformat()` rebuilds layouts; temporary message hides normal widgets via explicit show/hide attribute manipulation; child removal and ownership interactions can be subtle.
- **Study notes:** Item ordering invariant: normal items first, permanent items right-aligned and never hidden by temporary message.

### `sources/desktop/qtbase/src/widgets/widgets/qstatusbar.h`
- **Purpose:** Public status bar API.
- **Key symbols/config:** add/insert/remove normal/permanent widgets, `showMessage`/`clearMessage`, `sizeGripEnabled`, `messageChanged`.
- **Dependencies:** `QWidget`; `QT_REQUIRE_CONFIG(statusbar)`.
- **Integration role:** Standard status container API consumed by `QMainWindow`.
- **Risks:** API semantics around removal/reuse require caller-managed reparent/show logic.
- **Study notes:** `reformat()`/`hideOrShow()` are protected, allowing specialized subclass adjustments.

### `sources/desktop/qtbase/src/widgets/widgets/qtabbar.cpp`
- **Purpose:** Full tab bar implementation: tab model, layout/eliding, painting, selection, scrolling buttons, drag-reorder, close buttons, accessibility, style integration.
- **Key symbols/config:** `QTabBarPrivate`, nested `Tab`, `layoutTabs()`, `tabSizeHint()/minimumTabSizeHint()`, `makeVisible()`, `scrollRect()/normalizedScrollRect()`, `moveTab()/slide()`, `CloseButton`, `autoHide`, `changeCurrentOnDrag`.
- **Dependencies:** style engine + pixel metrics/hints, layout engine, optional tooltip/whatsthis/accessibility/animation/itemviews/tabwidget/drag-drop, macOS unified toolbar integration.
- **Integration role:** Core navigation control used by `QTabWidget` and custom tabbed UIs; adapts behavior heavily to style/platform/RTL.
- **Risks:** High complexity state machine (hover/pressed/drag/current/visibility/scroll offset); many conditional compile paths; geometry and interaction edge cases (tears, scroll buttons, hidden tabs, animation overlap).
- **Study notes:** For debugging, trace transitions through `refresh() -> layoutTabs() -> makeVisible()`, then interaction handlers (`mouse*`, `event`, `moveTabFinished`).

### `sources/desktop/qtbase/src/widgets/widgets/qtabbar.h`
- **Purpose:** Public API for tab bar widget.
- **Key symbols/config:** rich property set (shape/current/elide/scroll/closable/movable/documentMode/autoHide/etc.), tab data APIs, tab button APIs, movement/selection signals.
- **Dependencies:** `QWidget`; `QT_REQUIRE_CONFIG(tabbar)`.
- **Integration role:** Customizable tab-strip interface independent of `QTabWidget`.
- **Risks:** Large API surface makes behavior combinations non-trivial (e.g., movable + closable + hidden tabs + scroll buttons).
- **Study notes:** Virtual hooks (`tabSizeHint`, `tabInserted`, `tabRemoved`, `tabLayoutChange`, `initStyleOption`) are key extension points.

### `sources/desktop/qtbase/src/widgets/widgets/qtabbar_p.h`
- **Purpose:** Private state/algorithms for `QTabBar`.
- **Key symbols/config:** `QTabBarPrivate` flags and runtime state, `Tab` record (text/icon/widgets/shortcut/visibility/drag), animation helper `TabBarAnimation`, `verticalTabs()` helper.
- **Dependencies:** private widget internals, toolbuttons, timers, optional animation.
- **Integration role:** Central mutable model coordinating rendering, input, and style-driven behavior in `qtabbar.cpp`.
- **Risks:** Many interdependent flags/indices (`currentIndex`, `pressedIndex`, `firstVisible`, `lastVisible`, `scrollOffset`) can desynchronize under edge interactions.
- **Study notes:** `Tab::lastTab` is important for selection behavior after close/remove and for preserving navigation continuity.

