# Research: sources/security/gnutls/lib/tls13/encrypted_extensions.c

Source group: `group-026669-ca487b8e7d60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/tls13/anti_replay.c`
- **Purpose:** Implements TLS 1.3 early-data anti-replay state and checking logic (RFC 8446 §8.2 style windowing + duplicate detection).
- **Important symbols/config:** `DEFAULT_WINDOW_MS=10000`; `struct gnutls_anti_replay_st { window, start_time, db_add_func, db_ptr }`; public setup APIs (`gnutls_anti_replay_init/set_window/set_ptr/set_add_function/enable`); core `_gnutls_anti_replay_check`.
- **Dependencies:** Time helpers (`gnutls_gettime`, `timespec_sub_ms`, `_gnutls_timespec_cmp`), DB add callback contract (`gnutls_db_add_func`), session DB entry format constants (`PACKED_SESSION_MAGIC`), hash size constants.
- **Integration role:** Called during PSK/0-RTT processing to reject stale or duplicate `ClientHello` identities; uses DB “add-if-absent” to detect replay.
- **Risks/study notes:** Rejects all early data if `db_add_func` unset; key construction prefixes `start_time` to `id` (window scoping); conversion `window/1000` truncates sub-second TTL in DB entry.

### `sources/security/gnutls/lib/tls13/anti_replay.h`
- **Purpose:** Internal declaration for `_gnutls_anti_replay_check`.
- **Important symbols/config:** Function takes `client_ticket_age`, `ticket_creation_time`, and identity datum.
- **Dependencies/integration:** Used by TLS 1.3 ticket/PSK early-data flow.
- **Risks/study notes:** Minimal surface; correctness depends on caller-provided ticket timestamps and identity hash.

### `sources/security/gnutls/lib/tls13/certificate.c`
- **Purpose:** TLS 1.3 Certificate message send/receive, certificate list parsing, per-certificate extensions (OCSP), and compressed certificate support.
- **Important symbols/config:** `_gnutls13_recv_certificate`, `_gnutls13_send_certificate`; `parse_cert_list`; compression helpers `compress_certificate`/`decompress_certificate`; flags like `HSK_PSK_SELECTED`, `HSK_COMP_CRT_REQ_SENT`, `HSK_CRT_VRFY_EXPECTED`, OCSP-related flags.
- **Dependencies:** Handshake I/O (`_gnutls_recv_handshake`, `_gnutls_send_handshake`), buffer/extv utilities, cert credential/auth-info APIs, OCSP extension parser/writer, compress/decompress backends.
- **Integration role:** Central handshake stage between CertificateRequest and CertificateVerify; populates `cert_auth_info` (`raw_certificate_list`, `raw_ocsp_list`) used by later verification.
- **Risks/study notes:** Decompression allocates using peer-declared plain length (DoS controls must exist elsewhere); strict context matching for post-handshake auth; parser is two-pass (count then copy), so length-validation path is critical.

### `sources/security/gnutls/lib/tls13/certificate.h`
- **Purpose:** Internal API declarations for TLS 1.3 certificate message send/recv.
- **Important symbols/config:** `_gnutls13_recv_certificate`, `_gnutls13_send_certificate`.
- **Dependencies/integration:** Called by handshake and post-handshake auth state machines.
- **Risks/study notes:** No policy here; behavior controlled by session flags and credential state.

### `sources/security/gnutls/lib/tls13/certificate_request.c`
- **Purpose:** TLS 1.3 CertificateRequest parsing/sending, including signature algorithms, CA names, OCSP request signal, and certificate compression params.
- **Important symbols/config:** `_gnutls13_recv_certificate_request(_int)`, `_gnutls13_send_certificate_request`; `EXTID_CERTIFICATE_AUTHORITIES=47`; context `crt_req_ctx_st`; mandatory `signature_algorithms` handling.
- **Dependencies:** Extension framework (`_gnutls_extv_parse/append`), signature-algorithm parser/writer, certificate selection (`_gnutls_select_client_cert`), random nonce for post-handshake context.
- **Integration role:** Drives client certificate selection and chosen client signature algorithm before Certificate/CertificateVerify.
- **Risks/study notes:** Rejects duplicate/malformed critical extensions; post-handshake auth relies on context echo integrity; server always advertises OCSP support when compiled with `ENABLE_OCSP`.

