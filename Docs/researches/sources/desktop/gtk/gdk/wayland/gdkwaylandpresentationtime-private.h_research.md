# Research: sources/desktop/gtk/gdk/wayland/gdkwaylandpresentationtime-private.h

Source group: `group-010477-dcf90e3cb98e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gdk/wayland/gdksubsurface-wayland.c`
- **Purpose:** Implements Wayland `GdkSubsurface` behavior for texture offload, including buffer creation (dmabuf/GL/shm fallback), positioning, transforms, background fill subsurface, stacking, and frame callbacks.
- **Important symbols/config:** `gdk_wayland_subsurface_attach()` (core state machine), `get_dmabuf_wl_buffer()`, `export_gl_texture_as_dmabuf()`, transform converters (`gdk_texture_transform_to_wl` inverse logic), `gdk_wayland_subsurface_request_frame()`, idle inhibition helpers.
- **Dependencies:** Wayland protocols (`wl_surface`, `wl_subsurface`, `wp_viewporter`, `linux-dmabuf`, `single-pixel-buffer`, idle-inhibit), GDK texture types (`GdkDmabufTexture`, `GdkGLTexture`), color pipeline (`GdkWaylandColorSurface`), shm helper.
- **Integration role:** Drives subsurface commits and marks parent `GdkWaylandSurface` flags (`has_pending_subsurface_commits`, `opaque_region_dirty`) so parent commit/sync paths include subsurface changes.
- **Risks:** Complex attach decision chain can silently reject paths (non-integral coords, unsupported color state, protocol absence); mixed buffer ownership/listener release paths are subtle; background subsurface correctness depends on protocol availability and consistent commit ordering.
- **Study notes:** Trace `attach()` branches with protocol capability matrix; verify transform inversion rationale against Wayland `set_buffer_transform`; follow how `color_changed` gates `gdk_wayland_color_surface_set_color_state()`.

## FILE: `sources/desktop/gtk/gdk/wayland/gdksurface-wayland-private.h`
- **Purpose:** Internal structure/API contract for Wayland `GdkSurface`.
- **Important symbols/config:** `_GdkWaylandSurface` fields for protocol objects, dirty flags, configure/pending state, fractional scale, regions, shadow extents; `PopupState`; `XDG_SHELL_CALL` compatibility macro.
- **Dependencies:** xdg-shell + zxdg-v6 dual support, `wp_fractional_scale`, `wp_viewport`, color-surface abstraction, presentation-time helper.
- **Integration role:** Shared state used by base surface, toplevel, popup, subsurface, and rendering contexts for commit/sync lifecycle.
- **Risks:** Many bitfields/dirty flags increase ordering sensitivity; macro-based shell dispatch can hide variant-specific assumptions.
- **Study notes:** Map each dirty flag to its sync function and reset point; track `pending`/`next_layout` state transitions during configure/commit.

## FILE: `sources/desktop/gtk/gdk/wayland/gdksurface-wayland.c`
- **Purpose:** Core Wayland `GdkSurface` implementation: wl_surface lifecycle, configure/frame handling, scaling, regions, sync+commit orchestration, and shell resource setup.
- **Important symbols/config:** `gdk_wayland_surface_sync()` pipeline; `gdk_wayland_surface_request_frame()` and frame callback handling; `gdk_wayland_surface_handle_empty_frame()`; configure flow (`gdk_wayland_surface_handle_configure()`).
- **Dependencies:** frame clock/timings, Wayland listeners (`wl_surface`, xdg/zxdg configure), fractional-scale/viewporter, color-surface support, subsurface helpers.
- **Integration role:** Central coordinator between rendering backends and shell/toplevel logic; ensures protocol state changes are committed at correct frame lifecycle points.
- **Risks:** Frame-freeze/thaw and pending commit interactions are timing-sensitive; fallback timing heuristics for presentation time are approximate; incorrect dirty-flag handling can cause stale geometry/regions.
- **Study notes:** Follow `before-paint`/`after-paint` hooks with `has_uncommitted_ack_configure` and `has_pending_subsurface_commits`; inspect how opaque region excludes below-parent subsurfaces.

## FILE: `sources/desktop/gtk/gdk/wayland/gdktoplevel-wayland-private.h`
- **Purpose:** Private toplevel API declarations for Wayland-specific operations.
- **Important symbols/config:** Geometry hints setter, DBus/a11y property setters, idle inhibition, session ID/session restore helpers, destroy function.
- **Dependencies:** `GdkWaylandToplevel` internals and Wayland protocol-specific extensions (gtk_surface/session/a11y paths).
- **Integration role:** Bridge used by surface/toplevel implementation and possibly other Wayland modules.
- **Risks:** API surface spans multiple optional protocol features; callers must handle no-op/unsupported cases.
- **Study notes:** Cross-reference each declaration with implementation guards for protocol presence/version.

