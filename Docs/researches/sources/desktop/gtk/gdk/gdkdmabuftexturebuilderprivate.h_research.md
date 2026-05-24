# Research: sources/desktop/gtk/gdk/gdkdmabuftexturebuilderprivate.h

Source group: `group-010454-7f179c9c639f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/gdkdmabuftexturebuilder.h`
- **Purpose:** Public/internal-facing builder API for constructing `GdkTexture` objects backed by Linux DMA-BUF planes.
- **Important symbols/config:** `GdkDmabufTextureBuilder` type; setters/getters for `display`, `width/height`, `fourcc`, `modifier`, `premultiplied`, `n_planes`, per-plane `fd/stride/offset`, optional `color_state` (since 4.16), update hints (`update_texture`, `update_region`), and `build()`.
- **Dependencies:** `gdktypes.h`, `GObject`, Cairo region, `GdkColorState`, `GdkTexture`.
- **Integration role:** Normalizes low-level dmabuf metadata before delegating real import/allocation to backend texture code.
- **Risks/study notes:** Multi-plane correctness is fragile (plane count/index, fd ownership/lifetime, format/modifier compatibility). Version-gated APIs (`GDK_AVAILABLE_IN_4_14/4_16`) matter for ABI use.

## `sources/desktop/gtk/gdk/gdkdmabuftexturebuilderprivate.h`
- **Purpose:** Private bridge exposing direct `GdkDmabuf` get/set on the builder.
- **Important symbols/config:** `gdk_dmabuf_texture_builder_get_dmabuf()`, `...set_dmabuf()`.
- **Dependencies:** `gdkdmabuftexturebuilder.h`, `gdkdmabufprivate.h`.
- **Integration role:** Lets internals bypass piecemeal property setting and pass a prebuilt dmabuf descriptor.
- **Risks/study notes:** `const GdkDmabuf*` suggests immutable descriptor expectations; ownership semantics must be confirmed in implementation.

## `sources/desktop/gtk/gdk/gdkdmabuftextureprivate.h`
- **Purpose:** Private constructors/accessors for concrete dmabuf texture objects.
- **Important symbols/config:** `gdk_dmabuf_texture_new_from_builder()`, `get_display()`, `get_dmabuf()`.
- **Dependencies:** public dmabuf texture header + builder + dmabuf private struct.
- **Integration role:** Main handoff point from builder API to instantiated `GdkDmabufTexture`.
- **Risks/study notes:** Error path of `new_from_builder()` is critical for unsupported formats/modifiers.

## `sources/desktop/gtk/gdk/gdkdrag.c`
- **Purpose:** Core implementation of `GdkDrag` (drag source lifecycle, properties/signals, data transfer, cursor/action state).
- **Important symbols/config:** private struct (`surface/display/device/formats/content/actions/selected_action/drop_done`), properties (`content`, `device`, `formats`, `actions`, etc.), signals (`cancel`, `drop-performed`, `dnd-finished`), global `drags` list for source event routing, async write path (`gdk_drag_write_async/finish`), cursor mapping table.
- **Dependencies:** content provider/serializer, events internals, cursor API, GLib async/task APIs.
- **Integration role:** Source-side DND engine used by backends and consumed by `GdkDrop` local-transfer fast path.
- **Risks/study notes:**  
  - Global drag list implies ordering/concurrency sensitivity in `gdk_drag_handle_source_event()`.  
  - `mime_type` must be interned (`mime_type == g_intern_string(...)` precondition).  
  - `drop_done` is one-shot; duplicate calls are ignored.  
  - Cursor cache is static/global and lazily initialized.

## `sources/desktop/gtk/gdk/gdkdrag.h`
- **Purpose:** Public API surface for drag source objects.
- **Important symbols/config:** `GdkDrag`, `GdkDragCancelReason`, getters, `gdk_drag_begin()`, `gdk_drag_drop_done()`, drag-surface/hotspot APIs, `gdk_drag_action_is_unique()`.
- **Dependencies:** `gdktypes`, `gdkdevice`, `gdkevents`.
- **Integration role:** Front door for initiating source-side DND in lower-level GDK usage.
- **Risks/study notes:** High-level GTK DND is preferred for app code; this API is lower-level and state-sensitive.

## `sources/desktop/gtk/gdk/gdkdragprivate.h`
- **Purpose:** Private class contract for backend drag implementations.
- **Important symbols/config:** `GdkDragClass` vfuncs (`get_drag_surface`, `set_hotspot`, `drop_done`, `update_cursor`, `cancel`, `drop_performed`, `dnd_finished`, `handle_event`), async write helpers.
- **Dependencies:** public drag header + event/stream types.
- **Integration role:** Backend-specific DND protocols plug in here.
- **Risks/study notes:** `handle_event` drives protocol progression; missing/incorrect vfuncs can stall drag lifecycle.

