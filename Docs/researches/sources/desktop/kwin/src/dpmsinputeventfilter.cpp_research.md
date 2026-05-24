# Research: sources/desktop/kwin/src/dpmsinputeventfilter.cpp

Source group: `group-011229-eceecaccaa71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/debug_console.h`
- **Purpose:** Declares the Debug Console UI/backend used to inspect windows, input events/devices, GL info, clipboard data sources, and effect loading state.
- **Important symbols/config:** `DebugConsoleModel`, `InputDeviceModel`, `DataSourceModel` (`QAbstractItemModel` subclasses); `DebugConsoleFilter` (`InputEventSpy` logger); `DebugConsole` widget; effect tab widgets (`DebugConsoleEffectItem`, `DebugConsoleEffectsTab`); `InternalIdRole`.
- **Dependencies:** KWin window types (`Window`, `WaylandWindow`, `X11Window`, `InternalWindow`), input event types, Qt model/view widgets, `AbstractDataSource`.
- **Integration role:** Sits on top of `InputRedirection` and workspace/window tracking; exposes internal runtime state via Qt views/tabs.
- **Risks:** Heavy event logging may be noisy/costly; model indices rely on dynamic window lists and correct add/remove synchronization.
- **Study notes:** Match class declarations with implementation to map each model’s row hierarchy and what `InternalIdRole` encodes.

### `sources/desktop/kwin/src/debug_console.ui`
- **Purpose:** Qt Designer layout for Debug Console tabs.
- **Important symbols/config:** Tabs: `Windows`, `Input Events`, `Input Devices`, `OpenGL`, `Keyboard`, `Clipboard`; key widgets like `windowsView`, `pickWindowButton`, `inputTextEdit`, `clipboardContent`, `primaryContent`.
- **Dependencies:** Qt Widgets UI runtime (`uic`-generated `Ui::DebugConsole`).
- **Integration role:** Static UI skeleton consumed by `DebugConsole` C++ logic.
- **Risks:** UI text/structure drift if backend code expects renamed widget object names.
- **Study notes:** Use object names as contract points for signal-slot wiring in implementation.

### `sources/desktop/kwin/src/dpmsinputeventfilter.cpp`
- **Purpose:** Input filter that wakes displays (DPMS on) on user interaction, with double-tap wake and proximity guard.
- **Important symbols/config:** `DpmsInputEventFilter`, `notify()`, `m_enableDoubleTap` from `[Wayland] DoubleTapWakeup` config, `ProximitySensor`, `m_doubleTapTimer`.
- **Dependencies:** `InputEventFilter` pipeline, `workspace()->requestDpmsState(...)`, Qt double-click interval, proximity sensor utility.
- **Integration role:** Early input stage dedicated to power/display wake behavior.
- **Risks:** Gesture timing edge cases; multi-touch cancellation logic may miss uncommon sequences; relies on sensor reading freshness.
- **Study notes:** Return values matter: many handlers return `true` (consume), but some keys return `false` intentionally (media/wakeup/release).

### `sources/desktop/kwin/src/dpmsinputeventfilter.h`
- **Purpose:** Interface/state for DPMS wake input filter.
- **Important symbols/config:** Overrides for pointer/keyboard/touch/tablet events; fields `m_secondTap`, `m_proximityClose`, `m_touchPoints`.
- **Dependencies:** `input.h` event type declarations; Qt timers/containers.
- **Integration role:** Declares behavior plugged into input filter ordering (`InputFilterOrder::Dpms` in cpp).
- **Risks:** Stateful gesture variables can desync if lifecycle assumptions break.
- **Study notes:** Cross-check with cpp to confirm which paths call `notify()` and which intentionally do not.

### `sources/desktop/kwin/src/events.cpp`
- **Purpose:** Core X11/XCB event dispatch and handling for workspace and `X11Window`.
- **Important symbols/config:** `findEventWindow()`, `Workspace::workspaceEvent()`, `X11Window::windowEvent()`, focus logic (`focusInEvent`), configure/map/unmap/property/client message handlers, `_NET_WM_MOVERESIZE` via `NETMoveResize`.
- **Dependencies:** XCB/ICCCM/NETWM atoms, workspace focus/stacking machinery, wayland-xwayland bridge (`XwaylandSurfaceV1Interface`).
- **Integration role:** Main X11 compatibility path inside KWin; translates raw X events into window manager state changes.
- **Risks:** High complexity around focus-serial races, synthetic configure behavior, unmanaged-window passthrough, and protocol corner cases.
- **Study notes:** Focus on event consumption semantics (`return true/false`) and serial comparisons in focus stealing prevention.

