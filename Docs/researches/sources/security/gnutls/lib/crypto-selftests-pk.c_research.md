# Research: sources/security/gnutls/lib/crypto-selftests-pk.c

Source group: `group-026623-6794ca07d7ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/lib/cipher.c`
- **Purpose:** TLS/DTLS record payload encryption/decryption path selector and implementation for TLS<=1.2 (`encrypt_packet`/`decrypt_packet`) and TLS 1.3 (`encrypt_packet_tls13`/`decrypt_packet_tls13`).
- **Important symbols/config:** `_gnutls_encrypt`, `_gnutls_decrypt`, `_gnutls_make_preamble`, `calc_enc_length_block/stream`; protocol split via `ver->tls13_sem`; EtM via `params->etm`; safe padding scan via `GNUTLS_SAFE_PADDING_CHECK`; DTLS length offset handling.
- **Dependencies:** `record_parameters_st` read/write cipher contexts, version helpers, random (`gnutls_rnd`), AEAD API (`gnutls_aead_cipher_encryptv/decrypt`), low-level auth-cipher wrappers, `memxor` for nonce derivation.
- **Integration role:** Core record-layer transform between plaintext records and wire ciphertext; updates record header length and consumes sequence numbers/IV material from connection state.
- **Risks:** High side-channel sensitivity (padding/type scan, MAC checks); nonce/IV misuse would be catastrophic; many size/path branches (AEAD/stream/block/EtM) increase regression risk.
- **Study notes:** Trace nonce construction differences: TLS1.2 AEAD explicit/implicit IV vs XOR-nonce ciphers vs TLS1.3 seq^IV. Also map where content type is authenticated (TLS1.3 inner type handling).

## FILE: `sources/security/gnutls/lib/cipher.h`
- **Purpose:** Public internal header for record encryption helpers.
- **Important symbols/config:** `_gnutls_encrypt`, `_gnutls_decrypt`, `_gnutls_make_preamble`, `cbc_mac_verify`, `MAX_PREAMBLE_SIZE`.
- **Dependencies:** Types from `gnutls_int.h` and record-layer structs.
- **Integration role:** Contract used by record I/O/state code to invoke packet transforms.
- **Risks:** Small API surface but security-critical semantics (e.g., preamble format) are centralized here.
- **Study notes:** Pair with `cipher.c` and `cbc_mac_verify` implementation (elsewhere) to understand CBC verification hardening.

## FILE: `sources/security/gnutls/lib/cipher_int.c`
- **Purpose:** Internal cipher/auth-cipher abstraction glue: backend selection, init/fallback, MAC+cipher composition, encrypt/decrypt/tag routines.
- **Important symbols/config:** `_gnutls_cipher_init`, `_gnutls_auth_cipher_init`, `_gnutls_auth_cipher_encrypt2_tag`, `_gnutls_auth_cipher_decrypt2`, `SR_FB` fallback macro, EtM handling, SSL3/GOST conditional behavior.
- **Dependencies:** crypto backend registry (`_gnutls_get_crypto_cipher`, `_gnutls_cipher_backend`), MAC/hash modules, FIPS/PKCS#11 switches.
- **Integration role:** Bridges negotiated cipher/MAC parameters to executable per-record operations used by record layer and public crypto APIs.
- **Risks:** Fallback/error paths are subtle; mixed NULL cipher + MAC and EtM/CBC logic can be fragile; incorrect tag staging order breaks interoperability/security.
- **Study notes:** Verify exact ordering of MAC vs encrypt for EtM vs MtE; examine how fallback to backend occurs on `GNUTLS_E_NEED_FALLBACK`.

## FILE: `sources/security/gnutls/lib/cipher_int.h`
- **Purpose:** Internal cipher handle/types and inline wrappers around backend function pointers.
- **Important symbols/config:** `cipher_hd_st`, `auth_cipher_hd_st`, inline `_gnutls_cipher_*`, `_gnutls_aead_cipher_*`, `_gnutls_auth_cipher_*`.
- **Dependencies:** `crypto-backend.h`, `gnutls/crypto.h`, error macros.
- **Integration role:** Uniform call surface used across lib for block/stream/AEAD ops and combined MAC+cipher paths.
- **Risks:** Many wrappers assume valid function pointers/handles; misuse can become runtime `GNUTLS_E_INVALID_REQUEST` or silent no-op semantics.
- **Study notes:** Note which wrappers return 0 on null handles vs explicit errors; this affects defensive checks upstream.

