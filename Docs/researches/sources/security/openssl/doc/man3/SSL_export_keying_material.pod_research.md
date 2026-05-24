# Research: sources/security/openssl/doc/man3/SSL_export_keying_material.pod

Source group: `group-026996-93a99e227fa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/man3/SSL_check_chain.pod`
- **Purpose:** Documents `SSL_check_chain()` for checking whether a cert/key/chain fits current handshake constraints.
- **Important symbols/config:** `CERT_PKEY_VALID` (minimum usable), plus granular flags (`_SIGN`, `_EE_SIGNATURE`, `_CA_SIGNATURE`, `_EE_PARAM`, `_CA_PARAM`, `_SUITEB`, etc.).
- **Dependencies/integration:** Intended in cert callback flow (`SSL_CTX_set_cert_cb`), after ClientHello (server) or CertificateRequest (client).
- **Risks/study notes:** Results are most meaningful in TLS 1.2+/DTLS 1.2+; legacy versions may need separate fallback chain strategy.

## `sources/security/openssl/doc/man3/SSL_clear.pod`
- **Purpose:** `SSL_clear()` resets an `SSL` object for reuse while retaining many settings.
- **Important symbols/config:** Session shutdown state (`SSL_shutdown`, `SSL_set_shutdown`, `SSL_SENT_SHUTDOWN`) controls whether prior session is treated as bad.
- **Dependencies/integration:** Tied to session cache behavior and protocol/method carryover between handshakes.
- **Risks/study notes:** Reuse is fragile across changed peer settings; recommended safer pattern is `SSL_get_session` + `SSL_new` + `SSL_set_session` + `SSL_free`. Not supported for QUIC objects.

## `sources/security/openssl/doc/man3/SSL_connect.pod`
- **Purpose:** Client-side API to initiate handshake with server.
- **Important symbols/config:** Return handling via `SSL_get_error`; nonblocking loops on `SSL_ERROR_WANT_READ/WRITE`; `BIO_set_tcp_ndelay` guidance for Nagle effects.
- **Dependencies/integration:** Requires underlying BIO already set (`SSL_set_fd`/`SSL_set_bio` paths).
- **Risks/study notes:** Must correctly implement retry loop for nonblocking BIOs; performance can regress on resumed/TLS1.3 handshakes if TCP_NODELAY not considered.

## `sources/security/openssl/doc/man3/SSL_do_handshake.pod`
- **Purpose:** Generic handshake driver for client or server mode.
- **Important symbols/config:** Mode must be set (`SSL_set_connect_state` / `SSL_set_accept_state`) if not implicit.
- **Dependencies/integration:** Uses same nonblocking retry/error model as other I/O operations.
- **Risks/study notes:** Any BIO starvation or missing retry logic causes apparent handshake failures/hangs.

## `sources/security/openssl/doc/man3/SSL_export_keying_material.pod`
- **Purpose:** Exports derived keying material (`SSL_export_keying_material`, `_early`) for application protocols.
- **Important symbols/config:** `label`, optional `context`, `use_context`; `_early` only for TLS 1.3 with accepted/sent 0-RTT.
- **Dependencies/integration:** RFC5705 (TLS<=1.2), RFC8446 (TLS1.3); tied to handshake secrets.
- **Risks/study notes:** Context semantics differ between TLS<=1.2 and TLS1.3 for zero-length context; label length limit in TLS1.3 (249).

## `sources/security/openssl/doc/man3/SSL_extension_supported.pod`
- **Purpose:** Framework for custom TLS extensions and callbacks.
- **Important symbols/config:** `SSL_CTX_add_custom_ext`, context bitmask flags (`SSL_EXT_*`), add/free/parse callbacks.
- **Dependencies/integration:** Extension processing hooks into ClientHello, ServerHello, EncryptedExtensions, TLS1.3 Certificate, etc.
- **Risks/study notes:** Must avoid OpenSSL-internal extension types; duplicate or unsolicited extension handling is fatal per spec.

