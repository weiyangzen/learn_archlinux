# Research: sources/graphics/mesa/src/util/register_allocate_internal.h

Source group: `group-021770-849f03dc7f47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/util/register_allocate.c`
- Purpose: Full graph-coloring register allocator implementation (class-aware pq test, simplify/select phases, optional spilling support).
- Important symbols/config: `ra_regs`, `ra_class`, `ra_graph`; conflict builders (`ra_add_reg_conflict`, transitive variants); finalize (`ra_set_finalize`) precomputes `q(B,C)`; allocation pipeline (`ra_simplify`, `ra_select`, `ra_allocate`); optional `round_robin`; callback policy via `ra_set_select_reg_callback`.
- Dependencies: `ralloc`, `blob` serializer, `util/bitset.h`, `u_math.h`, internal structs from `register_allocate_internal.h`.
- Integration role: Backend utility used by compiler passes that provide interference edges/classes and consume assigned physical registers.
- Risks: `ra_set_finalize` must run after class/conflict setup; contiguous and non-contiguous class modes are mutually constrained; forced regs/spill costs must be set before allocation; many correctness assumptions are `assert`-guarded.
- Study notes: Adjacency bit indexing compresses upper triangle; optimistic coloring fallback picks min `q_total`; spill heuristic is benefit/cost over currently relevant nodes.

### `sources/graphics/mesa/src/util/register_allocate.h`
- Purpose: Public API for register-set construction, interference-graph construction, allocation, and spill selection.
- Important symbols/config: `NO_REG`; class/graph setup APIs; custom selector callback `ra_select_reg_callback`.
- Dependencies: `util/bitset.h`, forward declarations for `blob` and `blob_reader`.
- Integration role: Stable interface used by drivers/compiler backends without exposing allocator internals.
- Risks: API contract requires class assignment before adding interference; finalize must happen before allocation.
- Study notes: Header docs explicitly describe performance expectation (`ra_set_finalize` expensive, intended once per backend init).

### `sources/graphics/mesa/src/util/register_allocate_internal.h`
- Purpose: Internal data layout for allocator state and temporary scratch structures.
- Important symbols/config: `ra_list`, `ra_reg`, `ra_class` (`p`, `q`, `contig_len`), `ra_node`, `ra_node_extra` (`spill_cost`, `forced_reg`), `ra_graph.tmp` bitsets/stacks.
- Dependencies: `util/bitset.h`, `util/u_dynarray.h`.
- Integration role: Shared internal contract between implementation pieces; not part of external API.
- Risks: Tight coupling to algorithm invariants (symmetry of adjacency, `q_total` updates, stack bitsets); misuse can silently corrupt allocation quality.
- Study notes: C++ compatibility shim renames `class` token.

### `sources/graphics/mesa/src/util/rgtc.c`
- Purpose: Instantiates RGTC encode/fetch implementations for unsigned and signed 8-bit channel types.
- Important symbols/config: Macro-templated inclusion of `texcompress_rgtc_tmp.h` with `TAG`, `TYPE`, `T_MIN`, `T_MAX`.
- Dependencies: `macros.h`, `rgtc.h`, template file.
- Integration role: Single compilation unit generating two function families (`util_format_unsigned_*`, `util_format_signed_*`).
- Risks: Template-style macro inclusion is fragile if shared template changes assumptions.
- Study notes: `RGTC_DEBUG` is defined but disabled (`0`).

### `sources/graphics/mesa/src/util/rgtc.h`
- Purpose: Declarations for RGTC fetch/encode helpers (signed and unsigned variants).
- Important symbols/config: `util_format_*_fetch_texel_rgtc`, `util_format_*_encode_rgtc_ubyte`.
- Dependencies: None beyond standard types.
- Integration role: Used by texture format handling paths.
- Risks: API uses raw pointers and fixed 4x4 block conventions; caller must pass correct strides/types.
- Study notes: Signed and unsigned APIs are separate, not polymorphic.

