# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/va/gstvadisplay_wrapped.h

Source group: `group-024411-523c9084996a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstva.h`
- **Purpose:** Public umbrella header for the `gst/va` library; central entrypoint for VA display/allocator/pool/utils APIs.
- **Important symbols/config:** `GstVaFeature` (`DISABLED/ENABLED/AUTO`), hack flag `GST_VA_HACK_SURFACE_NO_FOURCC`, unstable API warning gated by `GST_USE_UNSTABLE_API`.
- **Dependencies:** Pulls in enum types, display variants (DRM/Win32/wrapped), allocators, pool, and context utilities.
- **Integration role:** Shared include used by VA plugins/elements to get coherent API surface across platforms.
- **Risks/study notes:** API explicitly marked unstable; consumers should expect ABI/API churn across releases.

### `gstvaallocator.c`
- **Purpose:** Core memory management implementation for VA-backed buffers: `GstVaAllocator` (VASurface memory) and `GstVaDmabufAllocator` (DMABuf-exported surfaces), including pooling/reuse.
- **Important symbols/config:** `GstVaBufferSurface` qdata bridge, `GstVaMemoryPool`, custom `mem_map/mem_copy/dispose` hooks, format setters/getters, aux-surface helpers, hack handling, derived-image behavior.
- **Dependencies:** libva helpers in `vasurfaceimage.*`, format conversion in `gstvavideoformat.*`, copy helper `gstvasurfacecopy.*`, GStreamer allocator/buffer APIs, platform fd ops (`lseek/close` on non-Windows).
- **Integration role:** Main backend used by VA buffer pool and VA elements; bridges GStreamer memory lifecycle with VA surface lifecycle and DMABuf interop.
- **Risks:** Complex refcount interplay (`ref_count` vs `ref_mems_count`), queue interleaving assumptions for multi-plane DMABuf, modifier constraints (non-linear copy/map limits), driver quirks/workarounds, potential leak paths reported only at dispose.
- **Study notes:** Trace lifecycles through `*_setup_buffer`, `*_prepare_buffer`, `*_memory_release`, and pool flush paths; these are the correctness hotspots.

### `gstvaallocator.h`
- **Purpose:** Public API declarations for VA allocators and VA-memory utility accessors.
- **Important symbols/config:** allocator type macros, `GST_ALLOCATOR_VASURFACE`, custom map flag `GST_MAP_VA`, setup/prepare/flush/set/get format functions, DMABuf import/export helpers.
- **Dependencies:** `gst/allocators`, `gst/video`, libva types, `gstva.h`.
- **Integration role:** Contract used by VA pool/elements and external users to allocate/recycle VA/DMABuf-backed memory.
- **Risks/study notes:** `GST_MAP_VA` changes mapping semantics (surface handle instead of CPU pointer); callers must branch behavior accordingly.

### `gstvadisplay.c`
- **Purpose:** Base `GstVaDisplay` object implementing VA display ownership, initialization, vendor/driver classification, and version parsing.
- **Important symbols/config:** properties `va-display` and `description`; private fields (`foreign`, `init`, implementation enum, parsed driver version); `gst_va_display_initialize`, `gst_va_display_check_version`.
- **Dependencies:** GObject, libva (`vaInitialize`, callbacks, vendor query), subclass hook `create_va_display`.
- **Integration role:** Shared display abstraction used by all allocators/utilities and platform-specific display subclasses.
- **Risks:** Vendor-string parsing is heuristic; unsupported drivers are rejected unless `GST_VA_ALL_DRIVERS` is set; foreign display assumes pre-initialized driver.
- **Study notes:** Initialization path differs for internally-created vs wrapped user display; disposal skips `vaTerminate` for foreign handles.

### `gstvadisplay.h`
- **Purpose:** Public base display type/API and implementation classification.
- **Important symbols/config:** `GstVaImplementation` enum, context type string `GST_VA_DISPLAY_HANDLE_CONTEXT_TYPE_STR`, caps feature `memory:VAMemory`, inline implementation checker macro/function.
- **Dependencies:** GStreamer core + VA forward declarations.
- **Integration role:** Shared type contracts for display discovery, context passing, and driver-specific branching.
- **Risks/study notes:** `GST_VA_DISPLAY_IS_IMPLEMENTATION` macro relies on enum token pasting; misuse of enum names can silently miscompile logic.

