# Research: sources/security/openssl/crypto/bn/bn_intern.c

Source group: `group-026826-f28bf3b6d18f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/crypto/bn/bn_add.c`
- **Purpose:** Core signed/unsigned big-integer add/subtract primitives (`BN_add`, `BN_sub`, `BN_uadd`, `BN_usub`).
- **Important symbols/config:** Sign handling via `neg`; magnitude compare with `BN_ucmp`; limb ops via `bn_add_words`/`bn_sub_words`; normalization checks `bn_check_top`, `bn_correct_top` patterns.
- **Dependencies/integration:** Used by nearly all higher BN math paths (division, exponentiation, inverse, GF2m helpers indirectly). Relies on allocation expansion `bn_wexpand`.
- **Risks/study notes:** `BN_usub` assumes `a>=b` and raises `BN_R_ARG2_LT_ARG3` otherwise; not constant-time (branches on compares/carries); aliasing is supported for unsigned add/sub paths but still worth auditing callsites.

### FILE: `sources/security/openssl/crypto/bn/bn_asm.c`
- **Purpose:** Low-level limb arithmetic and Comba/Montgomery helper kernels; C fallbacks for platform-optimized BN assembly interfaces.
- **Important symbols/config:** Compile-time paths on `BN_LLONG`, `BN_UMULT_HIGH`, `OPENSSL_SMALL_FOOTPRINT`, `OPENSSL_NO_ASM`, `OPENSSL_BN_ASM_MONT`; primitives include `bn_mul_words`, `bn_add_words`, `bn_div_words`, `bn_mul_comba{4,8}`, `bn_sqr_comba{4,8}`, `bn_mul_mont`.
- **Dependencies/integration:** Foundation for multiplication/squaring/reduction used by modular exponentiation and RSA/ECC internals.
- **Risks/study notes:** Many macro-heavy arithmetic carry/borrow invariants; behavior/perf/security varies by arch macros; some paths explicitly non-constant-time reference code, and `bn_mul_mont` may return `0` to force alternate caller path.

### FILE: `sources/security/openssl/crypto/bn/bn_blind.c`
- **Purpose:** RSA-style blinding state management and transform/invert operations (`BN_BLINDING_*`).
- **Important symbols/config:** `BN_BLINDING_COUNTER` (32-use refresh cadence), flags `BN_BLINDING_NO_RECREATE` / `NO_UPDATE`, optional `BN_MONT_CTX`, per-thread ownership (`tid`) and lock.
- **Dependencies/integration:** Uses RNG (`BN_priv_rand_range_ex`), modular inverse/exponentiation, Montgomery multiply/convert; consumed by private-key operations to mitigate timing attacks.
- **Risks/study notes:** Correct lifecycle/locking is critical; stale/uninitialized `A/Ai` fails with `BN_R_NOT_INITIALIZED`; update/recreate policy affects both security margin and performance.

### FILE: `sources/security/openssl/crypto/bn/bn_const.c`
- **Purpose:** Public accessors returning standard DH MODP primes from RFC2409/RFC3526.
- **Important symbols/config:** `COPY_BN` helper returns copy/dup; hardcoded byte arrays for 768/1024 and static BIGNUM constants for larger groups.
- **Dependencies/integration:** Pulls static group constants from `crypto/bn_dh.h`; used by DH parameter consumers needing canonical groups.
- **Risks/study notes:** Legacy small groups (e.g., 768/1024) are weak by modern standards; function correctness is straightforward but policy choice (which group to expose/use) is security-relevant.

### FILE: `sources/security/openssl/crypto/bn/bn_conv.c`
- **Purpose:** BIGNUM textual conversion and parsing (`hex`, `dec`, `asc`).
- **Important symbols/config:** `BN_bn2hex`, `BN_bn2dec` (non-FIPS), `BN_hex2bn`, `BN_dec2bn`, `BN_asc2bn`; careful size bounds and sign rules (no negative zero).
- **Dependencies/integration:** Uses `OPENSSL_malloc/free`, `BIO_snprintf`, digit helpers (`ossl_isxdigit`, `OPENSSL_hexchar2int`).
- **Risks/study notes:** Variable-time and allocation-heavy; parser length checks protect overflow (`INT_MAX/4` guards); decimal conversion loops use repeated division/multiplication and can be expensive for huge inputs.

