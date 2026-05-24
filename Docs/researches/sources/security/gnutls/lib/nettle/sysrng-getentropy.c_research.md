# Research: sources/security/gnutls/lib/nettle/sysrng-getentropy.c

Source group: `group-026664-73c1c60c4ebc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/nettle/Makefile.am`
- Purpose: Automake recipe for building the internal `libcrypto.la` backend used by GnuTLS’s nettle provider.
- Important symbols/configuration: conditional source inclusion via `ENABLE_GOST`, `ENABLE_FIPS140`, `ENABLE_LEANCRYPTO`, `ENABLE_MINITASN1`, and platform RNG switches (`WINDOWS`, `HAVE_BCRYPT`, `HAVE_GETENTROPY`, `HAVE_KERN_ARND`).
- Dependencies: Nettle/Hogweed/GMP flags, GnuTLS internal include paths, optional GOST and DRBG self-test sources.
- Integration role: defines exactly which crypto primitives and RNG backends are compiled into this provider.
- Risks: build-time feature toggles can silently change algorithm availability/security posture; platform RNG source selection is security-critical.
- Study notes: this file is the map for “what code is even present” in later runtime behavior.

### `sources/security/gnutls/lib/nettle/cipher.c`
- Purpose: GnuTLS cipher abstraction over nettle block/stream/AEAD implementations.
- Important symbols/configuration: `struct nettle_cipher_st`, `struct nettle_cipher_ctx`, `builtin_ciphers[]`, `_gnutls_cipher_ops`, `record_aes_gcm_encrypt_size()` with `AES_GCM_ENCRYPT_MAX_BYTES`.
- Dependencies: nettle cipher/mode APIs (CBC/CFB/GCM/CCM/XTS/SIV/ChaCha), GOST optional codepaths, FIPS helpers/macros.
- Integration role: central dispatch for `init/setkey/setiv/encrypt/decrypt/aead/tag/auth` used by higher TLS record and crypto code.
- Risks: many per-algorithm special cases (IV sizes, AEAD tag rules, FIPS checks, Nettle v3/v4 API differences); wrong table wiring can break security invariants.
- Study notes: understand `builtin_ciphers[]` first; most behavior is data-driven through function pointers.

### `sources/security/gnutls/lib/nettle/gnettle.h`
- Purpose: tiny glue header for GMP/nettle bigint handling.
- Important symbols/configuration: `PRIME_CHECK_PARAM`, `TOMPZ(x)`, `SIZEOF_MPZT`.
- Dependencies: GMP internal `__mpz_struct`.
- Integration role: shared macros used by MPI/PK code for direct mpz interop.
- Risks: reliance on GMP internal struct layout assumptions.
- Study notes: small but foundational for the mpi wrapper layer.

### `sources/security/gnutls/lib/nettle/gost_keywrap.c`
- Purpose: GOST key wrapping/unwrapping helpers (CryptoPro style).
- Important symbols/configuration: `_gnutls_gost_get_param()`, `_gnutls_gost_key_wrap()`, `_gnutls_gost_key_unwrap()`, strict size checks.
- Dependencies: GOST28147 parameter sets and key wrap primitives.
- Integration role: exposes GOST CEK/KEK wrap/unwrap to higher GnuTLS APIs.
- Risks: parameter-set mismatch or size misuse leads to failures; alloc/free correctness is essential around secret material.
- Study notes: clean validation + explicit memory handling, with unwrap returning `GNUTLS_E_DECRYPTION_FAILED` on integrity failure.

### `sources/security/gnutls/lib/nettle/init.c`
- Purpose: initialize/deinitialize GMP allocator hooks for secure zeroization behavior.
- Important symbols/configuration: `gnutls_crypto_init()`, `gnutls_crypto_deinit()`, `gnutls_realloc_zero()`, `gnutls_free_zero()`.
- Dependencies: GMP `mp_get_memory_functions/mp_set_memory_functions`, libc allocators, `explicit_bzero`.
- Integration role: ensures big-number memory is wiped on free/realloc when default GMP allocators are in use.
- Risks: intentionally calls `abort()` on allocation failures in secure realloc path; allocator-hook interaction with embedding apps is delicate.
- Study notes: logic preserves non-default app-provided GMP allocators (e.g., GC environments).

