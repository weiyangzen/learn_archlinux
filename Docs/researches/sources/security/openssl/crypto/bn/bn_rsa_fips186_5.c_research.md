# Research: sources/security/openssl/crypto/bn/bn_rsa_fips186_5.c

Source group: `group-026827-5b6c3e5a535d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/bn/bn_lib.c`
- **Purpose:** Core `BIGNUM` object lifecycle, normalization, comparisons, bit ops, conversions (binary/native endianness), constant-time helpers, and general utility glue for BN subsystem.
- **Important symbols/config:** `BIGNUM` allocation/free (`BN_new`, `BN_free`, `BN_clear_free`, `bn_expand2`), top-fixing (`bn_correct_top`, `bn_correct_top_consttime`), const-time bit length (`bn_num_bits_consttime`), flags (`BN_FLG_CONSTTIME`, `BN_FLG_FIXED_TOP`, `BN_FLG_SECURE`, `BN_FLG_STATIC_DATA`), conversion APIs (`BN_bin2bn`, `BN_bn2binpad`, signed/native/le variants), swaps (`BN_swap`, `BN_consttime_swap`).
- **Dependencies:** `bn_local.h` internals/macros, `internal/constant_time.h`, OpenSSL alloc/secure alloc, ERR raising, endian helpers.
- **Integration role:** Foundation for almost every BN algorithm file; correctness of `top/dmax/flags` handling and fixed-top semantics is assumed by modular arithmetic, montgomery, prime testing, and RSA generation.
- **Risks:** Misuse of fixed-top/const-time contract can leak lengths (`bn_num_bits_consttime` comment explicitly warns `dmax` leakage if caller does not pre-expand); static-data flags must never be expanded/freed incorrectly; copy/swap must preserve secure/malloc semantics.
- **Study notes:** Track invariant: `top==0 => neg==0`; distinguish “fixed-top internal intermediates” vs externally normalized values; follow all callsites that set/clear `BN_FLG_FIXED_TOP`.

### `sources/security/openssl/crypto/bn/bn_local.h`
- **Purpose:** Internal BN ABI: struct layouts, architecture-width constants, debug/test macros, algorithm thresholds, low-level multiply macros, and internal function prototypes.
- **Important symbols/config:** `struct bignum_st`, `bn_mont_ctx_st`, `bn_recp_ctx_st`, `BN_FLG_FIXED_TOP` (debug-aware), `bn_check_top/bn_fix_top` behavior, window macros (`BN_window_bits_for_*`), soft limit (`BN_SOFT_LIMIT`), recursion/comba thresholds (`BN_MUL*_SIZE_*`), `BN_UMULT_*` arch/compiler fast paths.
- **Dependencies:** OpenSSL config (`opensslconf.h`), cryptlib internals, CPU/ABI macros (`SIXTY_FOUR_BIT*`, `THIRTY_TWO_BIT`, inline asm conditions).
- **Integration role:** Central contract for all BN `.c` files; dictates performance paths and debug-time invariant checking.
- **Risks:** Build-time macro matrix is large; wrong arch macro combination can select unsafe/slow arithmetic paths; debug vs non-debug behavior differs materially (`bn_fix_top` semantics).
- **Study notes:** When tracing bugs, first confirm effective `BN_BITS2`, `BN_LLONG`, `BN_DEBUG`, and asm feature macros from build config.

### `sources/security/openssl/crypto/bn/bn_mod.c`
- **Purpose:** Modular add/sub/mul/shift operations, including fixed-top fast variants for reduced non-negative operands.
- **Important symbols/config:** `BN_nnmod`, `BN_mod_add/sub`, `bn_mod_add_fixed_top`, `bn_mod_sub_fixed_top`, `BN_mod_lshift*_quick`.
- **Dependencies:** Core arithmetic (`BN_add/sub/mul/sqr/lshift`), `bn_sub_words`, fixed-top normalization helpers.
- **Integration role:** Used by higher-level exponentiation and primality code for modular reductions and iterative updates.
- **Risks:** “quick/fixed_top” variants assume operand bounds (`0 <= a,b < m` style preconditions); violating them can give incorrect results without immediate detection.
- **Study notes:** Keep track of which APIs return fixed-top intermediates and where `bn_correct_top` is intentionally delayed.

