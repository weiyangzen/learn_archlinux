# Research: sources/input/fcitx5/src/modules/xcb/xcbconvertselection.cpp

Source group: `group-022626-3380dcf08059`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/modules/xcb/CMakeLists.txt`
- Purpose: Builds and installs the XCB addon module for Fcitx5 when `ENABLE_X11` is on.
- Important symbols/configuration: `ENABLE_X11`, `ENABLE_DBUS`, `WAYLAND_FOUND`, compile definition `FCITX_XCB_EWMH`, exported module name `XCB`, generated addon config `xcb.conf`.
- Dependencies: Core Fcitx5 + XCB libs (`XCB`, `AUX`, `XKB`, `XFIXES`, `EWMH`, `RANDR`, `KEYSYMS`), `xkbcommon`/`xkbcommon-x11`, `xkbfile`, pthread, optional DBus and WaylandIM modules, notifications module.
- Integration role: Declares addon target `xcb`, installs binary/config metadata, and exports public header API (`xcb_public.h`) for other modules.
- Risks: Feature gating is compile-time; missing optional libs silently changes runtime behavior surface. `FCITX_XCB_EWMH` controls API availability in headers.
- Study notes: This file is the feature matrix root for this module; start here to understand which codepaths can exist in a given build.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcb.conf.in.in`
- Purpose: Addon metadata template for generated `xcb.conf`.
- Important symbols/configuration: `Name=XCB`, `Library=libxcb`, `Type=@FCITX_ADDON_TYPE@`, `Version=@PROJECT_VERSION@`, dependency on `core`.
- Dependencies: Fcitx addon loader and generated substitutions from CMake.
- Integration role: Makes the module discoverable/loadable by Fcitx addon system.
- Risks: Declares only `core` dependency; optional runtime relationships (DBus/WaylandIM/notifications) are handled in code/build, not here.
- Study notes: Useful for runtime packaging/debugging if addon fails to load.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcb_public.h`
- Purpose: Public addon API contract exported to other Fcitx modules/components.
- Important symbols/configuration: callback typedefs (`XCBEventFilter`, connection created/closed callbacks, selection callbacks), `XkbRulesNames`, many `FCITX_ADDON_DECLARE_FUNCTION(...)` declarations.
- Dependencies: Fcitx addon ABI macros, handler tables, focus groups, optional XCB/XEWMH types behind `FCITX_NO_XCB` and `FCITX_XCB_EWMH`.
- Integration role: Defines callable exported functions like connection management, atom/ewmh access, event filter registration, selection conversion, XKB state/rules querying.
- Risks: API surface is macro/flag-dependent; callers must compile with matching feature flags.
- Study notes: This is the authoritative cross-module interface; map each declaration to `XCBModule` exported function implementations.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcbconnection.cpp`
- Purpose: Implements per-display X11/XCB connection lifecycle, event processing, key-grab group switching, selection handling, and XWayland detection.
- Important symbols/configuration: `extensionCheckXWayland`, `xrandrCheckXWayland`, `filterEvent`, `grabXKeyboard/ungrabXKeyboard`, `navigateGroup/acceptGroupChange`, XFixes setup, EWMH init, atom cache.
- Dependencies: XCB core + randr/xfixes/ewmh/keysyms, Fcitx instance/input method/input context managers, `XCBKeyboard`, `XCBEventReader`, `XCBConvertSelectionRequest`, optional WaylandIM and notifications.
- Integration role: Central runtime engine for one display; receives events (via reader), updates Fcitx focus/group behavior, exposes services used by `XCBModule`.
- Risks: Exception in constructor bubbles to caller; `openConnectionChecked` swallows error detail. Event-path complexity (XWayland + WaylandIM + grabs) is fragile and timing-sensitive. Selection conversion assumes limited property payload path (`bufLimit=256`, requires `bytes_after==0`).
- Study notes: Follow event flow: worker thread queues events -> `processEvent()` -> `filterEvent()` branches. Group switching logic depends on key-press/release/modifier tracking and may be edge-case heavy.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcbconnection.h`
- Purpose: Declares `XCBConnection` state and APIs for one X display connection.
- Important symbols/configuration: selection registries (`selections_`, `convertSelections_`), event filters, keyboard-grab state (`doGrab_`, `keyboardGrabbed_`), XWayland flag, focus group, atom cache.
- Dependencies: XCB types, Fcitx key/event/handler infra, `XCBKeyboard`, `XCBEventReader`.
- Integration role: Internal module unit used by `XCBModule` map of display-name -> connection.
- Risks: Many mutable state flags and async event sources increase invariant burden (destruction order comments imply lifecycle sensitivity).
- Study notes: Header fields provide quick mental model of subsystem responsibilities: connection, keyboard/XKB, event ingestion, selection pipeline, and group switching state.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcbconvertselection.cpp`
- Purpose: Implements one asynchronous X11 selection conversion request with fallback target types and timeout.
- Important symbols/configuration: fallback list behavior (`STRING`, optional `UTF8_STRING`), 5s timer, `handleReply()` retry path, callback cleanup semantics.
- Dependencies: `XCBConnection` APIs (`atom`, `connection`, `serverWindow`), XCB selection/property calls, Fcitx event loop timer.
- Integration role: Objects are stored in connection handler table; replies are matched in `XCBConnection::filterEvent`.
- Risks: Fallback order uses `back()` and pop semantics; correctness depends on caller expectations and X server reply type. Timeout is hardcoded.
- Study notes: Callback-copy before cleanup is intentional to avoid use-after-free if callback removes the request.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcbconvertselection.h`
- Purpose: Declares `XCBConvertSelectionRequest` data and API.
- Important symbols/configuration: immutable `selection_`/`property_` identifiers for reply matching, `fallbacks_`, `realCallback_`, `timer_`.
- Dependencies: Fcitx event source types, XCB callback/type aliases from `xcb_public.h`.
- Integration role: Value type stored in handler table entries managed by `XCBConnection`.
- Risks: Copy disabled, default constructor allowed; callers must ensure fully initialized object before use.
- Study notes: Minimal class; logic lives in `.cpp`.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcbeventreader.cpp`
- Purpose: Runs a worker thread to read XCB events and dispatch processing back to main dispatcher safely.
- Important symbols/configuration: `run()`, `onIOEvent()`, `wakeUp()`, post-event flush hook, connection error handling scheduling deferred removal.
- Dependencies: XCB fd polling, Fcitx `EventLoop`, `EventDispatcher`, `TrackableObject` context scheduling.
- Integration role: Decouples blocking/IO event collection from main loop while preserving main-thread processing in `XCBConnection::processEvent`.
- Risks: Cross-thread scheduling/lifetime coupling is complex; safe-context scheduling mitigates use-after-free, but still concurrency-sensitive.
- Study notes: Distinguish two paths: fd `IOEventFlag::In` reads kernel events; `wakeUp()` path drains queued events after explicit flush.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcbeventreader.h`
- Purpose: Declares async reader class and event queue handoff API.
- Important symbols/configuration: `events()` swaps out protected list, `dispatcherToMain_`/`dispatcherToWorker_`, `hadError_`, thread handle.
- Dependencies: mutex/thread, XCB event types, Fcitx event dispatching primitives.
- Integration role: Owned by `XCBConnection`; acts as boundary between worker IO and main-thread logic.
- Risks: Ordering assumptions around destructor/join and pending scheduled callbacks.
- Study notes: `events()` swap pattern minimizes lock hold time and avoids per-event contention.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcbkeyboard.cpp`
- Purpose: Handles XKB integration: keymap/state tracking, layout switching, RMLVO management, and XKB/X property event reactions.
- Important symbols/configuration: `hasXKB_`, `updateKeymap`, `xkbRulesNames`, `initDefaultLayout`, `setRMLVOToServer`, `setLayoutByName`, override knobs from `XCBConfig` (`allowOverrideXKB`, `alwaysSetToGroupLayout`), xmodmap refresh logic.
- Dependencies: xcb-xkb extension, xkbcommon/xkbcommon-x11, X11 XKB rules headers, Fcitx event/input method APIs, optional DBus module for `lockGroup`.
- Integration role: Per-connection keyboard backend used by `XCBConnection::filterEvent` and module-level XKB APIs.
- Risks: Low-level manual request packing in `setRMLVOToServer` is brittle. Mix of XKB extension state, root properties, and delayed timers can race. External `xmodmap` process invocation adds environment/runtime variability.
- Study notes: Two-level fallback model is key: prefer server/device keymap (`xkb_x11_*`), fallback to rule-name compilation if needed.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcbkeyboard.h`
- Purpose: Declares keyboard/XKB manager class for one XCB connection.
- Important symbols/configuration: layout mutation/search methods, event handler hook, cached RMLVO fields and default layout vectors, delayed timers (`updateKeymapEvent_`, `xmodmapTimer_`).
- Dependencies: XCB/XKB types, xkbcommon, Fcitx event loop and handler types.
- Integration role: Companion component to `XCBConnection` for keyboard-specific behavior.
- Risks: Stateful class with cached server/client keymap metadata; consistency depends on timely event handling.
- Study notes: Public methods clearly split into keymap maintenance, layout management, and event handling.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcbmodule.cpp`
- Purpose: Implements addon-level manager for multiple X display connections and exported module functions.
- Important symbols/configuration: constructor reads config and default `DISPLAY`; `openConnectionChecked`; callback registration for connection lifecycle; `removeConnection` main-display exit behavior; `isClientDisconnectModeTerminate`.
- Dependencies: Fcitx addon framework, config parsing, environment/session helpers, `XCBConnection`.
- Integration role: Top-level addon instance and export surface consumed through `xcb_public.h` declarations.
- Risks: `openConnectionChecked` catches exceptions and drops error details (silent failure except boolean). Main-display disconnection can trigger process exit under X11 session policy.
- Study notes: Connection map (`conns_`) is the core state; most APIs are thin forwarders into selected `XCBConnection`.

### FILE: `sources/input/fcitx5/src/modules/xcb/xcbmodule.h`
- Purpose: Declares `XCBModule`, its config schema, exported addon methods, and logging macros.
- Important symbols/configuration: `XCBConfig` options (`allowOverrideXKB`, `alwaysSetToGroupLayout`, conditional `clientDisconnectModeTerminate`), dependency loaders (`notifications`, `waylandim`), export macros for all public functions.
- Dependencies: Fcitx config system, addon framework, XCB/ewmh/xfixes types, `XCBConnection`.
- Integration role: ABI and policy definition for the module; binds config/UI metadata and runtime service API.
- Risks: Conditional compile options alter config surface and runtime behavior; typo in annotation struct name (`Extened...`) is cosmetic but notable for maintainability.
- Study notes: Use this header to map config options to codepaths (`xcbkeyboard.cpp` and `xcbconnection.cpp`) during behavior tracing.

