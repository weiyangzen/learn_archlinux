# Research: sources/desktop/gtk/gdk/gdktexturedownloaderprivate.h

Source group: `group-010460-aa087bbbdfa1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/gdksurface.c`
- **Purpose:** Core implementation of abstract `GdkSurface`; owns lifecycle, mapping state, event dispatch, frame-clock integration, invalidation/paint scheduling, cursor handling, popup layout math, and backend vfunc dispatch.
- **Important symbols/config:** `GdkSurfacePrivate`; signals `layout/render/event/enter-monitor/leave-monitor`; properties (`cursor`, `display`, `frame-clock`, `mapped`, size, `scale`, `scale-factor`); helper flow around `gdk_surface_queue_set_is_mapped()`, `gdk_surface_schedule_update()`, `_gdk_windowing_got_event()`.
- **Dependencies:** Heavy coupling to `GdkDisplay`, `GdkDevice`, `GdkFrameClock`, `GdkEvent`, `GdkPopupLayout`, Cairo regions, GL/Vulkan context plumbing, and internal display/grab/event queue helpers.
- **Integration role:** Acts as the common substrate used by `GdkToplevel`/`GdkPopup` backend implementations; central place where backend-specific vfuncs are invoked (`hide`, `destroy`, `get_geometry`, `get_root_coords`, `get_scale`, `create_subsurface`, etc.).
- **Risks:** Mapping is split across `pending_is_mapped` and `is_mapped` (easy to misuse); lifecycle is strict (`gdk_surface_destroy()` required before last unref); freeze/thaw counts and pending phases must stay balanced; cursor/grab/autohide logic is subtle and event-order sensitive.
- **Study notes:** Track the frame phases (`LAYOUT`, `PAINT`, `FLUSH_EVENTS`, `RESUME_EVENTS`) and how invalidation moves from `update_area` to `render` signal; popup placement helpers (`maybe_flip_position`, slide/resize hints) are key for menu/popover behavior.

## `sources/desktop/gtk/gdk/gdksurface.h`
- **Purpose:** Public `GdkSurface` API surface (construction, destruction, geometry/scale, cursor, rendering requests, context creation, downloads/legacy helpers).
- **Important symbols/config:** Constructors `gdk_surface_new_toplevel/new_popup`; query APIs (`get_width/height`, `get_scale`, `get_mapped`); event/input APIs; deprecated markers for Cairo/Vulkan/opaque-region/similar-surface APIs.
- **Dependencies:** Publicly depends on `gdktypes`, events, frame clock, monitor, popup layout, Cairo region types.
- **Integration role:** Stable ABI boundary for app/toolkit consumers; hides private fields/vfunc contract.
- **Risks:** Mixed modern vs deprecated entry points can lead to outdated usage patterns; `destroy()` semantics are explicit and non-RAII.
- **Study notes:** Use this header to map what is officially supported vs internal-only behavior in `gdksurfaceprivate.h`.

## `sources/desktop/gtk/gdk/gdksurfaceprivate.h`
- **Purpose:** Internal structure and vfunc contract for `GdkSurface`.
- **Important symbols/config:** Full `_GdkSurface` fields (mapping flags, update regions, frame-clock state, cursors, subsurfaces, popup anchors, color/GL state); `GDK_SURFACE_DESTROYED`; `GDK_SURFACE_IS_MAPPED` macro uses `pending_is_mapped`.
- **Dependencies:** Internal enums/types (`GdkToplevelState`, `GdkDrawContext`, `GdkSubsurface`, graphene/cairo helpers).
- **Integration role:** Backend implementers (Wayland/X11/Win32/etc.) rely on this for subclassing and hooks (`destroy`, `get_device_state`, `set_input_region`, `get_buffer_size`, etc.).
- **Risks:** Bitfields and flags are easy to desynchronize; macro choice for “mapped” can surprise maintainers expecting committed state.
- **Study notes:** Read alongside `gdksurface.c` to understand field invariants and required backend behavior.

