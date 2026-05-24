# Research: sources/security/openssl/doc/man3/X509_ACERT_get0_holder_baseCertId.pod

Source group: `group-026997-cea4b5816d73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/doc/man3/SSL_set1_initial_peer_addr.pod`
- **Purpose:** Documents setting the initial UDP peer address for QUIC client connection establishment.
- **Key symbols/config:** `SSL_set1_initial_peer_addr(SSL*, const BIO_ADDR*)`; only for QUIC connection SSL objects, before first connect attempt.
- **Dependencies:** `BIO_ADDR`, datagram BIO behavior (`BIO_CTRL_DGRAM_GET_PEER`), QUIC connection lifecycle.
- **Integration role:** Lets applications override or supply bootstrap peer address when BIO auto-detection is insufficient.
- **Risks:** Calling on wrong SSL type/timing fails; address only affects initial establishment, not later migration destination.
- **Study notes:** Ownership is copy-in (`set1` semantics); caller can free input `BIO_ADDR` after call.

### `sources/security/openssl/doc/man3/SSL_set1_server_cert_type.pod`
- **Purpose:** RFC7250 certificate-type extension APIs (X.509 vs raw public key) on `SSL`/`SSL_CTX`.
- **Key symbols/config:** `SSL_set1_*_cert_type`, `SSL_CTX_set1_*`, `SSL_get0_*`, `TLSEXT_cert_type_x509`, `TLSEXT_cert_type_rpk`.
- **Dependencies:** TLS extension negotiation, optional DANE/RPK workflows (`SSL_add_expected_rpk`, verify result codes).
- **Integration role:** Enables mixed-mode cert-type negotiation and RPK-first preference ordering.
- **Risks:** Misordered or mismatched capabilities can break handshake/auth expectations; `get0` memory is non-owning.
- **Study notes:** `val=NULL,len=0` disables extension; default behavior is X.509 without sending extension.

### `sources/security/openssl/doc/man3/SSL_set_async_callback.pod`
- **Purpose:** Async callback hooks for SSL operations backed by async-capable providers.
- **Key symbols/config:** `SSL_CTX_set_async_callback`, `SSL_set_async_callback`, `SSL_get_async_status`, `SSL_MODE_ASYNC`.
- **Dependencies:** Provider async support, `ASYNC_WAIT_CTX` status model.
- **Integration role:** Bridges provider completion events back to app scheduler/event loop.
- **Risks:** Callback must be tiny/nonblocking (may run in interrupt/poll context); unsupported providers return `ASYNC_STATUS_UNSUPPORTED`.
- **Study notes:** Callback path is resume-notification only; app must reschedule and retry SSL operation.

### `sources/security/openssl/doc/man3/SSL_set_bio.pod`
- **Purpose:** Attach read/write BIOs to an `SSL` object with ownership transfer rules.
- **Key symbols/config:** `SSL_set0_rbio`, `SSL_set0_wbio`, `SSL_set_bio`, `BIO_up_ref`.
- **Dependencies:** BIO method capabilities (`read_ex/write_ex`, `ctrl`, `flush`), QUIC blocking-mode interplay.
- **Integration role:** Core transport abstraction binding for TLS/QUIC I/O.
- **Risks:** Complex refcount semantics in `SSL_set_bio`; accidental double-free/leak if same BIO refs mishandled.
- **Study notes:** Prefer explicit `set0_rbio` + `set0_wbio`; docs explicitly warn `SSL_set_bio` complexity.

### `sources/security/openssl/doc/man3/SSL_set_blocking_mode.pod`
- **Purpose:** QUIC-specific blocking/nonblocking control independent of BIO socket nonblocking flags.
- **Key symbols/config:** `SSL_set_blocking_mode`, `SSL_get_blocking_mode`.
- **Dependencies:** QUIC connection SSL object; BIO poll-descriptor support.
- **Integration role:** Defines whether QUIC `SSL_read`/`SSL_write` block or return immediately.
- **Risks:** Unsupported BIO disables blocking; not auto-restored when replacing BIO unless explicitly re-enabled.
- **Study notes:** In nonblocking QUIC, app must tick events (`SSL_handle_events`).

### `sources/security/openssl/doc/man3/SSL_set_connect_state.pod`
- **Purpose:** Force `SSL` object into client/server handshake mode and query role.
- **Key symbols/config:** `SSL_set_connect_state`, `SSL_set_accept_state`, `SSL_is_server`.
- **Dependencies:** Method selection (`SSL_CTX_new`, `SSL_set_ssl_method`), handshake entry APIs.
- **Integration role:** Required when using transparent handshake via read/write paths instead of `SSL_connect`/`SSL_accept`.
- **Risks:** Wrong mode leads to protocol flow mismatch.
- **Study notes:** `SSL_connect`/`SSL_accept` set mode automatically; manual setup needed for implicit negotiation paths.

