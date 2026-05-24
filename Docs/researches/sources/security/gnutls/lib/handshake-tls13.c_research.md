# Research: sources/security/gnutls/lib/handshake-tls13.c

Source group: `group-026626-bd98f03721e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/handshake-tls13.c`

- **Purpose:** TLS 1.3-specific client/server handshake state machines, traffic-secret progression, async post-handshake message handling, and server ticket sending API.
- **Important symbols/configuration:** `_gnutls13_handshake_client`, `_gnutls13_handshake_server`, `generate_hs_traffic_keys`, `generate_ap_traffic_keys`, `generate_rms_keys`, `generate_non_auth_rms_keys`, `SAVE_TRANSCRIPT`, `HSK_*` flags, `STATE9x-115`, `GNUTLS_POST_HANDSHAKE_AUTH`, `GNUTLS_ENABLE_EARLY_START`.
- **Dependencies:** TLS 1.3 message modules (`encrypted_extensions`, `certificate*`, `finished`, `key_update`, `early_data`, `hello_retry`, PSK extension), record/key state helpers (`_tls13_*_connection_state_init`, `_tls13_derive_secret`, `_tls13_update_secret`), handshake buffer/hash tracking from core handshake.
- **Integration role:** Entered from generic handshake (`STATE >= 90/99`), then drives end-to-end TLS 1.3 flow including early data transitions, optional compat CCS, auth vs unauth early-start path, and async handling for `KeyUpdate`, `CertificateRequest` (PHA), `NewSessionTicket`.
- **Risks:** State/flag coupling is dense; mistakes around `*_IN_FLIGHT` vs `*_ACCEPTED` or transcript length markers can break key schedule/interoperability. Async path enforces strict packet ordering and may surface unexpected-packet failures with unusual peer behavior.
- **Study notes:** Trace how transcript lengths (`server_finished_len`, `client_finished_len`) gate secret derivation, and compare early-start branch with full-auth branch to understand when RMS is derived and tickets are sent.

---

## `sources/security/gnutls/lib/handshake.c`

- **Purpose:** Core TLS/DTLS handshake orchestration across protocol versions, including message send/recv plumbing, transcript hashing, version negotiation, ciphersuite/auth setup, and public `gnutls_handshake`.
- **Important symbols/configuration:** `handshake_client`, `handshake_server`, `_gnutls_send_handshake2`, `_gnutls_recv_handshake`, `handshake_hash_add_sent/recvd`, `_gnutls_negotiate_version`, `read_client_hello`, `read_server_hello`, `STATE*`, `FINAL_STATE*`, `IMED_RET`/`IMED_RET_FATAL`, `IS_ASYNC`, handshake timeout fields.
- **Dependencies:** Extension framework (`hello_ext.*`), auth/KX wrappers (`kx.c`), record/epoch state, TLS 1.3-specific handlers, DTLS retransmit/timer utilities, audit/KTLS hooks.
- **Integration role:** Central dispatcher connecting wire messages to parser/generator functions and maintaining global handshake invariants (state transitions, hash transcript, resumption semantics, post-handshake cleanup).
- **Risks:** Large monolithic state machine with many protocol-condition branches (TLS1.2/TLS1.3/DTLS/resume/false-start/HRR). Errors in optional-message handling or transcript updates can cause subtle verification/key derivation failures.
- **Study notes:** Follow one complete path per mode (TLS1.2 full, TLS1.2 resumed, TLS1.3 with HRR) and map where `session->internals` fields are mutated; this file is the handshake “truth source” for sequencing.

---

## `sources/security/gnutls/lib/handshake.h`

- **Purpose:** Internal handshake API, state macros, and error-handling policy helpers shared by handshake implementation.
- **Important symbols/configuration:** `IMED_RET`, `IMED_RET_FATAL`, `STATE`, `FINAL_STATE`, `AGAIN/FAGAIN`, `handshake_remaining_time`, `have_creds_for_tls13`, prototypes for handshake/TLS1.3/hash helpers.
- **Dependencies:** `record.h`, `errors.h`, internal session structure fields used by macros.
- **Integration role:** Encodes expected non-fatal vs fatal behavior in state-machine steps and standardizes re-entry semantics on `E_AGAIN`/`E_INTERRUPTED`.
- **Risks:** Macro-based control flow can hide side effects (session invalidation, hash-buffer clear); misuse can accidentally turn recoverable conditions fatal.
- **Study notes:** Read `IMED_RET` carefully before modifying any state transition; it governs handshake survivability and loop behavior under transport interruptions.

---

## `sources/security/gnutls/lib/hash_int.c`

