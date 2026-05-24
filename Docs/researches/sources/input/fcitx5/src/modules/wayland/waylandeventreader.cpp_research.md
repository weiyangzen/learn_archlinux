# Research: sources/input/fcitx5/src/modules/wayland/waylandeventreader.cpp

Source group: `group-022625-54da4d6a1e90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/modules/wayland/CMakeLists.txt`
- **Purpose**: Builds and registers the `wayland` addon module for Fcitx5, installs runtime metadata, and exports public module interface headers.
- **Important symbols/config**:
  - `add_fcitx5_addon(wayland ...)` creates addon target from `waylandmodule.cpp` and `waylandeventreader.cpp`.
  - Conditional links: `ENABLE_DBUS` adds DBus module; `ENABLE_X11` adds XCB module.
  - `fcitx5_export_module(Wayland ... HEADERS wayland_public.h)` exposes addon API to other modules.
- **Dependencies**: `Fcitx5::Core`, `Wayland::Client`, `Fcitx5::Wayland::Core`, `PkgConfig::Gio`, pthread, notifications module; optional DBus/XCB.
- **Integration role**: Connects build-time feature flags to runtime capabilities (layout sync, diagnostics, XKB propagation).
- **Risks**: Feature-dependent behavior can silently disappear if `ENABLE_DBUS`/`ENABLE_X11` is off; downstream modules rely on exported header/API stability.
- **Study notes**: Verify how `FCITX_INSTALL_ADDONDIR` and addon `wayland.conf` are consumed by addon loader.

### `sources/input/fcitx5/src/modules/wayland/wayland.conf.in.in`
- **Purpose**: Addon manifest template for runtime discovery.
- **Important symbols/config**:
  - `Library=libwayland`, `Category=Module`, `Configurable=True`.
  - Dependency only declares `core:@PROJECT_VERSION@`.
- **Dependencies**: Runtime dependency metadata includes only core; optional module dependencies are handled in build/link, not listed here.
- **Integration role**: Enables addon manager to list/load/configure Wayland module.
- **Risks**: Manifest dependency list may not reflect optional runtime expectations (DBus/X11 behavior is feature-gated in code).
- **Study notes**: Check generated `wayland.conf` post-configure for version/type substitution correctness.

### `sources/input/fcitx5/src/modules/wayland/wayland_public.h`
- **Purpose**: Public cross-addon API contract for `WaylandModule`.
- **Important symbols/config**:
  - Callback types:
    - `WaylandConnectionCreated(name, wl_display*, FocusGroup*)`
    - `WaylandConnectionClosed(name, wl_display*)`
  - Exported addon functions:
    - callback registration (`addConnectionCreatedCallback`, `addConnectionClosedCallback`)
    - connection lifecycle (`openConnection`, `openConnectionSocket`, `reopenConnectionSocket`)
    - keyboard config (`reloadXkbOption`)
    - repeat info query (`repeatInfo`).
- **Dependencies**: Fcitx addon macros/handler table/focus group + Wayland C client types.
- **Integration role**: Stable ABI-like facade for other modules to observe/manage Wayland connections.
- **Risks**: Raw `wl_display*` and `wl_seat*` expose low-level lifetime concerns to consumers.
- **Study notes**: Track all callers of these exported functions to understand module coupling.

### `sources/input/fcitx5/src/modules/wayland/waylandeventreader.cpp`
- **Purpose**: Dedicated threaded Wayland event reader coordinating `prepare_read/read_events` with main-thread dispatch.
- **Important symbols/config**:
  - Main-thread `postEvent_` flushes display and disables itself on Wayland error.
  - Worker thread `run()` owns IO watch on display FD and reacts via `onIOEvent`.
  - Synchronization via `mutex_`, `condition_`, `quitting_`, `isReading_`.
  - `dispatch()` loop: `dispatch_pending` + `flush` until `prepare_read` succeeds, then signals reader.
- **Dependencies**: `wayland-client-core` read/dispatch primitives + fcitx event loop/dispatcher.
- **Integration role**: Bridges nonblocking Wayland protocol IO with Fcitx event model while keeping UI/main loop responsive.
- **Risks**:
  - Concurrency correctness is subtle; wrong `prepare_read/cancel_read/read_events` ordering can deadlock or break protocol.
  - `quit()` schedules `removeConnection()` asynchronously; lifecycle safety depends on `TrackableObject`/watch usage.
