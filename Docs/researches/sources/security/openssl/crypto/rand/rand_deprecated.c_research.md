# Research: sources/security/openssl/crypto/rand/rand_deprecated.c

Source group: `group-026906-5c7d669bbbe4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/rand/build.info`
- **Purpose:** Build manifest for RAND subsystem objects into `libcrypto` and (partly) `providers/libfips.a`.
- **Important symbols/config:**  
  - `LIBS=../../libcrypto`  
  - `$COMMON=rand_lib.c` (plus `rand_pool.c` when `fips-jitter` enabled)  
  - `$CRYPTO=randfile.c rand_err.c rand_deprecated.c prov_seed.c rand_uniform.c` (+ optional `rand_egd.c`, `rand_meth.c`, or `rand_pool.c`).
- **Conditional gates:** `disabled{'egd'}`, `disabled{'deprecated-3.0'}`, `disabled{'fips-jitter'}`.
- **Integration role:** Decides which RAND code is shared with FIPS archive vs only in libcrypto.
- **Risks/study notes:** Build-time options materially change runtime behavior and API surface (legacy methods, EGD, jitter placement).

## `sources/security/openssl/crypto/rand/prov_seed.c`
- **Purpose:** Provider-facing entropy/nonce acquisition and cleanup helpers.
- **Important symbols:** `ossl_rand_get_entropy`, `ossl_rand_get_user_entropy`, `ossl_rand_get_nonce`, user variants, cleanup variants.
- **Dependencies:** `RAND_POOL` APIs (`ossl_rand_pool_new`, `ossl_pool_acquire_entropy`, detach/free), EVP RAND seeding APIs, OpenSSL secure/free routines.
- **Integration role:** Bridge between system entropy collection and optional user-configured seed RNG (`ossl_rand_get0_seed_noncreating`).
- **Risks/study notes:**  
  - User nonce path allocates exactly `min_len` and returns that size (ignores `max_len` for generation length).  
  - Fallback paths differ between “user” and “system” entropy behavior.  
  - Cleanup path choice (`secure_clear_free` vs `clear_free`) must match allocation origin.

## `sources/security/openssl/crypto/rand/rand_deprecated.c`
- **Purpose:** Legacy Windows-only RAND entry points.
- **Important symbols:** `RAND_event`, `RAND_screen` (when deprecated 1.1.0 APIs enabled).
- **Dependencies:** Windows headers/types, `RAND_poll`, `RAND_status`.
- **Integration role:** Compatibility shim for old apps expecting GUI-event/screen seeding hooks.
- **Risks/study notes:** Entirely legacy; outside matching Windows/deprecation configs it compiles to `NON_EMPTY_TRANSLATION_UNIT`.

## `sources/security/openssl/crypto/rand/rand_egd.c`
- **Purpose:** Legacy EGD/PRNGD socket querying support.
- **Important symbols:** `RAND_query_egd_bytes`, `RAND_egd_bytes`, `RAND_egd`; HP NonStop transport helper logic.
- **Dependencies:** Unix domain sockets (`AF_UNIX`), stdio over fd (`fdopen`), `RAND_add`, `RAND_status`.
- **Integration role:** Optional entropy source path when EGD support is enabled.
- **Risks/study notes:**  
  - Unsupported platforms return `-1` stubs.  
  - Legacy protocol and socket handling complexity; operational fragility.  
  - Entropy quality depends on external daemon; treat as compatibility path, not modern default.

## `sources/security/openssl/crypto/rand/rand_err.c`
- **Purpose:** RAND library error reason string table and loader.
- **Important symbols:** `RAND_str_reasons[]`, `ossl_err_load_RAND_strings()`.
- **Dependencies:** OpenSSL ERR framework, generated `randerr` headers.
- **Integration role:** Maps RAND reason codes to readable diagnostics.
- **Risks/study notes:** Generated file (`mkerr.pl`); manual edits will be overwritten.

## `sources/security/openssl/crypto/rand/rand_lib.c`
- **Purpose:** Core RAND runtime: DRBG lifecycle, thread-local public/private generators, seeding, provider routing, legacy RAND_METHOD interop, config wiring.
- **Important symbols/config:**  
  - `RAND_GLOBAL` (lock, `seed`, `primary`, provider pointer/name, RNG/seed config strings).  
  - Lazy init/cleanup: `do_rand_init`, `ossl_rand_cleanup_int`.  
  - Data APIs: `RAND_bytes_ex`, `RAND_priv_bytes_ex`, `RAND_seed`, `RAND_add`, `RAND_status`.  
  - DRBG constructors: `rand_new_seed`, `rand_new_drbg` (default `CTR-DRBG` + `AES-256-CTR`), FIPS `rand_new_crngt`.  
  - Context/config APIs: `ossl_rand_ctx_new/free`, `RAND_set_DRBG_type`, `RAND_set_seed_source_type`, `RAND_set1_random_provider`, provider load/unload checks.