### `sources/security/openssl/crypto/bn/bn_mont.c`
- **Purpose:** Montgomery context setup and Montgomery multiply/reduction paths (word-based and generic).
- **Important symbols/config:** `BN_MONT_CTX_set`, `bn_mul_mont_fixed_top`, `bn_from_montgomery_word`, `mont->n0`, `mont->RR`, lazy-init helper `BN_MONT_CTX_set_locked`.
- **Dependencies:** BN multiply/square/mod inverse/division; optional asm path via `OPENSSL_BN_ASM_MONT`; threading locks for shared lazy init.
- **Integration role:** Critical acceleration path for modular exponentiation (`BN_mod_exp_mont` consumers), RSA/DSA/ECC primitives.
- **Risks:** Strong assumptions on operand sizes (`a->top == num`, `b->top == num`) in fast paths; incorrect context setup (`n0`, `RR`, `ri`) breaks all downstream exponentiation.
- **Study notes:** Distinguish `BN_mod_mul_montgomery` (normalizes output) vs fixed-top internals; inspect arch-specific `bn_mul_mont` implementations in separate files.

### `sources/security/openssl/crypto/bn/bn_mpi.c`
- **Purpose:** MPI-format serialization/deserialization (`length + signed magnitude` convention).
- **Important symbols/config:** `BN_bn2mpi`, `BN_mpi2bn`; sign stored via high bit in first payload byte.
- **Dependencies:** `BN_num_bits`, `BN_bn2bin`, `BN_bin2bn`, `BN_clear_bit`.
- **Integration role:** Legacy interoperability encoding for protocols/tools expecting MPI.
- **Risks:** Strict length checks; malformed length/sign combinations fail with errors; not a generic ASN.1/DER replacement.
- **Study notes:** Review edge cases: zero length, negative handling, and top-bit extension byte logic.

### `sources/security/openssl/crypto/bn/bn_mul.c`
- **Purpose:** Big-number multiplication engine: schoolbook, part-word helpers, and recursive Karatsuba/comba dispatch.
- **Important symbols/config:** `BN_mul`, `bn_mul_fixed_top`, `bn_mul_normal`, `bn_mul_recursive`, `bn_mul_part_recursive`, `bn_mul_low_recursive`, thresholds like `BN_MULL_SIZE_NORMAL`.
- **Dependencies:** Low-level word ops (`bn_mul_words`, `bn_mul_add_words`, `bn_add_words`, `bn_sub_words`), context temp buffers.
- **Integration role:** Base arithmetic used nearly everywhere (modular math, primality tests, montgomery setup).
- **Risks:** Complex recursion/size logic with tight buffer assumptions; fixed-top outputs require later normalization.
- **Study notes:** For performance/correctness analysis, map exact path by operand sizes and build flags (`OPENSSL_SMALL_FOOTPRINT`, asm availability).

### `sources/security/openssl/crypto/bn/bn_nist.c`
- **Purpose:** Specialized fast modular reduction for NIST primes P-192/224/256/384/521 using precomputed folding formulas.
- **Important symbols/config:** Static prime tables (`_nist_p_*`), `BN_nist_mod_*`, selector `BN_nist_mod_func`, aliasing-safe copy macro `nist_cp_bn_0`.
- **Dependencies:** BN limb ops (`bn_add_words`, `bn_sub_words`), architecture-width conditional logic (`BN_BITS2`, `NIST_INT64`).
- **Integration role:** Performance optimization path for ECC over standard NIST curves.
- **Risks:** Highly hand-optimized arithmetic with many carry/borrow paths; compiler aliasing sensitivities explicitly documented; assumptions on input range (`< p^2`) for fast path.
- **Study notes:** Verify fallback to `BN_nnmod` when range assumptions fail; inspect per-prime reduction identities against curve implementations.

