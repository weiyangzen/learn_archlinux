### `sources/gaming/wine/libs/tomcrypt/src/hashes/sha2/sha224.c`
- **Purpose:** Defines SHA-224 as a SHA-256-based variant: custom IV, shared SHA-256 block processing, final digest truncated to 28 bytes.
- **Important symbols/config:** `sha224_desc` (name/id/OID/output/block size/function pointers), `sha224_init`, `sha224_done`, `sha224_test`; compiled only with `LTC_SHA224 && LTC_SHA256`; optional `LTC_TEST`, `LTC_CLEAN_STACK`.
- **Dependencies:** Relies on `sha256_process` and `sha256_done`; uses `hash_state`’s `sha256` union fields, `LTC_ARGCHK`, `XMEMCPY`, `zeromem`, `compare_testvector`.
- **Integration role:** Registers algorithm metadata + callbacks into LibTomCrypt descriptor system; acts as thin adapter over SHA-256 core.
- **Risks/edge cases:** Correctness depends on SHA-256 core behavior; truncation is straightforward but any upstream padding/length bug propagates; self-test coverage is only two standard vectors.
- **Study notes:** Good example of how LTC implements SHA-2 family variants via IV substitution and output truncation rather than duplicating compression logic.

### `sources/gaming/wine/libs/tomcrypt/src/hashes/sha2/sha256.c`
- **Purpose:** Full SHA-256 implementation (compress/init/process/finalize/self-test) plus descriptor registration.
- **Important symbols/config:** `sha256_desc`; macros `Ch/Maj/Sigma*/Gamma*`; `sha256_compress` (`_sha256_compress` when `LTC_CLEAN_STACK`); `HASH_PROCESS(sha256_process, ...)`; `LTC_SMALL_CODE` toggles looped constants table vs unrolled rounds.
- **Dependencies:** `tomcrypt.h` primitives/macros (`LOAD32H`, `STORE32H`, `RORc`, `LTC_ARGCHK`, `HASH_PROCESS`, `burn_stack`, `zeromem`); test helper `compare_testvector`.
- **Integration role:** Core 32-bit SHA-2 engine used directly by SHA-256 and indirectly by SHA-224 (`sha256_process`/`sha256_done` reuse).
- **Risks/edge cases:** Uses 64-bit message length field semantics via `md->sha256.length`; extreme-length handling constraints depend on `hash_state` type widths and `HASH_PROCESS` macro correctness; unrolled path is fast but harder to audit/maintain.
- **Study notes:** Compare `LTC_SMALL_CODE` and unrolled mode for code-size/perf tradeoff; inspect `HASH_PROCESS` macro definition to understand buffering, block dispatch, and length accounting.

### `sources/gaming/wine/libs/tomcrypt/src/hashes/sha2/sha384.c`
- **Purpose:** Defines SHA-384 as SHA-512 with SHA-384 IV and 48-byte output truncation.
- **Important symbols/config:** `sha384_desc`, `sha384_init`, `sha384_done`, `sha384_test`; enabled with `LTC_SHA384 && LTC_SHA512`.
- **Dependencies:** Uses `sha512_process` and `sha512_done`; accesses `hash_state.sha512`; shared LTC helpers/macros (`LTC_ARGCHK`, `XMEMCPY`, `zeromem`, `compare_testvector`).
- **Integration role:** Variant wrapper around SHA-512 core; descriptor enables algorithm lookup by name/OID and common hash API usage.
- **Risks/edge cases:** `sha384_done` ignores `sha512_done` return code and always returns `CRYPT_OK` after precheck, which can mask downstream errors if any are introduced later.
- **Study notes:** Pattern mirrors SHA-224/SHA-256 relationship, but on 64-bit SHA-512 core; useful for understanding family-wide reuse strategy.

### `sources/gaming/wine/libs/tomcrypt/src/hashes/sha2/sha512.c`
- **Purpose:** Full SHA-512 implementation with descriptor registration, compression, finalize logic, and self-tests.
- **Important symbols/config:** `sha512_desc`; `K[80]` constants; 64-bit logic macros (`ROR64c`, `Sigma*`, `Gamma*`); `sha512_compress`; `HASH_PROCESS(sha512_process, ..., 128)`; `LTC_SMALL_CODE` + `LTC_CLEAN_STACK` toggles.
- **Dependencies:** Core LTC macro layer (`LOAD64H`, `STORE64H`, `CONST64`, `LTC_ARGCHK`, `burn_stack`, `zeromem`, `HASH_PROCESS`); test helper `compare_testvector`.
- **Integration role:** Primary 64-bit SHA-2 core reused by SHA-384, SHA-512/224, SHA-512/256 adapters.
- **Risks/edge cases:** Code comments explicitly assume no hashing beyond `2^64` bits in final length encoding path; if caller semantics exceed this, digest behavior diverges from full 128-bit length-capable spec handling.
- **Study notes:** Unrolled-by-8 round scheduling is a readability/perf compromise; this file is the anchor for all SHA-512-derived variants in this tree.

### `sources/gaming/wine/libs/tomcrypt/src/hashes/sha2/sha512_224.c`
- **Purpose:** Implements SHA-512/224 variant via SHA-512 core with dedicated IV and 28-byte truncated output.
- **Important symbols/config:** `sha512_224_desc`, `sha512_224_init`, `sha512_224_done`, `sha512_224_test`; gated by `LTC_SHA512_224 && LTC_SHA512`.
- **Dependencies:** Reuses `sha512_process` and `sha512_done`; standard LTC utility macros and `hash_state.sha512`.
- **Integration role:** Adds SHA-512/224 as selectable hash descriptor without duplicating compression logic.
- **Risks/edge cases:** Closing preprocessor comment is inconsistent (`#endif /* defined(LTC_SHA384) ... */`) vs file condition (`LTC_SHA512_224`), which is harmless to compiler but misleading for maintenance; `sha512_224_done` also discards `sha512_done` return status.
- **Study notes:** Same adapter template as other truncated variants; review alongside SHA-512/256 for consistency checks.

### `sources/gaming/wine/libs/tomcrypt/src/hashes/sha2/sha512_256.c`
- **Purpose:** Implements SHA-512/256 variant via SHA-512 core with custom IV and 32-byte truncated output.
- **Important symbols/config:** `sha512_256_desc`, `sha512_256_init`, `sha512_256_done`, `sha512_256_test`; compiled with `LTC_SHA512_256 && LTC_SHA512`.
- **Dependencies:** Calls `sha512_process`/`sha512_done`; uses shared LTC macros and test harness (`compare_testvector`).
- **Integration role:** Registers SHA-512/256 into LibTomCrypt descriptor API as another SHA-512-derived profile.
- **Risks/edge cases:** Self-test label string typo `"SHA512-265"` (should be 256) can mislabel diagnostics; `sha512_256_done` ignores return code from `sha512_done`; trailing `#endif` comment also mismatches actual compile guard.
- **Study notes:** Functionally follows established variant-wrapper pattern; this file contains minor quality issues (naming/comment consistency) worth cleanup despite likely correct digest computation.