- **Purpose:** Internal digest/MAC abstraction layer, backend dispatch, and SSL3 legacy MAC/PRF helpers.
- **Important symbols/configuration:** `_gnutls_hash_init/fast/copy/deinit/squeeze`, `_gnutls_mac_init/fast/copy/deinit`, provider selection logic (`_gnutls_get_crypto_*` vs backend), `ENABLE_PKCS11`+`ENABLE_FIPS140` preference, SSL3 helpers (`_gnutls_mac_*_ssl3`, `_gnutls_ssl3_generate_random`).
- **Dependencies:** Crypto backend interfaces, algorithm registry, FIPS/PKCS#11 provider state.
- **Integration role:** Used pervasively by handshake, PRF, Finished verification, and MAC operations; central compatibility shim between abstract algorithms and concrete providers.
- **Risks:** Runtime provider selection complexity can create behavior differences across builds/environments; SSL3 legacy paths are fragile and security-sensitive though mostly compatibility-only.
- **Study notes:** Map which callers rely on `*_fast` one-shot paths vs streaming init/hash/output paths; provider fallback order is key for debugging FIPS/provider issues.

---

## `sources/security/gnutls/lib/hash_int.h`

- **Purpose:** Internal hash/MAC type definitions, inline helpers, and function contracts for `hash_int.c`.
- **Important symbols/configuration:** `digest_hd_st`, `mac_hd_st`, function-pointer typedefs (`hash_func`, `output_func`, `copy_func`, etc.), inline wrappers (`_gnutls_hash`, `_gnutls_mac`, `_gnutls_mac_set_nonce`), SSL3 helper prototypes.
- **Dependencies:** `gnutls_int.h`, crypto backend headers.
- **Integration role:** Defines the internal crypto handle ABI used by higher layers, allowing backend pluggability without exposing backend details.
- **Risks:** Struct/function-pointer contract mismatches are high impact (crash or cryptographic misuse). Inline helpers assume initialized handles.
- **Study notes:** Treat this as the internal contract doc for digest/MAC lifecycle; helpful when adding new backend capabilities (e.g., XOF support via `_gnutls_hash_squeeze`).

---

## `sources/security/gnutls/lib/hello_ext.c`

- **Purpose:** Hello extension registry, parsing, generation, per-session override support, and extension private-data pack/unpack for resumption.
- **Important symbols/configuration:** `extfunc[]` registry, `_gnutls_parse_hello_extensions`, `_gnutls_gen_hello_extensions`, `hello_ext_parse/send`, `_gnutls_hello_ext_save/is_present`, `gnutls_ext_register`, `gnutls_session_ext_register`, `GNUTLS_EXT_FLAG_*`, client extension shuffling logic.
- **Dependencies:** Individual extension modules under `ext/*`, ext vector codec (`extv.*`), session internals (`used_exts`, `rexts`, ext private storage).
- **Integration role:** Acts as extension control plane for handshake message processing; enforces validity by message type, role, and transport (TLS/DTLS), and mediates custom extension injection.
- **Risks:** Extension ordering constraints (notably PSK must be last), duplicate handling, and override semantics are subtle; mistakes can violate protocol and trigger illegal-extension errors/interoperability failures.
- **Study notes:** Focus on parse/send gating (`parse_point`, `validity`, role checks) and how `used_exts` doubles as “requested by client” and “seen from client” tracking.

---

## `sources/security/gnutls/lib/hello_ext.h`

- **Purpose:** Internal extension subsystem interface and core metadata type.
- **Important symbols/configuration:** `hello_ext_entry_st`, `_gnutls_parse_hello_extensions`, `_gnutls_gen_hello_extensions`, `_gnutls_hello_ext_set/get_priv`, `_gnutls_hello_ext_pack/unpack`, flags masks, helper mappings (`ext_msg_validity_to_str`).
- **Dependencies:** Session internals bitset/offset fields, `gnutls_ext_*` callback types.
- **Integration role:** Declares how extension modules plug into handshake parse/send phases and how they persist per-session data.
- **Risks:** Bitmask-based tracking (`used_exts`) assumes extension ID bounds; increasing limits requires careful coordinated changes.
- **Study notes:** `hello_ext_entry_st` is the extension plugin contract; all extension behavior routing ultimately depends on this metadata.

---

## `sources/security/gnutls/lib/hello_ext_lib.c`

