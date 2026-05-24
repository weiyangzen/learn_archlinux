# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthiputils-private.h

Source group: `group-024394-4f73e3956ff6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthip-enums.cpp`
- **Purpose:** Registers `GstHipVendor` as a GObject enum type for property/introspection use.
- **Important symbols/config:** `gst_hip_vendor_get_type()`, `GEnumValue vendor[]`, `std::call_once`.
- **Dependencies:** GLib type system (`g_enum_register_static`), C++ thread-safe init.
- **Integration role:** Enables `GST_TYPE_HIP_VENDOR` use across device/event/context APIs.
- **Risks/study notes:** Enum list must stay aligned with `gsthip-enums.h`; adding vendors requires updating both value table and wrappers elsewhere.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthip-enums.h`
- **Purpose:** Declares public vendor enum and type getter.
- **Important symbols/config:** `GstHipVendor` (`UNKNOWN`, `AMD`, `NVIDIA`), `GST_TYPE_HIP_VENDOR`.
- **Dependencies:** `gst/gst.h`, `hip-prelude.h` export macro.
- **Integration role:** Common vendor selector used by loader/device/wrapper APIs.
- **Risks/study notes:** Public ABI surface; enum value order changes would be breaking.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthip-gl.h`
- **Purpose:** Convenience umbrella header for HIP+GL interop.
- **Important symbols/config:** Includes `gsthip-interop-gl.h`, `hip-gst-gl.h`.
- **Dependencies:** Requires GStreamer GL headers.
- **Integration role:** Single include for GL-specific HIP users.
- **Risks/study notes:** API availability depends on `HAVE_GST_GL` at build/runtime.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthip-interop-gl.h`
- **Purpose:** Declares helper to derive HIP graphics resource from GL-backed `GstMemory`.
- **Important symbols/config:** `gst_hip_gl_get_graphics_resource_from_memory()`.
- **Dependencies:** `gst/gl/gl.h`, `gsthip-interop.h`.
- **Integration role:** Bridge entrypoint for GL PBO -> HIP resource workflow.
- **Risks/study notes:** Caller must pass valid `GstGLMemoryPBO`; wrong memory type returns `hipErrorInvalidValue`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthip-interop.cpp`
- **Purpose:** Implements `GstHipGraphicsResource` miniobject and GL interop resource registration/mapping.
- **Important symbols/config:** `_GstHipGraphicsResource`, `gst_hip_graphics_resource_map/unmap/get_mapped_pointer`, GL-thread helpers under `HAVE_GST_GL`.
- **Dependencies:** HIP wrapper calls (`HipGraphics*`), `GstMiniObject`, optional `GstGLContext` threading.
- **Integration role:** Zero-copy-style GPU interop path between GL buffers and HIP kernels.
- **Risks/study notes:**  
  - Map/unmap concurrency managed with mutex/condvar and `map_count`; stream mismatch behavior is only partially enforced (map path checks shared stream, unmap path does not validate stream identity).  
  - Destruction defers unregister to GL thread when needed, preventing wrong-thread GL calls.  
  - Qdata caching on `GstMemory` avoids repeated registration but ties lifetime to memory object discipline.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthip-interop.h`
- **Purpose:** Public API for HIP graphics resource lifecycle and mapping.
- **Important symbols/config:** type getter, map/unmap, mapped pointer retrieval, ref/unref helpers.
- **Dependencies:** `gsthip_fwd.h` forward types.
- **Integration role:** External consumers use this instead of touching interop internals.
- **Risks/study notes:** Requires strict map/unmap pairing; API exposes raw `hipError_t` for caller-side handling.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthip-private.h`
- **Purpose:** Internal-only declaration for one-time HIP memory allocator initialization.
- **Important symbols/config:** `gst_hip_memory_init_once()`.
- **Dependencies:** Internal include of public `gsthip.h`.
- **Integration role:** Called from device class init to ensure allocator availability.
- **Risks/study notes:** Private header; not for external consumers.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthip.h`
- **Purpose:** Main unstable public umbrella header for gst-hip library.
- **Important symbols/config:** `GST_USE_UNSTABLE_API` warning pragmas; includes all major HIP modules.
- **Dependencies:** HIP runtime + multiple gst-hip components.
- **Integration role:** Primary include for applications/plugins using this library.
- **Risks/study notes:** Explicitly unstable API (from gst-plugins-bad); downstream code should expect change.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthip_fwd.h`
- **Purpose:** Forward declarations to reduce include coupling.
- **Important symbols/config:** forward types for device/memory/allocator/pool/event/stream/graphics resource.
- **Dependencies:** HIP runtime typedef visibility.
- **Integration role:** Used by public headers to avoid pulling full definitions.
- **Risks/study notes:** Must stay synchronized with real struct names/types.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthipbufferpool.cpp`
- **Purpose:** Implements `GstHipBufferPool` for allocating video buffers backed by `GstHipMemory`.
- **Important symbols/config:** overrides `set_config/start/stop/alloc_buffer/acquire_buffer`.
- **Dependencies:** `GstBufferPool`, `GstVideoInfo`, `GstHipPoolAllocator`, `gst_hip_memory_sync`.
- **Integration role:** Pipeline-facing buffer pool for HIP processing elements.
- **Risks/study notes:**  
  - `set_config()` probes one allocation to compute true aligned size, then deactivates allocator.  
  - `acquire_buffer()` calls `gst_hip_memory_sync()` to wait on pending GPU event; avoids stale reads but may add sync stalls.  
  - Proper allocator active-state transitions are critical to avoid flushing errors.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthipbufferpool.h`
