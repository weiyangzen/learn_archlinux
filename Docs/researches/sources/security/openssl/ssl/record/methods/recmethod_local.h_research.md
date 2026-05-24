# Research: sources/security/openssl/ssl/record/methods/recmethod_local.h

Source group: `group-027075-f22b1d30024c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/ssl/record/methods/build.info`
- **Purpose:** Build wiring for record-layer method sources into `libssl` and selected provider libraries.
- **Important configuration/symbols:**  
  - `IF[{- !$disabled{ktls} -}]` gates `ktls_meth.c`.  
  - `SHARED_SOURCE[../../../libssl]=ssl3_cbc.c` only when `deprecated-3.0` is enabled.  
  - `SOURCE[../../../providers/libdefault.a ../../../providers/libfips.a]=ssl3_cbc.c` and `SOURCE[../../../providers/libcommon.a]=tls_pad.c` share low-level CBC logic with providers.
- **Dependencies/integration role:** Ensures libssl and providers both get common CBC digest/padding code; avoids missing objects in shared builds.
- **Risks:** Mis-set feature flags (`ktls`, `deprecated-3.0`) can silently change record-layer capabilities or symbol availability.
- **Study notes:** Track which consumers call `ssl3_cbc.c`/`tls_pad.c` from libssl vs provider paths to understand migration away from legacy code.

---

### FILE: `sources/security/openssl/ssl/record/methods/dtls_meth.c`
- **Purpose:** DTLS-specific record method implementation: read/decode datagrams, anti-replay windowing, epoch handling, buffering across handshake epochs.
- **Important symbols/configuration:**  
  - Replay logic: `satsub64be`, `dtls_record_replay_check`, `dtls_record_bitmap_update`, `DTLS_BITMAP`.  
  - Epoch routing: `dtls_get_bitmap`, `is_next_epoch`, queues `unprocessed_rcds` / `processed_rcds`.  
  - Core read path: `dtls_get_more_records()` with silent drop behavior for bad/stale packets.  
  - Method table: `ossl_dtls_record_method`.
- **Dependencies:** Uses generic TLS helpers (`tls_int_new_record_layer`, `tls_prepare_for_encryption_default`, `tls_write_records_default`, `tls_increment_sequence_ctr`) plus pqueue and BIO datagram behavior.
- **Integration role:** DTLS plugs into shared `OSSL_RECORD_LAYER` API but overrides record ingestion semantics (message-oriented transport, epoch/replay logic).
- **Risks:**  
  - Replay window is fixed-size (64-bit map), stale-window behavior must stay correct under high reordering.  
  - Queue cap (`>=100`) is DoS mitigation but can drop legitimate bursts.  
  - Silent discard paths are numerous; debugging interoperability can be hard.
- **Study notes:** Follow epoch transitions and queue handoff in `dtls_free()` and handshake state (`in_init`) to verify no record loss during renegotiation/rekey.

---

### FILE: `sources/security/openssl/ssl/record/methods/ktls_meth.c`
- **Purpose:** Kernel TLS record method, offloading crypto/record framing to kernel where supported.
- **Important symbols/configuration:**  
  - Platform-specific support checks: `ktls_int_check_supported_cipher()` (Linux vs FreeBSD).  
  - Kernel crypto setup: `ktls_configure_crypto()`, `BIO_set_ktls()`, optional `BIO_set_ktls_tx_zerocopy_sendfile`.  
  - KTLS function table: `ossl_ktls_funcs`; exported method `ossl_ktls_record_method`.
- **Dependencies:** Relies on `internal/ktls.h`, BIO KTLS control ops, generic TLS read/write scaffolding (`tls_get_more_records`, `tls_write_records_default`).
- **Integration role:** Alternative record layer selected at creation; returns `NON_FATAL_ERR` when unsuitable so stack can fall back to non-KTLS methods.
- **Risks:**  
  - Capability matrix is compile-time + runtime dependent; subtle mismatch can disable KTLS silently.  
  - Header validation forces TLS1.2 wire version for encrypted records; version edge-cases matter.  
  - Write path uses app buffer directly; lifecycle assumptions must remain correct.
- **Study notes:** Compare Linux/FreeBSD crypto-info layouts and TLS1.3 behavior; verify fallback behavior when `BIO_set_ktls()` fails.

---

