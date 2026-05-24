# Research: sources/security/openssl/crypto/lhash/lhash_local.h

Source group: `group-026881-c30d4c1e111d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/lhash/build.info`
- **Purpose**: Declares build composition for the `lhash` component in OpenSSL.
- **Important configuration**:
  - `LIBS=../../libcrypto`: `lhash` code is part of `libcrypto`.
  - `SOURCE[../../libcrypto]= lhash.c lh_stats.c`: both implementation and stats helpers compiled into `libcrypto`.
  - `SOURCE[../../providers/libfips.a]= lhash.c`: only core hash-table logic included in FIPS provider static archive; stats file excluded.
- **Dependencies/Integration**: Connects `crypto/lhash` sources into two build targets with different compliance/surface goals.
- **Risks**: Divergent symbol availability between normal `libcrypto` and FIPS archive can surprise callers expecting stats APIs everywhere.
- **Study notes**: Check generated symbol export maps to confirm which `OPENSSL_LH_*` APIs are public in each build mode.

---

### `sources/security/openssl/crypto/lhash/lh_stats.c`
- **Purpose**: Diagnostic/statistics output helpers for `OPENSSL_LHASH`.
- **Important symbols**:
  - `OPENSSL_LH_stats`, `OPENSSL_LH_node_stats`, `OPENSSL_LH_node_usage_stats` (stdio wrappers, deprecated-gated).
  - `OPENSSL_LH_*_bio` variants output via `BIO`.
- **Configuration gates**:
  - `#ifndef OPENSSL_NO_STDIO` and `#ifndef OPENSSL_NO_DEPRECATED_3_1` control availability.
  - `OPENSSL_SUPPRESS_DEPRECATED` used to avoid warnings when older APIs call deprecated paths.
- **Dependencies**:
  - Uses `BIO` APIs (`BIO_new`, `BIO_s_file`, `BIO_set_fp`, `BIO_printf`).
  - Reads internal fields via `lhash_local.h` (`num_items`, `num_nodes`, bucket chains).
- **Integration role**: Non-core observability layer for hash-table occupancy/load diagnostics; not required for table operations.
- **Risks**:
  - Outputs many legacy counters as hardcoded `0` (misleading if interpreted as real runtime telemetry).
  - Direct internal-struct access couples file tightly to `lhash` internals.
- **Study notes**: Treat as compatibility/debug API, not performance instrumentation.

---

### `sources/security/openssl/crypto/lhash/lhash.c`
- **Purpose**: Core generic hash-table implementation (`OPENSSL_LHASH`) using a linear-hashing style growth/shrink strategy.
- **Important symbols/logic**:
  - Lifecycle: `OPENSSL_LH_new`, `OPENSSL_LH_free`, `OPENSSL_LH_flush`.
  - CRUD: `OPENSSL_LH_insert`, `OPENSSL_LH_delete`, `OPENSSL_LH_retrieve`.
  - Iteration: `OPENSSL_LH_doall`, `OPENSSL_LH_doall_arg`, thunk-aware `OPENSSL_LH_doall_arg_thunk`.
  - Internal mechanics: `expand`, `contract`, `getrn`.
  - Hash functions: `OPENSSL_LH_strhash`, `ossl_lh_strcasehash`.
  - Tunables/introspection: `OPENSSL_LH_get_down_load`, `OPENSSL_LH_set_down_load`, `OPENSSL_LH_num_items`, `OPENSSL_LH_error`.
- **Configuration/constants**:
  - `MIN_NODES=16`; initial active nodes `MIN_NODES/2`.
  - `UP_LOAD` and `DOWN_LOAD` derived from `LH_LOAD_MULT` (load factor thresholds in fixed-point x256).
- **Dependencies**:
  - OpenSSL allocators (`OPENSSL_zalloc/calloc/malloc/realloc_array/free`).
  - Public callback types from `<openssl/lhash.h>`.
  - Internal charset macro path via `"crypto/ctype.h"` for case-hash behavior notes.
- **Integration role**: Foundational container used across `libcrypto` where typed wrappers/macros in public headers map object-specific compare/hash callbacks to this generic engine.
- **Risks**:
  - Not internally synchronized; concurrent mutation/iteration requires external locking.
  - `doall` callbacks may mutate/free data; code preserves `next` before callback, but misuse can still cause higher-level lifetime bugs.
  - Shrink/expand thresholds and bucket-chain design can degrade under poor hash functions.
- **Study notes**:
  - `getrn` returns pointer-to-link (classic intrusive list insertion/deletion pattern).
  - Growth uses split-pointer (`p`, `pmax`) linear hashing rather than full rehash each resize.

---

### `sources/security/openssl/crypto/lhash/lhash_local.h`
- **Purpose**: Internal structure definitions for node and table layout used by `lhash.c`/`lh_stats.c`.
- **Important symbols**:
  - `struct lhash_node_st`: `data`, `next`, cached `hash`.
  - `struct lhash_st`: bucket array, function pointers (`hash/comp` plus thunk wrappers), resizing state (`num_nodes`, `num_alloc_nodes`, `p`, `pmax`), load thresholds, item count, error flag.
- **Dependencies**:
  - Includes `<openssl/crypto.h>`, `<openssl/lhash.h>`, and `"internal/tsan_assist.h"`.
- **Integration role**: Private ABI boundary for `crypto/lhash`; enables internal files to access fields hidden from public API users.
- **Risks**:
  - Any layout changes must be coordinated across all internal users; direct field access prevents loose coupling.
  - Presence of TSAN assist include suggests sensitivity to threading analysis, even though logic itself remains externally synchronized.
- **Study notes**: Keep this header private; public consumers should interact only through `OPENSSL_LH_*` APIs/macros.

