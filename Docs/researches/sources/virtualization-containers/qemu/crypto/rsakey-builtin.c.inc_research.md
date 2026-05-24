# Research: sources/virtualization-containers/qemu/crypto/rsakey-builtin.c.inc

Source group: `group-036153-44715196ad43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/crypto/cipher-nettle.c.inc`
- Purpose: Nettle-backed block cipher implementation for QEMU crypto API (DES/3DES/AES/CAST5/Serpent/Twofish, optional SM4).
- Important symbols/config: macro-generated drivers (`DEFINE_ECB/CBC/CTR/XTS`), `qcrypto_length_check`, per-algo context structs, `qcrypto_cipher_supports`, `qcrypto_cipher_ctx_new`; gated by `CONFIG_CRYPTO_SM4`.
- Dependencies: Nettle cipher/mode headers, QEMU `QCryptoCipherDriver`, GLib allocators, QAPI error helpers.
- Integration role: Included by `cipher.c` when `CONFIG_NETTLE`; provides backend factory + driver vtables used by public cipher wrappers.
- Risks/study notes: `qcrypto_cipher_supports` advertises XTS broadly, but `ctx_new` rejects XTS for DES/3DES/CAST/SM4 (capability-report mismatch risk); IV is mutable state on context (caller must set/reset correctly across operations).

### `sources/virtualization-containers/qemu/crypto/cipher-stub.c.inc`
- Purpose: No-crypto-library fallback cipher backend.
- Important symbols/config: `qcrypto_cipher_supports` always false; `qcrypto_cipher_ctx_new` validates key length then errors.
- Dependencies: `qcrypto_cipher_validate_key_length`, QAPI error helpers.
- Integration role: Included by `cipher.c` when no gcrypt/nettle/gnutls cipher backend is available.
- Risks/study notes: Keeps API behavior deterministic for minimal builds; error text is explicit for diagnostics.

### `sources/virtualization-containers/qemu/crypto/cipher.c`
- Purpose: Backend-independent cipher API surface (construction, encrypt/decrypt/setiv/free, key/block/iv length helpers).
- Important symbols/config: `alg_key_len`, `alg_block_len`, `mode_need_iv`, `qcrypto_cipher_validate_key_length`; backend include switch (`CONFIG_GCRYPT/NETTLE/GNUTLS` else stub); optional AF_ALG fast path.
- Dependencies: `cipherpriv.h`, QAPI crypto enums/strings, backend `.inc` providers.
- Integration role: Central dispatcher for all QEMU cipher users.
- Risks/study notes: Validates XTS key structure (double-length keys); AF_ALG fallback to userspace backend is transparent.

### `sources/virtualization-containers/qemu/crypto/cipherpriv.h`
- Purpose: Private cipher driver contract and optional AF_ALG constructor declaration.
- Important symbols/config: `struct QCryptoCipherDriver` function pointers; `#ifdef CONFIG_AF_ALG` API.
- Dependencies: QAPI crypto types, `afalgpriv.h` when enabled.
- Integration role: Shared boundary between public cipher core and concrete backends.
- Risks/study notes: Small, stable ABI-like internal contract; mismatched driver methods would break runtime polymorphism.

### `sources/virtualization-containers/qemu/crypto/clmul.c`
- Purpose: Software carry-less multiplication helpers used in crypto math paths.
- Important symbols/config: lane-wise helpers (`clmul_8x8_low`, `clmul_8x4_*`, `clmul_16x2_*`, `clmul_32`, `clmul_64_gen`).
- Dependencies: `crypto/clmul.h`, `Int128` helpers.
- Integration role: Utility code for algorithms requiring GF(2) multiplication semantics.
- Risks/study notes: Bit-manipulation-heavy; correctness depends on masks/shifts and should be test-covered for endian-independent behavior.

### `sources/virtualization-containers/qemu/crypto/der.c`
- Purpose: Lightweight ASN.1 DER decode/encode utilities (focused on RSA-related structures).
- Important symbols/config: TLV decode pipeline (`qcrypto_der_decode_tlv`, definite-length enforcement), encode context/node linked list, tag macros.
- Dependencies: `crypto/der.h`, GLib allocators, QAPI errors.
- Integration role: Used by RSA key parsing/export paths (`rsakey*.c`).
- Risks/study notes: Rejects indefinite-length encodings intentionally; parser restores input pointer/length on failure (good transactional behavior).