## `sources/desktop/gtk/gdk/gdkswizzleprivate.h`
- **Purpose:** Cross-backend channel-swizzle representation and conversion helpers.
- **Important symbols/config:** `GdkSwizzleComponent`, packed `GdkSwizzle`, macros `GDK_SWIZZLE(...)`, `IDENTITY`, `OPAQUE`; converters to D3D12, Vulkan (`#ifdef GDK_RENDERING_VULKAN`), and OpenGL enums.
- **Dependencies:** GL (`epoxy/gl.h`), optional Vulkan headers, DXGI/D3D12 mappings, Win32 include workaround for epoxy.
- **Integration role:** Normalizes component remapping logic so renderer backends can share one swizzle description.
- **Risks:** Backend-conditional codepaths may diverge; incorrect swizzle mapping can silently corrupt color/alpha channels.
- **Study notes:** `gdk_swizzle_is_framebuffer_compatible()` highlights the limited swizzles safe for direct framebuffer assumptions.

## `sources/desktop/gtk/gdk/gdktexture.c`
- **Purpose:** Core abstract immutable texture implementation plus loader/saver and pixel download utilities.
- **Important symbols/config:** Implements `GdkPaintable`, `GIcon`, `GLoadableIcon`; properties (`width`, `height`, `color-state`); constructors from surface/pixbuf/resource/file/bytes; format detection (`PNG/JPEG/TIFF` then pixbuf fallback); diff-chain logic (`GdkTextureChain`, `gdk_texture_set_diff`, `gdk_texture_diff`).
- **Dependencies:** Cairo, GdkPixbuf, GLib async tasks, internal memory format/layout/color-state helpers, format loaders, texture downloader.
- **Integration role:** Unified texture object consumed by rendering/snapshot APIs and icon/loading interfaces.
- **Risks:** Download/save paths can be expensive; chain/diff maintenance depends on lock discipline and dispose ordering; resource loader hard-fails with `g_error()` on invalid resource path.
- **Study notes:** Distinguish public `gdk_texture_download()` (ARGB32-style path) from flexible downloader APIs; note deprecations pushing users away from pixbuf-centric and untrusted-data loading patterns.

## `sources/desktop/gtk/gdk/gdktexture.h`
- **Purpose:** Public `GdkTexture` API and error taxonomy.
- **Important symbols/config:** `GdkTextureError` enum; constructors; width/height/format/color-state getters; download and PNG/TIFF save APIs; deprecation annotations (`new_for_pixbuf`).
- **Dependencies:** `gdktypes`, `gdk-pixbuf`.
- **Integration role:** Main app-facing immutable image type contract.
- **Risks:** Public constructors for file/bytes are documented as unsuitable for untrusted data without specialized loaders.
- **Study notes:** API version tags (`4.6`, `4.10`, `4.16`, `4.20`) are useful for compatibility audits.

## `sources/desktop/gtk/gdk/gdktexturedownloader.c`
- **Purpose:** Boxed helper object to download/convert texture data to chosen memory format and color state.
- **Important symbols/config:** `GdkTextureDownloader` boxed type; `set_texture`, `set_format`, `set_color_state`; `download_into`, `download_bytes`, `download_bytes_with_planes`; internal fast-path when format/color-state already match texture.
- **Dependencies:** `gdktextureprivate`, memory layout/format utilities, color-state APIs.
- **Integration role:** Preferred bridge from abstract texture storage (possibly GPU/backend-specific) to CPU-readable buffers in caller-selected layout.
- **Risks:** `download_into()` forbids multiplanar formats; `download_bytes()` may abort on large allocations; caller must manage stride/plane assumptions correctly.
- **Study notes:** `download_bytes_with_planes()` (since 4.20) is the safe path for multiplanar formats.

## `sources/desktop/gtk/gdk/gdktexturedownloader.h`
- **Purpose:** Public API for `GdkTextureDownloader`.
- **Important symbols/config:** Constructor/copy/free; mutable knobs (texture/format/color-state); byte/stride download methods including per-plane API.
- **Dependencies:** `gdktypes`.
- **Integration role:** Stable ABI for format conversion and extraction from `GdkTexture`.
- **Risks:** API shape is low-level; misuse of format/stride expectations can lead to invalid buffer handling.
- **Study notes:** Version gates reflect incremental capability growth (`4.10` base, `4.16` color state, `4.20` planes).