## `sources/security/openssl/doc/man3/SSL_free.pod`
- **Purpose:** Refcounted teardown of `SSL` object and owned subobjects.
- **Important symbols/config:** Implicit cleanup includes BIOs/session; QUIC stream free may auto-reset stream directions.
- **Dependencies/integration:** Session cache and shutdown semantics affect whether session survives.
- **Risks/study notes:** Double-free risk if caller manually frees internally owned objects; QUIC stream free has protocol-visible side effects.

## `sources/security/openssl/doc/man3/SSL_get0_connection.pod`
- **Purpose:** Maps QUIC stream SSL object to parent QUIC connection object; identifies connection-vs-stream.
- **Important symbols/config:** `SSL_get0_connection`, `SSL_is_connection`.
- **Dependencies/integration:** Useful for APIs that require connection object but may be called with stream object.
- **Risks/study notes:** `SSL_is_connection()==1` for non-QUIC too; treat as “not a QUIC stream” predicate.

## `sources/security/openssl/doc/man3/SSL_get0_group_name.pod`
- **Purpose:** Returns negotiated key-agreement group name for current session.
- **Important symbols/config:** `SSL_get0_group_name`; pointer valid only during `SSL` lifetime.
- **Dependencies/integration:** Related to negotiated group APIs (`SSL_get_negotiated_group`).
- **Risks/study notes:** `NULL` if no established session or error; do not persist raw pointer beyond object lifetime.

## `sources/security/openssl/doc/man3/SSL_get0_peer_rpk.pod`
- **Purpose:** RFC7250 raw public key negotiation/inspection APIs.
- **Important symbols/config:** `SSL_add_expected_rpk`, `SSL_get0_peer_rpk`, cert type getters.
- **Dependencies/integration:** Leverages DANE (`SSL_dane_enable`, TLSA records) for validation.
- **Risks/study notes:** Without DANE enabled, expected RPK policy does not validate peer; RPK has no cert metadata (issuer/validity/signature).

## `sources/security/openssl/doc/man3/SSL_get0_peer_scts.pod`
- **Purpose:** Retrieves peer SCTs (Certificate Transparency artifacts).
- **Important symbols/config:** `SSL_get0_peer_scts`.
- **Dependencies/integration:** Pulls SCTs from TLS extension, OCSP, cert on first call then caches.
- **Risks/study notes:** Completeness not guaranteed without CT validation callback configured.

## `sources/security/openssl/doc/man3/SSL_get1_builtin_sigalgs.pod`
- **Purpose:** Returns colon-separated built-in+available TLS signature algorithm names.
- **Important symbols/config:** `SSL_get1_builtin_sigalgs`, caller frees with `OPENSSL_free`.
- **Dependencies/integration:** Depends on provider availability in current `OSSL_LIB_CTX`.
- **Risks/study notes:** Empty string is valid (no activatable sigalgs); handle `NULL` only as allocation failure.

## `sources/security/openssl/doc/man3/SSL_get_SSL_CTX.pod`
- **Purpose:** Gets originating `SSL_CTX` from an `SSL`.
- **Important symbols/config:** Returned pointer is internal, non-owning.
- **Dependencies/integration:** If retained beyond `SSL` lifetime, caller must `SSL_CTX_up_ref`.
- **Risks/study notes:** Never free returned pointer directly.

## `sources/security/openssl/doc/man3/SSL_get_all_async_fds.pod`
- **Purpose:** Async-provider support: query wait FDs and changed FD sets.
- **Important symbols/config:** `SSL_waiting_for_async`, `SSL_get_all_async_fds`, `SSL_get_changed_async_fds`.
- **Dependencies/integration:** Used after `SSL_ERROR_WANT_ASYNC`; tied to `SSL_MODE_ASYNC`.
- **Risks/study notes:** Must size arrays via two-pass pattern; same-thread retry constraints apply.