### `sources/virtualization-containers/qemu/crypto/der.h`
- Purpose: Public interface for DER helper routines.
- Important symbols/config: decode callbacks (`QCryptoDERDecodeCb`), decode APIs for INT/SEQ/OID/OCTET/BIT/context tags, encode context lifecycle; OID constant for `rsaEncryption`.
- Dependencies: `qapi/error.h`.
- Integration role: Contract consumed by crypto key parsing and PKCS#8 assembly.
- Risks/study notes: API assumes caller manages schema semantics beyond tag/value extraction.

### `sources/virtualization-containers/qemu/crypto/hash-afalg.c`
- Purpose: Linux AF_ALG kernel-offload backend for hash and HMAC.
- Important symbols/config: AF_ALG name mapping (`md5`, `sha*`, `rmd160`, `hmac(...)`), send/recv helpers, hash/hmac drivers.
- Dependencies: socket/ALG APIs, `hashpriv.h`, `hmacpriv.h`, iovec utilities.
- Integration role: Preferred runtime backend when `CONFIG_AF_ALG` and kernel support are available.
- Risks/study notes: Runtime failures propagate from socket ops; result buffer length is strictly enforced against expected digest length.

### `sources/virtualization-containers/qemu/crypto/hash-gcrypt.c`
- Purpose: libgcrypt-backed hash backend.
- Important symbols/config: `qcrypto_hash_alg_map`, `qcrypto_hash_supports`, gcrypt context open/write/read/close.
- Dependencies: `<gcrypt.h>`, hash driver API.
- Integration role: `qcrypto_hash_lib_driver` implementation when gcrypt selected.
- Risks/study notes: Finalize copies digest before context close (correct); minor allocator-style inconsistency (`free(hash)` in one path vs `g_free`) is worth cleanup review.

### `sources/virtualization-containers/qemu/crypto/hash-glib.c`
- Purpose: GLib checksum fallback hash backend.
- Important symbols/config: limited algorithm map (`SHA224`/`RIPEMD160` unsupported), `GChecksum` lifecycle.
- Dependencies: GLib checksum API, hash driver API.
- Integration role: Last-resort hash backend when stronger crypto libs are unavailable.
- Risks/study notes: Feature coverage is reduced; callers must honor `qcrypto_hash_supports`.

### `sources/virtualization-containers/qemu/crypto/hash-gnutls.c`
- Purpose: GnuTLS-backed hash backend.
- Important symbols/config: enum mapping to `GNUTLS_DIG_*`, runtime support scan via `gnutls_digest_list`.
- Dependencies: `<gnutls/crypto.h>`, hash driver API.
- Integration role: Library backend alternative when gnutls is selected.
- Risks/study notes: Update/finalize error reporting is explicit; algorithm availability is runtime-queried, not just compile-time.

### `sources/virtualization-containers/qemu/crypto/hash-nettle.c`
- Purpose: Nettle-backed hash backend.
- Important symbols/config: function-pointer map (`init/write/result/len`) over a union context; optional SM3 support.
- Dependencies: Nettle hash headers, hash driver API.
- Integration role: Library backend when nettle selected.
- Risks/study notes: Compact generic dispatch pattern; relies on map completeness for each enum slot.

### `sources/virtualization-containers/qemu/crypto/hash.c`
- Purpose: Public hash API orchestration and convenience encoders (raw/hex/base64).
- Important symbols/config: digest length table, AF_ALG-first selection then lib driver fallback, `qcrypto_hash_*v` iovec entrypoints.
- Dependencies: backend drivers via `hashpriv.h`, GLib base64.
- Integration role: Single entrypoint used by other crypto modules (e.g., ESSIV, PBKDF support checks).
- Risks/study notes: Repeated finalize on same context semantics depend on backend behavior; API enforces support checks before construction.

### `sources/virtualization-containers/qemu/crypto/hashpriv.h`
- Purpose: Private hash driver interface and backend symbols.
- Important symbols/config: `QCryptoHashDriver` vtable; optional AF_ALG driver declaration.
- Dependencies: `crypto/hash.h`, optional `afalgpriv.h`.
- Integration role: Internal polymorphic boundary for hash backends.
- Risks/study notes: Simple and stable; driver completeness is critical.

