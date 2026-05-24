# Research: sources/desktop/qtbase/src/widgets/widgets/qmainwindowlayout.cpp

Source group: `group-014861-604914daf340`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qmainwindow.cpp`
- **Purpose**: Implements `QMainWindow` behavior and public API plumbing for menu bar, status bar, central widget, toolbars, dock widgets, state persistence, event handling, and context menu generation.
- **Important symbols/configuration**:
  - `QMainWindowPrivate`: holds `QMainWindowLayout`, icon/toolbutton style state, macOS unified-toolbar flag.
  - `qt_mainwindow_layout(...)`: internal accessor used by other internals.
  - `setDockOptions`, `setIconSize`, `setToolButtonStyle`: propagate UI policy to managed children.
  - `saveState`/`restoreState`: serialize layout via `QDataStream` with `QMainWindowLayout::VersionMarker`.
  - Extensive feature gating via `QT_CONFIG(...)` (`dockwidget`, `toolbar`, `menubar`, `statusbar`, `tabbar`, `tabwidget`, `draganddrop`, `menu`).
- **Dependencies**:
  - Hard dependency on private layout engine: `qmainwindowlayout_p.h` / `QMainWindowLayout`.
  - Uses private APIs of `QToolBar`/`QDockWidget` in drag and style synchronization paths.
  - Uses style metrics (`PM_ToolBarIconSize`), event system, MIME/drag support, platform window flags.
- **Integration role**:
  - Public façade over internal layout/state engine.
  - Owns child UI components and delegates almost all structural operations to layout state.
  - Emits user-facing signals (`iconSizeChanged`, `toolButtonStyleChanged`, `tabifiedDockWidgetActivated`) based on internal transitions.
- **Risks / edge cases**:
  - Ownership transfer with `deleteLater()` and reparenting can create lifecycle surprises if callers keep raw pointers.
  - `restoreState()` depends on version marker and object names; mismatches silently fail.
  - Drag/drop and animated docking contain crash-avoidance branches (notably toolbar dragging), indicating historically fragile paths.
  - macOS unified toolbar path toggles native/translucent window attributes and OS-version-dependent flags.
- **Study notes**:
  - Read alongside `qmainwindowlayout.cpp` to understand real behavior; most methods are thin delegators.
  - For persistence/debug issues, inspect state marker handling and dock/toolbar `objectName` use.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qmainwindow.h`
- **Purpose**: Declares the public `QMainWindow` API, properties, dock options, signals/slots, and feature-conditional surface.
- **Important symbols/configuration**:
  - `DockOption`/`DockOptions` flags: `AnimatedDocks`, `AllowNestedDocks`, `AllowTabbedDocks`, `ForceTabbedDocks`, `VerticalTabs`, `GroupedDragging`.
  - `Q_PROPERTY` declarations expose runtime-configurable behavior and designer/metaobject integration.
  - Conditional API presence mirrors build features (`dockwidget`, `toolbar`, `tabbar`, `tabwidget`, `menu`, etc.).
- **Dependencies**:
  - Depends on `QWidget` base and forward-declared widget classes (`QDockWidget`, `QToolBar`, `QMenuBar`, `QStatusBar`).
  - Private implementation hidden behind `Q_DECLARE_PRIVATE(QMainWindow)`.
- **Integration role**:
  - Stable public contract that maps to private layout engine internals.
  - Encodes compile-time capability matrix through `QT_CONFIG`.
- **Risks / edge cases**:
  - Behavior varies significantly by build features; API availability and semantics differ across configurations.
  - Some dock option interactions are implied, not enforced at declaration level (enforcement is in implementation/layout code).