## `sources/security/openssl/doc/man3/SSL_get_certificate.pod`
- **Purpose:** Reads selected/local certificate and matching private key from `SSL`.
- **Important symbols/config:** Selection timing matters (before vs after cert selection in handshake callbacks).
- **Dependencies/integration:** Useful in OCSP status callback path after cert selection.
- **Risks/study notes:** Returned pointers are owned by `SSL`; no caller free.

## `sources/security/openssl/doc/man3/SSL_get_ciphers.pod`
- **Purpose:** Cipher list/query APIs (configured, supported, peer, shared, wire parsing).
- **Important symbols/config:** `SSL_get1_supported_ciphers` (owning copy), `SSL_get_shared_ciphers`, `SSL_bytes_to_cipher_list`.
- **Dependencies/integration:** Behavior depends on protocol versions, security level, cert config, sigalgs, PSK/SRP callbacks.
- **Risks/study notes:** Distinguish “available/shared” vs actually “enabled/usable”; free only APIs returning owned stacks.

## `sources/security/openssl/doc/man3/SSL_get_client_random.pod`
- **Purpose:** Exposes client/server randoms and session master key getter/setter.
- **Important symbols/config:** `SSL_SESSION_set1_master_key` enables manual session setup (e.g. PSK session callbacks).
- **Dependencies/integration:** Low-level integration only; prefers exporter API for derived secrets.
- **Risks/study notes:** Strong warning: avoid exposing master secret; these are not RNG APIs.

## `sources/security/openssl/doc/man3/SSL_get_conn_close_info.pod`
- **Purpose:** QUIC connection close diagnostics (local/remote, transport/application, reason, frame type).
- **Important symbols/config:** `SSL_CONN_CLOSE_INFO`, `SSL_CONN_CLOSE_FLAG_LOCAL`, `_TRANSPORT`, `OSSL_QUIC_ERR_*`.
- **Dependencies/integration:** Call only after QUIC connection terminated.
- **Risks/study notes:** Fails on streams/non-QUIC; reason string can be untrusted peer input, use `reason_len`.

## `sources/security/openssl/doc/man3/SSL_get_current_cipher.pod`
- **Purpose:** Retrieves active or pending negotiated cipher and shorthand getters.
- **Important symbols/config:** `SSL_get_current_cipher`, `SSL_get_pending_cipher`, macros (`SSL_get_cipher_bits`, etc.).
- **Dependencies/integration:** Pending cipher mostly relevant during handshake callbacks.
- **Risks/study notes:** Callback sequencing may change by release; only ALPN select callback explicitly guarantees pending cipher now.

## `sources/security/openssl/doc/man3/SSL_get_default_timeout.pod`
- **Purpose:** Returns protocol default session timeout used when no explicit timeout set.
- **Important symbols/config:** Current hardcoded default: 300 seconds.
- **Dependencies/integration:** Session cache/session reuse policy.
- **Risks/study notes:** Do not confuse with currently configured custom timeout (`SSL_CTX_set_timeout`).

## `sources/security/openssl/doc/man3/SSL_get_error.pod`
- **Purpose:** Canonical post-I/O error classification for SSL operations.
- **Important symbols/config:** `SSL_ERROR_WANT_*`, `SSL_ERROR_SSL`, `SSL_ERROR_SYSCALL`, async/client-hello callback specific codes.
- **Dependencies/integration:** Central to nonblocking retry loops and shutdown semantics.
- **Risks/study notes:** `WANT_READ/WRITE` can occur from either read or write calls; for fatal `SSL_ERROR_SSL/SYSCALL`, do not continue I/O or call `SSL_shutdown`.