### `sources/virtualization-containers/qemu/crypto/hmac-gcrypt.c`
- Purpose: libgcrypt HMAC backend.
- Important symbols/config: `qcrypto_hmac_alg_map`, `qcrypto_hmac_ctx_new`, `qcrypto_gcrypt_hmac_bytesv`, reset after read.
- Dependencies: `<gcrypt.h>`, hmac driver API.
- Integration role: `qcrypto_hmac_lib_driver` when gcrypt chosen.
- Risks/study notes: Context reset after each `bytesv` enables reuse; robust key/setup error handling.

### `sources/virtualization-containers/qemu/crypto/hmac-glib.c`
- Purpose: GLib GHmac fallback backend.
- Important symbols/config: partial algorithm support map; `g_hmac_new/update/get_digest`.
- Dependencies: GLib HMAC, hmac driver API.
- Integration role: Lowest-capability fallback backend.
- Risks/study notes: No explicit reset after digest; repeated calls may reflect cumulative state depending on GHmac semantics.

### `sources/virtualization-containers/qemu/crypto/hmac-gnutls.c`
- Purpose: GnuTLS HMAC backend.
- Important symbols/config: algorithm map to `GNUTLS_MAC_*`; context init/update/output/deinit.
- Dependencies: `<gnutls/crypto.h>`, hmac driver API.
- Integration role: Library backend when gnutls path selected.
- Risks/study notes: Support detection uses digest list pattern similar to hash backend; output length strictly validated.

### `sources/virtualization-containers/qemu/crypto/hmac-nettle.c`
- Purpose: Nettle HMAC backend.
- Important symbols/config: function-pointer map (`setkey/update/digest/len`) over union ctx; optional SM3.
- Dependencies: `<nettle/hmac.h>`, hmac driver API.
- Integration role: Library backend when nettle selected.
- Risks/study notes: `bytesv` loop appears suspicious (`update(..., len, ...)` and `base += len` after `len -= shortlen`), likely a chunking bug for large buffers.

### `sources/virtualization-containers/qemu/crypto/hmac.c`
- Purpose: Public HMAC API wrapper and digest formatting.
- Important symbols/config: driver-dispatched `bytesv`, AF_ALG-first context selection, hex digest helper.
- Dependencies: `hmacpriv.h`, iovec helpers.
- Integration role: Stable frontend used by higher-level crypto consumers.
- Risks/study notes: Driver chosen at construction; behavior differences (reset/reuse) are backend-defined.

### `sources/virtualization-containers/qemu/crypto/hmacpriv.h`
- Purpose: Private HMAC driver contract and constructor declarations.
- Important symbols/config: `QCryptoHmacDriver` vtable; `qcrypto_hmac_ctx_new`; optional AF_ALG symbols.
- Dependencies: optional `afalgpriv.h`.
- Integration role: Internal backend abstraction.
- Risks/study notes: Minimal but central to polymorphic dispatch correctness.

### `sources/virtualization-containers/qemu/crypto/init.c`
- Purpose: Global crypto subsystem initialization.
- Important symbols/config: optional `gnutls_global_init`, gcrypt initialization completion, mandatory `qcrypto_random_init`.
- Dependencies: gnutls/gcrypt compile flags, random provider.
- Integration role: Startup prerequisite for crypto operations.
- Risks/study notes: Partial init failure paths return early; no explicit global teardown here.

### `sources/virtualization-containers/qemu/crypto/ivgen-essiv.c`
- Purpose: ESSIV IV generator (`IV = E_{hash(key)}(sector)` style).
- Important symbols/config: hash-derived salt, ECB cipher context creation, sector LE encoding.
- Dependencies: hash + cipher APIs, `ivgenpriv.h`.
- Integration role: One `QCryptoIVGenDriver` for block encryption modes needing deterministic per-sector IVs.
- Risks/study notes: Security depends on chosen hash/cipher pairing; truncates salt to cipher key length.

