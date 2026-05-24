# Research: sources/base-system/lvm2/libdm/datastruct/bitset.c

Source group: `group-003843-7338265b56bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/libdm/datastruct/bitset.c`

- **Purpose:** Implements libdm bitset primitives: allocation/free, equality, bitwise AND/OR, forward/reverse bit scanning, first/last set-bit queries, and parsing textual bit/range lists (e.g. `"1,3-5"`).
- **Important symbols/config:** `dm_bitset_t` is stored with size metadata at `bs[0]` and bit words from `bs[1]`; `INT_SHIFT` is hardcoded to `5` (`/* FIXME */`), effectively assuming 32-bit words; scanning uses `_test_word()` with `ffs` and `_test_word_rev()` with `clz`.
- **Dependencies:** `libdm/misc/dmlib.h` (`dm_zalloc`, `dm_pool_zalloc`, `dm_free`, `dm_pool_free`, `dm_bit_set`, `DM_BITS_PER_INT`), plus `<ctype.h>` for parse validation.
- **Integration role:** Core low-level utility used wherever libdm needs compact flag sets and user-facing list/range parsing into masks.
- **Risks:** Hardcoded `INT_SHIFT` can drift from `DM_BITS_PER_INT`; parser uses unsigned decimal accumulation without explicit overflow guards; behavior relies on strict in-memory layout (`bs[0]` header convention).
- **Study notes:** `dm_bitset_parse_list` is a 2-pass parser (first compute required bits, second set bits), and exports symbol-versioned API (`1_02_138`) with compatibility shim for older ABI (`1_02_129`).

### `sources/base-system/lvm2/libdm/datastruct/hash.c`

- **Purpose:** Provides a generic chained hash table for binary/string keys with insert/lookup/remove, iteration, and optional multi-entry-per-key operations.
- **Important symbols/config:** `struct dm_hash_table` keeps slots, power-of-two mask (`mask_slots`), and collision/search counters; `struct dm_hash_node` stores key bytes inline (`char key[0]`), key length, cached hash, optional `data_len`; `_hash()` is a Jenkins-style hash adapted for 16-bit chunk reads (`get16bits` macro path varies by architecture/compiler).
- **Dependencies:** `dmlib.h` (`dm_zalloc`, `dm_free`, logging), libc allocation (`malloc/free` for nodes), string/memory routines (`memcmp`, `memcpy`, `strlen`, `memset`).
- **Integration role:** Shared map container for libdm internals, including both unique-key maps and duplicate-key lists (`dm_hash_insert_allow_multiple`, `*_with_val`, `*_with_count`).
- **Risks:** No table resize/rehash, so heavy load factors can degrade performance; node memory policy differs from table allocation (node `malloc/free` vs table `dm_zalloc/dm_free`); intrusive iteration/removal APIs require careful caller discipline; not thread-safe.
- **Study notes:** String APIs hash `strlen(key)+1` (includes terminating `\0`), which is important for exact key semantics and binary/string API consistency.

### `sources/base-system/lvm2/libdm/datastruct/list.c`

- **Purpose:** Implements intrusive circular doubly linked-list primitives used across libdm/LVM2.
- **Important symbols/config:** Sentinel-head design (`head->n = head->p = head`); tail insert (`dm_list_add`), head insert (`dm_list_add_h`), delete, move, splice, boundary checks (`start/end`), and traversal helpers (`first/last/prev/next/size`).
- **Dependencies:** `dmlib.h` for `struct dm_list` and iteration macros (e.g., `dm_list_iterate`), `<assert.h>` for basic precondition checks.
- **Integration role:** Foundational container abstraction enabling embedding list links directly in higher-level structs without separate node allocation.
- **Risks:** Minimal runtime validation: double-insert, deleting non-member nodes, or stale pointers can corrupt list structure; `dm_list_del` does not poison/reset removed node links; not thread-safe.
- **Study notes:** `dm_list_splice` moves all nodes from donor to recipient tail and reinitializes donor head, preserving O(1) splice behavior.

