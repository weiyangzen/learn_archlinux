# Research: sources/security/gnutls/lib/safe-memfuncs.c

Source group: `group-026630-f63ca9767afd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/pubkey.c`
- **Purpose:** Core public-key abstraction layer for GnuTLS: import/export, raw parameter conversion, SPKI handling, signature verification, and URL/PKCS#11 key loading.
- **Important symbols/config:** `gnutls_pubkey_*` API family; `pubkey_to_bits`; `pubkey_verify_data` / `pubkey_verify_hashed_data`; `_gnutls_dsa_q_to_hash`; SPKI fixups via `fixup_spki_params`; gated code under `ENABLE_PKCS11` and `HAVE_TROUSERS`.
- **Dependencies:** X.509 ASN.1 helpers, PKCS#11 object APIs, PK backends (`_gnutls_pk_verify`, `_gnutls_pk_encrypt`), ECC helpers, GOST helpers, FIPS state transitions.
- **Integration role:** Bridges certificate/CSR/private-key/PKCS#11 inputs into `gnutls_pk_params_st`, then feeds TLS handshake/signature validation and certificate tooling.
- **Risks:** Large algorithm matrix (RSA/DSA/ECDSA/EdDSA/X25519/X448/GOST/ML-DSA) increases compatibility edge cases; DER-encoding variants for EC points are permissive by design; SPKI/signature mismatch handling is security-critical.
- **Study notes:** Trace from `gnutls_pubkey_import*` → `key->params`; then `gnutls_pubkey_verify_*` path (`sign entry` + `hash entry` + `fixup_spki_params`) to understand policy enforcement.

### `sources/security/gnutls/lib/random.c`
- **Purpose:** Thread-safe RNG initialization and dispatch layer (`gnutls_rnd`) over pluggable random backend ops.
- **Important symbols/config:** `_gnutls_rnd_preinit`, `_gnutls_rnd_init`, `_gnutls_rnd_deinit`, `gnutls_rnd_refresh`; TLS key `ctx_key`; thread-local `rnd_initialized`; compile-time paths for fuzzing/FIPS/leancrypto.
- **Dependencies:** `glthread` TLS keys, `gl_list` for global context tracking, registered `_gnutls_rnd_ops`, system entropy init/deinit.
- **Integration role:** Central randomness service used across key generation, nonces, SRP, and protocol secrets.
- **Risks:** Context lifecycle is complex (TLS destructor + global list fallback); backend init failure surfaces as `GNUTLS_E_RANDOM_FAILED`.
- **Study notes:** Focus on init ordering in `_gnutls_rnd_preinit()` and per-thread lazy init in `_gnutls_rnd_init()`.

### `sources/security/gnutls/lib/random.h`
- **Purpose:** Internal RNG interface header.
- **Important symbols/config:** `crypto_rnd_prio`, `_gnutls_rnd_ops`, `_gnutls_rnd_preinit`, `_gnutls_rnd_deinit`.
- **Dependencies:** `gnutls/crypto.h`, crypto backend abstraction, `nettle/rnd-common.h`.
- **Integration role:** Shared contract between RNG backend registration and consumers.
- **Risks:** Minimal; mostly ABI/internal coupling risk if backend struct changes.
- **Study notes:** Read with `random.c` and backend registration code.

### `sources/security/gnutls/lib/randomart.c`
- **Purpose:** Converts key fingerprints into OpenSSH-style “random art”.
- **Important symbols/config:** `gnutls_random_art`; supports only `GNUTLS_RANDOM_ART_OPENSSH`.
- **Dependencies:** `_gnutls_key_fingerprint_randomart` from extras.
- **Integration role:** UX/debug helper for human-readable key fingerprint comparison.
- **Risks:** Low security impact; only allocation/format-validation errors.
- **Study notes:** Useful for CLI/tooling, not handshake-critical path.

### `sources/security/gnutls/lib/range.c`
- **Purpose:** Implements TLS record length-hiding padding/range splitting and send logic.
- **Important symbols/config:** `gnutls_record_can_use_length_hiding`, `gnutls_range_split`, `gnutls_record_send_range`, `_gnutls_range_max_lh_pad`.
- **Dependencies:** Record layer send (`_gnutls_send_tlen_int`), cipher type/block size/tag size, protocol version semantics.
- **Integration role:** Optional anti-traffic-analysis feature on top of normal record send path.
- **Risks:** Works only when session/cipher supports padding; blocking-socket limitation; mis-sized range inputs fail hard (`GNUTLS_E_INVALID_REQUEST`).
- **Study notes:** Understand `range split -> fragment length -> min_pad` loop; TLS 1.3 and block-cipher TLS differ in padding model.

