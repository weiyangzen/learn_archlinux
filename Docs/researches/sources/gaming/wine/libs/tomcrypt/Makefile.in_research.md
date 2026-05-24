# Research: sources/gaming/wine/libs/tomcrypt/Makefile.in

Source group: `group-020198-0c813e192c8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tomcrypt/LICENSE`
- **Purpose**: Declares LibTomCrypt dual licensing.
- **Important symbols/configuration**:
  - License option 1: public domain statement by Tom St Denis.
  - License option 2: WTFPL v2 text.
- **Dependencies**: None (policy text only).
- **Integration role**: Governs redistribution/use terms for the vendored `tomcrypt` subtree.
- **Risks**:
  - Compliance ambiguity across jurisdictions for “public domain” language.
  - Mixed-license trees can complicate downstream packaging/legal review.
- **Study notes**:
  - Keep this file paired with any package metadata to preserve intent of dual-choice licensing.
  - Cross-check with other embedded components (`mpi.c` notes Unlicense/SPDX) for consistency in legal docs.

## `sources/gaming/wine/libs/tomcrypt/Makefile.in`
- **Purpose**: Build recipe for static archive `libtomcrypt.a` inside Wine’s source tree.
- **Important symbols/configuration**:
  - `STATICLIB = libtomcrypt.a`
  - `EXTRAINCL = $(TOMCRYPT_PE_CFLAGS)`
  - `EXTRADEFS = -D_ACRTIMP= -DLTC_NO_TEST -DMP_32BIT=`
  - `SOURCES` is a curated, explicit file list (cipher/hash/MAC/modes/ASN.1/PK/RNG/math).
- **Dependencies**:
  - Internal LibTomCrypt modules plus `mpi.c` big-int backend.
  - Toolchain/config-provided `$(TOMCRYPT_PE_CFLAGS)`.
- **Integration role**:
  - Defines exactly which crypto primitives and helper modules are compiled for Wine’s bundled crypto library.
  - `LTC_NO_TEST` indicates production build path (no self-test objects).
- **Risks**:
  - Very broad algorithm surface includes legacy/weak primitives (e.g., MD2/MD4/MD5, DES, RC2/RC4) that may remain callable.
  - Explicit source list can drift from upstream fixes if not maintained.
  - `MP_32BIT=` forcing bigint layout can affect performance/behavior across platforms.
- **Study notes**:
  - Treat this file as the feature manifest for capability and attack-surface review.
  - For hardening, start by auditing registrations in `src/misc/crypt/*register*` and pruning legacy algorithms if feasible.

## `sources/gaming/wine/libs/tomcrypt/mpi.c`
- **Purpose**: Monolithic LibTomMath implementation used as multiprecision backbone for LibTomCrypt public-key math and modular arithmetic.
- **Important symbols/configuration**:
  - Core type/system depends on `tommath_private.h`.
  - Global cutoffs in `bncore.c`:
    - `KARATSUBA_MUL_CUTOFF`, `KARATSUBA_SQR_CUTOFF`, `TOOM_MUL_CUTOFF`, `TOOM_SQR_CUTOFF`.
  - Reduction/exponentiation paths:
    - `mp_exptmod`, `mp_exptmod_fast`, `s_mp_exptmod`
    - Montgomery: `mp_montgomery_*`, `fast_mp_montgomery_reduce`
    - DR/2k reductions: `mp_dr_*`, `mp_reduce_2k*`, `mp_reduce*`.
  - Prime/probable-prime stack:
    - `mp_prime_is_prime`, `mp_prime_miller_rabin`, Lucas/Frobenius helpers, `ltm_prime_tab`.
  - Conversion/import/export stack:
    - `mp_read_radix`, `mp_toradix*`, `mp_import`, `mp_export`, binary encode/decode.
  - RNG path selection in `mp_rand`/`mp_rand_digit`:
    - BSD `arc4random`, Windows `RtlGenRandom`, Linux `getrandom`, `/dev/urandom`, optional `ltm_rng`.
- **Dependencies**:
  - Standard headers (`stdarg.h`, OS headers in RNG section).
  - Internal allocator macros (`XMALLOC/XREALLOC/XFREE`) and mp macros/constants from `tommath_private.h`.
- **Integration role**:
  - Provides all big-int operations needed by RSA/DSA/DH/ECC code listed in `Makefile.in`.
  - Central for primality generation/testing, modular inverse, modular exponentiation, and ASN.1 numeric handling.
- **Risks**:
  - Not constant-time across many ops (branching/data-dependent loops in arithmetic/exponentiation/primality) -> side-channel concern for secret-bearing code paths.
  - Legacy probabilistic-prime API correctness depends on caller-chosen `t`; weak settings reduce assurance.
  - RNG fallback behavior is platform/compile-option dependent; failure handling often returns `MP_VAL`, so callers must propagate errors strictly.
  - Large file amalgamation increases maintenance/review burden and chance of subtle regressions.
  - Mixed licensing signals in tree (`SPDX: Unlicense` here vs tomcrypt LICENSE file) should be reconciled in compliance docs.
- **Study notes**:
  - Best entry points for control-flow understanding:
    1. `mp_mul` / `mp_sqr` (algorithm selection),
    2. `mp_exptmod` (reduction strategy dispatch),
    3. `mp_prime_is_prime` (BPSW/MR pipeline),
    4. `mp_rand` (entropy sourcing).
  - Track `MP_LOW_MEM`, `MP_8BIT`, `LTM_USE_FIPS_ONLY`, and `MP_PRNG_ENABLE_LTM_RNG` since they materially change behavior and security/perf profile.

