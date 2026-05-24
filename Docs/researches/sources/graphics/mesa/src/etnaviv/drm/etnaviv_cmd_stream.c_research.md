# Research: sources/graphics/mesa/src/etnaviv/drm/etnaviv_cmd_stream.c

Source group: `group-020902-38574766ae8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/etnaviv/drm/etnaviv_bo.c`
- Purpose: Core GEM buffer object lifecycle for etnaviv userspace: create/import/export/map/sync/refcount/free.
- Important symbols/configuration: `etna_device_lock` (global mutex), `set_name()`, `bo_from_handle()`, `lookup_bo()`, `etna_bo_new()/del()`, softpin zombie flow (`zombie_list`, `etna_bo_cleanup_zombies()`, `etna_bo_kill_zombies()`), cache hooks (`etna_bo_cache_alloc/free`), CPU sync (`etna_bo_cpu_prep/fini`).
- Dependencies: libdrm ioctls (`DRM_ETNAVIV_GEM_NEW/INFO/CPU_PREP/CPU_FINI`, `DRM_IOCTL_GEM_OPEN/CLOSE/FLINK`, PRIME fd/handle conversion), Mesa hash table, VMA heap, mmap helpers, atomics/list utils.
- Integration role: Main BO backend used by command submission and import/export paths; enforces single in-process BO identity via handle/name hash tables.
- Risks: Global lock can serialize hot paths; dmabuf size via `lseek()` can be fragile for unusual fds; softpin deferred free correctness depends on idle checks; mixed immediate vs deferred destruction paths increase lifecycle complexity.
- Study notes: Comments mention `etna_drm_table_lock` but implementation uses `etna_device_lock`; this file is the main place where BO/cache/softpin behavior converges.

### FILE: `sources/graphics/mesa/src/etnaviv/drm/etnaviv_bo_cache.c`
- Purpose: Reuse BOs to reduce allocation churn and kernel GEM create/close overhead.
- Important symbols/configuration: Bucketed cache (`struct etna_bo_cache`), `add_bucket()`, `get_bucket()`, `find_in_bucket()`, `etna_bo_cache_init()` size ladder (4K-aligned, quartile steps up to 64 MiB), time-based cleanup (`>=1s` retention).
- Dependencies: Global `etna_device_lock`, BO idle probing (`etna_bo_is_idle()`), BO free path and device refcount transfer.
- Integration role: Called from BO alloc/free paths; returns cached BOs with refcount reset and removes device reference when cached.
- Risks: Oldest busy BO blocks probing newer BOs in same bucket (intentional heuristic but may reduce reuse hit rate); no strict global memory cap beyond aging cleanup cadence.
- Study notes: Cache policy balances fragmentation vs hit rate by using non-power-of-two intermediate bucket sizes.

### FILE: `sources/graphics/mesa/src/etnaviv/drm/etnaviv_cmd_stream.c`
- Purpose: Build command buffers, track referenced BOs/relocs/perf reads, and submit batches to kernel.
- Important symbols/configuration: `etna_cmd_stream_priv`, dynamic growth helper `grow()` + `APPEND`, submit path `etna_cmd_stream_flush()`, BO dedup map (`bo_table`), softpin handling in `etna_cmd_stream_reloc()`, context-init noop marker `etna_cmd_stream_mark_end_of_context_init()`.
- Dependencies: libdrm submit ioctl (`DRM_ETNAVIV_GEM_SUBMIT`), BO API (`etna_bo_ref/del`), Mesa hash table, u_math alignment.
- Integration role: Central bridge between higher-level draw/state emission and DRM submit ioctl.
- Risks: `grow()` does not explicitly handle realloc failure before subsequent writes; command buffer hard limit (`0x4000` words) forces flush for old kernel compatibility; internal structures are not thread-safe.
- Study notes: No-op submit optimization avoids sending batches containing only context-init commands when no output fence/perf reads are needed.

### FILE: `sources/graphics/mesa/src/etnaviv/drm/etnaviv_device.c`
- Purpose: Device object creation/destruction, fd ownership, shared tables/cache initialization, softpin capability detection.
- Important symbols/configuration: `etna_device_new/new_dup/ref/del/del_locked`, `ETNA_DRM_VERSION`, softpin probe via `ETNAVIV_PARAM_SOFTPIN_START_ADDR`, global weak debug symbol `etna_mesa_debug`.
- Dependencies: libdrm version and param ioctls, Mesa hash tables, BO cache init/cleanup, VMA heap.
- Integration role: Root object for BO/GPU/pipe/perf subsystems; owns fd and process-wide BO identity tables.
- Risks: Destruction paths depend on correct refcount discipline and lock ordering; softpin enabled only if kernel returns valid start address (non-`~0ULL`).
- Study notes: `new_dup()` is safer for external fd lifetime management by owning a CLOEXEC duplicate.