### `sources/desktop/kwin/src/focuschain.cpp`
- **Purpose:** Maintains MRU and per-desktop focus chains for activation/tab navigation.
- **Important symbols/config:** `update(...)`, `getForActivation(...)`, `nextMostRecentlyUsed`, `nextForDesktop`, `m_separateScreenFocus`, chain mutation helpers.
- **Dependencies:** `Window`, `VirtualDesktop`, `workspace()->activeOutput()`, app-group relation via `Window::belongToSameApplication`.
- **Integration role:** Central policy data structure for deciding next active window.
- **Risks:** Ordering semantics are non-intuitive (MRU stored with newest at end); incorrect updates can cause focus jumps.
- **Study notes:** Verify call-sites that set `m_activeWindow` and when `MakeFirst/MakeLast` are used.

### `sources/desktop/kwin/src/focuschain.h`
- **Purpose:** Public API/docs for focus chain behavior.
- **Important symbols/config:** `Change` enum, desktop-aware activation query methods, slots for desktop add/remove and active window tracking.
- **Dependencies:** Qt object/signals, desktop/window abstractions.
- **Integration role:** Interface consumed by workspace/focus/tabbox logic.
- **Risks:** Header docs use “first/last” wording opposite internal append/prepend intuition.
- **Study notes:** Read with cpp side-by-side to avoid misunderstanding chain direction.

### `sources/desktop/kwin/src/ftrace.cpp`
- **Purpose:** Runtime ftrace marker logger with optional DBus enablement.
- **Important symbols/config:** `FTraceLogger` singleton, env vars `KWIN_PERF_FTRACE`, `KWIN_PERF_FTRACE_FILE`, `/FTrace` DBus object, mount probing from `/proc/mounts`.
- **Dependencies:** Qt DBus/filesystem I/O, Linux tracefs/debugfs layout.
- **Integration role:** Lightweight performance instrumentation sink for KWin internals.
- **Risks:** Permission/path failures are runtime-only warnings; `open()` returns true even after warning path (caller relies on `isEnabled()` actual open state).
- **Study notes:** Confirm how many call-sites guard with `isEnabled()` vs direct `trace()`.

### `sources/desktop/kwin/src/ftrace.h`
- **Purpose:** ftrace API/macro surface for instant and scoped tracing.
- **Important symbols/config:** `FTraceLogger::trace(...)` variadic stream writer, `FTraceDuration` RAII begin/end markers, macros `fTrace(...)`, `fTraceDuration(...)`.
- **Dependencies:** Qt threading/file stream primitives; singleton macros from KWin globals.
- **Integration role:** Shared instrumentation API used across performance-sensitive code.
- **Risks:** `trace()` asserts enabled; misuse without guard may crash in debug builds.
- **Study notes:** RAII context id (`QAtomicInteger`) enables matching begin/end spans in tooling (e.g., GPUVis).

### `sources/desktop/kwin/src/gestures.cpp`
- **Purpose:** Implements swipe/pinch gesture objects and recognizer state machine.
- **Important symbols/config:** `SwipeGesture::s_minimumDelta=200`, `PinchGesture::s_minimumScaleDelta=0.2`, `GestureRecognizer` start/update/end/cancel flows, axis locking.
- **Dependencies:** Qt signals/slots, `SwipeDirection`/`PinchDirection` enums from globals.
- **Integration role:** Shared recognizer used by global shortcuts and other gesture-driven features.
- **Risks:** Direction elimination loops and axis lock thresholds are heuristic; subtle behavior changes affect UX quickly.
- **Study notes:** Track how `m_currentSwipeAxis` and `m_currentDelta` are reset across cancel/end paths.

