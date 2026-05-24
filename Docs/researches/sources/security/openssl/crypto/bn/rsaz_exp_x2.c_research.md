# Research: sources/security/openssl/crypto/bn/rsaz_exp_x2.c

Source group: `group-026828-a60d285a4a50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/bn/bn_x931p.c`
- **Purpose:** Implements ANSI X9.31-style prime derivation helpers for RSA-related prime generation (`p`, and optional intermediate `p1`,`p2`) plus random parameter generation (`Xp`,`Xq`,`Xp1`,`Xp2`).
- **Important symbols/configuration:**
  - `bn_x931_derive_pi()` iterates odd candidates from `Xpi` until `BN_check_prime()` succeeds.
  - `BN_X931_derive_prime_ex()` builds `p` from `Xp`,`Xp1`,`Xp2`, modular inverses, gcd check with `e`, then primality tests.
  - `BN_X931_generate_Xpq()` enforces `nbits >= 1024` and multiple-of-256, and ensures `|Xp-Xq| > 2^(nbits-100)`.
  - `BN_X931_generate_prime_ex()` randomizes 101-bit `Xp1/Xp2` and calls derive routine.
  - File is compiled with `OPENSSL_SUPPRESS_DEPRECATED`.
- **Dependencies:** OpenSSL BN core (`BN_*` arithmetic, randomness, primality, gcd, ctx lifecycle), `bn_local.h`, optional `BN_GENCB` callbacks for progress reporting.
- **Integration role:** Legacy/deprecated BN path for X9.31 prime derivation; wired into libcrypto only when deprecated-3.0 APIs are enabled.
- **Risks/quirks:**
  - Comment says “Only even e supported” but code requires `e` to be odd (`if (!BN_is_odd(e)) return 0`), indicating stale/misleading comment.
  - Deprecation means reduced long-term maintenance/testing attention.
  - Heavy loop/primality behavior depends on callback-aware prime checks and random quality.
- **Study notes:** Track call sites gated behind deprecated APIs; verify expected primality-test strength comments vs current `BN_check_prime()` implementation.

### `sources/security/openssl/crypto/bn/build.info`
- **Purpose:** Build manifest for BN module: selects common C sources, architecture-specific assembly, feature macros, and per-library inclusion.
- **Important symbols/configuration:**
  - `$COMMON` defines baseline BN C files.
  - `$BNASM_*`/`$BNDEF_*` map asm sources and defines per `asm_arch`.
  - Feature gates: `asm`, `ec2m`, `sse2`, `deprecated-0.9.8`, `deprecated-3.0`.
  - `bn_x931p.c` included only when `deprecated-3.0` is not disabled.
  - Sources/defines applied to `../../libcrypto`, `../../providers/libfips.a`, and `../../providers/libcommon.a`.
  - Numerous `GENERATE[...]` rules produce asm from perlasm scripts.
- **Dependencies:** OpenSSL unified build system templating (`IF[...]`, `$target{...}`, `$disabled{...}`), perlasm generators, target/toolchain conditions (notably VC vs non-VC).
- **Integration role:** Central switchboard that determines BN performance path (C vs asm), feature availability, and consistency of BN defines across core/provider libraries.
- **Risks/quirks:**
  - Macro/asm mismatch can silently alter constant-time/perf characteristics.
  - Platform condition branches (e.g., VC) can diverge behavior.
  - Deprecated file inclusion controlled here; packaging/build flags directly affect API surface.
- **Study notes:** When debugging BN behavior/perf, confirm resolved `$target{asm_arch}`, active `$BNDEF`, and whether deprecated toggles pulled `bn_x931p.c` in.

### `sources/security/openssl/crypto/bn/rsaz_exp.c`
- **Purpose:** Implements RSAZ fixed-size modular exponentiation kernels for x86_64: AVX2 1024-bit and legacy 512-bit Montgomery exponentiation paths.
- **Important symbols/configuration:**
  - Guarded by `#ifndef RSAZ_ENABLED`; otherwise compiles real implementation.
  - `RSAZ_1024_mod_exp_avx2()` uses 5-bit window table (`scatter/gather5`), Montgomery domain conversions, and repeated square/multiply.
  - `RSAZ_512_mod_exp()` uses 4-bit window (`scatter/gather4`) for 512-bit operands.
  - Calls `bn_reduce_once_in_place()` for final conditional reduction.
  - Clears sensitive temporaries with `OPENSSL_cleanse`.