### `sources/graphics/mesa/src/util/rounding.h`
- Purpose: Inline round-to-even helpers with SIMD fast paths and scalar fallbacks.
- Important symbols/config: `_mesa_roundevenf`, `_mesa_roundeven`, `_mesa_lroundevenf`, `_mesa_lroundeven`, `_mesa_i64roundevenf`; SSE4.1 `_MM_FROUND_NO_EXC` usage.
- Dependencies: `<math.h>`, `util/detect_arch.h`, x86 SIMD headers conditionally.
- Integration role: Shared numeric primitive used by code needing deterministic round-even behavior.
- Risks: Assumes default FP rounding mode for `rint*/lrint*` fallbacks; architecture/`long` size branches must stay correct.
- Study notes: Explicitly avoids raising inexact exception in SIMD path.

### `sources/graphics/mesa/src/util/rwlock.c`
- Purpose: Cross-platform wrapper implementation for read-write locks.
- Important symbols/config: `u_rwlock_*` APIs map to Windows SRWLock or pthread rwlock.
- Dependencies: `rwlock.h`; Windows API or pthreads.
- Integration role: Uniform synchronization primitive for utility and driver code.
- Risks: Different platform semantics/fairness may vary; Windows branch no-op destroy.
- Study notes: Static size assertion enforces `u_rwlock` binary compatibility with `SRWLOCK`.

### `sources/graphics/mesa/src/util/rwlock.h`
- Purpose: Public rwlock wrapper type and function prototypes.
- Important symbols/config: `struct u_rwlock` stores opaque Windows pointer wrapper or `pthread_rwlock_t`.
- Dependencies: pthread headers when `HAVE_PTHREAD`.
- Integration role: Platform-neutral synchronization API boundary.
- Risks: ABI depends on compile-time platform flags.
- Study notes: Keeps C linkage for C++ users.

### `sources/graphics/mesa/src/util/set.c`
- Purpose: Open-addressing hash set implementation with tombstones, double-hash probing, resize/rehash.
- Important symbols/config: reserved `deleted_key`; `hash_sizes[]` table with `size/rehash` and precomputed fast-mod magic; core ops `_mesa_set_*`.
- Dependencies: `hash_table.h`, `fast_urem_by_const.h`, `ralloc`, `macros.h`, `set.h`.
- Integration role: Generic utility container used broadly for pointer and u32 key sets.
- Risks: Reserved key values (`NULL`, tombstone) are invalid user keys; insertion may invalidate iterators/pointers; O(table_size) iteration.
- Study notes: Growth policy starts at 19 slots (for 16 max entries) to reduce early realloc churn; provides copy/clone and pre-hashed APIs.

### `sources/graphics/mesa/src/util/set.h`
- Purpose: Set data structure declarations, layout, and iteration macros.
- Important symbols/config: `struct set`, `struct set_entry`, `set_foreach`, `set_foreach_remove`.
- Dependencies: stdint/stdbool.
- Integration role: Public container API for util/drivers.
- Risks: `set_foreach` safe for deletion but not insertion; struct layout warning around `_initial_storage` indicates copy assumptions.
- Study notes: `_initial_storage[19]` matches first size tier.

### `sources/graphics/mesa/src/util/shader_stats.rnc`
- Purpose: Relax NG Compact schema defining shader stats metadata document structure.
- Important symbols/config: Root `shaderdb`; `family`/`isa` nesting; `stat` attrs (`name`, `display`, `count`, `more`, `hash`, `hidden`, `type` with default `"u32"`).
- Dependencies: Relax NG namespace annotation for defaults.
- Integration role: Validation/spec for shader stats catalog used by tooling/reporting.
- Risks: Schema allows freeform text descriptions; consumers must still enforce semantic consistency.
- Study notes: `type` supports numeric, bool, and string kinds.