### `sources/security/gnutls/lib/record.c`
- **Purpose:** Main TLS/DTLS record layer implementation (I/O binding, send/recv, buffering, decryption, alerts, EOF, corking, 0-RTT, key-update transitions).
- **Important symbols/config:** `_gnutls_send_tlen_int`, `_gnutls_recv_in_buffers`, `gnutls_record_send2`, `gnutls_record_recv`, `gnutls_bye`, `record_add_to_buffers`, `check_session_status`; KTLS gates.
- **Dependencies:** Cipher/auth backends, epoch state, mbuffers, DTLS replay/timers, TLS1.3 async handshake and key update, transport callbacks.
- **Integration role:** Core runtime dataplane between handshake state and application I/O.
- **Risks:** Very stateful code (recv/send states, DTLS retries, early-data paths); invalid transitions can cause fatal session invalidation; fragmentation/retry semantics are subtle for callers.
- **Study notes:** Best reading order: transport pointer APIs → send path → recv path → state-machine helpers (`check_session_status`, `record_add_to_buffers`) → TLS1.3/DTLS special cases.

### `sources/security/gnutls/lib/record.h`
- **Purpose:** Internal record-layer declarations and inline helpers.
- **Important symbols/config:** `_gnutls_send_tlen_int`, `_gnutls_recv_int`, inline wrappers (`_gnutls_send_int`), size helpers (`max_record_recv_size`, `max_decrypted_size`), `session_invalidate`.
- **Dependencies:** Session internals, epoch/cipher metadata.
- **Integration role:** Shared primitives used by record, handshake, and extensions.
- **Risks:** Inline size calculations influence overflow/acceptance boundaries.
- **Study notes:** Pair with `record.c` to map helper assumptions to behavior.

### `sources/security/gnutls/lib/safe-memfuncs.c`
- **Purpose:** Constant-time-ish memory helpers exposed as public API (`gnutls_memset`, `gnutls_memcmp`).
- **Important symbols/config:** `gnutls_memset` uses `explicit_bzero` then `memset`; `gnutls_memcmp` XOR-accumulates over full length.
- **Dependencies:** libc memory primitives.
- **Integration role:** Utility functions for callers and internals needing non-short-circuit comparisons or non-elidable clears.
- **Risks:** `gnutls_memcmp` returns nonzero/zero only (not lexical ordering); timing still depends on `n` (intended).
- **Study notes:** Semantics differ from standard `memcmp` contract; callers must use equality-only checks.

### `sources/security/gnutls/lib/secrets.c`
- **Purpose:** TLS 1.3 key schedule primitives (HKDF extract/expand/derive steps).
- **Important symbols/config:** `_tls13_init_secret`, `_tls13_update_secret`, `_tls13_derive_secret*`, `_tls13_expand_secret*`; label prefix `"tls13 "`.
- **Dependencies:** PRF/mac entries, hash/HMAC/HKDF helpers, FIPS state signaling.
- **Integration role:** Cryptographic backbone for TLS 1.3 traffic secrets and ticket/resumption-related derivations.
- **Risks:** Strict assumptions on PRF output sizes and label lengths; wrong PRF context breaks entire key schedule.
- **Study notes:** Map each function to RFC 8446 key schedule terms for auditing.

### `sources/security/gnutls/lib/secrets.h`
- **Purpose:** Internal header for TLS 1.3 secret-derivation functions.
- **Important symbols/config:** Prototypes for init/update/derive/expand variants with session-bound and PRF-explicit forms.
- **Dependencies:** `gnutls_int.h` and `MAX_HASH_SIZE` contract.
- **Integration role:** API boundary between handshake logic and key schedule implementation.
- **Risks:** Low; signature consistency is the key concern.
- **Study notes:** Use alongside call-sites in TLS1.3 handshake code.