## `sources/security/openssl/doc/man3/SSL_get_event_timeout.pod`
- **Purpose:** Computes next internal event deadline for DTLS/QUIC ticking.
- **Important symbols/config:** Outputs `tv` and `is_infinite`.
- **Dependencies/integration:** Pair with `SSL_handle_events` in explicit event loops.
- **Risks/study notes:** On non-DTLS/non-QUIC returns success with infinity; timeout can change after other API calls.

## `sources/security/openssl/doc/man3/SSL_get_extms_support.pod`
- **Purpose:** Indicates whether session used Extended Master Secret.
- **Important symbols/config:** Macro `SSL_get_extms_support`.
- **Dependencies/integration:** Relevant to TLS session security diagnostics.
- **Risks/study notes:** Returns `-1` during in-progress handshake; avoid premature checks.

## `sources/security/openssl/doc/man3/SSL_get_fd.pod`
- **Purpose:** Gets fd(s) associated with SSL read/write BIO channels.
- **Important symbols/config:** `SSL_get_fd`, `SSL_get_rfd`, `SSL_get_wfd`.
- **Dependencies/integration:** Useful for `select/poll` with socket BIOs.
- **Risks/study notes:** Returns `-1` if BIO type not fd-capable.

## `sources/security/openssl/doc/man3/SSL_get_handshake_rtt.pod`
- **Purpose:** Provides protocol-level handshake RTT estimate in microseconds.
- **Important symbols/config:** `SSL_get_handshake_rtt`.
- **Dependencies/integration:** Timing derived from handshake message milestones (TLS1.2/1.3 client/server perspective).
- **Risks/study notes:** Includes endpoint processing time, not pure network RTT.

## `sources/security/openssl/doc/man3/SSL_get_peer_addr.pod`
- **Purpose:** Retrieves tracked peer address for QUIC connection/stream.
- **Important symbols/config:** `SSL_get_peer_addr` with `BIO_ADDR`.
- **Dependencies/integration:** QUIC endpoint tracking, not TCP-like kernel connected peer model.
- **Risks/study notes:** Invalid for non-QUIC objects; leaves output unchanged on failure.

## `sources/security/openssl/doc/man3/SSL_get_peer_cert_chain.pod`
- **Purpose:** Gets peer-sent cert chain (`SSL_get_peer_cert_chain`) and verified chain (`SSL_get0_verified_chain`).
- **Important symbols/config:** Returned chain is non-owning and can be invalidated by renegotiation/resumption behavior.
- **Dependencies/integration:** Pair with `SSL_get_peer_certificate`, `SSL_get_verify_result`, `SSL_session_reused`.
- **Risks/study notes:** Peer-sent chain is not necessarily verified; NULL common on resumed sessions.

## `sources/security/openssl/doc/man3/SSL_get_peer_certificate.pod`
- **Purpose:** Retrieves peer end-entity cert with explicit ownership semantics.
- **Important symbols/config:** `SSL_get0_peer_certificate` (borrowed), `SSL_get1_peer_certificate` (refcounted), deprecated alias `SSL_get_peer_certificate`.
- **Dependencies/integration:** Combine with `SSL_get_verify_result` for trust outcome.
- **Risks/study notes:** Presence of cert does not imply validation success.

## `sources/security/openssl/doc/man3/SSL_get_peer_signature_nid.pod`
- **Purpose:** Reports handshake signature scheme details for peer/local sides.
- **Important symbols/config:** Name APIs (`SSL_get0_*_signature_name`) and NID/type APIs.
- **Dependencies/integration:** Relevant post-signature during handshake, TLS1.2+ contexts.
- **Risks/study notes:** Failure has many benign causes (no client cert signature, cipher without signature, called too early).

## `sources/security/openssl/doc/man3/SSL_get_peer_tmp_key.pod`
- **Purpose:** Exposes temporary handshake key material (peer or local).
- **Important symbols/config:** `SSL_get_peer_tmp_key`, `SSL_get_tmp_key`; caller frees returned `EVP_PKEY`.
- **Dependencies/integration:** Useful for key-exchange introspection/debug.
- **Risks/study notes:** Macro-based API; legacy alias behavior is release-dependent on server side.

