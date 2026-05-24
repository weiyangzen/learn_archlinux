# Research: sources/graphics/mesa/src/util/process_shader_stats.py

Source group: `group-021769-18d35a8ca65e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/util/parson.c`
- **Purpose:** Vendored Parson 1.5.3 implementation for JSON parsing, mutation, validation, deep-copy, and serialization.
- **Important symbols/config:** `MAX_NESTING`, `STARTING_CAPACITY`, object hash table internals (`cells/hash/names/values`), global knobs (`parson_malloc/free`, `parson_escape_slashes`, `parson_float_format`, `parson_number_serialization_function`), UTF-8/UTF-16 parsing helpers.
- **Dependencies:** C stdlib (`strtod`, `fopen`, `vsprintf`, `memcpy`, etc.), math/ctype/errno; API contract from `parson.h`.
- **Integration role:** Utility JSON substrate used by Mesa components needing lightweight config/report parsing and JSON emission without external runtime dependency.
- **Risks:** Global mutable serializer/allocation settings are process-wide and not thread-safe; `parson_sprintf` uses `vsprintf` and depends on caller buffer sizing discipline; `json_parse_string*` parse first value and do not enforce full-input consumption; many behaviors are convention-based (ownership transfer, no embedded `\0` in keys).
- **Study notes:** Object storage is open-addressed hash with explicit rehash/removal-compaction logic; parser supports comment-stripping variant and BOM handling; serializer supports compact and pretty output plus custom numeric formatting callback.

### `sources/graphics/mesa/src/util/parson.h`
- **Purpose:** Public C API for Parson JSON object/array/value operations and serialization.
- **Important symbols/config:** Version macros (`PARSON_VERSION_*`), `JSON_Value_Type`, `JSON_Status`, allocation hooks, number serialization hook type, dot-notation getters/setters, validation API.
- **Dependencies:** `<stddef.h>` and implementation in `parson.c`.
- **Integration role:** Stable utility interface consumed by Mesa code without exposing internal data structures.
- **Risks:** Several APIs return sentinel values on failure (`0`, `-1`, `NULL`) that can be ambiguous; global setters explicitly not thread-safe; dot-notation is incompatible with keys containing dots.
- **Study notes:** Comments document ownership rules (set/append APIs usually take ownership of `JSON_Value*`) and validation semantics (not full JSON Schema).

### `sources/graphics/mesa/src/util/pb_slab.c`
- **Purpose:** Slab-entry allocator manager with delayed reclamation for entries that may remain in GPU flight.
- **Important symbols/config:** `pb_slab_alloc_reclaimed`, `pb_slab_free`, `pb_slabs_reclaim_locked`, `MAX_FAILED_RECLAIMS`, group indexing by `(heap, order, 3/4-size mode)`.
- **Dependencies:** `pb_slab.h`, Mesa list/mutex helpers (`list.h`, `simple_mtx` via header), `util_logbase2_ceil`, memory macros.
- **Integration role:** Shared low-level allocator for buffer suballocation in drivers where fence-based reuse timing matters.
- **Risks:** Correctness relies on callback contracts (`slab_alloc`, `slab_free`, `can_reclaim`); reclaim heuristic may stop early; intentional unlock/relock around slab creation permits benign over-allocation races; misuse in callbacks can deadlock.
- **Study notes:** Locality optimization intentionally keeps a just-filled slab at list head until next allocation pass; reclaim path may free entire slabs when `num_free == num_entries`.

### `sources/graphics/mesa/src/util/pb_slab.h`
- **Purpose:** API/contracts and data structures for slab-entry allocator framework.
- **Important symbols/config:** `struct pb_slab_entry`, `struct pb_slab`, `struct pb_slabs`; callback typedefs (`slab_alloc_fn`, `slab_free_fn`, `slab_can_reclaim_fn`).
- **Dependencies:** `util/simple_mtx.h`, `util/list.h`, `util/u_thread.h`.
- **Integration role:** Defines the embedding contract so driver-specific BO metadata can wrap generic slab bookkeeping.
- **Risks:** Callback requirements are strict (notably `slab_free_fn` must not call pb_slab APIs); violations can cause lock recursion/deadlocks.
- **Study notes:** `reclaim` list is FIFO-by-free time (tail is most recent), enabling deferred reuse policy controlled externally.

