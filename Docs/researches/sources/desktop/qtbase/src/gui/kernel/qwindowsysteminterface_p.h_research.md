# Research: sources/desktop/qtbase/src/gui/kernel/qwindowsysteminterface_p.h

Source group: `group-014357-7832e992cb2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/kernel/qwindow.cpp`

- **Purpose:** Main implementation of `QWindow` lifecycle, visibility/state transitions, geometry/screen/DPI handling, event dispatch, native handle bridging, and platform-window creation/destruction.
- **Important symbols/configuration:**
  - Core lifecycle: `QWindowPrivate::init/create/destroy`, `QWindow::create/destroy/close`.
  - Visibility/state: `setVisible`, `updateVisibility`, `setWindowStates`, `show*()` helpers.
  - Parent/transient/screen: `setParent`, `setTopLevelScreen`, `windowRecreationRequired`, `emitScreenChangedRecursion`.
  - DPI/coords: `updateDevicePixelRatio`, `mapToGlobal/mapFromGlobal`, `QHighDpi::*` conversions.
  - Input/event routing: `QWindow::event`, per-event virtual handlers, popup forwarding (`forwardToPopup`), context-menu synthesis.
  - Platform integration: `QPlatformWindow` calls (`setGeometry`, `setVisible`, `requestUpdate`, move/resize, grabs, cursor, opacity, mask).
  - Feature gates: `QT_CONFIG(accessibility|draganddrop|wheelevent|tabletevent|vulkan)`, `QT_NO_CONTEXTMENU`, `QT_NO_CURSOR`, OS guards.
- **Dependencies:** Strong coupling to `QGuiApplicationPrivate`, `QWindowSystemInterfacePrivate`, `QPlatformIntegration/QPlatformWindow`, `QScreen`, `QHighDpiScaling`, optional OpenGL/Vulkan/accessibility modules.
- **Integration role:** Central bridge between public `QWindow` API and QPA backend behavior; ensures Qt-level signals/events/properties stay coherent with native window state.
- **Risks:**
  - Ordering-sensitive lifecycle paths (destroy/recreate/reparent/visibility) can cause reentrancy or stale pointers if changed carelessly.
  - High-DPI screen-switch geometry logic is subtle; regressions likely on multi-screen or mixed-DPI setups.
  - Modal/popup/input forwarding behavior depends on global app-private lists and acceptance semantics.
  - Some documented FIXME/workarounds indicate known edge cases (DPI change flow, creation-time event ordering, platform variance).
- **Study notes:** Trace these flows first: `setVisible()` -> `create()` -> show/hide events; `setGeometry()` with screen migration; `event()` close path and last-window-closed logic; DPR update via `screenChanged` and platform event callbacks.

---

## `sources/desktop/qtbase/src/gui/kernel/qwindow.h`

- **Purpose:** Public API contract for `QWindow` (properties, signals, slots, virtual event handlers, geometry/state APIs, native mapping helpers).
- **Important symbols/configuration:**
  - Public enums: `Visibility`, `AncestorMode`.
  - Extensive `Q_PROPERTY` set (inherited by `QQuickWindow`; versioned revisions are explicitly required).
  - Event override surface: `event()` plus key/mouse/touch/tablet/paint/show/hide/close hooks.
  - Native/platform-facing entrypoints: `handle()`, `fromWinId()`, `nativeEvent()`, `QT_DECLARE_NATIVE_INTERFACE_ACCESSOR(QWindow)`.
- **Dependencies:** `QObject` + `QSurface` multiple inheritance; references to `QPlatformWindow`, `QScreen`, `QAccessibleInterface`, optional cursor/vulkan classes.
- **Integration role:** Defines the stable app-facing abstraction consumed by Qt Widgets/Quick/backend code; connects moc signals/slots and versioned QML-exposed properties.
- **Risks:**
  - Property additions are high-impact due to QML namespace exposure and revisioning constraints.
  - ABI/API stability pressure: signature changes ripple to many modules and platform plugins.
- **Study notes:** Read with `qwindow.cpp` to map declaration-to-behavior; pay attention to revision tags (`Q_REVISION`) and private-property handling of `transientParent`.

---

## `sources/desktop/qtbase/src/gui/kernel/qwindow_p.h`

- **Purpose:** Internal private state and helper methods for `QWindow`; not public API.
- **Important symbols/configuration:**
  - State fields: `platformWindow`, `parentWindow`, `topLevelScreen`, geometry, DPR cache, visibility/window state, modality, size constraints, cursor state.
  - Internal policies: `PositionPolicy` (`WindowFrameInclusive/Exclusive`), `positionAutomatic`, `resizeAutomatic`.
  - Core helpers: creation/destruction, screen connection, visibility updates, min/max clamping, popup/context handling, DPR recalculation.
- **Dependencies:** `QObjectPrivate`, `QPlatformWindow`, `QScreen`, `QPointer`, optional Vulkan/cursor types.
- **Integration role:** Encapsulates mutable internals and platform coupling so public `QWindow` remains API-stable.
- **Risks:**
  - Direct manipulation of many state flags means high regression potential from small ordering changes.
  - Private API can change across versions; external usage is unsafe.
- **Study notes:** Use as state map while reading `qwindow.cpp`; it clarifies why many code paths set multiple booleans before/after platform calls.

---

## `sources/desktop/qtbase/src/gui/kernel/qwindowdefs.h`

- **Purpose:** GUI-wide forward declarations and foundational window typedefs (`WId`, window/widget lists, mapper/set helpers).
- **Important symbols/configuration:**
  - `typedef QT_PREPEND_NAMESPACE(quintptr) WId;`
  - Platform include hook for Windows: `qwindowdefs_win.h` under `Q_OS_WIN`.
  - Legacy/global forward declarations for many GUI classes.
