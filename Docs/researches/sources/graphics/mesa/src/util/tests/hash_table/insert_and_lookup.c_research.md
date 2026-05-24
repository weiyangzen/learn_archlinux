# Research: sources/graphics/mesa/src/util/tests/hash_table/insert_and_lookup.c

Source group: `group-021794-1c23d72fce9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/clear.c`
- **Purpose:** Verifies `_mesa_hash_table_clear()` semantics with and without delete callback, plus table reuse after clear.
- **Important symbols/config:** `SIZE=1000`; synthetic integer-like pointer keys (`make_key`, `key_hash`, `key_equal`); `delete_function` flips per-entry `flags[]`; checks internal counters `ht->entries`/`ht->deleted_entries`; uses `hash_table_foreach` and `hash_table_foreach_remove`.
- **Dependencies:** `util/hash_table.h`; `assert`; relies on internal `struct hash_table` fields being visible.
- **Integration role:** White-box regression for clear/removal lifecycle and iterator/remove macros.
- **Risks:** Pointer-cast key encoding assumes uintptr_t round-trip; direct internal-field assertions can break if internals refactor.
- **Study notes:** Good reference for expected post-`clear` invariants and callback behavior.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/collision.c`
- **Purpose:** Stress-tests collision handling, deletion in collided buckets, replacement of equal keys, and collision survival across resize.
- **Important symbols/config:** Forced constant hash `bad_hash=5` via `_insert_pre_hashed`/`_search_pre_hashed`; `entry_free` frees allocated keys on destroy; inserts 100 `"spam%d"` keys to trigger growth.
- **Dependencies:** `strdup`, `malloc/free`, string key equality (`_mesa_key_string_equal`), hash API pre-hashed variants.
- **Integration role:** Validates core collision-chain/probing correctness under mutation and rehash.
- **Risks:** Uses heap allocations with mixed static/dynamic key ownership assumptions; test depends on replacement semantics for equal strings.
- **Study notes:** Canonical example of using pre-hashed API to deterministically force collisions.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/delete_and_lookup.c`
- **Purpose:** Ensures deleting one of two colliding keys does not break lookup of the other.
- **Important symbols/config:** `badhash()` always returns `1`; inserts `"test1"`/`"test2"`, removes `str1` entry, re-checks both lookups.
- **Dependencies:** `util/hash_table.h`, string compare/equality.
- **Integration role:** Minimal regression for tombstone/chain integrity after removal.
- **Risks:** Narrow scenario (two keys only); no resize interaction.
- **Study notes:** Useful for understanding expected behavior under worst-case hash collisions.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/delete_management.c`
- **Purpose:** Tests long-running insert/remove churn to validate deletion bookkeeping.
- **Important symbols/config:** `SIZE=10000`; integer keys in stack array; after each insert (past first 100), removes key `i-100`; final expected live set is last 100 keys; asserts `ht->entries == 100`.
- **Dependencies:** Custom hash/equality for `uint32_t` keys; internal field assertion.
- **Integration role:** Regression for deleted-slot management under sustained turnover.
- **Risks:** White-box dependency on `entries` counter; no explicit check of `deleted_entries` behavior.
- **Study notes:** Encodes a sliding-window workload pattern for hashmap maintenance testing.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/destroy_callback.c`
- **Purpose:** Verifies destroy callback executes once per stored entry during `_mesa_hash_table_destroy`.
- **Important symbols/config:** Global flags `delete_str1/delete_str2`; `delete_callback` identifies keys by `strcmp` and aborts on unexpected key.
- **Dependencies:** `_mesa_hash_string`, `_mesa_key_string_equal`, standard C string/assert.
- **Integration role:** Confirms cleanup callback contract for table destruction.
- **Risks:** Only covers small fixed key set; callback correctness inferred via flags, not invocation counts.
- **Study notes:** Good template for entry-wise finalizer validation.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/insert_and_lookup.c`
- **Purpose:** Basic smoke test for insert then search by string keys.
- **Important symbols/config:** Inserts `"test1"`/`"test2"`; verifies returned entries match expected keys.
- **Dependencies:** `_mesa_hash_string`, `_mesa_key_string_equal`.
- **Integration role:** Baseline sanity test for fundamental API path.
- **Risks:** No edge cases (duplicates, deletes, resize).
- **Study notes:** Minimal happy-path reference.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/insert_many.c`
- **Purpose:** Validates correctness for larger integer-key insertion set.
- **Important symbols/config:** `SIZE=10000`; `key_value` hash and equality; searches every inserted key; asserts `ht->entries == SIZE`.
- **Dependencies:** `util/hash_table.h`, internal `entries` visibility.
- **Integration role:** Scale sanity test for many inserts and lookups.
- **Risks:** Hash function is identity-like and favorable; doesn’t test removals or collisions.
- **Study notes:** Useful baseline for throughput/behavior under simple large dataset.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/meson.build`
- **Purpose:** Registers hash-table unit tests in Meson.
- **Important symbols/config:** Iterates test names (`clear`, `collision`, etc.); builds `@name@_test` executables from matching `@name@.c`; `c_args: [c_msvc_compat_args]`; `dependencies: idep_mesautil`; `suite: ['util']`.
- **Dependencies:** Meson build system, `idep_mesautil`.
- **Integration role:** Build/test harness glue that includes all listed hash-table tests.
- **Risks:** Manual filename list can drift if tests are added/renamed.
- **Study notes:** Authoritative manifest of this test subset.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/null_destroy.c`
- **Purpose:** Confirms `_mesa_hash_table_destroy(NULL, NULL)` is safe/no-op.
- **Important symbols/config:** Single API call with null table pointer.
- **Dependencies:** `util/hash_table.h`.
- **Integration role:** Defensive API contract test for null destroy.
- **Risks:** Very narrow; does not test null callback with non-null table (covered elsewhere).
- **Study notes:** Encodes required null-safety behavior for cleanup paths.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/random_entry.c`
- **Purpose:** Tests `_mesa_hash_table_random_entry` with and without predicate.
- **Important symbols/config:** `SIZE=10000`; predicate `uint32_t_key_is_even`; asserts returned entry exists and matches predicate; loop attempts to ensure non-constant randomness.
- **Dependencies:** integer-key hash/equality helpers; random-entry API.
- **Integration role:** Regression for random-selection and predicate filtering behavior.
- **Risks:** Randomness check is weak/probabilistic and loop logic is limited; may not detect subtle distribution issues.
- **Study notes:** Demonstrates predicate callback shape for random selection.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/remove_key.c`
- **Purpose:** Verifies `_mesa_hash_table_remove_key()` removes by key value and preserves others.
- **Important symbols/config:** Insert two string keys, remove `str1` by key, then assert `str1` absent and `str2` present.
- **Dependencies:** string hash/equality helpers.
- **Integration role:** Direct coverage for key-based removal convenience API.
- **Risks:** Only simple two-entry case; no duplicate/replacement interaction.
- **Study notes:** Pairs naturally with entry-based removal tests (`delete_and_lookup`).

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/remove_null.c`
- **Purpose:** Ensures `_mesa_hash_table_remove(ht, NULL)` is safe/no-op.
- **Important symbols/config:** Creates table, removes null entry pointer, destroys table.
- **Dependencies:** `util/hash_table.h`.
- **Integration role:** Defensive API contract test for null remove.
- **Risks:** No assertion on internal counters/state after null remove.
- **Study notes:** Documents expected tolerance for caller-side null guards.

### FILE: `sources/graphics/mesa/src/util/tests/hash_table/replacement.c`
- **Purpose:** Validates replacement semantics when inserting equal keys with different pointer identities.
- **Important symbols/config:** `strdup("test1")` twice (`str1 != str2`); second insert should replace first data; search by `str1` returns entry with `data == str2`; remove then ensure no entry remains.
- **Dependencies:** `_mesa_hash_string`, `_mesa_key_string_equal`, heap allocation/free.
- **Integration role:** Regression for overwrite-on-equal-key behavior.
- **Risks:** Assumes last-writer-wins replacement contract; does not check old entry callback/disposal behavior.
- **Study notes:** Important for callers relying on canonical key equality rather than pointer identity.