### `sources/security/gnutls/lib/nettle/mac.c`
- Purpose: hash/MAC/KDF backend wrappers for nettle (HMAC, UMAC, CMAC, GMAC, digest, HKDF, PBKDF2).
- Important symbols/configuration: `struct nettle_hash_ctx`, `struct nettle_mac_ctx`, `_mac_ctx_init()`, `_ctx_init()`, `_gnutls_mac_ops`, `_gnutls_digest_ops`, `_gnutls_kdf_ops`.
- Dependencies: nettle hash/mac APIs, optional GOST MAC/hash support, NETTLE major-version conditionals.
- Integration role: unified backend used across TLS transcript hashing, HMACs, exporters, key derivation.
- Risks: many algorithm-specific key/nonce size assumptions (`abort()` on mismatches in wrappers), SHAKE “finished” state handling, version-conditional digest signatures.
- Study notes: GMAC is manually buffered to block boundaries; SHAKE uses `output` path instead of fixed `digest`.

### `sources/security/gnutls/lib/nettle/mpi.c`
- Purpose: bigint operation adapter from GnuTLS crypto-bigint API to GMP/nettle mpz.
- Important symbols/configuration: `_gnutls_mpi_ops`, format-aware print/scan (`USG`, `STD`, optional `ULE`), `wrap_nettle_prime_check()`.
- Dependencies: GMP/mpz, nettle mpz conversion helpers, optional GOST little-endian bignum helpers.
- Integration role: arithmetic substrate for PK operations, parameter generation, signature math.
- Risks: direct low-level memory access in `wrap_nettle_mpi_clear`; varargs init-multi cleanup path is complex and error-prone.
- Study notes: `prime_check` returns generic internal-error on composite and is documented as “ignored” by callers.

### `sources/security/gnutls/lib/nettle/pk.c`
- Purpose: major PK backend implementing derive/encrypt/decrypt/sign/verify/keygen/param checks for RSA, DSA, DH, ECDSA/ECDH, EdDSA/X25519/X448, GOST, and optional ML-KEM/ML-DSA.
- Important symbols/configuration: `_gnutls_pk_ops`, `_wrap_nettle_pk_*` family, curve support selectors, FIPS/audit state transitions, constant-time-ish RSA decrypt path `_wrap_nettle_pk_decrypt2()`.
- Dependencies: nettle RSA/DSA/ECC/EdDSA APIs, GnuTLS MPI and PK parameter structs, optional GOST code, optional leancrypto PQC.
- Integration role: core public-key engine for TLS handshakes, cert operations, and key management.
- Risks: very high complexity and many policy branches (FIPS approved/not-approved/error, deterministic DSA/ECDSA handling, OAEP/PSS parameter constraints, curve validation); subtle side-channel/error-handling correctness is critical.
- Study notes: read by operation class (`derive`, `sign/verify`, `gen/fixup`) and track where `not_approved` and `_gnutls_switch_fips_state()` are set.

### `sources/security/gnutls/lib/nettle/prf.c`
- Purpose: TLS PRF wrapper implementation (TLS 1.0 MD5+SHA1 and TLS 1.2 HMAC-based variants).
- Important symbols/configuration: `_gnutls_prf_raw()`, algorithm switch on MAC id.
- Dependencies: `tls10_prf`/`tls12_prf` internals and nettle HMAC contexts.
- Integration role: used for key schedule/exporter style PRF operations in legacy/TLS1.2 contexts.
- Risks: unsupported MAC input yields `GNUTLS_E_INVALID_REQUEST`; correctness depends on exact digest selection.
- Study notes: minimal glue, but cryptographically central.

### `sources/security/gnutls/lib/nettle/rnd-common.h`
- Purpose: shared RNG backend interface and system-entropy function pointer contract.
- Important symbols/configuration: `_rnd_get_system_entropy` function pointer, `_rnd_system_entropy_init/deinit`, `get_entropy_func`.
- Dependencies: platform headers and FIPS include.
- Integration role: common seam between high-level PRNG/DRBG logic and OS entropy providers.
- Risks: global function pointer initialization order matters.
- Study notes: key abstraction layer for swapping OS entropy source by platform file.

### `sources/security/gnutls/lib/nettle/rnd-fips.c`
- Purpose: FIPS RNG provider using DRBG AES-CTR + entropy health checks.
- Important symbols/configuration: `struct fips_ctx` with separate nonce/normal DRBGs, `get_entropy()` continuous test via SHA-256 hash comparison, `drbg_init/reseed`, `_gnutls_fips_rnd_ops`.
- Dependencies: internal DRBG (`drbg-aes`), `_rnd_get_system_entropy`, atfork detection, FIPS state APIs.
- Integration role: FIPS-mode random backend implementation.
- Risks: entropy-source failure or repeated entropy block triggers library error state; reseed/fork handling correctness is security-critical.
- Study notes: continuous test stores hash of last block (not raw block) for backward secrecy.

