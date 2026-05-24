# Research: sources/desktop/glib/girepository/cmph/select_lookup_tables.h

Source group: `group-009823-f33d8272e847`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/girepository/cmph/fch.c`
- **Purpose:** Implements FCH minimal perfect hash (MPHF) build/search lifecycle: config, mapping/order/search phases, serialization (`dump/load`), packed representation, and runtime lookup.
- **Important symbols/config:** `fch_new`, `mapping`, `ordering`, `searching`, `check_for_collisions_h2`; parameters `b`, `p1`, `p2` via `fch_calc_*`; `mixh10h11h12` remaps `h1` into bucket space.
- **Dependencies:** `hash.*` (stateful hash APIs), `fch_buckets.*` (bucketed key storage), `bitbool.h` macros, `cmph_structs.h`/`fch_structs.h`, stdlib/math/io.
- **Integration role:** Core FCH backend behind CMPH algorithm interface (`cmph_t`), including packed query path (`fch_search_packed`) for embedded/static use.
- **Risks:** randomized construction (`rand()`), bounded retries may fail (`NULL` return); heavy `assert` usage; limited I/O error handling; float-to-int packing of `p1/p2` is fragile; ownership transfer comments/logic rely on strict discipline.
- **Study notes:** Read as 3 phases: hash-to-buckets, sort buckets by size, assign displacement `g`; packed layout offsets are manual and easy to break.

### `sources/desktop/glib/girepository/cmph/fch.h`
- **Purpose:** Public API for FCH algorithm.
- **Important symbols/config:** parameter helpers (`fch_calc_b/p1/p2`, `mixh10h11h12`), build/search/destroy, serialize/load, packed APIs.
- **Dependencies:** `cmph.h` (common CMPH types and `cmph_t`/`cmph_config_t`).
- **Integration role:** Contract used by algorithm registry/dispatch in broader CMPH layer.
- **Risks:** API exposes floating-point parameter knobs without validation details here; callers must respect packed-size preconditions.
- **Study notes:** Header maps directly to implementation in `fch.c`; useful as checklist for lifecycle coverage.

### `sources/desktop/glib/girepository/cmph/fch_buckets.c`
- **Purpose:** Internal bucket container for FCH mapping phase; stores owned key buffers by bucket index.
- **Important symbols/config:** `fch_buckets_new/insert/get_*`, `fch_buckets_get_indexes_sorted_by_size` (counting-sort by bucket size descending), `max_size` tracking.
- **Dependencies:** `fch_buckets.h`, `vqueue.h` include (not used in shown code), stdlib/assert.
- **Integration role:** Performance-critical preprocessing structure for `fch.c` assignment search.
- **Risks:** realloc/assert-only error handling; raw pointer ownership (`value` freed in destroy) requires producer consistency.
- **Study notes:** Sorting routine is central to FCH quality; largest buckets processed first.

### `sources/desktop/glib/girepository/cmph/fch_buckets.h`
- **Purpose:** Public-ish internal interface for FCH bucket operations.
- **Important symbols/config:** opaque `fch_buckets_t`, CRUD/query APIs, sorted-index retrieval.
- **Dependencies:** `cmph_types.h`.
- **Integration role:** Shared boundary between FCH algorithm logic and bucket storage implementation.
- **Risks:** No explicit const-correctness; caller misuse can violate index preconditions.
- **Study notes:** Minimal API surface; behavior assumptions live in `fch.c`.

### `sources/desktop/glib/girepository/cmph/fch_structs.h`
- **Purpose:** Defines in-memory structs for built FCH mphf and FCH construction config.
- **Important symbols/config:** `__fch_data_t` and `__fch_config_data_t` contain `m,c,b,p1,p2,g,h1,h2`.
- **Dependencies:** `hash_state.h` and CMPH scalar types.
- **Integration role:** Shared binary/layout contract between `fch.c` and broader CMPH object model.
- **Risks:** Comments say some fields “don’t need to be stored” but they are stored/serialized; potential drift/confusion.
- **Study notes:** Watch ownership transitions of `g/h1/h2` from config struct to final data struct.

### `sources/desktop/glib/girepository/cmph/fnv_hash.c`
- **Purpose:** FNV hash state and hash routine implementation.
- **Important symbols/config:** `fnv_state_new/destroy`, `fnv_hash`, dump/copy/load stubs.
- **Dependencies:** `fnv_hash.h`, stdlib.
- **Integration role:** Alternate hash backend source file, but not wired in active dispatcher shown in `hash.c`.
- **Risks:** `fnv_hash` uses `static unsigned int hval` (state shared across calls/threads and not reset per key) -> likely incorrect/non-reentrant behavior.
- **Study notes:** Treat as legacy/inactive unless dispatcher/build integrates it.

### `sources/desktop/glib/girepository/cmph/fnv_hash.h`
- **Purpose:** FNV hash API and state type.
- **Important symbols/config:** `fnv_state_t` (`hashfunc` only) and lifecycle/hash functions.
- **Dependencies:** `hash.h`.
- **Integration role:** Interface for optional hash backend.
- **Risks:** Thin state model cannot represent seed/config; behavior entirely in function statics.
- **Study notes:** Compare with Jenkins stateful design to spot mismatch.

### `sources/desktop/glib/girepository/cmph/graph.c`
- **Purpose:** Undirected graph utility for MPH algorithms (notably cycle checks and traversal).
- **Important symbols/config:** adjacency via `first/next/edges`; `graph_add_edge`, `graph_is_cyclic`, critical-node extraction (`graph_obtain_critical_nodes`), neighbor iterator APIs.
- **Dependencies:** `graph.h`, `bitbool.h` bit macros, stdlib/assert/string.
- **Integration role:** Algorithmic primitive for graph-based hash schemes (e.g., `hashtree.c`).
- **Risks:** assert-driven safety; manual adjacency bookkeeping is brittle; deletion marks vs structural delete can be confusing.
- **Study notes:** Data structure stores each undirected edge twice (`nedges` offset trick via `abs_edge`).

### `sources/desktop/glib/girepository/cmph/graph.h`
- **Purpose:** Graph module public interface.
- **Important symbols/config:** opaque `graph_t`, `graph_iterator_t`, edge ops, cycle test, critical-node and iterator methods.
- **Dependencies:** `cmph_types.h`, `limits.h`.
- **Integration role:** Shared graph abstraction for CMPH construction strategies.
- **Risks:** API assumes callers obey preconditions (valid vertices/edge existence).
- **Study notes:** `GRAPH_NO_NEIGHBOR` sentinel drives iterator termination.

### `sources/desktop/glib/girepository/cmph/hash.c`
- **Purpose:** Hash dispatcher/adapter over concrete hash implementations, plus dump/load/pack APIs.
- **Important symbols/config:** `hash_state_new/hash/hash_vector`, serialization, packed query helpers, `hash_get_type`.
- **Dependencies:** `hash_state.h`, Jenkins implementation, stdlib/string/assert.
- **Integration role:** Central abstraction used by FCH/hashtree and likely other CMPH algorithms.
- **Risks:** `cmph_hash_names` only includes `"jenkins"`; switch defaults `assert(0)`; unsupported hash IDs will hard-fail.
- **Study notes:** This snapshot effectively enforces Jenkins-only runtime despite extra hash source files existing.

### `sources/desktop/glib/girepository/cmph/hash.h`
- **Purpose:** Public hash abstraction API.
- **Important symbols/config:** opaque `hash_state_t`, direct and packed hash/vector calls, state serialization/copy.
- **Dependencies:** `cmph_types.h`.
- **Integration role:** Stable interface consumed throughout CMPH algorithms.
- **Risks:** Caller must align `hashfunc` with packed buffer layout; no error-return rich model.
- **Study notes:** Read alongside `hash_state.h` to understand concrete union-backed state.

### `sources/desktop/glib/girepository/cmph/hash_state.h`
- **Purpose:** Concrete union for hash state implementations.
- **Important symbols/config:** `union __hash_state_t` with `hashfunc` tag and `jenkins_state_t` payload.
- **Dependencies:** `hash.h`, `jenkins_hash.h`.
- **Integration role:** Bridges opaque API and implementation internals.
- **Risks:** Union currently only Jenkins-capable; adding new hash types requires synchronized updates across dispatcher + names + union.
- **Study notes:** Tag-field-at-offset-0 pattern underpins runtime dispatch.

### `sources/desktop/glib/girepository/cmph/hashtree.c`
- **Purpose:** Graph-based MPH builder/searcher labeled “hashtree”.
- **Important symbols/config:** `hashtree_new`, `hashtree_gen_edges`, DFS assignment `hashtree_traverse`, dump/load/search/destroy.
- **Dependencies:** `graph.*`, `hash.*`, `bitbool.h`, `cmph_structs.h`, `hastree_structs.h` include name, stdlib/math.
- **Integration role:** Another algorithm backend implementing CMPH lifecycle.
- **Risks:** Visible struct/API mismatch vs `hashtree_structs.h` (fields/types differ from code usage), include typo (`hastree_structs.h`) suggests this file may be stale or currently excluded.
- **Study notes:** Construction retries until acyclic random graph found; then assigns `g` values along traversal.

### `sources/desktop/glib/girepository/cmph/hashtree.h`
- **Purpose:** Header for hashtree algorithm API.
- **Important symbols/config:** config setup, `hashtree_new`, dump/load/destroy/search; declares `hashtree_config_set_leaf_algo`.
- **Dependencies:** `cmph.h`.
- **Integration role:** Declares algorithm entrypoints for registry integration.
- **Risks:** Declared leaf-algo setter not implemented in shown `hashtree.c`; indicates API drift.
- **Study notes:** Cross-check with build file before assuming usable.

### `sources/desktop/glib/girepository/cmph/hashtree_structs.h`
- **Purpose:** Struct layouts for hashtree runtime/config state.
- **Important symbols/config:** component-based fields (`size`, `offset`, `k`, `h1/h2/h3`, `leaf_algo`, etc.).
- **Dependencies:** `hash_state.h`.
- **Integration role:** Intended shared struct contract for hashtree implementation.
- **Risks:** Does not match fields accessed in `hashtree.c` (`n`, `graph`, `hashes`, scalar `g`) -> high likelihood of incompatible revisions.
- **Study notes:** Treat as conflicting version; verify active code path in build system.

### `sources/desktop/glib/girepository/cmph/jenkins_hash.c`
- **Purpose:** Jenkins hash implementation with seedable state, vector outputs, serialization, and packed APIs.
- **Important symbols/config:** `mix` macro avalanche core; `jenkins_state_new` seed via `rand()%size`; `jenkins_hash`, `_vector`, pack/dump/load.
- **Dependencies:** `jenkins_hash.h`, stdlib/math/string/limits.
- **Integration role:** Primary (and effectively only active) hash primitive behind `hash.c`.
- **Risks:** random seed impacts reproducibility unless serialized; shift/fallthrough-heavy code depends on careful integer semantics.
- **Study notes:** `__jenkins_hash_vector` is canonical core used by normal and packed variants.

### `sources/desktop/glib/girepository/cmph/jenkins_hash.h`
- **Purpose:** Jenkins hash API/state declaration.
- **Important symbols/config:** `jenkins_state_t {hashfunc, seed}`, hash/vector, dump/load/copy, packed helpers.
- **Dependencies:** `hash.h`.
- **Integration role:** Concrete backend contract referenced by hash dispatcher and union state.
- **Risks:** Header guard typo (`__JEKINS_HASH_H__`) but harmless if consistent.
- **Study notes:** Packed functions mirror non-packed functionality for zero-allocation query paths.

### `sources/desktop/glib/girepository/cmph/meson.build`
- **Purpose:** Build definition for static `cmph` library in this subtree.
- **Important symbols/config:** `cmph_sources`, deps (`glib`, `gobject`, `libm`), compiler-warning suppressions, `gnu_symbol_visibility: 'hidden'`.
- **Dependencies:** Meson, compiler ID checks for MSVC/non-MSVC.
- **Integration role:** Determines which algorithm files are actually compiled/exposed.
- **Risks:** `hashtree.c`, `fnv_hash.c`, `sdbm_hash.c` are not in `cmph_sources`, so code/header drift can persist unnoticed.
- **Study notes:** When analyzing runtime behavior, prioritize listed sources over unlisted legacy files.

### `sources/desktop/glib/girepository/cmph/miller_rabin.c`
- **Purpose:** Deterministic Miller–Rabin primality check for 64-bit-ish inputs using fixed bases.
- **Important symbols/config:** `int_pow` modular exponentiation, `check_witness`, `check_primality` with bases `2,7,61`.
- **Dependencies:** `miller_rabin.h`.
- **Integration role:** Utility for algorithms needing prime checks (likely other CMPH modules not in this work item).
- **Risks:** no handling for small `n` edge cases shown (e.g., `n<2`); assumes odd/nontrivial input domain.
- **Study notes:** Base set `2,7,61` is a known deterministic set for 32-bit range, not full 64-bit.

### `sources/desktop/glib/girepository/cmph/miller_rabin.h`
- **Purpose:** Declares primality utility.
- **Important symbols/config:** `check_primality(cmph_uint64 n)`.
- **Dependencies:** `cmph_types.h`.
- **Integration role:** Lightweight shared math helper interface.
- **Risks:** API contract does not document valid input range.
- **Study notes:** Verify callers’ numeric bounds.

### `sources/desktop/glib/girepository/cmph/sdbm_hash.c`
- **Purpose:** SDBM hash backend with trivial state object.
- **Important symbols/config:** `sdbm_hash` recurrence `hash = c + (hash<<6) + (hash<<16) - hash`.
- **Dependencies:** `sdbm_hash.h`, stdlib.
- **Integration role:** Optional/legacy hash implementation source.
- **Risks:** not wired into active `hash.c` dispatcher in this snapshot; dead code risk.
- **Study notes:** Stateless behavior unlike Jenkins seeded mode.

### `sources/desktop/glib/girepository/cmph/sdbm_hash.h`
- **Purpose:** SDBM hash API/state declaration.
- **Important symbols/config:** `sdbm_state_t` and lifecycle/hash functions.
- **Dependencies:** `hash.h`.
- **Integration role:** Interface for optional hash backend.
- **Risks:** minimal state limits configurability.
- **Study notes:** Compare with dispatcher support before relying on it.

### `sources/desktop/glib/girepository/cmph/select.c`
- **Purpose:** Succinct select/rank support structure over bitvectors, with build/query/serialization and packed queries.
- **Important symbols/config:** `select_generate`, `_select_query`, `_select_next_query`, table-step constants (`STEP_SELECT_TABLE=128` etc.), lookup-table usage.
- **Dependencies:** `select_lookup_tables.h`, `select.h`, stdlib/string/assert.
- **Integration role:** Utility for compressed/rank/select-based MPH representations.
- **Risks:** assumes sorted/valid `keys_vec`; many manual bit/byte calculations are off-by-one sensitive; comments note uncertainty (`Should'n it be one_idx >= sel->n`).
- **Study notes:** Two-level acceleration: coarse `select_table` every 128 ones + byte lookup tables.