## `sources/security/openssl/doc/man3/SSL_get_psk_identity.pod`
- **Purpose:** Retrieves PSK identity and identity hint negotiated on connection.
- **Important symbols/config:** `SSL_get_psk_identity`, `SSL_get_psk_identity_hint`.
- **Dependencies/integration:** PSK-based handshakes and diagnostics.
- **Risks/study notes:** Returned pointers valid only for `SSL` lifetime.

## `sources/security/openssl/doc/man3/SSL_get_rbio.pod`
- **Purpose:** Gets read/write BIO pointers associated with `SSL`.
- **Important symbols/config:** `SSL_get_rbio`, `SSL_get_wbio`; non-owning pointers.
- **Dependencies/integration:** BIO-level customization/introspection.
- **Risks/study notes:** Reference count not incremented; possible NULL if unset.

## `sources/security/openssl/doc/man3/SSL_get_rpoll_descriptor.pod`
- **Purpose:** Event-loop helpers for QUIC/non-QUIC readiness and desired network direction.
- **Important symbols/config:** `SSL_get_rpoll_descriptor`, `SSL_get_wpoll_descriptor`, `SSL_net_read_desired`, `SSL_net_write_desired`.
- **Dependencies/integration:** Explicit event handling loop with `SSL_get_event_timeout` + `SSL_handle_events`.
- **Risks/study notes:** Desire flags can change after many API calls; stale assumptions break scheduling.

## `sources/security/openssl/doc/man3/SSL_get_session.pod`
- **Purpose:** Retrieves current `SSL_SESSION` with borrowed or refcounted ownership.
- **Important symbols/config:** `SSL_get0_session`/`SSL_get_session` (borrowed), `SSL_get1_session` (owning ref).
- **Dependencies/integration:** Session reuse and TLS1.3 ticket timing semantics.
- **Risks/study notes:** In TLS1.3 client side, early retrieved session may be non-resumable; prefer new-session callback for reliable resumable sessions.

## `sources/security/openssl/doc/man3/SSL_get_shared_sigalgs.pod`
- **Purpose:** Inspect peer-advertised/shared signature algorithms (modern and legacy forms).
- **Important symbols/config:** `SSL_get0_sigalg`, `SSL_get0_shared_sigalg`, legacy NID/raw-byte APIs.
- **Dependencies/integration:** Called after relevant peer messages (ClientHello / CertificateRequest).
- **Risks/study notes:** TLS1.3 schemes may not map cleanly to digest+sign pairs; unknown algorithms yield `NID_undef`.

## `sources/security/openssl/doc/man3/SSL_get_stream_id.pod`
- **Purpose:** QUIC stream ID/type/locality introspection.
- **Important symbols/config:** `SSL_get_stream_id`, `SSL_get_stream_type`, `SSL_is_stream_local`.
- **Dependencies/integration:** Works on stream objects and connection objects with default stream.
- **Risks/study notes:** Do not infer stream properties by low stream ID bits; use provided APIs.

## `sources/security/openssl/doc/man3/SSL_get_stream_read_state.pod`
- **Purpose:** Reports QUIC stream send/recv state machine and reset error codes.
- **Important symbols/config:** `SSL_STREAM_STATE_*`, error code getters.
- **Dependencies/integration:** Integrates with stream reset/conclude APIs and connection close info.
- **Risks/study notes:** Connection close collapses states to `CONN_CLOSED`; per-stream app error may be unavailable then.

## `sources/security/openssl/doc/man3/SSL_get_value_uint.pod`
- **Purpose:** Generic typed interface for negotiable/config/stat values (mostly QUIC-focused).
- **Important symbols/config:** Value classes (`GENERIC`, `FEATURE_REQUEST`, `FEATURE_PEER_REQUEST`, `FEATURE_NEGOTIATED`) and IDs (`SSL_VALUE_QUIC_*`, event handling mode, stream write buffer stats).
- **Dependencies/integration:** Central for QUIC transport-parameter tuning and runtime stats.
- **Risks/study notes:** Many fields are pre-handshake-only mutable; get/set may fail by object type, timing, or unsupported class/id.