### `sources/security/gnutls/lib/session.c`
- **Purpose:** Session serialization-facing public APIs and session identity/description helpers.
- **Important symbols/config:** `gnutls_session_get_data*`, `gnutls_session_set_data`, `gnutls_session_get_id*`, `gnutls_session_get_desc`, `gnutls_session_set_id`; TLS1.3 dummy marker `EMPTY_DATA`.
- **Dependencies:** Session pack/unpack, version/group/cipher/sign helpers, record receive path for waiting on tickets.
- **Integration role:** Client/server resumption interface and diagnostic metadata surface.
- **Risks:** TLS1.3 resumption ticket timing semantics are subtle; dummy session data may appear valid to naive callers; behavior differs for blocking/nonblocking and timeout-callback availability.
- **Study notes:** Distinguish “session ID” from “resumption material” clearly; TLS1.2 and TLS1.3 semantics diverge.

### `sources/security/gnutls/lib/session_pack.c`
- **Purpose:** Portable binary packing/unpacking of resumable session state and auth-specific metadata.
- **Important symbols/config:** `_gnutls_session_pack`, `_gnutls_session_unpack`, `PACKED_SESSION_MAGIC`, per-auth pack/unpack routines, TLS1.3 ticket pack/unpack block.
- **Dependencies:** Buffer serialization macros, auth info structs (cert/PSK/SRP/ANON), ciphersuite/version/group lookup tables, extension pack/unpack.
- **Integration role:** Persistence layer used by session caches/tickets and application-level session save/restore.
- **Risks:** Manual binary parsing is error-prone; relies on strict bounds/macros and compile-time feature symmetry between pack/unpack environments.
- **Study notes:** Audit format evolution points: auth-type switch, TLS1.3 optional ticket blob, and non-TLS1.3 extension serialization.

### `sources/security/gnutls/lib/session_pack.h`
- **Purpose:** Internal declarations for session pack/unpack.
- **Important symbols/config:** `_gnutls_session_pack`, `_gnutls_session_unpack`.
- **Dependencies:** Session internals and datum types.
- **Integration role:** Thin interface used by session APIs and cache logic.
- **Risks:** Minimal.
- **Study notes:** Read only with `session.c` and `session_pack.c`.

### `sources/security/gnutls/lib/srp.c`
- **Purpose:** SRP math helpers and SRP credential management APIs (when `ENABLE_SRP`).
- **Important symbols/config:** Core SRP formulas (`_gnutls_calc_srp_A/B/S1/S2/u/x`), verifier generation (`gnutls_srp_verifier`), client/server credential alloc/set/free, fake-salt seed controls.
- **Dependencies:** MPI/bigint backend, RNG (`gnutls_rnd`), SHA-1 hashing path per SRP design, file checks for SRP password DB, UTF-8 password normalization.
- **Integration role:** Implements SRP authentication mode and exposes app-facing SRP credential configuration.
- **Risks:** Uses SHA-1 as protocol-defined SRP primitive; careful handling needed for username enumeration mitigation (fake salt strategy); compile-time disabled path returns unimplemented stubs.
- **Study notes:** Follow credential callback contracts closely; many security properties depend on callback behavior, not only library math.

### `sources/security/gnutls/lib/srp.h`
- **Purpose:** Internal SRP prototype/header file guarded by `ENABLE_SRP`.
- **Important symbols/config:** Prototypes for SRP math helpers and `_gnutls_calc_srp_x`; `SRP_MAX_HASH_SIZE`.
- **Dependencies:** `config.h`, bigint types.
- **Integration role:** Shared internal contract for SRP key-exchange/auth modules.
- **Risks:** Low.
- **Study notes:** Complements `srp.c`; no behavior by itself.

### `sources/security/gnutls/lib/sslv2_compat.c`
- **Purpose:** SSLv2 ClientHello compatibility parser for legacy interop (`ENABLE_SSL2`).
- **Important symbols/config:** `_gnutls_read_client_hello_v2`, `_gnutls_handshake_select_v2_suite`.
- **Dependencies:** Handshake version negotiation, ciphersuite selection, session restore/generation, random setup, KX auth struct selection.
- **Integration role:** Legacy handshake entry path translating SSLv2-style hello into normal session negotiation/resumption flow.
- **Risks:** Legacy protocol surface is high-risk by nature; strict length/version checks are critical to avoid malformed-packet issues.
- **Study notes:** Treat as compatibility boundary code; verify it remains isolated and compile-gated in hardened builds.