### `sources/security/openssl/doc/man3/SSL_set_default_stream_mode.pod`
- **Purpose:** Configure QUIC connection default-stream auto behavior for legacy single-stream style APIs.
- **Key symbols/config:** `SSL_set_default_stream_mode`, `SSL_DEFAULT_STREAM_MODE_{AUTO_BIDI,AUTO_UNI,NONE}`.
- **Dependencies:** QUIC stream model, `SSL_read`/`SSL_write`, incoming stream policy.
- **Integration role:** Compatibility bridge for non-stream-aware apps; modern apps should use explicit stream APIs.
- **Risks:** First-read/first-write heuristic can bind an unexpected stream type; must call before default stream exists.
- **Study notes:** `NONE` is recommended for stream-aware designs (`SSL_new_stream` / `SSL_accept_stream`).

### `sources/security/openssl/doc/man3/SSL_set_fd.pod`
- **Purpose:** Convenience APIs to bind file descriptors to SSL via auto-created BIOs.
- **Key symbols/config:** `SSL_set_fd`, `SSL_set_rfd`, `SSL_set_wfd`.
- **Dependencies:** Socket BIO for TLS; datagram BIO for QUIC connection objects.
- **Integration role:** Simple setup path vs manual BIO construction.
- **Risks:** Replacing existing BIO frees prior channels; invalid on QUIC stream objects.
- **Study notes:** On Windows, `SOCKET`→`int` warning is documented as practically harmless.

### `sources/security/openssl/doc/man3/SSL_set_incoming_stream_policy.pod`
- **Purpose:** Control whether peer-initiated QUIC streams are accepted or auto-rejected.
- **Key symbols/config:** `SSL_set_incoming_stream_policy`, `SSL_INCOMING_STREAM_POLICY_{AUTO,ACCEPT,REJECT}`.
- **Dependencies:** QUIC stream control frames (`STOP_SENDING`, `RESET_STREAM`), default stream mode.
- **Integration role:** Protects legacy single-stream apps from unexpected incoming streams.
- **Risks:** Wrong policy can drop required protocol streams or expose app to unhandled streams.
- **Study notes:** `AUTO` behavior pivots on default stream mode (`AUTO_*` => reject, `NONE` => accept).

### `sources/security/openssl/doc/man3/SSL_set_quic_tls_cbs.pod`
- **Purpose:** Integrate OpenSSL TLS handshake logic with third-party QUIC record/crypto transport.
- **Key symbols/config:** `SSL_set_quic_tls_cbs`, dispatch callbacks (`CRYPTO_SEND/RECV_RCD/RELEASE_RCD/YIELD_SECRET/GOT_TRANSPORT_PARAMS/ALERT`), `SSL_set_quic_tls_transport_params`, `SSL_set_quic_tls_early_data_enabled`.
- **Dependencies:** TLS 1.3 only, OSSL dispatch tables, QUIC crypto levels.
- **Integration role:** Adapter layer for non-OpenSSL QUIC stack using OpenSSL TLS state machine.
- **Risks:** Callback contract mistakes are fatal; buffer lifetime/consumed counts/protection-level synchronization are critical.
- **Study notes:** Calling this disables middlebox compat option and enforces minimum TLS1.3.

### `sources/security/openssl/doc/man3/SSL_set_retry_verify.pod`
- **Purpose:** Signal deferred/retry certificate verification from client verify callback.
- **Key symbols/config:** `SSL_set_retry_verify`, paired with `SSL_want_retry_verify`.
- **Dependencies:** `SSL_CTX_set_cert_verify_callback` custom verification flow.
- **Integration role:** Lets app suspend handshake for out-of-band trust material retrieval.
- **Risks:** Behavior undefined outside client cert-verify callback.
- **Study notes:** Replaces old negative-return callback behavior (3.0.2 change).

### `sources/security/openssl/doc/man3/SSL_set_session.pod`
- **Purpose:** Preload a session for client-side resumption attempts.
- **Key symbols/config:** `SSL_set_session`, `SSL_session_reused`.
- **Dependencies:** `SSL_SESSION` refcounting/cache semantics, shutdown state impacts.
- **Integration role:** Explicit client resumption control.
- **Risks:** Reusing one `SSL_SESSION` across different `SSL_CTX` is disallowed due to internal cache links.
- **Study notes:** Existing session on SSL is freed/replaced; “open” old session may be marked bad and evicted.