### FILE: `sources/security/openssl/crypto/bn/bn_ctx.c`
- **Purpose:** Temporary BIGNUM arena/stack manager (`BN_CTX`) for scoped BN allocations.
- **Important symbols/config:** Pool chunking (`BN_CTX_POOL_SIZE=16`), frame stack growth (`BN_CTX_START_FRAMES=32`), secure flag propagation (`BN_FLG_SECURE`), overflow controls (`err_stack`, `too_many`).
- **Dependencies/integration:** Central allocator context used by almost all BN operations; optional tracing in non-FIPS.
- **Risks/study notes:** API discipline required (`BN_CTX_start`/`get`/`end` pairing); misuse causes leaks or hidden failures (`too_many` suppresses repeated errors); state reuse clears `BN_FLG_CONSTTIME` on fetched temporaries.

### FILE: `sources/security/openssl/crypto/bn/bn_depr.c`
- **Purpose:** Compatibility wrappers for deprecated prime-generation/primality APIs.
- **Important symbols/config:** `BN_generate_prime`, `BN_is_prime`, `BN_is_prime_fasttest`; adapts old callback style via `BN_GENCB_set_old`.
- **Dependencies/integration:** Delegates to modern `BN_generate_prime_ex` / `ossl_bn_check_prime`.
- **Risks/study notes:** Minimal logic, mostly API shims; long-term risk is technical debt and legacy callback behavior differences.

### FILE: `sources/security/openssl/crypto/bn/bn_dh.c`
- **Purpose:** Defines static BN constants for standardized DH/FFDHE parameter sets (p, q, g).
- **Important symbols/config:** `BN_DEF` word packing (32/64-bit dependent), `make_dh_bn` macro creating `BN_FLG_STATIC_DATA` BIGNUM objects; includes RFC3526, RFC5114, RFC7919 groups.
- **Dependencies/integration:** Exported via `crypto/bn_dh.h`; consumed by DH/TLS parameter selection and `bn_const.c` accessors.
- **Risks/study notes:** Static-data BIGNUMs must not be mutated/expanded; includes legacy groups (policy decisions matter more than code path complexity).

### FILE: `sources/security/openssl/crypto/bn/bn_div.c`
- **Purpose:** Division engine (`BN_div`, `bn_div_fixed_top`) with normalization and quotient/remainder generation.
- **Important symbols/config:** Constant-time-aware path assumptions, `bn_left_align`, optional asm `bn_div_words`/`BN_DIV3W`, fixed-top arithmetic for side-channel discipline.
- **Dependencies/integration:** Used by modular reduction/inversion and many higher operations; relies on BN_CTX temporaries and low-level add/sub/mul words.
- **Risks/study notes:** Correctness hinges on normalized divisor and carry/borrow fixes; constant-time claim has explicit preconditions (public divisor length, padded dividend); invalid zero-padding rejected early.

### FILE: `sources/security/openssl/crypto/bn/bn_err.c`
- **Purpose:** BN library reason-string table registration.
- **Important symbols/config:** `BN_str_reasons[]`, `ossl_err_load_BN_strings()`, `OPENSSL_NO_ERR` gating.
- **Dependencies/integration:** Hooks into OpenSSL global ERR subsystem for diagnostics.
- **Risks/study notes:** Low algorithmic risk; generated file, edits should come from generator pipeline.

