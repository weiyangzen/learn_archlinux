# Research: sources/base-system/lvm2/lib/datastruct/radix-tree-adaptive.c

Source group: `group-003802-21bef275ab38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/lib/datastruct/radix-tree-adaptive.c`
- **Purpose:** Main high-performance radix tree implementation (adaptive radix tree style) with path compression and dynamic node fanout (`NODE4/16/48/256`).
- **Important symbols/config:** `enum node_type`; `struct value`, `value_chain`, `prefix_chain`; node structs; `struct radix_tree { nr_entries, root, dtr }`; growth (`_insert_node4/16/48`) and shrink (`_degrade_to_n16/_degrade_to_n48`) logic.
- **Dependencies:** `radix-tree.h`; `zalloc`; libc (`malloc/free/memcpy/memmove/memset/assert`); optional destructor callback via `radix_value_dtr`.
- **Integration role:** Provides full API backend used by `radix-tree.c` when `SIMPLE_RADIX_TREE` is not defined; supports insert/update, exact lookup, prefix delete, prefix iteration, consistency checks, and debug dump.
- **Risks:** High structural complexity; recursive operations can be deep; correctness depends on strict invariants (`nr_entries`, sentinel `48` in `node48`); iterator currently does not emit keys (`FIXME`); not thread-safe.
- **Study notes:** Key design detail is handling “key is prefix of another key” via `VALUE_CHAIN`/`PREFIX_CHAIN`; read `_lookup_prefix` + `_insert` + `_remove_subtree` together to understand prefix semantics.

### `sources/base-system/lvm2/lib/datastruct/radix-tree-simple.c`
- **Purpose:** Simpler reference/alternative radix tree using a ternary-search-tree-like node (`left/right/center` by byte compare).
- **Important symbols/config:** `struct node` (`key`, `has_value`, `value`, 3 child pointers), `_lookup`, `_insert`, `_destroy_tree`, `_iterate`; `rt->nr_entries` tracks stored values.
- **Dependencies:** `radix-tree.h`; `zalloc`; libc alloc/assert/stdio/ctype; destructor callback for value cleanup.
- **Integration role:** Drop-in backend selected by `SIMPLE_RADIX_TREE` compile-time flag in `radix-tree.c`.
- **Risks:** Removal does not fully prune empty parent chains (`FIXME`), so shape can degrade; duplicate checks are linear along branch depth; iterator also omits keys (`FIXME`); recursion depth risk on pathological keys.
- **Study notes:** Good for reasoning about API behavior independent of adaptive-node complexity; compare with adaptive version for semantic parity.

### `sources/base-system/lvm2/lib/datastruct/radix-tree.c`
- **Purpose:** Thin dispatcher/utility layer around one of the two implementations.
- **Important symbols/config:** `#ifdef SIMPLE_RADIX_TREE` chooses backend by directly including `.c`; `struct visitor` + `_visitor`; `radix_tree_values()` materializes matched values into heap array.
- **Dependencies:** Backend symbols from included implementation; `container_of`; `calloc/free` ownership contract.
- **Integration role:** Central compilation unit exposing common API and adding convenience bulk-value extraction.
- **Risks:** Direct `.c` inclusion can complicate build/debug boundaries; `radix_tree_values` allocates up to `rt->nr_entries` even for narrow prefix queries (safe but potentially over-allocating).
- **Study notes:** `radix_tree_values` relies on backend iteration order/behavior and returns only collected values (`nr_values` may be `< rt->nr_entries` for prefix scans).

### `sources/base-system/lvm2/lib/datastruct/radix-tree.h`
- **Purpose:** Public API contract for radix tree storage keyed by byte strings.
- **Important symbols/config:** `union radix_value { ptr, n }`; destructor type `radix_value_dtr`; CRUD/prefix APIs; iterator callback contract; inline ptr helpers.
- **Dependencies:** Standard types (`stdbool`, `stdint`, `stdio`).
- **Integration role:** Stable interface consumed by callers and both backend implementations.
- **Risks:** Explicit warning: storing `NULL` pointer value is ambiguous with lookup miss in `radix_tree_lookup_ptr`; `int` APIs use `1/0/-1` semantics that must be handled carefully.
- **Study notes:** Prefix iteration/removal semantics are part of core design; `radix_tree_values` ownership requires caller `free(values)`.

### `sources/base-system/lvm2/lib/datastruct/str_list.c`
- **Purpose:** Pool-allocated string-list helpers on top of `dm_list` for add/remove/match/dup/join/split workflows.
- **Important symbols/config:** `str_list_create`, `str_list_add` (dedup), `_no_dup_check` variants, `str_list_add_list`, `str_list_del`, `str_list_wipe`, `str_list_dup`, `str_list_to_str`, `str_to_str_list`.
- **Dependencies:** LVM infra (`lib/misc/lib.h`, `dm_pool_*`, `dm_list_*`, logging macros), libc string ops.
- **Integration role:** Shared utility for modules needing lightweight set/list behavior of strings tied to a memory pool lifecycle.
- **Risks:** Many operations are O(n) and composed into O(n²) patterns for large lists; no ownership copy in basic add (stores pointer as-is); duplicate-sensitive routines rely on caller discipline when using no-dup-check APIs.
- **Study notes:** `str_list_del`/`wipe` unlink nodes but pool memory is reclaimed with pool lifetime, not per-element free; `str_to_str_list` delimiter handling is configurable via `ignore_multiple_delim`.

### `sources/base-system/lvm2/lib/datastruct/str_list.h`
- **Purpose:** Header-level contract and behavior notes for string-list helpers.
- **Important symbols/config:** Forward decls `dm_list`/`dm_pool`; clear success/failure conventions; APIs for dedup add, no-check add/prepend, set-equality/match, conversion utilities.
- **Dependencies:** Depends on LVM list/pool types from callers.
- **Integration role:** Documents operational guarantees and assumptions (notably duplicate assumptions for equality checks).
- **Risks:** Misuse of “no dup check” APIs can invalidate `str_list_lists_equal` assumptions; caller must pass correctly allocated storage for `str_list_dup`.
- **Study notes:** The comments are strong guidance for correct semantics; treat this file as authoritative for return-code expectations.