## `sources/security/openssl/doc/man3/SSL_get_verify_result.pod`
- **Purpose:** Gets stored certificate verification result for peer.
- **Important symbols/config:** Returns `X509_V_OK` or verify error code.
- **Dependencies/integration:** Must be paired with presence check (`SSL_get_peer_certificate`) and verify callback for full error sequence.
- **Risks/study notes:** `X509_V_OK` also returned when no peer cert presented; easily misinterpreted.

## `sources/security/openssl/doc/man3/SSL_get_version.pod`
- **Purpose:** Protocol-version/type introspection (TLS/DTLS/QUIC, client-advertised vs negotiated).
- **Important symbols/config:** `SSL_get_version`, `SSL_version`, `SSL_client_version`, `SSL_is_tls/dtls/quic`, `SSL_CTX_is_quic/server`.
- **Dependencies/integration:** Reliable only after handshake completion.
- **Risks/study notes:** `SSL_client_version` for TLS never reports >TLS1.2 due to legacy_version behavior.

## `sources/security/openssl/doc/man3/SSL_group_to_name.pod`
- **Purpose:** Maps TLS group ID to registered group name for given SSL/provider context.
- **Important symbols/config:** `SSL_group_to_name`.
- **Dependencies/integration:** Complements group enumeration APIs.
- **Risks/study notes:** May return NULL if group name not registered by active providers.

## `sources/security/openssl/doc/man3/SSL_handle_events.pod`
- **Purpose:** Drives internal timers/network progression for DTLS/QUIC, especially nonblocking.
- **Important symbols/config:** `SSL_handle_events`.
- **Dependencies/integration:** Works with `SSL_get_event_timeout`, poll-descriptor APIs; supersedes `DTLSv1_handle_timeout`.
- **Risks/study notes:** Required periodic calls for DTLS and explicit QUIC loops; no-op on unsupported object types.

## `sources/security/openssl/doc/man3/SSL_in_init.pod`
- **Purpose:** Handshake state inspection (`in_init`, `before`, `is_init_finished`, role-specific, granular state enum).
- **Important symbols/config:** `SSL_get_state` returns `OSSL_HANDSHAKE_STATE` with extensible enum values.
- **Dependencies/integration:** Useful for callback flow control and diagnosing early-data transitional states.
- **Risks/study notes:** All three booleans can be 0 in some states (e.g., early data), so use cautiously.

## `sources/security/openssl/doc/man3/SSL_inject_net_dgram.pod`
- **Purpose:** Injects synthetic datagrams into QUIC connection as if from network.
- **Important symbols/config:** `SSL_inject_net_dgram`, optional peer/local `BIO_ADDR`.
- **Dependencies/integration:** Debug/testing or alternate packet ingress pipeline.
- **Risks/study notes:** Only QUIC connection objects supported; always fails otherwise.

## `sources/security/openssl/doc/man3/SSL_key_update.pod`
- **Purpose:** TLS1.3/QUIC key update control; TLS<=1.2 renegotiation APIs.
- **Important symbols/config:** `SSL_key_update`, `SSL_get_key_update_type`, `SSL_renegotiate*`.
- **Dependencies/integration:** Requires post-handshake state; update performed on next I/O or forced with `SSL_do_handshake`.
- **Risks/study notes:** Renegotiation APIs invalid on TLS1.3/QUIC; QUIC updates are immediate and constrained by QUIC rules.