## `sources/desktop/gtk/gdk/gdkdragsurface.c`
- **Purpose:** Defines `GdkDragSurface` interface behavior and signal emission.
- **Important symbols/config:** interface registration, `present()` default returning `FALSE`, `compute-size` signal, `gdk_drag_surface_notify_compute_size()`.
- **Dependencies:** `GdkSurface` type system, private drag-surface-size type.
- **Integration role:** Abstracts the transient surface used to render drag icons/previews.
- **Risks/study notes:** If `compute-size` handlers fail to set size, arbitrary size may be used (explicitly documented).

## `sources/desktop/gtk/gdk/gdkdragsurface.h`
- **Purpose:** Public declaration of drag surface interface and `present()`.
- **Important symbols/config:** `G_DECLARE_INTERFACE`, `gdk_drag_surface_present(width,height)`.
- **Dependencies:** `gdksurface.h`.
- **Integration role:** Public entry point for presenting drag surfaces.
- **Risks/study notes:** Strict positive width/height checks in implementation.

## `sources/desktop/gtk/gdk/gdkdragsurfaceprivate.h`
- **Purpose:** Private interface layout for drag-surface backends.
- **Important symbols/config:** `struct _GdkDragSurfaceInterface { present vfunc }`, internal notify helper.
- **Dependencies:** drag-surface public API + drag-surface-size API.
- **Integration role:** Backend implementers provide real `present` behavior.
- **Risks/study notes:** Interface is private-to-GDK despite public type exposure.

## `sources/desktop/gtk/gdk/gdkdragsurfacesize.c`
- **Purpose:** Implements helper pointer type used to compute drag surface size.
- **Important symbols/config:** `G_DEFINE_POINTER_TYPE`, `gdk_drag_surface_size_init()`, `...set_size(width,height)`.
- **Dependencies:** private size struct definition.
- **Integration role:** Mutable payload passed to `compute-size` signal handlers.
- **Risks/study notes:** Thin wrapper; no validation on dimensions in setter.

## `sources/desktop/gtk/gdk/gdkdragsurfacesize.h`
- **Purpose:** Public API for `GdkDragSurfaceSize` opaque pointer type.
- **Important symbols/config:** type getter and `set_size`; introduced in 4.12.
- **Dependencies:** `gdktypes`.
- **Integration role:** Public contract for drag-surface size negotiation.
- **Risks/study notes:** Opaque type prevents direct field access outside internals.

## `sources/desktop/gtk/gdk/gdkdragsurfacesizeprivate.h`
- **Purpose:** Internal struct layout for drag surface size.
- **Important symbols/config:** `{ int width; int height; }` and init helper.
- **Dependencies:** public size header.
- **Integration role:** Backing data for signal-driven sizing.
- **Risks/study notes:** No invariant enforcement (negative/zero values possible unless callers validate).

## `sources/desktop/gtk/gdk/gdkdrawcontext.c`
- **Purpose:** Base class implementation for rendering contexts (Cairo/GL/etc.) bound to a `GdkSurface`.
- **Important symbols/config:** properties `display`/`surface`; attach/detach lifecycle; frame lifecycle (`begin_frame_full`/`end_frame_full`), render region scaling/intersection, opaque rect propagation, color/depth outputs from backend vfuncs, profiler pixel counter.
- **Dependencies:** surface internals, cairo helpers, debug/profiler modules, color/depth private types.
- **Integration role:** Central render orchestration layer shared across backend/context implementations.
- **Risks/study notes:**  
  - Strong state machine: only one attached context and one active paint context per surface.  
  - Handles misuse with warnings/criticals, but behavior under repeated misuse should be reviewed.  
  - Public `get_frame_region()` currently returns `NULL` in this snapshot (not exposing private render region).  
  - Deprecated public frame APIs (since 4.16) indicate migration pressure to `GskRenderer`.

## `sources/desktop/gtk/gdk/gdkdrawcontext.h`
- **Purpose:** Public API for draw-context base object.
- **Important symbols/config:** getters, deprecated frame APIs, `is_in_frame`, `get_frame_region`.
- **Dependencies:** `gdktypes`.
- **Integration role:** Compatibility/public contract while rendering model shifts to GSK.
- **Risks/study notes:** Consumers should avoid new dependencies on deprecated direct drawing APIs.

## `sources/desktop/gtk/gdk/gdkdrawcontextprivate.h`
- **Purpose:** Private class/vfunc definition for draw-context subclasses.
- **Important symbols/config:** vfuncs (`begin_frame`, `end_frame`, `empty_frame`, `surface_attach/detach/resized`), private helpers for full frame path, attachment, render-region/color/depth queries.
- **Dependencies:** color-state, memory-format/depth internals, graphene.
- **Integration role:** Backend abstraction boundary for actual rendering implementation.
- **Risks/study notes:** `begin_frame` must always set `out_color_state` and `out_depth` (asserted by base code).

