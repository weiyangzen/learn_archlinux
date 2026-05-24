# Research: sources/desktop/mutter/src/backends/native/meta-pointer-constraint-native.c

Source group: `group-011634-4dd150036532`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/backends/native/meta-monitor-manager-native.h`
- **Purpose:** Declares native monitor-manager subtype (`MetaMonitorManagerNative`) for KMS/DRM backends.
- **Important symbols/config:** `meta_monitor_manager_native_pause()/resume()` for lifecycle transitions; gamma cache API (`get_cached_crtc_gamma`, `update_cached_crtc_gamma`) keyed by `MetaCrtcKms*`.
- **Dependencies:** DRM headers (`xf86drm.h`, `xf86drmMode.h`), monitor manager private API, KMS CRTC types.
- **Integration role:** Bridges monitor management with low-level native CRTC/gamma handling; likely used during suspend/resume and color pipeline updates.
- **Risks:** Gamma cache staleness or mismatch if CRTC identity/lifetime changes and cache invalidation is incomplete.
- **Study notes:** Pair this with implementation and call sites in CRTC/mode-setting flows to understand when cache is authoritative.

## FILE: `sources/desktop/mutter/src/backends/native/meta-onscreen-native.c`
- **Purpose:** Core native onscreen presentation path: swap, direct scanout, KMS update submission, frame lifecycle, and multi-GPU copy handling.
- **Important symbols/config:**  
  - `MAX_DAMAGE_RECTANGLES`, `MAX_SECONDARY_GPU_BUFFER_AGE`.  
  - `MetaOnscreenNativeSecondaryGpuState` (copy buffers, damage history, import status).  
  - `KmsProperty` tracking (`gamma_lut`, `privacy_screen`) with `invalidated` + `target_frame_counter`.  
  - Env toggles: `MUTTER_DEBUG_FORCE_RENDER_SOURCE`, `MUTTER_DEBUG_USE_KMS_MODIFIERS`.
- **Dependencies:** Cogl/Clutter frame APIs, Meta KMS update/pageflip listeners, DRM buffer types (GBM/dumb/import), EGL helpers, renderer-native GPU data/modes.
- **Integration role:** Central “render-to-KMS” glue for native backend; coordinates compositor output frame completion, timing flags, mode-set deferrals, VRR toggles, and power-save behavior.
- **Risks:**  
  - Complex async state (`next_frame`, `posted_frame`, `presented_frame`, `superseded_frame`) is race-prone.  
  - Multi-GPU fallback matrix (zero-copy -> primary GPU copy -> CPU copy) can silently degrade performance.  
  - Driver-specific branches (NVIDIA, sync-fd paths, EGL streams) increase edge-case surface.  
  - Property invalidation relies on frame counters; missed/late flips can leave stale KMS properties.
- **Study notes:** Trace end-to-end path: `swap_buffers_with_damage` -> `assign_next_frame` -> `maybe_post_next_frame` -> KMS feedback/pageflip callbacks; then separately trace secondary-GPU `acquire_front_buffer()` fallback logic.

## FILE: `sources/desktop/mutter/src/backends/native/meta-onscreen-native.h`
- **Purpose:** Public/native API surface for `MetaOnscreenNative`.
- **Important symbols/config:** Frame hooks (`prepare_frame`, `before_redraw`, `finish_frame`), scanout compatibility test, swap discard, VRR allow flag, invalidate/detach, constructor and `get_crtc`.
- **Dependencies:** `CoglOnscreenEgl`, `ClutterFrame`, native backend forward types.
- **Integration role:** Entry points used by renderer/stage flow to drive frame lifecycle and output-specific behavior.
- **Risks:** API sequencing matters (`set_view`, invalidate, finish/swap); misuse can desync frame state.
- **Study notes:** Match each header method to implementation state changes in `meta-onscreen-native.c`.

## FILE: `sources/desktop/mutter/src/backends/native/meta-output-kms.c`
- **Purpose:** Builds/maintains physical KMS output objects from connector state and capabilities.
- **Important symbols/config:**  
  - `meta_output_kms_new()` populates `MetaOutputInfo` from `MetaKmsConnectorState`.  
  - Mode pipeline: `init_output_modes`, optional VRR variants, fallback/common modes insertion, sorting (`compare_modes`).  
  - Capability mapping: VRR, underscan, max_bpc, colorspace/HDR metadata support, privacy screen, RGB range.
- **Dependencies:** KMS connector/crtc/mode APIs, EDID parsing, color manager/device, backlight sysfs/ref-white.
- **Integration role:** Authoritative source for per-output capabilities and possible CRTC bindings used by monitor config + presentation stack.
- **Risks:**  
  - Mode inflation (fixed + variable + fallback) can complicate selection heuristics.  
  - VRR disabled if any possible CRTC lacks support (conservative but potentially surprising).  
  - HDR backlight path forces ref-white fallback due to missing KMS backlight capability signaling.
- **Study notes:** Follow `MetaOutputInfo` fields from here into monitor selection/policy code to see which properties are hard constraints vs preferences.

## FILE: `sources/desktop/mutter/src/backends/native/meta-output-kms.h`
- **Purpose:** `MetaOutputKms` type/API declaration.
- **Important symbols/config:** clone check (`meta_output_kms_can_clone`), connector accessors, reverse lookup via qdata, constructor.
- **Dependencies:** `MetaOutputNative`, `MetaGpuKms`, KMS connector types.
- **Integration role:** Typed wrapper allowing monitor manager and renderer code to access connector-specific data from generic outputs.
- **Risks:** qdata mapping lifecycle must be maintained (`meta_unlink_kms_connector`) to avoid stale backreferences.
- **Study notes:** Inspect hotplug/disconnect paths to confirm unlink is always called.

## FILE: `sources/desktop/mutter/src/backends/native/meta-output-native.c`
- **Purpose:** Abstract base for native outputs; exposes virtual `read_edid`.
- **Important symbols/config:** `meta_output_native_read_edid()` dispatches to subclass vfunc.
- **Dependencies:** GObject abstract type over `MetaOutput`.
- **Integration role:** Shared polymorphic layer for KMS and virtual outputs.
- **Risks:** No fallback behavior if subclass does not implement `read_edid`.
- **Study notes:** Confirm all concrete subclasses either provide EDID or safely return `NULL`.

## FILE: `sources/desktop/mutter/src/backends/native/meta-output-native.h`
- **Purpose:** Declares `MetaOutputNative` derivable type and `read_edid` vfunc.
- **Important symbols/config:** `MetaOutputNativeClass::read_edid`.
- **Dependencies:** `MetaOutput`.
- **Integration role:** Contract point for backend-specific output implementations.
- **Risks:** vfunc contract is minimal; caller assumptions about non-NULL EDID must be guarded.
- **Study notes:** Track consumers of `meta_output_native_read_edid` for null-handling behavior.

## FILE: `sources/desktop/mutter/src/backends/native/meta-output-virtual.c`
- **Purpose:** Implements virtual output objects (for virtual monitors).
- **Important symbols/config:** `meta_output_virtual_new()` builds `MetaOutputInfo`, sets `is_virtual=TRUE`, assigns one possible CRTC and provided mode list; ID uses high-bit marker `META_OUTPUT_VIRTUAL_ID_BIT`.
- **Dependencies:** virtual CRTC/mode types, virtual monitor info.
- **Integration role:** Lets compositor represent synthetic displays using same output abstraction.
- **Risks:** Assumes non-empty `modes` (sets preferred to `modes[0]`).
- **Study notes:** Check virtual monitor creation code guarantees at least one mode and valid string fields.

## FILE: `sources/desktop/mutter/src/backends/native/meta-output-virtual.h`
- **Purpose:** Declares virtual output type/constructor.
- **Important symbols/config:** `meta_output_virtual_new(...)`.
- **Dependencies:** native backend types + `MetaOutputNative`.
- **Integration role:** Factory surface for virtual display stack.
- **Risks:** Constructor inputs are trusted; validation likely external.
- **Study notes:** See caller-side validation for `MetaVirtualMonitorInfo` and mode list ownership.

## FILE: `sources/desktop/mutter/src/backends/native/meta-pointer-constraint-native.c`
- **Purpose:** Native implementation of pointer confinement/clamping inside arbitrary region geometry.
- **Important symbols/config:**  
  - Converts region rectangles to outline borders (`region_to_outline`) via band-merging to remove overlapping edges.  
  - Motion clamping loop: detect motion directions -> find closest blocking border intersection -> clamp (`clamp_to_border`).  
  - `min_edge_distance` and Wayland fixed-point epsilon handling avoid rounding escaping constraints.
- **Dependencies:** Clutter seat pointer APIs, Wayland fixed conversions, `MetaBorder` geometry helpers, `MtkRegion`.
- **Integration role:** Enforces pointer constraints for locked/confined pointer protocols in native backend.
- **Risks:** Geometry-heavy logic is sensitive to off-by-one and float/fixed conversions; complex regions can be expensive due to per-event outline rebuild.
- **Study notes:** Good candidate for targeted tests on degenerate/adjacent rectangles and high-frequency motion paths.

## FILE: `sources/desktop/mutter/src/backends/native/meta-pointer-constraint-native.h`
- **Purpose:** Declares native pointer constraint implementation type and constructor.
- **Important symbols/config:** `meta_pointer_constraint_impl_native_new(...)` with region, origin, and `min_edge_distance`.
- **Dependencies:** `MetaPointerConstraintImpl`, Clutter seat, `MtkRegion`.
- **Integration role:** Factory used by input backend when installing pointer constraints.
- **Risks:** Constructor doesn’t validate region semantics; callers must provide sane coordinates.
- **Study notes:** Verify ownership/copy semantics of region and lifetime of seat/constraint.

## FILE: `sources/desktop/mutter/src/backends/native/meta-render-device-egl-stream.c`
- **Purpose:** Render-device backend using EGLDevice/EGLStream (notably NVIDIA-style paths).
- **Important symbols/config:**  
  - `find_egl_device()` matches EGLDevice to DRM node path.  
  - `create_egl_display()` requires stream/output extensions (`EGL_KHR_stream`, `EGL_EXT_output_drm`, etc.).  
  - Inhibits KMS kernel thread during lifetime (`meta_kms_inhibit_kernel_thread`).
- **Dependencies:** backend EGL wrapper, device-file abstraction, native KMS backend.
- **Integration role:** Alternate render-device implementation used when GBM path is unsuitable/unsupported.
- **Risks:** Strong extension dependency; failure mode is backend init failure. Kernel-thread inhibition must always be undone in finalize.
- **Study notes:** Correlate with renderer mode selection logic to see when EGLStream is chosen over GBM.

## FILE: `sources/desktop/mutter/src/backends/native/meta-render-device-egl-stream.h`
- **Purpose:** Declares `MetaRenderDeviceEglStream` type and constructor.
- **Important symbols/config:** `meta_render_device_egl_stream_new(...)`.
- **Dependencies:** `MetaRenderDevice` private base.
- **Integration role:** Construction entry for EGLStream render path.
- **Risks:** Constructor errors reflect extension/device matching issues; callers should surface actionable diagnostics.
- **Study notes:** Review where constructor is attempted and fallback policy afterward.

## FILE: `sources/desktop/mutter/src/backends/native/meta-render-device-gbm.c`
- **Purpose:** GBM-backed render-device implementation with DMA-BUF allocation/import/modifier queries.
- **Important symbols/config:**  
  - `gbm_create_device` init.  
  - `import_dma_buf` supports GBM-backed buffers via `MetaDrmBufferImport`.  
  - `query_drm_modifiers` via `EGL_EXT_image_dma_buf_import_modifiers`, optional filtering (`single-plane`, `not external-only`).  
  - DMA-BUF allocation with/without modifiers (`gbm_bo_create_with_modifiers2` / `gbm_bo_create`).
- **Dependencies:** GBM, EGL extension queries, DRM buffer abstractions.
- **Integration role:** Primary hardware render path for KMS compositing and cross-GPU buffer handling.
- **Risks:** Modifier filtering can return empty sets; error handling must avoid silently dropping to incompatible formats.
- **Study notes:** Compare modifier filters used here vs callers in onscreen/renderer to understand performance vs compatibility tradeoffs.

## FILE: `sources/desktop/mutter/src/backends/native/meta-render-device-gbm.h`
- **Purpose:** Declares GBM render-device type/API.
- **Important symbols/config:** constructor and `meta_render_device_gbm_get_gbm_device`.
- **Dependencies:** render-device base.
- **Integration role:** Exposes native GBM handle to higher-level native renderer components.
- **Risks:** Raw `gbm_device*` exposure requires careful lifetime discipline.
- **Study notes:** Track consumers of `get_gbm_device()` for lifetime and thread assumptions.

## FILE: `sources/desktop/mutter/src/backends/native/meta-render-device-private.h`
- **Purpose:** Internal class vtable for render-device subclasses.
- **Important symbols/config:** virtuals `create_egl_display`, `allocate_dma_buf`, `import_dma_buf`, `query_drm_modifiers`.
- **Dependencies:** EGL, device-pool, DRM buffer types, public render-device API.
- **Integration role:** Defines extensibility contract implemented by GBM/EGLStream/surfaceless backends.
- **Risks:** Partial implementations are allowed; callers must handle `NOT_SUPPORTED` error paths.
- **Study notes:** Cross-check all public wrappers in `meta-render-device.c` for consistent fallback/error behavior.

## FILE: `sources/desktop/mutter/src/backends/native/meta-render-device-surfaceless.c`
- **Purpose:** Surfaceless EGL render-device variant (device-less EGL platform).
- **Important symbols/config:** requires `EGL_MESA_platform_surfaceless`, creates/initializes EGLDisplay with `EGL_PLATFORM_SURFACELESS_MESA`.
- **Dependencies:** backend EGL wrapper.
- **Integration role:** Non-KMS render context path, likely for contexts where no scanout device is needed.
- **Risks:** Platform extension is mandatory; no DMA-BUF-specific hooks here.
- **Study notes:** Determine where this mode is selected and what features are intentionally unavailable.

## FILE: `sources/desktop/mutter/src/backends/native/meta-render-device-surfaceless.h`
- **Purpose:** Declares surfaceless render-device type and constructor.
- **Important symbols/config:** `meta_render_device_surfaceless_new(...)`.
- **Dependencies:** render-device private base.
- **Integration role:** Factory entry for surfaceless backend.
- **Risks:** Caller must tolerate limited capabilities vs GBM/EGLStream.
- **Study notes:** Inspect capability checks that gate advanced paths when using this backend.

## FILE: `sources/desktop/mutter/src/backends/native/meta-render-device.c`
- **Purpose:** Abstract render-device base: lifecycle, EGL initialization, capability wrappers, dumb-buffer allocation.
- **Important symbols/config:**  
  - Construct-only properties: `backend`, `device-file`.  
  - `init_egl()` + subclass `create_egl_display()`.  
  - Hardware acceleration detection by temporary ES2 context and `GL_RENDERER` string blacklist (`llvmpipe`, `softpipe`, `swrast`).  
  - Public wrappers dispatching to subclass virtuals with explicit `GError` on unsupported operations.
- **Dependencies:** backend EGL, DRM dumb buffer backend, GInitable.
- **Integration role:** Shared foundation for all render-device subclasses; central place for EGLDisplay ownership and device-file ref management.
- **Risks:** Renderer-string heuristic may misclassify unusual drivers; EGL creation failures are logged and non-fatal to object init.
- **Study notes:** Check callers for assumptions that `egl_display != EGL_NO_DISPLAY` always holds.

## FILE: `sources/desktop/mutter/src/backends/native/meta-render-device.h`
- **Purpose:** Public API for render-device abstraction.
- **Important symbols/config:** getters (`backend`, `egl_display`, `name`, `device_file`, hw acceleration), DMA-BUF query/allocate/import, dumb-buffer allocate.
- **Dependencies:** backend/native type forwards.
- **Integration role:** Common interface consumed by renderer/onscreen code independent of concrete backend.
- **Risks:** API users must handle runtime `GError` for unsupported subclass operations.
- **Study notes:** Map which call sites rely on optional ops (`query_drm_modifiers`, `import_dma_buf`) and their fallback logic.

## FILE: `sources/desktop/mutter/src/backends/native/meta-renderer-native-gles3.c`
- **Purpose:** GLES3 helper for cross-GPU shared buffer copy/blit between EGLImages.
- **Important symbols/config:**  
  - Per-EGLContext cached `ContextData` (modifier support map + shader program).  
  - `can_blit_buffer()` checks modifier support and external-only flags; prefers fast `glBlitFramebuffer` when possible.  
  - Fallback `paint_egl_image()` path uses `GL_TEXTURE_EXTERNAL_OES` shader rendering per damage region.
- **Dependencies:** GLES3 + EGL image extensions, DRM fourcc/modifiers, Meta EGL/GLES wrappers, regions.
- **Integration role:** Used by onscreen secondary-GPU copy mode (`META_SHARED_FRAMEBUFFER_COPY_MODE_SECONDARY_GPU`) to copy primary GPU output efficiently.
- **Risks:**  
  - Extension/driver behavior variability around modifiers and external textures.  
  - Shader path complexity and per-rect vertex generation can hurt performance for fragmented damage.  
  - Minimal explicit GL error propagation (function returns TRUE unless earlier setup failed elsewhere).
- **Study notes:** Investigate call-site error handling expectations and whether GL error checks are intentionally lightweight for perf.

## FILE: `sources/desktop/mutter/src/backends/native/meta-renderer-native-gles3.h`
- **Purpose:** Declares GLES3 shared-buffer blit API and context cleanup helper.
- **Important symbols/config:** `meta_renderer_native_gles3_blit_shared_bo(...)`, `meta_renderer_native_gles3_forget_context(...)`.
- **Dependencies:** EGL, `MetaGles3`, GBM BO, regions.
- **Integration role:** Narrow utility interface consumed by native onscreen multi-GPU copy path.
- **Risks:** API assumes valid current EGL context/display setup by caller.
- **Study notes:** Verify all callers ensure context binding/sync-fd handling before invoking blit.

## FILE: `sources/desktop/mutter/src/backends/native/meta-renderer-native-private.h`
- **Purpose:** Internal renderer-native structures and helper prototypes.
- **Important symbols/config:**  
  - `MetaSharedFramebufferCopyMode` enum (`ZERO`, `SECONDARY_GPU`, `PRIMARY`).  
  - `MetaRendererNativeGpuData` with mode, render device, GPU handle, and secondary-copy capabilities (`is_nvidia`, modifier support, secondary EGL context).
- **Dependencies:** render-device, KMS updates, GLES3, backend native types.
- **Integration role:** Shared state contract used heavily by `meta-onscreen-native.c` for presentation/copy/mode-set behavior.
- **Risks:** Mutable copy-mode fallback (`ZERO` -> `PRIMARY`) means runtime behavior can drift from initial policy; debugging requires tracking this struct state.
- **Study notes:** Read together with renderer-native implementation where GPU data is initialized and copy mode policy is chosen.