### FILE: `sources/graphics/mesa/src/etnaviv/drm/etnaviv_drmif.h`
- Purpose: Public C interface for the etnaviv DRM helper layer (device/gpu/pipe/bo/cmd/perf APIs and shared enums/flags).
- Important symbols/configuration: `enum etna_param_id`, BO cache/mapping/prep flags, `struct etna_cmd_stream` and inline emit/reserve helpers, reloc flags (`ETNA_RELOC_READ/WRITE`), perf request struct and flags.
- Dependencies: `xf86drm.h`, stdint/stdbool, corresponding C implementations.
- Integration role: Contract boundary consumed by higher-level Mesa etnaviv code and tools/tests.
- Risks: API exposes low-level ownership/synchronization semantics; misuse of refcounted objects or prep/fini pairing can cause leaks/stalls.
- Study notes: Encodes kernel-facing parameter IDs and aligns bo access flags with kernel prep flags.

### FILE: `sources/graphics/mesa/src/etnaviv/drm/etnaviv_gpu.c`
- Purpose: GPU discovery and capability model construction (features, limits, HALTI generation).
- Important symbols/configuration: `query_features_from_kernel()`, `query_limits_from_kernel()`, `determine_halti()`, `get_param()`, `etna_gpu_new/get_param/get_core_info`.
- Dependencies: kernel param ioctl (`DRM_ETNAVIV_GET_PARAM`), HWDB (`etna_query_feature_db`), feature bit macros from generated XML headers.
- Integration role: Produces normalized `etna_core_info` used by higher driver layers for feature gating and limits.
- Risks: Fallback path trusts kernel-reported feature words/limits; special-case fixup indicates known hardware reporting inconsistencies; unknown params default to error.
- Study notes: Prefers HWDB for newer DRM versions (>=1.4) and falls back to raw kernel queries when no DB match.

### FILE: `sources/graphics/mesa/src/etnaviv/drm/etnaviv_perfmon.c`
- Purpose: Enumerate perf-monitor domains/signals and provide lookup helpers by name.
- Important symbols/configuration: iterative queries `DRM_ETNAVIV_PM_QUERY_DOM` / `..._SIG`, sentinel termination (`iter` to `0xff`/`0xffff`), list-backed storage, lookups `etna_perfmon_get_dom_by_name()/get_sig_by_name()`.
- Dependencies: libdrm command ioctls, etnaviv list utilities, pipe->gpu->dev linkage.
- Integration role: Supplies metadata needed to emit perf monitor read requests in command submission (`pmrs` path in cmd stream).
- Risks: `strncpy()` may not NUL-terminate if kernel name fills buffer exactly; partial query failures rely on caller cleanup via destroy path.
- Study notes: Model is discovery-time snapshot; no dynamic refresh mechanism in this layer.

### FILE: `sources/graphics/mesa/src/etnaviv/drm/etnaviv_pipe.c`
- Purpose: Lightweight pipe abstraction and fence waiting helper.
- Important symbols/configuration: `etna_pipe_new/del`, `etna_pipe_wait_ns()` with optional nonblocking (`ns==0` sets `ETNA_WAIT_NONBLOCK`), absolute timeout helper use.
- Dependencies: wait fence ioctl (`DRM_ETNAVIV_WAIT_FENCE`), device fd via gpu->dev.
- Integration role: Connects command stream timestamps/fences to synchronization waits.
- Risks: Caller must handle `-EBUSY`/`-ETIMEDOUT` as normal outcomes; minimal abstraction means higher layers own most policy.
- Study notes: `pipe->id` and `gpu->core` are both used in this subsystem; wait ioctl uses `gpu->core`.

### FILE: `sources/graphics/mesa/src/etnaviv/drm/etnaviv_priv.h`
- Purpose: Internal shared definitions/macros for the etnaviv DRM helper implementation.
- Important symbols/configuration: internal structs (`etna_device`, `etna_bo`, `etna_cmd_stream_priv`, perf structs), global lock declaration, debug macros, timeout helper, Valgrind BO tracking hooks.
- Dependencies: Mesa util headers (list/log/mutex/atomics/vma/etc.), DRM UAPI header `drm-uapi/etnaviv_drm.h`.
- Integration role: Private glue across all `.c` files; defines ownership/refcount/list conventions and internal submit representation.
- Risks: Heavy cross-file coupling through shared mutable structs; incorrect lock/refcount handling can corrupt BO tables/cache/zombie lists.
- Study notes: Contains explicit rationale for dual BO hash tables (`handle_table` and `name_table`) to avoid duplicate BO wrappers.

### FILE: `sources/graphics/mesa/src/etnaviv/drm/meson.build`
- Purpose: Build definition for `libetnaviv_drm` static library and optional tests subdir.
- Important symbols/configuration: `libetnaviv_drm_files`, static library with hidden symbol visibility, dependencies (`dep_libdrm`, `dep_valgrind`, `idep_mesautil`, `idep_etna_common`), linked `libetnaviv_hwdb`, `build_by_default: false`.
- Dependencies: Meson build graph and etnaviv common/hwdb/util components.
- Integration role: Packages the DRM helper layer for use by the broader Mesa etnaviv stack.
- Risks: Not built by default, so CI/build configs must explicitly include targets that need it; hidden visibility can break unintended external symbol use.
- Study notes: Test build is gated by `with_tools.contains('etnaviv')`.