### `sources/graphics/mesa/src/util/shader_stats.xml`
- Purpose: Concrete stats catalog per ISA/family (Adreno, AGX2, Pan variants, AMD, Intel, etc.).
- Important symbols/config: Many `stat` entries with display aliases, type hints, and “more is better” flags.
- Dependencies: Intended to conform to `shader_stats.rnc`.
- Integration role: Central metadata for shader-db style reporting/UI formatting.
- Risks: Human-maintained catalog can drift from producer code names; mixed families/ISAs require stable naming contracts.
- Study notes: Includes hash-marked stats (e.g., AMD/Intel hashes) and hidden/internal ones.

### `sources/graphics/mesa/src/util/simple_mtx.c`
- Purpose: Non-futex fallback implementation pieces for `simple_mtx`.
- Important symbols/config: `_simple_mtx_plain_init_once`, `simple_mtx_init`, `simple_mtx_destroy` under `#if !UTIL_FUTEX_SUPPORTED`.
- Dependencies: `simple_mtx.h`, C11 threads.
- Integration role: Completes lazy-init path when futex fast mutex is unavailable.
- Risks: `destroy` is conditional on once flag; misuse before init relies on lazy path.
- Study notes: Keeps ABI/API consistent across futex and non-futex builds.

### `sources/graphics/mesa/src/util/simple_mtx.h`
- Purpose: Fast mutex abstraction; futex-based lock for supported platforms with C11 fallback.
- Important symbols/config: `simple_mtx_t`, `SIMPLE_MTX_INITIALIZER`; futex mutex3 algorithm (`val` states 0/1/2); valgrind annotations; fallback uses `util_call_once`.
- Dependencies: `util/futex.h`, atomics, `u_call_once`, optionally `c11/threads.h`.
- Integration role: Hot-path synchronization primitive used across util components.
- Risks: Non-recursive by design; incorrect init/destroy sequencing can trigger assertions in debug builds.
- Study notes: OpenCL builds get dummy type only to satisfy header inclusion.

### `sources/graphics/mesa/src/util/slab.c`
- Purpose: Slab allocator for fixed-size objects with parent/child pools and cross-pool free migration.
- Important symbols/config: `slab_parent_pool`, `slab_child_pool`; element/page headers; orphan handling via owner LSB tag; APIs `slab_alloc`, `slab_free`, `slab_destroy_child`.
- Dependencies: `slab.h`, `u_atomic.h`, `simple_mtx`.
- Integration role: Low-overhead allocation strategy where object size is uniform and allocation pressure is high.
- Risks: Same-child operations are single-threaded by contract; cross-child free path depends on parent mutex and atomic owner re-read; incorrect pool lifetime can orphan pages.
- Study notes: Debug magic markers detect double-free/use-after-free patterns in debug builds.

### `sources/graphics/mesa/src/util/slab.h`
- Purpose: Public slab allocator API and pool structs.
- Important symbols/config: parent/child split, migrated list semantics, convenience `slab_mempool`.
- Dependencies: `simple_mtx.h`.
- Integration role: Enables both explicit multi-child setup and single parent+child convenience use.
- Risks: Callers must obey threading contract (`slab_alloc/free` not concurrent on same child).
- Study notes: Header docs explicitly call cross-child free allowed but discouraged (performance).

### `sources/graphics/mesa/src/util/softfloat.c`
- Purpose: Modified Berkeley SoftFloat routines implementing selected operations, mostly round-to-zero semantics.
- Important symbols/config: public ops `_mesa_double_add_rtz`, `_mesa_double_sub_rtz`, `_mesa_double_mul_rtz`, `_mesa_double_fma_rtz`, `_mesa_float_fma_rtz`, `_mesa_double_to_f32`, `_mesa_float_to_half_rtz_slow`; many helper bit-manipulation/jam/normalize routines.
- Dependencies: `rounding.h`, `bitscan.h`, `softfloat.h`.
- Integration role: Deterministic software FP path for platforms/paths needing specific rounding and behavior control.
- Risks: Intentionally diverges from full IEEE signaling/flags handling; manual bit arithmetic is complex and easy to regress.
- Study notes: Endianness is abstracted via index macros; comments state validation against Berkeley TestFloat on x86_64.