### `sources/virtualization-containers/qemu/crypto/ivgen-essiv.h`
- Purpose: ESSIV driver declaration header.
- Important symbols/config: `extern struct QCryptoIVGenDriver qcrypto_ivgen_essiv`.
- Dependencies: `ivgenpriv.h`.
- Integration role: Wiring for `ivgen.c` dispatch.
- Risks/study notes: No logic; purely linkage.

### `sources/virtualization-containers/qemu/crypto/ivgen-plain.c`
- Purpose: Plain 32-bit sector-based IV generator.
- Important symbols/config: LE32 lower sector bits copied into IV prefix, zero-padding remainder.
- Dependencies: byte-swap helpers, `ivgen-plain.h`.
- Integration role: Legacy/simple IV generation option.
- Risks/study notes: Uses only low 32 bits of sector (wraparound risk on large addressing).

### `sources/virtualization-containers/qemu/crypto/ivgen-plain.h`
- Purpose: Plain IV driver declaration.
- Important symbols/config: `extern qcrypto_ivgen_plain`.
- Dependencies: `ivgenpriv.h`.
- Integration role: Dispatch registration.
- Risks/study notes: None beyond interface declaration.

### `sources/virtualization-containers/qemu/crypto/ivgen-plain64.c`
- Purpose: 64-bit sector-based plain IV generator.
- Important symbols/config: LE64 sector encoding into IV prefix.
- Dependencies: byte-swap helpers, includes `ivgen-plain.h` but exports `qcrypto_ivgen_plain64`.
- Integration role: Expanded-address alternative to plain32.
- Risks/study notes: Header include name is slightly non-obvious (`plain.h` from `plain64.c`), but functionally fine.

### `sources/virtualization-containers/qemu/crypto/ivgen-plain64.h`
- Purpose: Plain64 driver declaration.
- Important symbols/config: `extern qcrypto_ivgen_plain64`.
- Dependencies: `ivgenpriv.h`.
- Integration role: Used by `ivgen.c` dispatch.
- Risks/study notes: Declaration-only.

### `sources/virtualization-containers/qemu/crypto/ivgen.c`
- Purpose: Public IV generator factory/dispatcher and lifecycle.
- Important symbols/config: `qcrypto_ivgen_new`, algorithm switch for PLAIN/PLAIN64/ESSIV, wrappers for calculate/getters/free.
- Dependencies: `ivgenpriv.h` + concrete driver headers.
- Integration role: Common entrypoint for block crypto code requiring per-sector IV derivation.
- Risks/study notes: Construction stores requested cipher/hash regardless of algorithm; driver `init` decides whether key/hash are used.

### `sources/virtualization-containers/qemu/crypto/ivgenpriv.h`
- Purpose: Private IV generator driver and object layout.
- Important symbols/config: `QCryptoIVGenDriver` vtable, `QCryptoIVGen` fields (`driver/private/algorithm/cipher/hash`).
- Dependencies: `crypto/ivgen.h`.
- Integration role: Internal polymorphic abstraction.
- Risks/study notes: Backend implementers must maintain `private` cleanup symmetry.

### `sources/virtualization-containers/qemu/crypto/meson.build`
- Purpose: Build-time backend selection and source inclusion for crypto subsystem.
- Important symbols/config: mutually exclusive hash/hmac/pbkdf backend selection (`nettle` > `gcrypt` > `gnutls` > glib/stub), optional `afalg`, `keyring`, util random backend choice.
- Dependencies: Meson feature probes (`gnutls.found()`, `nettle.found()`, `have_afalg`, etc.).
- Integration role: Determines compiled capability matrix and which `.c` implementations are active.
- Risks/study notes: Build config directly impacts runtime API support; fallback paths may silently reduce algorithm coverage.

### `sources/virtualization-containers/qemu/crypto/pbkdf-gcrypt.c`
- Purpose: PBKDF2 implementation via libgcrypt.
- Important symbols/config: hash support switch, hash map to `GCRY_MD_*`, iteration upper-bound check (`ULONG_MAX`).
- Dependencies: `<gcrypt.h>`, hash support API.
- Integration role: Active PBKDF backend under gcrypt builds.
- Risks/study notes: Allows MD5 PBKDF2 (compatibility, not modern recommendation); clear error paths on unsupported hash/iteration range.

