# Research: sources/desktop/qtbase/src/widgets/widgets/qdockarealayout_p.h

Source group: `group-014859-6156454b1788`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/widgets/qdockarealayout.cpp`
- **Purpose:** Core docking layout engine for `QMainWindow`; manages dock trees, split/tab structures, separators, geometry fitting, drag/drop gaps, and state save/restore.
- **Important symbols/config:** `QDockAreaLayoutItem`, `QDockAreaLayoutInfo`, `QDockAreaLayout`; `StateFlag/StateFlags`; path semantics (including negative indices for “tab on top” insertion); heavy `#if QT_CONFIG(tabbar)` and `#if QT_CONFIG(toolbar)` branches.
- **Dependencies:** `QMainWindowLayout` (`qt_mainwindow_layout`), `QDockWidget`/`QDockWidgetPrivate`, `QDockWidgetGroupWindow`, `QLayoutStruct` + `qGeomCalc`, style metrics (`PM_DockWidgetSeparatorExtent`), animator (`QWidgetAnimator`).
- **Integration role:** Implements most behavior behind `addDockWidget`, tabify/split, live separator dragging, hover gap detection, and persistence of dock topology.
- **Risks:** Very high state complexity (recursive tree + mutable flags + placeholders), manual pointer ownership, many geometry edge cases, and tight coupling to object names for restore.
- **Study notes:** Focus first on `gapIndex()/insertGap()/plug()/unplug()`, then `fitItems()/separatorMove()`, then `saveState()/restoreState()`, then tab-specific flow (`updateTabBar`, `tabContentRect`, separator widgets).

## `sources/desktop/qtbase/src/widgets/widgets/qdockarealayout_p.h`
- **Purpose:** Private declarations for dock layout tree types and APIs used by `QMainWindowLayout`.
- **Important symbols/config:** `QDockAreaLayoutItem` flags (`GapItem`, `KeepSize`), `QPlaceHolderItem`, `QDockAreaLayoutInfo`, `QDockAreaLayout`, `TabMode`; `QT_REQUIRE_CONFIG(dockwidget)`.
- **Dependencies:** Private widget internals (`qwidgetanimator_p.h`, `qtwidgetsglobal_p.h`), `QInternal::DockPosition`, `QLayoutStruct`.
- **Integration role:** Defines the stable internal contract used by docking code paths (insert/remove/split/tab/serialize/paint/separator move).
- **Risks:** Private header (explicitly unstable), raw-pointer fields, behavior depends on matching cpp invariants.
- **Study notes:** Read this header first to understand tree/path model before deep-diving cpp control flow.

## `sources/desktop/qtbase/src/widgets/widgets/qdockwidget.cpp`
- **Purpose:** Implementation of `QDockWidget` UI, title buttons, docking/floating transitions, and drag lifecycle.
- **Important symbols/config:** `QDockWidgetTitleButton`, `QDockWidgetLayout`, `QDockWidgetItem`, `QDockWidgetPrivate::DragState`, `setWindowState`; platform branches for native/non-native decoration and drag handling.
- **Dependencies:** `QMainWindowLayout` unplug/plug/hover APIs, `QDockAreaLayout`, `QWidgetResizeHandler`, accessibility (`QAccessible`), high-DPI mapping (`QHighDpiScaling`), group windows.
- **Integration role:** User interaction front-end for docking engine: mouse/NCA events start drag, layout decides drop target, signals update app state (`topLevelChanged`, `dockLocationChanged`, `visibilityChanged`).
- **Risks:** Event/state race potential during drag, platform-specific behavior divergence, ownership split of temporary `QLayoutItem` during unplug/revert paths.
- **Study notes:** Trace `mousePressEvent -> startDrag -> mouseMove -> hover -> endDrag`, then `setFloating/setWindowState`, then titlebar/button update paths.

## `sources/desktop/qtbase/src/widgets/widgets/qdockwidget.h`
- **Purpose:** Public `QDockWidget` API (properties, features, allowed areas, dock location, signals).
- **Important symbols/config:** `DockWidgetFeature` flags, properties (`floating`, `features`, `allowedAreas`, `dockLocation`), `toggleViewAction`, friend access for layout internals.
- **Dependencies:** `QWidget`, `QMainWindow` ecosystem.
- **Integration role:** Public contract that maps app-level commands to internal dock layout operations.
- **Risks:** `visibilityChanged` semantics differ from raw `isVisible()` (especially tabified/minimized cases); misuse of features/areas can produce surprising behavior.
- **Study notes:** Keep this as API reference while reading private implementation for actual behavior.

## `sources/desktop/qtbase/src/widgets/widgets/qdockwidget_p.h`
- **Purpose:** Private internals for `QDockWidget` state and its internal layout class.
- **Important symbols/config:** `QDockWidgetPrivate` (`DragScope`, `EndDragMode`, `WindowState` flags), `DragState`, `QDockWidgetLayout::Role`, `QDockWidgetItem`.
- **Dependencies:** `QWidgetPrivate`, `QLayout`, optional `QTabWidget` config, resize handler.
- **Integration role:** Defines non-API machinery used by `qdockwidget.cpp` to coordinate drag, floating, titlebar layout, and geometry policies.
- **Risks:** Raw pointers (`state`, `resizer`) and mutable flags require careful lifecycle ordering.
- **Study notes:** Use this to map field meanings while stepping through cpp event handlers.

