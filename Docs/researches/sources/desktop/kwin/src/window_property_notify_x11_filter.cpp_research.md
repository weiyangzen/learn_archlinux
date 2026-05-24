# Research: sources/desktop/kwin/src/window_property_notify_x11_filter.cpp

Source group: `group-011234-83e342983ff9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/waylandwindow.cpp`
- **Purpose**: Implements `WaylandWindow`, the Wayland-specific `Window` subclass behavior for identity, geometry updates, output tracking, grouping cleanup, caption/resource updates, and client termination.
- **Important symbols/config**
  - `WaylandGeometryType` flags (`Client`, `Frame`, `Buffer`) used in `updateGeometry()` to emit only necessary geometry signals.
  - `WaylandWindow::WaylandWindow(SurfaceInterface*)`: initializes `m_isScreenLocker`, `m_pid`, connects to `shadowChanged`, `frameGeometryChanged`, and workspace output changes.
  - `killWindow()`: SIGTERM path for external processes; immediate `ClientConnection::destroy()` when pid is current process or `0`; delayed destroy fallback (5s timer).
  - `updateClientOutputs()`: pushes intersecting and largest output to `SurfaceInterface`.
  - `frameRectToBufferRect()`: uses `snapToPixels(surface()->size(), targetScale())`.
  - `updateGeometry()`: updates `m_clientGeometry/m_frameGeometry/m_bufferGeometry`, output, rules (`Position|Size`), and emits related signals.
- **Dependencies**
  - Wayland server stack: `SurfaceInterface`, `ClientConnection`, `Display`.
  - Core/window manager context: `workspace()`, `waylandServer()`, `WindowItemWayland`.
  - Qt timers/signals and Unix process APIs (`kill`, `SIGTERM`, `getpid`).
- **Integration role**: Bridges Wayland surface lifecycle and geometry/output semantics into the generic `Window` model used by compositor, rules, and effects.
- **Risks**
  - `killWindow()` may terminate wrong/reused PID if process identity changed externally.
  - `updateClientOutputs()` depends on non-empty aligned frame geometry; transient empty states may delay output updates.
  - `updateResourceName()` depends on executable path existence; missing metadata can reduce app matching quality.
- **Study notes**
  - Compare with X11 window subclass for parity gaps (e.g., termination, role/app grouping behavior).
  - Track where `moveResizeInternal()` in Wayland subclass eventually calls `updateGeometry()` to understand async configure/commit timing.

## `sources/desktop/kwin/src/waylandwindow.h`
- **Purpose**: Declares the Wayland-specific `Window` interface contract and overrides.
- **Important symbols/config**
  - Overrides: `captionNormal`, `captionSuffix`, `pid`, `isClient`, `isLockScreen`, `isLocalhost`, `resizeWithChecks`, `killWindow`, `windowRole`.
  - Protected behavior hooks: `belongsToSameApplication`, `belongsToDesktop`, `updateCaption`, `updateClientOutputs`, `createItem`, `cleanGrouping`, `updateGeometry`, `markAsMapped`.
  - State: `m_captionNormal`, `m_captionSuffix`, `m_isScreenLocker`, immutable `m_pid`.
- **Dependencies**: Inherits heavy behavior from `Window`; depends on `SurfaceInterface` ownership and Wayland scene item creation.
- **Integration role**: Narrow specialization layer above `Window` for Wayland clients while reusing common policy/state machinery.
- **Risks**
  - Tight coupling to base-class expectations (signals/state updates) means missed override behavior can desync UI/effects.
- **Study notes**
  - Use this header as entry map for Wayland-vs-generic behavior boundaries before diving into larger `Window` logic.

## `sources/desktop/kwin/src/window.cpp`
- **Purpose**: Core implementation of KWin’s abstract `Window` state machine: geometry, stacking/layering, focus/activation, rules, decoration, move/resize interaction, tiling, desktop/activity assignment, and protocol bridge updates.
- **Important symbols/config**
  - Lifecycle/refcount: `ref()/unref()`, `markAsDeleted()`, `ready_for_painting`.
  - Geometry model: `m_frameGeometry`, `m_clientGeometry`, `m_bufferGeometry`, `moveResizeGeometry`, conversion helpers, `checkWorkspacePosition()`, `keepInArea()`, `ensureSpecialStateGeometry()`.
  - Interactive move/resize subsystem: `startInteractiveMoveResize`, `updateInteractiveMoveResize`, `finishInteractiveMoveResize`, confinement helpers (`confineInteractiveMove/Resize`), gravity handling, delayed start, cursor updates.
  - Layering/state: `belongsToLayer()`, `updateLayer()`, keep-above/below, fullscreen/active interactions.
  - Rules engine integration: `setupWindowRules`, `applyWindowRules`, `updateWindowRules`.
  - WM protocol bridge: `setupWindowManagementInterface()` syncing window state to `PlasmaWindowInterface` and handling requests back into window actions.
  - Tiling/electric borders: quick tile mode composition, output transitions, tile management (`requestTile`, `commitTile`, `setQuickTileMode`).
  - Decoration/input shaping: `setDecoration`, `updateDecorationInputShape`, border radii, decoration-triggered move/resize and double-click operations.