### `sources/security/openssl/doc/man3/SSL_set_session_secret_cb.pod`
- **Purpose:** EAP-FAST-specific hooks for externally supplied master secret and ticket extension handling.
- **Key symbols/config:** `SSL_set_session_secret_cb`, `SSL_set_session_ticket_ext`, `SSL_set_session_ticket_ext_cb`.
- **Dependencies:** RFC4851 behavior; TLS state machine modifications.
- **Integration role:** Specialized enterprise auth integration, not general TLS usage.
- **Risks:** Misuse outside EAP-FAST can break TLS semantics; callback failure aborts handshake.
- **Study notes:** Client and server callback semantics differ (`peer_ciphers` availability, cipher selection effects).

### `sources/security/openssl/doc/man3/SSL_set_shutdown.pod`
- **Purpose:** Get/set SSL shutdown state bitmask.
- **Key symbols/config:** `SSL_set_shutdown`, `SSL_get_shutdown`, bits `SSL_SENT_SHUTDOWN`/`SSL_RECEIVED_SHUTDOWN`.
- **Dependencies:** Session reuse and closure correctness logic.
- **Integration role:** Low-level control/inspection of closure status.
- **Risks:** Forcing state without protocol close alert can cause non-compliant closure assumptions.
- **Study notes:** Not supported for QUIC via setter; getter has QUIC-specific interpretation mapping to `CONNECTION_CLOSE`.

### `sources/security/openssl/doc/man3/SSL_set_verify_result.pod`
- **Purpose:** Override per-connection certificate verification result code.
- **Key symbols/config:** `SSL_set_verify_result`, `openssl-verify(1)` error codes.
- **Dependencies:** Verification result reporting path (`SSL_get_verify_result`).
- **Integration role:** Allows app-policy override after verification.
- **Risks:** Override is not persisted into session; resumed sessions can show original result again.
- **Study notes:** No return value; caller must manage correctness.

### `sources/security/openssl/doc/man3/SSL_shutdown.pod`
- **Purpose:** Unified shutdown semantics for TLS/DTLS and QUIC; includes extended QUIC controls.
- **Key symbols/config:** `SSL_shutdown`, `SSL_shutdown_ex`, flags (`RAPID`, `NO_STREAM_FLUSH`, `WAIT_PEER`, `NO_BLOCK`), `SSL_SHUTDOWN_EX_ARGS`.
- **Dependencies:** `SSL_read`/`SSL_get_error`, close-notify for TLS, `CONNECTION_CLOSE` for QUIC.
- **Integration role:** Safe termination, session reuse eligibility, QUIC data-drain guarantees.
- **Risks:** Misinterpreting return `0` as error; not draining pending reads can make full TLS shutdown fail; premature QUIC free can lose data.
- **Study notes:** For TLS, preferred completion path is read-to-EOF (`SSL_ERROR_ZERO_RETURN`) before final shutdown confirmation.

### `sources/security/openssl/doc/man3/SSL_state_string.pod`
- **Purpose:** Textual inspection of SSL internal state (short and long forms).
- **Key symbols/config:** `SSL_state_string`, `SSL_state_string_long`.
- **Dependencies:** Handshake state machine; often paired with info callback.
- **Integration role:** Diagnostics, especially in nonblocking handshake loops.
- **Risks:** State strings are operational hints, not robust program logic API.
- **Study notes:** Most useful during handshake transitions (`WANT_READ/WANT_WRITE` scenarios).

### `sources/security/openssl/doc/man3/SSL_stream_conclude.pod`
- **Purpose:** Gracefully end QUIC stream send side (FIN).
- **Key symbols/config:** `SSL_stream_conclude`.
- **Dependencies:** QUIC stream or QUIC connection with default stream.
- **Integration role:** Half-close semantics for stream protocols.
- **Risks:** Unsupported on non-stream objects; subsequent writes fail by design.
- **Study notes:** Idempotent after first success; receive side remains usable.

### `sources/security/openssl/doc/man3/SSL_stream_reset.pod`
- **Purpose:** Abort QUIC stream send side with application error code.
- **Key symbols/config:** `SSL_stream_reset`, `SSL_STREAM_RESET_ARGS.quic_error_code`.
- **Dependencies:** QUIC `RESET_STREAM`; stream direction constraints.
- **Integration role:** Non-normal termination path when queued data no longer matters.
- **Risks:** Delivery of previously written data is not guaranteed; illegal on peer-initiated unidirectional stream send side.
- **Study notes:** First successful call fixes error code; later calls are ignored-success.

