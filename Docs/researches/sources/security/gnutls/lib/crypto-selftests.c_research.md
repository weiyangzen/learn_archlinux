# Research: sources/security/gnutls/lib/crypto-selftests.c

Source group: `group-026624-0f1d7b02db09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/crypto-selftests.c`
- **Purpose:** Central known-answer self-test harness for ciphers, AEAD, digests/XOFs, MACs, HKDF, PBKDF2, and TLS PRF.
- **Important symbols/configuration:**  
  - Vector structs: `cipher_vectors_st`, `cipher_aead_vectors_st`, `hash_vectors_st`, `mac_vectors_st`, `hkdf_vectors_st`, `pbkdf2_vectors_st`, `tlsprf_vectors_st`.  
  - Test drivers: `test_cipher`, `test_cipher_all_block_sizes`, `test_cipher_aead`, `test_cipher_aead_scatter`, `test_cipher_aead_compat`, `test_digest`, `test_xof`, `test_mac`, `test_hkdf`, `test_pbkdf2`, `test_tlsprf`.  
  - Public entrypoints: `gnutls_cipher_self_test`, `gnutls_mac_self_test`, `gnutls_digest_self_test`, `gnutls_hkdf_self_test`, `gnutls_pbkdf2_self_test`, `gnutls_tlsprf_self_test`.  
  - Dispatch macros: `CHECK`, `CASE`, `NON_FIPS_CASE`; compile/runtime gates via `ENABLE_GOST`, `NETTLE_SHA3_FIPS202`, `_gnutls_fips_mode_enabled()`, and flags like `GNUTLS_SELF_TEST_FLAG_ALL`, `GNUTLS_SELF_TEST_FLAG_NO_COMPAT`.
- **Dependencies:** GnuTLS public crypto APIs (`gnutls_cipher_*`, `gnutls_aead_cipher_*`, `gnutls_hash_*`, `gnutls_hmac_*`, KDF helpers), internal helpers (`_gnutls_prf_raw`, `_gnutls_debug_log`, `_gnutls_digest_exists`), Nettle SHA3 feature macro.
- **Integration role:** Startup/validation path for algorithm correctness and API semantics (in-place ops, IV handling, tag checks, scatter/gather AEAD, hash copy/reset behavior, XOF squeeze rules).
- **Risks:**  
  - Fixed temporary buffers (`384`, `4096`) assume vector sizes stay within bounds.  
  - Many early error returns before context deinit in failure paths (acceptable for short self-test runs, but still resource-hygiene sensitive).  
  - FIPS/feature gating can hide algorithm coverage unless test flags/build options are understood.
- **Study notes:**  
  - To add an algorithm: add vectors + test function mapping in the relevant `*_self_test` switch.  
  - `GNUTLS_SELF_TEST_FLAG_ALL` changes behavior from “first vector smoke test” to full vector set.  
  - AEAD coverage is unusually thorough (single-buffer, in-place, decrypt verification, tamper failure, and iovec).

---

### `sources/security/gnutls/lib/crypto.h`
- **Purpose:** Internal crypto backend registry interface.
- **Important symbols/configuration:** `_gnutls_get_crypto_cipher`, `_gnutls_get_crypto_digest`, `_gnutls_get_crypto_mac`, `_gnutls_crypto_register_cipher`, `_gnutls_crypto_deregister`.
- **Dependencies:** Internal type definitions from `gnutls_int.h` (`gnutls_crypto_*_st`, callback typedefs).
- **Integration role:** Connects algorithm IDs to backend implementations and enables runtime registration/priority selection.
- **Risks:** Registry misuse or inconsistent priority ordering can select unexpected implementations.
- **Study notes:** This is an internal SPI layer, not public API; useful when tracing how algorithm dispatch reaches nettle/accelerated providers.

---

### `sources/security/gnutls/lib/datum.c`
- **Purpose:** Safe helpers for allocating/copying data into `gnutls_datum_t`.
- **Important symbols/configuration:** `_gnutls_set_datum`, `_gnutls_set_strdatum`; overflow guard via `INT_ADD_OK`.
- **Dependencies:** `gnutls_malloc`, `memcpy`, error codes, `intprops.h`.
- **Integration role:** Common memory/ownership utility used widely by API getters and protocol state export.
- **Risks:** Caller must free resulting buffers; `_gnutls_set_datum` treats `NULL` or zero-size as empty datum.
- **Study notes:** `_gnutls_set_strdatum` always NUL-terminates and validates size+1 overflow.

---

### `sources/security/gnutls/lib/datum.h`
- **Purpose:** Declarations and inline ownership helpers for `gnutls_datum_t`.
- **Important symbols/configuration:** `_gnutls_set_datum`, `_gnutls_set_strdatum`, `_gnutls_free_datum`, `_gnutls_free_key_datum`, `_gnutls_take_datum`.
- **Dependencies:** `gnutls_int.h`, `zeroize_key`, `gnutls_free`.
- **Integration role:** Standardizes cleanup/transfer semantics (normal free vs key-material zeroize).
- **Risks:** `_gnutls_free_datum` does not null `data` pointer (only frees + resets size), so stale-pointer misuse is possible if caller reuses struct incorrectly.
- **Study notes:** Prefer `_gnutls_free_key_datum` for secrets; `_gnutls_take_datum` is move semantics.

---

