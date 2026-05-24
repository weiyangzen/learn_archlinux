# Research: sources/security/openssl/doc/man3/SSL_CTX_set_stateless_cookie_generate_cb.pod

Source group: `group-026995-d3eef8c446eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_ct_validation_callback.pod`
- Purpose: Controls Certificate Transparency (CT) enablement/policy at `SSL`/`SSL_CTX` scope.
- Key symbols/config: `SSL_enable_ct`, `SSL_CTX_enable_ct`, `SSL_*_set_ct_validation_callback`, `SSL_*_disable_ct`, `SSL_*_ct_is_enabled`; modes `SSL_CT_VALIDATION_STRICT|PERMISSIVE`.
- Dependencies: Verify flow (`SSL_set_verify`, `SSL_get_verify_result`), session reuse, SCT/OCSP handling, CT policy eval context.
- Integration role: Hook point for enforcing SCT policy during handshake (or post-handshake inspection in permissive mode).
- Risks: Strict mode behavior depends on verify mode; no callback on anonymous ciphers, invalid chains, or DANE-TA/EE; incompatible with custom SCT extension handler.
- Study notes: Enabling CT implicitly enables OCSP stapling checks; SCT timestamp validation uses `SSL_SESSION_get_time_ex()`.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_ctlog_list_file.pod`
- Purpose: Loads CT log definitions into context store.
- Key symbols/config: `SSL_CTX_set_default_ctlog_list_file`, `SSL_CTX_set_ctlog_list_file`.
- Dependencies: CT log file format (`CTLOG_STORE_new`), CT validation callback path.
- Integration role: Supplies trust/log metadata required for SCT validation.
- Risks: Appends rather than replaces existing logs; partial load on parse errors.
- Study notes: Use `SSL_CTX_set0_ctlog_store` first if replacement semantics are needed.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_default_passwd_cb.pod`
- Purpose: Sets PEM passphrase callback/userdata for encrypted key/cert I/O.
- Key symbols/config: `SSL_CTX_set/get_default_passwd_cb(_userdata)`, SSL-level equivalents, `pem_password_cb`.
- Dependencies: PEM loading APIs (`SSL_CTX_use_*`), app password UX.
- Integration role: Central credential callback used across cert/key load/store operations.
- Risks: Callback buffer truncation/length handling mistakes can break decryption or silently change password.
- Study notes: `rwflag` distinguishes decrypt vs encrypt workflows; non-diagnostic APIs, so caller must validate downstream load results.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_domain_flags.pod`
- Purpose: Selects QUIC domain concurrency model.
- Key symbols/config: `SSL_CTX_set/get_domain_flags`, `SSL_get_domain_flags`; flags `SINGLE_THREAD`, `MULTI_THREAD`, `THREAD_ASSISTED`, `BLOCKING`, `LEGACY_BLOCKING`.
- Dependencies: QUIC SSL method, thread support build options, `SSL_new_domain`.
- Integration role: Defines runtime threading/blocking behavior for QUIC domains before domain creation.
- Risks: Inconsistent/zero flags are errors; thread-assisted mode unavailable without thread support; changing flags does not affect existing domains.
- Study notes: Query defaults right after `SSL_CTX` construction because defaults vary by method/version/environment.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_generate_session_id.pod`
- Purpose: Custom server-side session ID generation and collision checking.
- Key symbols/config: `GEN_SESSION_CB`, `SSL_CTX_set_generate_session_id`, `SSL_set_generate_session_id`, `SSL_has_matching_session_id`.
- Dependencies: Internal session cache, external cache behavior, threading model.
- Integration role: Lets deployments encode routing/cache metadata into session IDs.
- Risks: Must never overrun `id_len`; uniqueness races exist across threads/external caches; leaked sensitive data if ID embeds secrets.
- Study notes: Callback should loop with `SSL_has_matching_session_id` and bounded retries.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_info_callback.pod`
- Purpose: Lifecycle/event callback for TLS state, alerts, and handshake transitions.
- Key symbols/config: `SSL_CTX_set/get_info_callback`, `SSL_set/get_info_callback`, `SSL_CB_*` flags.
- Dependencies: State/alert string helpers (`SSL_state_string*`, `SSL_alert_*_string*`).
- Integration role: Instrumentation/debug telemetry for handshake and record processing.
- Risks: High callback frequency; wrong assumptions around `SSL_CB_EXIT` and nonblocking paths can misclassify normal retries as failures.
- Study notes: SSL-level callback overrides context-level one.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_keylog_callback.pod`
- Purpose: Exposes NSS-format keylog lines for traffic decryption in debugging tools.
- Key symbols/config: `SSL_CTX_set/get_keylog_callback`, `SSL_CTX_keylog_cb_func`.
- Dependencies: TLS key schedule events; external log sink.
- Integration role: Observability/debug integration (`SSLKEYLOGFILE`-compatible).
- Risks: Severe secret leakage if enabled in production or logs are retained insecurely.
- Study notes: Callback gets ready-to-write `line`; append newline to reproduce NSS keylog format.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_max_cert_list.pod`
- Purpose: Bounds accepted peer certificate-chain message size.
- Key symbols/config: `SSL_CTX/SSL_set/get_max_cert_list`.
- Dependencies: Handshake message buffering, verify path.
- Integration role: DoS/memory-growth guardrail for oversized cert chains.
- Risks: Too-small limits can break valid long chains; overflow triggers handshake failure (`SSL_R_EXCESSIVE_MESSAGE_SIZE`).
- Study notes: Default is generous (100KB; 30KB on 16-bit DOS).

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_min_proto_version.pod`
- Purpose: Preferred API for protocol floor/ceiling selection.
- Key symbols/config: `SSL_CTX/SSL_set/get_min_proto_version`, `...max...`.
- Dependencies: `SSL_CTX_set_options` protocol-disable flags, system crypto policy.
- Integration role: Version policy control for TLS/DTLS negotiation.
- Risks: Mixing explicit min/max with legacy `SSL_OP_NO_*` can create confusing effective policy.
- Study notes: On QUIC objects, these calls have no effect (QUIC uses TLS 1.3 for cryptographic handshake).

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_mode.pod`
- Purpose: Sets internal API behavior modes (I/O semantics, async, buffers, etc.).
- Key symbols/config: `SSL_CTX/SSL_set/clear/get_mode`; flags like `SSL_MODE_AUTO_RETRY`, `ENABLE_PARTIAL_WRITE`, `RELEASE_BUFFERS`, `ASYNC`.
- Dependencies: BIO blocking mode, app retry loops, async-capable providers.
- Integration role: Tunes operational behavior distinct from protocol options.
- Risks: Misusing partial-write or moving-buffer semantics can corrupt app send logic; disabling auto-retry with blocking BIO can cause stalls/mis-handled retries.
- Study notes: `SSL_MODE_AUTO_RETRY` default is on since 1.1.1.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_msg_callback.pod`
- Purpose: Low-level protocol-message tracing callback (TLS/DTLS/QUIC + pseudo events).
- Key symbols/config: `SSL_CTX/SSL_set_msg_callback(_arg)`, `SSL_trace`, pseudo content types (`SSL3_RT_HEADER`, QUIC frame types, etc.).
- Dependencies: Record/handshake internals; BIO for `SSL_trace`.
- Integration role: Deep diagnostics and wire-protocol introspection.
- Risks: Callback not guaranteed on malformed-too-large input; expensive logging path can impact throughput.
- Study notes: Data is post-decrypt/reassembly; record boundaries are not faithfully preserved for handshake fragments.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_new_pending_conn_cb.pod`
- Purpose: QUIC callback for newly preallocated pending connection SSL objects.
- Key symbols/config: `SSL_CTX_set_new_pending_conn_cb`, callback type `SSL_set_new_pending_conn_cb_fn`.
- Dependencies: QUIC accept queue and `SSL_accept_connection` flow.
- Integration role: Early decoration/association of child `SSL` before app accepts it.
- Risks: Callback may fire before app sees connection; docs warn not to retain references until accepted.
- Study notes: Returning 0 drops pending connection from accept queue.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_num_tickets.pod`
- Purpose: Controls TLS 1.3 NewSessionTicket issuance count and explicit ticket requests.
- Key symbols/config: `SSL_CTX/SSL_set/get_num_tickets`, `SSL_new_session_ticket`.
- Dependencies: TLS 1.3 handshake/resumption/post-handshake auth, session callbacks.
- Integration role: Session resumption strategy tuning (state size, privacy, reconnect performance).
- Risks: Misunderstanding “request accepted” vs “ticket sent”; resumption path caps issuance to 1 unless zero.
- Study notes: Additional tickets are queued and emitted when safe (write/handshake boundary).

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_options.pod`
- Purpose: Master bitmask for protocol-behavior options/workarounds/security toggles.
- Key symbols/config: `SSL_CTX/SSL_set/clear/get_options`, `SSL_get_secure_renegotiation_support`, large `SSL_OP_*` set.
- Dependencies: Version policy, renegotiation behavior, KTLS, ECH/GREASE, QUIC applicability constraints.
- Integration role: Central compatibility/security tuning plane across TLS/DTLS/QUIC features.
- Risks: Unsafe flags (`ALLOW_UNSAFE_LEGACY_RENEGOTIATION`, `TLS_ROLLBACK_BUG`, etc.) weaken security; some flags ignored by object type, causing false assumptions.
- Study notes: `SSL_OP_NO_*` version disables are deprecated in favor of min/max proto APIs; option type is `uint64_t` in OpenSSL 3.x.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_psk_client_callback.pod`
- Purpose: Configures client PSK callbacks for TLS 1.2- and TLS 1.3 (session-based).
- Key symbols/config: `SSL_psk_use_session_cb_func`, `SSL_psk_client_cb_func`, `SSL_CTX/SSL_set_psk_use_session_callback`, `...psk_client_callback`.
- Dependencies: `SSL_SESSION` fields (`master key`, cipher, protocol version), early data, digest compatibility.
- Integration role: Enables external PSK identity/session provisioning during handshake.
- Risks: Ownership transfer of returned `SSL_SESSION`; repeat callback invocation requires `up_ref`/dup to avoid UAF; wrong digest/cipher mismatch causes failure.
- Study notes: TLS 1.3 prefers use-session callback; TLS 1.2 callback fallback uses SHA-256 digest default.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_quiet_shutdown.pod`
- Purpose: Toggles whether `SSL_shutdown` sends proper `close_notify`.
- Key symbols/config: `SSL_CTX/SSL_set/get_quiet_shutdown`.
- Dependencies: Shutdown semantics, session close state bits.
- Integration role: Compatibility switch for peers/apps that do not perform full TLS close.
- Risks: Quiet mode violates TLS standard and can mask truncation/closure semantics.
- Study notes: Unsupported on QUIC objects (`SSL_set_quiet_shutdown` no-op there).

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_read_ahead.pod`
- Purpose: Controls aggressive prefetching of transport bytes into OpenSSL buffers.
- Key symbols/config: `SSL_CTX/SSL_set/get_read_ahead`, `SSL_CTX_get_default_read_ahead`.
- Dependencies: Nonblocking BIO behavior, `SSL_pending`, `SSL_MODE_AUTO_RETRY`.
- Integration role: Throughput/latency tuning, especially when pipelining or batched records exist.
- Risks: Can interfere with app-level transport reuse after TLS shutdown; DTLS behavior undefined per doc.
- Study notes: Doc has minor naming inconsistencies (`*_set_default_read_ahead` mention); intent is clear: context/connection read-ahead policy.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_record_padding_callback.pod`
- Purpose: Configures TLS 1.3 record padding policy via callback or block-size helpers.
- Key symbols/config: `SSL_CTX/SSL_set_record_padding_callback(_arg)`, `SSL_CTX/SSL_set_block_padding(_ex)`.
- Dependencies: TLS 1.3 write path, KTLS compatibility, record size limits.
- Integration role: Traffic analysis mitigation / size-shaping for outgoing records.
- Risks: Not constant-time padding decisions; incompatible with KTLS; QUIC not supported.
- Study notes: Custom callback overrides block-padding helpers until unset.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_security_level.pod`
- Purpose: Unified TLS security framework with numeric policy levels and callback override hooks.
- Key symbols/config: `SSL_CTX/SSL_set/get_security_level`, `...set/get_security_callback`, `...set/get0_security_ex_data`.
- Dependencies: Cipher selection, key sizes, protocol enablement, cert/signature checks.
- Integration role: High-level policy gate replacing many manual knobs.
- Risks: Higher levels can silently reject certs/params and break handshakes if return codes ignored.
- Study notes: Compile-time default typically level 2 unless overridden by `OPENSSL_TLS_SECURITY_LEVEL`.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_session_cache_mode.pod`
- Purpose: Controls internal/external session cache behavior.
- Key symbols/config: `SSL_CTX_set/get_session_cache_mode`, flags `SSL_SESS_CACHE_*`.
- Dependencies: Session ID context, external cache callbacks, timeout/flush behavior.
- Integration role: Governs resumption performance and cache topology.
- Risks: `NO_INTERNAL_*` misconfiguration can disable expected resumptions; client-side cache requires app choosing sessions via `SSL_set_session`.
- Study notes: Default mode is `SSL_SESS_CACHE_SERVER`.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_session_id_context.pod`
- Purpose: Names server-side session namespace for safe resumption/imported sessions.
- Key symbols/config: `SSL_CTX_set_session_id_context`, `SSL_set_session_id_context`, `SSL_MAX_SID_CTX_LENGTH`.
- Dependencies: Session serialization/import, server name/callback timing.
- Integration role: Prevents cross-context session reuse bugs across apps/virtual hosts.
- Risks: Setting too late in handshake (e.g., after session created) makes current session unusable for intended resumption scope.
- Study notes: Required especially when client cert auth is in use.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_session_ticket_cb.pod`
- Purpose: Server callbacks for attaching/reading appdata in session tickets and influencing ticket use/renewal.
- Key symbols/config: `SSL_CTX_set_session_ticket_cb`, `SSL_SESSION_set1/get0_ticket_appdata`, `SSL_TICKET_STATUS`, `SSL_TICKET_RETURN_*`.
- Dependencies: Ticket decrypt/generate pipeline, TLS version ticket semantics.
- Integration role: Custom ticket policy and metadata propagation across resumptions.
- Risks: Must branch on `status` before touching session; incorrect return codes can abort or disable resumption unexpectedly.
- Study notes: In TLS 1.3, callback may process multiple presented tickets in one handshake.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_split_send_fragment.pod`
- Purpose: Record fragmentation, (legacy) pipelining controls, read-buffer sizing, max-fragment-length extension.
- Key symbols/config: `SSL_CTX/SSL_set_max_send_fragment`, `...set_max_pipelines`, `...set_split_send_fragment`, `...set_default_read_buffer_len`, `...set_tlsext_max_fragment_length`.
- Dependencies: Read-ahead behavior, negotiated ciphers, legacy engine support.
- Integration role: Performance/memory tuning for record batching and fragmentation strategy.
- Risks: Pipelining unsupported in OpenSSL 4.0 (engines removed), so knobs may be mostly legacy/no-op in modern builds.
- Study notes: QUIC objects reject these APIs.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_srp_password.pod`
- Purpose: SRP configuration/control APIs (all deprecated).
- Key symbols/config: `SSL_CTX_set_srp_*`, `SSL_set_srp_server_param*`, `SSL_get_srp_*`.
- Dependencies: SRP verifier DB/tooling (`openssl-srp`, `SRP_*` APIs), TLS-SRP ciphers.
- Integration role: Legacy password-authenticated key exchange path for TLS.
- Risks: Deprecated since OpenSSL 3.0 with no replacement; long-term maintenance and compatibility risk.
- Study notes: Functions may be hidden via `OPENSSL_API_COMPAT`.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_ssl_version.pod`
- Purpose: Changes SSL/TLS method on existing `SSL_CTX`/`SSL`.
- Key symbols/config: `SSL_CTX_set_ssl_version`, `SSL_set_ssl_method`, getters.
- Dependencies: Method families from `SSL_CTX_new`, `SSL_clear` semantics.
- Integration role: Legacy reconfiguration hook; generally superseded by creating dedicated contexts.
- Risks: Unusual semantics and cipher reset on context; deprecated usage pattern; cannot cross QUIC/non-QUIC method classes.
- Study notes: Existing `SSL` instances mostly unaffected until reset paths.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_stateless_cookie_generate_cb.pod`
- Purpose: Sets stateless cookie callbacks for TLS 1.3 (`SSL_stateless`) and DTLS (`DTLSv1_listen`).
- Key symbols/config: `SSL_CTX_set_stateless_cookie_generate_cb`, `...verify_cb`, plus DTLS cookie callbacks.
- Dependencies: HRR cookie flow, HMAC/integrity checks (TLS1.3 done by OpenSSL; DTLS app-responsibility).
- Integration role: Anti-DoS/address-validation policy at handshake entry.
- Risks: For DTLS, app must verify cookie integrity correctly; weak design enables spoof/DoS.
- Study notes: Callback return 0 can intentionally abort handshake.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_timeout.pod`
- Purpose: Sets default timeout applied to newly created sessions.
- Key symbols/config: `SSL_CTX_set_timeout`, `SSL_CTX_get_timeout`.
- Dependencies: Session lifetime checks, cache flush, ticket lifetime hints.
- Integration role: Controls resumption validity window and ticket hints.
- Risks: Change is non-retroactive for existing sessions; large values in TLS 1.3 are capped for transmission by RFC limit.
- Study notes: Default currently 300s across supported protocols.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_tlsext_servername_callback.pod`
- Purpose: SNI server callback and client/server hostname getters/setter.
- Key symbols/config: `SSL_CTX_set_tlsext_servername_callback/_arg`, `SSL_get_servername(_type)`, `SSL_set_tlsext_host_name`.
- Dependencies: ClientHello callback ordering, ALPN callback ordering, resumption behavior differences TLS1.2 vs 1.3.
- Integration role: Virtual-host selection and per-name SSL context switching.
- Risks: Callback is late (after resumption decision), so some settings (e.g., session-id context) may be too late for current handshake.
- Study notes: Even with ClientHello callback, servername callback is still needed to acknowledge SNI.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_tlsext_status_cb.pod`
- Purpose: OCSP stapling APIs for request/response handling (single + TLS1.3 multi-stapling).
- Key symbols/config: `SSL_CTX_set/get_tlsext_status_cb/_arg/_type`, `SSL_set/get_tlsext_status_type`, `SSL_get/set_tlsext_status_ocsp_resp`, `...ocsp_resp_ex`.
- Dependencies: OCSP parsing (`d2i_OCSP_RESPONSE`), certificate chain ordering, handshake/resumption behavior.
- Integration role: Certificate status validation and stapled-status serving.
- Risks: Callback not invoked on resumed handshakes; chain order mismatches in multi-stapling can invalidate checks.
- Study notes: Client and server use same callback registration API but with different return semantics.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_tlsext_ticket_key_cb.pod`
- Purpose: Custom session-ticket crypto key management callbacks.
- Key symbols/config: `SSL_CTX_set_tlsext_ticket_key_evp_cb` (current), deprecated `..._ticket_key_cb`; callback `enc` mode and return codes `0/1/2/<0`.
- Dependencies: EVP cipher/MAC context setup, key rotation policy, RFC5077 ticket format.
- Integration role: Externalizes ticket encryption/HMAC keys and renewal logic.
- Risks: Ticket key compromise breaks FS guarantees for resumed sessions; weak key length downgrades effective security; callback bugs can disable resumption or cause handshake churn.
- Study notes: Prefer EVP/MAC callback variant; HMAC_CTX version deprecated since 3.0.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_tlsext_use_srtp.pod`
- Purpose: Configures DTLS-SRTP profile negotiation.
- Key symbols/config: `SSL_CTX/SSL_set_tlsext_use_srtp`, `SSL_get_srtp_profiles`, `SSL_get_selected_srtp_profile`.
- Dependencies: DTLS handshake extension, `SSL_export_keying_material`, RFC5764/5763 profile mapping.
- Integration role: Negotiates SRTP protection profile and derives media keys in DTLS-SRTP systems.
- Risks: Ignored on TLS connections; MKI unsupported; doc’s return convention is unusual (`0` success, `1` error).
- Study notes: QUIC objects reject SRTP configuration calls.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_tmp_dh_callback.pod`
- Purpose: Server ephemeral DH parameter configuration (`auto`, explicit params, deprecated callbacks).
- Key symbols/config: `SSL_CTX/SSL_set_dh_auto`, `SSL_CTX/SSL_set0_tmp_dh_pkey`, deprecated `*_tmp_dh*`.
- Dependencies: Security level, certificate key size, DH parameter objects.
- Integration role: Governs DHE group selection for forward secrecy.
- Risks: Manual/weak custom parameters are error-prone; deprecated callback path should be avoided.
- Study notes: Recommended path is built-in auto parameters.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_tmp_ecdh.pod`
- Purpose: Legacy ECDH temporary key APIs.
- Key symbols/config: `SSL_CTX/SSL_set_tmp_ecdh`, deprecated `SSL_CTX/SSL_set_ecdh_auto`.
- Dependencies: Group selection APIs (`SSL_CTX_set1_groups`/`SSL_set1_groups`).
- Integration role: Historical EC group configuration; superseded by modern groups API.
- Risks: Deprecated/no-effect APIs can give false confidence in runtime config.
- Study notes: Prefer group APIs directly.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_set_verify.pod`
- Purpose: Peer cert verification modes/callbacks, depth, post-handshake auth controls.
- Key symbols/config: `SSL_CTX/SSL_set_verify`, `SSL_CTX/SSL_set_verify_depth`, `SSL_verify_client_post_handshake`, `SSL_CTX/SSL_set_post_handshake_auth`, flags `SSL_VERIFY_*`.
- Dependencies: X509 store context, custom cert verify callbacks, TLS1.3 post-handshake behavior.
- Integration role: Core trust enforcement and client-auth policy.
- Risks: Callback returning 1 on failures can silently accept bad chains unless app checks `SSL_get_verify_result`; mode flag misuse in client mode has documented quirks.
- Study notes: Post-handshake auth unsupported for QUIC.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_use_certificate.pod`
- Purpose: Loads certs/keys/chains into `SSL_CTX` or per-`SSL`; includes combined load API.
- Key symbols/config: `SSL_CTX/SSL_use_certificate*`, `...use_PrivateKey*`, `...check_private_key`, `SSL_CTX/SSL_use_cert_and_key`.
- Dependencies: PEM/ASN1 parsing, password callbacks, chain APIs, signature algorithm negotiation.
- Integration role: Primary credential provisioning for TLS endpoints with multi-cert type support.
- Risks: Replacements occur per key type; ordering mistakes can mismatch key/cert; failure to validate return codes can leave endpoint unconfigured.
- Study notes: `SSL_CTX_use_certificate_chain_file` preferred over single-cert file for full chain behavior.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_use_psk_identity_hint.pod`
- Purpose: Server-side PSK identity hint and callback setup (TLS1.2 legacy + TLS1.3 session callback path).
- Key symbols/config: `SSL_CTX/SSL_use_psk_identity_hint`, `SSL_CTX/SSL_set_psk_server_callback`, `SSL_CTX/SSL_set_psk_find_session_callback`.
- Dependencies: TLS version path (1.2 vs 1.3), session objects for TLS1.3 PSK.
- Integration role: PSK authentication on server with optional certificate fallback.
- Risks: Identity-validity side channels still possible (timing), even with shared alert behavior; incorrect callback return length handling breaks handshake.
- Study notes: TLS1.3 prefers `psk_find_session` callback and supports early data only through that path.

### FILE: `sources/security/openssl/doc/man3/SSL_CTX_use_serverinfo.pod`
- Purpose: Loads static serverinfo extensions for response to empty ClientHello extensions.
- Key symbols/config: `SSL_CTX_use_serverinfo_ex`, `SSL_CTX_use_serverinfo`, `SSL_CTX_use_serverinfo_file`; formats `SSL_SERVERINFOV1|V2`.
- Dependencies: Custom extension contexts, certificate selection ordering.
- Integration role: Injects extension responses tied to cert/context without runtime callback logic.
- Risks: Serverinfo loads onto “last installed certificate” context; multi-cert deployments must load per certificate in correct order.
- Study notes: V2 adds explicit 4-byte context field; V1 uses default context mask.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_free.pod`
- Purpose: Session object lifecycle and reference counting primitives.
- Key symbols/config: `SSL_SESSION_new`, `SSL_SESSION_dup`, `SSL_SESSION_up_ref`, `SSL_SESSION_free`.
- Dependencies: Session cache ownership model, `SSL_get1_session`, serialization APIs.
- Integration role: Safe manual session management in apps with custom caching/persistence.
- Risks: Freeing unowned/non-upref’d sessions corrupts refcounts and can cause delayed crashes.
- Study notes: `dup` result is detached from source cache ownership.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_get0_cipher.pod`
- Purpose: Gets/sets ciphersuite associated with a session.
- Key symbols/config: `SSL_SESSION_get0_cipher`, `SSL_SESSION_set_cipher`.
- Dependencies: `SSL_CIPHER` objects, PSK session construction.
- Integration role: Needed for synthetic sessions (e.g., TLS1.3 PSK) and inspection.
- Risks: Setting incompatible cipher vs protocol/digest constraints will break resumption/PSK usage.
- Study notes: Getter returns internal pointer; caller must not free.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_get0_hostname.pod`
- Purpose: Gets/sets SNI and ALPN data bound to session.
- Key symbols/config: `SSL_SESSION_get0/set1_hostname`, `SSL_SESSION_get0/set1_alpn_selected`.
- Dependencies: SNI acknowledgment behavior, ALPN negotiation.
- Integration role: Session metadata persistence for resumption-affinity and protocol binding.
- Risks: Assuming SNI exists without server acknowledgment leads to incorrect routing assumptions.
- Study notes: Setters copy input; getters return internal memory.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_get0_id_context.pod`
- Purpose: Gets/sets session ID context on session objects.
- Key symbols/config: `SSL_SESSION_get0_id_context`, `SSL_SESSION_set1_id_context`.
- Dependencies: Server-side `SSL_CTX_set_session_id_context`, max length `SSL_MAX_SID_CTX_LENGTH`.
- Integration role: Enables explicit context tagging on imported/constructed sessions.
- Risks: Oversized context rejected; wrong context prevents resumption.
- Study notes: Getter returns internal pointer and optional length.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_get0_peer.pod`
- Purpose: Returns peer certificate associated with a session.
- Key symbols/config: `SSL_SESSION_get0_peer`.
- Dependencies: Session contents from full handshake.
- Integration role: Post-handshake/session-cache identity inspection.
- Risks: Returned `X509*` is non-owned unless caller increments refcount.
- Study notes: NULL means no peer cert captured.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_get_compress_id.pod`
- Purpose: Reads compression method ID negotiated for session.
- Key symbols/config: `SSL_SESSION_get_compress_id` (zlib ID 1 if enabled/used).
- Dependencies: Compression feature availability/security level/policy.
- Integration role: Legacy session introspection.
- Risks: Compression is generally disabled for security; nonzero is unusual and should be scrutinized.
- Study notes: Returns `0` when no compression negotiated.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_get_protocol_version.pod`
- Purpose: Gets/sets session protocol version.
- Key symbols/config: `SSL_SESSION_get_protocol_version`, `SSL_SESSION_set_protocol_version`.
- Dependencies: Version constants (`TLS1_2_VERSION`, `TLS1_3_VERSION`, etc.), PSK session construction.
- Integration role: Ensures synthetic/imported session matches expected protocol.
- Risks: Getter does not NULL-check session pointer per doc.
- Study notes: Setter is useful for session-based PSK setup.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_get_time.pod`
- Purpose: Gets/sets session creation time and timeout; introduces `time_t`-safe APIs.
- Key symbols/config: `SSL_SESSION_get/set_time_ex`, `SSL_SESSION_get/set_timeout`, deprecated long-based variants.
- Dependencies: Session expiration logic and context timeout defaults.
- Integration role: Fine-grained control over resumability window.
- Risks: Legacy long APIs are Y2038-unsafe on 32-bit; manipulating times can unintentionally extend stale sessions.
- Study notes: Deprecated aliases `SSL_get_time`/`SSL_set_time` map to session APIs.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_has_ticket.pod`
- Purpose: Ticket presence, lifetime hint, and raw ticket accessor.
- Key symbols/config: `SSL_SESSION_has_ticket`, `SSL_SESSION_get_ticket_lifetime_hint`, `SSL_SESSION_get0_ticket`.
- Dependencies: Session cache flush, ticket issuance path.
- Integration role: Distinguishes ticket-based resumption state and metadata.
- Risks: Raw ticket pointer lifetime is tied to session/connection/cache validity.
- Study notes: `get0_ticket` may become invalid after `SSL_CTX_flush_sessions()`.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_is_resumable.pod`
- Purpose: Boolean check if session is resumable.
- Key symbols/config: `SSL_SESSION_is_resumable`.
- Dependencies: Session attributes/policies that mark resumability.
- Integration role: Fast pre-check before attempting resumption.
- Risks: Non-resumable sessions silently trigger full handshake; app should handle fallback path.
- Study notes: Useful for cache filtering/telemetry.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_print.pod`
- Purpose: Human-readable session dump and NSS keylog-format print helper.
- Key symbols/config: `SSL_SESSION_print`, `SSL_SESSION_print_fp`, `SSL_SESSION_print_keylog`.
- Dependencies: BIO/FILE I/O.
- Integration role: Debugging/forensics output for session state.
- Risks: Keylog-format output can expose secrets; secure output handling required.
- Study notes: All functions return success/failure flags.