### `sources/desktop/glib/girepository/cmph/select.h`
- **Purpose:** API for select structure lifecycle and queries.
- **Important symbols/config:** `select_t {n,m,bits_vec,select_table}`, generate/query/pack methods.
- **Dependencies:** `cmph_types.h`.
- **Integration role:** Shared compact-index primitive interface.
- **Risks:** mutable raw pointers; caller responsible for init/destroy ordering.
- **Study notes:** Packed query APIs allow direct read-only querying from contiguous blobs.

### `sources/desktop/glib/girepository/cmph/select_lookup_tables.h`
- **Purpose:** Precomputed rank/select lookup tables for all 8-bit values.
- **Important symbols/config:** `rank_lookup_table[256]`, `select_lookup_table[256][8]`.
- **Dependencies:** `cmph_types.h`.
- **Integration role:** Hot-path constants for `select.c` query performance.
- **Risks:** Large static data in header; included in multiple translation units can increase object size if reused elsewhere.
- **Study notes:** Tables encode bit population and position of k-th set bit per byte.

### `sources/desktop/glib/girepository/cmph/vqueue.c`
- **Purpose:** Fixed-capacity circular queue over `cmph_uint32`.
- **Important symbols/config:** `vqueue_new/is_empty/insert/remove/print/destroy`; capacity stored as requested+1 sentinel slot.
- **Dependencies:** `vqueue.h`, stdlib/assert/stdio.
- **Integration role:** Utility container for graph/algorithm internals.
- **Risks:** no dynamic growth; full/empty checks via asserts only.
- **Study notes:** Ring buffer indices (`beg/end`) are modulo `capacity`.