- **Purpose:** Public type/macros/API for HIP buffer pool.
- **Important symbols/config:** `GST_TYPE_HIP_BUFFER_POOL`, `gst_hip_buffer_pool_new()`.
- **Dependencies:** GStreamer video/base types, HIP forward decls.
- **Integration role:** Exposes pool object to plugin code.
- **Risks/study notes:** Struct has reserved padding for ABI evolution.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthipdevice.cpp`
- **Purpose:** Implements `GstHipDevice` object: discovery, capability checks, default stream ownership.
- **Important symbols/config:** `gst_hip_device_new`, `gst_hip_device_set_current`, property getters (`device-id`, `vendor`, `texture2d-support`).
- **Dependencies:** Loader wrappers (`gst_hip_load_library`, `Hip*`), memory init hook, stream creation.
- **Integration role:** Core device identity/context object used across allocator/stream/interop/RTC paths.
- **Risks/study notes:**  
  - Vendor auto-detect path probes AMD first, then NVIDIA.  
  - Creation fails hard if stream creation fails.  
  - Texture support detection relies on several attributes being positive.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthipdevice.h`
- **Purpose:** Public API for `GstHipDevice`.
- **Important symbols/config:** `GST_HIP_DEVICE_CONTEXT_TYPE`, constructor/getters/equality/current-device API.
- **Dependencies:** vendor enum and stream forward type.
- **Integration role:** Shared device contract for context propagation and runtime operations.
- **Risks/study notes:** `GstContext` type string here is used broadly in utils/context-query code; changes would cascade.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthipevent.cpp`
- **Purpose:** Implements pooled HIP event miniobjects and event operations.
- **Important symbols/config:** `GstHipEventPool`, `gst_hip_event_pool_acquire`, `gst_hip_event_record/query/synchronize`.
- **Dependencies:** HIP wrapper event APIs, `std::queue` pooling, miniobject dispose hook to return events to pool.
- **Integration role:** Lightweight sync primitive reused by streams/memory sync workflow.
- **Risks/study notes:**  
  - **Likely bug:** `gst_hip_event_get_device_id()` returns `event->vendor` instead of `event->device_id`.  
  - Dispose/recycle path depends on correct ref/dispose semantics; misuse can leak or prematurely destroy events.  
  - Destructor synchronizes before destroy, which can block on teardown.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthipevent.h`
- **Purpose:** Public API for event pool and event operations.
- **Important symbols/config:** event pool type macros, acquire/ref/unref/sync/query APIs.
- **Dependencies:** vendor enum, HIP stream/event typedefs.
- **Integration role:** Consumer-facing synchronization API.
- **Risks/study notes:** Header reflects expected semantics; implementation bug in device-id getter should be verified/fixed upstream.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthiploader.cpp`
- **Purpose:** Dynamic vendor abstraction layer loading AMD HIP or NVIDIA CUDA(+cudart), then exposing unified `Hip*` wrappers.
- **Important symbols/config:** function tables (`amd_ftable`, `cuda_ftable`, `cudart_ftable`), `gst_hip_load_library()`, massive `Hip*` wrapper set.
- **Dependencies:** `gmodule`, HIP/CUDA headers, environment variables (`GST_HIP_CUDART_LIBNAME`, platform-specific paths), optional GL interop symbols.
- **Integration role:** Foundation layer used by all higher modules to avoid direct vendor branches.
- **Risks/study notes:**  
  - Large manual attribute/property mapping (HIP<->CUDA) is maintenance-heavy and drift-prone.  
  - Dynamic symbol load failures short-circuit availability; logs are essential for diagnosis.  
  - Version/path probing differs by platform; deployment environment strongly affects success.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthiploader.h`