### `sources/desktop/kwin/src/gestures.h`
- **Purpose:** Gesture class declarations and recognizer API.
- **Important symbols/config:** Base `Gesture` signals (`started/triggered/cancelled`), progress signals, recognizer registration APIs.
- **Dependencies:** Qt object model, KWin gesture enums.
- **Integration role:** Contract layer for gesture producers (input) and consumers (shortcuts/effects).
- **Risks:** Gesture lifetime handling depends on destroyed-signal unregister logic.
- **Study notes:** Registration symmetry (`register*`/`unregister*`) is critical to avoid stale active gestures.

### `sources/desktop/kwin/src/globalshortcuts.cpp`
- **Purpose:** Registers and processes global keyboard/pointer/axis/gesture shortcuts.
- **Important symbols/config:** `GlobalShortcutsManager`, `GlobalShortcut`, KGlobalAccel bridge under `KWIN_BUILD_GLOBALSHORTCUTS`, Backtab workaround, touchscreen forced registration path.
- **Dependencies:** `GestureRecognizer`, Qt actions, optional `KGlobalAccelD`/DBus runtime.
- **Integration role:** Consumes normalized input events from filters and dispatches QAction triggers or external accel checks.
- **Risks:** Mixed internal/external shortcut paths; gesture registration ownership mistakes can produce duplicate/cancel behavior.
- **Study notes:** Check `processKey` special-casing (`PowerOff`, `Backtab`) and axis thresholding (`abs(delta)>=1`).

### `sources/desktop/kwin/src/globalshortcuts.h`
- **Purpose:** Shortcut manager and shortcut-type model declarations.
- **Important symbols/config:** `Shortcut` variant (`KeyboardShortcut`, pointer, axis, realtime swipe/pinch), `DeviceType`, registration and process APIs.
- **Dependencies:** Qt key sequence/action types; KWin input enums.
- **Integration role:** Typing/contracts for shortcut registration and matching.
- **Risks:** `GlobalShortcut` stores gesture pointers as shared pointers; must match construction assumptions in cpp.
- **Study notes:** Equality operators intentionally ignore callback functors; matching is by structural shortcut identity.

### `sources/desktop/kwin/src/group.cpp`
- **Purpose:** X11 window group management (leader/member relation, icon/user-time tracking).
- **Important symbols/config:** `Group` ctor/dtor lifecycle, `addMember/removeMember`, `gotLeader/lostLeader`, `updateUserTime`, `startupIdChanged`, `effect_group`.
- **Dependencies:** Workspace group registry, NETWM (`NETWinInfo`), KStartupInfo, KX11Extras icon retrieval.
- **Integration role:** Supports app-group semantics and effect grouping in X11 path.
- **Risks:** Manual self-deletion via refcount/member emptiness requires strict call discipline.
- **Study notes:** Pay attention to delayed deletion use case (`ref()/deref()`) to avoid use-after-free during multi-step ops.

### `sources/desktop/kwin/src/group.h`
- **Purpose:** Group API and inline accessors for X11-only builds.
- **Important symbols/config:** Build guard `#if !KWIN_BUILD_X11 #error`, member/leader getters, `effectGroup()`, refcount ops.
- **Dependencies:** X11/netwm headers, `X11Window`, `EffectWindowGroup`.
- **Integration role:** Header contract for workspace/window code that manipulates groups.
- **Risks:** X11-only include guard means accidental use in Wayland-only code is compile-time error.
- **Study notes:** Understand ownership: `Group` owns `effect_group` and optional `leader_info`.

### `sources/desktop/kwin/src/hide_cursor_spy.cpp`
- **Purpose:** Input spy that auto-hides cursor on touch and shows it on pointer/tablet activity.
- **Important symbols/config:** `HideCursorSpy`, `m_cursorHidden`, `Cursors::self()->showCursor()/hideCursor()`.
- **Dependencies:** Input spy callbacks and cursor subsystem.
- **Integration role:** UX polish layer in input spy chain, independent of event filtering.
- **Risks:** Mode transitions (tablet relative mode) can feel inconsistent if device reports are noisy.
- **Study notes:** `pointerMotion` ignores warp events; mirrors other “user-initiated only” logic patterns.

