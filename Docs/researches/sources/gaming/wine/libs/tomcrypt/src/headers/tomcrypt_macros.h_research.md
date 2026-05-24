# Research: sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_macros.h

Source group: `group-020208-add8c67a2212`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt.h`
- **Purpose:** Umbrella public header for LibTomCrypt; defines global version/error constants and pulls in all subsystem headers.
- **Important symbols/config:** `CRYPT`/`SCRYPT` version IDs, `MAXBLOCKSIZE` (`128`), `TAB_SIZE` (descriptor table default `32`), global `CRYPT_*` error enum.
- **Dependencies:** Standard C headers, then `tomcrypt_custom.h`, then config/macros/cipher/hash/mac/prng/pk/math/misc/argchk/pkcs headers.
- **Integration role:** Single include point used by consumers to access the full API surface.
- **Risks:** Global compile-time switches in included headers heavily alter ABI/behavior; descriptor table cap (`TAB_SIZE`) can limit registrations.
- **Study notes:** Start API tracing from here, then follow descriptor registries (`cipher_descriptor`, `hash_descriptor`, `prng_descriptor`).

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_argchk.h`
- **Purpose:** Central argument-check policy via `LTC_ARGCHK` macros.
- **Important symbols/config:** `ARGTYPE` modes `0..4` (abort/assert/warn/no-op/return-error), `crypt_argchk(...)` noreturn hook.
- **Dependencies:** `ARGTYPE` from `tomcrypt_cfg.h`, `CRYPT_INVALID_ARG` return code.
- **Integration role:** Used broadly across library for precondition checks.
- **Risks:** Behavior changes by build profile; `ARGTYPE==3` disables checks; `ARGTYPE==0` is fatal.
- **Study notes:** In this tree, `tomcrypt_cfg.h` defaults `ARGTYPE` to `4` (error-return style).

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_cfg.h`
- **Purpose:** Platform/compiler portability and core type/endianness/perf configuration.
- **Important symbols/config:** `LTC_CALL`, `LTC_EXPORT`, function wrappers (`XMALLOC`, `XMEMCPY`, etc.), `ARGTYPE`, `LTC_ENCRYPT/LTC_DECRYPT`, endian/word-size detection, `ulong32/ulong64`, `LTC_FAST`, `LTC_HAVE_BSWAP_BUILTIN`.
- **Dependencies:** Compiler/platform predefined macros; custom allocator/memory macros.
- **Integration role:** Foundation used by all crypto code paths and macro expansions.
- **Risks:** Wrong endian/word-size detection breaks crypto correctness; fast-path aliasing/unaligned assumptions may be non-portable; R5900 block appears fragile and may define conflicting endianness.
- **Study notes:** Verify effective macro set per target toolchain before debugging algorithm behavior.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_cipher.h`
- **Purpose:** Symmetric and stream cipher interfaces, mode state structs, cipher registry descriptor.
- **Important symbols/config:** `symmetric_key` union; mode states (`symmetric_ECB/CFB/OFB/CBC/CTR/LRW/F8`, `symmetric_xts`); `ltc_cipher_descriptor` with setup/ecb/test/done and accelerator callbacks; `find/register_*` APIs.
- **Dependencies:** `MAXBLOCKSIZE`, algorithm feature flags (`LTC_*`), mutex macros.
- **Integration role:** Core block/stream engine consumed by MAC, AEAD, PRNG, and high-level APIs.
- **Risks:** Very large union/state footprint; legacy ciphers remain enabled unless policy-restricted; mode contexts are mutable and not safe for unsynchronized sharing.
- **Study notes:** Audit which descriptors are actually registered at startup and which are allowed by policy.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_custom.h`
- **Purpose:** Build-time feature matrix and libc abstraction defaults.
- **Important symbols/config:** Macro remaps (`XMALLOC`, `XMEM_NEQ`, etc.), profiles (`LTC_EASY`, `LTC_MINIMAL`, `LTC_NOTHING`), broad default enablement of ciphers/hashes/MACs/PRNGs/PK/PKCS/misc, dependency `#error` guards, pthread mutex macro layer.
- **Dependencies:** `tomcrypt_cfg.h`/feature macros throughout library.
- **Integration role:** Main “what gets built” switchboard.
- **Risks:** Default profile enables many weak/legacy algorithms; `LTC_NO_FILE` is forced; table options can add large memory cost (e.g., GCM/LRW tables).
- **Study notes:** Produce a hardened profile for Wine use rather than relying on broad defaults.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_hash.h`
- **Purpose:** Hash state definitions, hash descriptor registry, hash APIs.
- **Important symbols/config:** `hash_state` union, `ltc_hash_descriptor` (`init/process/done/test/hmac_block`), `find/register_hash`, one-shot helpers, `HASH_PROCESS` macro.
- **Dependencies:** Feature flags (`LTC_SHA*`, `LTC_MD*`, etc.), `LTC_ARGCHK`, `XMEMCPY`, `MIN`.
- **Integration role:** Base layer for HMAC/KDF/PKCS operations and integrity checks.
- **Risks:** Weak hashes are still exposed when enabled; length bookkeeping mixes types and must be handled carefully on 32-bit builds.
- **Study notes:** Confirm call sites avoid deprecated digests and enforce hash policy.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_mac.h`
- **Purpose:** MAC and AEAD API surface (HMAC, OMAC/PMAC/XCBC/F9, Poly1305, EAX/OCB/OCB3/CCM/GCM/ChaCha20-Poly1305, etc.).
- **Important symbols/config:** Per-algorithm `*_state` structs, streaming plus `*_memory` one-shot functions, encrypt/decrypt direction macros.
- **Dependencies:** Cipher/hash/prng headers and feature gating macros.
- **Integration role:** Authenticated integrity/confidentiality layer above primitive ciphers/hashes.
- **Risks:** Stateful APIs require strict call order and tag verification discipline; apparent preprocessor inconsistencies (`LRW_MODE` vs `LTC_LRW_MODE`, duplicated `LTC_GCM_MODE` check) merit source-level verification.
- **Study notes:** Focus on constant-time tag validation and misuse resistance at call sites.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_macros.h`
- **Purpose:** Endian load/store, swaps, rotate ops, and utility macros used by algorithms.
- **Important symbols/config:** `STORE/LOAD32/64{L,H}`, `ROL/ROR` and `ROL64/ROR64`, `MAX/MIN`, `byte`, `snprintf` compatibility shim.
- **Dependencies:** Endian/word-size/ASM config from `tomcrypt_cfg.h`; `XMEMCPY`.
- **Integration role:** Performance-critical low-level primitive layer.
- **Risks:** Compiler-specific inline asm and GNU statement expressions may reduce portability; fast paths assume valid alignment/aliasing conditions.
- **Study notes:** Validate selected macro branches for target compiler flags (`LTC_NO_ASM`, `__STRICT_ANSI__`).

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_math.h`
- **Purpose:** Abstracts big-integer backend via `ltc_math_descriptor`.
- **Important symbols/config:** `ltc_mp` global vtable, extensive function pointer contract (init/arithmetic/modexp/prime/ecc/rsa helpers), `LTC_MILLER_RABIN_REPS` default `40`, convenience `mp_*` macros.
- **Dependencies:** `prng_state`, PK types, backend descriptors (`ltm_desc`/`tfm_desc`/`gmp_desc`).
- **Integration role:** Mandatory bridge for RSA/DH/ECC/DSA and ASN.1 integer processing.
- **Risks:** Incorrect backend init leads to null/invalid function dispatch; backend feature differences can silently limit functionality/perf.
- **Study notes:** Confirm which descriptor is selected at runtime and whether ECC/RSA accelerated hooks exist.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_misc.h`
- **Purpose:** Misc utility APIs (base64/url, HKDF, mem helpers, checksums, constants listing).
- **Important symbols/config:** `mem_neq`, `zeromem`, `burn_stack`, `error_to_string`, `crypt_build_settings`, `adler32_state`, `crc32_state`, `compare_testvector`.
- **Dependencies:** Feature flags (`LTC_BASE64`, `LTC_HKDF`, `LTC_ADLER32`, `LTC_CRC32`).
- **Integration role:** Shared helper layer for diagnostics, encoding, KDF, testing, and bindings.
- **Risks:** Security depends on callers using `mem_neq` for sensitive compares consistently.
- **Study notes:** Trace where `crypt_build_settings` is surfaced for runtime introspection.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_pk.h`
- **Purpose:** Public-key, key-structure, and ASN.1/DER interfaces (RSA/Katja/DH/ECC/DSA + DER codecs).
- **Important symbols/config:** `PK_PUBLIC/PK_PRIVATE`, key structs (`rsa_key`, `ecc_key`, `dh_key`, `dsa_key`), PKCS-style wrappers/macros, DER type system (`ltc_asn1_type`, `ltc_asn1_list`), many import/export/sign/verify functions.
- **Dependencies:** PRNG, hash, math descriptor, PKCS/DER feature flags.
- **Integration role:** High-level asymmetric crypto and certificate/key parsing layer.
- **Risks:** Very broad API surface including legacy choices; many raw pointer fields require strict init/free discipline.
- **Study notes:** Identify exact formats/protocols Wine consumes to reduce exposed parsing/encryption paths.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_pkcs.h`
- **Purpose:** PKCS #1 padding and PKCS #5 KDF declarations.
- **Important symbols/config:** Padding enums (`LTC_PKCS_1_OAEP`, `PSS`, `V1_5`), `pkcs_1_mgf1`, OAEP/PSS encode/decode, PBKDF1/PBKDF2 functions.
- **Dependencies:** Hash and PRNG backends, RSA/math utilities.
- **Integration role:** Standards glue for RSA operations and password-derived keys.
- **Risks:** Legacy options (`V1_5`, PBKDF1) remain callable; callers must choose modern variants explicitly.
- **Study notes:** Check higher-level wrappers for fixed safe defaults (OAEP/PSS/PBKDF2).

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tomcrypt_prng.h`
- **Purpose:** PRNG states, descriptor registry, and entropy seeding APIs.
- **Important symbols/config:** `prng_state` union + `ready` flag + optional mutex, `ltc_prng_descriptor`, concrete PRNG APIs (Yarrow/Fortuna/RC4/ChaCha20/Sober128/Sprng), `rng_get_bytes`, `rng_make_prng`.
- **Dependencies:** Cipher/hash/stream state structs, thread macro config.
- **Integration role:** Randomness backbone for key generation, IVs/nonces, salts.
- **Risks:** Weak/legacy PRNGs coexist with stronger ones; quality of OS entropy path is platform-dependent; state locking correctness is critical.
- **Study notes:** Enforce an allowlist (Fortuna/ChaCha20 PRNG etc.) and validate seeding lifecycle.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tommath.h`
- **Purpose:** LibTomMath public API and compile-time numeric model.
- **Important symbols/config:** `mp_digit`/`mp_word` selection (`MP_64BIT`, `MP_32BIT`, etc.), `mp_int`, arithmetic/modexp/prime/radix APIs, tuning cutoffs (`KARATSUBA_*`, `TOOM_*`), `MP_PREC`.
- **Dependencies:** Standard integer headers; file I/O optionally disabled (`LTM_NO_FILE`).
- **Integration role:** Primary big-int implementation backing LibTomCrypt when `LTM_DESC` is active.
- **Risks:** Digit-size/config choices materially change performance and behavior; broad API requires careful error handling.
- **Study notes:** Compare effective compile options with expectations in `tomcrypt_math.h` descriptor mapping.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/headers/tommath_private.h`
- **Purpose:** LibTomMath internal/private declarations and helper macros.
- **Important symbols/config:** Internal fast/slow math prototypes (`s_mp_*`, `fast_mp_*`, `mp_exptmod_fast`), allocator indirection (`XMALLOC/XFREE/...`), `MP_SET_XLONG` helper macro.
- **Dependencies:** `tommath.h`, optional custom allocators.
- **Integration role:** Internal implementation contract not meant for external callers.
- **Risks:** Mixing allocator domains between tommath/tomcrypt can cause ownership bugs; private header leakage into external code would destabilize ABI expectations.
- **Study notes:** Ensure build uses consistent memory hooks across both libraries and that only internal units include this header.

