# Research: sources/input/fcitx5/src/lib/fcitx-wayland/plasma-window-management/org_kde_plasma_window_management.cpp

Source group: `group-022586-df3509ef53a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `CMakeLists.txt` (plasma-window-management)
- **Purpose:** Builds the Wayland Plasma Window Management client wrapper as a static library and exposes it as `Fcitx5::Wayland::PlasmaWindowManagement`.
- **Important symbols/config:**
  - `ecm_add_wayland_client_protocol(...)` generates client protocol sources from `plasma-window-management.xml`.
  - `Fcitx5WaylandPlasmaWindowManagement` static target from wrapper sources + generated protocol code.
  - `POSITION_INDEPENDENT_CODE ON` allows safe linkage into shared objects.
  - Public include dirs include source, parent, and binary dir (needed for generated headers).
- **Dependencies:** `Wayland::Client`, `Fcitx5::Utils`, `Fcitx5::Wayland::Core`, KDE ECM Wayland codegen macro.
- **Integration role:** Packaging point that turns protocol XML + C++ wrappers into a reusable internal Fcitx Wayland component.
- **Risks:** Public include path breadth can increase header coupling; static lib means ABI concerns are mostly internal but link-order issues can still surface.
- **Study notes:** Verify where alias target is consumed to map downstream usage and runtime feature gating.

## `org_kde_plasma_window.cpp`
- **Purpose:** Implements C++ wrapper for `org_kde_plasma_window`, translating Wayland C callbacks into `fcitx::Signal` events and exposing request methods.
- **Important symbols/config:**
  - Static `listener` maps protocol events (`title_changed`, `state_changed`, `geometry`, etc.) to signal emitters.
  - Constructor stores protocol version and installs user data + listener.
  - `destructor(...)` conditionally calls protocol `destroy` only for version `>= 4`.
  - Request wrappers: state/desktop changes, move/resize, icon retrieval, activity/desktop operations, `sendToOutput`.
- **Dependencies:** Generated protocol header, `wl_output.h`, `wl_surface.h`, `fcitx::Signal`, `UniqueCPtr`.
- **Integration role:** Event bridge between compositor window state and higher-level Fcitx logic.
- **Risks:**
  - `assert(*obj == wldata)` is debug-only; release builds lose this guard.
  - Version-conditional destructor behavior is subtle and easy to regress.
  - Raw pointer forwarding (`rawPointer(panel/output)`) relies on caller validity.
- **Study notes:** Trace subscribers of each signal to understand which window metadata Fcitx actually consumes.

## `org_kde_plasma_window.h`
- **Purpose:** Declares the RAII-style wrapper API for a Plasma window object.
- **Important symbols/config:**
  - Protocol identity constants: `interface`, `wlInterface`, `version = 16`.
  - `UniqueCPtr<org_kde_plasma_window, &destructor>` owns Wayland object.
  - Rich signal surface for all protocol events.
  - `rawPointer(OrgKdePlasmaWindow*)` helper for nullable interop.
- **Dependencies:** Wayland client/util headers, generated protocol header, Fcitx utils/signals.
- **Integration role:** Type-safe boundary used by other Fcitx Wayland modules instead of raw C API calls.
- **Risks:** API returns mutable signal references broadly; external code can couple tightly to event ordering/lifetime semantics.
- **Study notes:** Compare declared methods/events against XML `since` versions to find potential missing runtime version guards.

## `org_kde_plasma_window_management.cpp`
- **Purpose:** Implements wrapper for global window-management interface and event dispatch.
- **Important symbols/config:**
  - Static listener maps management events (`show_desktop_changed`, `window`, stacking-order events, `window_with_uuid`) to signals.
  - `showDesktop(...)` request wrapper.
  - `getWindow(...)` / `getWindowByUuid(...)` create `OrgKdePlasmaWindow` wrappers from compositor objects.
- **Dependencies:** Generated protocol header, `OrgKdePlasmaWindow`.
- **Integration role:** Entry point to discover windows and global desktop/window ordering state.
- **Risks:**
  - `getWindow*` returns owning raw pointers (`new`), so ownership discipline is required by callers.
  - Deprecated ID-based path still present; mixed ID/UUID handling can create migration complexity.
- **Study notes:** Locate callers to confirm deletion strategy for returned window objects.

## `org_kde_plasma_window_management.h`
- **Purpose:** Declares C++ API for `org_kde_plasma_window_management`.
- **Important symbols/config:**
  - Protocol constants (`interface`, `wlInterface`, `version = 16`).
  - Signals for desktop mode, window creation, and stacking order (ID and UUID forms).
  - `UniqueCPtr` ownership and `rawPointer(...)` helper.
- **Dependencies:** Wayland headers, generated protocol header, Fcitx signal/utils, forward-declared `OrgKdePlasmaWindow`.
- **Integration role:** Global controller/discovery wrapper from which per-window wrappers are obtained.
- **Risks:** Exposes both legacy and newer signal shapes; consumers may accidentally depend on deprecated paths.
- **Study notes:** Check whether runtime uses `window_with_uuid` preferentially when compositor supports `since >= 13`.

## `plasma-window-management.xml`
- **Purpose:** Canonical Wayland protocol spec for Plasma window management (and activation feedback), used for generated client bindings.
- **Important symbols/config:**
  - `org_kde_plasma_window_management` and `org_kde_plasma_window` at version `16`.
  - State bitfield enum (`active`, `minimized`, `fullscreen`, etc.) with versioned additions.
  - Progressive API evolution via `since` markers (`request_move` v3, `destroy` v4, virtual desktop APIs v8, activities v14, `send_to_output` v15, `resource_name_changed` v16).
  - Includes `org_kde_plasma_activation_feedback` / `org_kde_plasma_activation` interfaces too.
- **Dependencies:** Wayland protocol toolchain/codegen; compositor support for this KDE-specific protocol.
- **Integration role:** Single source of truth driving generated C protocol stubs and wrapper expectations.
- **Risks:**
  - Version-gated requests/events require careful runtime compatibility handling.
  - Deprecated and replacement paths coexist (`get_window` vs `get_window_by_uuid`, desktop-number API vs ID-based API).
  - Protocol note says only one client may bind these interfaces, impacting multi-client scenarios.
- **Study notes:** Cross-check wrapper methods against all `since` constraints; verify no wrapper sends requests unsupported by negotiated object version.

