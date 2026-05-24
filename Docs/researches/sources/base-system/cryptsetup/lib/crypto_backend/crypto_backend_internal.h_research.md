# Research: sources/base-system/cryptsetup/lib/crypto_backend/crypto_backend_internal.h

Source group: `group-001251-16abf95a0251`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/lib/crypto_backend/Makemodule.am`
- **Purpose**: Automake fragment defining `libcrypto_backend.la` composition.
- **Important symbols/config**: Conditional source inclusion via `CRYPTO_BACKEND_{GCRYPT,OPENSSL,NSS,KERNEL,NETTLE,MBEDTLS}`, `CRYPTO_INTERNAL_PBKDF2`, `CRYPTO_INTERNAL_ARGON2`; uses `@CRYPTO_CFLAGS@`.
- **Dependencies**: Optional `libargon2.la` when internal Argon2 is enabled.
- **Integration role**: Build-time switchboard selecting one backend implementation file plus shared helpers.
- **Risks**: Mis-set configure flags can create missing symbol/feature mismatches (e.g., Argon2 path not linked).
- **Study notes**: Compare with Meson file for parity of feature gating.

## `sources/base-system/cryptsetup/lib/crypto_backend/argon2_generic.c`
- **Purpose**: Unified Argon2 wrapper used when backend lacks native Argon2.
- **Important symbols/config**: `argon2()` dispatcher for `argon2i`/`argon2id`; compile gates `USE_INTERNAL_ARGON2 || HAVE_ARGON2_H`; `crypt_argon2_version()`.
- **Dependencies**: External `<argon2.h>` or bundled `argon2/argon2.h`; `crypt_backend_flags()`.
- **Integration role**: Fallback KDF implementation called by backend `crypt_pbkdf()` implementations.
- **Risks**: Returns mostly `-EINVAL` on failures, reducing diagnosability; assert enforces no double-native Argon2 path.
- **Study notes**: Error mapping is intentionally coarse except memory allocation failures.

## `sources/base-system/cryptsetup/lib/crypto_backend/base64.c`
- **Purpose**: RFC4648-compatible Base64 encode/decode helpers with whitespace-tolerant decode.
- **Important symbols/config**: `crypt_base64_encode`, `crypt_base64_decode`, `unbase64_next`, `WHITESPACE`.
- **Dependencies**: libc (`malloc`, `strchr`, `strlen`), public crypto backend header.
- **Integration role**: Utility layer for metadata/text encodings in higher cryptsetup paths.
- **Risks**: Decoder normalizes most errors to `-EINVAL`; rejects trailing non-whitespace as `-EINVAL` (via mapped `-ENAMETOOLONG`).
- **Study notes**: Decoder supports padded input and ignores interspersed whitespace.

## `sources/base-system/cryptsetup/lib/crypto_backend/cipher_check.c`
- **Purpose**: Kernel cipher throughput benchmark (encrypt/decrypt MB/s).
- **Important symbols/config**: `CIPHER_BLOCK_BYTES`, `CIPHER_TIME_MIN_MS`, `crypt_cipher_perf_kernel`.
- **Dependencies**: Kernel cipher API wrappers (`crypt_cipher_*_kernel`), `clock_gettime`.
- **Integration role**: Performance probing for cipher selection/reporting.
- **Risks**: Very small buffers produce `-ERANGE`; timing loop targets ~1s each direction and mutates buffer in place.
- **Study notes**: Uses wall clock monotonic raw; not simulating real storage IO.

## `sources/base-system/cryptsetup/lib/crypto_backend/cipher_generic.c`
- **Purpose**: Generic cipher metadata helpers (IV size, wrapped-key capability, kernel FIPS flag read).
- **Important symbols/config**: `cipher_algs[]`, `_get_alg`, `crypt_cipher_ivsize`, `crypt_cipher_wrapped_key`, `crypt_fips_mode_kernel`.
- **Dependencies**: libc file IO on `/proc/sys/crypto/fips_enabled`.
- **Integration role**: Shared policy/lookup logic used by storage and backend code.
- **Risks**: Static algorithm table requires maintenance for new ciphers/modes; mode matching is prefix-based for listed mode tags.
- **Study notes**: Special-cases `hctr2` IV size 32 and `ecb` IV size 0.

## `sources/base-system/cryptsetup/lib/crypto_backend/crc32.c`
- **Purpose**: Table-driven CRC32 and CRC32C implementations.
- **Important symbols/config**: `crc32_tab`, `crc32c_tab`, `compute_crc32`, exported `crypt_crc32`, `crypt_crc32c`.
- **Dependencies**: None beyond fixed-width types/header.
- **Integration role**: Lightweight checksum helpers for cryptsetup formats/metadata.
- **Risks**: No final XOR in generic routine by design; callers must apply scheme-specific post-processing if needed.
- **Study notes**: Seeded API supports incremental/variant usage.

## `sources/base-system/cryptsetup/lib/crypto_backend/crypto_backend.h`
- **Purpose**: Public backend abstraction API for hash/HMAC/RNG/PBKDF/cipher/storage/helpers.
- **Important symbols/config**: feature flags `CRYPT_BACKEND_KERNEL`, `CRYPT_BACKEND_PBKDF2_INT`, `CRYPT_BACKEND_ARGON2`; opaque structs; perf/limits APIs.
- **Dependencies**: standard types + optional `<uchar.h>`.
- **Integration role**: Stable contract implemented by each backend (`crypto_*.c`) and shared helpers.
- **Risks**: Return-code conventions are mostly negative errno but backend-specific behavior can vary.
- **Study notes**: Central entrypoint for comparing backend capability differences.

## `sources/base-system/cryptsetup/lib/crypto_backend/crypto_backend_internal.h`
- **Purpose**: Internal-only declarations shared inside backend module.
- **Important symbols/config**: `pkcs5_pbkdf2`, `argon2` wrapper, `crypt_cipher_kernel` struct/API, `crypt_internal_memeq`.
- **Dependencies**: includes public header.
- **Integration role**: Bridges generic helpers with backend implementations and AF_ALG fallback.
- **Risks**: Tight coupling to kernel-cipher helper interface (`tfmfd/opfd`) across multiple files.
- **Study notes**: Distinguishes public API from reusable internal primitives.

## `sources/base-system/cryptsetup/lib/crypto_backend/crypto_cipher_kernel.c`
- **Purpose**: Linux AF_ALG skcipher/aead userspace bridge, including BitLocker CCM helper.
- **Important symbols/config**: `ENABLE_AF_ALG` compile gate; `_crypt_cipher_init`, `_crypt_cipher_crypt`, `crypt_cipher_check_kernel`, `crypt_bitlk_decrypt_key_kernel`.
- **Dependencies**: Linux `if_alg.h`, sockets, `sendmsg` ancillary data (`ALG_SET_OP`, `ALG_SET_IV`).
- **Integration role**: Kernel crypto execution path and fallback for unsupported library ciphers.
- **Risks**: Subtle AF_ALG control-message handling; error flattening (`-EIO/-EINVAL`); AEAD `ALG_SET_AEAD_AUTHSIZE` call uses pointer variable pattern worth careful review.
- **Study notes**: Non-AF_ALG build stubs return `-ENOTSUP`/success-for-check to keep builds portable.

## `sources/base-system/cryptsetup/lib/crypto_backend/crypto_gcrypt.c`
- **Purpose**: libgcrypt backend implementing full crypto backend interface.
- **Important symbols/config**: backend init/version flags; Whirlpool bug probe; PBKDF2/Argon2 routing; optional kernel-cipher fallback.
- **Dependencies**: `gcrypt`, `pthread` (for Argon2 job dispatch), internal PBKDF/Argon2 wrappers.
- **Integration role**: One selectable backend providing hash/HMAC/RNG/PBKDF/cipher/BitLocker/FIPS handling.
- **Risks**: Complex conditional Argon2 path; secure-memory init behavior and privilege interactions; legacy whirlpool compatibility.
- **Study notes**: `crypt_backend_flags()` advertises native Argon2 only when libgcrypt supports it and internal Argon2 is not forced.

## `sources/base-system/cryptsetup/lib/crypto_backend/crypto_kernel.c`
- **Purpose**: Pure kernel-crypto backend (hash/HMAC/cipher via AF_ALG, PBKDF via internal helpers).
- **Important symbols/config**: `crypt_kernel_socket_init`, `hash_algs[]` mapping (names/length/block sizes), backend flag `CRYPT_BACKEND_KERNEL`.
- **Dependencies**: Linux AF_ALG, `uname`, internal `pkcs5_pbkdf2`/`argon2`.
- **Integration role**: Backend choice for kernel-only crypto execution.
- **Risks**: Linux-only; RNG unsupported (`-EINVAL`); algorithm availability dependent on kernel modules.
- **Study notes**: Measures PBKDF CPU time differently when kernel backend flag is set (see `pbkdf_check.c`).

## `sources/base-system/cryptsetup/lib/crypto_backend/crypto_mbedtls.c`
- **Purpose**: mbedTLS backend implementation.
- **Important symbols/config**: global DRBG/entropy init; hash/HMAC/cipher maps; PBKDF2 via ext/non-ext API; Argon2 via wrapper.
- **Dependencies**: mbedTLS MD/cipher/DRBG/CCM/PKCS5 APIs.
- **Integration role**: Alternative backend with userland cipher implementation (no kernel fallback in cipher path here).
- **Risks**: Limited hash/cipher algorithm coverage vs other backends; returns `-ENOTSUP` for FIPS RNG request.
- **Study notes**: Maintains separate encrypt/decrypt cipher contexts and disables CBC padding explicitly.

## `sources/base-system/cryptsetup/lib/crypto_backend/crypto_nettle.c`
- **Purpose**: Nettle backend (hash/HMAC/PBKDF2) with kernel-only cipher operations.
- **Important symbols/config**: `hash_algs[]` function-pointer table; SHA3 HMAC wrappers via macro; version string from nettle version macros.
- **Dependencies**: nettle hash/HMAC/pbkdf2/memops APIs + internal Argon2/kernel cipher helper.
- **Integration role**: Backend option emphasizing nettle digests while delegating block ciphers to AF_ALG.
- **Risks**: RNG unsupported; SHA3 support gated by `NETTLE_SHA3_FIPS202`; key material stored in heap for HMAC restart.
- **Study notes**: `crypt_backend_memeq` inverts `memeql_sec` result to align with memcmp-like semantics.

## `sources/base-system/cryptsetup/lib/crypto_backend/crypto_nss.c`
- **Purpose**: NSS backend for hash/HMAC/RNG with kernel-based block ciphers.
- **Important symbols/config**: NSS init/version handling; hash map includes block sizes for PBKDF2; `NSS_SecureMemcmp`.
- **Dependencies**: NSS/PK11 APIs + internal PBKDF2/Argon2/kernel cipher helper.
- **Integration role**: Backend variant where digest/HMAC/RNG are NSS, cipher path is kernel AF_ALG.
- **Risks**: Limited algorithm set (e.g., RIPEMD commented out); FIPS mode function always false.
- **Study notes**: HMAC state restart is done by re-beginning PK11 digest context.

## `sources/base-system/cryptsetup/lib/crypto_backend/crypto_openssl.c`
- **Purpose**: OpenSSL/LibreSSL backend with broad feature support and OpenSSL 3 provider handling.
- **Important symbols/config**: `OPENSSL3_API` detection, provider/context lifecycle, PBKDF2 and Argon2 KDF paths, cipher fallback to kernel.
- **Dependencies**: EVP/HMAC/RAND/KDF/provider APIs; internal Argon2 wrapper for unsupported builds.
- **Integration role**: Primary flexible backend, supporting both library ciphers and AF_ALG fallback.
- **Risks**: Heavy version-conditional logic; LibreSSL compatibility quirks; PBKDF2 integer-overflow concerns on old APIs (`CRYPT_BACKEND_PBKDF2_INT`).
- **Study notes**: Builds backend version string with loaded providers/threads/fips/argon2 flags.

## `sources/base-system/cryptsetup/lib/crypto_backend/crypto_storage.c`
- **Purpose**: Sector-level encryption wrapper emulating dm-crypt IV schemes over generic cipher API.
- **Important symbols/config**: `crypt_storage`/`crypt_sector_iv`; IV modes (`plain`, `plain64`, `essiv:<hash>`, `benbi`, `eboiv`, etc.); `large_iv` shift.
- **Dependencies**: cipher/hash APIs, endianness helpers from `bitops.h`.
- **Integration role**: Adapts generic cipher primitives to storage semantics used by volume operations.
- **Risks**: IV mode parsing/normalization complexity; strict sector alignment requirements; in-place buffer encryption/decryption loops.
- **Study notes**: ESSIV/EBOIV instantiate secondary ECB cipher context for IV derivation.

## `sources/base-system/cryptsetup/lib/crypto_backend/memutils.c`
- **Purpose**: hardened memory primitives for zeroing, copy, and constant-time equality.
- **Important symbols/config**: `crypt_backend_memzero`, `crypt_backend_memcpy`, `crypt_internal_memeq`; `noinline` and optional `zero_call_used_regs`.
- **Dependencies**: compiler feature macros, optional `explicit_bzero`.
- **Integration role**: Shared side-channel/sensitive-data hygiene utility across all backends.
- **Risks**: Correctness relies on compiler attributes/volatile behavior; platform/compiler variance.
- **Study notes**: Includes sanitizer-specific workaround disabling `explicit_bzero` path in MemorySanitizer builds.

## `sources/base-system/cryptsetup/lib/crypto_backend/meson.build`
- **Purpose**: Meson equivalent of backend library build wiring.
- **Important symbols/config**: `crypto-backend` option selects `crypto_@backend@.c`; toggles internal PBKDF2/Argon2; dependencies/link_with lists.
- **Dependencies**: `crypto_backend_library`, `clock_gettime`, optional internal/external argon2 targets.
- **Integration role**: Defines static `libcrypto_backend` for Meson-based builds.
- **Risks**: Build-option divergence from Automake can cause behavior drift if not kept synchronized.
- **Study notes**: Explicitly distinguishes internal argon2 library link vs external libargon2 dependency.

## `sources/base-system/cryptsetup/lib/crypto_backend/pbkdf2_generic.c`
- **Purpose**: Internal PKCS#5 PBKDF2 implementation using backend HMAC abstraction.
- **Important symbols/config**: `pkcs5_pbkdf2`, pre-hash path for long keys (`hash_block_size`), fixed temp buffers (`MAX_PRF_BLOCK_LEN`).
- **Dependencies**: `crypt_hmac_*`, `crypt_hash_*`, `alloca`, memutils.
- **Integration role**: Backend-independent PBKDF2 fallback and compatibility path for backends with limitations.
- **Risks**: Stack allocation via `alloca` and fixed buffer length assumptions; error handling mostly `-EINVAL`.
- **Study notes**: Explicitly wipes sensitive intermediates (`U`, `T`, temp key hash, salt+block buffer).

## `sources/base-system/cryptsetup/lib/crypto_backend/pbkdf_check.c`
- **Purpose**: PBKDF benchmark/tuning engine for PBKDF2 and Argon2 parameters.
- **Important symbols/config**: limits API (`crypt_pbkdf_get_limits`), sampling constants, `crypt_pbkdf_perf`, Argon2 parameter adjustment (`next_argon2_params`).
- **Dependencies**: `getrusage`, `clock_gettime`, backend flags, `crypt_pbkdf`.
- **Integration role**: Computes runtime-derived KDF settings matching target time and memory/parallel constraints.
- **Risks**: Timing variance by environment/hypervisor; early exits and coarse acceptance window can affect stability.
- **Study notes**: Uses wall-clock for Argon2 (multithreaded) and CPU time for PBKDF2, with kernel-backend/system-time adjustment.

## `sources/base-system/cryptsetup/lib/crypto_backend/utf8.c`
- **Purpose**: UTF-8/UTF-16LE conversion helpers adapted from systemd/GLib code.
- **Important symbols/config**: `crypt_utf16_to_utf8`, `crypt_utf8_to_utf16`, surrogate handling helpers, `crypt_char16_strlen`.
- **Dependencies**: `bitops.h` endian helpers; standard types/asserts.
- **Integration role**: Encoding conversion utility for passphrases/metadata paths needing UTF interop.
- **Risks**: Invalid sequences are often copied/ignored rather than hard-failed, which is permissive by design.
- **Study notes**: Input length semantics differ by function (`utf16` length in bytes, `utf8` length in bytes).