### `sources/security/openssl/crypto/bn/bn_ppc.c`
- **Purpose:** PowerPC-specific dispatcher for Montgomery multiplication assembly variants.
- **Important symbols/config:** `bn_mul_mont` selecting `bn_mul4x_mont_int`, `bn_mul_mont_int`, optional fixed-n6 variants under `USE_FIXED_N6`, capability checks (`OPENSSL_ppccap_P`, `PPC_MADD300`).
- **Dependencies:** External asm entry points and PPC capability detection headers.
- **Integration role:** Supplies platform-optimized primitive used by generic montgomery code.
- **Risks:** Architecture/capability mismatches can select suboptimal or unavailable path; specialized fixed-size optimizations are narrow and easy to regress.
- **Study notes:** Validate compile-time defines and runtime capability bits together when benchmarking or debugging PPC behavior.

### `sources/security/openssl/crypto/bn/bn_prime.c`
- **Purpose:** Prime generation and primality testing (trial division + Miller-Rabin), including safe primes and callback-driven progress.
- **Important symbols/config:** `BN_generate_prime_ex2`, `ossl_bn_check_prime`, `ossl_bn_miller_rabin_is_prime`, sieve helpers `probable_prime` / `probable_prime_dh`, min MR rounds policy (`bn_mr_min_checks`).
- **Dependencies:** `bn_prime.h` prime table, BN random/mod/arithmetic APIs, Montgomery exponentiation for MR rounds.
- **Integration role:** Core for RSA/DSA/DH keygen and internal prime checks.
- **Risks:** Security depends on iteration policy and RNG quality; “generated prime” path intentionally allows caller-specified rounds (no minimum clamp).
- **Study notes:** Separate APIs by security contract: generic check (min-clamped) vs keygen internal check (caller rounds).

### `sources/security/openssl/crypto/bn/bn_prime.h`
- **Purpose:** Generated header containing first `NUMPRIMES` small primes used for trial division sieving.
- **Important symbols/config:** `typedef prime_t`, `#define NUMPRIMES 2048`, `static const prime_t primes[]`.
- **Dependencies:** Included by prime-generation code.
- **Integration role:** Deterministic lookup table accelerating composite rejection before Miller-Rabin.
- **Risks:** Regeneration drift or manual edits would desync assumptions; header explicitly says generated.
- **Study notes:** Treat as generated artifact; modify via `bn_prime.pl`, not by hand.

### `sources/security/openssl/crypto/bn/bn_prime.pl`
- **Purpose:** Generator script for `bn_prime.h`.
- **Important symbols/config:** Default count `2048`, incremental odd-prime generation via trial division, dynamic copyright year.
- **Dependencies:** Perl module `OpenSSL::copyright`.
- **Integration role:** Build-time/maintenance tool to refresh prime table.
- **Risks:** Toolchain dependency (Perl modules); changing generation count affects prime-testing performance characteristics.
- **Study notes:** Any change to table size should be evaluated against `calc_trial_divisions` and overall keygen performance.

### `sources/security/openssl/crypto/bn/bn_print.c`
- **Purpose:** Human-readable BN output (hex) and BN configuration string.
- **Important symbols/config:** `BN_print`, `BN_print_fp`, `BN_options`.
- **Dependencies:** BIO I/O layer, BN internals (`top`, `neg`).
- **Integration role:** Diagnostics/logging utility; not cryptographic core.
- **Risks:** Output is non-constant-time and unsuitable for secret material in sensitive logs.
- **Study notes:** Uses uppercase hex without prefix; strips leading zeros manually.

