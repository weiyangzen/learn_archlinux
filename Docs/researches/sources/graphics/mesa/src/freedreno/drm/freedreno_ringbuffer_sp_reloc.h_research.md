# Research: sources/graphics/mesa/src/freedreno/drm/freedreno_ringbuffer_sp_reloc.h

Source group: `group-020921-1990696a4306`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_bo.c`
- **Purpose:** Core BO lifecycle layer: allocation/import/export, mapping/upload, refcounting, cache/heap reuse decisions, and fence-based CPU/GPU sync handling.
- **Important symbols/config:**
  - Global locks: `table_lock` (BO identity tables), `fence_lock` (BO fence arrays).
  - Identity helpers: `lookup_bo()`, `set_name()`, `import_bo_from_handle()`, `zombie` sentinel for refcount-race detection.
  - Allocation paths: `bo_new()`, `_fd_bo_new()`, `fd_bo_new_ring()`, heap fast-paths for small BOs.
  - Destruction paths: `fd_bo_del()`, `fd_bo_del_array()`, `fd_bo_del_list_nocache()`, `fd_bo_fini_common()`.
  - Sync/state: `bo_flush()`, `fd_bo_cpu_prep()`, `fd_bo_add_fence()`, `fd_bo_state()`.
- **Dependencies:** `freedreno_priv.h`, backend `fd_bo_funcs`, DRM ioctls (`GEM_OPEN/CLOSE/FLINK`, PRIME), BO cache/heap modules, perfetto logging via `fd_alloc_log`.
- **Integration role:** Sits between public API (`freedreno_drmif.h`) and backend-specific BO implementations (msm/virtio); central coordinator of sharing semantics and reuse policy.
- **Risks:**
  - Concurrency complexity (`zombie` protocol, dual locks) is subtle; easy to regress with lock-order or refcount changes.
  - `fd_bo_from_dmabuf_drm()` uses `lseek()` size probing; fd may be non-seekable/fail path sensitive.
  - Export paths force `NO_CACHE` and `FD_BO_SHARED`; missing this in new flows would break sync assumptions.
- **Study notes:** Trace a BO through `bo_new` -> submit/fence attachment -> `fd_bo_cpu_prep` -> recycle/free; this explains most memory/sync behavior.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_bo_cache.c`
- **Purpose:** Size-bucket BO reuse cache to reduce BO allocation/free churn.
- **Important symbols/config:**
  - Bucket model: `fd_bo_bucket`, `fd_bo_cache_init()`, `get_bucket()`.
  - Allocation/reuse: `fd_bo_cache_alloc()` + `find_in_bucket()` with idle check and `madvise(willneed=true)`.
  - Free/expiry: `fd_bo_cache_free()` + `fd_bo_cache_cleanup()` (age-based eviction, ~1s minimum residence).
  - Debug knobs: `FD_BO_CACHE_STATS`, `BO_CACHE_LOG`.
- **Dependencies:** BO state (`fd_bo_state()`), lifecycle delete batching (`fd_bo_del_list_nocache()`), `os_page_size`, `table_lock` contract (cleanup comment).
- **Integration role:** Used by `freedreno_bo.c` for general and ring BO caching (`dev->bo_cache`, `dev->ring_cache`).
- **Risks:**
  - `BO_CACHE_DEC` macro increments instead of decrementing (`field++`); stats are likely wrong when enabled.
  - Cache behavior depends on accurate idle detection; shared/nosync BOs are intentionally excluded.