- **Purpose:** Utility helpers for extension authors to store small datum-style private state and serialize it for session resumption.
- **Important symbols/configuration:** `_gnutls_hello_ext_set_datum/get_datum/get_resumed_datum`, `_gnutls_hello_ext_default_deinit`, `_gnutls_hello_ext_default_pack/unpack`.
- **Dependencies:** Core hello extension private storage APIs in `hello_ext.*`, buffer helpers.
- **Integration role:** Reduces boilerplate for extension implementations using length-prefixed opaque data.
- **Risks:** Assumes datum size `< UINT16_MAX`; callers must pair with default deinit/pack/unpack expectations or risk leaks/inconsistency.
- **Study notes:** Good reference for implementing new simple extensions that need resumable opaque state.

---

## `sources/security/gnutls/lib/hello_ext_lib.h`

- **Purpose:** Header for extension utility APIs from `hello_ext_lib.c`.
- **Important symbols/configuration:** Prototypes for set/get datum helpers and default deinit/pack/unpack helpers.
- **Dependencies:** `hello_ext.h`, public GnuTLS types.
- **Integration role:** Shared helper surface for internal extension modules.
- **Risks:** Minimal by itself; misuse risk comes from inconsistent pairing with extension entry callbacks.
- **Study notes:** Use this when extension state is simple binary payload rather than custom structured storage.

---

## `sources/security/gnutls/lib/iov.c`

- **Purpose:** Iteration utilities over `giovec_t` buffers in cipher-block-sized chunks, including re-sync of temporary block writes back into original iovecs.
- **Important symbols/configuration:** `_gnutls_iov_iter_init`, `_gnutls_iov_iter_next`, `_gnutls_iov_iter_sync`, `MAX_CIPHER_BLOCK_SIZE`, `block/block_offset`.
- **Dependencies:** `gnutls_int.h`, `iov.h`, standard memory operations.
- **Integration role:** Supports record/cipher code paths that need aligned block processing across fragmented buffers.
- **Risks:** Edge handling around null iov entries, partial tail blocks, and backward sync logic is correctness-critical; offset miscalculation can corrupt payloads.
- **Study notes:** Validate invariants with fragmented test vectors (exact block multiples, split blocks across many iovs, null entries).

---

## `sources/security/gnutls/lib/iov.h`

- **Purpose:** Defines iovec iterator state struct and function prototypes.
- **Important symbols/configuration:** `struct iov_iter_st` fields (`iov_index`, `iov_offset`, temp `block`, `block_size`, `block_offset`) and iterator APIs.
- **Dependencies:** `gnutls_int.h` for `giovec_t` and constants.
- **Integration role:** Contract for consumers needing chunked iovec traversal.
- **Risks:** Consumers must respect iterator lifecycle (`init -> next -> optional sync`) and not outlive underlying iovec buffers.
- **Study notes:** Keep mental model that `next` may return either direct iovec pointers or internal temp block.

---

## `sources/security/gnutls/lib/kx.c`

- **Purpose:** Handshake key-exchange/certificate message wrappers and TLS<=1.2 master-secret generation; also keylog callback/file support.
- **Important symbols/configuration:** `_gnutls_generate_master`, `generate_normal_master`, `_gnutls_send/recv_*_kx_*`, `_gnutls_send/recv_*_certificate*`, `_gnutls_call_keylog_func`, NSS keylog helpers, `MASTER_SECRET`/`EXT_MASTER_SECRET`.
- **Dependencies:** Handshake transcript hash (`_gnutls_handshake_get_session_hash`), PRF/hash utilities, auth method vtable (`session->internals.auth_struct`), alert/send APIs, environment `SSLKEYLOGFILE`.
- **Integration role:** Provides protocol-version-agnostic wrapper layer used by handshake state machine to delegate auth/KX specifics, plus secret derivation for classic TLS.
- **Risks:** Secret handling is sensitive (lifetime, logging hooks, EMS vs non-EMS path). Auth-struct function-pointer availability drives many optional message paths; null-handling mistakes can desync handshake.
- **Study notes:** Separate mentally into two concerns: (1) TLS1.2 master-secret logic and (2) auth-struct-driven message wrappers.

---

## `sources/security/gnutls/lib/kx.h`

- **Purpose:** Internal declarations for KX/certificate message wrapper APIs and keylog hooks.
- **Important symbols/configuration:** Prototypes for send/recv KX/certificate routines, `_gnutls_generate_master`, keylog callback helpers.
- **Dependencies:** Consumed by handshake and auth-related modules.
- **Integration role:** Interface boundary between handshake engine and key-exchange/auth implementation code.
- **Risks:** Header itself is low-risk; correctness depends on coherent caller expectations of optional vs mandatory message paths.
- **Study notes:** Use as quick map of handshake message helpers available to state-machine code.

