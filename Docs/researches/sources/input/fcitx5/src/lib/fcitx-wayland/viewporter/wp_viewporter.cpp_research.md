# Research: sources/input/fcitx5/src/lib/fcitx-wayland/viewporter/wp_viewporter.cpp

Source group: `group-022588-1f4d32153975`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/lib/fcitx-wayland/viewporter/CMakeLists.txt`
- **Purpose**: Builds the Wayland viewporter client wrapper as a static library.
- **Important config/symbols**:
  - `ecm_add_wayland_client_protocol(...)` generates client protocol sources from `stable/viewporter/viewporter.xml` into `VIEWPORTER_PROTOCOL_SRCS`.
  - `Fcitx5WaylandViewporter` includes handwritten wrappers plus generated protocol code.
  - `POSITION_INDEPENDENT_CODE ON` makes static objects usable in shared-link contexts.
  - Alias target: `Fcitx5::Wayland::Viewporter`.
- **Dependencies**:
  - `Wayland::Client`
  - `Fcitx5::Utils`
  - `Fcitx5::Wayland::Core`
- **Integration role**: Packaging point that exposes the protocol wrapper as a reusable fcitx-wayland submodule.
- **Risks**:
  - Build relies on `WAYLAND_PROTOCOLS_PKGDATADIR` and ECM macro availability.
- **Study notes**:
  - Trace where `Fcitx5::Wayland::Viewporter` is linked to see real runtime usage.

### `sources/input/fcitx5/src/lib/fcitx-wayland/viewporter/wp_viewport.cpp`
- **Purpose**: Implements thin C++ wrapper methods for `wp_viewport`.
- **Important symbols**:
  - `WpViewport::WpViewport(...)`: caches protocol object version and sets Wayland user data to `this`.
  - `destructor(...)`: calls `wp_viewport_destroy` when version `>= 1`.
  - `setSource(...)` / `setDestination(...)`: direct protocol requests.
- **Dependencies**:
  - Generated protocol API (`wayland-viewporter-client-protocol.h`).
- **Integration role**: Converts raw protocol calls into a class-style API used by higher-level wayland wrappers.
- **Risks**:
  - No explicit null-check before use of incoming `wp_viewport*`.
  - Version `< 1` path does nothing (theoretical leak path, though interface version constant is 1).
- **Study notes**:
  - Verify caller-side lifetime and null-safety assumptions.

### `sources/input/fcitx5/src/lib/fcitx-wayland/viewporter/wp_viewport.h`
- **Purpose**: Declares RAII wrapper for `wp_viewport`.
- **Important symbols/config**:
  - Interface metadata: `interface`, `wlInterface`, `version=1`, `wlType`.
  - `UniqueCPtr<wp_viewport, &destructor> data_` owns native object.
  - Wrapper-local `userData_` plus Wayland-side user data support.
  - `rawPointer(WpViewport*)` helper for interop.
- **Dependencies**:
  - Wayland client/util headers.
  - `fcitx-utils/misc.h` for `UniqueCPtr`.
  - Generated protocol header (re-export intent via IWYU pragma).
- **Integration role**: Stable typed boundary between fcitx C++ code and C protocol object.
- **Risks**:
  - Move operations deleted; ownership transfer must be via pointers/references.
  - API exposes mutable raw pointer via conversion operator, so misuse is possible.
- **Study notes**:
  - Check conventions in sibling wrappers for ownership/user-data patterns consistency.

### `sources/input/fcitx5/src/lib/fcitx-wayland/viewporter/wp_viewporter.cpp`
- **Purpose**: Implements wrapper for `wp_viewporter` global object.
- **Important symbols**:
  - Constructor: captures actual bound version and sets Wayland user data.
  - `destructor(...)`: destroys object for version `>= 1`.
  - `getViewport(WlSurface*)`: issues `wp_viewporter_get_viewport` and wraps result in `new WpViewport(...)`.
- **Dependencies**:
  - Generated viewporter protocol API.
  - `WlSurface` wrapper (`wl_surface.h`).
  - `WpViewport` wrapper.
- **Integration role**: Factory entrypoint for obtaining per-surface `WpViewport` objects.
- **Risks**:
  - `new WpViewport(...)` returns raw pointer; ownership discipline is required to avoid leaks.
  - Potential protocol misuse if `surface` is invalid/null (depends on caller guarantees).
- **Study notes**:
  - Follow callsites of `getViewport` to confirm delete/ownership model.

### `sources/input/fcitx5/src/lib/fcitx-wayland/viewporter/wp_viewporter.h`
- **Purpose**: Declares RAII wrapper for `wp_viewporter`.
- **Important symbols/config**:
  - Interface metadata mirrors protocol identity/version.
  - `UniqueCPtr<wp_viewporter, &destructor> data_` for ownership.
  - `getViewport(WlSurface*)` exposes protocol factory behavior.
  - `rawPointer(WpViewporter*)` interop helper.
- **Dependencies**:
  - Wayland headers, fcitx utils smart-pointer helper, generated protocol header.
  - Forward declarations for `WlSurface`, `WpViewport`.
- **Integration role**: Represents bound compositor `wp_viewporter` global inside fcitx wayland abstraction layer.
- **Risks**:
  - Raw-pointer-returning API can propagate manual memory-management bugs.
  - Wrapper has two user-data channels (Wayland object vs `userData_` field), which may confuse usage conventions.
- **Study notes**:
  - Inspect registry binding code to confirm version negotiation and object lifetime orchestration.