- **Study notes:** Compare coarse (`ring_cache`) vs non-coarse (`bo_cache`) bucket granularity and its memory/perf tradeoff.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_bo_heap.c`
- **Purpose:** Suballocation heap for small BOs backed by large fixed-size blocks (`FD_BO_HEAP_BLOCK_SIZE`), reducing kernel BO management overhead.
- **Important symbols/config:**
  - Suballoc wrapper type: `struct sa_bo` (`fd_bo` + heap metadata).
  - Heap API: `fd_bo_heap_new/destroy/alloc`, internals `heap_clean()`, `sa_release()`.
  - Addressing: `block_idx()`, `block_offset()`, `sa_iova()`.
  - Backend vtable for suballoc BOs: `heap_bo_funcs` (`map`, `destroy`, `madvise`, etc.).
- **Dependencies:** `util_vma_heap`, base BO APIs (`fd_bo_new`, `fd_bo_ref/del`, fence cleanup), alloc logging categories.
- **Integration role:** Optional fast-path in `bo_new()` for small allocations (default/ring heaps) once device/gen policy enables heap use.
- **Risks:**
  - Assertions forbid shared/nosync heaps; misuse by callers would violate sync model.
  - Freelist reclaim depends on fence idleness; bugs here can create fragmentation or delayed memory return.
- **Study notes:** Understand why offset range is shifted by one block (util_vma constraint on zero offset).

### `sources/graphics/mesa/src/freedreno/drm/freedreno_device.c`
- **Purpose:** Device creation/selection (msm/virtio/kgsl), global subsystem init, caches/heaps setup, and teardown.
- **Important symbols/config:**
  - Entry points: `fd_device_new`, `fd_device_new_dup`, `fd_device_open`, `fd_device_del`.
  - Driver selection via `drmGetVersion()` and conditional build flags (`HAVE_FREEDRENO_VIRTIO`, `HAVE_FREEDRENO_KGSL`).
  - Init of identity tables, BO caches, submit/suballoc locks, RD output, perfetto.
  - Heuristic enabling BO heaps for newer gen / virtio path.
- **Dependencies:** libdrm, util process/file helpers, pipe creation for gen probing, cache/heap modules.
- **Integration role:** Root object that owns global lock-protected resources used by BO/pipe/submit subsystems.
- **Risks:**
  - Multi-backend conditionals can drift with build flags.
  - Cleanup ordering is strict (cache cleanup before backend destroy due to possible backend VMA heap dependencies).
- **Study notes:** Follow the `fail:` path and `fd_device_del()` ordering; this is the resource ownership reference.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_drm_perfetto.cc`
- **Purpose:** Perfetto data source + BO allocation transition logging into `VulkanMemoryEvent` packets.
- **Important symbols/config:**
  - `fd_drm_perfetto_active` gate, `fd_drm_perfetto_init()`.
  - `fd_alloc_log()` transition logger (`FD_ALLOC_*` categories), heap hint remapping logic.
  - Data source name: `"gpu.memory.msm"`.
  - Optional `MEMORY_DEBUGGING` block for internal counters.
- **Dependencies:** Perfetto C++ API, `util_perfetto_is_tracing_enabled()`, BO metadata (`size`, `iova`, `alloc_flags`).
- **Integration role:** Called from BO cache/heap/lifecycle transitions to emit memory timeline for profiling.
- **Risks:**
  - Events emitted only on transitions involving `FD_ALLOC_ACTIVE`; other movements are invisible by design.
  - Hardcoded memory type/source mapping is heuristic and tied to `FD_BO_HINT_*`.
- **Study notes:** Correlate `fd_alloc_log()` call sites in BO/cache/heap code to reconstruct memory-state machine.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_drm_perfetto.h`
- **Purpose:** Perfetto integration API and allocation-category enum shared by C/C++ parts.
- **Important symbols/config:**
  - `enum fd_alloc_category`: `NONE/HEAP/CACHE/ACTIVE`.
  - `#ifdef HAVE_PERFETTO` real declarations vs stub inline no-ops.
- **Dependencies:** build flag `HAVE_PERFETTO`.
- **Integration role:** Keeps call sites unconditional while allowing builds without perfetto.
- **Risks:** Minimal; semantic mismatch possible if new categories are added but logger logic not updated.
- **Study notes:** Read with `.cc` file to understand exact event emission policy.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_drmif.h`
- **Purpose:** Public-ish DRM interface header for device/pipe/BO/fence APIs and shared flags/types.
- **Important symbols/config:**
  - Core flags: `FD_BO_*`, `_FD_BO_*`, `FD_BO_PREP_*`, `FD_RELOC_FLAGS_INIT`.
  - Fundamental structs: `fd_bo`, `fd_fence`, forward declarations for device/pipe.
  - API surface for BO import/export/map/sync and pipe submit/wait parameter queries.
  - Fence comparison helpers: `fd_fence_before/after` with rollover-safe signed diff.
- **Dependencies:** Mesa util headers (bitset/list/queue/debug), C/C++ linkage guards.
- **Integration role:** Contract between upper layers and drm backend implementation.
- **Risks:** Internal flags (`_FD_*`) are exposed here; misuse outside intended internals can violate invariants.
- **Study notes:** Treat this as ABI contract; cross-check implementation in `freedreno_bo.c`, `freedreno_pipe.c`.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_pipe.c`
- **Purpose:** Pipe and fence object lifecycle, parameter I/O, waits, and command-stream fence emission packets.
- **Important symbols/config:**
  - Pipe create/destroy: `fd_pipe_new2/new`, `fd_pipe_del(_locked)`, control BO setup.
  - Deferred-submit cleanup hook: `fd_pipe_purge()`.
  - Fence operations: `fd_fence_new/ref/del/flush/wait`.
  - GPU-gen-specific fence packet emission in `fd_pipe_emit_fence()` (`CP_EVENT_WRITE*` variants).