- **Purpose:** Public declaration for runtime library load entrypoint.
- **Important symbols/config:** `gst_hip_load_library(GstHipVendor)`.
- **Dependencies:** vendor enum and export macro.
- **Integration role:** Early capability/load probe before device creation/use.
- **Risks/study notes:** Vendor `UNKNOWN` mode triggers probe logic; caller should handle `FALSE` robustly.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthipmemory.cpp`
- **Purpose:** Implements HIP memory object, HIP allocator, pool allocator, host<->device transfer, texture object creation, and memory sync.
- **Important symbols/config:**  
  - `GstHipMemoryPrivate` (device ptr, staging ptr, stream/event, texture cache).  
  - `gst_hip_allocator_alloc`, `gst_hip_pool_allocator_acquire_memory`, `hip_mem_map`, `hip_mem_copy`.  
  - Transfer flags `GST_HIP_MEMORY_TRANSFER_NEED_{UPLOAD,DOWNLOAD}`.
- **Dependencies:** `GstAllocator`, `GstVideoInfo`, device/stream/event modules, HIP wrapper APIs.
- **Integration role:** Core data plane for GPU-backed frames and pooling behavior.
- **Risks/study notes:**  
  - Map path syncs via stream synchronization on transfers; correctness first, potential performance bottleneck.  
  - Format-to-texture mapping is explicit/static; unsupported formats fail texture creation.  
  - Pool allocator lock/condvar logic is non-trivial and sensitive to lifecycle/order; good candidate for stress testing under flush/shutdown races.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthipmemory.h`
- **Purpose:** Public definitions for HIP memory/allocators and map flags.
- **Important symbols/config:** `GST_HIP_MEMORY_NAME`, caps feature, `GST_MAP_HIP`, `GstHipMemoryTransfer` flags, allocator/pool APIs.
- **Dependencies:** GStreamer memory/video APIs + HIP types.
- **Integration role:** Contract for plugins negotiating HIP memory and performing GPU/CPU mapping.
- **Risks/study notes:** Custom map flag extension must remain consistent with downstream map/unmap implementations.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthiprtc.cpp`
- **Purpose:** Runtime compiler abstraction over AMD `hiprtc` and NVIDIA `nvrtc`.
- **Important symbols/config:** separate RTC func tables, `gst_hip_rtc_load_library`, `gst_hip_rtc_compile`.
- **Dependencies:** `gmodule`, loader/device modules, env overrides (`GST_HIP_HIPRTC_LIBNAME`, `GST_HIP_NVRTC_LIBNAME`).
- **Integration role:** Enables compiling HIP/CUDA kernel source to loadable blobs at runtime.
- **Risks/study notes:**  
  - Returns `gchar*` code blob; caller ownership/free must be respected.  
  - On compile failure, logs include compiler output when available.  
  - Library search order intentionally mirrors loader path logic; drift between files would break consistency.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthiprtc.h`
- **Purpose:** Public API for RTC library loading and source compilation.
- **Important symbols/config:** `gst_hip_rtc_load_library`, `gst_hip_rtc_compile`.
- **Dependencies:** device and vendor types.
- **Integration role:** External hooks for runtime kernel build feature.
- **Risks/study notes:** Compile output format differs by backend (HIP code object vs PTX), so consumers should treat as opaque blob.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthipstream.cpp`
- **Purpose:** Implements HIP stream miniobject and event-record helper.
- **Important symbols/config:** `gst_hip_stream_new/get_handle/record_event`, internal `GstHipEventPool`.
- **Dependencies:** loader wrappers, event pool module, miniobject lifecycle.
- **Integration role:** Per-device execution stream abstraction reused by memory allocator and operators.
- **Risks/study notes:**  
  - **Likely bug:** `gst_hip_stream_get_device_id()` returns `stream->vendor` instead of `stream->device_id`.  
  - Destructor sets device then destroys stream; teardown can fail silently except debug logs.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthipstream.h`
