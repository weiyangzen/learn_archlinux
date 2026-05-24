# Research: sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_buffer_fenced.c

Source group: `group-020991-00c732bb9123`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_buffer.h`
- **Purpose:** Core pipebuffer abstraction: common buffer metadata (`pb_buffer_lean`), virtual ops table (`pb_vtbl`), usage flags, and inline dispatch helpers (`pb_map`, `pb_validate`, `pb_fence`, etc.).
- **Important symbols/config:** `enum pb_usage_flags` (CPU/GPU read-write, nonblocking, unsynchronized, persistent), `PB_USAGE_ALL`, `pb_desc` (alignment + usage), `pb_size` (`uint64_t`), `pb_check_alignment`, `pb_check_usage`.
- **Dependencies:** Gallium/Mesa utility headers (`u_inlines`, `u_debug`, `p_defines`) and `pipe_reference` refcount model.
- **Integration role:** Foundation interface used by all higher-level managers (fenced/cache/slab/mm/debug/validate). Wrappers depend on these inline calls instead of touching vtables directly.
- **Risks:** Strict contract assumptions (valid refs, correct usage bits). `pb_reference*` require careful NULL handling by callers and rely on refcount semantics; misuse can cause lifetime bugs.
- **Study notes:** Read this first, then follow each manager’s `pb_vtbl` implementation to see how behavior is layered.

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_buffer_fenced.c`
- **Purpose:** Implements a fencing decorator manager that delays reuse/destruction until GPU fences signal; can spill to CPU memory under pressure.
- **Important symbols/config:** `struct fenced_manager`, `struct fenced_buffer`, dual lists (`fenced`/`unfenced`), `max_buffer_size`, `max_cpu_total_size`, `fenced_manager_check_signalled_locked`, `fenced_buffer_create_gpu_storage_locked`, `fenced_buffer_finish_locked`.
- **Dependencies:** `pb_manager` provider chain, `pb_fence_ops` backend hooks, `pb_validate` flow, Mesa list + mutex primitives.
- **Integration role:** Sits between clients and provider allocator; enforces synchronization and memory-pressure fallback (GPU BO <-> CPU shadow copy).
- **Risks:** Locking complexity with unlock/relock during waits; state may change mid-wait. Data migration path adds copy cost and coherency hazards if map/validate sequencing is wrong.
- **Study notes:** Trace lifecycle: create -> validate -> fence -> signaled removal; then analyze spill/recover path (`copy_storage_to_cpu/gpu`) for performance impact.

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_buffer_fenced.h`
- **Purpose:** Declares fence operation interface required by fenced buffer manager.
- **Important symbols/config:** `struct pb_fence_ops` with `fence_reference`, `fence_signalled`, `fence_finish`, `destroy`.
- **Dependencies:** `pipe_fence_handle` type from Gallium winsys/driver side.
- **Integration role:** Adapter boundary: fenced manager is generic, while driver/winsys provides fence implementation.
- **Risks:** Incorrect `fence_reference` ownership or inconsistent `signalled/finish` semantics can break lifetime and synchronization guarantees.
- **Study notes:** Compare driver-specific `pb_fence_ops` implementations to verify they match expected return conventions (`0 == success/signaled`).

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_bufmgr.h`
- **Purpose:** Public interface for buffer manager “factory” chain.
- **Important symbols/config:** `struct pb_manager` (`destroy`, `create_buffer`, `flush`, optional `is_buffer_busy`), constructors for `mm`, `slab`, `cache`, `fenced`, `debug`.
- **Dependencies:** Base buffer API (`pb_buffer.h`), fence ops forward declaration.
- **Integration role:** Composition point for manager stacking (provider -> fenced -> cache/debug/slab, etc.).
- **Risks:** Provider ownership conventions differ by manager; wrong destroy ordering can leak or double-destroy.
- **Study notes:** Keep a diagram of manager chains used by each winsys/driver to reason about behavior and hot-path overhead.

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_bufmgr_cache.c`
- **Purpose:** Wrapper manager adding delayed-destruction cache around provider buffers.
- **Important symbols/config:** `pb_cache_buffer` wrapper, `pb_cache_manager`, `pb_cache_manager_create_buffer`, `pb_cache_manager_remove_buffer`, `_pb_cache_buffer_destroy`, `pb_cache_can_reclaim_buffer`.
- **Dependencies:** Generic cache core (`pb_cache.*`), provider manager, `is_buffer_busy` or map-with-`PB_USAGE_DONTBLOCK` fallback.
- **Integration role:** Reuses recently freed buffers to reduce allocation churn and fragmentation.
- **Risks:** Busy detection fallback via mapping may be backend-sensitive; cached wrappers must preserve alignment/usage invariants.
- **Study notes:** Pair-read with `pb_cache.c` to separate policy (this file) from cache mechanics (core file).

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_bufmgr_debug.c`
- **Purpose:** Debug-only manager (`#if MESA_DEBUG`) to detect underflow/overflow and mapped-while-validated misuse.
- **Important symbols/config:** `pb_debug_buffer`, canary regions (`underflow_size`, `overflow_size`), `random_pattern`, `pb_debug_buffer_check`, stack capture (`debug_backtrace_capture/dump`).
- **Dependencies:** Provider manager with CPU-readable/writable mapping; debug/backtrace utilities.
- **Integration role:** Diagnostic decorator for memory corruption and lifecycle violations in buffer users.
- **Risks:** Significant overhead from extra memory, frequent map/unmap checks, backtrace capture; behavior differs in non-debug builds (pass-through).
- **Study notes:** Useful when triaging silent corruption; focus on emitted backtraces and map-count warnings first.

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_bufmgr_mm.c`
- **Purpose:** Suballocator manager over one large backing buffer using legacy `u_mm` allocator.
- **Important symbols/config:** `mm_pb_manager` (`heap`, persistent `map`, `align2`), `mm_buffer` with `mem_block`, `u_mmAllocMem/u_mmFreeMem`.
- **Dependencies:** Upstream provider for big backing BO, `u_mm` heap allocator, base buffer API.
- **Integration role:** Provides many small virtual buffers from one large BO; forwards validate/fence to parent BO.
- **Risks:** Single mapped backing storage; no flush_ctx remap propagation (`XXX` comment). Alignment constraints fixed at manager creation.
- **Study notes:** Track offset translation in `get_base_buffer`; this is key for relocation correctness.

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_bufmgr_slab.c`
- **Purpose:** Slab allocator for fixed-size suballocations and range manager that dispatches to power-of-two slab buckets.
- **Important symbols/config:** `pb_slab_manager`, `pb_slab`, `pb_slab_buffer`, `pb_slab_create`, `pb_slab_range_manager_create_buffer`.
- **Dependencies:** Provider manager, persistent mapped slab BOs (`PB_USAGE_PERSISTENT`), list/mutex utilities.
- **Integration role:** Fast allocation path for small/medium buffers; falls back to provider for larger requests.
- **Risks:** Persistent mapping requirement may not fit all backends. Destroy path notes TODO for cleanup of outstanding allocations.
- **Study notes:** Understand two levels: single-size slab manager and multi-bucket range manager; check how `bufSize/slabSize/desc` are chosen by callers.

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_cache.c`
- **Purpose:** Generic, thread-safe cache core for reclaimed buffers with timeout and size/usage/alignment matching.
- **Important symbols/config:** `pb_cache_add_buffer`, `pb_cache_reclaim_buffer`, `pb_cache_release_all_buffers`, `time_timeout_ms`, `size_factor`, `bypass_usage`, `max_cache_size`, per-bucket lists.
- **Dependencies:** `pb_cache_entry` embedding contract, external destroy/can_reclaim callbacks, OS time utilities.
- **Integration role:** Shared cache engine used by cache manager and potentially driver-specific BO caches.
- **Risks:** Time-based heuristics and busy short-circuiting can reduce hit rate. Must keep `offsetof_pb_cache_entry` consistent with embedding struct layout.
- **Study notes:** Follow reclaim search order: expired segment first (with cleanup), then hot segment; this explains latency vs reuse tradeoff.

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_cache.h`
- **Purpose:** Declarations for generic buffer cache structs and API.
- **Important symbols/config:** `pb_cache_entry` (list node + timestamp + bucket), `pb_cache` state (mutex, bucket array, limits, callbacks).
- **Dependencies:** `pb_buffer_lean`, simple mutex, list utilities.
- **Integration role:** Contract header for embedding cache entries in wrapper/driver BO objects.
- **Risks:** Incorrect embedding or wrong bucket index usage breaks cache integrity.
- **Study notes:** Validate `bucket_index` strategy in each consumer; single-bucket users still use same API.

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_validate.c`
- **Purpose:** Collects buffers for a submission, validates them for GPU access, then fences and releases them after submit.
- **Important symbols/config:** `struct pb_validate`, `pb_validate_add_buffer`, `pb_validate_validate`, `pb_validate_fence`, optional hash-table dedup (`ht`, `already_present`).
- **Dependencies:** `pb_buffer` ops (`validate`, `fence`, `reference`), Mesa hash table utility.
- **Integration role:** Central submission-time orchestration between command stream construction and fence assignment.
- **Risks:** Partial-validate rollback depends on per-buffer invalidate behavior (`pb_validate(buf, NULL, 0)`). Growth/reallocation path must preserve indices used in hash map.
- **Study notes:** Important sequencing invariant: `add_buffer*` -> `validate` before submit -> `fence` immediately after submit.

---

### `sources/graphics/mesa/src/gallium/auxiliary/pipebuffer/pb_validate.h`
- **Purpose:** Public API for validation list lifecycle and submission hooks.
- **Important symbols/config:** Opaque `pb_validate`, add/foreach/validate/fence/create/destroy APIs.
- **Dependencies:** `pb_usage_flags`, `pipe_error`, `hash_table` forward declaration.
- **Integration role:** Thin interface consumed by higher-level winsys/cs code during batch assembly and flush.
- **Risks:** Caller must pass only GPU usage bits to add/validate paths; misuse leads to assertion/runtime errors in implementations.
- **Study notes:** Pair with `pb_validate.c` and `fenced_buffer_validate/fence` to understand full submission synchronization chain.