## FILE: `sources/desktop/gtk/gdk/wayland/gdktoplevel-wayland.c`
- **Purpose:** Wayland `GdkToplevel` backend: xdg/zxdg toplevel lifecycle, configure/state translation, layout/geometry constraints, modality, startup activation, shortcuts inhibition, exported handles, session integration.
- **Important symbols/config:** `gdk_wayland_toplevel_handle_configure()`, `gdk_wayland_surface_create_xdg_toplevel()`, `gdk_wayland_toplevel_present()`, export/unexport/drop-handle flow, transient-for (local and exported), capabilities initialization.
- **Dependencies:** xdg-shell(+v6), xdg-foreign v1/v2, xdg-dialog, xdg-session-management, xdg-activation, gtk_shell protocol, server-decoration protocol, seat/input serial helpers.
- **Integration role:** Consumes base `GdkWaylandSurface` configure/commit flow and exposes full `GdkToplevelInterface` behavior.
- **Risks:** High protocol/version branching complexity; async exported-handle lifecycle can leak/strandle callbacks if mishandled; state inference fallback for missing native edge-constraints may diverge from compositor behavior.
- **Study notes:** Build a state diagram for `pending` -> `next_layout` -> `compute_size`; audit all protocol-optional paths (`gtk_surface`, `xdg_dialog`, `session`, `foreign`).

## FILE: `sources/desktop/gtk/gdk/wayland/gdkvulkancontext-wayland.c`
- **Purpose:** Wayland-specific Vulkan context glue.
- **Important symbols/config:** `gdk_wayland_vulkan_context_create_surface()` (`vkCreateWaylandSurfaceKHR` wrapper), Wayland-specific `end_frame` and `empty_frame` hooks.
- **Dependencies:** Vulkan KHR Wayland surface extension, `GdkWaylandSurface` sync/frame APIs.
- **Integration role:** Ensures Vulkan frame submission is synchronized with Wayland commit/frame-request lifecycle and buffer offset handling.
- **Risks:** Relies on correct ordering of `sync -> request_frame -> optional offset -> parent end_frame`; wrong order can desync damage/commit semantics.
- **Study notes:** Compare with GL path for parity in commit notifications and buffer offset behavior.

## FILE: `sources/desktop/gtk/gdk/wayland/gdkvulkancontext-wayland.h`
- **Purpose:** Type declaration for Wayland Vulkan context subclass.
- **Important symbols/config:** `VK_USE_PLATFORM_WAYLAND_KHR`, `GdkWaylandVulkanContext` type macros, `get_type`.
- **Dependencies:** Vulkan-enabled build (`GDK_RENDERING_VULKAN`), private Vulkan context base class.
- **Integration role:** Public/internal type boundary enabling backend-specific instantiation.
- **Risks:** Build-flag gated; missing Vulkan path must be handled elsewhere.
- **Study notes:** Verify where this type is constructed and selected in renderer selection code.

## FILE: `sources/desktop/gtk/gdk/wayland/gdkwayland.h`
- **Purpose:** Aggregate public Wayland GDK header.
- **Important symbols/config:** `__GDKWAYLAND_H_INSIDE__` guard pattern and inclusion of all Wayland public component headers.
- **Dependencies:** Public Wayland-facing headers for device/display/glcontext/monitor/popup/seat/surface/toplevel.
- **Integration role:** Canonical include entry-point for Wayland API consumers.
- **Risks:** Minimal; chiefly include ordering/ABI exposure concerns.
- **Study notes:** Use as index of stable public Wayland API surface.

## FILE: `sources/desktop/gtk/gdk/wayland/gdkwaylandcolor-private.h`
- **Purpose:** Private API for Wayland color management/representation and per-surface color-state application.
- **Important symbols/config:** `GdkWaylandColor`, `GdkWaylandColorSurface`, prepare/setup/get-manager calls, `can_set/set/unset_color_state`.
- **Dependencies:** `GdkColorState`, Wayland color-management and color-representation protocol objects.
- **Integration role:** Shared utility used by surface/subsurface code to validate and apply compositor color metadata.
- **Risks:** Private API correctness critical for HDR/wide-gamut/alpha interoperability.
- **Study notes:** Pair with `.c` to understand validation guarantees expected by callers.

