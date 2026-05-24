# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlvideobufferpool.c

Source group: `group-024422-45c9eefd91cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwl_fwd.h`
- **Purpose:** Forward declarations for core Wayland wrapper types to reduce include coupling.
- **Key symbols:** `GstWlBuffer`, `GstWlDisplay`, `GstWlShmAllocator`, `GstWlVideoBufferPool`, `GstWlWindow`.
- **Dependencies:** GLib C linkage macros (`G_BEGIN_DECLS`/`G_END_DECLS`).
- **Integration role:** Shared by public headers to break circular dependencies.
- **Risks/study notes:** No logic; ABI naming stability of these type names is important.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlbuffer.c`
- **Purpose:** Implements `GstWlBuffer` as a `wl_buffer` wrapper plus lifetime coordination with `GstBuffer` and compositor release events.
- **Key symbols/config:** `GstWlBufferPrivate` (`wlbuffer`, `current_gstbuffer`, `used_by_compositor`, `window`, `lock`), `buffer_release` listener, `gst_buffer_add_wl_buffer`, `gst_buffer_get_wl_buffer`, `gst_wl_buffer_attach/detach`.
- **Dependencies:** Wayland `wl_buffer` listener API, `GstWlWindow` buffer registry, GObject lifecycle (`dispose/finalize`), Gst video metas.
- **Integration role:** Central bridge between render queueing (`gstwlwindow.c`) and compositor ownership; prevents reuse of in-flight buffers.
- **Risks/study notes:** Thread-sensitive ref cycles are explicitly managed; detach path asserts not used-by-compositor; correctness depends on timely `wl_buffer::release` and window-side unregister on teardown.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlbuffer.h`
- **Purpose:** Public API for attaching/fetching Wayland buffer wrappers on `GstBuffer`.
- **Key symbols:** `GST_TYPE_WL_BUFFER`, `gst_buffer_add_wl_buffer`, `gst_buffer_get_wl_buffer`, `gst_wl_buffer_attach/detach`, meta getters.
- **Dependencies:** `<gst/wayland/wayland.h>`, `<gst/video/video.h>`.
- **Integration role:** Used by sink/window code to cache and reuse imported `wl_buffer`s.
- **Risks/study notes:** API implies caller must coordinate attach/detach sequencing with compositor events.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlcontext.c`
- **Purpose:** Helpers for GStreamer `GstContext` transport of external `wl_display*`.
- **Key symbols:** `gst_is_wl_display_handle_need_context_message`, `gst_wl_display_handle_context_new`, `gst_wl_display_handle_context_get_handle`.
- **Dependencies:** GStreamer message/context/structure API.
- **Integration role:** Lets apps inject existing Wayland display handles into Wayland sinks.
- **Risks/study notes:** Backward compatibility supported via both `"display"` and legacy `"handle"` fields/context type.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlcontext.h`
- **Purpose:** Declares Wayland display context type strings and helper APIs.
- **Key symbols/config:** `GST_WL_DISPLAY_HANDLE_CONTEXT_TYPE`, legacy typo-compatible `GST_WL_DISPLAY_HANDLE_LEGACY_CONTEXT_TYPE`.
- **Dependencies:** `wayland.h` umbrella.
- **Integration role:** Shared contract between app and sink for context negotiation.
- **Risks/study notes:** String constants are protocol-level ABI; accidental legacy name must remain.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwldisplay.c`
- **Purpose:** Implements `GstWlDisplay`: Wayland connection, registry binding, event thread, capability discovery (SHM, dmabuf, output, color protocols).
- **Key symbols/config:** private globals (`compositor`, `subcompositor`, `dmabuf`, `viewporter`, `color*`), arrays for supported formats/features, sync helpers (`gst_wl_display_sync`, `_sync_store`, `_object_destroy`), output tracking hash table.
- **Dependencies:** Wayland core + generated protocol headers (`xdg-shell`, `linux-dmabuf`, `viewporter`, color-management, etc.), GLib threads/mutexes, GstPoll.
- **Integration role:** Foundational object for `GstWlWindow`, buffer import checks, color capability gating, output-name selection.
- **Risks/study notes:** Concurrency is non-trivial (`sync_mutex` + event thread); optional protocol absence degrades features; dmabuf listener ignores `format` event and relies on modifiers list.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwldisplay.h`
- **Purpose:** Public API for display creation, sync-safe callback/object destruction, capability checks, protocol handles, output lookup.
- **Key symbols:** constructors (`_new`, `_new_existing`), format checks/fillers, color support queries, `gst_wl_display_get_output_by_name`.
- **Dependencies:** `wayland.h`, Gst video types.
- **Integration role:** API surface consumed by waylandsink/window internals and potentially external users.
- **Risks/study notes:** Caller-visible thread-safe wrappers (`sync_store`, callback destroy) are key to avoiding use-after-free races.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwllinuxdmabuf.c`
- **Purpose:** Imports DMABuf-backed `GstBuffer` into Wayland `wl_buffer` through `zwp_linux_dmabuf_v1`.
- **Key symbols/config:** `gst_wl_linux_dmabuf_construct_wl_buffer`, `ConstructBufferData` sync struct, 1-second wait for async create result, interlace flags mapping.
- **Dependencies:** DMABuf memory APIs, Wayland linux-dmabuf protocol, GstVideoMeta / `GstVideoInfoDmaDrm`.
- **Integration role:** Zero-copy path for rendering when compositor supports matching fourcc+modifier.
- **Risks/study notes:** Blocking wait with timeout can fail under compositor delays; strict plane/offset lookup must match memory layout.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwllinuxdmabuf.h`
- **Purpose:** Declares dmabuf import utilities and init.
- **Key symbols/config:** `GST_CAPS_FEATURE_MEMORY_DMABUF` fallback define, `gst_wl_linux_dmabuf_construct_wl_buffer`.
- **Dependencies:** `wayland.h`, Gst video.
- **Integration role:** Called by window import logic and display init.
- **Risks/study notes:** Macro fallback avoids build breaks on older headers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwloutput-private.h`
- **Purpose:** Internal mutator API for `GstWlOutput` state population from `wl_output` events.
- **Key symbols:** `_new`, setters for name/description/scale/geometry/mode.
- **Dependencies:** `wayland.h`.
- **Integration role:** Used by `gstwldisplay.c` output listener.
- **Risks/study notes:** Private API separation keeps public output object read-mostly.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwloutput.c`
- **Purpose:** Implements `GstWlOutput` object storing output identity/geometry/mode metadata.
- **Key symbols:** setters from private header, getters in public API, `wl_output_destroy` in finalize.
- **Dependencies:** Wayland `wl_output`, GObject.
- **Integration role:** Enables output-name lookup and fullscreen targeting by name.
- **Risks/study notes:** `get_id()` uses `wl_proxy_get_id(output)` rather than stored `global_id`; API typo `get_decscription` is preserved and likely ABI-fixed.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwloutput.h`
- **Purpose:** Public read API for Wayland output info.
- **Key symbols:** getters for name/description/scale/geometry/mode.
- **Dependencies:** `wayland-prelude.h`.
- **Integration role:** External and internal consumers can choose outputs (e.g., fullscreen on named monitor).
- **Risks/study notes:** Misspelled symbol `gst_wl_output_get_decscription` is part of exposed API.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlshmallocator.c`
- **Purpose:** Builds `wl_buffer` from FD-backed shared-memory `GstBuffer` and validates plane layout.
- **Key symbols/config:** `gst_wl_shm_validate_video_info`, `gst_wl_shm_memory_construct_wl_buffer`, strict stride/offset checks.
- **Dependencies:** Wayland `wl_shm`, Gst FD memory + video APIs.
- **Integration role:** Fallback render path when dmabuf import is unavailable.
- **Risks/study notes:** Rejects buffers with nonconforming layout or non-FD memory; single-memory-block requirement may force copies.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlshmallocator.h`
- **Purpose:** Declares SHM init and wl_buffer construction API.
- **Key symbols:** `gst_wl_shm_init_once`, `gst_wl_shm_memory_construct_wl_buffer`.
- **Dependencies:** allocators/video headers.
- **Integration role:** Used by window import and border rendering.
- **Risks/study notes:** No allocator type object here despite historical `GstWlShmAllocator` naming in fwd declarations.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlvideobufferpool.c`
- **Purpose:** `GstVideoBufferPool` subclass tailored for Wayland, especially DRM dumb-buffer allocation/export to dmabuf.
- **Key symbols/config:** custom `start/stop/alloc_buffer`, `gst_wl_update_video_info_from_pitch`, option list only `GST_BUFFER_POOL_OPTION_VIDEO_META`.
- **Dependencies:** Gst video buffer pool, DRM dumb allocator, dmabuf export, drm fourcc mapping.
- **Integration role:** Internal copy-pool used by window when direct import fails but zero-copy-compatible intermediates are possible.
- **Risks/study notes:** Depends on prime export support; pitch-derived layout rewrites info; allocation failures propagate as render errors.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlvideobufferpool.h`
- **Purpose:** Declares Wayland video pool type and constructor.
- **Key symbols:** `GstWlVideoBufferPool`, `gst_wl_video_buffer_pool_new`.
- **Dependencies:** `wayland.h`, Gst video.
- **Integration role:** Created by `GstWlWindow` for SHM/DRM copy fallbacks.
- **Risks/study notes:** Header comment documents intentional non-support of `VideoAlignment`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlvideoformat.c`
- **Purpose:** Conversion utilities between GStreamer formats and Wayland SHM/DRM format identifiers.
- **Key symbols:** `gst_video_format_to_wl_shm_format`, `_to_wl_dmabuf_format`, reverse conversions, format-string helper.
- **Dependencies:** Gst video drm helpers, `drm_fourcc.h`.
- **Integration role:** Shared format gate used by display checks, SHM builder, dmabuf pool/start logic.
- **Risks/study notes:** Only linear modifier path accepted; unsupported mappings are warned and rejected.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlvideoformat.h`
- **Purpose:** Declares format conversion APIs and caps macro with supported formats list.
- **Key symbols/config:** `GST_WL_VIDEO_FORMATS` (same list for big/little endian in this snapshot), conversion prototypes.
- **Dependencies:** Gst video.
- **Integration role:** Used in capability templates and conversion helpers.
- **Risks/study notes:** Caps macro is compile-time contract; must track actual import support to avoid negotiation/runtime mismatch.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlwindow.c`
- **Purpose:** Implements render window/surface management, buffer import/caching, frame scheduling, geometry/crop/transform/aspect handling, fullscreen, and color metadata submission.
- **Key symbols/config:** dual-surface model (`area_surface` + `video_surface`), `next_buffer/staged_buffer/frame_callback/commit_callback`, buffer cache hash by `GstMemory*`, `gst_wl_window_render`, `gst_wl_window_set_source_info`, color helpers (`set_image_description`, `set_color_representation`).
- **Dependencies:** `GstWlDisplay`, `GstWlBuffer`, SHM and dmabuf constructors, custom buffer pool, xdg/fullscreen-shell, viewporter, single-pixel-buffer, color protocols, Gst video metas/crop/orientation.
- **Integration role:** Core render engine used by waylandsink-like elements; coordinates protocol operations and fallback copying.
- **Risks/study notes:** High concurrency complexity (window lock + display sync mutex + callbacks); potential null-check gap in fullscreen-shell path (`output_name` lookup result used without guard); cache lifecycle depends on weak refs and `shutting_down` discipline.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/gstwlwindow.h`
- **Purpose:** Public API for creating/managing Wayland rendering windows and rendering buffers.
- **Key symbols:** toplevel/embedded constructors, fullscreen controls (including output-name variant), render/flush, geometry/rotation/aspect APIs, source-info setup, buffer cache APIs.
- **Dependencies:** `wayland.h`, Gst video.
- **Integration role:** Main consumer-facing control plane for Wayland video presentation.
- **Risks/study notes:** Caller must set source info consistently before render for import logic correctness.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/meson.build`
- **Purpose:** Build definition for `gstwayland` library, protocol code generation, install/export metadata.
- **Key symbols/config:** dependency gates (`wayland-client >=1.15`, `wayland-protocols >=1.44`, `libdrm >=2.4.98`), `use_wayland`, generated protocol headers/sources via `wayland-scanner`, `-DGST_USE_UNSTABLE_API`, optional `-DHAVE_WL_EVENT_QUEUE_NAME` for wayland-client `>=1.22.91`.
- **Dependencies:** Meson, wayland-scanner, GStreamer deps.
- **Integration role:** Assembles all listed C/H files plus generated protocol stubs into `gstwayland-<api_version>` and pkg-config/override dependency.
- **Risks/study notes:** Feature availability is compile-time + runtime; missing tools/deps disables whole Wayland library build path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/wayland-prelude.h`
- **Purpose:** Export/import macro prelude for shared library symbol visibility.
- **Key symbols/config:** `GST_WL_API` switches on `BUILDING_GST_WL`.
- **Dependencies:** `<gst/gst.h>` for `GST_API_EXPORT/IMPORT`.
- **Integration role:** Included by public headers to mark ABI symbols.
- **Risks/study notes:** Correct `BUILDING_GST_WL` definition in build flags is required for proper linkage.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/wayland/wayland.h`
- **Purpose:** Umbrella public header for the unstable GStreamer Wayland library API.
- **Key symbols/config:** compile warning unless `GST_USE_UNSTABLE_API` defined; includes all module headers.
- **Dependencies:** Wayland client header and all library component headers.
- **Integration role:** Single include point for users integrating with Gst Wayland helper library.
- **Risks/study notes:** Explicit unstable-API warning indicates future ABI/API churn risk; consumers should pin versions carefully.