### `sources/security/openssl/crypto/bn/bn_rand.c`
- **Purpose:** Random BN generation APIs (public/private/testing), range sampling, constant-time fixed-top range generation, and deterministic-hardened DSA/ECDSA nonce generation.
- **Important symbols/config:** `bnrand`, `BN_rand_ex`, `BN_priv_rand_ex`, `bnrand_range`, `ossl_bn_priv_rand_range_fixed_top`, `ossl_bn_gen_dsa_nonce_fixed_top`.
- **Dependencies:** RAND subsystem (`RAND_bytes_ex`, `RAND_priv_bytes_ex`), EVP/SHA512 for nonce derivation, BN masking/fixed-top helpers.
- **Integration role:** Feeds prime generation, key generation, and signature nonce paths.
- **Risks:** Rejection loops bounded by `count=100`; misuse of non-private RNG API in secret contexts would weaken guarantees; fixed-top/const-time behavior differs under `BN_DEBUG`.
- **Study notes:** Nonce generation intentionally mixes RNG with private key+message to mitigate RNG failures.

### `sources/security/openssl/crypto/bn/bn_recp.c`
- **Purpose:** Reciprocal-based modular reduction/division context and operations.
- **Important symbols/config:** `BN_RECP_CTX_*`, `BN_div_recp`, `BN_mod_mul_reciprocal`, `BN_reciprocal`.
- **Dependencies:** General BN multiply/divide/shift APIs, BN_CTX temporaries.
- **Integration role:** Alternative modular arithmetic path (historical/performance niche vs montgomery).
- **Risks:** Context (`Nr`, `shift`) is mutable and not thread-share-safe; comments note non-thread-shareable behavior.
- **Study notes:** Watch correction loop in `BN_div_recp` (`j` bounded to 2) and error `BN_R_BAD_RECIPROCAL`.

### `sources/security/openssl/crypto/bn/bn_rsa_fips186_5.c`
- **Purpose:** FIPS 186-5 RSA prime construction routines using auxiliary primes and CRT-style derivation constraints.
- **Important symbols/config:** MR-round policies (`bn_rsa_fips186_5_*_MR_rounds`), size policies (`aux_prime_min/max`), `ossl_bn_rsa_fips186_5_gen_prob_primes`, `ossl_bn_rsa_fips186_5_derive_prime`, constant `ossl_bn_inv_sqrt_2`.
- **Dependencies:** Prime testing/generation APIs, BN modular arithmetic, coprimality checks with `e`, callback progression.
- **Integration role:** Standards-compliant RSA keygen backend for constrained/FIPS workflows.
- **Risks:** Strict bit-length and congruence constraints can cause generation failure loops; correctness depends on meeting FIPS table bounds and MR round counts.
- **Study notes:** Follow step mapping comments (A.1.6/B.9) to compare code path with spec requirements.

### `sources/security/openssl/crypto/bn/bn_s390x.c`
- **Purpose:** s390x hardware offload wrappers for modular exponentiation and CRT via zcrypt ioctls, with software fallback.
- **Important symbols/config:** `s390x_mod_exp_hw`, `s390x_mod_exp`, `s390x_crt`, runtime flags `OPENSSL_s390xcex`, `OPENSSL_s390xcex_nodev`.
- **Dependencies:** Linux s390x zcrypt ABI (`asm/zcrypt.h`, `ioctl`), BN binary conversion APIs.
- **Integration role:** Optional acceleration layer for RSA-related big-number operations.
- **Risks:** Device/file-descriptor lifecycle edge cases (EBADF/ENOTTY/ENODEV) handled with global disable flags; hardware CRT requires `p > q`.
- **Study notes:** Verify fallback behavior correctness first; treat hardware path as opportunistic optimization.

### `sources/security/openssl/crypto/bn/bn_shift.c`
- **Purpose:** Left/right bit shifts (single-bit and arbitrary), including fixed-top constant-time-aware internals.
- **Important symbols/config:** `BN_lshift1`, `BN_rshift1`, `BN_lshift`, `bn_lshift_fixed_top`, `BN_rshift`, `bn_rshift_fixed_top`.
- **Dependencies:** `bn_wexpand`, fixed-top flags, normalization helpers.
- **Integration role:** Core primitive used by modular algorithms, prime generation, reciprocal/montgomery setup.
- **Risks:** Constant-time notes apply only to parts of shift amount (`n/BN_BITS2` can still leak if secret); invalid negative shifts error out.
- **Study notes:** Distinguish APIs that auto-normalize (`BN_lshift/BN_rshift`) from fixed-top variants used internally.