### `sources/desktop/kwin/src/hide_cursor_spy.h`
- **Purpose:** Declaration for cursor visibility spy.
- **Important symbols/config:** Overrides for pointer/touch/tablet proximity; private `showCursor/hideCursor`.
- **Dependencies:** `InputEventSpy` interface.
- **Integration role:** Pluggable spy installed by `InputRedirection::setupInputFilters()`.
- **Risks:** Stateful boolean must stay aligned with actual cursor backend state.
- **Study notes:** Minimal class; behavior is fully in cpp.

### `sources/desktop/kwin/src/idle_inhibition.cpp`
- **Purpose:** Tracks windows that request idle inhibition and updates input idle inhibitors.
- **Important symbols/config:** `registerClient`, `update`, `inhibit/uninhibit`, workspace hooks on `windowAdded` and desktop changes.
- **Dependencies:** `Window`, `SurfaceInterface::inhibitsIdle`, `input()->addIdleInhibitor/removeIdleInhibitor`.
- **Integration role:** Bridge between Wayland idle-inhibit protocol state and core idle detector suppression.
- **Risks:** Relies on visibility checks (`isShown` + current desktop); activity support TODO noted.
- **Study notes:** Closed-window cleanup disconnects stored surface connection; map correctness is important.

### `sources/desktop/kwin/src/idle_inhibition.h`
- **Purpose:** API for idle inhibition coordinator.
- **Important symbols/config:** `m_connections` map of per-window surface-signal connections.
- **Dependencies:** Qt object/signals, `Window`.
- **Integration role:** Declares lifecycle and update hooks used after workspace creation.
- **Risks:** Connection map must stay synchronized with window lifetime.
- **Study notes:** Simple wrapper; core policy lives in cpp `update()`.

### `sources/desktop/kwin/src/idledetector.cpp`
- **Purpose:** Per-timeout idle/resumed detector integrated with input activity and inhibitor state.
- **Important symbols/config:** `OperatingMode` behavior, `QBasicTimer`, `activity()`, `setInhibited()`, `idle/resumed` signals.
- **Dependencies:** `InputRedirection` detector registration.
- **Integration role:** Primitive used by higher-level idle management and protocol surfaces.
- **Risks:** Timer stop/start interactions with inhibition toggles can produce edge timing differences.
- **Study notes:** `IgnoresInhibitors` mode is hard override; inhibition calls become no-ops.

### `sources/desktop/kwin/src/idledetector.h`
- **Purpose:** Declaration of idle detector utility class.
- **Important symbols/config:** ctor timeout/mode, inhibition API, `timerEvent` override, state flags.
- **Dependencies:** Qt timer/object system.
- **Integration role:** Reusable idle state component in input subsystem.
- **Risks:** Consumers must keep object alive; removal from input occurs in destructor.
- **Study notes:** Timeout is `std::chrono::milliseconds`, making call-sites type-safe.

### `sources/desktop/kwin/src/input.cpp`
- **Purpose:** Central input redirection pipeline: device hookup, event spies, ordered filters, focus hit-testing, forwarding to Wayland/X11/effects/shortcuts.
- **Important symbols/config:** `InputEventFilter` default no-op virtuals; many concrete filters (`VirtualTerminalFilter`, `LockScreenFilter`, `GlobalShortcutFilter`, `WindowActionInputFilter`, `ForwardInputFilter`, `DragAndDropInputFilter`, etc.); `InputRedirection` singleton; idle detector/inhibitor management.
- **Dependencies:** Nearly all input-adjacent subsystems: `Workspace`, `SeatInterface`, pointer/keyboard/touch/tablet handlers, effects, screen edges, popup/decorations, global shortcuts, input method, XWayland/tablet protocols.
- **Integration role:** Core orchestrator that orders and dispatches every input event path.
- **Risks:** Very high complexity and ordering sensitivity; `true` return consumes event, so filter order regressions can break interaction/security/UX; mixed compile-time feature flags alter behavior matrices.
- **Study notes:** Key learning axis is filter order (`InputFilterOrder`) plus spy-vs-filter distinction; trace one event type end-to-end (e.g., pointer button) to understand full pipeline.