### FILE: `sources/security/openssl/doc/man3/SSL_SESSION_set1_id.pod`
- Purpose: Gets/sets session ID bytes.
- Key symbols/config: `SSL_SESSION_get_id`, `SSL_SESSION_set1_id`.
- Dependencies: Session ID max length `SSL_MAX_SSL_SESSION_ID_LENGTH`.
- Integration role: Session import/synthesis and low-level cache interoperability.
- Risks: Oversized IDs rejected; manual IDs must remain unique in server contexts.
- Study notes: Getter returns internal pointer + length, which can be zero.

### FILE: `sources/security/openssl/doc/man3/SSL_accept.pod`
- Purpose: Server-side handshake entrypoint.
- Key symbols/config: `SSL_accept`, error interpretation via `SSL_get_error`.
- Dependencies: Underlying BIO mode (blocking/nonblocking), retry loop.
- Integration role: Core accept-side TLS establishment.
- Risks: Nonblocking flow requires strict WANT_READ/WANT_WRITE handling; treating `<0` as fatal without checking error can break state machine.
- Study notes: BIO pair/buffering setups may require explicit data pumping between retries.

### FILE: `sources/security/openssl/doc/man3/SSL_accept_stream.pod`
- Purpose: Accepts incoming QUIC streams from a QUIC connection.
- Key symbols/config: `SSL_accept_stream`, `SSL_get_accept_stream_queue_len`, flags `NO_BLOCK`, `UNI`, `BIDI`.
- Dependencies: QUIC connection mode, incoming stream policy, default stream behavior.
- Integration role: QUIC server stream-accept primitive analogous to socket accept queue.
- Risks: `NULL` is ambiguous (empty queue vs terminated connection vs wrong object type); app must use `SSL_get_error`.
- Study notes: Calling it can inhibit future default stream creation if none existed.

### FILE: `sources/security/openssl/doc/man3/SSL_alert_type_string.pod`
- Purpose: Converts alert codes to short/long textual strings.
- Key symbols/config: `SSL_alert_type_string(_long)`, `SSL_alert_desc_string(_long)`.
- Dependencies: Alert values often sourced from info callback `ret/where`.
- Integration role: Logging/diagnostics readability for TLS alerts.
- Risks: Unknown values map to generic `"U"/"UK"`; app should not rely on exhaustive mapping.
- Study notes: Useful companion to `SSL_CTX_set_info_callback` traces.

### FILE: `sources/security/openssl/doc/man3/SSL_alloc_buffers.pod`
- Purpose: Manual allocation/freeing of SSL read/write buffers.
- Key symbols/config: `SSL_free_buffers`, `SSL_alloc_buffers`; relates to `SSL_MODE_RELEASE_BUFFERS`.
- Dependencies: Pending I/O state, memory allocation hooks, QUIC object type.
- Integration role: Memory-footprint tuning and preallocation control.
- Risks: `SSL_free_buffers` fails with pending data; QUIC behavior is special (`free` fails, `alloc` succeeds/no-op).
- Study notes: Buffers are auto-reallocated on next read/write if freed.