## `sources/desktop/gtk/gdk/gdktexturedownloaderprivate.h`
- **Purpose:** Internal struct layout and helper declarations for downloader.
- **Important symbols/config:** `_GdkTextureDownloader` fields (`texture`, `format`, `color_state`); init/finish and layout-aware download helpers.
- **Dependencies:** Private memory layout definitions.
- **Integration role:** Shared internal contract between public wrapper and texture internals.
- **Risks:** No extra invariants beyond callers; assumes correct lifecycle (`init`/`finish`) sequencing.
- **Study notes:** Useful for tracing boxed copy/free behavior and non-public layout helpers.

## `sources/desktop/gtk/gdk/gdktextureprivate.h`
- **Purpose:** Internal `GdkTexture` instance/class definition and non-public helpers.
- **Important symbols/config:** `_GdkTexture` fields (format, dimensions, color state, render-data slot, diff-chain links); class vfunc `download`; chain-lock comments define synchronization model.
- **Dependencies:** internal memory format/depth enums and cairo regions.
- **Integration role:** Backend texture subclasses implement `download`; renderer caches attach via render-data APIs.
- **Risks:** Render-data is single-key/single-payload only; diff-chain uses non-owning pointers guarded by mutex, so lifecycle discipline is critical.
- **Study notes:** Read with `gdktexture.c` for invariants around chain mutation during `dispose`.

## `sources/desktop/gtk/gdk/gdktoplevel.c`
- **Purpose:** `GdkToplevel` interface implementation, default behavior, property/signal registration, and thin wrappers delegating to backend iface methods.
- **Important symbols/config:** `compute-size` signal; interface properties (`state`, `title`, `startup-id`, `transient-for`, `modal`, `icon-list`, `decorated`, `deletable`, `fullscreen-mode`, `shortcuts-inhibited`, `capabilities`, `gravity`); async export-handle default stub.
- **Dependencies:** `GdkSurface`, `GdkToplevelLayout`, `GdkToplevelSize`, GIO async tasks, display/seat/device lookup for begin-move/resize fallback device selection.
- **Integration role:** High-level window-management API boundary above concrete backend toplevel implementations.
- **Risks:** Many operations are best-effort hints to WM/DE; defaults are often no-op/`FALSE`, so backend support must be checked (`capabilities`).
- **Study notes:** `gdk_toplevel_notify_compute_size()` plus `GdkToplevelSize` is the key negotiation hook for present/configure flow.

## `sources/desktop/gtk/gdk/gdktoplevel.h`
- **Purpose:** Public declarations for `GdkToplevel` interface and related enums.
- **Important symbols/config:** enums `GdkSurfaceEdge`, `GdkFullscreenMode`, `GdkToplevelState`, `GdkTitlebarGesture`, `GdkToplevelCapabilities`; APIs for present, move/resize, metadata hints, shortcut inhibition, capabilities/gravity.
- **Dependencies:** seat/surface/layout headers.
- **Integration role:** App-facing toplevel/window management contract used by `GtkWindow` and backend implementations.
- **Risks:** State flags include backend-dependent semantics (especially tiled per-edge flags); capabilities must be queried before assuming feature availability.
- **Study notes:** Gravity and capabilities are newer (`4.20`) and relevant for modern compositor behavior.

## `sources/desktop/gtk/gdk/gdktoplevellayout.c`
- **Purpose:** Boxed, refcounted data object describing desired toplevel presentation constraints.
- **Important symbols/config:** fields for resizable/maximized/fullscreen validity and target monitor; API for copy/equality and set/get operations.
- **Dependencies:** `GdkMonitor`, GLib refcount utilities.
- **Integration role:** Input payload for `gdk_toplevel_present()`; backend reads it when negotiating window state.
- **Risks:** `set_fullscreen()` refs monitor but does not clear previously stored monitor on subsequent calls unless object replaced; compare/equal uses pointer equality for monitor object.
- **Study notes:** Validity bits (`*_valid`) let callers express “unspecified” vs explicit false, which matters for incremental layout updates.