## FILE: `sources/security/gnutls/lib/common.mk`
- **Purpose:** Automake common C/C++ and linker flag definitions for `lib/`.
- **Important symbols/config:** `AM_CPPFLAGS`, `AM_CFLAGS` includes warning, stack, nettle/tasn1/idn2/p11-kit/zstd/coverage flags; `COMMON_LINK_FLAGS`; verbose gperf macros.
- **Dependencies:** Configure-time substituted variables.
- **Integration role:** Build-system baseline influencing security hardening flags and optional dependency inclusion.
- **Risks:** Misconfigured flags can silently drop hardening or features.
- **Study notes:** Cross-check generated `config.h`/`Makefile` to see which optional libs are active in this build.

## FILE: `sources/security/gnutls/lib/compress.c`
- **Purpose:** Compression method registry, dynamic loader init/deinit, and compress/decompress adapters (zlib/brotli/zstd).
- **Important symbols/config:** `comp_algs`, `alg_list`, `_gnutls_compression_init_method`, `_gnutls_compress_bound`, `_gnutls_compress`, `_gnutls_decompress`; compile guards `HAVE_ZLIB`, `HAVE_LIBBROTLI`, `HAVE_LIBZSTD`.
- **Dependencies:** dlwrap loaders (`gnutls_*_ensure_library`), runtime soname macros, backend library APIs.
- **Integration role:** Optional utility layer for compression operations; not TLS-record compression negotiation logic itself.
- **Risks:** Runtime library loading failures map mostly to internal/compression errors; potential ABI mismatch or decompression bomb concerns if caller bounds are weak.
- **Study notes:** Confirm call sites enforce size limits before decompress; review whether TLS-level compression is disabled elsewhere despite this utility support.

## FILE: `sources/security/gnutls/lib/compress.h`
- **Purpose:** Internal declarations for compression init/list/transform helpers.
- **Important symbols/config:** `_gnutls_compression_init_method`, `_gnutls_compression_deinit`, `_gnutls_compress_bound`, `_gnutls_compress`, `_gnutls_decompress`.
- **Dependencies:** `gnutls_int.h`.
- **Integration role:** Header boundary for compression consumers inside lib.
- **Risks:** Minimal; safety depends on callers providing bounded buffers.
- **Study notes:** Track all uses of `_gnutls_decompress` to assess input validation posture.

## FILE: `sources/security/gnutls/lib/constate.c`
- **Purpose:** Connection/record state lifecycle: key derivation, epoch creation/rotation, TLS1.2 vs TLS1.3 key installation, state GC/free.
- **Important symbols/config:** `_gnutls_epoch_set_keys`, `_gnutls_set_cipher_suite2`, `_tls13_set_keys`, `_tls13_update_keys`, `_gnutls_epoch_get/setup_next/gc`, `_gnutls_read/write_connection_state_init`, secret callback hook.
- **Dependencies:** PRF/HKDF derivation, cipher/mac registries, epoch lock (`epoch_lock`), DTLS window management, FIPS state transitions.
- **Integration role:** Central orchestrator connecting handshake results to active record crypto contexts and sequence/epoch tracking.
- **Risks:** Concurrency/refcount correctness around epoch slots; key/IV copy mistakes during updates can desync peers; incorrect stage transitions break TLS1.3 traffic-secret progression.
- **Study notes:** Follow `hs_stage_t` transitions and which side (read/write) each stage updates; inspect potential copy-size anomalies in IV copying during update paths.

## FILE: `sources/security/gnutls/lib/constate.h`
- **Purpose:** Prototypes/macros for epoch and connection-state management.
- **Important symbols/config:** `_gnutls_epoch_bump`, `_gnutls_epoch_get/setup_next/gc/free`, TLS1.3 state init functions, inline refcount helpers.
- **Dependencies:** Session and record parameter types.
- **Integration role:** Public internal API for handshake/record modules to manipulate epochs.
- **Risks:** Inline refcount inc/dec are simple and rely on external locking discipline; misuse can underflow (`usage_cnt < 0`).
- **Study notes:** Identify where refcount helpers are called to verify balanced increments/decrements around async record processing.

