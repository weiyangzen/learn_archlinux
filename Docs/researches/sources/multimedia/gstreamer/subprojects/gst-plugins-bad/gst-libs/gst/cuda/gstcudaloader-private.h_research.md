# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudaloader-private.h

Source group: `group-024382-b1875c0f7f8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/cuda-gst.h`
- **Purpose:** Public declaration layer for CUDA Driver API wrappers used by GStreamer CUDA code instead of directly linking CUDA symbols.
- **Important symbols/config:** `Cu*` wrapper prototypes (`CuCtx*`, `CuMem*`, `CuStream*`, `CuGraphics*`, `CuModule*`, IPC, virtual memory, stream-ordered alloc, external interop). Platform gates for `G_OS_WIN32` and optional D3D11 APIs.
- **Dependencies:** `cuda.h`, `cudaGL.h`, and on Windows `cudaD3D11.h` + DXGI/D3D11 headers.
- **Integration role:** Contract consumed by `gstcudaloader.cpp`; all higher-level CUDA components call these wrappers.
- **Risks:** API surface is very large; ABI/signature drift vs CUDA SDK would break runtime loading subtly.
- **Study notes:** Treat this as the central “shim ABI” for CUDA in this library.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/cuda-prelude.h`
- **Purpose:** Export/import macro prelude for shared library symbol visibility.
- **Important symbols/config:** `GST_CUDA_API` switches between `GST_API_EXPORT` and `GST_API_IMPORT` via `BUILDING_GST_CUDA`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Included by all public/internal CUDA headers to keep symbol visibility consistent.
- **Risks:** Mis-set `BUILDING_GST_CUDA` causes link/export issues.
- **Study notes:** Standard GStreamer pattern; no runtime logic.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcuda-private.h`
- **Purpose:** Internal CUDA helpers/types not meant as stable public API.
- **Important symbols/config:** `GstCudaBufferCopyType`, `gst_cuda_buffer_copy()`, fixed-pool/stream-ordered memory markers, `GST_CUDA_CALL_ONCE_*` C++ macros, optional EGL interop declarations.
- **Dependencies:** CUDA wrappers, `gstcudacontext`, `gstcudastream`, `gst/video/video.h`, optional GL/EGL.
- **Integration role:** Shared private glue across allocator, bufferpool, loader, and interop paths.
- **Risks:** Private APIs can change quickly; copy-type handling must stay aligned with actual memory backends.
- **Study notes:** `GST_CUDA_CALL_ONCE_*` is widely used for one-time init.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcuda.h`
- **Purpose:** Umbrella header for the CUDA library surface.
- **Important symbols/config:** Unstable-API warning unless `GST_USE_UNSTABLE_API` is defined; includes all major CUDA submodules.
- **Dependencies:** Core GStreamer + all CUDA headers in this library.
- **Integration role:** Primary include for consumers.
- **Risks:** Explicitly unstable API boundary.
- **Study notes:** Good index of intended public components.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudabufferpool.cpp`
- **Purpose:** Implements `GstCudaBufferPool` and CUDA-specific pool config options.
- **Important symbols/config:** `gst_cuda_buffer_pool_set_config`, allocation method selection (`MALLOC` vs `MMAP`), stream-ordered alloc policy, env var `GST_CUDA_ENABLE_STREAM_ORDERED_ALLOC`, video meta attach on alloc.
- **Dependencies:** `GstCudaPoolAllocator`, `GstCudaContext` properties (`virtual-memory`, `os-handle`, `prefer-stream-ordered-alloc`), `GstVideoInfo`.
- **Integration role:** Bridge between GStreamer buffer-pool lifecycle and CUDA memory allocation strategy.
- **Risks:** Capability mismatch handling is runtime-only; policy source precedence (config/context/env default) is subtle.
- **Study notes:** `set_config` does a probe allocation to derive final aligned size before committing pool params.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudabufferpool.h`
- **Purpose:** Public type/API declaration for CUDA buffer pool and config helpers.
- **Important symbols/config:** `GstCudaBufferPool` type macros, constructor, config get/set helpers for `cuda-stream`, `cuda-alloc-method`, `cuda-stream-ordered-alloc`.
- **Dependencies:** `gstcudamemory.h`, `gstcudastream.h`, `gst/video/video.h`.
- **Integration role:** User-facing knobs for CUDA pool behavior in pipelines/components.
- **Risks:** String keys in `GstStructure` must match implementation exactly.
- **Study notes:** Since tags show feature growth across 1.22/1.24/1.26.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudacontext.cpp`
- **Purpose:** Implements CUDA context object lifecycle, properties, and multi-context peer-access management.
- **Important symbols/config:** Properties include `cuda-device-id`, `virtual-memory`, `os-handle`, `stream-ordered-alloc`, `prefer-stream-ordered-alloc`, `external-resource-interop`, `default-gpu-stack-size`; global `context_list` + `list_lock`; `gst_cuda_context_new[_wrapped]`, push/pop, peer access enable/teardown.
- **Dependencies:** CUDA loader/wrappers, memory init, optional Win32 DXGI/D3D11 mapping helpers.
- **Integration role:** Foundational runtime state object used by allocators, streams, kernels, interop.
- **Risks:** Complex global peer-access bookkeeping; context push/pop correctness is critical; weak-ref cleanup must run reliably to disable peer mappings.
- **Study notes:** Capability flags are detected via both symbol availability and `CuDeviceGetAttribute` checks.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudacontext.h`
- **Purpose:** Public API for CUDA context object.
- **Important symbols/config:** Constructor/new-wrapped, push/pop, raw handle getter, texture alignment getter, peer-access query, Win32 adapter LUID helper.
- **Dependencies:** `cuda-gst.h` types + GObject type system.
- **Integration role:** Entry point for context ownership and interop in user code.
- **Risks:** `new_wrapped` puts lifetime responsibility on caller for wrapped native handles.
- **Study notes:** `GST_CUDA_CONTEXT_TYPE` string is defined for context sharing/lookup patterns.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudaloader-private.h`
- **Purpose:** Internal feature probes for optional CUDA symbol groups.
- **Important symbols/config:** `gst_cuda_virtual_memory_symbol_loaded`, `gst_cuda_stream_ordered_symbol_loaded`, `gst_cuda_external_resource_interop_symbol_loaded`.
- **Dependencies:** Loaded vtable state from `gstcudaloader.cpp`.
- **Integration role:** Lets higher layers gate behavior safely.
- **Risks:** False-positive assumptions if probe semantics change.
- **Study notes:** Used heavily in context capability initialization.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudaloader.cpp`
- **Purpose:** Runtime dynamic loader for `libcuda`/`nvcuda.dll` and dispatch table wrappers.
- **Important symbols/config:** Large `GstNvCodecCudaVTable`; `LOAD_SYMBOL` (required), `LOAD_OPTIONAL_SYMBOL` (feature groups); per-API wrappers `Cu*`; optional APIs return `CUDA_ERROR_NOT_SUPPORTED`.
- **Dependencies:** `gmodule`, CUDA headers, private once macro.
- **Integration role:** Decouples build/runtime from direct CUDA linkage and supports feature-based degradation.
- **Risks:** Required symbol miss aborts load; wrapper calls `g_assert` for required functions (hard failure if misused before load).
- **Study notes:** Optional feature booleans are set only if entire symbol group load path completes.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudaloader.h`
- **Purpose:** Public declaration for CUDA library loader entrypoint.
- **Important symbols/config:** `gst_cuda_load_library()`.
- **Dependencies:** Prelude + GStreamer.
- **Integration role:** First-call guard for components that need CUDA wrappers.
- **Risks:** Callers that skip this and directly invoke wrappers rely on asserts/side effects.
- **Study notes:** Minimal API by design; implementation hides all vtable details.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudamemory.cpp`
- **Purpose:** Core CUDA memory/allocator implementation, including mapping, sync, virtual memory, pooled allocation, and texture object creation.
- **Important symbols/config:** `GstCudaAllocator`, `GstCudaPoolAllocator`, transfer flags (`NEED_DOWNLOAD/UPLOAD/SYNC`), alloc methods (`MALLOC/MMAP`), `GST_CUDA_ALLOCATOR_OPT_STREAM_ORDERED`, global need-pool callback, token-data map, texture cache.
- **Dependencies:** CUDA wrappers, context/stream/memory-pool objects, GStreamer allocator and miniobject lifecycle.
- **Integration role:** Central data-plane component backing CUDA buffer pools and CPU/GPU map semantics.
- **Risks:** High synchronization complexity (flags + stream sync + pool reuse); async free paths require correct stream lifetime; subtle concurrency around pool flushing/wait tokens.
- **Study notes:** Notable implementation detail: `gst_cuda_allocator_virtual_alloc()` pushes context and has early-return paths; verify push/pop balance carefully during audit.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudamemory.h`
- **Purpose:** Public API/types for CUDA memory and allocators.
- **Important symbols/config:** `GST_MAP_CUDA` (+ read/write aliases), caps feature `memory:CUDAMemory`, transfer and alloc enums, allocator and pool-allocator APIs, wrapped allocation and virtual allocation APIs.
- **Dependencies:** GStreamer memory/allocator/video APIs + context/stream/pool types.
- **Integration role:** Main contract for CUDA-backed `GstMemory` in pipelines.
- **Risks:** Caller misuse of map flags/sync expectations can cause stale data or races.
- **Study notes:** API exposes both high-level and low-level controls; pool allocator is explicitly stateful (`set_active`).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudamemorypool.cpp`
- **Purpose:** Wraps CUDA `CUmemoryPool` into a GStreamer miniobject boxed type.
- **Important symbols/config:** `gst_cuda_memory_pool_new`, `gst_cuda_memory_pool_get_handle`, ref/unref/clear, destruction via `CuMemPoolDestroy`.
- **Dependencies:** CUDA stream-ordered allocation APIs from loader, context push/pop.
- **Integration role:** Optional custom pool source for `CuMemAllocFromPoolAsync` via allocator callback path.
- **Risks:** Pool destroy requires correct context and lifetime ordering.
- **Study notes:** Default props create non-exportable pinned device-local pool (`CU_MEM_HANDLE_TYPE_NONE`).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudamemorypool.h`
- **Purpose:** Public declaration of `GstCudaMemoryPool`.
- **Important symbols/config:** Type macros, constructor with `CUmemPoolProps`, handle getter, refcount helpers.
- **Dependencies:** CUDA + `GstCudaContext`.
- **Integration role:** API boundary for user/custom memory-pool integration.
- **Risks:** Exposes raw `CUmemoryPool` handle; callers can break invariants if misused externally.
- **Study notes:** Implemented as `GstMiniObject`, not `GObject`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudanvmm-private.h`
- **Purpose:** Internal NVMM interop declarations.
- **Important symbols/config:** NVMM caps feature string `memory:NVMM`, init and buffer-pool factory functions.
- **Dependencies:** GStreamer core + CUDA prelude.
- **Integration role:** Enables Jetson/NVIDIA DeepStream bufferpool handoff when available.
- **Risks:** Private header; availability is runtime-dependent.
- **Study notes:** Acts as optional side-path, not core CUDA allocator.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudanvmm.cpp`
- **Purpose:** Dynamically loads `libnvdsbufferpool.so` and resolves `gst_nvds_buffer_pool_new`.
- **Important symbols/config:** `gst_cuda_nvmm_init_once`, `gst_cuda_nvmm_buffer_pool_new`, lightweight vtable with single symbol.
- **Dependencies:** `gmodule`, DeepStream/NVDS runtime library presence.
- **Integration role:** Bridges GStreamer CUDA code to vendor NVMM buffer pool.
- **Risks:** Hardcoded SONAME and symbol; failure is silent-ish info-level and feature just disables.
- **Study notes:** Clean optional-module pattern parallel to CUDA/NVRTC loaders.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudanvrtc-private.h`
- **Purpose:** Internal extended NVRTC compile APIs with custom options.
- **Important symbols/config:** `gst_cuda_nvrtc_compile_with_option`, `gst_cuda_nvrtc_compile_cubin_with_option`.
- **Dependencies:** NVRTC runtime loader.
- **Integration role:** Shared internal utility for modules needing tuned JIT compile options.
- **Risks:** Returns heap strings; ownership discipline required.
- **Study notes:** Public header intentionally keeps smaller API.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudanvrtc.cpp`
- **Purpose:** NVRTC dynamic loader and PTX/CUBIN compilation helpers.
- **Important symbols/config:** NVRTC vtable loading, optional CUBIN symbol support, env override `GST_CUDA_NVRTC_LIBNAME`, Windows DLL probing by CUDA driver version, compile helpers with `--gpu-architecture=compute_XY` or `sm_XY`.
- **Dependencies:** CUDA loader (`CuDriverGetVersion`, `CuDeviceGetAttribute`), `gmodule`, NVRTC headers.
- **Integration role:** Enables runtime kernel compilation for CUDA processing paths.
- **Risks:** `gst_cuda_nvrtc_compile_with_option()` queries compute capability for device `0` only; may mismatch nonzero selected device contexts.
- **Study notes:** On compile failure, it logs NVRTC compile log and retries without inferred arch in PTX path.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudanvrtc.h`
- **Purpose:** Public NVRTC API surface.
- **Important symbols/config:** load library, compile PTX, compile CUBIN.
- **Dependencies:** Prelude + GStreamer.
- **Integration role:** User-facing runtime-compile entrypoint for CUDA kernels.
- **Risks:** Availability depends on runtime NVRTC library and symbol set.
- **Study notes:** Advanced option-taking APIs are kept private.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudastream.cpp`
- **Purpose:** Implements boxed miniobject wrapper for CUDA stream lifecycle.
- **Important symbols/config:** `gst_cuda_stream_new`, `gst_cuda_stream_get_handle`, ref/unref/clear; creates with `CU_STREAM_DEFAULT`.
- **Dependencies:** CUDA wrappers + context push/pop.
- **Integration role:** Stream object threaded through allocators/buffer pools for async operations and sync points.
- **Risks:** Stream destroy relies on valid context lifetime and proper refcounting.
- **Study notes:** `NULL` stream is treated as default-stream semantics elsewhere.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/cuda/gstcudastream.h`
- **Purpose:** Public declaration of `GstCudaStream`.
- **Important symbols/config:** Type macros, constructor, raw `CUstream` handle getter, refcount helpers.
- **Dependencies:** `GstCudaContext` + CUDA types.
- **Integration role:** Public transport type for explicit CUDA stream usage.
- **Risks:** Exposing raw handle allows external misuse outside expected context.
- **Study notes:** Miniobject design mirrors `GstCudaMemoryPool` for lightweight ownership.

