# Research: sources/security/openssl/crypto/hashtable/hashtable.c

Source group: `group-026875-ded4bd5f9865`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/hashtable/build.info`
- **Purpose**: Build wiring for the hashtable implementation inside OpenSSL crypto.
- **Important configuration**:
  - `LIBS=../../libcrypto`
  - `$COMMON=hashtable.c hashfunc.c`
  - Both sources are compiled into `../../libcrypto` and `../../providers/libfips.a`.
- **Dependencies/integration**:
  - Ensures the same hashtable core is available in both the main crypto library and FIPS provider archive.
- **Risks**:
  - Dual inclusion means behavior changes in these files affect both non-FIPS and FIPS builds; regression impact is broad.
- **Study notes**:
  - This file confirms there is no alternate FIPS-specific implementation for this component.

### `sources/security/openssl/crypto/hashtable/hashfunc.c`
- **Purpose**: Provides default hash function `ossl_fnv1a_hash`.
- **Important symbols**:
  - `ossl_fnv1a_hash(uint8_t *key, size_t len)` implements 64-bit FNV-1a with:
    - offset basis `0xcbf29ce484222325ULL`
    - prime `0x00000100000001B3ULL`
- **Dependencies**:
  - Includes `internal/hashfunc.h`; consumed by hashtable as fallback hash when caller does not supply `ht_hash_fn`.
- **Integration role**:
  - Core entropy/distribution input for hashtable indexing (`hash & mask`).
- **Risks**:
  - Non-cryptographic hash; collision resistance is limited for adversarial keys.
  - Function takes non-const `uint8_t *`; no mutation occurs, but API shape may reduce const-safety.
- **Study notes**:
  - `ossl_unused` suggests symbol may be optional in some build paths but is used as default in `hashtable.c`.

### `sources/security/openssl/crypto/hashtable/hashtable.c`
- **Purpose**: Full hashtable implementation using cacheline-sized neighborhoods and RCU-aware concurrency support.
- **Important symbols/configuration**:
  - Core structs: `ht_internal_st`, `ht_mutable_data_st`, `ht_neighborhood_st`, `ht_internal_value_st`.
  - Key macros:
    - `CACHE_LINE_BYTES=64`
    - `NEIGHBORHOOD_LEN = CACHE_LINE_BYTES / sizeof(entry)`
    - default bucket count `DEFAULT_NEIGH_LEN=16`
  - Public lifecycle/API: `ossl_ht_new/free/flush/count/get/insert/delete/filter/foreach_until`.
  - Concurrency API: `ossl_ht_read_lock/unlock`, `ossl_ht_write_lock/unlock`.
  - Growth path: `grow_hashtable` (disabled when `lockless_reads`).
- **Dependencies**:
  - Internal: `internal/rcu.h`, `internal/hashtable.h`, `internal/hashfunc.h`
  - OpenSSL runtime: thread locks, atomics, allocator, RAND include (not visibly used in this file body).
- **Integration role**:
  - Generic internal container likely reused by multiple crypto subsystems needing pointer-keyed/indexed storage.
  - Designed to work in three modes:
    - RCU + locking (`no_rcu=0`)
    - non-RCU (`no_rcu=1`)
    - lockless-read optimized mode (`lockless_reads=1`, with no deletion/growth assumptions).
- **Risks**:
  - `match_key()` returns `1` when key buffers are missing, so with `collision_check` disabled equality falls back to hash-only matching; hash collisions can produce wrong-key hits/replacements/deletes.
  - `grow_hashtable()` uses recursion when rehash still overflows neighborhoods; repeated pathological collisions could deepen recursion.
  - Correctness depends on callers honoring lock discipline around write operations.
  - `ossl_ht_inner_value()` frees wrapper only in `no_rcu` mode; misuse across modes can cause lifetime confusion.
- **Study notes**:
  - Table size is rounded to power-of-two and indexed by bitmask for speed.
  - Memory reclamation is deferred via RCU callbacks (`ossl_rcu_call`) when enabled.
  - Cacheline alignment/prefetching is explicit, so performance assumptions are hardware/cache-layout sensitive.