### `sources/security/openssl/doc/man3/SSL_want.pod`
- **Purpose:** Inspect nonblocking-operation “want” state (`READ/WRITE/ASYNC/...`).
- **Key symbols/config:** `SSL_want`, helper predicates, states like `SSL_RETRY_VERIFY`, `SSL_ASYNC_PAUSED`.
- **Dependencies:** Internal SSL state flags; correspondence with `SSL_get_error`.
- **Integration role:** Event loop steering under normal nonblocking flow.
- **Risks:** Not an error-handling API; use `SSL_get_error` for failures.
- **Study notes:** For QUIC, this reflects TLS handshake-layer needs only.

### `sources/security/openssl/doc/man3/SSL_write.pod`
- **Purpose:** Write APIs for TLS/QUIC including extended flags and sendfile path.
- **Key symbols/config:** `SSL_write_ex2`, `SSL_write_ex`, `SSL_write`, `SSL_sendfile`, `SSL_WRITE_FLAG_CONCLUDE`.
- **Dependencies:** BIO blocking mode, handshake renegotiation/path, KTLS availability for `SSL_sendfile`.
- **Integration role:** Primary outbound data path; QUIC I/O also drives event processing.
- **Risks:** On `WANT_READ/WRITE`, retry must use same args/data; partial-write mode changes invariants; invalid flag use fails.
- **Study notes:** `SSL_WRITE_FLAG_CONCLUDE` combines write+FIN efficiently for QUIC streams.

### `sources/security/openssl/doc/man3/TS_RESP_CTX_new.pod`
- **Purpose:** Create/free timestamp response-generation context.
- **Key symbols/config:** `TS_RESP_CTX_new_ex`, `TS_RESP_CTX_new`, `TS_RESP_CTX_free`.
- **Dependencies:** Provider fetch context via `OSSL_LIB_CTX` and `propq`.
- **Integration role:** Entry point for TSA response pipeline setup.
- **Risks:** Null returns on alloc failure; mismatched libctx/propq can select unintended providers.
- **Study notes:** `_new` defaults to NULL libctx/propq; `_new_ex` is explicit provider-selection variant.

### `sources/security/openssl/doc/man3/TS_VERIFY_CTX.pod`
- **Purpose:** Manage verification context for RFC3161 timestamp responses.
- **Key symbols/config:** `TS_VERIFY_CTX_*`, `set0_*` ownership-taking APIs, deprecated legacy setters.
- **Dependencies:** `BIO`, `X509_STORE`, cert chain stack, TSP verify routines.
- **Integration role:** Collects message imprint/data/store/certs/flags for TST verification.
- **Risks:** Mixed use of deprecated setters vs set0 semantics can cause ownership confusion.
- **Study notes:** 3.4 deprecates non-`set0` setters; misspelled compatibility API retained but deprecated.

### `sources/security/openssl/doc/man3/UI_STRING.pod`
- **Purpose:** Introspection and result-setting helpers for UI prompt elements.
- **Key symbols/config:** `UI_STRING` type/classification (`UIT_PROMPT/VERIFY/BOOLEAN/INFO/ERROR`), `UI_set_result_ex`.
- **Dependencies:** UI framework and UI methods.
- **Integration role:** Method implementations consume these objects during prompt flow.
- **Risks:** Misusing getters for wrong string type returns NULL/-1; result length bounds enforced.
- **Study notes:** `UI_set_result` is NUL-terminated convenience wrapper over `_ex`.

### `sources/security/openssl/doc/man3/UI_UTIL_read_pw.pod`
- **Purpose:** Password prompt convenience APIs and PEM-callback wrapper.
- **Key symbols/config:** `UI_UTIL_read_pw_string`, `UI_UTIL_read_pw`, `UI_UTIL_wrap_read_pem_callback`.
- **Dependencies:** Default `UI_METHOD`; PEM password callback conventions.
- **Integration role:** Common passphrase acquisition bridge.
- **Risks:** Encoding behavior depends on callback/method; wrapped method must be destroyed when done.
- **Study notes:** Returns `0` on success, negative on error (unlike many OpenSSL APIs).

### `sources/security/openssl/doc/man3/UI_create_method.pod`
- **Purpose:** Build custom UI methods (open/write/flush/read/close pipeline).
- **Key symbols/config:** `UI_create_method`, `UI_method_set_*`, `UI_method_get_*`.
- **Dependencies:** `UI_process` orchestration, optional ex_data and user-data duplicator hooks.
- **Integration role:** Pluggable UX backend for OpenSSL prompts.
- **Risks:** Incorrect callback return contract (`0/1/-1`) or stage assumptions break UI processing.
- **Study notes:** Writer/reader responsibilities are method-dependent (TTY vs dialog style).