- **Study notes**: Good file to reason about thread handoff invariants and where shutdown/error transitions occur.

### `sources/input/fcitx5/src/modules/wayland/waylandeventreader.h`
- **Purpose**: Declares the event-reader thread component and its synchronization state.
- **Important symbols/config**:
  - Core methods: `run`, `onIOEvent`, `dispatch`, `quit`.
  - Cross-thread dispatchers: `dispatcherToMain_`, `dispatcherToWorker_`.
  - State flags guarded by `mutex_`: `quitting_`, `isReading_`.
- **Dependencies**: Fcitx event APIs, trackable object support, internal `display.h`.
- **Integration role**: Encapsulates Wayland FD IO handling for each `WaylandConnection`.
- **Risks**: Class relies on strict lock discipline and destruction order (`thread_` join before dependent objects vanish).
- **Study notes**: Pair with `.cpp` to verify all state transitions are mutex-protected.

### `sources/input/fcitx5/src/modules/wayland/waylandmodule.cpp`
- **Purpose**: Main implementation of Wayland addon: connection lifecycle, keyboard/keymap tracking, XKB/layout sync, diagnostics, addon factory.
- **Important symbols/config**:
  - `WaylandConnection`: opens display (`wl_display_connect` or `..._to_fd`), creates `FocusGroup`, tracks globals/seats, starts `WaylandEventReader`.
  - `WaylandModule` startup:
    - detects Wayland session,
    - loads config (`conf/wayland.conf`),
    - optionally opens default connection,
    - schedules delayed `reloadXkbOption`.
  - Connection APIs: `openConnection*`, `reopenConnectionSocket`, `removeConnection`, callback fanout.
  - Layout/XKB integration:
    - KDE: reads/writes `kxkbrc`, sends DBus signals (`org.kde.keyboard` / `org.kde.kconfig.notify`).
    - GNOME: `GSettings` `org.gnome.desktop.input-sources`.
    - optional X11 propagation via XCB module.
  - `selfDiagnose()` emits notification tips based on desktop + env vars.
- **Dependencies**: Wayland client core, GLib/GSettings/GIO, fcitx config/event/dbus/notifications/xcb internals, desktop/session detection helpers.
- **Integration role**: Central orchestrator between compositor connection state, fcitx input context grouping, desktop keyboard config, and user-facing diagnostics.
- **Risks**:
  - Many environment/desktop-specific branches; behavior divergence across KDE/GNOME/Flatpak/others.
  - Some `catch (const std::exception&) {}` blocks swallow errors (reopen/open socket paths), reducing observability.
  - Minor code smell: stray `conns_.find(name);` before actual lookup in `repeatInfo()`.
- **Study notes**: High-value follow-up is mapping which external modules call exported functions and testing reconnect paths (`reopenConnectionSocket`) under Flatpak/KDE/GNOME.

### `sources/input/fcitx5/src/modules/wayland/waylandmodule.h`
- **Purpose**: Declares addon classes, configuration, exported functions, and logging macros.
- **Important symbols/config**:
  - `WaylandConfig::allowOverrideXKB` (default `true`) gates compositor layout override behavior.
  - `WaylandKeyboard` watches seat capabilities and keyboard events (`keymap`, `repeatInfo`).
  - `WaylandConnection` owns `Display`, `WaylandEventReader`, `FocusGroup`, seat-keyboard map.
  - `WaylandModule` exports addon APIs via `FCITX_ADDON_EXPORT_FUNCTION(...)`.
- **Dependencies**: Fcitx configuration/addon/event/log systems + Wayland protocol wrappers.
- **Integration role**: Defines module surface consumed by addon loader and peer modules (`wayland_public.h` linkage).
- **Risks**: Tight coupling among connection/event reader/focus group lifetimes; exported APIs expose internals that require careful caller behavior.
- **Study notes**: Use this header as the primary map of ownership/lifetime and public-vs-private boundaries before deeper code tracing.