## FILE: `sources/desktop/gtk/gdk/wayland/gdkwaylandcolor.c`
- **Purpose:** Implements Wayland color-management and color-representation protocol negotiation, capability tracking, image-description caching, preferred-color-state feedback handling, and per-surface state application.
- **Important symbols/config:** capability bitmasks, mapping tables (CICP↔Wayland primaries/transfer/coefficients/alpha), `gdk_wayland_color_prepare()`, `create_image_desc()`, `gdk_wayland_color_surface_can_set_color_state()`.
- **Dependencies:** Wayland experimental protocols (`color-management-v1`, `color-representation-v1`), GDK color state/CICP APIs, dmabuf fourcc↔memory-format mapping.
- **Integration role:** Gatekeeper for whether a texture/surface color state can be represented on compositor; consumed by surface/subsurface attach paths.
- **Risks:** Protocol support matrix is brittle; async listeners + hash-cached descriptors can be tricky; notable suspicious assignments in primaries handlers (`desc->r_y` repeatedly set) warrant review.
- **Study notes:** Validate mapping completeness and fallback behavior for non-CICP states; audit listener/event-queue sync paths and descriptor lifecycle.

## FILE: `sources/desktop/gtk/gdk/wayland/gdkwaylanddevice.h`
- **Purpose:** Public Wayland device API.
- **Important symbols/config:** accessors for `wl_seat`, `wl_pointer`, `wl_keyboard`, xkb keymap, device node path.
- **Dependencies:** Wayland client types, generic `GdkDevice`.
- **Integration role:** Allows apps/tooling to bridge from GDK input abstractions to native Wayland handles.
- **Risks:** Consumers can misuse raw protocol handles outside GDK lifecycle assumptions.
- **Study notes:** Check version guards (e.g., keymap getter since 4.4) when targeting older GTK minors.

## FILE: `sources/desktop/gtk/gdk/wayland/gdkwaylanddisplay.h`
- **Purpose:** Public Wayland display API.
- **Important symbols/config:** accessors for `wl_display`/`wl_compositor`, registry query helper, EGL display getter, deprecated startup/cursor-theme APIs.
- **Dependencies:** Wayland core types, `GdkDisplay`.
- **Integration role:** Main native-handle bridge for display-level integration.
- **Risks:** Deprecated API usage can lock callers to legacy behavior.
- **Study notes:** Prefer non-deprecated startup-id APIs (`gdk_toplevel_set_startup_id`).

## FILE: `sources/desktop/gtk/gdk/wayland/gdkwaylandglcontext.h`
- **Purpose:** Public type declaration for Wayland GL context subclass.
- **Important symbols/config:** `GdkWaylandGLContext` type macros and `get_type`.
- **Dependencies:** `GdkGLContext` hierarchy.
- **Integration role:** Exposes backend-specific GL context type checks/casts.
- **Risks:** Mostly ABI/header stability concerns only.
- **Study notes:** Useful for backend-conditional code paths needing runtime type checks.

## FILE: `sources/desktop/gtk/gdk/wayland/gdkwaylandmonitor.h`
- **Purpose:** Public Wayland monitor API.
- **Important symbols/config:** `gdk_wayland_monitor_get_wl_output()`.
- **Dependencies:** `GdkMonitor`, Wayland `wl_output`.
- **Integration role:** Native monitor handle bridge.
- **Risks:** Returned `wl_output` validity tied to monitor/display lifecycle.
- **Study notes:** Combine with surface output-enter/leave tracking for multi-monitor behavior debugging.

## FILE: `sources/desktop/gtk/gdk/wayland/gdkwaylandpopup.h`
- **Purpose:** Public Wayland popup type declaration.
- **Important symbols/config:** `GdkWaylandPopup` type + `get_type`.
- **Dependencies:** `GdkPopup`, `GdkWaylandSurface` headers.
- **Integration role:** Public backend type token for popup-specific paths.
- **Risks:** Header-only; behavioral complexity lives in implementation elsewhere.
- **Study notes:** Use as API anchor when tracing popup state machine in corresponding `.c` files.

## FILE: `sources/desktop/gtk/gdk/wayland/gdkwaylandpresentationtime-private.h`
- **Purpose:** Private helper API for Wayland presentation-time tracking.
- **Important symbols/config:** constructor/track/free for `GdkWaylandPresentationTime`; tracking keyed by frame clock, `wl_surface`, frame number.
- **Dependencies:** `GdkFrameClock`, Wayland display/surface internals.
- **Integration role:** Used by surface frame-request path to enrich frame timings with compositor presentation feedback.
- **Risks:** Incorrect frame-number association would skew timing/profiler data.
- **Study notes:** Follow calls from `gdk_wayland_surface_request_frame()` to implementation of this helper for end-to-end timing flow.