### `sources/security/openssl/doc/man3/UI_new.pod`
- **Purpose:** High-level UI context lifecycle and prompt composition APIs.
- **Key symbols/config:** `UI_new`, `UI_new_method`, `UI_add_*`, `UI_process`, `UI_set_default_method`.
- **Dependencies:** `UI_METHOD`, `UI_STRING`, locale/Windows codepage behavior.
- **Integration role:** Main app-facing user-interaction abstraction inside crypto workflows.
- **Risks:** Default method changes are not thread-safe; incorrect min/max sizes and flags lead to prompt failures.
- **Study notes:** `UI_process` status codes: `0` success, negatives for errors/out-of-band cancel.

### `sources/security/openssl/doc/man3/X509V3_EXT_print.pod`
- **Purpose:** Pretty-print X.509 extension values with fallback strategies.
- **Key symbols/config:** `X509V3_EXT_print`, flags `X509V3_EXT_{DEFAULT,PARSE_UNKNOWN,DUMP_UNKNOWN,ERROR_UNKNOWN}`.
- **Dependencies:** Extension parsers, `ASN1_parse_dump`, `BIO_dump_indent`.
- **Integration role:** Diagnostics/debug/CLI display of extension content.
- **Risks:** Default mode fails on unknown/unparsable extension unless permissive flag set.
- **Study notes:** Choose fallback mode based on strictness vs observability needs.

### `sources/security/openssl/doc/man3/X509V3_get_d2i.pod`
- **Purpose:** Generic extension decode/encode add/get APIs across cert/CRL/revoked/ACERT.
- **Key symbols/config:** `X509V3_get_d2i`, `X509V3_add1_i2d`, object-specific wrappers, `X509V3_ADD_*` flags.
- **Dependencies:** `STACK_OF(X509_EXTENSION)`, NIDs, extension-specific ASN.1 structures.
- **Integration role:** Canonical extension manipulation layer.
- **Risks:** Ambiguous NULL returns require checking `*crit`; flag misuse can unintentionally replace/delete.
- **Study notes:** Most extensions should be unique; `idx` usually NULL.

### `sources/security/openssl/doc/man3/X509V3_set_ctx.pod`
- **Purpose:** Populate extension-generation context and optional issuer key fallback.
- **Key symbols/config:** `X509V3_set_ctx`, `X509V3_set_issuer_pkey`, flags `X509V3_CTX_TEST`, `X509V3_CTX_REPLACE`.
- **Dependencies:** Subject/issuer/CSR/CRL objects; AKID/SKID generation logic.
- **Integration role:** Shared context for config-driven extension creation.
- **Risks:** Self-issued/self-signed scenarios need explicit issuer pkey fallback for AKID correctness.
- **Study notes:** `CTX_TEST` old macro deprecated; use `X509V3_CTX_TEST`.

### `sources/security/openssl/doc/man3/X509_ACERT_add1_attr.pod`
- **Purpose:** Add/delete attribute entries in `X509_ACERT`.
- **Key symbols/config:** `X509_ACERT_add1_attr*`, `X509_ACERT_delete_attr`.
- **Dependencies:** `X509_ATTRIBUTE`, ASN.1 object/type/value inputs.
- **Integration role:** Attribute certificate content construction.
- **Risks:** ASN.1 type/value mismatch or bad OID mapping causes failures.
- **Study notes:** API family introduced in 3.4.

### `sources/security/openssl/doc/man3/X509_ACERT_add_attr_nconf.pod`
- **Purpose:** Populate ACERT attributes from OpenSSL config section.
- **Key symbols/config:** `X509_ACERT_add_attr_nconf`, `ASN1:` value prefix for structured encodings.
- **Dependencies:** `CONF`, `ASN1_generate_nconf` syntax.
- **Integration role:** Declarative ACERT attribute provisioning.
- **Risks:** Config syntax/section errors fail entire addition.
- **Study notes:** Useful for complex attribute ASN.1 without manual builder code.