### `sources/graphics/mesa/src/util/process_shader_stats.py`
- **Purpose:** Build-time code generator that reads shader stats XML and emits a C header with per-ISA/family structs, print/debug helpers, serialization helpers, and Vulkan stat-export macros.
- **Important symbols/config:** `TYPE_MAP`, `Stat`/`ISA`/`Family` classes, `safe_name`, Mako template, optional RelaxNG validation via `lxml` + `rnc2rng`.
- **Dependencies:** `mako`, `xml.etree.ElementTree`; optional `lxml`/`rnc2rng`; Meson/Ninja invocation expects `schema` and `xml` args.
- **Integration role:** Keeps shader-stat schema declarative while generating consistent C-side plumbing for reporting and telemetry.
- **Risks:** `hidden`/`hash` attributes are read as raw XML strings (truthiness pitfalls if values like `"false"` are used); missing validation deps silently skip schema checks; malformed display/name normalization could produce awkward identifiers.
- **Study notes:** Generated serialization uses `memcpy` per field to avoid padding/aliasing issues; family-level unions dispatch by generated ISA enum tag.

### `sources/graphics/mesa/src/util/ptralloc.h`
- **Purpose:** Header-only helper to allocate one contiguous block containing a base object plus trailing member regions, then publish member pointers.
- **Important symbols/config:** `ptralloc`, `ptrzalloc` signatures (`base_size`, `member_count`, `member_sizes`, `members`).
- **Dependencies:** libc `malloc/calloc`; Mesa `macros.h`.
- **Integration role:** Reduces allocation count and improves locality for “struct + variable trailing arrays” layouts.
- **Risks:** No overflow checks when summing sizes; no automatic alignment padding between member regions (caller must precompute aligned sizes).
- **Study notes:** Useful for packing multiple arrays into one free-able allocation while exposing typed pointers to each segment.

### `sources/graphics/mesa/src/util/ralloc.c`
- **Purpose:** Core hierarchical allocator implementation plus Mesa-specific GC allocator and linear bump allocator utilities.
- **Important symbols/config:** `ralloc_header` tree links, `ralloc_size/reralloc/ralloc_steal/adopt`, GC subsystem (`gc_ctx`, slab buckets, generation flags), linear subsystem (`linear_ctx`, fixed-size buffers), debug canaries and `ralloc_print_info`.
- **Dependencies:** Mesa `list`, `macros`, `u_math`, `u_printf`; libc alloc/string/stdio.
- **Integration role:** Foundational memory-management primitive across Mesa compiler/driver code for scoped frees, high-churn allocation patterns, and fast transient allocations.
- **Risks:** Not thread-safe by design; many safety checks are `assert`-only in debug; deep child trees can recurse in `unsafe_free`; GC/linear APIs depend on strict lifecycle discipline (sweep phases, context ownership).
- **Study notes:** Three allocator modes coexist:
  - ralloc tree: parent-child ownership.
  - gc_ctx: mark/sweep + slab freelists for repeated small sizes.
  - linear_ctx: append-only short-lived allocations with context-wide free.

### `sources/graphics/mesa/src/util/ralloc.h`
- **Purpose:** Public API/macros for ralloc, gc allocator, and linear allocator.
- **Important symbols/config:** convenience macros (`ralloc`, `rzalloc`, array/resize helpers), C++ operator macros, GC APIs (`gc_sweep_start/mark_live/end`), linear APIs.
- **Dependencies:** `macros.h`, std headers, `ralloc.c`.
- **Integration role:** Shared allocator contract used throughout Mesa to avoid ad-hoc ownership patterns.
- **Risks:** API correctness depends on context-parent invariants (especially `reralloc*`); users can accidentally mix allocators/contexts and break assertions.
- **Study notes:** Header docs clearly define semantic differences from libc/talloc (e.g., resize-to-zero behavior) and expected ownership transfer patterns.

### `sources/graphics/mesa/src/util/rand_xor.c`
- **Purpose:** Fast xorshift128+ PRNG and seeding helper.
- **Important symbols/config:** `rand_xorshift128plus`, `s_rand_xorshift128plus(randomised_seed)`, fixed fallback seed constants.
- **Dependencies:** OS entropy paths (`getrandom`, `/dev/urandom`) on non-Windows, `time()` fallback.
- **Integration role:** Lightweight non-cryptographic randomness utility for performance-sensitive internal use.
- **Risks:** Not cryptographically secure; fallback seeding can be predictable (`time(NULL)` path), especially where entropy syscalls are unavailable.
- **Study notes:** State is caller-owned `uint64_t seed[2]`; deterministic mode available for reproducibility.

