# Research: sources/input/fcitx5/src/lib/fcitx-wayland/cursor-shape/wp_cursor_shape_manager_v1.cpp

Source group: `group-022581-7ff8af1f4163`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/lib/fcitx-wayland/cursor-shape/CMakeLists.txt`
- **Purpose:** Builds the Wayland cursor-shape client wrapper as a static library.
- **Important symbols/configuration:** `ecm_add_wayland_client_protocol(...)` generates client protocol code from `cursor-shape-v1.xml` (`BASENAME cursor-shape-v1`); library target `Fcitx5WaylandCursorShape`; alias `Fcitx5::Wayland::CursorShape`; `POSITION_INDEPENDENT_CODE ON`.
- **Dependencies:** `Wayland::Client`, `Fcitx5::Utils`, `Fcitx5::Wayland::Core`, `Fcitx5::Wayland::Tablet`.
- **Integration role:** Produces reusable protocol bindings + C++ wrappers (`wp_cursor_shape_manager_v1.*`, `wp_cursor_shape_device_v1.*`) for other fcitx Wayland modules.
- **Risks:** Generated headers/sources are build-dir artifacts; include paths must remain aligned with generator output. Static lib + manual ownership in wrappers can hide lifetime issues until link/runtime use.
- **Study notes:** Verify generated files (`wayland-cursor-shape-v1-client-protocol.*`) and where this alias target is linked upstream.

### `sources/input/fcitx5/src/lib/fcitx-wayland/cursor-shape/cursor-shape-v1.xml`
- **Purpose:** Protocol spec for `cursor_shape_v1`, providing enum-based cursor setting as an alternative to surface-based `set_cursor`.
- **Important symbols/configuration:** Interfaces `wp_cursor_shape_manager_v1` and `wp_cursor_shape_device_v1`; manager requests `get_pointer` / `get_tablet_tool_v2`; device request `set_shape(serial, shape)`; `shape` enum values `1..34`; error enum `invalid_shape`.
- **Dependencies:** Core Wayland objects (`wl_pointer`) and tablet protocol object (`zwp_tablet_tool_v2`).
- **Integration role:** Source of truth for generated C client API used by fcitx wrapper classes.
- **Risks:** Protocol is explicitly marked “testing phase”; compatibility behavior can evolve via versioning. `set_shape` is ignored on serial mismatch/focus mismatch, so failures may look silent.
- **Study notes:** Compare how callers track and pass latest `enter/proximity_in` serials; check compositor support matrix for this unstable extension.

### `sources/input/fcitx5/src/lib/fcitx-wayland/cursor-shape/wp_cursor_shape_device_v1.cpp`
- **Purpose:** Implements thin C++ wrapper behavior for `wp_cursor_shape_device_v1`.
- **Important symbols/configuration:** Constructor caches `version_`, stores handle in `UniqueCPtr`, sets Wayland user data to `this`; `setShape()` forwards to `wp_cursor_shape_device_v1_set_shape`; static `destructor()` calls protocol destroy for version `>=1`.
- **Dependencies:** Generated client protocol API (`wayland-cursor-shape-v1-client-protocol.h`).
- **Integration role:** Runtime call surface for setting cursor shape from fcitx code using RAII handle cleanup.
- **Risks:** No null-handle guard in constructor/forwarder paths; assumes valid protocol object. Behavior on ignored serials is not surfaced.
- **Study notes:** Trace where serial and shape values are produced/validated before calling `setShape`.

### `sources/input/fcitx5/src/lib/fcitx-wayland/cursor-shape/wp_cursor_shape_device_v1.h`
- **Purpose:** Declares RAII wrapper class for cursor-shape device objects.
- **Important symbols/configuration:** `interface`, `wlInterface`, `version=1`; conversion operator to raw C handle; non-movable type; local `userData_` accessors; `UniqueCPtr<..., &destructor>` ownership; `rawPointer(...)` helper.
- **Dependencies:** Wayland C headers, generated protocol header, `fcitx-utils/misc.h` (`UniqueCPtr`).
- **Integration role:** Type-safe wrapper used by manager and higher-level modules instead of direct C API usage.
- **Risks:** `userData_` is separate from Wayland’s internal user data pointer (set to `this` in ctor), which can confuse ownership/metadata expectations.
- **Study notes:** Confirm lifecycle contract: who deletes wrapper instances returned from manager methods.

### `sources/input/fcitx5/src/lib/fcitx-wayland/cursor-shape/wp_cursor_shape_manager_v1.cpp`
- **Purpose:** Implements wrapper for manager global that creates per-device cursor-shape objects.
- **Important symbols/configuration:** Constructor caches protocol version and sets Wayland user data; `getPointer(...)` and `getTabletToolV2(...)` allocate `WpCursorShapeDeviceV1` via `new`; static `destructor()` destroys manager handle for version `>=1`.
- **Dependencies:** Generated protocol header plus wrapper types `WlPointer`, `ZwpTabletToolV2`, `WpCursorShapeDeviceV1`.
- **Integration role:** Bridge from input-device objects to cursor-shape device controllers.
- **Risks:** Returns owning raw pointers, so memory management is caller-dependent; no explicit failure/null handling in factory methods.
- **Study notes:** Inspect call sites for ownership discipline and cleanup patterns to avoid leaks.

### `sources/input/fcitx5/src/lib/fcitx-wayland/cursor-shape/wp_cursor_shape_manager_v1.h`
- **Purpose:** Declares manager wrapper around `wp_cursor_shape_manager_v1`.
- **Important symbols/configuration:** Protocol identity constants (`interface`, `wlInterface`, `version=1`); non-movable; `getPointer`/`getTabletToolV2` factory methods; `UniqueCPtr` for manager lifetime; `rawPointer(...)` helper.
- **Dependencies:** Wayland headers, generated protocol header, forward declarations for pointer/tablet/device wrappers, `fcitx-utils/misc.h`.
- **Integration role:** Public C++ API entry for cursor-shape protocol in fcitx Wayland layer.
- **Risks:** Raw-pointer factory API increases leak/dangling risk versus smart-pointer returns.
- **Study notes:** If refactoring, smart-pointer return types would clarify ownership without changing wire protocol behavior.