### FILE: `sources/security/openssl/ssl/record/methods/recmethod_local.h`
- **Purpose:** Internal contract for record-layer implementations: core structs, method vtable, shared prototypes/macros.
- **Important symbols/configuration:**  
  - Data structures: `OSSL_RECORD_LAYER`, `TLS_RL_RECORD`, `TLS_BUFFER`, `DTLS_BITMAP`, `SSL_MAC_BUF`.  
  - Vtable: `struct record_functions_st` (crypto setup, read/decrypt, write/encrypt hooks).  
  - Critical macros: `RLAYERfatal`, `RLAYER_USE_EXPLICIT_IV`, buffer/record accessors.
- **Dependencies:** Bridges ssl core (`ssl_local.h`) and record internals (`record_local.h`), exposing APIs implemented across `tls_common.c`, `tls1_meth.c`, `tls13_meth.c`, `dtls_meth.c`, etc.
- **Integration role:** Architectural spine for protocol-specific method modules; enables polymorphic record behavior behind one API.
- **Risks:** ABI-like internal coupling: field/layout changes can break multiple method files; callback and ownership rules are easy to misuse.
- **Study notes:** Read alongside `tls_common.c` to map lifecycle/ownership invariants for `rbuf/wbuf`, sequence counters, and callbacks.

---

### FILE: `sources/security/openssl/ssl/record/methods/ssl3_cbc.c`
- **Purpose:** Constant-time CBC MAC computation for SSLv3/TLS legacy paths, shared with providers.
- **Important symbols/configuration:**  
  - Main API: `ssl3_cbc_digest_record()`.  
  - Raw digest finalizers: `tls1_sha1_final_raw`, `tls1_sha256_final_raw`, `tls1_sha512_final_raw` (and MD5 outside FIPS).  
  - Constant-time block construction and length/padding handling logic.
- **Dependencies:** Uses low-level hash transforms (`SHA*_Transform`, `MD5_Transform`), constant-time primitives, `internal/ssl3_cbc.h`.
- **Integration role:** Supports MtE CBC verification paths where provider-side abstraction still needs legacy-compatible behavior.
- **Risks:** Extremely sensitive constant-time code; minor edits can reintroduce timing leaks or MAC oracle behavior.
- **Study notes:** Correlate with `tls1_mac()` and provider CBC code to understand when this path is active vs bypassed.

---

### FILE: `sources/security/openssl/ssl/record/methods/tls13_meth.c`
- **Purpose:** TLS 1.3 record-method implementation (AEAD/integrity-only setup, nonce construction, inner content-type and padding handling).
- **Important symbols/configuration:**  
  - Setup: `tls13_set_crypto_state()` supports AEAD and integrity-only (`NULL` cipher + HMAC).  
  - Crypto path: `tls13_cipher()` builds AAD, XOR nonce with sequence, handles tag verify/emit.  
  - Validation/post-process: `tls13_validate_record_header()`, `tls13_post_process_record()`, `tls13_add_record_padding()`.  
  - Method table: `tls_1_3_funcs`.
- **Dependencies:** Uses shared helpers (`tls_prepare_record_header_default`, `tls_post_encryption_processing_default`, `tls13_common_post_process_record`, sequence increment).
- **Integration role:** TLS1.3-specific behavior plugged into generic read/write engine in `tls_common.c`.
- **Risks:**  
  - Nonce/sequence handling correctness is critical; counter wrap and ordering bugs are catastrophic.  
  - Padding and inner-type parsing impacts interoperability and ECH/privacy properties.
- **Study notes:** Trace plaintext-alert allowances (`allow_plain_alerts`) across handshake states to understand exception handling.

---

### FILE: `sources/security/openssl/ssl/record/methods/tls1_meth.c`
- **Purpose:** TLS1.0/1.1/1.2 (and DTLS shared crypto parts) record crypto/MAC implementation, including AEAD/CBC/MtE/EtM behavior.
- **Important symbols/configuration:**  
  - Setup: `tls1_set_crypto_state()` initializes cipher/MAC/compression contexts and explicit IV length.  
  - Encrypt/decrypt: `tls1_cipher()` supports AEAD AAD, explicit IV handling, pipeline controls.  
  - MAC: `tls1_mac()` with DTLS/TLS header differences and CBC constant-time support hooks.  
  - Write packet helpers: `tls1_allocate_write_buffers()`, `tls1_initialise_write_packets()`.  
  - Vtables: `tls_1_funcs`, `dtls_1_funcs`.
- **Dependencies:** Heavy EVP usage, `ssl3_cbc_record_digest_supported`, shared write framework in `tls_common.c`.
- **Integration role:** Main legacy TLS record crypto engine reused by both TLS and DTLS method tables.
- **Risks:** Broad compatibility surface (AEAD, CBC, GOST, pipeline, TLSTREE) creates high regression risk; padding/MAC sequencing must remain side-channel-safe.
- **Study notes:** Compare `tls_1_funcs` vs `dtls_1_funcs` to isolate pure DTLS differences from shared crypto path.