- **Dependencies:** Core Qt macros/types and conditional platform headers.
- **Integration role:** Lightweight shared definitions to reduce include cost/coupling across GUI headers.
- **Risks:** `WId` is intentionally opaque/platform-dependent; assumptions about native handle semantics are unsafe cross-platform.
- **Study notes:** Treat as foundational type/header plumbing, not behavior logic.

---

## `sources/desktop/qtbase/src/gui/kernel/qwindowdefs_win.h`

- **Purpose:** Windows-specific native-handle type declarations and strictness macros (`STRICT`, `Q_DECLARE_HANDLE`) used by Qt GUI headers.
- **Important symbols/configuration:**
  - Handle declarations for `HWND`, `HDC`, `HICON`, `HGLRC`, etc.
  - `Q_WINSTRICT` / `STRICT` / `NO_STRICT` macro choreography.
- **Dependencies:** Windows ABI conventions; guarded to avoid redefining types if already present.
- **Integration role:** Provides portable declaration layer without requiring full Windows headers at this point.
- **Risks:** Macro/typedef mismatches with external Windows includes can cause compile friction.
- **Study notes:** Mostly compatibility scaffolding; useful when debugging Windows build/type conflicts.

---

## `sources/desktop/qtbase/src/gui/kernel/qwindowsysteminterface.cpp`

- **Purpose:** QPA event ingress and dispatch engine: platform plugins call `QWindowSystemInterface::*`; events are transformed, queued/dispatched sync or async, and forwarded to `QGuiApplicationPrivate`.
- **Important symbols/configuration:**
  - Delivery model: `DefaultDelivery`, `SynchronousDelivery`, `AsynchronousDelivery` via `QWindowSystemHelper`.
  - Global queue/state: `QWindowSystemInterfacePrivate::windowSystemEventQueue`, `eventAccepted`, `eventsFlushed`, `synchronousWindowSystemEvents`.
  - Event handlers for mouse/key/touch/wheel/tablet/gesture/expose/geometry/screen/application/theme/context menu.
  - High-DPI conversion at ingress (`QHighDpi::fromNative*`).
  - Screen lifecycle handlers: `handleScreenAdded/Removed/PrimaryScreenChanged`.
  - Testing exports: `qt_handleMouseEvent`, `qt_handleKeyEvent`, `qt_handleTouchEvent*`.
- **Dependencies:** `QGuiApplicationPrivate`, `QAbstractEventDispatcher`, `QWindowSystemInterfacePrivate` event types, `QPointingDevicePrivate`, `QPlatformIntegration`, optional DnD/gesture features.
- **Integration role:** Canonical boundary between platform plugin native events and Qt’s internal event processing pipeline.
- **Risks:**
  - Threading/flush behavior is delicate; sync delivery from non-GUI threads can induce ordering surprises.
  - Queue filtering (`ExcludeUserInputEvents`) and accepted-state tracking impact reentrancy-sensitive callers.
  - DPI conversion correctness is critical; wrong coordinate space breaks input/geometry semantics.
  - Some known limitations are explicit (e.g., native double-click path assertion).
- **Study notes:** Follow one full path (e.g., `handleMouseEvent` -> queued event type -> `sendWindowSystemEvents` -> `QGuiApplicationPrivate::processWindowSystemEvent`) before editing any event type.

---

## `sources/desktop/qtbase/src/gui/kernel/qwindowsysteminterface.h`

- **Purpose:** Public (QPA-level) declaration of platform-to-Qt event injection API used by platform plugins and tests.
- **Important symbols/configuration:**
  - Template-based delivery selection on many handlers.
  - `TouchPoint` temporary transport struct for early conversion to `QEventPoint`.
  - Comprehensive handler surface for window/input/screen/app/native/tablet/gesture/context events.
  - Queue control API: `sendWindowSystemEvents`, `flushWindowSystemEvents`, `setSynchronousWindowSystemEvents`.
- **Dependencies:** Depends on Qt GUI event/device/window/screen types and QPA types (`QPlatformScreen`, drag/drop response classes).
- **Integration role:** Stable interface contract for platform backends feeding Qt GUI.
- **Risks:** Misuse by plugins (wrong coordinate space/device registration/order) can produce hard-to-debug cross-platform input bugs.
- **Study notes:** Pair with `.cpp` for actual semantics; declarations alone don’t expose conversion and queueing subtleties.

---

## `sources/desktop/qtbase/src/gui/kernel/qwindowsysteminterface_p.h`

- **Purpose:** Internal event model backing `QWindowSystemInterface`: event type enum, concrete event payload classes, thread-safe queue, handler installation hooks.
- **Important symbols/configuration:**
  - `EventType` bit-patterns (includes `UserInputEvent` mask).
  - Base `WindowSystemEvent` plus typed subclasses (`MouseEvent`, `KeyEvent`, `TouchEvent`, `GeometryChangeEvent`, etc.).
  - `WindowSystemEventList` with mutex-protected append/take/peek/remove.
  - Static globals for timing, sync mode, flush coordination, accepted-state atomic.
  - Touch conversion helpers to/from native transport points.
- **Dependencies:** Private Qt headers (`qevent_p.h`, `qtguiglobal_p.h`), `QMutex/QWaitCondition/QAtomicInt`, pointer-safe wrappers (`QPointer`).
- **Integration role:** Defines the internal ABI/data path that connects platform callback APIs to GUI event processing.
- **Risks:**
  - Enum value collisions/bitmask semantics are sensitive (notably mixed user/non-user event typing).
  - Queue operations and lifetime (`QPointer`) are critical for safety during object deletion/reentrancy.
- **Study notes:** This is the authoritative map of queued payload shapes; use it to validate any change in `qwindowsysteminterface.cpp` handler arguments or processing assumptions.