### `sources/security/openssl/doc/man3/X509_ACERT_get0_holder_baseCertId.pod`
- **Purpose:** Get/set ACERT holder identity variants and helper structures.
- **Key symbols/config:** `X509_ACERT_set0_holder_*`, `OSSL_ISSUER_SERIAL_*`, `OSSL_OBJECT_DIGEST_INFO_*`.
- **Dependencies:** `GENERAL_NAMES`, issuer/serial structures, digest algorithm descriptors.
- **Integration role:** Encodes holder binding semantics in attribute certificates.
- **Risks:** Multiple holder identity forms can conflict; app must resolve policy.
- **Study notes:** `set0` transfers ownership; `get0` returns internal non-owning pointers.

### `sources/security/openssl/doc/man3/X509_ACERT_get_attr.pod`
- **Purpose:** Enumerate/find individual ACERT attributes.
- **Key symbols/config:** `X509_ACERT_get_attr`, `_by_NID`, `_by_OBJ`, `_count`.
- **Dependencies:** Attribute list internals, OID/NID mapping.
- **Integration role:** Read path for ACERT attribute processing/validation.
- **Risks:** Invalid NID returns `-2`; caller must distinguish from not-found `-1`.
- **Study notes:** Text has minor naming inconsistency (`get0_attr` vs declared symbol), worth cross-checking headers.

### `sources/security/openssl/doc/man3/X509_ACERT_print_ex.pod`
- **Purpose:** Human-readable ACERT printer with selectable field masks/format flags.
- **Key symbols/config:** `X509_ACERT_print_ex`, `X509_ACERT_print`, `nmflags`, `cflag` (`X509_FLAG_*` family).
- **Dependencies:** `X509_NAME_print_ex`, ASN.1 time/signature printers.
- **Integration role:** Debugging, auditing, CLI/report output.
- **Risks:** Incomplete output if flags suppress sections; text shows formatting typos in bullets (doc quality caveat).
- **Study notes:** `X509_ACERT_print` is compat wrapper (`XN_FLAG_COMPAT` + `X509_FLAG_COMPAT`).

### `sources/security/openssl/doc/man3/X509_ALGOR_dup.pod`
- **Purpose:** AlgorithmIdentifier creation/copy/compare/get-set APIs.
- **Key symbols/config:** `X509_ALGOR_set0/get0`, `X509_ALGOR_set_md`, `X509_ALGOR_cmp`, `X509_ALGOR_copy`.
- **Dependencies:** ASN.1 object/type/value ownership rules, digest metadata.
- **Integration role:** Shared primitive in signatures, keys, cert structures.
- **Risks:** `set0` transfers ownership; freeing inputs after success is invalid.
- **Study notes:** `X509_ALGOR_set_md` return value behavior changed in OpenSSL 4.0.

### `sources/security/openssl/doc/man3/X509_ATTRIBUTE.pod`
- **Purpose:** Full utility surface for generic ASN.1 `Attribute` objects/lists.
- **Key symbols/config:** `X509at_*`, `X509_ATTRIBUTE_*`, create/add/get/delete helpers.
- **Dependencies:** `ASN1_OBJECT`, `ASN1_TYPE`, string-type handling (`MBSTRING_*`), object tables.
- **Integration role:** Shared attribute machinery for CSR, CMS, PKCS, cert-related objects.
- **Risks:** Duplicate attribute type restrictions; type mismatch in getters; ownership and list-init assumptions.
- **Study notes:** Prefer MBSTRING paths for standards-aware type/length validation.

### `sources/security/openssl/doc/man3/X509_CRL_get0_by_serial.pod`
- **Purpose:** Query and manipulate CRL revoked entries.
- **Key symbols/config:** `X509_CRL_get0_by_serial/by_cert`, `X509_CRL_add0_revoked`, `X509_CRL_sort`.
- **Dependencies:** `X509_REVOKED`, serial/time ASN.1 structures.
- **Integration role:** CRL construction and revocation checks.
- **Risks:** `add0` transfers ownership; returned pointers from `get0` APIs are internal.
- **Study notes:** Return `2` indicates `removeFromCRL` reason special case.

### `sources/security/openssl/doc/man3/X509_EXTENSION_set_object.pod`
- **Purpose:** Low-level raw extension field set/get/construct helpers.
- **Key symbols/config:** `X509_EXTENSION_set_object`, `_set_critical`, `_set_data`, `_create_by_*`, getters.
- **Dependencies:** ASN.1 object/octet string and extension encoding conventions.
- **Integration role:** Primitive manipulation under higher-level extension encode/decode APIs.
- **Risks:** Easy to create syntactically valid but semantically wrong extension payloads if bypassing i2d/d2i helpers.
- **Study notes:** Docs recommend using `X509_add1_ext_i2d` / `X509_get_ext_d2i` for most apps.