## FILE: `sources/security/gnutls/lib/crypto-api.c`
- **Purpose:** Public crypto API implementation (cipher, AEAD, HMAC/hash, HKDF/PBKDF2, key generation) layered over internal backend abstraction with FIPS state signaling.
- **Important symbols/config:** `gnutls_cipher_*`, `gnutls_aead_cipher_*`, vector AEAD (`encryptv/decryptv` + fallback), `_gnutls_pkcs7_unpad`, `gnutls_hmac_*`, `gnutls_hash_*`, `gnutls_hkdf_*`, `gnutls_pbkdf2`.
- **Dependencies:** `cipher_int` wrappers, iov iterator utilities, backend KDF interface, algorithm policy checks (`is_*_allowed` / FIPS-approved checks).
- **Integration role:** External-facing stable API entrypoints and internal convenience wrappers used by higher layers.
- **Risks:** Complex buffer arithmetic in vector/fallback paths; tag-size and in-place assumptions must stay consistent; FIPS status semantics can be easy to regress.
- **Study notes:** Compare fast-path vs fallback AEAD vector functions (tag placement/prefix handling). Review constant-time parts (`_gnutls_pkcs7_unpad`) and where caller still needs tag verification.

## FILE: `sources/security/gnutls/lib/crypto-api.h`
- **Purpose:** Internal helpers for AEAD handle init/deinit and HKDF internal variants.
- **Important symbols/config:** `_gnutls_aead_cipher_init`, `_gnutls_aead_cipher_deinit`, `_gnutls_hkdf_extract`, `_gnutls_hkdf_expand`.
- **Dependencies:** `gnutls_int.h`, cipher registry lookup.
- **Integration role:** Shared internal interface between connection-state/record code and crypto API implementation.
- **Risks:** Thin wrappers; incorrect cipher type passed yields invalid request.
- **Study notes:** Distinguish internal HKDF helpers (no FIPS state mutation) from public wrappers.

## FILE: `sources/security/gnutls/lib/crypto-backend.c`
- **Purpose:** Runtime registry and selection logic for crypto algorithm providers (cipher/mac/digest/rng), plus backend dispatch accessors and deprecation stubs.
- **Important symbols/config:** `_algo_register`, `_get_algo`, global lists `glob_cl/glob_ml/glob_dl`, priority globals, `_gnutls_*_backend()` dispatch (PKCS#11 FIPS override), `gnutls_crypto_single_*_register`.
- **Dependencies:** core backend op tables (`_gnutls_*_ops`), optional PKCS#11 provider detection.
- **Integration role:** Pluggability layer deciding which crypto implementation handles a given algorithm.
- **Risks:** Priority semantics are inverted (lower value wins); registration order/overwrite behavior can surprise integrators; deprecated registration APIs now no-op.
- **Study notes:** Audit callers expecting runtime override of cipher/mac/digest via deprecated APIs; only `single_*_register` paths are effective.

## FILE: `sources/security/gnutls/lib/crypto-backend.h`
- **Purpose:** Type system and API contracts for crypto backends (cipher/mac/digest/kdf/rng/pk/bigint) plus key-param structures.
- **Important symbols/config:** `gnutls_crypto_*_st` structs, pk param indices/macros (`RSA_*`, `ECC_*`, etc.), registration APIs, backend getter prototypes.
- **Dependencies:** `gnutls/crypto.h`.
- **Integration role:** Core ABI-like contract between generic lib logic and concrete crypto implementations.
- **Risks:** Large surface with many function-pointer contracts; any mismatch in param conventions (e.g., PK indices) can cause silent cryptographic failure.
- **Study notes:** Keep this as the canonical map for pk parameter layout and backend capabilities when reading `pk.c`, `cipher_int.c`, `crypto-api.c`.

## FILE: `sources/security/gnutls/lib/crypto-selftests-pk.c`
- **Purpose:** Public-key self-tests (known-answer and sign/verify/encrypt/decrypt/derive checks) used for POST/FIPS/runtime validation.
- **Important symbols/config:** `gnutls_pk_self_test`, helper tests `test_sig`, `test_known_sig`, `test_rsa_enc`, `test_dh`, `test_ecdh`; embedded test keys/signatures; behavior gates `GNUTLS_SELF_TEST_FLAG_ALL`, POST mode, FIPS mode.
- **Dependencies:** abstract key APIs (`gnutls_privkey/pubkey`), MPI helpers, pk derive/sign/verify APIs, debug logging.
- **Integration role:** Startup/compliance assurance for PK primitives and selected curves/algorithms.
- **Risks:** Hardcoded vectors and conditional compilation can leave coverage gaps depending on build flags; failures affect library state/compliance behavior.
- **Study notes:** Map which algorithms are KAT vs live-signature tests in POST vs non-POST paths; verify GOST/DSA/legacy curve coverage depends on build toggles (`ENABLE_*`).