### `sources/virtualization-containers/qemu/crypto/pbkdf-gnutls.c`
- Purpose: PBKDF2 implementation via GnuTLS.
- Important symbols/config: hash map to `GNUTLS_DIG_*`, iteration bound (`ULONG_MAX`), datum wrappers.
- Dependencies: `<gnutls/crypto.h>`, hash support API.
- Integration role: PBKDF backend for gnutls builds.
- Risks/study notes: No SM3 mapping here; support is narrower than some other backends.

### `sources/virtualization-containers/qemu/crypto/pbkdf-nettle.c`
- Purpose: PBKDF2 implementation using Nettle HMAC primitives.
- Important symbols/config: per-hash union context and `PBKDF2(...)` macro call per case; iteration bound (`UINT_MAX`).
- Dependencies: Nettle pbkdf2/hmac headers.
- Integration role: PBKDF backend for nettle builds.
- Risks/study notes: `qcrypto_pbkdf2_supports` omits MD5 but implementation has MD5 case, indicating support-report inconsistency.

### `sources/virtualization-containers/qemu/crypto/pbkdf-stub.c`
- Purpose: Stub PBKDF backend when no library support exists.
- Important symbols/config: supports=false, `qcrypto_pbkdf2` returns `ENOSYS`.
- Dependencies: `crypto/pbkdf.h`, QAPI error helpers.
- Integration role: Keeps API linkable in minimal builds.
- Risks/study notes: Explicit failure message helps operators diagnose missing crypto features.

### `sources/virtualization-containers/qemu/crypto/pbkdf.c`
- Purpose: PBKDF2 iteration auto-tuning utility (targeting ~1s CPU cost), plus platform CPU-time probes.
- Important symbols/config: `qcrypto_pbkdf2_get_thread_cpu` platform branches, worker thread `threaded_qcrypto_pbkdf2_count_iters`.
- Dependencies: thread API, PBKDF backend, platform timing APIs.
- Integration role: Used to derive iteration counts appropriate for local performance.
- Risks/study notes: Accuracy depends on thread CPU accounting granularity; includes sanity checks for zero deltas.

### `sources/virtualization-containers/qemu/crypto/random-gcrypt.c`
- Purpose: Random bytes provider using libgcrypt.
- Important symbols/config: `gcry_randomize(..., GCRY_STRONG_RANDOM)`, trivial init.
- Dependencies: gcrypt.
- Integration role: Selected random backend in gcrypt builds.
- Risks/study notes: No runtime error reporting path from `gcry_randomize` here.

### `sources/virtualization-containers/qemu/crypto/random-gnutls.c`
- Purpose: Random bytes provider using GnuTLS.
- Important symbols/config: `gnutls_rnd(GNUTLS_RND_RANDOM)`, error propagation on failure.
- Dependencies: gnutls.
- Integration role: Selected random backend in gnutls builds.
- Risks/study notes: Clear failure handling; init is no-op.

### `sources/virtualization-containers/qemu/crypto/random-none.c`
- Purpose: Explicit “no RNG” backend.
- Important symbols/config: init success, `qcrypto_random_bytes` always errors.
- Dependencies: QAPI error helpers.
- Integration role: Used when build opts into `rng_none`.
- Risks/study notes: Safe fail-closed behavior for random generation.

### `sources/virtualization-containers/qemu/crypto/random-platform.c`
- Purpose: OS entropy backend (Windows CryptoAPI, Linux `getrandom` or `/dev/urandom` fallback).
- Important symbols/config: init selects source (`fd=-1` for getrandom path), robust retry loops handling partial reads/EINTR.
- Dependencies: platform syscalls/APIs.
- Integration role: Default random backend when no crypto library RNG backend is selected.
- Risks/study notes: Good resilience for short reads/signals; `/dev/random` fallback only if `/dev/urandom` absent.

