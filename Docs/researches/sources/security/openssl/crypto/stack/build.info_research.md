# Research: sources/security/openssl/crypto/stack/build.info

Source group: `group-026930-3d2e2796404a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/stack/build.info`
- **Purpose:** Declares build wiring for the generic stack implementation (`stack.c`) in OpenSSL’s crypto layer.
- **Important configuration:** `LIBS=../../libcrypto` and `SOURCE[...] = stack.c` for both `../../libcrypto` and `../../providers/libfips.a`.
- **Dependencies:** Build-system metadata only; no code-level deps here.
- **Integration role:** Ensures the same stack implementation is compiled into both core `libcrypto` and the FIPS provider static library, keeping container behavior consistent across modules.
- **Risks:** Dual-target inclusion means ABI/behavior changes in `stack.c` affect both non-FIPS and FIPS paths; regressions propagate widely.
- **Study notes:** Track this file when auditing “where does `OPENSSL_sk_*` come from?” or when diagnosing mismatched behavior between provider/core builds.

## `sources/security/openssl/crypto/stack/stack.c`
- **Purpose:** Implements OpenSSL’s generic dynamically-sized pointer stack (`OPENSSL_STACK`) and public `OPENSSL_sk_*` APIs (create, reserve, insert/delete, find/sort, copy/free).
- **Important symbols/configuration:**  
  - `struct stack_st` fields: `num`, `data`, `sorted`, `num_alloc`, comparator/copy/free thunk hooks.  
  - Capacity limits: `min_nodes=4`, `max_nodes` capped by `SIZE_MAX/sizeof(void*)` and `INT_MAX`.  
  - Growth policy: `compute_growth()` uses ~`8/5` factor via `safe_muldiv_int`.  
  - Error signaling: `ERR_raise(...)` / `ERR_raise_data(...)` on invalid/null/overflow-like conditions.  
  - Search paths: linear scan for unsorted stacks; `ossl_bsearch` for sorted stacks with option flags.
- **Dependencies:**  
  - Internal: `internal/cryptlib.h`, `internal/numbers.h`, `internal/safe_math.h`.  
  - Public/internal APIs: `<openssl/stack.h>`, `ossl_bsearch`, OpenSSL allocators (`OPENSSL_zalloc/calloc/realloc_array/free`), OpenSSL error framework.  
  - C runtime: `memcpy/memmove/memset/qsort`.
- **Integration role:** Foundational container utility used broadly across OpenSSL object lists; supports optional thunks for adapted comparator/copy/free behavior, enabling reuse across legacy and provider-related call patterns.
- **Risks:**  
  - Comparator contract is critical; incorrect `comp` can break sortedness assumptions and search correctness.  
  - `OPENSSL_sk_set()` force-resets `sorted` to `num<=1`, making stack unsorted for most updates; callers must re-sort if needed.  
  - Deep copy cleanup depends on correct `free_func`/thunk pairing to avoid leaks or invalid frees.  
  - Thread safety is not provided by this container itself; external synchronization is required.
- **Study notes:**  
  - Read flow in this order: creation/reserve (`OPENSSL_sk_new_reserve`, `sk_reserve`) -> mutation (`OPENSSL_sk_insert`, `internal_delete`) -> lookup (`internal_find`) -> lifecycle (`internal_copy`, `OPENSSL_sk_pop_free`).  
  - Pay attention to `sorted` state transitions; many behavior differences (linear vs binary search) hinge on that flag.

