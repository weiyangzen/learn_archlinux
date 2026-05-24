# Research: sources/desktop/mutter/src/backends/native/meta-backend-native-private.h

Source group: `group-011630-7d8e4bf85f8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: sources/desktop/mutter/src/backends/native/gen-default-modes.py
- **Purpose:** Build-time generator for C arrays of default DRM mode timings (landscape + portrait) from `cvt` modelines.
- **Key symbols/config:** `common_resolutions`, `common_refresh_rates`, `drm_mode_info_from_modeline()`, `portrait_drm_mode_info_from_modeline()`, reduced-blanking path for refresh rates divisible by 60.
- **Dependencies:** External `cvt` binary, Python stdlib (`os`, `sys`, `re`).
- **Integration role:** Produces static `drmModeModeInfo` entries consumed by native display/KMS code when EDID/mode probing is insufficient.
- **Risks/study notes:** Fragile parsing of `cvt` output format; assumes `cvt` exists in PATH; shelling out repeatedly is slow but acceptable for generation scripts.

## FILE: sources/desktop/mutter/src/backends/native/meta-backend-native-private.h
- **Purpose:** Private declarations for `MetaBackendNative` internals.
- **Key symbols/config:** `_MetaBackendNativeClass`, `meta_backend_native_get_device_pool()`, `meta_backend_native_get_render_device()`.
- **Dependencies:** Native backend headers and barrier support types.
- **Integration role:** Exposes private hooks used across native backend modules.
- **Risks/study notes:** Private API surface should stay synchronized with `meta-backend-native.c`.

## FILE: sources/desktop/mutter/src/backends/native/meta-backend-native-types.h
- **Purpose:** Forward declarations and enums for native backend subsystem types.
- **Key symbols/config:** Opaque structs (`MetaDevicePool`, `MetaGpuKms`, `MetaRenderDevice`, etc.), `MetaSeatNativeFlag`, `MetaBackendNativeMode`.
- **Dependencies:** None beyond core C headers in consumers.
- **Integration role:** Breaks include cycles and centralizes mode/flag constants.
- **Risks/study notes:** `MetaBackendNativeMode` is an enum, not a bitmask; code using bitwise checks needs scrutiny.

## FILE: sources/desktop/mutter/src/backends/native/meta-backend-native.c
- **Purpose:** Main native backend implementation (KMS/DRM + libinput seat orchestration).
- **Key symbols/config:** `MetaBackendNativePrivate`, mode-dependent seat/launcher/GPU init, `create_render_device()`, udev hotplug (`on_udev_device_added`), pause/resume lifecycle, startup render-device cache.
- **Dependencies:** GLib/GObject, Clutter, Meta KMS/udev/renderer/seat/monitor managers, optional EGL stream path.
- **Integration role:** Central coordinator connecting launcher/session control, GPU discovery, monitor management, input seat creation, render device selection, and DRM lease manager.
- **Risks/study notes:** Complex mode branching (`DEFAULT/HEADLESS/TEST_*`), environment-variable behavior (`MUTTER_DEBUG_FORCE_EGL_STREAM`, `RUNNING_UNDER_RR`), and mixed fallback paths can cause subtle init differences.

## FILE: sources/desktop/mutter/src/backends/native/meta-backend-native.h
- **Purpose:** Public/test-visible interface for `MetaBackendNative`.
- **Key symbols/config:** type declaration, seat constants (`META_BACKEND_HEADLESS_INPUT_SEAT`, `META_BACKEND_TEST_INPUT_SEAT`), accessors (`get_kms`, `get_drm_lease_manager`), `activate_vt`.
- **Dependencies:** backend/core/native type headers.
- **Integration role:** Entry points for other backend modules and tests.
- **Risks/study notes:** Public API is minimal; most logic remains private.

## FILE: sources/desktop/mutter/src/backends/native/meta-barrier-native.c
- **Purpose:** Native pointer barrier engine and state machine.
- **Key symbols/config:** `MetaBarrierState`, hit/hold/release transitions, nearest-intersection selection, sticky barriers, asynchronous signal emission via idle source.
- **Dependencies:** barrier/border math helpers, seat-native barrier manager, GLib hash tables/mutex/main context.
- **Integration role:** Enforces pointer constraints at input-processing level and emits hit/left events to higher layers.
- **Risks/study notes:** Stateful interaction is timing/order-sensitive; thread safety relies on manager mutex while events emit asynchronously on captured main context.

## FILE: sources/desktop/mutter/src/backends/native/meta-barrier-native.h
- **Purpose:** Declarations for native barrier implementation and manager processing hook.
- **Key symbols/config:** `MetaBarrierImplNative`, `MetaBarrierManagerNative`, `meta_barrier_manager_native_process_in_impl`.
- **Dependencies:** `meta-barrier-private.h`.
- **Integration role:** Bridge between seat/input implementation and barrier logic.
- **Risks/study notes:** Process function mutates input coordinates in-place; callers must honor that contract.

## FILE: sources/desktop/mutter/src/backends/native/meta-bezier.c
- **Purpose:** Fixed-point cubic Bezier sampling/lookup utility for normalized curves.
- **Key symbols/config:** fixed-point macros (`CBZ_T_*`), pre-sampling cache (`points`), `meta_bezier_init()`, `meta_bezier_lookup()`, custom `sqrti` fallback.
- **Dependencies:** GLib; optional SSE2 path.
- **Integration role:** Reusable easing/curve primitive used by higher-level animation/spline code.
- **Risks/study notes:** Arithmetic overflow constraints are documented; interpolation in `meta_bezier_lookup()` uses `pos - (int)pos`, worth verifying for precision correctness.

## FILE: sources/desktop/mutter/src/backends/native/meta-bezier.h
- **Purpose:** Public API for Bezier lifecycle and lookup.
- **Key symbols/config:** `meta_bezier_new/free/init/lookup`, autoptr cleanup macro.
- **Dependencies:** GLib, project export macros.
- **Integration role:** Stable interface for modules needing Bezier evaluation.
- **Risks/study notes:** Caller must pick precision carefully (memory/perf vs accuracy).

## FILE: sources/desktop/mutter/src/backends/native/meta-clutter-backend-native.c
- **Purpose:** Clutter backend implementation used by native Meta backend.
- **Key symbols/config:** renderer/stage creation, seat forwarding, sprite management (pointer/stylus/touch), key focus and cursor retrieval, disposal guards.
- **Dependencies:** Clutter, Meta backend/renderer/seat/stage/sprite modules.
- **Integration role:** Adapts Meta backend services into Clutter backend vfuncs for rendering and input sprites.
- **Risks/study notes:** Sprite lifetime and hash-table ownership are central; dispose flag prevents use-after-dispose paths.

## FILE: sources/desktop/mutter/src/backends/native/meta-clutter-backend-native.h
- **Purpose:** Type/API declaration for native Clutter backend.
- **Key symbols/config:** `MetaClutterBackendNative`, constructor `meta_clutter_backend_native_new`.
- **Dependencies:** GObject, Clutter, backend type headers.
- **Integration role:** Instantiated by `MetaBackendNative` during backend setup.
- **Risks/study notes:** Thin header; behavior lives in `.c`.

## FILE: sources/desktop/mutter/src/backends/native/meta-crtc-kms.c
- **Purpose:** KMS-backed `MetaCrtcNative` implementation (mode, planes, gamma, leasing).
- **Key symbols/config:** plane assignment (`find_unassigned_plane`), gamma cache/signaling (`gamma-lut-changed`), CRTC-mode update packaging (`meta_crtc_kms_set_mode`), quark mapping between `MetaKmsCrtc` and `MetaCrtcKms`.
- **Dependencies:** KMS device/plane/mode/update APIs, monitor manager native cache, renderer view scheduling.
- **Integration role:** Core bridge between abstract CRTC model and concrete DRM/KMS CRTC/plane operations.
- **Risks/study notes:** Plane assignment can fail under contention; gamma handling depends on monitor-manager cache consistency.

## FILE: sources/desktop/mutter/src/backends/native/meta-crtc-kms.h
- **Purpose:** Public/test-visible API for KMS CRTC wrapper.
- **Key symbols/config:** assigned plane getters/setters, `set_mode`, `get_kms_crtc`, gamma peek, constructor/from-kms lookup.
- **Dependencies:** drm headers, KMS/native types.
- **Integration role:** Used by renderer, cursor, and monitor configuration code.
- **Risks/study notes:** Consumers must treat assigned planes as configuration-time state.

## FILE: sources/desktop/mutter/src/backends/native/meta-crtc-mode-kms.c
- **Purpose:** Wrap `MetaKmsMode` into generic `MetaCrtcMode` object.
- **Key symbols/config:** `meta_crtc_mode_kms_new`, mode info population (resolution, flags, refresh, vblank, pixel clock).
- **Dependencies:** DRM mode structs, KMS utility calculations.
- **Integration role:** Standardizes low-level DRM modes for higher-level monitor logic.
- **Risks/study notes:** Accuracy depends on helper calculations for refresh/vblank.

## FILE: sources/desktop/mutter/src/backends/native/meta-crtc-mode-kms.h
- **Purpose:** Type/API declaration for KMS CRTC mode wrapper.
- **Key symbols/config:** `meta_crtc_mode_kms_get_kms_mode`, constructor.
- **Dependencies:** DRM headers, CRTC mode base types.
- **Integration role:** Exposes underlying KMS mode when needed by low-level code.
- **Risks/study notes:** Minimal wrapper; identity mapping concerns are in `.c`.

## FILE: sources/desktop/mutter/src/backends/native/meta-crtc-mode-virtual.c
- **Purpose:** Virtual monitor mode implementation.
- **Key symbols/config:** `META_CRTC_MODE_VIRTUAL_ID_BIT` high-bit tagging, constructor from `MetaVirtualModeInfo`.
- **Dependencies:** virtual monitor info types.
- **Integration role:** Represents synthetic modes in virtual/headless/test paths.
- **Risks/study notes:** ID-space partitioning via top bit must stay consistent project-wide.

## FILE: sources/desktop/mutter/src/backends/native/meta-crtc-mode-virtual.h
- **Purpose:** Declaration for virtual CRTC mode type/constructor.
- **Key symbols/config:** `meta_crtc_mode_virtual_new`.
- **Dependencies:** backend/crtc mode base headers.
- **Integration role:** Used where virtual outputs are created.
- **Risks/study notes:** Thin interface.

## FILE: sources/desktop/mutter/src/backends/native/meta-crtc-native.c
- **Purpose:** Abstract native CRTC base class with virtual dispatch wrappers.
- **Key symbols/config:** wrappers for transform handling, HW cursor support, deadline evasion.
- **Dependencies:** base CRTC class.
- **Integration role:** Shared polymorphic contract for KMS and virtual CRTC implementations.
- **Risks/study notes:** Subclasses must implement class vfuncs correctly.

## FILE: sources/desktop/mutter/src/backends/native/meta-crtc-native.h
- **Purpose:** Class definition for native CRTC abstraction.
- **Key symbols/config:** `MetaCrtcNativeClass` vfuncs (`is_transform_handled`, `is_hw_cursor_supported`, `get_deadline_evasion`).
- **Dependencies:** base CRTC headers.
- **Integration role:** Enables backend-agnostic CRTC behavior queries.
- **Risks/study notes:** API assumes non-NULL vfuncs in concrete classes.

## FILE: sources/desktop/mutter/src/backends/native/meta-crtc-virtual.c
- **Purpose:** Virtual CRTC concrete class.
- **Key symbols/config:** top-bit ID tagging, minimal gamma behavior (none), only normal transform supported, HW cursor advertised as supported.
- **Dependencies:** `MetaCrtcNative`.
- **Integration role:** CRTC counterpart for virtual monitor pipeline.
- **Risks/study notes:** `set_gamma_lut` warns if called; callers should gate gamma operations for virtual CRTCs.

## FILE: sources/desktop/mutter/src/backends/native/meta-crtc-virtual.h
- **Purpose:** Declaration for virtual CRTC type and constructor.
- **Key symbols/config:** `meta_crtc_virtual_new`.
- **Dependencies:** native CRTC base.
- **Integration role:** Instantiation helper for virtual display paths.
- **Risks/study notes:** Thin API.

## FILE: sources/desktop/mutter/src/backends/native/meta-cursor-renderer-native.c
- **Purpose:** Native cursor renderer with HW cursor acceleration and GL fallback.
- **Key symbols/config:** per-view `CursorStageView` state, per-GPU format/size capabilities, cursor realization from Xcursor/Wayland buffers, scaling/color-transform preprocessing, KMS cursor manager updates, animation scheduling.
- **Dependencies:** KMS, GBM, DRM buffers (dumb/gbm), renderer/view/monitor state, Wayland/Xcursor cursor types, input-thread tasks.
- **Integration role:** Decides per-CRTC HW-vs-SW cursor path, uploads cursor buffers, tracks pointer position, and synchronizes with frame/render lifecycle.
- **Risks/study notes:** Highly cross-cutting and failure-prone (format mismatch, size hints, import/open failures); fallback behavior and environment flags (`MUTTER_DEBUG_DISABLE_HW_CURSORS`) are important for debugging.

## FILE: sources/desktop/mutter/src/backends/native/meta-cursor-renderer-native.h
- **Purpose:** Declaration for native cursor renderer and frame hook.
- **Key symbols/config:** `meta_cursor_renderer_native_prepare_frame`, constructor.
- **Dependencies:** cursor renderer base, backend/native types.
- **Integration role:** API used by renderer pipeline to emit cursor painted events and create renderer instance.
- **Risks/study notes:** Implementation complexity is fully in `.c`.

## FILE: sources/desktop/mutter/src/backends/native/meta-device-pool-private.h
- **Purpose:** Private type declaration and constructor for device pool.
- **Key symbols/config:** `META_TYPE_DEVICE_POOL`, `meta_device_pool_new`.
- **Dependencies:** native type and public device-pool header.
- **Integration role:** Internal lifecycle construction from backend-native.
- **Risks/study notes:** Keep private/public header contracts aligned.

## FILE: sources/desktop/mutter/src/backends/native/meta-device-pool.c
- **Purpose:** Shared device-file manager with refcounting, logind take/release integration, and fd reuse.
- **Key symbols/config:** `MetaDeviceFile` metadata/tags, `meta_device_pool_open`, `meta_device_file_acquire/release`, `take_device()` via login1 DBus.
- **Dependencies:** POSIX file/stat APIs, GLib sync types, login1/session proxy via launcher.
- **Integration role:** Centralizes safe open/close/control of DRM/render node device fds for backend components.
- **Risks/study notes:** Correct flag matching and reference accounting are critical; TAKE_CONTROL requires valid logind session proxy.

## FILE: sources/desktop/mutter/src/backends/native/meta-device-pool.h
- **Purpose:** Public API for device pool/file handles.
- **Key symbols/config:** `MetaDeviceFileFlags`, file tagging API, open/acquire/release helpers, backend lookup.
- **Dependencies:** GLib/types/project export macros.
- **Integration role:** Used by KMS, cursor, render-device code to obtain/reuse controlled fds.
- **Risks/study notes:** Callers must always release acquired files.

## FILE: sources/desktop/mutter/src/backends/native/meta-drm-buffer-dumb.c
- **Purpose:** DRM dumb-buffer implementation of `MetaDrmBuffer`.
- **Key symbols/config:** dumb create/map/destroy ioctls, fb-id creation via base helper, fixed linear modifier, optional dma-buf FD conversion.
- **Dependencies:** DRM ioctls, mmap, device pool fd access.
- **Integration role:** CPU-writable fallback buffer path (notably for cursor uploads when GBM unavailable).
- **Risks/study notes:** Exporting fds is not generally supported; format coverage in `get_bpp` must match actual usage.

## FILE: sources/desktop/mutter/src/backends/native/meta-drm-buffer-dumb.h
- **Purpose:** Declaration for dumb DRM buffer API.
- **Key symbols/config:** constructor, `ensure_dmabuf_fd`, raw mapped data accessor.
- **Dependencies:** native types, DRM buffer private base.
- **Integration role:** Exposes dumb buffer for low-level consumers.
- **Risks/study notes:** Raw data pointer implies caller-side bounds/copy discipline.

## FILE: sources/desktop/mutter/src/backends/native/meta-drm-buffer-gbm.c
- **Purpose:** GBM-backed DRM buffer implementation with optional scanout-to-framebuffer copy path.
- **Key symbols/config:** exports (`gbm_bo_get_fd*`), fb-id ensure logic for multi-plane/modifier cases, front-buffer locking, Cogl `ScanoutBuffer` interface implementation.
- **Dependencies:** GBM, DRM/KMS, EGL image import helpers, Cogl.
- **Integration role:** Primary GPU buffer wrapper for KMS scanout and cross-subsystem rendering interop.
- **Risks/study notes:** Plane/handle API fallback paths exist for compatibility; copy/blit path can fail and falls back to textured draw.

## FILE: sources/desktop/mutter/src/backends/native/meta-drm-buffer-gbm.h
- **Purpose:** Declaration for GBM DRM buffer constructors/accessor.
- **Key symbols/config:** `new_lock_front`, `new_take`, `get_bo`.
- **Dependencies:** GBM and DRM buffer base headers.
- **Integration role:** Used by renderer/cursor/import code to wrap GBM BOs.
- **Risks/study notes:** Ownership semantics differ (`lock_front` vs `take`).

## FILE: sources/desktop/mutter/src/backends/native/meta-drm-buffer-import.c
- **Purpose:** Imported DRM buffer wrapper referencing another GPU’s GBM buffer via dma-buf import.
- **Key symbols/config:** delegates geometry/format calls to importee, `import_gbm_buffer()` path using `gbm_bo_get_fd` + `gbm_bo_import`.
- **Dependencies:** GBM/DRM, KMS utilities, GBM-backed buffer type.
- **Integration role:** Enables cross-GPU buffer sharing for scanout when possible.
- **Risks/study notes:** Import may fail in normal operation; caller must implement robust fallback.

## FILE: sources/desktop/mutter/src/backends/native/meta-drm-buffer-import.h
- **Purpose:** API declaration and behavior contract for imported DRM buffers.
- **Key symbols/config:** `meta_drm_buffer_import_new` and explicit warning comment about high failure probability.
- **Dependencies:** GBM, base DRM buffer types.
- **Integration role:** Documents/exports cross-GPU import facility.
- **Risks/study notes:** Header explicitly signals non-guaranteed success; essential for error-path design.

## FILE: sources/desktop/mutter/src/backends/native/meta-drm-buffer-private.h
- **Purpose:** Internal `MetaDrmBuffer` class vtable and framebuffer argument struct.
- **Key symbols/config:** `MetaDrmFbArgs`, virtual methods (`export_fd`, `ensure_fb_id`, geometry/format accessors), shared helpers.
- **Dependencies:** base DRM buffer and native device types.
- **Integration role:** Defines subclass contract for dumb/gbm/import implementations.
- **Risks/study notes:** Any new buffer backend must fully implement vfuncs consistently.

## FILE: sources/desktop/mutter/src/backends/native/meta-drm-buffer.c
- **Purpose:** Abstract DRM buffer base object managing device-file ownership and framebuffer ID lifecycle.
- **Key symbols/config:** properties (`device-file`, `flags`), `meta_drm_buffer_do_ensure_fb_id()` with modifier/fallback logic (`AddFB2WithModifiers` → `AddFB2` → limited `AddFB`), exported getters.
- **Dependencies:** DRM APIs, device pool, format helpers.
- **Integration role:** Shared core for all DRM buffer backends; centralizes fb creation/removal and common metadata access.
- **Risks/study notes:** FB creation fallback only supports XRGB8888/ARGB8888 for legacy path; modifier handling behavior depends on `META_DRM_BUFFER_FLAG_DISABLE_MODIFIERS`.

## FILE: sources/desktop/mutter/src/backends/native/meta-drm-buffer.h
- **Purpose:** Public API for DRM buffer abstraction.
- **Key symbols/config:** `MetaDrmBufferFlags`, fd export, fb-id ensure/getters, geometry/format accessors.
- **Dependencies:** GObject, Cogl types, project export macros.
- **Integration role:** Common consumer-facing interface across renderer/KMS/cursor subsystems.
- **Risks/study notes:** Consumers should call `meta_drm_buffer_ensure_fb_id()` before KMS programming paths that require framebuffer IDs.

