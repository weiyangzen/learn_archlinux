# Research: sources/desktop/gtk/gdk/wayland/gdkwaylandpresentationtime.c

Source group: `group-010478-a22950d86c17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gdk/wayland/gdkwaylandpresentationtime.c`
- **Purpose**: Tracks Wayland `presentation-time` feedback per submitted frame and writes presentation completion data into GDK frame timings.
- **Important symbols/config**:
  - `GdkWaylandPresentationTime`: holds `display` and active `frames` (`GPtrArray`).
  - `GdkWaylandPresentationFrame`: per-frame state (`wp_presentation_feedback*`, `GdkFrameClock*`, `frame_number`).
  - `gdk_wayland_presentation_time_track(...)`: creates feedback object for a `wl_surface`, stores frame record, attaches listener.
  - Listener callbacks:
    - `..._presented`: converts Wayland timestamp via `time_from_wayland`, sets `timings->presentation_time`, marks `timings->complete = TRUE`, removes frame from tracking.
    - `..._discarded`: removes frame without timing update.
    - `..._sync_output`: intentionally empty.
- **Dependencies**:
  - GLib/GObject (`g_ptr_array_*`, `g_object_ref/unref`, `g_return_if_fail`, `g_assert`).
  - GDK internals (`GdkFrameClock`, `GdkFrameTimings`, private frame clock API).
  - Wayland presentation protocol (`wp_presentation_feedback`, listener API).
- **Integration role**: Backend bridge from compositor-presented-frame events to GDK’s frame timing pipeline, enabling accurate presentation timing in Wayland sessions.
- **Risks**:
  - If compositor never sends callback, entries remain until object teardown (bounded by lifecycle but can accumulate transiently).
  - `sync_output` is ignored, so output-specific timing metadata is not consumed.
  - Relies on private `GdkFrameTimings` field mutation (`presentation_time`, `complete`) and assumes timing object still exists for `frame_number`.
- **Study notes**:
  - Check where `gdk_wayland_presentation_time_track()` is called relative to commits/swaps.
  - Confirm cleanup semantics on display/surface destruction to ensure stale feedbacks are destroyed.
  - Compare with non-Wayland backend timing path for behavioral parity.

### `sources/desktop/gtk/gdk/wayland/gdkwaylandprivate.h`
- **Purpose**: Declares an internal Wayland-specific helper API.
- **Important symbols/config**:
  - `void gdk_wayland_set_wayland_socket (int fd);`
- **Dependencies**: No includes here; expects consumer-side context.
- **Integration role**: Internal hook to inject/select a Wayland socket FD (likely during display connection setup).
- **Risks**:
  - Minimal contract in header; ownership/lifetime/error semantics for `fd` are not visible here.
- **Study notes**:
  - Locate implementation/callers to confirm whether FD is consumed, duplicated, or must remain open.

### `sources/desktop/gtk/gdk/wayland/gdkwaylandseat.h`
- **Purpose**: Public Wayland seat API surface for GDK users.
- **Important symbols/config**:
  - Include guard policy enforces inclusion via `<gdk/wayland/gdkwayland.h>`.
  - Type exposure pattern:
    - `GTK_COMPILATION`: real struct `GdkWaylandSeat`.
    - External: alias `typedef GdkSeat GdkWaylandSeat`.
  - Type/introspection macros: `GDK_TYPE_WAYLAND_SEAT`, casts/checks.
  - API: `gdk_wayland_seat_get_type()`, `gdk_wayland_seat_get_wl_seat(GdkSeat*)`.
  - Autoptr cleanup: `G_DEFINE_AUTOPTR_CLEANUP_FUNC`.
- **Dependencies**:
  - `gdk/gdk.h`, `wayland-client.h`, GObject type system.
- **Integration role**: Safe public bridge from generic `GdkSeat` to native `wl_seat*` when backend is Wayland.
- **Risks**:
  - Backend assumption: callers must ensure passed seat is Wayland-backed before native access.
- **Study notes**:
  - Review implementation for null/invalid handling and backend checks around `get_wl_seat`.