### `sources/security/openssl/doc/man3/X509_LOOKUP.pod`
- **Purpose:** Runtime lookup context API for cert/CRL retrieval via pluggable methods.
- **Key symbols/config:** `X509_LOOKUP_*`, `_ctrl_ex`, `_load_file/_add_dir/_add_store`, `_by_subject*`.
- **Dependencies:** `X509_LOOKUP_METHOD`, `X509_STORE`, libctx/propq for provider fetch.
- **Integration role:** Dispatch layer between verification engine and lookup backends.
- **Risks:** Method capability variance; macro wrappers hide control-command coupling.
- **Study notes:** `_ex` variants enable provider-context-aware loading and lookup.

### `sources/security/openssl/doc/man3/X509_LOOKUP_hash_dir.pod`
- **Purpose:** Built-in lookup methods (`file`, `hash_dir`, `store`) and loader helpers.
- **Key symbols/config:** `X509_LOOKUP_hash_dir/file/store`, `X509_load_cert*_file*_ex`.
- **Dependencies:** `X509_STORE`, PEM/DER parsing, hashed-name conventions, OSSL_STORE URIs.
- **Integration role:** Default trust material loading/caching mechanisms.
- **Risks:** Hash-dir naming/sequence gaps break discovery; old/new hash algorithm compatibility concerns.
- **Study notes:** `hash_dir` is on-demand cached; `file` preloads all; `store` delegates caching to loader.

### `sources/security/openssl/doc/man3/X509_LOOKUP_meth_new.pod`
- **Purpose:** Construct custom lookup method implementations.
- **Key symbols/config:** `X509_LOOKUP_meth_set_*` callbacks, `X509_OBJECT_set1_X509/_CRL`.
- **Dependencies:** `X509_LOOKUP`, `X509_STORE`, reference-count contracts.
- **Integration role:** Extensibility point for bespoke trust/cert retrieval backends.
- **Risks:** Incorrect refcounting is a major hazard (double increment expectations explicitly documented).
- **Study notes:** Method object is shared across many lookup instances; keep per-instance state in method data.

### `sources/security/openssl/doc/man3/X509_NAME_ENTRY_get_object.pod`
- **Purpose:** Field-level get/set/create utilities for `X509_NAME_ENTRY`.
- **Key symbols/config:** `X509_NAME_ENTRY_get_object/get_data`, setters, `create_by_{txt,NID,OBJ}`.
- **Dependencies:** ASN.1 object/string typing.
- **Integration role:** Building blocks beneath higher-level `X509_NAME_*` APIs.
- **Risks:** Manual entry manipulation prone to incorrect type/encoding usage.
- **Study notes:** Usually better to use `X509_NAME_add_entry_*` APIs directly.

### `sources/security/openssl/doc/man3/X509_NAME_add_entry_by_txt.pod`
- **Purpose:** Add/delete RDN entries in `X509_NAME`.
- **Key symbols/config:** `X509_NAME_add_entry_by_*`, `X509_NAME_add_entry`, `X509_NAME_delete_entry`.
- **Dependencies:** ASN.1 string type handling, OID resolution.
- **Integration role:** Common DN assembly routine for cert/CSR generation.
- **Risks:** Misusing `loc`/`set` can create unintended multi-valued RDN structure.
- **Study notes:** Prefer `MBSTRING_*` types for standards-compliant checks.

### `sources/security/openssl/doc/man3/X509_NAME_get0_der.pod`
- **Purpose:** Access internal DER encoding bytes of `X509_NAME`.
- **Key symbols/config:** `X509_NAME_get0_der`.
- **Dependencies:** Internal cached encoding state.
- **Integration role:** Zero-copy interop/hashing/comparison workflows needing raw DER.
- **Risks:** Returned pointer is internal; lifetime tied to source object state.
- **Study notes:** Useful when caller must avoid extra serialization copy.

### `sources/security/openssl/doc/man3/X509_NAME_get_index_by_NID.pod`
- **Purpose:** Enumerate and search `X509_NAME` entries.
- **Key symbols/config:** `X509_NAME_get_index_by_{NID,OBJ}`, `X509_NAME_get_entry`, deprecated text getters.
- **Dependencies:** OID/NID mapping and `X509_NAME_ENTRY` utilities.
- **Integration role:** Structured DN inspection without lossy string conversion.
- **Risks:** Deprecated text getters are lossy/confusing for multibyte encodings.
- **Study notes:** Handle `-2` from `_by_NID` as invalid NID, not just not-found.