### `gstvadisplay_drm.c`
- **Purpose:** Linux DRM render-node subclass creating `VADisplay` from `/dev/dri/renderD*`.
- **Important symbols/config:** construct-only `path` property (default `/dev/dri/renderD128`), `create_va_display` override with `open` + `vaGetDisplayDRM`.
- **Dependencies:** libva-drm, POSIX file APIs, optional libdrm validation (`drmGetVersion`).
- **Integration role:** Default Linux display provider for VA elements when no context supplies a display.
- **Risks:** Device open failures, non-render-node rejection, fd ownership/lifetime on finalize.
- **Study notes:** Constructor immediately calls `gst_va_display_initialize`; failed init returns `NULL`.

### `gstvadisplay_drm.h`
- **Purpose:** Public type/new-function declarations for DRM display wrapper.
- **Important symbols/config:** `GstVaDisplayDrm` type macros and `gst_va_display_drm_new_from_path`.
- **Dependencies:** `gstva.h`, VA forward declarations.
- **Integration role:** API boundary for Linux-specific display creation.
- **Risks/study notes:** Minimal header; behavior details live in `.c` (path semantics, init failure rules).

### `gstvadisplay_win32.cpp`
- **Purpose:** Windows subclass creating `VADisplay` via Direct3D12/DXGI adapter LUID.
- **Important symbols/config:** construct-only properties (`path`, `adapter-luid`, `device-id`, `vendor-id`), `description` override, `gst_va_display_win32_new`.
- **Dependencies:** C++ + WRL/COM, DXGI, libva-win32 (`vaGetDisplayWin32`), GObject interop.
- **Integration role:** Windows platform display provider used by VA utilities when render path is adapter LUID string.
- **Risks:** LUID parse failures, adapter enumeration failure path returns `NULL`, init success plus extra profile/entrypoint validation required.
- **Study notes:** Includes explicit device capability sanity checks (`vaQueryConfigProfiles/Entrypoints`) before accepting display.

