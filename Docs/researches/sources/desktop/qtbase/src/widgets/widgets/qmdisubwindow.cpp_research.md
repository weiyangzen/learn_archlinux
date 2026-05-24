# Research: sources/desktop/qtbase/src/widgets/widgets/qmdisubwindow.cpp

Source group: `group-014862-87a0d94bfae1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/widgets/qmdiarea.cpp`
- Purpose: Full implementation of `QMdiArea` as an MDI workspace manager (subwindow lifecycle, activation, ordering, tiling/cascade, tabbed mode, scrolling, painting, and event routing).
- Important symbols/configuration: `RegularTiler`, `SimpleCascader`, `IconTiler`, `MinOverlapPlacer`; `QMdiAreaTabBar`; `QMdiAreaPrivate` methods like `appendChild`, `rearrange`, `emitWindowActivated`, `updateScrollBars`, `setViewMode`; compile-time gates via `QT_CONFIG(tabbar/tabwidget/menu/rubberband)`.
- Dependencies: `QAbstractScrollArea` internals, `QMdiSubWindow` + `QMdiSubWindowPrivate`, Qt style metrics/hints, scroll bars, event system (`QCoreApplication::sendEvent` paths), optional menu/tab APIs.
- Integration role: Central coordinator between top-level app events and individual `QMdiSubWindow` state; owns activation history, tab synchronization, and layout policy.
- Risks: High event reentrancy complexity (many defensive “take a copy” patterns); activation/maximize coupling (`DontMaximizeSubWindowOnActivation`) is subtle; index-based tab/subwindow mapping relies on list consistency; behavior varies by style hints and feature macros.
- Study notes: Follow the hot paths: `addSubWindow()` -> `appendChild()` -> activation; `resizeEvent()` retile/maximize logic; `eventFilter()` Ctrl+Tab workflow; `setViewMode()` transition mechanics.

## `sources/desktop/qtbase/src/widgets/widgets/qmdiarea.h`
- Purpose: Public API contract for `QMdiArea`.
- Important symbols/configuration: Enums `AreaOption`, `WindowOrder`, `ViewMode`; properties for background, activation order, view/tab settings; slots for activation, layout, and close operations; signal `subWindowActivated`.
- Dependencies: Inherits `QAbstractScrollArea`; conditional API with `QT_CONFIG(tabbar/tabwidget)`.
- Integration role: Exposes MDI management to app code while delegating behavior to private implementation via d-pointer and private slots.
- Risks: Public semantics depend heavily on private state machine; typo-like parameter name `opton` in `testOption` is harmless but notable.
- Study notes: Map each public method to its `qmdiarea.cpp` implementation to understand side effects (especially activation and removal).

## `sources/desktop/qtbase/src/widgets/widgets/qmdiarea_p.h`
- Purpose: Private/internal structures backing `QMdiArea`.
- Important symbols/configuration: Abstract strategy interfaces `QMdi::Rearranger`/`Placer` and concrete classes; `QMdiAreaPrivate` state fields for child tracking, activation indices, tab/rubber-band/timer machinery, and helper methods.
- Dependencies: Private Qt headers (`qabstractscrollarea_p.h`, `qmdisubwindow_p.h`), `QPointer`, timers, optional tab/rubber-band configs.
- Integration role: Defines the operational model used by `qmdiarea.cpp`.
- Risks: Index bookkeeping (`indicesToActivatedChildren`) must stay synchronized with `childWindows`; many booleans indicate dense state coupling.
- Study notes: Treat as the authoritative state schema; read alongside `_q_*` private slots in `qmdiarea.cpp`.

## `sources/desktop/qtbase/src/widgets/widgets/qmdisubwindow.cpp`
- Purpose: Full behavior implementation of `QMdiSubWindow` (window chrome, interaction, state transitions, menu/actions, focus, geometry constraints, painting).
- Important symbols/configuration: Internal UI helpers `ControlLabel`, `ControllerWidget`, `ControlContainer`; `QMdiSubWindowPrivate` core methods (`setMinimizeMode`, `setMaximizeMode`, `setNormalMode`, `setActive`, `setNewGeometry`, `titleBarOptions`); options `RubberBandMove/Resize`; many `QT_CONFIG(...)` branches (menu, menubar, tooltip, sizegrip, rubberband).
- Dependencies: `QMdiArea`, style engine (`QStyleOptionTitleBar`, complex controls), menu/action systems, scroll area offsets when maximized, global focus events.
- Integration role: Represents each managed MDI child window and emits `aboutToActivate`/`windowStateChanged` signals consumed by `QMdiArea`.
- Risks: Large multi-state interaction surface (minimized/shaded/maximized/interactive/rubber-band/active) is regression-prone; platform/style-specific branches (notably mac-style) can diverge; title synchronization with host window/menu bar is intricate.
- Study notes: Build a transition matrix for `changeEvent(WindowStateChange)` and `eventFilter`; trace mouse/keyboard interactive mode separately from standard click/drag logic.

## `sources/desktop/qtbase/src/widgets/widgets/qmdisubwindow.h`
- Purpose: Public API contract for subwindows hosted in `QMdiArea`.
- Important symbols/configuration: `SubWindowOption` flags (including internal allow-outside flags); widget attachment API (`setWidget`/`widget`); keyboard move/resize step properties; activation/state signals.
- Dependencies: Inherits `QWidget`; optional menu API via `QT_CONFIG(menu)`.
- Integration role: App-facing surface for per-window behavior and customization; friend declarations allow tight `QMdiArea` integration.
- Risks: Public API mixes user-facing and internal options; behavior depends on parented-in-MDI vs standalone use.
- Study notes: Compare with implementation to see which operations are no-ops without an MDI parent.

## `sources/desktop/qtbase/src/widgets/widgets/qmdisubwindow_p.h`
- Purpose: Private data model and helper API for `QMdiSubWindow`.
- Important symbols/configuration: Operation enums and `OperationInfoMap` for move/resize hit regions; window state action enum for system-menu/control visibility; cached style/title state; focus restoration and geometry helpers.
- Dependencies: `QWidgetPrivate`, style/titlebar types, optional menubar/sizegrip/rubberband/menu/action features.
- Integration role: Encapsulates all non-public mechanics used by `qmdisubwindow.cpp`; also bridges menu-bar corner widgets via `QMdi::ControlContainer`.
- Risks: Dense mutable state with many boolean flags and cached geometry/title values; subtle coupling to style hints and parent hierarchy.
- Study notes: Use this as a legend while reading `qmdisubwindow.cpp`; especially useful for understanding operation flags and state transitions.