- **Dependencies:** device funcs callbacks, `fence_lock`, BO APIs, util queue fences.
- **Integration role:** Synchronization backbone used by submits and BO sync logic.
- **Risks:**
  - Unsupported GPU path in `fd_pipe_new2()` returns `NULL` after allocation without obvious cleanup (possible leak unless backend handles it elsewhere).
  - Non-atomic `pipe->refcnt` relies entirely on `fence_lock` discipline.
- **Study notes:** Understand control buffer (`pipe->control_mem`) because BO idleness and userspace fence checks depend on it.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_priv.h`
- **Purpose:** Internal shared definitions/macros/types for freedreno DRM backend implementation.
- **Important symbols/config:**
  - Global locks/size externs, constants (`SUBALLOC_ALIGNMENT`, `RING_FLAGS`, heap block size).
  - Internal structs: `fd_device`, `fd_pipe`, `fd_submit`, `fd_bo_cache`, `fd_bo_heap`, function vtables.
  - Dynamic-array macros (`DECLARE_ARRAY`, `APPEND`) and list iteration helpers.
  - Valgrind instrumentation helpers (`VG_BO_*`).
- **Dependencies:** libdrm, Mesa util primitives, ringbuffer/dev-info headers.
- **Integration role:** Common private contract tying together BO/cache/heap/pipe/submit/ringbuffer implementations.
- **Risks:** Macro-heavy patterns and shared mutable state increase coupling; lock rules are mostly implicit in comments/asserts.
- **Study notes:** This is the best “map” file; read before diving into individual `.c` files.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_ringbuffer.c`
- **Purpose:** Generic submit/ringbuffer wrapper logic above backend-specific ringbuffer implementations.
- **Important symbols/config:**
  - Submit lifecycle: `fd_submit_new/ref/del/flush`.
  - Ring allocation from submit: `fd_submit_new_ringbuffer()` with flag sanity assertions.
  - Object ring constructors: `fd_ringbuffer_new_object()`, `fd_ringbuffer_new_shareable_object()`.
- **Dependencies:** pipe/device ref APIs, backend `submit_funcs`/`ringbuffer` funcs.
- **Integration role:** Thin common glue; backend does heavy lifting.
- **Risks:** Assumes backend init success and valid function pointers; minimal local validation beyond flags/asserts.
- **Study notes:** Use this as top-level entry before studying `ringbuffer_sp.c` or msm/virtio ringbuffer backends.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_ringbuffer.h`
- **Purpose:** Ringbuffer API, core structs, PM4 emit helpers/macros, reloc helpers, and inline ref/unref primitives.
- **Important symbols/config:**
  - `enum fd_ringbuffer_flags`, `struct fd_ringbuffer`, `struct fd_ringbuffer_funcs`.
  - Inline emit helpers (`OUT_RING`, `OUT_PKT*`, `OUT_RELOC`, `BEGIN_RING`) and size/state helpers.
  - Refcount helpers (`ref`, `unref`) with zombie assertions.
- **Dependencies:** PM4 headers, hardware common defs, BO API (`fd_bo_get_iova`, `fd_bo_size`).
- **Integration role:** Shared command-stream writing DSL used across freedreno backend code.
- **Risks:** Heavy inline macro usage can hide bounds/protocol mistakes; correctness depends on caller sequencing (`BEGIN_RING` etc.).
- **Study notes:** Distinguish object vs submit ringbuffer usage patterns; many invariants are flag-driven.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_ringbuffer_sp.c`
- **Purpose:** Softpin submit/ringbuffer implementation focused on lower CPU overhead by avoiding classic reloc tables.
- **Important symbols/config:**
  - BO tracking/dedup: `check_append_bo()`, `check_append_suballoc_bo()`, pointer hash tables, `bo->idx` fast-path.
  - Submit flush pipeline: `fd_submit_sp_flush_prep()`, deferred merge logic, threaded execute/cleanup jobs.
  - Deferred policy: `should_defer()`, `flush_deferred_submits()`, explicit/implicit sync heuristic interactions.
  - Ringbuffer object/non-object attach/reloc paths and 32/64-bit function tables.
