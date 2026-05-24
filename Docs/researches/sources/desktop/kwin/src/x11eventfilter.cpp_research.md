# Research: sources/desktop/kwin/src/x11eventfilter.cpp

Source group: `group-011235-4d727f4e8227`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/kwin/src/workspace.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/workspace.cpp)
- **Purpose:** Primary runtime implementation of `Workspace`, KWin’s central coordinator for window lifecycle, focus/stacking, virtual desktops, outputs/DPMS, placement/tiling hooks, and integration across Wayland/X11 subsystems.
- **Important symbols/configuration:**
  - `Workspace::_self` singleton pointer and constructor-time subsystem wiring (`initShortcuts()`, `init()`).
  - Output/sensor pipeline: `applyOutputConfiguration()`, `updateOutputConfiguration()`, `updateOutputs()`, `assignBrightnessDevices()`, `updateXwaylandScale()`.
  - DPMS state machine: `DpmsState`, `requestDpmsState()`, `maybeUpdateDpmsState()`, `m_dpmsTimer`, sleep inhibitor.
  - Desktop/focus flow: `slotCurrentDesktopChanged()`, `updateWindowVisibilityAndActivateOnDesktopChange()`, `activateWindowOnDesktop()`, `FocusChain`.
  - Stacking constraints: `constrain()/unconstrain()`, `addToStack()/removeFromStack()`, `updateStackingOrder()`.
  - Snap logic: `adjustWindowPosition()` and `adjustWindowSize()` using `Options` snap zones.
  - Env/config knobs: `KWIN_AUTO_BRIGHTNESS_DEADZONE`, `KWIN_DPMS_WORKAROUND_TIMEOUT`, `Effect-Kscreen/Duration`, `KScreen/XwaylandClientsScale`.
- **Dependencies:**
  - Core app/services: `kwinApp()`, `OutputBackend`, `WaylandServer`, `VirtualDesktopManager`, `SessionManager`, `PluginManager`, `Scripting`.
  - Window abstractions: `Window`, `X11Window`, `InternalWindow`, `Group`, `TileManager`, `Placement`.
  - Platform-specific: extensive `#if KWIN_BUILD_X11` paths (root info, startup info, event masks, null focus window), optional activities/tabbox/screenlocker.
  - Qt/KF infra: `QObject` signals/slots, timers, DBus, config watchers, i18n.
- **Integration role:** This file is the control hub where backend state changes (outputs, sensors, input, desktop switching) are translated into consistent WM-visible behavior (focus, stacking, geometry, DPMS, visibility, and external protocol-facing state).
- **Risks:**
  - Very high responsibility concentration; regressions can cross-cut focus, outputs, and lifecycle.
  - Async signal/timer ordering sensitivity (sensor reads, output reconfig, DPMS transitions).
  - Mixed ownership patterns (Qt parented objects, `unique_ptr`, raw pointer lists) increase lifetime coupling risk.
  - Large X11 conditional codepaths increase parity and maintenance burden vs Wayland.
  - Stacking/constraint graph consistency must be preserved; missed cleanup can corrupt ordering behavior.
- **Study notes:**
  - Read top-down in this order: constructor/init wiring -> output pipeline -> window add/remove paths -> desktop/focus transitions -> rearrange/client area -> snap/resize helpers.
  - Track signal emitters/consumers for `windowAdded/Removed`, `outputsChanged`, `currentDesktopChanged`, `dpmsStateChanged` to understand side effects.
  - For bugs, classify first by domain: output config vs focus/activation vs stacking vs desktop visibility, then narrow to corresponding method clusters.

## [sources/desktop/kwin/src/workspace.h](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/workspace.h)
- **Purpose:** Public and private interface contract for `Workspace`; defines WM orchestration API, signals/slots surface, feature-conditional behavior, and core state members.
- **Important symbols/configuration:**
  - Core APIs: focus/activation, stacking, output switching, desktop movement, client area queries, tiling/root tile access.
  - Lifecycle and control slots: `reconfigure()`, desktop/screen navigation slots, window operation slots.
  - Signals exposing state transitions to scripting/UI/effects (`workspaceInitialized`, `windowAdded`, `outputsChanged`, etc.).
  - `DpmsState` enum and output config entrypoint `applyOutputConfiguration()`.
  - Build-time gates: `KWIN_BUILD_X11`, `KWIN_BUILD_TABBOX`, `KWIN_BUILD_ACTIVITIES`.
- **Dependencies:**
  - Broad forward declarations show cross-module coupling (`Window`, `LogicalOutput`, `VirtualDesktop`, `ScreenEdges`, `TileManager`, sensors, X11 types).
  - Qt meta-object system (`QObject`, signals/slots, `QTimer`) and NETWM/XCB types for X11 paths.
- **Integration role:** Acts as the boundary that other KWin components depend on for workspace-wide operations and events; also codifies invariants via helper classes like `StackingUpdatesBlocker`.
- **Risks:**
  - API breadth makes behavioral changes hard to localize.
  - Many mutable member collections (`m_windows`, stacking lists, constraints, outputs) require strict consistency rules.
  - Conditional compilation can hide dead paths until specific build/runtime combinations.
- **Study notes:**
  - Use as an index before reading `.cpp`; map each signal/slot to its implementation and callers.
  - Pay attention to comments describing semantic expectations (focus policy, client area semantics, null focus behavior).

## [sources/desktop/kwin/src/x11eventfilter.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/x11eventfilter.cpp)
- **Purpose:** Implements `X11EventFilter` construction/destruction and generic-event detection, with automatic registration into `kwinApp()` event filter registry.
- **Important symbols/configuration:**
  - Constructors support plain event types and XGE (`XCB_GE_GENERIC`) filtering by extension opcode + generic subtype list.
  - Destructor unregisters filter if `kwinApp()` still exists.
  - `isGenericEvent()` validates the single-type `XCB_GE_GENERIC` case.
- **Dependencies:**
  - `main.h` for `kwinApp()` registration API.
  - XCB event constants/types.
- **Integration role:** Common base utility for X11-specific components to hook into centralized event dispatch without repeating registration boilerplate.
- **Risks:**
  - Lifetime ordering during shutdown; destructor guards with `if (kwinApp())`, but caller lifetime discipline still matters.
  - Incorrect constructor usage (wrong opcode/subtype tuple) can silently miss intended events.
- **Study notes:**
  - Confirm downstream dispatch logic matches `eventTypes()/extension()/genericEventTypes()` semantics.
  - Useful for tracing why an X11 extension event is not being handled.

## [sources/desktop/kwin/src/x11eventfilter.h](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/x11eventfilter.h)
- **Purpose:** Declares abstract X11 event filter interface used by KWin components.
- **Important symbols/configuration:**
  - Constructors for three filter modes: single type, single type + subtype, and multi-type.
  - Accessors: `eventTypes()`, `extension()`, `genericEventTypes()`.
  - Pure virtual `event(xcb_generic_event_t *)` returning consume/pass-through.
  - `isGenericEvent()` helper to identify XGE filters.
- **Dependencies:**
  - `xcb/xcb.h`, Qt `QList`, and `kwin_export.h`.
- **Integration role:** Defines consistent contract for event interception and ownership model across X11 handlers.
- **Risks:**
  - API does not enforce semantic correctness between event type and extension fields; misuse is possible at call sites.
  - Returning wrong consume flag can alter global X11 event flow.
- **Study notes:**
  - When auditing X11 input/event behavior, enumerate subclasses of `X11EventFilter` and inspect their `event()` consume policy.