## `sources/desktop/qtbase/src/widgets/widgets/qeffects.cpp`
- **Purpose:** Internal widget animation effects (fade and scroll) used by legacy popup-like UI flows.
- **Important symbols/config:** `QAlphaWidget` (blend), `QRollEffect` (scroll), global singletons `q_blend`/`q_roll`, `QEffects::DirFlags`.
- **Dependencies:** timers (`QTimer`, `QElapsedTimer`), screen capture (`QScreen::grabWindow`), event filters, widget visibility state flags.
- **Integration role:** Provides `qFadeEffect()` and `qScrollEffect()` helpers used by other widgets (not public API surface).
- **Risks:** Global singleton design prevents concurrent independent effects; CPU pixel blending path and screenshot-based blending can be expensive/fragile on some setups.
- **Study notes:** Compare Windows opacity path vs non-Windows image-compositing path; check cancellation via input events and cleanup via `deleteLater`.

## `sources/desktop/qtbase/src/widgets/widgets/qeffects_p.h`
- **Purpose:** Private declarations for effects helpers.
- **Important symbols/config:** `QEffects::Direction/DirFlags`, exported helpers `qScrollEffect`, `qFadeEffect`; `QT_REQUIRE_CONFIG(effects)`.
- **Dependencies:** Minimal (`QWidget`, Qt namespace/types).
- **Integration role:** Shared internal interface for modules invoking transitional effects.
- **Risks:** Private header with no compatibility guarantees.
- **Study notes:** Treat as thin ABI bridge to `qeffects.cpp` implementation.

## `sources/desktop/qtbase/src/widgets/widgets/qfocusframe.cpp`
- **Purpose:** Implementation of focus ring widget that can be drawn outside target widget bounds and auto-track target moves/resizes/parent changes.
- **Important symbols/config:** `QFocusFramePrivate` (`widget`, `frameParent`, `showFrameAboveWidget`), `updateSize()`, `setWidget()`, event-filter logic, style hint `SH_FocusFrame_AboveWidget`.
- **Dependencies:** style metrics/masks (`PM_FocusFrame*`, `SH_FocusFrame_Mask`), widget private clip rect, parent hierarchy traversal.
- **Integration role:** Style-support utility for visible keyboard focus indication without forcing target widget to reserve paint area.
- **Risks:** Event-filter complexity across parent chain can cause ordering/z-stack quirks; hierarchy heuristics (`inherits(...)`) are brittle.
- **Study notes:** Follow `setWidget()` install/remove filter flow, then `eventFilter()` reactions for `Move/Resize/ParentChange/ZOrderChange`.

## `sources/desktop/qtbase/src/widgets/widgets/qfocusframe.h`
- **Purpose:** Public API for `QFocusFrame`.
- **Important symbols/config:** `setWidget()/widget()`, overridable `initStyleOption`, internal event/eventFilter/paint hooks.
- **Dependencies:** `QWidget`, style option.
- **Integration role:** Exposes focus-frame tracking behavior to widget/style authors.
- **Risks:** Manual geometry control conflicts with auto-tracking when `setWidget()` is active.
- **Study notes:** Small API; behavior details are mostly in cpp.

## `sources/desktop/qtbase/src/widgets/widgets/qfontcombobox.cpp`
- **Purpose:** Font-family combo with filtering, writing-system targeting, preview delegate rendering, and current-font signaling.
- **Important symbols/config:** writing-system mapping helpers, `QFontComboBoxPrivate::updateModel/currentChanged`, `QFontFamilyDelegate::paint`, filter masks (`Scalable/NonScalable`, `Monospaced/Proportional`), custom sample/display-font maps.
- **Dependencies:** `QFontDatabase`, `QStringListModel`, `QListView`, accessibility model-reset event, `QGuiApplication::fontDatabaseChanged`.
- **Integration role:** Specialized `QComboBox` for editor/tooling UIs needing font picking with localized script preview.
- **Risks:** Heuristic script/font selection can be imperfect; model reset is signal-blocked then manually compensated for accessibility; painting can be heavy with many families.
- **Study notes:** Start with `updateModel()` filtering and index selection, then delegate paint path (icon + family name + sample text), then customization APIs added in 6.3.

## `sources/desktop/qtbase/src/widgets/widgets/qfontcombobox.h`
- **Purpose:** Public API for `QFontComboBox`.
- **Important symbols/config:** properties `writingSystem`, `fontFilters`, `currentFont`; `FontFilter` flags; customization methods for sample text and per-family display font.
- **Dependencies:** `QComboBox`, `QFontDatabase`, `std::optional<QFont>`.
- **Integration role:** Public facade over model/delegate internals from cpp.
- **Risks:** API users may expect exact font availability/rendering guarantees that depend on platform font DB.
- **Study notes:** Use with `currentFontChanged` signal; pair filters with writing system for predictable lists.

## `sources/desktop/qtbase/src/widgets/widgets/qframe.cpp`
- **Purpose:** Core implementation of `QFrame`, the base framed-widget class used widely across Qt Widgets.
- **Important symbols/config:** `QFramePrivate` width bookkeeping (`lineWidth`, `midLineWidth`, per-side frame widths), `updateStyledFrameWidths()`, `updateFrameWidth()`, `initStyleOption()`, `drawFrame()`.
- **Dependencies:** style engine (`QStyleOptionFrame`, `SE_ShapedFrameContents`, `CE_ShapedFrame`), contents margins, QWidget event lifecycle.
- **Integration role:** Provides shared frame sizing/painting behavior inherited by many widget classes (labels, panels, separators, etc.).
- **Risks:** Frame geometry tightly coupled to style metrics; unexpected content-rect changes can happen on style/parent/polish events.
- **Study notes:** Track how frame style affects size policy (`HLine/VLine`), then how `frameRect` maps to `contentsMargins`, then paint path via style control drawing.