- **Dependencies:** `rsaz_exp.h` inline helpers, BN types, external asm routines (`rsaz_1024_*`, `rsaz_512_*`) generated/linked per build config, common OpenSSL utility headers.
- **Integration role:** Performance-critical backend for RSA private-key operations on supported x86_64 CPUs; sits below higher-level RSA/BN exponentiation dispatch.
- **Risks/quirks:**
  - Correctness and side-channel properties depend heavily on asm helpers and constant-time gather/scatter behavior.
  - Fixed-size assumptions (1024/512) make misuse with wrong sizes dangerous if dispatch is wrong.
  - Complex manual table construction increases maintenance difficulty.
- **Study notes:** Correlate with corresponding asm files (`rsaz-avx2.pl`, `rsaz-x86_64.pl`) and runtime eligibility checks to understand actual runtime path selection.

### `sources/security/openssl/crypto/bn/rsaz_exp.h`
- **Purpose:** Declares RSAZ interfaces and constant-time BN helper inlines, and defines when RSAZ support is enabled.
- **Important symbols/configuration:**
  - `RSAZ_ENABLED` set only if `OPENSSL_BN_ASM_MONT` and x86_64-family macros are present.
  - Exposes `RSAZ_1024_mod_exp_avx2`, `RSAZ_512_mod_exp`, AVX512/AVXIFMA eligibility checks, and dual-exp API `ossl_rsaz_mod_exp_avx512_x2`.
  - Inline helpers:
    - `bn_select_words()` uses `constant_time_select_bn`.
    - `bn_reduce_once_in_place()` performs subtract-and-select conditional reduction.
- **Dependencies:** `openssl/bn.h`, `internal/constant_time.h`, `bn_local.h` (`bn_sub_words`).
- **Integration role:** Contract layer between C dispatch code and asm/C RSAZ implementations; centralizes constant-time post-reduction primitive reused by RSAZ code.
- **Risks/quirks:**
  - Compile-time gating may disable RSAZ unexpectedly on some targets/toolchains.
  - Any regression in `bn_reduce_once_in_place()` impacts multiple exponentiation paths.
- **Study notes:** Verify all callers pass correct limb counts into `bn_reduce_once_in_place()` (it expects word count, not bit count).

### `sources/security/openssl/crypto/bn/rsaz_exp_x2.c`
- **Purpose:** Dual-lane modular exponentiation (`x2`) for 1024/1536/2048-bit prime moduli using 52-bit radix and IFMA/AVXIFMA backends.
- **Important symbols/configuration:**
  - Guarded by `RSAZ_ENABLED`; uses ISA eligibility to select function pointer tables:
    - `ossl_rsaz_amm52_x1[]`, `ossl_rsaz_amm52_x2[]`, `ossl_extract_multiplier_win5[]`.
  - Public entry: `ossl_rsaz_mod_exp_avx512_x2(...)`.
  - Core worker: `RSAZ_mod_exp_x2_ifma256(...)` (window size 5, precomputed table, dual exponent streams).
  - Radix conversion helpers: `to_words52()`, `from_words52()`, plus bit helpers (`get_digit`, `put_digit`, `set_bit`).
  - Uses aligned dynamic workspace, zeroization (`OPENSSL_cleanse`), and final `bn_reduce_once_in_place`.
- **Dependencies:** `rsaz_exp.h`, OpenSSL memory/crypto utilities, external asm IFMA/AVXIFMA AMM/extractor routines, runtime CPU capability checks.
- **Integration role:** High-throughput backend for two parallel RSA factor exponentiations (CRT-like workloads), reducing latency by SIMD-parallel processing.
- **Risks/quirks:**
  - Very sensitive to bit-size/radix math (`coeff_pow`, digit/register sizing, boundary shifts across 64-bit words).
  - Function-pointer selection logic couples modulus size and ISA flags; wrong indexing would be catastrophic.
  - Manual byte/bit packing/unpacking is correctness-critical and hard to audit.
- **Study notes:** Focus verification on conversion boundaries and exponent window extraction across word boundaries; these are common subtle-failure points in wide-radix implementations.