## `sources/security/openssl/doc/man3/SSL_library_init.pod`
- **Purpose:** Legacy SSL library init entrypoint.
- **Important symbols/config:** `SSL_library_init`, macro alias `OpenSSL_add_ssl_algorithms`.
- **Dependencies/integration:** Historical pre-1.1.0 initialization model.
- **Risks/study notes:** Deprecated; modern code should use `OPENSSL_init_ssl()` path.

## `sources/security/openssl/doc/man3/SSL_load_client_CA_file.pod`
- **Purpose:** Loads cert subject names (from file/dir/store) into CA name stacks.
- **Important symbols/config:** `SSL_load_client_CA_file_ex` with `OSSL_LIB_CTX`/`propq`; stack-append helpers for file/dir/store URIs.
- **Dependencies/integration:** Used for client-CA advertisement (`SSL_CTX_set_client_CA_list`), not restricted to CA certs in file.
- **Risks/study notes:** Output stack ownership and error handling are caller responsibility; ensure PEM/store inputs are valid.

## `sources/security/openssl/doc/man3/SSL_new.pod`
- **Purpose:** Object lifecycle APIs: create/dup/refcount `SSL`.
- **Important symbols/config:** `SSL_new`, `SSL_dup`, `SSL_up_ref`; `SSL_dup` duplicates many per-connection settings only in initial state.
- **Dependencies/integration:** Inherits defaults from `SSL_CTX`; tied to `SSL_free` for refcount decrement.
- **Risks/study notes:** `SSL_dup` on non-initial state may return same handle (refcount bump), which can surprise ownership logic; unsupported for QUIC.

## `sources/security/openssl/doc/man3/SSL_new_domain.pod`
- **Purpose:** Creates QUIC Domain SSL Object for event-domain hierarchy management.
- **Important symbols/config:** `SSL_new_domain`, `SSL_is_domain`, `SSL_get0_domain`, domain flags inheritance/override.
- **Dependencies/integration:** Parent for listeners in QUIC concurrency model.
- **Risks/study notes:** Domain flags immutable post-creation; only QUIC methods supported.

## `sources/security/openssl/doc/man3/SSL_new_listener.pod`
- **Purpose:** Listener abstraction for accepting QUIC connections (and creating client connections under listener).
- **Important symbols/config:** `SSL_new_listener(_from)`, `SSL_listen`, `SSL_accept_connection`, queue length, `SSL_listen_ex`.
- **Dependencies/integration:** Requires BIO setup/blocking mode; event APIs supported on listeners.
- **Risks/study notes:** `SSL_accept_connection` and `SSL_listen_ex` acceptance modes are mutually exclusive after first use; callback-time `SSL_get0_listener` can be NULL for pending accepts.

## `sources/security/openssl/doc/man3/SSL_new_stream.pod`
- **Purpose:** Creates locally initiated QUIC stream objects.
- **Important symbols/config:** Flags `SSL_STREAM_FLAG_UNI`, `_NO_BLOCK`, `_ADVANCE`.
- **Dependencies/integration:** Uses connection stream-credit flow control; pair with `SSL_accept_stream` for remote-initiated streams.
- **Risks/study notes:** May return NULL under stream limits (`SSL_R_STREAM_COUNT_LIMITED`); `ADVANCE` can buffer data before stream can actually open.

## `sources/security/openssl/doc/man3/SSL_pending.pod`
- **Purpose:** Read-buffer introspection: processed bytes (`SSL_pending`) vs any buffered record data (`SSL_has_pending`).
- **Important symbols/config:** `read_ahead` and record buffering impact semantics.
- **Dependencies/integration:** Helps event/read-loop decisions.
- **Risks/study notes:** `SSL_has_pending()==1` does not guarantee next `SSL_read*` returns app data immediately.