### `sources/security/gnutls/lib/tls13/certificate_request.h`
- **Purpose:** Declarations for CertificateRequest send/recv APIs.
- **Important symbols/config:** Exposes both packet-level recv and internal buffer-based parser.
- **Dependencies/integration:** Internal parser reused by post-handshake reauth path.
- **Risks/study notes:** Internal entrypoint requires caller to provide already-framed buffer correctly.

### `sources/security/gnutls/lib/tls13/certificate_verify.c`
- **Purpose:** TLS 1.3 CertificateVerify send/verify logic for both peers.
- **Important symbols/config:** Context strings `srv_ctx`/`cli_ctx`; `_gnutls13_recv_certificate_verify`, `_gnutls13_send_certificate_verify`; `HSK_CRT_VRFY_EXPECTED`.
- **Dependencies:** Signature registry mapping (`_gnutls_tls_aid_to_sign_entry`), cert auth info extraction, handshake transcript signing/verifying (`_gnutls13_handshake_sign_data/_verify_data`), selected cert APIs.
- **Integration role:** Authenticates possession of private key after Certificate message; feeds negotiated sign algorithm into session state.
- **Risks/study notes:** Strict packet-length checks; receiving side sets peer sign algorithm before verification; missing/empty signature is fatal.

### `sources/security/gnutls/lib/tls13/certificate_verify.h`
- **Purpose:** Internal declarations for CertificateVerify send/recv.
- **Important symbols/config:** `_gnutls13_recv_certificate_verify`, `_gnutls13_send_certificate_verify`.
- **Dependencies/integration:** Used in initial handshake and post-handshake auth flows.
- **Risks/study notes:** Thin header; semantics are in `.c`.

### `sources/security/gnutls/lib/tls13/early_data.c`
- **Purpose:** Handles TLS 1.3 early-data record flushing and EndOfEarlyData handshake message.
- **Important symbols/config:** `_gnutls13_send_early_data`, `_gnutls13_send_end_of_early_data`, `_gnutls13_recv_end_of_early_data`; flags `HSK_EARLY_DATA_IN_FLIGHT`, `HSK_EARLY_DATA_ACCEPTED`, `GNUTLS_NO_END_OF_EARLY_DATA`.
- **Dependencies:** Record layer send (`gnutls_record_send`), handshake I/O, internal buffered early-data storage.
- **Integration role:** Bridges pre-handshake buffered application bytes to record layer; performs explicit phase transition out of early data.
- **Risks/study notes:** Presend buffer pointer is advanced in place; assumes ownership/lifetime of that buffer remains valid during partial sends.

### `sources/security/gnutls/lib/tls13/early_data.h`
- **Purpose:** Declarations for early-data helpers.
- **Important symbols/config:** send/recv EndOfEarlyData plus early record flush function.
- **Dependencies/integration:** Called by TLS 1.3 handshake driver around early-data states.
- **Risks/study notes:** None beyond state-flag correctness.

### `sources/security/gnutls/lib/tls13/encrypted_extensions.c`
- **Purpose:** Send/receive TLS 1.3 EncryptedExtensions.
- **Important symbols/config:** `_gnutls13_recv_encrypted_extensions`, `_gnutls13_send_encrypted_extensions`.
- **Dependencies:** Generic hello-extension parser/generator (`_gnutls_parse_hello_extensions`, `_gnutls_gen_hello_extensions`) with `GNUTLS_EXT_FLAG_EE`.
- **Integration role:** Extension dispatch point after ServerHello/HRR path and before certificate/authentication messages.
- **Risks/study notes:** Relies on extension framework for validation and policy; this file is mostly orchestration.

