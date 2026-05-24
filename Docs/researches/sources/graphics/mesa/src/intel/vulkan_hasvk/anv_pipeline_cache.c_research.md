# Research: sources/graphics/mesa/src/intel/vulkan_hasvk/anv_pipeline_cache.c

Source group: `group-021577-5c49be5b5a26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_pipeline.c`
- **Purpose:** Core Vulkan pipeline lifecycle for HASVK: shader-stage NIR translation, stage linking/lowering/ELK compilation, pipeline cache interaction, executable metadata exposure, and graphics/compute pipeline object creation/destruction.
- **Important symbols/config:**
  - `anv_shader_stage_to_nir()` builds NIR from SPIR-V with Vulkan-specific address formats and robustness settings.
  - `struct anv_pipeline_stage` is the per-stage working set (hashes, keys, NIR, bind maps, prog data, stats, compiled code, feedback).
  - `anv_pipeline_hash_graphics()` / `anv_pipeline_hash_compute()` derive cache keys from layout + shader hashes + stage keys (+ selected device quirks/features).
  - Stage-key population functions (`populate_*_prog_key`) encode compile-affecting state.
  - `anv_graphics_pipeline_compile()` and `anv_pipeline_compile_cs()` implement full compile pipelines with cache fast paths and `VK_PIPELINE_COMPILE_REQUIRED` handling.
  - `anv_GetPipelineExecutable*KHR` family exports stats/NIR/disassembly for tooling.
- **Dependencies:** NIR passes (`nir_*`, `intel_nir`, `anv_nir`), ELK backend compile entrypoints (`elk_compile_*`), Vulkan helper state parsing (`vk_graphics_pipeline_state_fill`), pipeline cache hooks (`anv_device_search_for_*`, `anv_device_upload_*`), timing (`os_time_get_nano`), BLAKE3 hashing.
- **Integration role:** Central bridge from Vulkan API entrypoints (`anv_CreateGraphicsPipelines`, `anv_CreateComputePipelines`) to hardware-ready shader binaries and prepacked command data (`anv_genX(...pipeline_emit)`).
- **Risks / sharp edges:**
  - Cache correctness is sensitive to hash/key completeness; comments explicitly note “sketchy” post-lookup key mutation in tessellation path.
  - Partial-cache-hit path exists and forces recompilation; import/export inconsistencies can hurt startup predictability.
  - Several fixed-size arrays in stage binding maps (`256`) depend on upstream lowering limits.
  - Internal-representation capture can increase memory/CPU (NIR stringification + disassembly).
  - Mixed error codes (`VK_ERROR_UNKNOWN` on NIR load failure) may reduce diagnosability.
- **Study notes:** Follow this sequence for debugging: key/hash build -> cache lookup -> NIR load/lower -> stage link -> ELK compile -> kernel upload -> executable reporting. The compute path is simpler and a good entry point.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_pipeline_cache.c`
- **Purpose:** Serialization/deserialization and storage plumbing for compiled shader binaries (`anv_shader_bin`) and NIR blobs in Vulkan pipeline caches.
- **Important symbols/config:**
  - `anv_shader_bin_create()` materializes a cache object: kernel state allocation, shader reloc patching, prog_data/stats/xfb/bind_map copy.
  - `anv_shader_bin_serialize()` / `anv_shader_bin_deserialize()` define binary cache payload format.
  - `anv_device_search_for_kernel()` / `anv_device_upload_kernel()` are pipeline-facing cache APIs.
  - `anv_device_search_for_nir()` / `anv_device_upload_nir()` handle NIR-level cache entries.
  - `anv_cache_import_ops` exposes object ops table for cache import.
- **Dependencies:** `vk_pipeline_cache_*` framework, `util/blob`, state pool allocator (`instruction_state_pool`), ELK relocation writer, `nir_xfb_info` copying.
- **Integration role:** Used directly by pipeline compilation code to avoid recompilation and to share compiled kernels/NIR across pipeline builds and runs.
- **Risks / sharp edges:**
  - Deserialization is length-driven; overrun checks exist, but malformed blobs still stress allocator/error paths.
  - Cache-hit reporting intentionally excludes default internal cache from “application cache hit” semantics.
  - Kernel relocation correctness depends on matching prog_data expectations across versions/devices.
- **Study notes:** Cache object keying is external to this file; correctness auditing should pair this with `anv_pipeline.c` hash/key generation.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_private.h`
- **Purpose:** Primary internal header for HASVK driver-wide types, constants, memory layout, helper macros/inlines, and cross-module function prototypes.
- **Important symbols/config:**
  - Global GPU VA layout constants (`*_POOL_MIN/MAX_ADDRESS`, heap sizes) and binding/state limits (`MAX_RTS`, `MAX_SETS`, alignments).
  - Core structs: `anv_physical_device`, `anv_device`, `anv_queue`, `anv_cmd_buffer`, `anv_pipeline*`, `anv_shader_bin`, descriptor/image/view state.
  - Pipeline/descriptors glue: `anv_pipeline_bind_map`, `anv_pipeline_binding`, special descriptor-set IDs (`ANV_DESCRIPTOR_SET_*`).
  - Sync/flush model enums and mapping helpers (`enum anv_pipe_bits`, access-flags to flush/invalidate bit computations).
  - Gen dispatch macro `anv_genX(...)` constrained to supported gens in this driver slice.