## `sources/security/openssl/doc/man3/SSL_poll.pod`
- **Purpose:** Multi-object readiness polling for QUIC SSL descriptors with SSL-specific event mask.
- **Important symbols/config:** `SSL_POLL_ITEM`, event flags (`R/W/ER/EW/EC/IC/ISB/...`), `SSL_POLL_EVENT_F`, `SSL_POLL_FLAG_NO_HANDLE_EVENTS`.
- **Dependencies/integration:** Integrates with QUIC listener/connection/stream workflows and internal event handling.
- **Risks/study notes:** `SSL_POLL_EVENT_F` indicates polling-process failure, distinct from normal resource exception events; must inspect both return code and per-item `revents`.

## `sources/security/openssl/doc/man3/SSL_read.pod`
- **Purpose:** Core read/peek APIs for TLS/SSL (and QUIC stream I/O path).
- **Important symbols/config:** `SSL_read_ex`, `SSL_read`, `SSL_peek_ex`, `SSL_peek`; retry via `SSL_get_error`.
- **Dependencies/integration:** Record-oriented semantics; may trigger handshake/renegotiation transparently.
- **Risks/study notes:** Read calls may require writes and vice versa; in QUIC mode, periodic I/O or explicit `SSL_handle_events` is needed to keep connection healthy.

## `sources/security/openssl/doc/man3/SSL_read_early_data.pod`
- **Purpose:** TLS1.3 early data API set (0-RTT send/receive, limits, callbacks, replay handling).
- **Important symbols/config:** `SSL_*set/get*_max_early_data`, `recv_max_early_data`, `SSL_write_early_data`, `SSL_read_early_data`, status/callback APIs.
- **Dependencies/integration:** Requires strict call ordering (must be first I/O on connection); replay protection tied to session cache.
- **Risks/study notes:** Early data weaker security (replay/no FS); server/client behavior and fallback retries must be explicitly handled; unsupported on QUIC objects.

## `sources/security/openssl/doc/man3/SSL_rstate_string.pod`
- **Purpose:** Debug strings for internal read-state machine.
- **Important symbols/config:** `SSL_rstate_string`, `_long` values: `RH/RB/RD`-style states.
- **Dependencies/integration:** Mostly diagnostic.
- **Risks/study notes:** Not generally useful in normal apps; QUIC typically reports fixed “read header” state.

## `sources/security/openssl/doc/man3/SSL_session_reused.pod`
- **Purpose:** Indicates whether handshake resumed an existing session.
- **Important symbols/config:** `SSL_session_reused` returns 0/1.
- **Dependencies/integration:** Session cache and client proposal/server acceptance logic.
- **Risks/study notes:** Only meaningful post-handshake; does not describe why reuse failed.

## `sources/security/openssl/doc/man3/SSL_set1_echstore.pod`
- **Purpose:** Full ECH API surface (stores, config/key management, client/server controls, callbacks, retry configs).
- **Important symbols/config:** `OSSL_ECHSTORE*`, `SSL*_set/get1_echstore`, client controls (`SSL_set1_ech_config_list`, SNI/outer ALPN/grease), status codes.
- **Dependencies/integration:** ECH RFC9849 + ECH PEM RFC9934; relies on HPKE suites/providers and TLS handshake path.
- **Risks/study notes:** Large API with mixed ownership/encoding conventions; pay attention to non-standard return conventions and status-code-driven fallback logic.

## `sources/security/openssl/doc/man3/SSL_set1_host.pod`
- **Purpose:** Configures hostname/IP reference identifiers for peer cert verification.
- **Important symbols/config:** Preferred APIs `SSL_set1_dnsname`/`SSL_add1_dnsname` and `SSL_set1_ipaddr`/`SSL_add1_ipaddr`; hostflags and matched peername getter.
- **Dependencies/integration:** Works with standard cert verify flow and SNI (`SSL_set_tlsext_host_name`); DANE interactions can suppress hostname scope.
- **Risks/study notes:** Deprecated `SSL_set1_host`/`SSL_add1_host` in OpenSSL 4.0; ensure callers interpret `SSL_get0_peername` and `SSL_get_verify_result` together.