## `sources/desktop/gtk/gdk/gdktoplevellayout.h`
- **Purpose:** Public API for `GdkToplevelLayout`.
- **Important symbols/config:** boxed type accessors, mutators for resizable/maximized/fullscreen and fullscreen monitor, equality and copy helpers.
- **Dependencies:** `gdktypes`, `gdkmonitor`.
- **Integration role:** User-facing builder object for toplevel presentation requests.
- **Risks:** API is stateful; callers reusing one layout object across calls must manage prior flags intentionally.
- **Study notes:** Pair with `gdk_toplevel_present()` docs to understand what is advisory vs guaranteed.

## `sources/desktop/gtk/gdk/gdktoplevelprivate.h`
- **Purpose:** Private interface vtable and internal property index constants for `GdkToplevel`.
- **Important symbols/config:** vfunc set (`present`, `minimize`, `lower`, `focus`, move/resize, titlebar gestures, shortcut inhibition, async export/unexport handle); `GdkToplevelProperties` enum offsets.
- **Dependencies:** `gdktoplevel.h`, `gdktoplevelsizeprivate.h`, async GIO types.
- **Integration role:** Backend-specific toplevel classes implement these hooks; shared helpers install/emit common properties/signals.
- **Risks:** ABI-sensitive vfunc ordering/semantics; property index mapping must stay aligned with implementers.
- **Study notes:** Useful when tracing how a backend wires property handlers to generic wrapper APIs.

## `sources/desktop/gtk/gdk/gdktoplevelsize.c`
- **Purpose:** Runtime object used during toplevel size computation/negotiation.
- **Important symbols/config:** initialization defaults (`400x300` unconfigured size, `INT_MAX` fallback bounds); setters for preferred size/min size/shadow width; `get_bounds()` fallback behavior.
- **Dependencies:** private size struct.
- **Integration role:** Payload passed through `compute-size` signal so app/toolkit can respond to compositor bounds.
- **Risks:** Validation function is currently effectively stubbed (`#if 0` block), so callers/backends must enforce consistency themselves.
- **Study notes:** Shadow width is explicitly conditional on backend/display support; bounds may be non-positive and normalized to large defaults.

## `sources/desktop/gtk/gdk/gdktoplevelsize.h`
- **Purpose:** Public API for `GdkToplevelSize` pointer type methods.
- **Important symbols/config:** get bounds, set preferred size, set min size, set shadow widths.
- **Dependencies:** `gdktypes`.
- **Integration role:** Exposes only mutation/query surface needed inside `compute-size` signal handlers.
- **Risks:** No direct getters for chosen size/min/shadow, so flow is write-oriented and backend-consumed.
- **Study notes:** Type is a pointer pseudo-object (`G_DEFINE_POINTER_TYPE` in `.c`), not a typical refcounted GObject.

## `sources/desktop/gtk/gdk/gdktoplevelsizeprivate.h`
- **Purpose:** Private concrete struct for `GdkToplevelSize` plus init/validate helpers.
- **Important symbols/config:** raw fields (`bounds`, `width/height`, `min_*`, `shadow{valid,left,right,top,bottom}`).
- **Dependencies:** public `gdktoplevelsize.h`.
- **Integration role:** Internal transport container between backend configure logic and signal consumers.
- **Risks:** Direct field mutability means no automatic invariant checks beyond voluntary `validate()` calls.
- **Study notes:** Read with `gdktoplevelsize.c` to understand defaulting and what is currently unenforced.

## `sources/desktop/gtk/gdk/gdktypes.h`
- **Purpose:** Foundational public type hub for GDK: core includes, forward declarations, common macros/types.
- **Important symbols/config:** `GDK_CURRENT_TIME`; `GdkRectangle` alias/introspection workaround; broad forward decls (`GdkSurface`, `GdkTexture`, `GdkToplevel`-related objects); `GDK_DECLARE_INTERNAL_TYPE` macro for internal-derivable types.
- **Dependencies:** GLib/GObject/GIO, Cairo, Pango, `gdkconfig.h`, enums/version macros.
- **Integration role:** Central low-level dependency imported by most GDK headers; stabilizes type references without deep include chains.
- **Risks:** Changes here have wide blast radius; internal-type macro usage must remain consistent to avoid type-casting/runtime issues.
- **Study notes:** Useful starting point when mapping object graph and ownership patterns across GDK headers.