- **Dependencies:** `freedreno_ringbuffer_sp.h`, util hash/slab/queue/sync, global locks (`submit_lock`, `fence_lock`), reloc template header.
- **Integration role:** Main execution backend for softpin-capable paths; coordinates batching, fence wiring, and BO attachment.
- **Risks:**
  - Concurrency and ordering are complex (deferred submits, queue jobs, condvar wait, multiple lock domains).
  - `bo->idx` cache assumes per-submit thread confinement; violations can corrupt BO table assumptions.
- **Study notes:** Follow one submit through `fd_submit_sp_flush()` and deferred merge to understand performance strategy and sync semantics.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_ringbuffer_sp.h`
- **Purpose:** Private declarations for softpin submit/ringbuffer structures and APIs.
- **Important symbols/config:**
  - `fd_submit_sp` arrays (`bos`, `suballoc_bos`), hash tables, ring slab pool, deferred flush state.
  - `fd_ringbuffer_sp` union layout for object vs submit-owned ring usage.
  - Entry points: `fd_submit_sp_new`, `fd_pipe_sp_flush`, ringpool init/fini, object allocator.
- **Dependencies:** `freedreno_priv.h`, `freedreno_ringbuffer.h`, util hash/slab/os helpers.
- **Integration role:** Structural contract consumed by `freedreno_ringbuffer_sp.c`.
- **Risks:** Union-based representation is compact but easy to misuse if flag/state invariants are broken.
- **Study notes:** Keep flags (`_FD_RINGBUFFER_OBJECT`, `FD_RINGBUFFER_STREAMING`, `FD_RINGBUFFER_GROWABLE`) in mind when reading implementation branches.

### `sources/graphics/mesa/src/freedreno/drm/freedreno_ringbuffer_sp_reloc.h`
- **Purpose:** Template-style shared implementation of reloc emit/attach helpers for 32-bit and 64-bit pointer-size variants.
- **Important symbols/config:**
  - `PTRSZ` + `X()` macro indirection to generate `_32`/`_64` symbols.
  - Common emit path: `emit_reloc_common`; object/non-object reloc and reloc-ring wrappers.
- **Dependencies:** Included twice from `freedreno_ringbuffer_sp.c` with `PTRSZ` set.
- **Integration role:** Reduces duplicate code while producing architecture-specific inline/static functions.
- **Risks:** Macro-template patterns are brittle for refactors/debugging and can obscure symbol origin.
- **Study notes:** Expand mentally as two generated implementations; check callers in ring function tables.

### `sources/graphics/mesa/src/freedreno/drm/meson.build`
- **Purpose:** Build wiring for `libfreedreno_drm` static library, optional perfetto/virtio features, and source aggregation.
- **Important symbols/config:**
  - Source sets for core, msm, virtio (`libfreedreno_drm_*_files`).
  - Conditional deps/flags: `with_perfetto`, `freedreno_kmds.contains('virtio')`.
  - Always includes `freedreno_drm_perfetto.h` (real or stub path compatibility).
- **Dependencies:** `dep_libdrm`, `dep_valgrind`, `idep_mesautil`, optional `dep_perfetto`, virtio includes/libs.
- **Integration role:** Defines feature matrix at build time; strongly affects available runtime paths.
- **Risks:** Build-flag combinations can change behavior substantially (e.g., perfetto no-op stubs, no virtio backend compiled).
- **Study notes:** For behavior discrepancies across environments, check this file first for compile-time feature gating.