### `sources/security/gnutls/lib/db.c`
- **Purpose:** Session-resumption database glue (set callbacks, store/restore/remove entries, expiration checks).
- **Important symbols/configuration:**  
  - Callback setters/getters: `gnutls_db_set_*`, `gnutls_db_get_ptr`.  
  - Expiration APIs: `gnutls_db_set_cache_expiration` (capped at 7 days), `gnutls_db_get_default_cache_expiration`.  
  - Entry helpers: `gnutls_db_check_entry_time`, `gnutls_db_check_entry_expire_time`.  
  - Internal flow: `_gnutls_server_register_current_session`, `_gnutls_server_restore_session`, `_gnutls_check_resumed_params`.
- **Dependencies:** `session_pack`, `gnutls_session_set_data`, server-name extension check, version handling, packed-session magic from `db.h`.
- **Integration role:** Bridges TLS handshake/session state with user-provided persistent cache backend.
- **Risks:**  
  - Correct behavior depends on application-provided DB callbacks and allocation discipline (`gnutls_malloc` in retrieval path).  
  - Restore path is strict on packed format/magic and resumed-parameter checks; mismatch causes resume failure.  
  - Deprecated `gnutls_db_check_entry` is a no-op.
- **Study notes:** TLS 1.2 and earlier enforce resumed EMS/SNI consistency; TLS 1.3 path is gated by `tls13_sem`.

---

### `sources/security/gnutls/lib/db.h`
- **Purpose:** Internal declarations for server session DB operations and resume-parameter validation.
- **Important symbols/configuration:** `_gnutls_server_register_current_session`, `_gnutls_server_restore_session`, `_gnutls_check_resumed_params`, `PACKED_SESSION_MAGIC`.
- **Dependencies:** `_gnutls_global_version` contributes to magic value.
- **Integration role:** Shared contract between DB logic and session pack/unpack code.
- **Risks:** `PACKED_SESSION_MAGIC` version coupling means persisted cache may become unreadable across incompatible global-version changes.
- **Study notes:** Useful anchor when debugging resume failures due to cache format mismatch.

---

### `sources/security/gnutls/lib/debug.c`
- **Purpose:** Debug/trace stringification and (DEBUG-only) dumping helpers.
- **Important symbols/configuration:** `_gnutls_packet2str`, `gnutls_handshake_description_get_name`; under `#ifdef DEBUG`: `_gnutls_dump_mpi`, `_gnutls_dump_vector`.
- **Dependencies:** MPI print helpers, hex conversion, content/handshake enum definitions.
- **Integration role:** Human-readable diagnostics for protocol traces and audit/debug logs.
- **Risks:** Debug dumps can expose sensitive material if used in production logging.
- **Study notes:** `gnutls_handshake_description_get_name` never returns `NULL` in current switch default (returns `"Unknown Handshake packet"`).

---

### `sources/security/gnutls/lib/debug.h`
- **Purpose:** Header for debug string/dump helpers.
- **Important symbols/configuration:** `_gnutls_packet2str`, inline `_gnutls_handshake2str`, `_gnutls_dump_mpi`, `_gnutls_dump_vector`.
- **Dependencies:** handshake-name public function.
- **Integration role:** Lightweight API for internal modules to emit consistent debug labels.
- **Risks:** Dump helpers exist regardless of build, but implementations are DEBUG-gated; callsites should respect build expectations.
- **Study notes:** `_gnutls_handshake2str` wraps the public name function and guards `NULL`.

---

### `sources/security/gnutls/lib/dh-primes.c`
- **Purpose:** Static catalog of approved DH groups (FFDHE and MODP) with `p`, `q`, generator, and recommended private-key bit sizes.
- **Important symbols/configuration:**  
  - Exported group data: `gnutls_ffdhe_*_group_{prime,q,generator}` and `gnutls_modp_*_group_{prime,q,generator}` for 2048/3072/4096/6144/8192.  
  - Security hints: `*_key_bits` constants.  
  - Matcher: `_gnutls_dh_prime_match_fips_approved(...)`.
- **Dependencies:** `gnutls_datum_t`, `memcmp`; consumed by DH parameter validation/selection logic.
- **Integration role:** Canonical source of built-in RFC-style DH parameters and FIPS-approval matching.
- **Risks:**  
  - Large static constants increase binary/data footprint.  
  - Exact byte-match requirement means semantically equivalent but differently encoded parameters won’t match.
- **Study notes:** Matcher returns matching `q` pointer/size for recognized `(p,g)`; order prioritizes FFDHE then MODP entries.

---

### `sources/security/gnutls/lib/dh-session.c`
- **Purpose:** Public/session APIs for DH parameter policy and post-handshake DH introspection.
- **Important symbols/configuration:**  
  - Setter: `gnutls_dh_set_prime_bits` (deprecated, client-side minimum, audit warning for weak values).  
  - Getters: `gnutls_dh_get_group`, `gnutls_dh_get_pubkey`, `gnutls_dh_get_secret_bits`, `gnutls_dh_get_prime_bits`, `gnutls_dh_get_peers_public_bits`.  
  - Helper: `mpi_buf2bits`.
- **Dependencies:** Auth info retrieval for `ANON`, `PSK`, `CERTIFICATE`; MPI helpers for bit-length conversion; datum helpers.
- **Integration role:** Exposes negotiated DH internals to applications and enforces auth-type-aware extraction paths.
- **Risks:**  
  - API behavior depends on active auth type; unsupported context returns `GNUTLS_E_INVALID_REQUEST`.  
  - Deprecated prime-bits setter can be overridden by priority configuration if called in wrong order.
- **Study notes:** This file is compile-gated by `ENABLE_DHE`/`ENABLE_ANON`; not all builds include these APIs.