- **Dependencies:** Very broad: DRM/i915, Vulkan runtime helpers, Intel compiler/ISL/BLORP/perf/DS subsystems, util infra.
- **Integration role:** Defines the internal ABI across all listed C files (pipelines, queue, WSI, tracing, memory/state pools, command emission).
- **Risks / sharp edges:**
  - Many hardware and cache/workaround assumptions encoded as constants/macros; easy to regress if touched without cross-gen validation.
  - Large fixed limits and bitfield-heavy code demand careful bounds discipline.
  - Inline helpers (flush/invalidate policy, address handling) are correctness-critical for synchronization and memory access.
- **Study notes:** Treat as the map for ownership/lifecycle: start from `anv_device`, then pipeline/queue/cmd-buffer structs, then helper policies used by emit/submit paths.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_queue.c`
- **Purpose:** Minimal queue object init/teardown.
- **Important symbols/config:**
  - `anv_queue_init()` wires Vulkan queue base, optional debug sync object (`INTEL_DEBUG(DEBUG_SYNC)`), `driver_submit` callback, family metadata, exec flags.
  - `anv_queue_finish()` destroys debug sync and finalizes base queue.
- **Dependencies:** `vk_queue_init/finish`, `vk_sync_create/destroy`, `anv_queue_submit` implementation elsewhere.
- **Integration role:** Entry point for per-queue runtime objects consumed by submit/present/tracing paths.
- **Risks / sharp edges:** Debug-sync allocation failure path must keep queue lifetime clean; behavior differs by debug flag.
- **Study notes:** Useful as lifecycle anchor when tracing submit ownership (`queue->vk.driver_submit` assignment).

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_util.c`
- **Purpose:** Small utility/debug helpers for perf warnings and pipe-bit logging.
- **Important symbols/config:**
  - `__anv_perf_warn()` formats and routes performance warnings through Vulkan debug utils logging.
  - `anv_dump_pipe_bits()` prints human-readable pipe-control bit names for debug traces.
- **Dependencies:** Vulkan logging helpers (`__vk_log`, `VK_LOG_OBJS`), `anv_pipe_bits` enum from header.
- **Integration role:** Shared diagnostics used by synchronization/perf-debug code paths.
- **Risks / sharp edges:** Warning buffer is fixed-size (256), so long messages truncate; diagnostic-only.
- **Study notes:** Pair with `anv_add_pending_pipe_bits()` macro usage in header and stall-flag conversion in `anv_utrace.c` for sync debugging.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_utrace.c`
- **Purpose:** Integrates `u_trace`/Intel DS tracing with Vulkan command buffers and queues, including timestamp capture, deferred flush/copy, and stall-bit translation.
- **Important symbols/config:**
  - `anv_device_utrace_init()/finish()` set up trace context, per-queue DS state, and BO pool.
  - `anv_device_utrace_flush_cmd_buffers()` builds flush jobs, handles one-time vs reusable command buffers, emits timestamp-copy command streams when cloning is needed.
  - Trace callbacks: buffer create/destroy, record timestamp, read timestamp (with sync wait), capture arbitrary data, fetch data pointer.
  - `anv_pipe_flush_bit_to_ds_stall_flag()` maps driver pipe bits to DS stall flags.
- **Dependencies:** Intel DS (`intel_ds_*`), `u_trace`, queue/device BO pools, gen-specific memcpy emitters (`emit_so_memcpy_*`), Vulkan sync.
- **Integration role:** Submission-time observability and profiling backbone; also ties into present path via `intel_ds_device_process`.
- **Risks / sharp edges:**
  - `anv_utrace_read_ts()` may block indefinitely on sync wait for first read.
  - Reusable command buffers can trigger trace cloning/copy overhead.
  - Several paths rely on asserts for allocation success in callback context.
- **Study notes:** For profiling issues, inspect `command_buffers_count_utraces` decisions, one-time-submit branch behavior, and flush object cleanup (`anv_utrace_delete_flush_data`).

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_wsi.c`
- **Purpose:** WSI initialization/teardown and present/acquire wrappers for HASVK.
- **Important symbols/config:**
  - `anv_init_wsi()` initializes `wsi_device`, enables modifiers, hooks syncobj FD.
  - `anv_finish_wsi()` tears down WSI linkage.
  - `anv_AcquireNextImage2KHR()` delegates to common WSI and records acquire measurement.
  - `anv_QueuePresentKHR()` updates debug frame id, calls common present, then processes DS telemetry.
- **Dependencies:** `wsi_common`, Vulkan fence/queue/semaphore helpers, measurement hooks, Intel debug identifier.
- **Integration role:** Connects Vulkan swapchain operations to platform WSI and driver telemetry/profiling lifecycle.
- **Risks / sharp edges:** Present path side effects (debug-frame write + DS processing) add nontrivial runtime coupling to instrumentation state.
- **Study notes:** WSI code is intentionally thin; deeper behavior is in `wsi_common` and queue submission/sync infrastructure.