### `gstvadisplay_win32.h`
- **Purpose:** Public Win32 display type declaration and constructor API.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE` for `GstVaDisplayWin32`, `gst_va_display_win32_new(const gchar *adapter_luid)`.
- **Dependencies:** base display header + VA prelude/fwd.
- **Integration role:** Exposes Windows backend creation to VA users.
- **Risks/study notes:** Input is adapter LUID string, not filesystem path (despite generic “path” naming in some utilities).

### `gstvadisplay_wrapped.c`
- **Purpose:** Thin subclass wrapping externally-created `VADisplay` handles.
- **Important symbols/config:** `gst_va_display_wrapped_new(handle)`; no extra class behavior beyond base property usage.
- **Dependencies:** base `GstVaDisplay` and its `va-display` construct property behavior.
- **Integration role:** Allows apps/frameworks with own display management (X11/Wayland/etc.) to inject VA display into pipeline.
- **Risks:** Lifetime contract is external; provider must keep handle valid and avoid premature `vaTerminate`.
- **Study notes:** Uses base “foreign display” path, so termination is not owned by this wrapper.

### `gstvadisplay_wrapped.h`
- **Purpose:** Public declarations for wrapped-display type and constructor.
- **Important symbols/config:** type macros and `gst_va_display_wrapped_new(gpointer handle)`.
- **Dependencies:** `gstva.h`, VA forward declarations.
- **Integration role:** API surface for context/display handoff from external owners.
- **Risks/study notes:** Handle validity is runtime-only; compile-time type safety is limited (`gpointer`).

### `gstvapool.c`
- **Purpose:** `GstBufferPool` implementation specialized for VA allocators and DMABuf VA allocators.
- **Important symbols/config:** parses custom config fields (`usage-hint`, `use-derived`, `va-padding-*`), supports `GST_BUFFER_POOL_OPTION_VIDEO_META`, can force video meta when allocator-adjusted stride/offset differs.
- **Dependencies:** GStreamer buffer-pool/video-meta APIs, `gstvaallocator` APIs, video format helpers.
- **Integration role:** Runtime pool used by VA elements to preallocate/recycle buffers with correct VA surface semantics.
- **Risks:** Misconfigured caps/allocator type mismatch causes setup failure; crop/alignment metadata correctness is critical; stop/flush needed to avoid retained surfaces.
- **Study notes:** Startup behavior intentionally allocates fresh first (`starting` flag), then shifts to reuse path (`prepare_buffer` fallback to `setup_buffer`).

### `gstvapool.h`
- **Purpose:** Public API for VA buffer pool creation and VA-specific pool config helpers.
- **Important symbols/config:** `gst_va_pool_new(_with_config)`, `gst_buffer_pool_config_set_va_allocation_params`, `gst_buffer_pool_config_set_va_alignment`, `gst_va_pool_requires_video_meta`, `gst_va_pool_get_buffer_size`.
- **Dependencies:** GStreamer core/video + `gstva.h`.
- **Integration role:** Convenience API for VA plugins to configure pool behavior consistently.
- **Risks/study notes:** `use_derived` parameter only affects `GstVaAllocator` path; DMABuf allocator ignores it.

### `gstvasurfacecopy.c`
- **Purpose:** Opaque helper to copy VA surfaces with best available path.
- **Important symbols/config:** `GstVaSurfaceCopy` state (`display`, `info`, `has_copy`), `gst_va_surface_copy` with `vaCopy` fast path then image-based fallback.
- **Dependencies:** `vasurfaceimage` helpers, libva display attributes and copy APIs.
- **Integration role:** Reused by allocator copy implementations for efficient full-frame duplication.
- **Risks:** Fallback path maps/creates images and is slower; capability detection based on `VADisplayAttribCopy` availability.
- **Study notes:** Encapsulates copy strategy to avoid circular dependencies between allocators and lower-level VA helpers.

### `gstvasurfacecopy.h`
- **Purpose:** Public opaque API for surface-copy helper object.
- **Important symbols/config:** constructor/free/copy functions.
- **Dependencies:** `GstVaDisplay`, `GstVideoInfo`, `VASurfaceID`.
- **Integration role:** Small utility API consumed internally by VA memory code.
- **Risks/study notes:** Not marked `GST_VA_API`; seems intended mostly for internal library linkage.

### `gstvautils.c`
- **Purpose:** VA context negotiation/propagation utilities for GStreamer elements.
- **Important symbols/config:** query flow (`gst_va_context_query`), ensure/create display (`gst_va_ensure_element_data`), context handlers (`gst_va_handle_set_context`, `gst_va_handle_context_query`), context serialization (`gst_context_get/set_va_display`).
- **Dependencies:** GStreamer context/query/message APIs, platform display constructors (`drm`/`win32`), wrapped display.
- **Integration role:** Glue enabling multiple VA elements in a pipeline to share one display via `GstContext` and bus messages.
- **Risks:** Context acceptance filters by render device path/type; wrong path/type can reject otherwise valid displays; fallback creates local display potentially fragmenting sharing.
- **Study notes:** Implements canonical GStreamer context pattern: check existing -> query peers -> post NEED_CONTEXT -> fallback create -> post HAVE_CONTEXT.

### `gstvautils.h`
- **Purpose:** Public declarations for VA element/context utility helpers.
- **Important symbols/config:** ensure/query/set/get/propagate context helper prototypes.
- **Dependencies:** GStreamer core + VA base headers.
- **Integration role:** Used by VA plugins’ `set_context` and query handlers to standardize display sharing.
- **Risks/study notes:** Callers must pass persistent `display_ptr` storage and consistent `render_device_path`.

### `gstvavideoformat.c`
- **Purpose:** Mapping layer between GStreamer video formats, VA fourcc/rt-format/image format, and DRM fourcc.
- **Important symbols/config:** static `format_map`, `rgb32_format_map`, conversion helpers (`gst_va_*_from_*`), DMA-DRM info conversion, runtime map fix (`gst_va_video_format_fix_map` via `GOnce`).
- **Dependencies:** GStreamer video/DMA-DRM helpers, VA image format definitions.
- **Integration role:** Foundational conversion utility used by allocators/surface helpers when creating, exporting, importing, and mapping surfaces.
- **Risks:** Mapping tables are partial and driver-sensitive; RGB32 ambiguity requires runtime correction from driver-provided formats; unsupported formats return unknown/0 and must be handled.
- **Study notes:** Distinguishes VA fourcc vs DRM fourcc intentionally; this is crucial for I420-like cases where codes differ.

### `gstvavideoformat.h`
- **Purpose:** Public declarations for VA/video format conversion helpers.
- **Important symbols/config:** conversion APIs, `gst_va_dma_drm_info_to_video_info`, runtime fix-map entry, fallback `DRM_FORMAT_*` defines when libdrm headers absent.
- **Dependencies:** GStreamer video + VA headers; optional libdrm macros.
- **Integration role:** Shared API for format negotiation in VA components.
- **Risks/study notes:** Fallback DRM constants are minimal placeholders; behavior depends on real kernel/user-space DRM support at runtime.

### `meson.build`
- **Purpose:** Build system definition for `gstva` library sources, platform splits, dependencies, GIR generation, install/export rules.
- **Important symbols/config:** host gating (`linux/windows` only), feature options (`va`, `msdk`, `qsv`), libva version requirements (`>=1.12`, Win32 `>=1.18`), platform deps (`libva-drm`/`libva-win32`, `dxgi`), unstable API compile flags.
- **Dependencies:** Meson + GStreamer deps (`gst`, `gstbase`, `gstvideo`, `gstallocators`), libva stacks, optional libdrm.
- **Integration role:** Determines whether VA sublibrary is built, which backends are included, and how downstream projects consume it via pkg-config and Meson override dependency.
- **Risks:** Silent `subdir_done()` exits can disable VA support depending on options/deps; platform dependency mismatch can drop backend unexpectedly.
- **Study notes:** Enum type generation from `gstva.h` (`gnome.mkenums_simple`) feeds public API (`va-enumtypes`).

### `va-prelude.h`
- **Purpose:** Export/import macro prelude for VA library symbols.
- **Important symbols/config:** `GST_VA_API` resolves to `GST_API_EXPORT` when `BUILDING_GST_VA`, else `GST_API_IMPORT`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Ensures proper symbol visibility for shared library boundaries.
- **Risks/study notes:** Incorrect `BUILDING_GST_VA` definition causes symbol visibility/link issues.

### `va_fwd.h`
- **Purpose:** Forward declarations for VA display-related structs to reduce include coupling.
- **Important symbols/config:** forward declares `GstVaDisplay`, `GstVaDisplayDrm`, `GstVaDisplayWrapped` and class types.
- **Dependencies:** GStreamer headers for `G_BEGIN_DECLS`.
- **Integration role:** Lightweight type exposure used by headers to avoid recursive includes.
- **Risks/study notes:** Win32 display type is not forward-declared here; its header uses `G_DECLARE_FINAL_TYPE` directly.

### `vasurfaceimage.c`
- **Purpose:** Low-level libva wrapper utilities for surface/image lifecycle, mapping, sync/status, copy, export/import setup, and usage-hint selection.
- **Important symbols/config:** `va_create_surfaces`, `va_export_surface_to_dmabuf`, `va_ensure_image`, `va_map_buffer` (uses `vaMapBuffer2` on VA >=1.21), `va_copy_surface`, `va_get_surface_usage_hint`.
- **Dependencies:** `GstVaDisplay`, `gstvavideoformat`, libva/libva-drmcommon APIs.
- **Integration role:** Shared internal substrate used by allocators and copy helpers; centralizes VA error handling and driver workarounds.
- **Risks:** Driver-specific hacks (i965 RGB tiling disable, modifier-attribute retry path), status polling assumptions, and API-version branches can alter behavior across systems.
- **Study notes:** Modifier fallback logic removes `VASurfaceAttribDRMFormatModifiers` if unsupported and linear requested, which affects negotiated memory layout.

### `vasurfaceimage.h`
- **Purpose:** Header for low-level VA surface/image helper APIs.
- **Important symbols/config:** declarations for create/destroy/export/sync/check/copy/map helpers; some functions exported via `GST_VA_API`.
- **Dependencies:** `gstva.h`, `gst/video`, libva + `va_drmcommon`.
- **Integration role:** Internal/shared utility contract consumed by allocator and copy modules.
- **Risks/study notes:** Mix of exported and non-exported symbols suggests partial public exposure; consumers should prefer higher-level allocator APIs unless they need raw VA helpers.