### `sources/security/gnutls/lib/nettle/rnd-fuzzer.c`
- Purpose: deterministic RNG backend for fuzzing builds only.
- Important symbols/configuration: guarded by `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`, custom `r48` generator, `_gnutls_fuzz_rnd_ops`.
- Dependencies: none beyond libc; separate from production RNG paths.
- Integration role: reproducible randomness for fuzz targets.
- Risks: explicitly insecure/predictable; must never leak into production configuration.
- Study notes: context is reset each call (`memset(ctx,0)`), making output highly deterministic.

### `sources/security/gnutls/lib/nettle/rnd.c`
- Purpose: non-FIPS default PRNG using ChaCha with reseed/rekey logic per randomness level.
- Important symbols/configuration: `prng_reseed_limits`, `prng_reseed_time`, `single_prng_init()`, `wrap_nettle_rnd()`, `_gnutls_rnd_ops`.
- Dependencies: `_rnd_get_system_entropy`, ChaCha, fork detection, timing.
- Integration role: primary runtime RNG when not using FIPS DRBG backend.
- Risks: recursion during nonce reseed path and key-level backtracking prevention needs careful reasoning; entropy-source reliability is foundational.
- Study notes: design separates nonce and normal/key generators and marks this path as FIPS “not approved”.

### `sources/security/gnutls/lib/nettle/sysrng-bcrypt.c`
- Purpose: Windows system entropy backend via CNG `BCryptGenRandom`.
- Important symbols/configuration: `device_fd` (`BCRYPT_ALG_HANDLE`), `_rnd_get_system_entropy_win32()`.
- Dependencies: Windows bcrypt API.
- Integration role: installs `_rnd_get_system_entropy` for Windows+CNG builds.
- Risks: provider-open failure disables RNG initialization.
- Study notes: modern Windows path (preferred over legacy CryptoAPI).

### `sources/security/gnutls/lib/nettle/sysrng-getentropy.c`
- Purpose: simple OS entropy backend using `getentropy()`.
- Important symbols/configuration: `_rnd_get_system_entropy_simple()`.
- Dependencies: libc/kernel `getentropy` (including Apple header path).
- Integration role: selected on platforms where `HAVE_GETENTROPY` is available.
- Risks: hard failure if syscall/API unavailable at runtime.
- Study notes: minimal and clean path; no manual file descriptor handling.

### `sources/security/gnutls/lib/nettle/sysrng-linux.c`
- Purpose: Linux entropy backend preferring `getrandom()` with fallback to `/dev/urandom`.
- Important symbols/configuration: `have_getrandom()`, `force_getrandom()`, `_rnd_get_system_entropy_getrandom()`, `_rnd_get_system_entropy_urandom()`.
- Dependencies: Linux syscall/libc interfaces, file I/O for fallback.
- Integration role: default Linux entropy provider used by higher PRNG/DRBG code.
- Risks: syscall compatibility handling (`ENOSYS`, EINTR loops), fallback correctness and error propagation.
- Study notes: open/read/close each `/dev/urandom` use (no persistent fd state).

### `sources/security/gnutls/lib/nettle/sysrng-netbsd.c`
- Purpose: NetBSD entropy backend via `sysctl(KERN_ARND)`.
- Important symbols/configuration: `_rnd_get_system_entropy_sysctl()` loop in max 32-byte requests.
- Dependencies: NetBSD `sysctl` interface.
- Integration role: platform-specific entropy provider.
- Risks: short reads or sysctl failures map to RNG device errors.
- Study notes: straightforward backend with chunked reads.

### `sources/security/gnutls/lib/nettle/sysrng-windows.c`
- Purpose: legacy Windows entropy backend via CryptoAPI `CryptGenRandom`.
- Important symbols/configuration: `HCRYPTPROV device_fd`, `CryptAcquireContext`/`CryptGenRandom`.
- Dependencies: Windows CryptoAPI.
- Integration role: fallback Windows provider when bcrypt path is not used.
- Risks: legacy API behavior and provider acquisition failures; security depends on platform crypto provider quality.
- Study notes: build system selects this vs `sysrng-bcrypt.c` based on `HAVE_BCRYPT`.

