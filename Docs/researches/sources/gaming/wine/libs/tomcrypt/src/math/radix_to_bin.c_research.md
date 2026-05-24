# Research: sources/gaming/wine/libs/tomcrypt/src/math/radix_to_bin.c

Source group: `group-020213-12d1f0c65d10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tomcrypt/src/math/ltm_desc.c`
- **Purpose**: Implements `ltc_math_descriptor ltm_desc` for the LibTomMath backend (`LTM_DESC`), adapting LibTomCrypt’s generic math API to `mp_*` functions.
- **Important symbols/config**: `mpi_to_ltc_error`, `mpi_to_ltc_codes`, full descriptor table `ltm_desc`; feature gates `LTC_MECC`, `LTC_MECC_FP`, `LTC_ECC_SHAMIR`, `LTC_MRSA`.
- **Dependencies**: `tomcrypt.h`, `<tommath.h>`, allocator macros (`XCALLOC/XFREE`), argument checks (`LTC_ARGCHK*`), RSA/ECC helpers referenced in descriptor.
- **Integration role**: Core bridge layer; all high-level LTC code using abstract `mp_*` hooks resolves to these wrappers when LibTomMath is selected.
- **Risks**: Error mapping only covers `MP_OKAY/MP_MEM/MP_VAL`; any other LibTomMath error collapses to `CRYPT_ERROR` (reduced diagnosability). Wrapper correctness is critical because nearly all public-key math passes through here.
- **Study notes**: Compare this file with `tfm_desc.c` to understand backend portability contract and which operations are expected by LTC’s descriptor ABI.

## `sources/gaming/wine/libs/tomcrypt/src/math/multi.c`
- **Purpose**: Variadic helpers for batch big-int lifecycle under `LTC_MPI`: `ltc_init_multi`, `ltc_deinit_multi`, `ltc_cleanup_multi`.
- **Important symbols/config**: Requires NULL-terminated vararg list of pointers; cleanup paths on partial init failure.
- **Dependencies**: `tomcrypt.h`, `<stdarg.h>`, abstract math hooks `mp_init`/`mp_clear`.
- **Integration role**: Convenience utilities used by callers that need multiple temporaries and robust unwind logic.
- **Risks**: API is sentinel-driven; missing terminating `NULL` causes undefined vararg traversal. Safety depends on caller discipline.
- **Study notes**: Distinguish `deinit_multi` (expects initialized objects) vs `cleanup_multi` (NULL-safe pointer clearing).

## `sources/gaming/wine/libs/tomcrypt/src/math/radix_to_bin.c`
- **Purpose**: Converts radix string input to unsigned binary output via MPI parsing.
- **Important symbols/config**: `radix_to_bin(const void *in, int radix, void *out, unsigned long *len)`; returns `CRYPT_BUFFER_OVERFLOW` and required size via `*len`.
- **Dependencies**: `mp_init`, `mp_read_radix`, `mp_unsigned_bin_size`, `mp_to_unsigned_bin`, `mp_clear`.
- **Integration role**: Small format-conversion utility on top of active math backend.
- **Risks**: Assumes backend radix parser behavior (documented here as NUL-terminated input, radix 2..64 for default backends). Caller must provide valid buffer and manage length contract.
- **Study notes**: Good reference for LTC’s standard “size-query then write” pattern using `*len` in/out semantics.

## `sources/gaming/wine/libs/tomcrypt/src/math/rand_bn.c`
- **Purpose**: Random big-number generation helpers for DSA/ECC builds (`LTC_MDSA` or `LTC_MECC`): fixed bitlength and bounded range.
- **Important symbols/config**: `rand_bn_bits`, `rand_bn_upto`; PRNG gate via `prng_is_valid`; optional memory wipe under `LTC_CLEAN_STACK`.
- **Dependencies**: PRNG descriptor table (`prng_descriptor[wprng].read`), math hooks (`mp_read_unsigned_bin`, `mp_count_bits`, `mp_cmp_d`, `mp_cmp`).
- **Integration role**: Provides nonce/scalar-style random integers needed by asymmetric algorithms.
- **Risks**: Rejection sampling in `rand_bn_upto` is variable-time and unbounded-loop by design; depends on valid nontrivial `limit`. `rand_bn_bits` allows MSB zero (explicit in comment), so output is up to requested bitlength, not exact.
- **Study notes**: Note the acceptance condition `1 <= N < limit` and that zero is explicitly rejected.

## `sources/gaming/wine/libs/tomcrypt/src/math/rand_prime.c`
- **Purpose**: Generates probable primes (`rand_prime`) for RSA or generic math+PRNG builds.
- **Important symbols/config**: Negative `len` toggles `USE_BBS` mode; allowed prime size is 2..512 bytes; primality test uses `LTC_MILLER_RABIN_REPS`.
- **Dependencies**: PRNG validation/read, `mp_read_unsigned_bin`, `mp_prime_is_prime`, allocator macros, optional `LTC_CLEAN_STACK`.
- **Integration role**: Backend utility for keygen flows needing random primes.
- **Risks**: Probabilistic loop can run long; security depends on PRNG quality and chosen Miller-Rabin reps. Size cap (512 bytes) is a hard policy constraint.
- **Study notes**: Bit munging enforces top bits and oddness; in BBS mode it also enforces `p mod 4 == 3` via low-bit patterning.

## `sources/gaming/wine/libs/tomcrypt/src/math/tfm_desc.c`
- **Purpose**: Implements `ltc_math_descriptor tfm_desc` for TomsFastMath backend (`TFM_DESC`), analogous to `ltm_desc.c`.
- **Important symbols/config**: `tfm_to_ltc_error`, `tfm_to_ltc_codes`, descriptor table `tfm_desc`; optional accelerated ECC path under `LTC_MECC && LTC_MECC_ACCEL`.
- **Dependencies**: `tomcrypt.h`, `<tfm.h>`, `fp_*` API, RSA/ECC hooks in descriptor.
- **Integration role**: Alternate math engine adapter; selecting this backend routes LibTomCrypt MPI operations to TFM.
- **Risks**: Same reduced diagnosability for unmapped backend errors (`CRYPT_ERROR`). ECC accel routines are complex field-arithmetic code; correctness and side-channel properties are high-impact areas.
- **Study notes**: Compare operation-by-operation with `ltm_desc.c` to see abstraction invariants; `tfm_ecc_projective_add_point`/`dbl_point` are backend-specific performance specializations.