### `sources/graphics/mesa/src/util/softfloat.h`
- Purpose: Public declarations for modified softfloat helpers.
- Important symbols/config: Function prototypes for RTZ ops and conversion helpers.
- Dependencies: `<stdbool.h>`, `<stdint.h>`.
- Integration role: Interface for consumers that need software-defined floating-point behavior.
- Risks: API naming implies RTZ; callers must not assume full IEEE exception semantics.
- Study notes: Clear provenance/licensing from Berkeley SoftFloat.

### `sources/graphics/mesa/src/util/sparse_array.c`
- Purpose: Thread-safe, lock-free, auto-growing sparse array and optional lock-free free-list utilities.
- Important symbols/config: Pointer-tagged node handles (`level` in low bits via 64-byte alignment), CAS install helper `_util_sparse_array_set_or_free_node`, `util_sparse_array_get`, free-list head versioning in high 32 bits.
- Dependencies: `sparse_array.h`, `os_memory.h`, atomics.
- Integration role: Stable-address storage indexed by large sparse `uint64_t` spaces, safe under concurrent access.
- Risks: Memory only grows until finish; correctness relies on alignment/tag assumptions and atomic CAS loops.
- Study notes: Root growth is incremental (one level at a time) to simplify races and cleanup.

### `sources/graphics/mesa/src/util/sparse_array.h`
- Purpose: API and data structures for sparse array + free-list.
- Important symbols/config: `util_sparse_array` (elem size, node-size log2, root), `util_sparse_array_free_list` (ABA-resistant 64-bit head + sentinel).
- Dependencies: C11 threads header, atomics, math/macros utilities.
- Integration role: Public contract for concurrent sparse index allocation/storage patterns.
- Risks: Free-list requires correct `next_offset` embedding and sentinel discipline.
- Study notes: Header documents key guarantees: stable pointers, thread safety, lock-free tree growth.

### `sources/graphics/mesa/src/util/sparse_bitset.h`
- Purpose: Sparse bitset container with RB-tree-backed chunk nodes and optional small-set dense mode.
- Important symbols/config: Node size constants (`1024` bits per node), `u_sparse_bitset_*` APIs, compare/dup/merge/count/free, iteration macro `U_SPARSE_BITSET_FOREACH_SET`.
- Dependencies: `rb_tree.h`, `bitset.h`, `ralloc.h`.
- Integration role: Efficient representation when set bits are clustered/scattered over huge index space.
- Risks: `U_SPARSE_BITSET_SMALL_SET_THRESHOLD` is `0` here, effectively disabling small-set path unless changed; tree nodes are not pruned on clear unless explicit cleanup.
- Study notes: Iteration logic supports both dense and sparse representations transparently.

### `sources/graphics/mesa/src/util/stack_array.h`
- Purpose: Macro utility for small-on-stack / big-on-heap temporary arrays.
- Important symbols/config: `STACK_ARRAY_SIZE` (8), `STACK_ARRAY(...)`, `STACK_ARRAY_FINISH(...)`.
- Dependencies: `<stdlib.h>`.
- Integration role: Reduces heap traffic for tiny temporaries while supporting larger dynamic sizes.
- Risks: Manual `STACK_ARRAY_FINISH` required; uninitialized stack memory warning caveat documented.
- Study notes: Header comment warns against “fixing” with blanket zero-init due to cost and usage patterns.

### `sources/graphics/mesa/src/util/streaming-load-memcpy.c`
- Purpose: Copy routine optimized for uncached/streaming reads using non-temporal loads where available.
- Important symbols/config: `util_streaming_load_memcpy`; SSE4.1 path uses `_mm_stream_load_si128`; AArch64 GCC path uses `ldnp/stp` asm loop; alignment and feature checks fallback to `memcpy`.
- Dependencies: CPU capability detection (`u_cpu_detect.h`), arch/compiler macros, SIMD headers.
- Integration role: Performance utility for specific memory-copy scenarios where standard memcpy is suboptimal.
- Risks: Gains are workload/hardware dependent; strict source/destination co-alignment requirement for fast path.
- Study notes: Handles misaligned prologue and tail with regular `memcpy`.