### `sources/desktop/gtk/gdk/wayland/gdkwaylandsurface.h`
- **Purpose**: Public API for Wayland-specific surface interop.
- **Important symbols/config**:
  - Inclusion restriction via umbrella header.
  - Wayland type exposure mirrors seat pattern (`GdkWaylandSurface` vs `GdkSurface` alias).
  - APIs:
    - `gdk_wayland_surface_get_type()`
    - `gdk_wayland_surface_get_wl_surface(GdkSurface*)`
    - `gdk_wayland_surface_force_next_commit(GdkSurface*)` (`GDK_AVAILABLE_IN_4_18`)
- **Dependencies**:
  - `gdk/gdk.h`, `wayland-client.h`.
- **Integration role**: Gives applications/tooling controlled access to underlying `wl_surface` and a commit-control hook.
- **Risks**:
  - `force_next_commit` can affect frame/commit behavior; misuse may create unexpected protocol traffic or timing changes.
- **Study notes**:
  - Inspect implementation to understand exact semantics of “force next commit” and interaction with frame clock/presentation tracking.

### `sources/desktop/gtk/gdk/wayland/gdkwaylandtoplevel.h`
- **Purpose**: Public Wayland toplevel interop APIs, including exported-handle workflow.
- **Important symbols/config**:
  - Inclusion restriction via umbrella header.
  - Type system macros for `GdkWaylandToplevel`.
  - Export handle callback type: `GdkWaylandToplevelExported`.
  - APIs:
    - `gdk_wayland_toplevel_export_handle(...)`
    - Deprecated `..._unexport_handle(...)` (replaced in 4.12)
    - `..._drop_exported_handle(GdkToplevel*, const char *handle)`
    - `..._set_transient_for_exported(...)`
    - `..._set_application_id(...)`
- **Dependencies**:
  - `gdk/gdk.h`, `gdkwaylandsurface.h`, `wayland-client.h`.
- **Integration role**: Enables cross-process/window-manager integration scenarios via exported handles (foreign toplevel relationships, transiency, app-id propagation).
- **Risks**:
  - Handle lifecycle correctness is critical; stale/dropped handles can break transient parenting.
  - API transition risk due to deprecated unexport function.
- **Study notes**:
  - Trace to `xdg-foreign` protocol usage in implementation; verify async callback/destroy_func lifecycle guarantees.

### `sources/desktop/gtk/gdk/wayland/meson.build`
- **Purpose**: Defines Wayland backend build graph: sources, public headers, generated protocol code, and static library target.
- **Important symbols/config**:
  - `gdk_wayland_sources`: core Wayland backend C files (includes `gdkwaylandpresentationtime.c`).
  - `gdk_wayland_public_headers`: installed API headers.
  - `gdk_wayland_deps`: `shm`, `xkb`, Wayland client/protocol/EGL deps.
  - `proto_sources`: protocol matrix with `name`, `stability`, optional `version`, optional `required` constraint.
  - Protocol generation loop using `unstable-wayland` module:
    - private protocols from local `protocol/*.xml`
    - stable/unstable/staging via `find_protocol`
    - `scan_xml` adds generated `.c` and `.h`.
  - `libgdk_wayland = static_library('gdk-wayland', ...)`
  - `wayland_public_deps` populated conditionally by dependency type.
- **Dependencies**:
  - Meson modules and Wayland protocol scanner tooling.
  - System/internal protocol XML availability by protocol state/version.
- **Integration role**: Central assembly point for all Wayland backend compilation and protocol binding generation.
- **Risks**:
  - Protocol availability/version drift can silently skip features (`required` checks gate inclusion).
  - Mixed protocol stabilities (private/unstable/staging/stable) increase compatibility surface across compositor ecosystems.
  - Generated source ordering/content changes may affect ABI/API behavior indirectly.
- **Study notes**:
  - Map each protocol entry to runtime feature usage in `gdk/wayland/*.c`.
  - Verify which generated headers are part of installed/public vs internal interface boundaries.