### `sources/security/gnutls/lib/tls13/encrypted_extensions.h`
- **Purpose:** Internal declarations for EncryptedExtensions handlers.
- **Important symbols/config:** recv/send APIs with `again` for retransmission semantics.
- **Dependencies/integration:** Called from handshake state machine.
- **Risks/study notes:** No logic in header.

### `sources/security/gnutls/lib/tls13/finished.c`
- **Purpose:** Computes and verifies/sends TLS 1.3 Finished MAC.
- **Important symbols/config:** `_gnutls13_compute_finished`, `_gnutls13_recv_finished`, `_gnutls13_send_finished`; uses label `"finished"` and handshake hash buffer.
- **Dependencies:** TLS 1.3 secret expansion (`_tls13_expand_secret2`), hash/HMAC fast paths, handshake buffers, key slots (`hs_*key`, `ap_*key`) based on phase and endpoint role.
- **Integration role:** Final cryptographic handshake authentication step (also reused in post-handshake auth transcript).
- **Risks/study notes:** FUZZING build disables constant-time compare check; key selection branch is phase-sensitive and must stay aligned with transcript state transitions.

### `sources/security/gnutls/lib/tls13/finished.h`
- **Purpose:** Declarations for finished computation and message handlers.
- **Important symbols/config:** Exposes helper + send/recv routines.
- **Dependencies/integration:** Used by core handshake and post-handshake reauth module.
- **Risks/study notes:** None in header.

### `sources/security/gnutls/lib/tls13/hello_retry.c`
- **Purpose:** Implements HelloRetryRequest generation and parsing.
- **Important symbols/config:** `_gnutls13_send_hello_retry_request`, `_gnutls13_recv_hello_retry_request`; validates `HRR_RANDOM`, legacy version `0x0303`, single-HRR constraint (`HSK_HRR_RECEIVED`).
- **Dependencies:** Hello extension framework, cipher/prf lookup, transcript synthesis (`_gnutls13_handshake_hash_buffers_synth`), binder reset.
- **Integration role:** Server requests second ClientHello with updated key share/params; client resets extension/binder state and transcript correctly.
- **Risks/study notes:** Rejects DTLS path and duplicate HRR; parses `supported_versions` first before other HRR extensions; transcript synthesis correctness is security-critical.

### `sources/security/gnutls/lib/tls13/hello_retry.h`
- **Purpose:** Declaration for sending HRR.
- **Important symbols/config:** `_gnutls13_send_hello_retry_request`.
- **Dependencies/integration:** Receive-side symbol is internal to `.c` use path.
- **Risks/study notes:** Header intentionally minimal.

### `sources/security/gnutls/lib/tls13/key_update.c`
- **Purpose:** TLS 1.3 KeyUpdate processing, local API entrypoints, and epoch/key-state transitions (including kTLS interaction).
- **Important symbols/config:** `KEY_UPDATES_WINDOW=1000`, `KEY_UPDATES_PER_WINDOW=8`; `_gnutls13_recv_key_update`, `_gnutls13_send_key_update`; public `gnutls_session_key_update`, `gnutls_handshake_update_receiving_key`.
- **Dependencies:** Secret ratchet (`_tls13_update_secret`), epoch management, read/write connection state init, handshake I/O, kTLS setter (`_gnutls_ktls_set_keys`).
- **Integration role:** Post-handshake traffic key rotation with anti-ping-pong and rate limiting; updates send/recv epochs and possibly schedules deferred response update via record send state.
- **Risks/study notes:** kTLS key-update failure marks connection invalid/non-resumable; aggressive key-update floods trigger `GNUTLS_E_TOO_MANY_HANDSHAKE_PACKETS`; ordering of secret update vs epoch switch is critical.

### `sources/security/gnutls/lib/tls13/key_update.h`
- **Purpose:** Declarations for key-update APIs.
- **Important symbols/config:** public receive-only local update API + internal send/recv handlers.
- **Dependencies/integration:** Used by public API surface and handshake dispatch.
- **Risks/study notes:** Correct use requires TLS 1.3 negotiated version checks (implemented in `.c`).