### `sources/graphics/mesa/src/util/streaming-load-memcpy.h`
- Purpose: Declaration for streaming-load memcpy helper.
- Important symbols/config: `util_streaming_load_memcpy(void *restrict dst, void *restrict src, size_t len)`.
- Dependencies: `<stdlib.h>`.
- Integration role: Public entry point to optimized copy routine.
- Risks: Caller must honor `restrict` contract.
- Study notes: Header documents non-temporal load intent.

### `sources/graphics/mesa/src/util/string_buffer.c`
- Purpose: Growable string builder implementation based on `ralloc`.
- Important symbols/config: `ensure_capacity`, `_mesa_string_buffer_create`, append APIs, `vprintf`/`printf` appenders.
- Dependencies: `string_buffer.h`, `ralloc`.
- Integration role: Utility for incremental string construction in diagnostics/tooling/codegen text paths.
- Risks: Capacity doubling can overflow if lengths approach `uint32_t` limits; `vprintf` retries only twice and depends on `ensure_capacity` success.
- Study notes: Maintains NUL-termination invariant after every mutation.

### `sources/graphics/mesa/src/util/string_buffer.h`
- Purpose: Public string-buffer struct, inline helpers, and append/printf API.
- Important symbols/config: `_mesa_string_buffer` fields (`buf`, `length`, `capacity`), clear/crimp/destroy helpers.
- Dependencies: `ralloc.h`, `u_string.h`, std headers.
- Integration role: Lightweight mutable string utility in C code.
- Risks: `crimp_to_fit` currently reallocates with old capacity argument then sets `capacity = length+1`; worth double-checking intent/implementation mismatch.
- Study notes: API is explicit about ownership (`ralloc`-managed).

### `sources/graphics/mesa/src/util/strndup.c`
- Purpose: Windows-only fallback implementation of `strndup`.
- Important symbols/config: `strndup(const char *str, size_t max)` under `#if defined(_WIN32)`.
- Dependencies: `strndup.h`, C runtime (`strnlen`, `calloc`, `memcpy`).
- Integration role: Portability shim for platforms missing POSIX `strndup`.
- Risks: Allocation failure returns `NULL`; behavior depends on `strnlen` availability in target CRT.
- Study notes: Returns always NUL-terminated copy.

### `sources/graphics/mesa/src/util/strndup.h`
- Purpose: Conditional declaration of Windows fallback `strndup`.
- Important symbols/config: Declares only on `_WIN32`.
- Dependencies: `<stdlib.h>`, `<string.h>`.
- Integration role: Avoids symbol conflicts on non-Windows platforms where native `strndup` exists.
- Risks: Inclusion behavior differs by platform; callers should not assume declaration everywhere.
- Study notes: C++ extern guards included.

### `sources/graphics/mesa/src/util/strtod.c`
- Purpose: Locale-stable wrappers for string-to-float parsing (`.` decimal separator).
- Important symbols/config: `_mesa_strtod`, `_mesa_strtof`; optional `_mesa_get_locale()` using one-time `newlocale("C")` and `strtod_l/strtof_l`.
- Dependencies: `strtod.h`, `u_call_once.h`, libc locale APIs conditionally.
- Integration role: Ensures parser behavior independent of process locale.
- Risks: Feature-macro dependent paths (`_GNU_SOURCE`, `HAVE_STRTOD_L`, `HAVE_STRTOF`) can diverge across platforms.
- Study notes: Locale object is lazily initialized once and freed at process exit.

### `sources/graphics/mesa/src/util/strtod.h`
- Purpose: Declarations for locale-stable parse wrappers.
- Important symbols/config: `_mesa_strtod`, `_mesa_strtof`.
- Dependencies: None beyond C linkage guards.
- Integration role: Public utility interface for numeric parsing.
- Risks: None obvious in header; behavior details are implementation-dependent by build flags.
- Study notes: Designed as drop-in wrapper around libc parsing APIs.