### `sources/security/openssl/crypto/bn/bn_sparc.c`
- **Purpose:** SPARC-specific Montgomery multiplication dispatcher across VIS3/FPU/INT/T4 specialized routines.
- **Important symbols/config:** `bn_mul_mont` runtime capability checks (`OPENSSL_sparcv9cap_P`, `CFR_*`, `SPARCV9_*`) and worker selection by `num`.
- **Dependencies:** External SPARC asm implementations and capability detection.
- **Integration role:** Platform backend for montgomery primitive used by generic BN montgomery code.
- **Risks:** Complex runtime dispatch and retry behavior; wrong capability probes can impact correctness/perf.
- **Study notes:** Focus on `num` constraints (even, ranges, multiples) when reproducing path-specific issues.

### `sources/security/openssl/crypto/bn/bn_sqr.c`
- **Purpose:** Big-number squaring implementations (comba, normal, recursive) and top-level API wrappers.
- **Important symbols/config:** `BN_sqr`, `bn_sqr_fixed_top`, `bn_sqr_normal`, `bn_sqr_recursive`, thresholds `BN_SQR_RECURSIVE_SIZE_NORMAL`.
- **Dependencies:** low-level multiply helpers, BN_CTX scratch space, compile-time footprint option.
- **Integration role:** Performance-critical for exponentiation and primality paths.
- **Risks:** Recursive buffer sizing and temporary management are delicate; fixed-top output requires later normalization.
- **Study notes:** Like multiply, path depends strongly on operand limb count and compile flags.

### `sources/security/openssl/crypto/bn/bn_sqrt.c`
- **Purpose:** Modular square root `BN_mod_sqrt` using case splits and Tonelli-Shanks for odd prime moduli.
- **Important symbols/config:** Early cases for `p=2`, `a in {0,1}`, `e==1`, `e==2` optimized paths, general Tonelli-Shanks loop, verification step `ret^2 == a mod p`.
- **Dependencies:** modular multiply/square/exp, Kronecker symbol, random generation for non-square search, BN_CTX scratch.
- **Integration role:** Used in number-theoretic operations where square roots mod prime are required.
- **Risks:** Assumes prime modulus; non-prime `p` can produce errors or invalid outcomes; many branch-heavy paths.
- **Study notes:** The final verification block is essential to reject false roots/non-residues.

### `sources/security/openssl/crypto/bn/bn_srp.c`
- **Purpose:** Static SRP group parameters (RFC-style safe primes and generators) exposed as `BIGNUM` constants.
- **Important symbols/config:** `ossl_bn_group_{1024,1536,2048,3072,4096,6144,8192}`, generators `ossl_bn_generator_{2,5,19}`, packing macro `bn_pack4`.
- **Dependencies:** build-time `BN_BYTES` endianness/word-size packing.
- **Integration role:** Shared source of canonical SRP groups for SRP protocol code.
- **Risks:** Constants are static-data BNs (must never be mutated/expanded); portability depends on correct packing macros.
- **Study notes:** Verify group provenance and usage path in SRP code when auditing protocol parameters.

### `sources/security/openssl/crypto/bn/bn_word.c`
- **Purpose:** Single-word BN arithmetic helpers: mod/div/add/sub/mul by `BN_ULONG`.
- **Important symbols/config:** `BN_mod_word`, `BN_div_word`, `BN_add_word`, `BN_sub_word`, `BN_mul_word`.
- **Dependencies:** low-level word ops (`bn_div_words`, `bn_mul_words`), shifts, expand helpers.
- **Integration role:** Frequently used in setup/reduction code and incremental arithmetic.
- **Risks:** Edge cases around zero divisors, negative values, and normalization; non-`BN_LLONG` path has fallback behavior for large `w`.
- **Study notes:** These functions are small but semantically central; many higher-level routines rely on their exact carry/borrow behavior.