### `sources/virtualization-containers/qemu/crypto/rsakey-builtin.c.inc`
- Purpose: Built-in DER-based RSA key parser (public/private PKCS#1-like structures).
- Important symbols/config: callbacks `extract_mpi/version/seq`, parse functions for public/private key sequences, version 1 compatibility note for `otherPrimeInfos`.
- Dependencies: `der.h`, `rsakey.h`.
- Integration role: Fallback parser when nettle/hogweed ASN.1 parser is not used.
- Risks/study notes: Strict structure checks; compatibility exception for kernel unit-test quirk is documented as temporary.

### `sources/virtualization-containers/qemu/crypto/rsakey-nettle.c.inc`
- Purpose: Nettle ASN.1 iterator-based RSA key parser.
- Important symbols/config: `asn1_der_iterator_*` flow, `DumpMPI/GetMPI`, version handling, optional `otherPrimeInfos`.
- Dependencies: `<nettle/asn1.h>`, `rsakey.h`.
- Integration role: Preferred parser when `CONFIG_NETTLE && CONFIG_HOGWEED`.
- Risks/study notes: Error reporting is coarser (“Failed to parse ...”); still enforces sequence structure and field order.

### `sources/virtualization-containers/qemu/crypto/rsakey.c`
- Purpose: RSA key object utilities: free routine, PKCS#8 private key export wrapper, parser backend selection.
- Important symbols/config: `qcrypto_akcipher_rsakey_export_p8info`, compile-time include of nettle vs builtin parser.
- Dependencies: DER encoder, RSA key structs, build flags.
- Integration role: Single front for RSA key parse/export used by asymmetric crypto code.
- Risks/study notes: Export routine wraps raw RSA key into PrivateKeyInfo without encryption.

### `sources/virtualization-containers/qemu/crypto/rsakey.h`
- Purpose: RSA key parser/export public definitions and key field structs.
- Important symbols/config: `QCryptoAkCipherMPI`, `QCryptoAkCipherRSAKey` fields (`n,e,d,p,q,dp,dq,u`), parse/export/free APIs.
- Dependencies: `crypto/akcipher.h`, host utils.
- Integration role: API contract between key parser and RSA/akcipher users.
- Risks/study notes: MPI buffers are raw DER INTEGER payload copies (two’s-complement encoded), not normalized bigints.

### `sources/virtualization-containers/qemu/crypto/secret.c`
- Purpose: Concrete secret object that loads secret bytes from inline `data` or filesystem `file`.
- Important symbols/config: `qcrypto_secret_load_data`, QOM properties (`data`, `file`), class registration.
- Dependencies: `secret_common` base class, GLib file I/O, QOM.
- Integration role: User-creatable secret source feeding the generic secret processing pipeline.
- Risks/study notes: Enforces `file` and `data` mutual exclusion; plaintext values live in process memory.

### `sources/virtualization-containers/qemu/crypto/secret_common.c`
- Purpose: Abstract secret lifecycle: load, optional base64 decode, optional AES-256-CBC decrypt, lookup helpers.
- Important symbols/config: `qcrypto_secret_complete`, `qcrypto_secret_decrypt`, properties (`format`, `keyid`, `iv`), lookup APIs (raw/utf8/base64).
- Dependencies: cipher, base64, QOM object tree, QAPI errors.
- Integration role: Core secret framework used by multiple secret providers.
- Risks/study notes: Decrypt path only checks PKCS#7 tail length, not full padding bytes; key length fixed to 32 bytes and IV to 16 bytes.

### `sources/virtualization-containers/qemu/crypto/secret_keyring.c`
- Purpose: Secret provider backed by Linux keyring serial IDs.
- Important symbols/config: `keyctl(KEYCTL_READ)` wrapper, required `serial` property, QOM type registration.
- Dependencies: Linux keyctl syscall interface, `secret_common`.
- Integration role: Alternative secret source for host-managed key material.
- Risks/study notes: Linux-specific; zero `serial` rejected; key read errors surfaced with errno context.

### `sources/virtualization-containers/qemu/crypto/sm4.c`
- Purpose: Defines SM4 constants (S-box and CK round constants) for SM4 implementation support.
- Important symbols/config: `sm4_sbox[]`, `sm4_ck[]`.
- Dependencies: `crypto/sm4.h`.
- Integration role: Data tables consumed by SM4 algorithm code in util/crypto paths.
- Risks/study notes: Constant-table integrity is critical; this file is pure data, no logic.

### `sources/virtualization-containers/qemu/crypto/tls-cipher-suites.c`
- Purpose: Exposes enabled TLS cipher suites (per GnuTLS priority string) as FW_CFG data generator object.
- Important symbols/config: `qcrypto_tls_cipher_suites_get_data`, iteration with `gnutls_priority_get_cipher_suite_index`, `TYPE_FW_CFG_DATA_GENERATOR_INTERFACE`.
- Dependencies: TLS creds object, GnuTLS, FW_CFG interface.
- Integration role: Bridges QEMU TLS policy into firmware/guest-consumable bytes.
- Risks/study notes: Requires valid `priority` property; unknown suites are skipped gracefully.

### `sources/virtualization-containers/qemu/crypto/tlscreds.c`
- Purpose: Base TLS credentials object and shared helpers (paths, DH params, endpoint/policy properties, reload hook).
- Important symbols/config: properties (`verify-peer`, `dir`, `endpoint`, `priority`), `qcrypto_tls_creds_get_priority`, optional GNUTLS file/DH loaders.
- Dependencies: QOM, QAPI crypto enums, optional GnuTLS, creds box refcounting.
- Integration role: Foundation class for anon/psk/x509 credential types and TLS session setup.
- Risks/study notes: External DH params file is deprecated but still supported; reload capability depends on subclass override.

### `sources/virtualization-containers/qemu/crypto/tlscredsanon.c`
- Purpose: TLS anonymous-DH credential type.
- Important symbols/config: allocates anon server/client creds, optional DH params for server, `prioritySuffix="+ANON-DH"`.
- Dependencies: base TLS creds, optional GnuTLS.
- Integration role: User-creatable creds object for anonymous TLS mode.
- Risks/study notes: No authentication by design; unavailable without GnuTLS.

### `sources/virtualization-containers/qemu/crypto/tlscredsbox.c`
- Purpose: Reference-counted container for GnuTLS credential handles + optional DH params.
- Important symbols/config: constructors for server/client/type, `qcrypto_tls_creds_box_ref/unref`, type-specific free switch.
- Dependencies: `tlscredsbox.h`, atomics, GnuTLS types.
- Integration role: Decouples credential lifetime from object reload/replacement operations.
- Risks/study notes: Type switch is strict (`g_assert_not_reached` on unknown type), good for catching misuse.

### `sources/virtualization-containers/qemu/crypto/tlscredsbox.h`
- Purpose: TLS credential box type definitions and lifetime API.
- Important symbols/config: `QCryptoTLSCredsBox` fields (`ref/server/type/data/dh_params`), autoptr cleanup macro.
- Dependencies: QOM object types, optional GnuTLS.
- Integration role: Shared private handle structure across TLS credential implementations.
- Risks/study notes: Stores opaque union pointer for generic handling plus typed members under GNUTLS.

### `sources/virtualization-containers/qemu/crypto/tlscredspriv.h`
- Purpose: Private base TLS creds struct and helper declarations.
- Important symbols/config: `struct QCryptoTLSCreds` layout, GNUTLS-specific path/DH helper prototypes.
- Dependencies: public TLS creds headers, creds box type.
- Integration role: Internal header used across TLS creds implementations.
- Risks/study notes: Centralizes private state; compile guards isolate GNUTLS-only APIs.

### `sources/virtualization-containers/qemu/crypto/tlscredspsk.c`
- Purpose: TLS PSK credential type (server/client).
- Important symbols/config: PSK file parsing (`username:hexkey`), role-specific GnuTLS credential allocation, `prioritySuffix="+ECDHE-PSK:+DHE-PSK:+PSK"`, optional `username` property.
- Dependencies: base TLS creds, GnuTLS PSK APIs, filesystem.
- Integration role: User-creatable TLS creds for PSK deployments.
- Risks/study notes: Plaintext PSK file handling is sensitive; server rejects `username` property, client defaults username to `qemu`.

### `sources/virtualization-containers/qemu/crypto/tlscredsx509.c`
- Purpose: TLS X.509 credential type with optional sanity checks and runtime reload.
- Important symbols/config: CA/CRL/cert/key loading, certificate semantics checks (time, constraints, usage, purpose, chain), `sanity-check` and `passwordid` properties, reload method.
- Dependencies: base TLS creds, secret lookup for encrypted private keys, extensive GnuTLS X.509 APIs.
- Integration role: Main authenticated TLS credential path for QEMU endpoints.
- Risks/study notes: Sanity checks are comprehensive but can be disabled; reload swaps credential box atomically-ish by replacement then unref old on success.