- **Dependencies**
  - Major subsystems: `Workspace`, outputs, tile manager, focus chain, input/pointer, compositor scene items, rulebook, Plasma window management, activities, decorations.
  - Wayland data types still used in base (`SurfaceInterface`, output transform/color).
  - Qt event/timer infrastructure and KDE libs (`KDesktopFile`, KDecoration3).
- **Integration role**: Central orchestration point connecting policy (rules/options), user interaction, rendering metadata, and protocol exposure across X11/Wayland subclasses.
- **Risks**
  - Very high complexity and state coupling (interactive move/resize + tiling + maximize/fullscreen + output migration).
  - Many virtual no-op hooks (`doSet*`) rely on subclasses to enforce backend consistency.
  - Frequent signal emissions; ordering mistakes can cause subtle regressions in effects, scripts, or shell integration.
  - Output/desktop/activity transitions can produce edge-case drift if intermediate geometry/output assumptions break.
- **Study notes**
  - Read in slices: geometry pipeline, interaction pipeline, rules pipeline, protocol bridge.
  - Trace key transitions with signal flow (`frameGeometryChanged`, `outputChanged`, `interactiveMoveResize*`) to understand side effects.
  - Cross-reference subclass implementations of `moveResizeInternal`, fullscreen/maximize methods, and close/kill semantics.

## `sources/desktop/kwin/src/window.h`
- **Purpose**: Defines the `Window` abstract API, Qt properties/signals, shared state members, and extension points for backend-specific window types.
- **Important symbols/config**
  - Extensive `Q_PROPERTY` surface for scripting/effects/UI.
  - Abstract requirements: `windowType`, `resizeWithChecks`, `isCloseable`, `destroyWindow`, `killWindow`, `moveResizeInternal`, focus/input/movability/resizability checks, `updateCaption`, application matching.
  - Move/resize data struct (`m_interactiveMoveResize`) and electric border/tiling state.
  - Geometry, output, decoration, rules, activity/desktop, app menu, capture exclusion fields.
  - `SameApplicationCheck` flags define cross-process matching policy knobs.
- **Dependencies**
  - Core geometry/output types, options/rules, scene/effects abstractions, cursor/gravity utils, Qt object system.
- **Integration role**: Contract and shared storage for all managed window implementations (Wayland, X11, internal/unmanaged variants).
- **Risks**
  - API breadth makes invariants easy to violate in subclasses (especially geometry/signal coherence).
  - Property exposure means behavior changes can break scripts/effects even when compositor visuals seem fine.
- **Study notes**
  - Treat as authoritative model of window state ownership and signal semantics.
  - Pair with `window.cpp` for behavior and with subclass headers for backend-specific obligations.

## `sources/desktop/kwin/src/window_property_notify_x11_filter.cpp`
- **Purpose**: X11 event filter forwarding `XCB_PROPERTY_NOTIFY` events to effects when atom type is registered.
- **Important symbols/config**
  - `WindowPropertyNotifyX11Filter::event(...)`:
    - Checks `m_effects->isPropertyTypeRegistered(pe->atom)`.
    - Emits `propertyNotify(nullptr, atom)` for root window.
    - Resolves managed (`findClient`) or unmanaged (`findUnmanaged`) windows and emits with `effectWindow()`.
- **Dependencies**
  - X11 event layer (`X11EventFilter`, XCB event structs).
  - Effects bridge (`EffectsHandler`), workspace lookup APIs.
- **Integration role**: Minimal adapter from raw X11 property-change events into effect-system notifications.
- **Risks**
  - If a relevant atom is not registered, effects won’t observe updates.
  - Window lookup race cases (window gone before lookup) silently drop notifications.
- **Study notes**
  - Useful when debugging effect behavior that depends on X11 properties (root vs window-scoped).

## `sources/desktop/kwin/src/window_property_notify_x11_filter.h`
- **Purpose**: Declares the `WindowPropertyNotifyX11Filter` class.
- **Important symbols/config**
  - Inherits `X11EventFilter`.
  - Constructor takes `EffectsHandler*`.
  - Overrides `event(xcb_generic_event_t*)`.
  - Stores non-owning `EffectsHandler *m_effects`.
- **Dependencies**: X11 event filter base and effects handler forward declaration.
- **Integration role**: Thin declaration for the X11 property-notify forwarding component.
- **Risks**
  - Lifetime coupling: assumes `m_effects` outlives the filter.
- **Study notes**
  - Straightforward; behavior is fully in `.cpp`.