- **Dependencies:** EVP RAND fetch/instantiate/generate APIs, provider subsystem, `OSSL_LIB_CTX` data slots, thread-local storage hooks, config module APIs.
- **Integration role:** Central switchboard connecting libctx state, providers, DRBG hierarchy (primary/shared + per-thread secondarys), and legacy front-door RAND APIs.
- **Risks/study notes:**  
  - High concurrency complexity (lazy init + TLS cleanup + lock ordering).  
  - Behavior varies heavily by `FIPS_MODULE`, deprecated API toggles, and jitter compile flags.  
  - Provider pointer is intentionally non-owning; correctness depends on load/unload hook discipline.

## `sources/security/openssl/crypto/rand/rand_local.h`
- **Purpose:** Internal RAND-local constants and declarations.
- **Important symbols/config:**  
  - Reseed intervals: `PRIMARY_RESEED_INTERVAL`, `SECONDARY_RESEED_INTERVAL`.  
  - Time intervals: 1 hour primary, 7 minutes secondary.  
  - `extern RAND_METHOD ossl_rand_meth` (non-FIPS).
- **Dependencies:** EVP/HMAC/AES/SHA/EC headers plus internal RAND header.
- **Integration role:** Shared compile-time policy and internal linkage across RAND C files.
- **Risks/study notes:** Interval constants are security/performance tuning knobs; changing them impacts reseed frequency globally.

## `sources/security/openssl/crypto/rand/rand_meth.c`
- **Purpose:** Implementation of default legacy `RAND_METHOD` backed by modern DRBG contexts.
- **Important symbols:** `drbg_add`, `drbg_seed`, `drbg_status`, `drbg_bytes`, global `ossl_rand_meth`, `RAND_OpenSSL()`.
- **Dependencies:** `RAND_get0_primary/public`, `EVP_RAND_reseed/generate/get_state`.
- **Integration role:** Compatibility layer so deprecated RAND_METHOD consumers still operate via DRBG stack.
- **Risks/study notes:** Uses `int` byte counts (legacy API limits); present only when deprecated 3.0 APIs are enabled.

## `sources/security/openssl/crypto/rand/rand_pool.c`
- **Purpose:** Entropy pool buffer management (allocation, growth, accounting, mixing, detach/reattach).
- **Important symbols:** `ossl_rand_pool_new/free`, `*_bytes_needed`, `*_add`, `*_add_begin/end`, `ossl_rand_pool_adin_mix_in`, `rand_pool_grow`.
- **Dependencies:** OpenSSL secure allocators/cleansing, RAND error reporting.
- **Integration role:** Shared substrate for entropy acquisition paths and additional-input handling.
- **Risks/study notes:**  
  - Attached buffers are not cleared on free (by design due const ownership).  
  - Correct entropy accounting is caller-dependent; misuse can overstate entropy quality.  
  - Overflow/limit checks are extensive, but this code is security-critical and easy to misuse.

## `sources/security/openssl/crypto/rand/rand_uniform.c`
- **Purpose:** Efficient near-unbiased uniform random integer generation in ranges.
- **Important symbols:** `ossl_rand_uniform_uint32`, `ossl_rand_range_uint32`, `max_followup_iterations=10`.
- **Dependencies:** `RAND_bytes_ex`, common assert/likely macros.
- **Integration role:** Utility for bounded random sampling without modulo bias from naive `% upper`.
- **Risks/study notes:**  
  - On RNG failure sets `*err=1`; assertion failures use different `err` signaling path.  
  - Hard cap on follow-up iterations introduces extremely small bias in rare tail cases.

## `sources/security/openssl/crypto/rand/randfile.c`
- **Purpose:** Seed-file persistence utilities (`RAND_load_file`, `RAND_write_file`, `RAND_file_name`).
- **Important symbols/config:** `RAND_BUF_SIZE=1024`, default filename `.rnd`, env lookup (`RANDFILE`, fallback `HOME`/platform equivalents).
- **Dependencies:** stdio/posix (or Windows/VMS variants), `RAND_add`, `RAND_priv_bytes`, `RAND_status`, file mode operations.
- **Integration role:** Optional persistent entropy state across process runs; distinct from OS entropy device polling.
- **Risks/study notes:**  
  - File permission hardening is best-effort and platform-dependent.  
  - Seed file trust/quality is external; `RAND_add(..., randomness=i)` treats bytes as fully random input.  
  - Concurrent file use caveats are explicitly noted (especially VMS path).