### FILE: `sources/security/openssl/crypto/bn/bn_exp.c`
- **Purpose:** Exponentiation suite: plain, reciprocal, Montgomery, constant-time Montgomery, word-specialized, and dual-lane x2.
- **Important symbols/config:** Windowing (`TABLE_SIZE`, window helpers), `BN_CONSTTIME_SIZE_LIMIT`, architecture optimizations (`OPENSSL_BN_ASM_MONT5`, SPARC paths, RSAZ AVX/IFMA), fixed-top APIs.
- **Dependencies/integration:** Core for RSA/DSA/DH/ECC modular exponentiation; deeply tied to `BN_MONT_CTX`, low-level mont mul, and BN_CTX memory.
- **Risks/study notes:** Security-critical side-channel surface; constant-time path selection depends on flags and size limits; many architecture/fallback branches increase audit complexity; precomputation buffers are cleansed.

### FILE: `sources/security/openssl/crypto/bn/bn_exp2.c`
- **Purpose:** Computes `a1^p1 * a2^p2 mod m` with dual independent sliding windows in Montgomery domain.
- **Important symbols/config:** Separate tables `val1/val2`, per-exponent window sizes, single shared mont context.
- **Dependencies/integration:** Specialized optimization helper likely used by higher crypto code requiring product of two exponentiations.
- **Risks/study notes:** Not constant-time hardened like `*_consttime` variants (bit-dependent branches/table access); requires odd modulus.

### FILE: `sources/security/openssl/crypto/bn/bn_gcd.c`
- **Purpose:** Modular inverse, coprime check, and constant-time-inspired GCD implementations.
- **Important symbols/config:** `int_bn_mod_inverse`, `bn_mod_inverse_no_branch` (consttime-sensitive), binary inversion optimization for odd/small modulus, Bernstein-Yang style `BN_gcd`.
- **Dependencies/integration:** Feeds RSA key math, blinding setup, and primality-related workflows; uses BN division/add/sub/shift heavily.
- **Risks/study notes:** Mixed constant-time and variable-time code paths selected by flags/conditions; correctness and side-channel properties depend on caller flag hygiene (`BN_FLG_CONSTTIME`) and input shape.

### FILE: `sources/security/openssl/crypto/bn/bn_gf2m.c`
- **Purpose:** Arithmetic over binary fields GF(2^m): add/mod/mul/sqr/inv/div/exp/sqrt/quadratic solve and polynomial format conversion.
- **Important symbols/config:** Enabled under `!OPENSSL_NO_EC2M`; polynomial-array representation helpers (`BN_GF2m_poly2arr`, `arr2poly`); nibble-based squaring macros; iteration cap `MAX_ITERATIONS`.
- **Dependencies/integration:** Supports binary-field ECC operations; relies on BN core and BN_CTX; some assembly hook (`OPENSSL_BN_ASM_GF2m`).
- **Risks/study notes:** Inversion is variable-time with blinding wrapper (not strict constant-time); many wrappers allocate arrays sized by polynomial degree; parameter validation (odd polynomial, max field bits) is essential for safety/perf.

### FILE: `sources/security/openssl/crypto/bn/bn_intern.c`
- **Purpose:** Internal utility helpers for wNAF recoding and direct word-level BIGNUM access/mutation.
- **Important symbols/config:** `bn_compute_wNAF` (window 1..7), getters/setters (`bn_get_top`, `bn_set_words`, `bn_set_static_words`), zeroing/copy helpers.
- **Dependencies/integration:** Used by ECC/scalar multiplication and internal constant/static BIGNUM wiring.
- **Risks/study notes:** wNAF processing is branchy and not CT; `bn_set_static_words` sets `BN_FLG_STATIC_DATA` and must not be used with mutable storage assumptions.

### FILE: `sources/security/openssl/crypto/bn/bn_kron.c`
- **Purpose:** Computes Kronecker/Jacobi-style symbol `BN_kronecker(a,b)`.
- **Important symbols/config:** Uses parity table `tab[8]`, iterative reductions via shifts/mods, returns `-2` on internal error.
- **Dependencies/integration:** Number-theory helper potentially used in primality and quadratic residue contexts.
- **Risks/study notes:** Variable-time, branch-heavy algorithm; semantics around zero/even/sign cases are subtle and worth test coverage for edge inputs.