### `sources/security/openssl/doc/man3/X509_NAME_print_ex.pod`
- **Purpose:** Configurable human-readable DN printing.
- **Key symbols/config:** `X509_NAME_print_ex`, `_fp`, legacy `oneline/print`, flag families `XN_FLAG_*`, `ASN1_STRFLGS_*`.
- **Dependencies:** ASN.1 string formatting routines.
- **Integration role:** Display/logging/interoperability output formatting.
- **Risks:** Legacy printers are non-standard/quirky; wrong flags can produce ambiguous output.
- **Study notes:** `XN_FLAG_RFC2253`/`ONELINE`/`MULTILINE` are practical presets.

### `sources/security/openssl/doc/man3/X509_PUBKEY_new.pod`
- **Purpose:** Manage SubjectPublicKeyInfo objects and SPKI encode/decode pathways.
- **Key symbols/config:** `X509_PUBKEY_new_ex`, `X509_PUBKEY_set/get`, `d2i/i2d_PUBKEY*`, `set0_param/get0_param`, `X509_PUBKEY_eq`.
- **Dependencies:** `EVP_PKEY`, provider fetch (`libctx/propq`), ASN.1 algorithm identifiers.
- **Integration role:** Core SPKI conversion layer used by cert/CSR key extraction.
- **Risks:** `set0_*` ownership transfer; `_get0` returns borrowed pointer vs `_get` refcounted copy.
- **Study notes:** `_ex` decode variants enable provider-aware decoding.

### `sources/security/openssl/doc/man3/X509_REQ_get_attr.pod`
- **Purpose:** CSR attribute enumeration and mutation via `X509_ATTRIBUTE`.
- **Key symbols/config:** `X509_REQ_get_attr_*`, `X509_REQ_add1_attr*`, `X509_REQ_delete_attr`.
- **Dependencies:** CSR ASN.1 attribute set and generic attribute helpers.
- **Integration role:** Handle challengePassword, extension request attrs, custom CSR metadata.
- **Risks:** Duplicate-object constraints and type issues mirror generic attribute pitfalls.
- **Study notes:** Mutations mark request encoding dirty internally (important for resign/re-encode).

### `sources/security/openssl/doc/man3/X509_REQ_get_extensions.pod`
- **Purpose:** Read/add CSR extension-request attribute content.
- **Key symbols/config:** `X509_REQ_get_extensions`, `X509_REQ_add_extensions(_nid)`.
- **Dependencies:** CSR attributes, extension stacks.
- **Integration role:** CSR-driven extension transfer (e.g., SAN) into issuance workflows.
- **Risks:** Multiple calls merge/replace-by-OID behavior can surprise if caller assumes append-only.
- **Study notes:** Default NID is `NID_ext_req`; empty/null list is a no-op.

### `sources/security/openssl/doc/man3/X509_SIG_get0.pod`
- **Purpose:** Access `DigestInfo` algorithm+digest fields.
- **Key symbols/config:** `X509_SIG_get0`, `X509_SIG_getm`.
- **Dependencies:** `X509_ALGOR`, `ASN1_OCTET_STRING`.
- **Integration role:** Low-level signature/digest structure inspection or in-place init.
- **Risks:** `getm` exposes mutable internals; use carefully to preserve ASN.1 consistency.
- **Study notes:** Getter-only APIs; no ownership transfer.

### `sources/security/openssl/doc/man3/X509_STORE_CTX_get_by_subject.pod`
- **Purpose:** Lookup cert/CRL by subject within a verification store context.
- **Key symbols/config:** `X509_STORE_CTX_get_by_subject`, `_get_obj_by_subject`.
- **Dependencies:** `X509_STORE_CTX`, lookup backends, object refcounting.
- **Integration role:** Verification-time object retrieval helper.
- **Risks:** Store lifetime must outlive concurrent lookups; thread-safe use still requires lifecycle discipline.
- **Study notes:** `get_by_subject` can populate caller-owned `X509_OBJECT` with incremented refs.

### `sources/security/openssl/doc/man3/X509_STORE_CTX_get_error.pod`
- **Purpose:** Query/set verification error status, depth, current cert/CRL, and map errors to strings.
- **Key symbols/config:** `X509_STORE_CTX_get_error/set_error`, depth/current setters/getters, `X509_verify_cert_error_string`.
- **Dependencies:** X.509 chain verification (`X509_verify_cert`), callback flows.
- **Integration role:** Central diagnostics/control surface for cert validation outcomes.
- **Risks:** Callback may override/waive errors; applications must not assume `X509_V_OK` solely from callback behavior.
- **Study notes:** Error-code catalog is comprehensive and essential for policy-specific handling/logging.

