# Research: sources/input/fcitx5/src/lib/fcitx-wayland/wlr-foreign-toplevel-management-unstable-v1/wlr-foreign-toplevel-management-unstable-v1.xml

Source group: `group-022590-0d4f048fa764`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-foreign-toplevel-management-unstable-v1/CMakeLists.txt`
- **Purpose**: Builds a static Wayland client wrapper library for wlroots foreign toplevel management protocol.
- **Important symbols/config**:  
  - `ecm_add_wayland_client_protocol(...)` generates client protocol sources from `wlr-foreign-toplevel-management-unstable-v1.xml`.  
  - Target: `Fcitx5WaylandWLRForeignToplevelManagement` (STATIC, `POSITION_INDEPENDENT_CODE ON`).  
  - Alias export: `Fcitx5::Wayland::WLRForeignToplevelManagement`.
- **Dependencies**: `Wayland::Client`, `Fcitx5::Utils`, `Fcitx5::Wayland::Core`, generated protocol C/C++.
- **Integration role**: Packaging point that exposes wrapper classes and generated protocol headers/sources to the rest of fcitx5 Wayland stack.
- **Risks**: Protocol codegen and include paths are tightly coupled to XML + binary dir layout; protocol version drifts can break ABI/API expectations.
- **Study notes**: This directory is a thin binding layer; behavior is mostly in protocol XML + wrapper classes.

### `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-foreign-toplevel-management-unstable-v1/wlr-foreign-toplevel-management-unstable-v1.xml`
- **Purpose**: Protocol spec (`wlr_foreign_toplevel_management_unstable_v1`) describing how clients list/control toplevel windows.
- **Important symbols/config**:  
  - Interfaces: `zwlr_foreign_toplevel_manager_v1` and `zwlr_foreign_toplevel_handle_v1`, both version `3`.  
  - Manager events/requests: `toplevel`, `finished`, `stop`.  
  - Handle events/requests: title/app_id/output enter-leave/state/done/closed/parent; actions like maximize/minimize/activate/close/fullscreen/set_rectangle/destroy.  
  - Enums: `state` (`maximized`, `minimized`, `activated`, `fullscreen`), `error.invalid_rectangle`.
- **Dependencies**: Core Wayland objects (`wl_output`, `wl_seat`, `wl_surface`), compositor support for this unstable protocol.
- **Integration role**: Source-of-truth for generated client stubs used by fcitx wrapper classes.
- **Risks**: Marked unstable; compositor compatibility/version behavior may vary. Some actions are best-effort by compositor (no guarantee of activation/close/fullscreen).
- **Study notes**: `done` indicates atomic batch completion for property updates; clients should wait for it before treating state as coherent.

### `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-foreign-toplevel-management-unstable-v1/zwlr_foreign_toplevel_handle_v1.h`
- **Purpose**: C++ RAII wrapper around `zwlr_foreign_toplevel_handle_v1`.
- **Important symbols/config**:  
  - Class `ZwlrForeignToplevelHandleV1`, static `version = 3`, conversion operator to raw C handle.  
  - Action APIs: `set/unsetMaximized`, `set/unsetMinimized`, `activate`, `close`, `setRectangle`, `set/unsetFullscreen`.  
  - Signals: `title`, `appId`, `outputEnter`, `outputLeave`, `state`, `done`, `closed`, `parent`.  
  - Ownership via `UniqueCPtr<..., &destructor>`.
- **Dependencies**: Wayland C headers, generated protocol header, fcitx signal/misc utilities, forward declarations of `WlOutput/WlSeat/WlSurface`.
- **Integration role**: Typed event/action surface used by higher-level fcitx Wayland components.
- **Risks**: Move operations deleted; object lifetime must be explicitly managed. `userData_` is untyped and externally managed.
- **Study notes**: `rawPointer(...)` helpers are the bridge from fcitx wrapper objects to generated C API.

### `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-foreign-toplevel-management-unstable-v1/zwlr_foreign_toplevel_handle_v1.cpp`
- **Purpose**: Implements listener callbacks and request forwarding for handle wrapper.
- **Important symbols/config**:  
  - Static `listener` maps Wayland callbacks to fcitx signals.  
  - Constructor sets Wayland user data and registers listener.  
  - `destructor` calls `zwlr_foreign_toplevel_handle_v1_destroy` when version `>= 1`.
- **Dependencies**: Generated protocol C API, wrapper types `WlOutput/WlSeat/WlSurface`, `assert`.
- **Integration role**: Runtime adapter converting low-level Wayland events into fcitx signal emissions and exposing protocol requests as methods.
- **Risks**:  
  - `assert(*obj == wldata)` only protects debug builds.  
  - `wl_output_get_user_data` / `...handle_get_user_data` casts assume user data points to wrapper objects.  
  - `state` signal exposes raw `wl_array*`; parsing correctness is delegated to callers.
- **Study notes**: Parent relationships are resolved via user-data lookup on incoming parent handles; null parent is handled.

### `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-foreign-toplevel-management-unstable-v1/zwlr_foreign_toplevel_manager_v1.h`
- **Purpose**: C++ RAII wrapper for manager object that discovers toplevel handles.
- **Important symbols/config**:  
  - Class `ZwlrForeignToplevelManagerV1`, static `version = 3`.  
  - API: `stop()`.  
  - Signals: `toplevel` (new handle), `finished`.
- **Dependencies**: Wayland C headers, generated protocol header, fcitx signal/misc, forward declaration of handle wrapper.
- **Integration role**: Entry point to protocol stream; creates/announces per-window handle objects to consumers.
- **Risks**: Lifetime/ownership of handles emitted in `toplevel` signal is not encoded in type system.
- **Study notes**: Similar pattern to other fcitx Wayland wrappers: conversion operator + `UniqueCPtr` + signal fan-out.

### `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-foreign-toplevel-management-unstable-v1/zwlr_foreign_toplevel_manager_v1.cpp`
- **Purpose**: Implements manager listener wiring and stop/destroy behavior.
- **Important symbols/config**:  
  - Listener `toplevel` allocates `new ZwlrForeignToplevelHandleV1(toplevel)` and emits it.  
  - Listener `finished` emits completion signal.  
  - Destructor always calls `zwlr_foreign_toplevel_manager_v1_destroy`.
- **Dependencies**: Generated protocol API, handle wrapper, `assert`.
- **Integration role**: Bridges compositor toplevel discovery events into fcitx object model.
- **Risks**: Potential ownership leak if signal subscribers do not take/delete created handle objects; ownership contract is implicit.
- **Study notes**: `stop()` requests stream termination but compositor may still emit events until `finished`, matching XML semantics.