## `sources/desktop/gtk/gdk/gdkdrop.c`
- **Purpose:** Core implementation of `GdkDrop` (drop target side of DND), including local in-process optimization and async read APIs.
- **Important symbols/config:** private state (`entered`, finite state: NONE/DROPPING/FINISHED), properties (`actions/device/drag/formats/surface`), local read path via pipe streams + `gdk_drag_write_async`, value read path with deserialize fallback, event emitters for enter/motion/leave/drop.
- **Dependencies:** `GdkDrag` internals, content format/serialize/deserialize stack, event queue internals, IO streams/tasks.
- **Integration role:** Destination-side protocol object consumed by DND events and backend-specific transfer implementations.
- **Risks/study notes:**  
  - Strict state checks (`finish` only in DROPPING, `set_actions` only before drop start).  
  - For local drags, prefers direct value extraction before stream fallback.  
  - Finalize warns on inconsistent lifecycle (`entered` still true or unfinished dropping state).

## `sources/desktop/gtk/gdk/gdkdrop.h`
- **Purpose:** Public API for drop target operations.
- **Important symbols/config:** getters, `status()`, `finish()`, `read_async/read_finish`, `read_value_async/read_value_finish`.
- **Dependencies:** core GDK types and async GLib types.
- **Integration role:** Main app/backend-facing contract for consuming dropped content.
- **Risks/study notes:** Async stream usage warning applies: avoid blocking reads on GTK thread.

## `sources/desktop/gtk/gdk/gdkdropprivate.h`
- **Purpose:** Private backend contract for drop implementations.
- **Important symbols/config:** `GdkDropClass` vfuncs (`status`, `finish`, `read_async`, `read_finish`), internal event emission helpers, `gdk_drop_set_actions()`, `gdk_drop_is_finished()`.
- **Dependencies:** public drop API.
- **Integration role:** Backends implement cross-process/platform data transfer mechanics here.
- **Risks/study notes:** Must coordinate correctly with state machine in `gdkdrop.c` to avoid protocol violations.

## `sources/desktop/gtk/gdk/gdkdxgiformatprivate.h`
- **Purpose:** Win32 portability shim for DXGI/D3D12 format/component-mapping constants.
- **Important symbols/config:** `#ifdef GDK_WINDOWING_WIN32` includes real `d3d12.h`; otherwise defines `DXGI_FORMAT` enum and shader component mapping macros/constants.
- **Dependencies:** build-time platform macro `GDK_WINDOWING_WIN32`.
- **Integration role:** Lets shared code compile even when Windows DirectX headers are unavailable.
- **Risks/study notes:** Mirror definitions must stay numerically aligned with Microsoft headers to avoid ABI/logic mismatches.

## `sources/desktop/gtk/gdk/gdkenums.h`
- **Purpose:** Central enum/flag definitions for GDK public API.
- **Important symbols/config:** wide coverage including `GdkModifierType`, `GdkDragAction`/`GDK_ACTION_ALL`, dmabuf/gl/vulkan error enums, axis enums/flags, extensive `GdkMemoryFormat` list with version annotations.
- **Dependencies:** `glib.h`, version macro headers.
- **Integration role:** Cross-module contract layer; many modules (`drag`, `drop`, `events`, rendering) depend on these values.
- **Risks/study notes:**  
  - Bitmask semantics are critical (`GdkDragAction`, modifiers).  
  - `GdkMemoryFormat` is large and evolving; code must not assume stable ordinal values except documented semantics.  
  - Availability macros indicate API surface changes across GTK minor versions.

## `sources/desktop/gtk/gdk/gdkevents.c`
- **Purpose:** Core event type system and queue/event-object mechanics for GDK.
- **Important symbols/config:**  
  - Fundamental `GdkEvent` type registration with custom `GValue` table and manual refcounting.  
  - Dynamic subclass registration (`GDK_DEFINE_EVENT_TYPE` + `GdkEventTypeInfo`).  
  - Event allocation common path (`gdk_event_alloc`) and dispatch (`_gdk_event_emit`).  
  - Queue management/compression for motion and smooth scroll events, including history accumulation (`GdkTimeCoord`).  
  - Implementations for many event subclasses (button/key/touch/crossing/scroll/touchpad/pad/motion/proximity/dnd/grab-broken) and accessor APIs.
- **Dependencies:** display/surface/device internals, keymap/translation internals, drag/drop source/target hooks, GLib type system.
- **Integration role:** Backbone of input and DND event delivery across all backends and higher GTK layers.
- **Risks/study notes:**  
  - Compression logic can affect gesture fidelity/timing; history semantics are important for kinetic/gestural consumers.  
  - `_gdk_event_emit()` gives drag source handler first chance; ordering impacts DND behavior.  
  - Type registration map `gdk_event_types[GDK_EVENT_LAST]` must stay in sync with enum coverage.