### `sources/graphics/mesa/src/util/rand_xor.h`
- **Purpose:** Public interface for xorshift128+ RNG helper.
- **Important symbols/config:** function declarations and C/C++ guards.
- **Dependencies:** `<stdint.h>`, `<stdbool.h>`, implementation in `rand_xor.c`.
- **Integration role:** Minimal include for modules needing fast PRNG without pulling larger utilities.
- **Risks:** Header does not signal “non-crypto” in API shape; callers must understand intended use.
- **Study notes:** Seeding policy is externalized through `randomised_seed` boolean.

### `sources/graphics/mesa/src/util/range_minimum_query.c`
- **Purpose:** Sparse-table RMQ implementation for O(1) minimum queries after O(n log n) preprocessing.
- **Important symbols/config:** `range_minimum_query_table_resize`, `range_minimum_query_table_preprocess`, `range_minimum_query`, `rmq_distance(level)=2^level`.
- **Dependencies:** `ralloc` resize helper, `u_math` log2 helpers, `MIN2` macro.
- **Integration role:** Reusable algorithm utility where frequent static-range minima are needed.
- **Risks:** `width==0` handling depends on `util_logbase2_64(0)` behavior (not guarded); relies on debug asserts for bounds assumptions; allocation return not checked directly after `reralloc_array_size`.
- **Study notes:** Table layout is row-major levels; query uses two overlapping power-of-two blocks at computed level.

### `sources/graphics/mesa/src/util/range_minimum_query.h`
- **Purpose:** API and data structure for RMQ sparse table.
- **Important symbols/config:** `struct range_minimum_query_table { table, width, height }`, init/resize/preprocess/query APIs.
- **Dependencies:** stdint/string; implementation in `.c`.
- **Integration role:** Lightweight algorithm header for clients that preprocess once and query many times.
- **Risks:** Caller must manage lifetime of `table->table` via provided memory context behavior; API does not enforce non-empty width constraints.
- **Study notes:** Query interval is half-open `[left_idx, right_idx)`; initialization is zeroed via inline helper.

### `sources/graphics/mesa/src/util/rb_tree.c`
- **Purpose:** Red-black tree core operations plus augmented interval-tree helpers.
- **Important symbols/config:** parent+color bit packing in `rb_node.parent`, rotations/splice, insert/delete fixups, augmented callbacks (`update`), interval helpers (`uinterval_*`, `max_end` maintenance).
- **Dependencies:** `rb_tree.h`, Mesa `macros.h`, libc `assert/memset`.
- **Integration role:** Generic ordered container and interval-overlap query primitive for subsystems needing balanced-tree semantics.
- **Risks:** Heavy reliance on invariants and `assert`; comparator contract must match tree ordering exactly; interval search complexity reasoning assumes `max_end` kept consistent via update callback.
- **Study notes:** Null leaves are treated as black (no sentinel node); interval iteration uses early-pruning by subtree max-end for practical O(log n + k) behavior.

### `sources/graphics/mesa/src/util/rb_tree.h`
- **Purpose:** Public API/macros for RB trees and unsigned interval trees.
- **Important symbols/config:** `struct rb_node`, `struct rb_tree`, insert/search/remove APIs, traversal macros (`rb_tree_foreach*`), interval types (`uinterval`, `uinterval_node`).
- **Dependencies:** std headers only; implementation in `.c`.
- **Integration role:** Header-only convenience for embedding RB nodes into arbitrary structs and using generic operations without container allocations.
- **Risks:** Parent/color bit packing assumes pointer alignment; macro misuse (wrong field/type) can silently corrupt data.
- **Study notes:** `rb_node_data` mirrors `container_of`; augmented insert/remove allow per-node derived metadata maintenance (e.g., interval max-end).

### `sources/graphics/mesa/src/util/reallocarray.h`
- **Purpose:** Compatibility shim for `reallocarray` when libc lacks it.
- **Important symbols/config:** `MUL_NO_OVERFLOW` threshold and overflow guard before `realloc`.
- **Dependencies:** gated by `!HAVE_REALLOCARRAY`; uses `errno`, `realloc`.
- **Integration role:** Portable safe-resize helper to prevent `nmemb * size` overflow across platforms/toolchains.
- **Risks:** Only active when feature macro absent; callers still need to handle `NULL`/`errno` correctly.
- **Study notes:** Overflow test pattern is the common Xorg/OpenBSD-derived approach (`SIZE_MAX / nmemb < size`).