### `sources/desktop/glib/girepository/cmph/vqueue.h`
- **Purpose:** Queue utility interface.
- **Important symbols/config:** opaque `vqueue_t`, basic queue ops.
- **Dependencies:** `cmph_types.h`.
- **Integration role:** Small reusable container API.
- **Risks:** API lacks explicit error returns for overflow/underflow.
- **Study notes:** Caller must size capacity correctly up front.

### `sources/desktop/glib/girepository/cmph/vstack.c`
- **Purpose:** Dynamically growing stack for `cmph_uint32`.
- **Important symbols/config:** `vstack_push/pop/top/empty/size/reserve`; geometric growth in `reserve`.
- **Dependencies:** `vstack.h`, stdlib/assert.
- **Integration role:** Utility for traversal/ordering workflows in CMPH algorithms.
- **Risks:** assert-only failure model; realloc pointer replacement without fallback path.
- **Study notes:** Capacity starts at 0 and grows by doubling from 1.

### `sources/desktop/glib/girepository/cmph/vstack.h`
- **Purpose:** Stack utility interface.
- **Important symbols/config:** opaque `vstack_t`, standard stack ops plus explicit `reserve`.
- **Dependencies:** `cmph_types.h`.
- **Integration role:** Common container abstraction for algorithm code.
- **Risks:** Caller misuse (pop/top on empty) crashes via assertions.
- **Study notes:** `reserve` exposure allows pre-sizing to reduce realloc churn.

