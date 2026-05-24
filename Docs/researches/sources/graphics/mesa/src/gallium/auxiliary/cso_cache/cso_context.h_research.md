# Research: sources/graphics/mesa/src/gallium/auxiliary/cso_cache/cso_context.h

Source group: `group-020969-7c0ffb121b00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/cso_cache/cso_cache.c`
- Purpose: Implements the generic CSO cache lifecycle (init/insert/find/sanitize/delete) for fixed Gallium state classes.
- Important symbols/config:
  - `cso_delete_state`: default destructor dispatching to `pipe_context->delete_*_state`.
  - `sanitize_cb`: default eviction policy; trims when over `max_size` by removing overflow plus ~25% extra.
  - `cso_insert_state`, `cso_hash_find_data_from_template`, `cso_set_maximum_cache_size`.
  - Default `max_size = 4096`.
- Dependencies:
  - `cso_hash` for bucketed storage/iteration.
  - `pipe_context` delete callbacks for driver state handles.
  - `u_memory` allocation helpers.
- Integration role: Base cache engine used by higher-level `cso_context`; supports pluggable sanitize and delete callbacks.
- Risks:
  - Eviction is effectively pseudo-random (`first_node` walk), not LRU; hot entries can be dropped.
  - No internal locking; assumes single-threaded/external synchronization.
  - Uses hash+memcmp matching; correctness depends on consistent key-size/template layout.
- Study notes:
  - Cache stores wrapper structs (`cso_blend`, etc.) containing both canonical state copy and driver handle.
  - Deinit path is explicit: `cso_delete_all` per type, then `cso_hash_deinit`.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/cso_cache/cso_cache.h`
- Purpose: Public API/types for CSO cache objects and lookup helpers.
- Important symbols/config:
  - `enum cso_cache_type`: `RASTERIZER`, `BLEND`, `DEPTH_STENCIL_ALPHA`, `SAMPLER`, `VELEMENTS`.
  - `struct cso_cache`: per-type hashes, `max_size`, callback hooks.
  - State wrappers (`cso_blend`, `cso_sampler`, `cso_velements`, etc.).
  - Inline helpers: `cso_construct_key` (XOR of 32-bit words), `cso_find_state_template`.
- Dependencies:
  - Gallium `pipe/p_context.h`, `pipe/p_state.h`.
  - `cso_hash.h` (iterator-by-value requirement).
- Integration role: Contract layer between cache users (`cso_context` and possible other frontends) and hash backend.
- Risks:
  - `cso_construct_key` is lightweight and collision-prone by design; must pair with `memcmp`.
  - Requires key sizes divisible by 4 (`assert`), so callers must keep template serialization aligned.
- Study notes:
  - API explicitly supports custom sanitize/delete policies; default behavior is not mandatory.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/cso_cache/cso_context.c`
- Purpose: High-level Gallium state manager that wraps cache + bind/save/restore logic and minimizes redundant driver binds.
- Important symbols/config:
  - `struct cso_context_priv`: current state, one-level saved state, sampler bookkeeping, stream-output refs, embedded `cso_cache`.
  - `cso_create_context`/`cso_destroy_context`/`cso_unbind_context`.
  - State setters: `cso_set_blend`, `cso_set_depth_stencil_alpha`, `cso_set_rasterizer`, sampler/vertex element APIs, shader-handle setters.
  - Save/restore APIs: `cso_save_state`/`cso_restore_state`, compute variants.
  - VBO path selection via `u_vbuf` and `draw_vbo` indirection.
- Dependencies:
  - Gallium `pipe_context` bind/create/draw hooks.
  - `u_vbuf`, `u_draw`, `u_framebuffer`, `u_threaded_context`, `tr_dump`.
  - `cso_cache` + `cso_hash`.
- Integration role:
  - Core frontend utility for “state object” reuse and temporary state override (meta-ops, blits, helper draws).
  - Bridges driver capabilities (GS/tess/compute/mesh/streamout) into conditional state handling.
- Risks:
  - Save/restore is 1-deep (`assert(saved_state == 0)`); nested usage must be externally serialized.
  - Sampler cache sanitize temporarily removes bound samplers by hash key only; hash collisions can make protection imprecise.
  - `cso_set_sampler` dereferences `set_sampler` result without NULL check (OOM path can crash).
  - No internal locking; assumes context-thread ownership.
- Study notes:
  - Uses partial key sizes for perf/semantic equivalence (`blend` RT0-only when independent blending disabled; sampler key may exclude `border_color_format` unless quirk demands full struct).
  - `cso_set_vertex_buffers_and_elements` can dynamically bypass `u_vbuf` to reduce CPU overhead on non-user VBs.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/cso_cache/cso_context.h`
- Purpose: Public CSO context API for Gallium frontends/drivers.
- Important symbols/config:
  - `struct cso_context` (`pipe`, selected `draw_vbo` entrypoint).
  - Context flags: `CSO_NO_USER_VERTEX_BUFFERS`, `CSO_NO_64B_VERTEX_BUFFERS`, `CSO_NO_VBUF`.
  - Unbind flags for restore-time cleanup (`CSO_UNBIND_*`).
  - State-save bitmasks (`CSO_BIT_*`) including graphics and compute subsets.
- Dependencies:
  - Gallium pipe headers and `cso_cache.h`.
- Integration role:
  - Defines canonical interface for cached state binding, draw helpers, and scoped save/restore.
- Risks:
  - Bitmask API is powerful but error-prone if caller saves/restores mismatched state sets.
  - Shader handles are uncached by design; caller must manage shader object lifetimes/cache separately.
- Study notes:
  - Inline `cso_draw_vbo` enforces important draw invariants with asserts before delegating to selected draw function.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/cso_cache/cso_hash.c`
- Purpose: Collision-capable hash table backend used by CSO cache/context.
- Important symbols/config:
  - Prime-ish bucket sizing via `primeForNumBits` and `prime_deltas`.
  - Dynamic growth/shrink: `cso_data_might_grow`, `cso_data_has_shrunk`, `cso_data_rehash`.
  - Core ops: `cso_hash_insert`, `cso_hash_take`, `cso_hash_erase`, `cso_hash_first_node`.
- Dependencies:
  - `u_memory` alloc/free, `util_bitcount`, debug helpers.
- Integration role:
  - Provides key-indexed storage where collision disambiguation is left to caller (`memcmp` over templates).
- Risks:
  - Not thread-safe.
  - `cso_hash_take(key)` removes first matching key only (not key+value), so callers relying on exact node identity must handle collisions carefully.
  - Iteration uses sentinel/end-node tricks; misuse beyond API contracts can break.
- Study notes:
  - Sentinel `end` is `hash` cast to `cso_node*`; buckets initialize to sentinel, enabling compact null-less traversal patterns.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/cso_cache/cso_hash.h`
- Purpose: Hash table declarations + inline iterator/navigation helpers.
- Important symbols/config:
  - `struct cso_node`, `struct cso_hash`, `struct cso_hash_iter`.
  - Inline APIs: `cso_hash_iter_is_null`, `cso_hash_iter_data`, `cso_hash_find_node`, `cso_hash_find`, `cso_hash_iter_next`.
- Dependencies:
  - `util/compiler.h` (`ALWAYS_INLINE`, likely `assert` via included chains).
- Integration role:
  - Thin, performance-oriented interface used heavily in CSO hot paths.
- Risks:
  - Iterator validity depends on table mutation discipline; erase/take can invalidate traversal state.
  - Key equality is integer-only at hash layer; caller must perform structural equality checks.
- Study notes:
  - Design intentionally exposes collision-chain iteration to let higher layers do precise template comparisons.