- **Purpose:** Public stream API declarations.
- **Important symbols/config:** constructor/getters/event-record/refcount helpers.
- **Dependencies:** event forward type and HIP stream handle type.
- **Integration role:** Exposes asynchronous execution primitive to callers.
- **Risks/study notes:** Device-id getter semantics in header are clear; implementation mismatch is a notable audit point.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthiputils-private.h`
- **Purpose:** Private declaration for helper that searches and opens HIP libs from a root directory.
- **Important symbols/config:** `load_hiplib_from_root`.
- **Dependencies:** `gmodule`, GLib/GStreamer basics.
- **Integration role:** Shared utility for loader and RTC dynamic library probing.
- **Risks/study notes:** Private use only; path scanning strategy affects startup behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthiputils.cpp`
- **Purpose:** Utility implementations for error reporting and `GstContext`-based HIP device propagation.
- **Important symbols/config:** `_gst_hip_result`, `gst_hip_ensure_element_data`, `gst_hip_handle_set_context`, `gst_hip_handle_context_query`, `gst_context_new_hip_device`.
- **Dependencies:** GStreamer context/query/message APIs, device module, loader wrapper error strings.
- **Integration role:** Control-plane glue for pipeline device sharing and error diagnostics.
- **Risks/study notes:**  
  - `gst_hip_ensure_element_data` uses `if (device_id > 0)` so explicit `0` is not treated as requested ID (defaults to 0 anyway; subtle semantics).  
  - `load_hiplib_from_root` does linear dir scan and first-match load; deterministic ordering depends on filesystem iteration.  
  - Windows note documents potential inefficiency in directory scans.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/gsthiputils.h`
- **Purpose:** Public utility API and `gst_hip_result` macro wrapper.
- **Important symbols/config:** debug-aware `gst_hip_result` macro, context helper APIs.
- **Dependencies:** GStreamer core and HIP/device types.
- **Integration role:** Shared helpers for HIP-capable elements.
- **Risks/study notes:** Macro depends on `GST_CAT_DEFAULT`; callers should set a debug category for best logs.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/hip-gst-gl.h`
- **Purpose:** Public declarations for GL-specific `Hip*` wrapper APIs.
- **Important symbols/config:** `HipGLGetDevices`, `HipGraphicsGLRegisterBuffer`.
- **Dependencies:** HIP GL interop headers and vendor enum.
- **Integration role:** Backend-neutral call surface for GL interop wrappers used by higher modules.
- **Risks/study notes:** Only meaningful when GL support and corresponding symbols are present.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/hip-gst.h`
- **Purpose:** Public declarations for backend-neutral HIP wrapper API (`Hip*`) covering memory, streams, events, modules, textures, graphics interop.
- **Important symbols/config:** Full `Hip*` function family mirroring runtime functionality.
- **Dependencies:** HIP runtime types and vendor enum.
- **Integration role:** Central abstraction consumed by device/memory/stream/event/interop/rtc code.
- **Risks/study notes:** This contract is large; implementation/header drift can create hard-to-diagnose runtime failures.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/hip-prelude.h`
- **Purpose:** Export/import macro prelude for gst-hip library symbols.
- **Important symbols/config:** `GST_HIP_API` toggled by `BUILDING_GST_HIP`.
- **Dependencies:** GStreamer API export macros.
- **Integration role:** Ensures correct symbol visibility across shared library builds.
- **Risks/study notes:** Visibility macro misuse can break ABI on Windows/shared builds.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/hip/meson.build`
- **Purpose:** Build/integration definition for `gsthip` library, optional GL additions, GIR metadata, pkg-config exports.
- **Important symbols/config:**  
  - Sources/headers lists (`hip_sources`, `hip_headers`, GL variants).  
  - Compile defs: `GST_USE_UNSTABLE_API`, `BUILDING_GST_HIP`.  
  - Conditional `HAVE_GST_GL` via generated `gsthip-config.h`.  
  - Feature gate `get_option('hip')`; host OS gate (linux/windows only).
- **Dependencies:** `gst`, `gstbase`, `gstvideo`, `gmodule`, optional `gstgl`.
- **Integration role:** Registers `gstreamer-hip-<api_version>` and optional `gstreamer-hip-gl-<api_version>` dependencies/packages.
- **Risks/study notes:**  
  - GL GIR includes `gsthip-interop.cpp` directly; changes there affect both core and GL introspection output.  
  - Runtime depends on dynamic vendor libs despite successful build; packaging should document external HIP/CUDA requirements.