### `sources/security/gnutls/lib/tls13/post_handshake.c`
- **Purpose:** Implements TLS 1.3 post-handshake client authentication (`gnutls_reauth`) state machines for client and server.
- **Important symbols/config:** `_gnutls13_reauth_client`, `_gnutls13_reauth_server`, `gnutls_reauth`; state macro `REAUTH_STATE` with `AGAIN()` and `IMED_RET` resumable steps.
- **Dependencies:** Reuses TLS 1.3 certificate request/certificate/cert-verify/finished modules, verify callback, handshake transcript buffers (`post_handshake_hash_buffer`, `reauth_buffer`).
- **Integration role:** Orchestrates multi-message reauth over application-data-capable channel after initial handshake completion.
- **Risks/study notes:** Transcript restoration/appending must be exact for Finished verification; server path may return application-data interruption (`GNUTLS_E_GOT_APPLICATION_DATA`) by design.

### `sources/security/gnutls/lib/tls13/psk_ext_parser.c`
- **Purpose:** Incremental parser for TLS 1.3 `pre_shared_key` extension identities and binders vectors.
- **Important symbols/config:** `_gnutls13_psk_ext_parser_init`, `_gnutls13_psk_ext_iter_next_identity`, `_gnutls13_psk_ext_iter_next_binder`; `struct psk_st { identity, ob_ticket_age }`.
- **Dependencies:** Length-safe parsing macros (`DECR_LEN`), uint readers.
- **Integration role:** Shared utility for PSK selection/binder validation code paths.
- **Risks/study notes:** Returns `GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE` as iterator end; relies on caller to pair identity/binder iterations consistently.

### `sources/security/gnutls/lib/tls13/psk_ext_parser.h`
- **Purpose:** Data structures and APIs for PSK extension parser/iterator.
- **Important symbols/config:** `psk_ext_parser_st`, alias `psk_ext_iter_st`, inline `_gnutls13_psk_ext_iter_init` (struct copy).
- **Dependencies/integration:** Used by PSK-related TLS 1.3 extension handling.
- **Risks/study notes:** Iterator is shallow copy of parser pointers/lengths; source buffer must stay alive.

### `sources/security/gnutls/lib/tls13/session_ticket.c`
- **Purpose:** TLS 1.3 NewSessionTicket generation, serialization/encryption, receive parsing, and server-side ticket unpack/decrypt for resumption.
- **Important symbols/config:** `pack_ticket`/`unpack_ticket`, `generate_session_ticket`, `_gnutls13_send_session_ticket`, `_gnutls13_recv_session_ticket`, `_gnutls13_unpack_session_ticket`; optional early-data NST extension.
- **Dependencies:** Session pack/unpack, session ticket crypto (`_gnutls_encrypt_session_ticket`/`_gnutls_decrypt_session_ticket`), extension vector framework, RNG, time helpers, resumed-params checker.
- **Integration role:** Produces resumable PSK state bound to encrypted server ticket; propagates max early-data size to client ticket metadata.
- **Risks/study notes:** Lifetime is clamped on resumed sessions to avoid extending original expiry; packed format encodes `timespec` and RMS bytes directly, so parser robustness and key zeroization discipline matter.

### `sources/security/gnutls/lib/tls13/session_ticket.h`
- **Purpose:** Declarations/helpers for TLS 1.3 ticket send/recv/unpack and cleanup.
- **Important symbols/config:** `_gnutls13_can_send_session_ticket` inline gate (`stek_initialized` and not `GNUTLS_NO_TICKETS`); `tls13_ticket_deinit` zeroizes RMS and frees ticket blob.
- **Dependencies/integration:** Used by handshake/post-handshake ticket issuance and session object lifecycle.
- **Risks/study notes:** Inline deinit is security-relevant (explicit secret zeroization).

