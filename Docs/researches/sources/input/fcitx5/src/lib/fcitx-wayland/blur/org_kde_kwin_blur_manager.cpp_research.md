# Research: sources/input/fcitx5/src/lib/fcitx-wayland/blur/org_kde_kwin_blur_manager.cpp

Source group: `group-022579-492af76ec577`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/lib/fcitx-wayland/blur/CMakeLists.txt`
- **Purpose:** Builds a static Wayland blur-protocol wrapper library for Fcitx5 (`Fcitx5WaylandBlur`) and exports alias target `Fcitx5::Wayland::Blur`.
- **Important config/symbols:**  
  - `ecm_add_wayland_client_protocol(... PROTOCOL blur.xml BASENAME blur)` generates client protocol sources (`BLUR_PROTOCOL_SRCS`).
  - Manual wrapper sources: `org_kde_kwin_blur.cpp`, `org_kde_kwin_blur_manager.cpp`.
  - `POSITION_INDEPENDENT_CODE ON` allows reuse in shared-link contexts.
  - Public includes expose source dir, parent dir, and generated binary dir.
- **Dependencies:** `Wayland::Client`, `Fcitx5::Utils`, `Fcitx5::Wayland::Core`, plus KDE ECM macro support.
- **Integration role:** Connects protocol XML + hand-written RAII wrappers into a consumable internal target used by higher Wayland UI components.
- **Risks:** Build depends on generated headers being in include path and ECM macro availability; API breakage if `blur.xml` changes but wrappers are not updated.
- **Study notes:** Check where `Fcitx5::Wayland::Blur` is linked to see runtime feature usage/fallback behavior.

## `sources/input/fcitx5/src/lib/fcitx-wayland/blur/blur.xml`
- **Purpose:** Defines KDE KWin-specific Wayland blur protocol (`org_kde_kwin_blur_manager`, `org_kde_kwin_blur`) version 1.
- **Important symbols/configuration:**  
  - Manager requests: `create(new_id, wl_surface)`, `unset(wl_surface)`.
  - Blur object requests: `commit()`, `set_region(wl_region, allow-null=true)`, `release` destructor.
- **Dependencies:** Requires core Wayland objects `wl_surface` and `wl_region`.
- **Integration role:** Source of truth for generated client stubs used by C++ wrappers.
- **Risks:** Non-standard compositor extension (KWin-specific); portability limits on non-supporting compositors.
- **Study notes:** `allow-null` on region implies “clear/reset region” semantics should be confirmed in callers.

## `sources/input/fcitx5/src/lib/fcitx-wayland/blur/org_kde_kwin_blur.cpp`
- **Purpose:** Implements thin C++ wrapper behavior for `org_kde_kwin_blur`.
- **Important symbols/configuration:**  
  - Constructor stores protocol version and sets Wayland user data to `this`.
  - `destructor(...)` uses `release` for v1+, fallback `destroy` for older behavior.
  - `commit()` and `setRegion(WlRegion*)` forward directly to protocol C API.
- **Dependencies:** Generated `wayland-blur-client-protocol.h`; `WlRegion` wrapper; Wayland client API.
- **Integration role:** RAII boundary between Fcitx C++ code and raw protocol object lifecycle.
- **Risks:** No null checks before protocol calls; assumes valid object lifetime and correct thread/event-loop usage.
- **Study notes:** Version branch in destructor is conservative; protocol constant is v1, but code preserves compatibility pattern used across wrappers.

## `sources/input/fcitx5/src/lib/fcitx-wayland/blur/org_kde_kwin_blur.h`
- **Purpose:** Declares final RAII wrapper class for `org_kde_kwin_blur`.
- **Important symbols/configuration:**  
  - Static metadata: `interface`, `wlInterface`, `version = 1`, `wlType`.
  - `UniqueCPtr<org_kde_kwin_blur, &destructor>` owns native handle.
  - Move operations deleted; wrapper is non-movable.
  - `userData_` field is separate from Wayland’s per-object user data pointer.
- **Dependencies:** `fcitx-utils/misc.h` (`UniqueCPtr`), generated protocol header, Wayland headers.
- **Integration role:** Type-safe protocol handle passed around higher-level Fcitx Wayland code.
- **Risks:** `create()` side returns raw pointer ownership patterns elsewhere; caller discipline is required to avoid leaks.
- **Study notes:** `rawPointer(OrgKdeKwinBlur*)` helper normalizes nullable conversion for C API calls.

## `sources/input/fcitx5/src/lib/fcitx-wayland/blur/org_kde_kwin_blur_manager.cpp`
- **Purpose:** Implements manager wrapper for creating/unsetting blur objects per surface.
- **Important symbols/configuration:**  
  - Constructor captures runtime version and sets Wayland user data.
  - Destructor always calls `org_kde_kwin_blur_manager_destroy`.
  - `create(WlSurface*)` allocates `OrgKdeKwinBlur` via `new` around protocol `create`.
  - `unset(WlSurface*)` forwards unset request.
- **Dependencies:** `OrgKdeKwinBlur`, `WlSurface`, generated protocol C API.
- **Integration role:** Entry point from compositor global binding to per-surface blur object management.
- **Risks:** `create()` returns owning raw pointer, so ownership/lifetime must be handled externally; potential leak if caller drops it.
- **Study notes:** No guard for unsupported/null surface here; expected to be validated by caller or protocol error path.

## `sources/input/fcitx5/src/lib/fcitx-wayland/blur/org_kde_kwin_blur_manager.h`
- **Purpose:** Declares RAII wrapper for `org_kde_kwin_blur_manager`.
- **Important symbols/configuration:**  
  - Static protocol identity (`interface`, `wlInterface`, `version = 1`).
  - Owned native handle via `UniqueCPtr<..., &destructor>`.
  - Public API: `create(WlSurface*)`, `unset(WlSurface*)`, user-data accessors.
- **Dependencies:** Wayland headers, generated protocol header, Fcitx utils smart-pointer utility.
- **Integration role:** Bound from registry/global discovery layer, then used to control blur attachment lifecycle for UI surfaces.
- **Risks:** Mixed ownership model (RAII for manager, raw owning pointer return for blur object) increases misuse risk.
- **Study notes:** Mirror pattern likely shared across other `fcitx-wayland` protocol wrappers; compare for consistent ownership conventions.