---

### FILE: `sources/security/openssl/ssl/record/methods/tls_common.c`
- **Purpose:** Core shared record-layer machinery: buffer lifecycle, read/write loops, framing, dispatch to per-version method hooks, state/options management.
- **Important symbols/configuration:**  
  - Lifecycle and errors: `tls_int_new_record_layer`, `tls_free`, `ossl_rlayer_fatal`.  
  - IO core: `tls_default_read_n`, `tls_get_more_records`, `tls_write_records_default`, `tls_retry_write_records`.  
  - Sequence/control: `tls_increment_sequence_ctr`, `tls_set_options`, `tls_set_max_pipelines`, early-data accounting.
  - Exported method: `ossl_tls_record_method`.
- **Dependencies:** Central dependency hub for all `record_functions_st` implementations, WPACKET, BIO, EVP, compression callbacks.
- **Integration role:** Implements protocol-agnostic framework; protocol files supply behavior via `rl->funcs`.
- **Risks:**  
  - Complex state machine (`rstate`, packet offsets, pipeline counts) is fragile under partial IO/retry paths.  
  - Security-critical error handling around decryption failure and early data must remain exact.
- **Study notes:** Build a call graph from `tls_read_record`/`tls_write_records` to per-method hooks to understand extension points and invariants.

---

### FILE: `sources/security/openssl/ssl/record/methods/tls_multib.c`
- **Purpose:** Optional TLS1.1 multiblock write optimization for eligible AES-CBC workloads.
- **Important symbols/configuration:**  
  - Capability gate: `tls_is_multiblock_capable()` (cipher flags, record type/size, no compression/ETM/msg_callback/KTLS).  
  - Sizing policy: `tls_get_max_records_multiblock()`.  
  - Fast path: `tls_write_records_multiblock_int()` using `EVP_CTRL_TLS1_1_MULTIBLOCK_*`.
- **Dependencies:** EVP cipher ctrl extensions and shared buffer/write framework.
- **Integration role:** Performance specialization behind `tls_write_records_multiblock`; falls back to default writer when unsuitable.
- **Risks:** Highly platform/assembly dependent; assumptions about contiguous templates and interleave count are strict.
- **Study notes:** Verify when compile-time guards disable this path; compare throughput vs complexity cost in modern KTLS/AEAD-heavy deployments.

---

### FILE: `sources/security/openssl/ssl/record/methods/tls_pad.c`
- **Purpose:** Constant-time CBC padding removal + MAC extraction helpers shared with providers and legacy libssl paths.
- **Important symbols/configuration:**  
  - APIs: `ssl3_cbc_remove_padding_and_mac()`, `tls1_cbc_remove_padding_and_mac()`.  
  - Internal extractor: `ssl3_cbc_copy_mac()` with constant-time rotation and random-MAC substitution on bad padding.
- **Dependencies:** constant-time helpers, RNG (`RAND_bytes_ex`), `internal/ssl3_cbc.h`.
- **Integration role:** Foundational CBC decryption hardening primitive used where provider cipher path needs libssl-compatible behavior.
- **Risks:** Side-channel sensitive; any branch/memory-access pattern regression can revive padding-oracle class attacks.
- **Study notes:** Cross-read with provider CBC decrypt implementations to confirm identical failure semantics and MAC handling.

---

### FILE: `sources/security/openssl/ssl/record/methods/tlsany_meth.c`
- **Purpose:** “Any version” plaintext record method used before negotiated protection/version is fixed (including initial sniffing/error classification).
- **Important symbols/configuration:**  
  - Setup/cipher no-ops at protection level `NONE`: `tls_any_set_crypto_state()`, `tls_any_cipher()`.  
  - Header validation: `tls_validate_record_header()` with HTTP/HTTPS-proxy request detection on first record.  
  - Version mutability: `tls_any_set_protocol_version()`, `dtls_any_set_protocol_version()`.  
  - Vtables: `tls_any_funcs`, `dtls_any_funcs`.
- **Dependencies:** Reuses generic read/write/default post-process helpers and DTLS header prep/post-encryption hooks.
- **Integration role:** Bootstraps early handshake phase until concrete TLS/DTLS version-specific record layer takes over.
- **Risks:** First-record heuristics can affect diagnostics/alerts; wrong-version handling must avoid leaking misleading alerts.
- **Study notes:** Trace transition timing from `*_any_funcs` to concrete method tables in handshake flow for both TLS and DTLS.

