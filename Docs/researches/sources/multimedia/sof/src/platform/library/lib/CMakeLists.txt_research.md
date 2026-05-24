# Research: sources/multimedia/sof/src/platform/library/lib/CMakeLists.txt

Source group: `group-026018-fcf41e917a2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/library/lib/CMakeLists.txt`
- **Purpose**: Defines the platform `library/lib` source set for target `sof`.
- **Important symbols/config**:
  - `add_local_sources(sof ...)` includes `alloc.c`, `clk.c`, `dai.c`, `pm_runtime.c`, `memory.c`.
  - `if (CONFIG_TRACE)` conditionally adds `trace.c`.
- **Dependencies**: Relies on build-system macro `add_local_sources` and Kconfig-style `CONFIG_TRACE`.
- **Integration role**: Controls which platform shim implementations get linked for this library platform variant.
- **Risks**:
  - Trace behavior differs by build flag; diagnostics may disappear when `CONFIG_TRACE` is off.
- **Study notes**:
  - Good entry point to understand what this platform exposes versus real hardware platforms.

## `sources/multimedia/sof/src/platform/library/lib/alloc.c`
- **Purpose**: Testbench/mock allocation backend mapping SOF allocator APIs onto libc heap calls.
- **Important symbols/config**:
  - `rmalloc_align`, `rmalloc`, `rzalloc`, `rballoc_align`, `sof_heap_alloc` -> `malloc/calloc`.
  - `rfree`, `sof_heap_free` -> `free`.
  - `heap_trace()` emits `malloc_info()` only under `MALLOC_DEBUG`.
  - `sof_sys_heap_get()` / `sof_sys_user_heap_get()` return `NULL`.
- **Dependencies**: `stdlib.h`, `malloc.h`, `rtos/alloc.h`, `sof/lib/mm_heap.h`.
- **Integration role**: Satisfies allocator interface for non-RTOS/non-DSP environment.
- **Risks**:
  - Ignores `flags`/`alignment`, so behavior diverges from real platform allocator semantics.
  - `NULL` heap getters may break callers expecting valid heap descriptors.
- **Study notes**:
  - Useful for host execution, not for validating memory-capability or alignment-sensitive bugs.

## `sources/multimedia/sof/src/platform/library/lib/clk.c`
- **Purpose**: Stub clock-conversion API implementation.
- **Important symbols/config**:
  - `clock_ms_to_ticks`, `clock_us_to_ticks`, `clock_ns_to_ticks` all return `0`.
- **Dependencies**: `rtos/clk.h`.
- **Integration role**: Provides link-time satisfaction for clock APIs in this platform library build.
- **Risks**:
  - Any timeout/scheduling logic using ticks will be non-functional or degenerate.
- **Study notes**:
  - Treat as placeholder; real timing behavior must be studied in hardware/RTOS-specific platform code.

## `sources/multimedia/sof/src/platform/library/lib/dai.c`
- **Purpose**: Minimal DAI registration for library platform.
- **Important symbols/config**:
  - Empty `dti[]` (`struct dai_type_info` array).
  - `lib_dai` points to `dti`, `num_dai_types = ARRAY_SIZE(dti)` (likely 0).
  - `dai_init(struct sof *sof)` sets `sof->dai_info = &lib_dai`.
- **Dependencies**: `rtos/sof.h`, `sof/lib/dai.h`.
- **Integration role**: Initializes DAI metadata so core framework can proceed even without actual DAIs.
- **Risks**:
  - No DAI types available; audio interface-dependent paths cannot be exercised meaningfully.
- **Study notes**:
  - Indicates this platform is oriented to host/library testing, not full I/O path validation.

## `sources/multimedia/sof/src/platform/library/lib/memory.c`
- **Purpose**: Builds a mock SOF memory map and heap/block topology using host allocations.
- **Important symbols/config**:
  - Macros for uncached mapping: `uncached_block_hdr`, `uncached_block_map`.
  - Static block header pools and `block_map` tables for:
    - `system_runtime` per core (`sys_rt_heap_map`)
    - `runtime` (`rt_heap_map`)
    - `runtime_shared` (if `CONFIG_CORE_COUNT > 1`)
    - buffers (`buf_heap_map`, `lp_buf_heap_map`)
  - `platform_init_memmap(struct sof *sof)` initializes all major memory regions and `total.free`.
  - Uses many size/count macros (`HEAP_*`, `CONFIG_CORE_COUNT`, `SOF_MEM_CAPS_*`).
- **Dependencies**: SOF memory/cache/platform headers, `malloc`, cache conversion helpers, topology constants.
- **Integration role**: Core platform bring-up path for memory subsystem in this library/testbench environment.
- **Risks**:
  - Mixed static mock addresses and dynamic `malloc` pointers may not reflect real DSP memory layout.
  - Multiple `malloc()` calls have no failure checks.
  - Pointer arithmetic on allocated regions assumes layout constraints that host allocator does not guarantee.
  - Coherency assumptions (`cache_to_uncache`, `dcache_writeback_region`) may be no-ops/non-equivalent on host.
- **Study notes**:
  - High-value file for understanding SOF heap taxonomy and per-core/shared memory partitioning.
  - Track how `*_COUNT*` and `*_SIZE` macros are defined elsewhere; they drive all actual capacities.

## `sources/multimedia/sof/src/platform/library/lib/pm_runtime.c`
- **Purpose**: No-op PM runtime hooks.
- **Important symbols/config**:
  - `pm_runtime_enable(...)` and `pm_runtime_disable(...)` are empty.
- **Dependencies**: `sof/lib/pm_runtime.h`, `inttypes.h`.
- **Integration role**: Satisfies PM runtime interface without implementing power-state transitions.
- **Risks**:
  - Runtime power-management paths are untested in this platform variant.
- **Study notes**:
  - Any behavior dependent on PM refcounting/state should be validated on a non-stub platform.

## `sources/multimedia/sof/src/platform/library/lib/trace.c`
- **Purpose**: Minimal trace support for testbench/library platform.
- **Important symbols/config**:
  - `host_trace_level = LOG_LEVEL_ERROR` enables default error-level tracing.
  - `get_trace_class(uint32_t)` ignores input and returns `"unknown"`.
  - Built only when `CONFIG_TRACE` is enabled (from CMake).
- **Dependencies**: `sof/trace/trace.h`, `sof/trace/dma-trace.h`.
- **Integration role**: Provides basic trace symbols/variables expected by trace infrastructure.
- **Risks**:
  - Trace-class resolution is effectively disabled; subsystem granularity is lost.
- **Study notes**:
  - Comment notes class-based tracing is deprecated in favor of UUID, signaling transition in trace model.