- **Study notes**:
  - Use this as the map of user-visible capabilities; resolve actual semantics in `qmainwindow.cpp` + `qmainwindowlayout.cpp`.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qmainwindowlayout.cpp`
- **Purpose**: Core implementation of main-window layout/state engine for toolbars, dock widgets, tabified docks, floating dock group windows, drag/hover/plug-unplug animations, and save/restore format compatibility.
- **Important symbols/configuration**:
  - `QMainWindowLayoutState`: value-like snapshot of layout topology; supports `fitLayout`, `apply`, `saveState`, `restoreState`.
  - `QMainWindowLayout`: orchestration layer for geometry, animation, gap indicators, separator moves, and API entrypoints.
  - `QDockWidgetGroupWindow` + `QDockWidgetGroupLayout`: floating multi-dock container used by grouped dragging/tabbed floating behavior.
  - `StateMarkers` serialization protocol (`ToolBar`, `DockWidget`, `FloatingDockWidgetTab`, etc.) with backward-compat handling.
  - `toAnimationRule(dockOptions)` ties `AnimatedDocks` flag to runtime animator behavior.
  - macOS-specific unified toolbar management (`updateUnifiedToolBarArea`, Cocoa visual effect integration).
- **Dependencies**:
  - Private layout internals: `qdockarealayout_p.h`, `qtoolbararealayout_p.h`, `qdockwidget_p.h`, `qtoolbar_p.h`, `qtabbar_p.h`.
  - Animator: `QWidgetAnimator`.
  - Platform-specific paths via QPA and native interfaces.
- **Integration role**:
  - This is the behavioral center of `QMainWindow`; public API calls mostly funnel here.
  - Mediates between persistent model state and live widget tree/geometry.
  - Coordinates dock/tab/toolbar interactions, including dynamic reparenting and transition animations.
- **Risks / edge cases**:
  - High complexity from mutable state copies (`layoutState`, `savedState`, `restoredState`) and asynchronous animation callbacks.
  - Frequent reparenting + placeholder/gap mechanics can produce dangling/stale state if sequencing is wrong (code has explicit defensive clears).
  - Mixed visibility/window-state transitions around restore (especially maximized/fullscreen) require timer-based deferred decisions.
  - Floating group windows and single-item collapse paths are subtle and easy to regress.
  - Platform divergence (Wayland drag path, macOS unified toolbar, native deco checks) can hide OS-specific bugs.
- **Study notes**:
  - For bug triage, track one operation through `unplug -> hover -> plug -> animationFinished`.
  - For persistence issues, focus on `checkFormat`, `restoreState`, and object lookup via child searches.
  - For tabbed/floating anomalies, inspect `QMainWindowTabBar` + `QDockWidgetGroupWindow` event flow.

## FILE: `sources/desktop/qtbase/src/widgets/widgets/qmainwindowlayout_p.h`
- **Purpose**: Private declarations for `QMainWindowLayout`, `QMainWindowLayoutState`, separator helper template, floating dock group window classes, and internal APIs not exposed publicly.
- **Important symbols/configuration**:
  - `QMainWindowLayoutSeparatorHelper<Layout>`: shared separator hover/move/cursor/event logic.
  - `QMainWindowLayoutState::StateMarkers`: binary state format sentinels.
  - `QMainWindowLayout`: internal fields (`layoutState`, `savedState`, `restoredState`, `widgetAnimator`, gap/separator/tabbar caches, restore timers).
  - `QDockWidgetGroupWindowItem`: custom `QWidgetItem` to avoid floating-widget size-reporting issues.
- **Dependencies**:
  - Private Qt widget headers and internals (`qtwidgetsglobal_p`, dock/toolbar private headers, layout engine private header).
  - Compile-time branching across major widget features.
- **Integration role**:
  - Defines the internal contract consumed by `qmainwindow.cpp` and implemented in `qmainwindowlayout.cpp`.
  - Central glue between public mainwindow API and private docking/toolbar subsystems.
- **Risks / edge cases**:
  - Header explicitly non-API and unstable; internal consumers must tolerate churn.
  - Dense conditional compilation can alter class shape/behavior across builds.
  - Friend/private coupling (`friend class QMainWindow`, internal slots/signals) increases maintenance sensitivity.
- **Study notes**:
  - Treat as architecture index: use it to locate where each behavior lives before reading the `.cpp`.
  - Pay attention to fields that imply state machine transitions (`isInApplyState`, `isInRestoreState`, `pluggingWidget`, `currentHoveredFloat`).

