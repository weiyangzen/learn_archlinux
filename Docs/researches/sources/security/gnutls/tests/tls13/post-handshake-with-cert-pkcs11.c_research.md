# Research: sources/security/gnutls/tests/tls13/post-handshake-with-cert-pkcs11.c

Source group: `group-026742-696eeed307b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/tls13/anti_replay.c`
- **Purpose:** Unit-style test for TLS 1.3 early-data anti-replay freshness + duplicate detection logic.
- **Important symbols/config:** `MAX_CLIENT_HELLO_RECORDED`, in-memory DB (`storage_add`), `_gnutls_anti_replay_check`, configurable replay window (`gnutls_anti_replay_set_window`), virtual time (`virt_time_init`, `virt_sec_sleep`).
- **Dependencies:** Internal anti-replay API (`../../lib/tls13/anti_replay.h`), test utils, virtual time helpers.
- **Integration role:** Validates core replay gate behavior independent of network handshake path.
- **Risks:** Fixed storage cap can force `GNUTLS_E_DB_ERROR`; test depends on exact error codes and timing assumptions.
- **Study notes:** Good reference for expected outcomes of freshness checks and duplicate-key handling.

### `sources/security/gnutls/tests/tls13/change_cipher_spec.c`
- **Purpose:** Verifies TLS 1.3 ChangeCipherSpec compatibility behavior (ignored in handshake flow) and unexpected CCS handling after handshake.
- **Important symbols/config:** `hsk_callback`, `cli_hsk_callback`, raw CCS record bytes `\x14\x03\x03\x00\x01\x01`, `GNUTLS_POST_HANDSHAKE_AUTH`.
- **Dependencies:** Fork/socketpair harness, cert test material, handshake hooks.
- **Integration role:** Guards interop with middlebox-compat CCS semantics and strict post-handshake packet validation.
- **Risks:** Uses raw `send()` of TLS records; brittle if record framing expectations change.
- **Study notes:** Two-phase run: inject CCS from server path and verify CCS hook observation path.

### `sources/security/gnutls/tests/tls13/compress-cert-cli.c`
- **Purpose:** End-to-end test of TLS 1.3 certificate compression negotiation and use, including extension presence and message type checks.
- **Important symbols/config:** `gnutls_compress_certificate_set_methods`, handshake hook parser for `CERTIFICATE_REQUEST`, flags in `handshake_cb_data_st`.
- **Dependencies:** Requires zlib+brotli+zstd build features; eagain transport harness.
- **Integration role:** Confirms both peers advertise/consume `compress_certificate` and send `CompressedCertificate` instead of `Certificate`.
- **Risks:** Manual parsing with `SKIP8`/raw offsets; hook logic assumes message shape.
- **Study notes:** Useful example of `gnutls_ext_raw_parse` in test-side handshake inspection.

### `sources/security/gnutls/tests/tls13/compress-cert-conf.c`
- **Purpose:** Positive negotiation test focused on compressed-certificate packet observation and algorithm ID matching.
- **Important symbols/config:** `PRIO`, pre-hook on `GNUTLS_HANDSHAKE_COMPRESSED_CERTIFICATE_PKT`, `client_ok/server_ok` on algo ID bytes.
- **Dependencies:** cert credentials on both sides, socketpair/fork harness.
- **Integration role:** Verifies configured compression gets used in mutual-auth TLS 1.3 flow.
- **Risks:** Callback checks only first two bytes for algorithm ID; limited validation depth.
- **Study notes:** Simpler than `compress-cert.c`; primarily checks compressed packet appears at all.

### `sources/security/gnutls/tests/tls13/compress-cert-neg.c`
- **Purpose:** Negative test where client/server compression method sets do not intersect.
- **Important symbols/config:** Client methods `{BROTLI,ZSTD}`, server `{ZLIB}`, expected selected method `GNUTLS_COMP_UNKNOWN`, hooks must not fire.
- **Dependencies:** Compression-enabled build, mutual cert auth setup.
- **Integration role:** Ensures fallback to uncompressed certificates when no common method.
- **Risks:** Relies on absence of callback invocation (`client_bad/server_bad`), which is binary and coarse.
- **Study notes:** Good contract test for “negotiation mismatch => disable feature, not fail handshake”.

### `sources/security/gnutls/tests/tls13/compress-cert-neg2.c`
- **Purpose:** Negative test for decompression/length-integrity failure handling.
- **Important symbols/config:** Client pre-hook mutates `msg->data[4]` (uncompressed length), expected handshake failure and `GNUTLS_A_BAD_CERTIFICATE`.
- **Dependencies:** zlib-enabled build, compression config on both sides.
- **Integration role:** Validates robust failure path and alert mapping when compressed certificate is malformed.
- **Risks:** Test mutates handshake data in-place via hook; tied to current packet layout.
- **Study notes:** Also checks negotiated method remains set (`GNUTLS_COMP_ZLIB`) despite subsequent failure.

### `sources/security/gnutls/tests/tls13/compress-cert.c`
- **Purpose:** Main positive negotiation test for bidirectional cert compression with different preference lists.
- **Important symbols/config:** Client methods `{ZLIB,BROTLI}`, server `{ZSTD,BROTLI,ZLIB}`, checks selected method per side and compressed packet algo IDs.
- **Dependencies:** zlib+brotli+zstd, socketpair/fork, cert-common.
- **Integration role:** Confirms each endpoint chooses peer-compatible method by protocol direction.
- **Risks:** Byte-level ID checks are minimal; does not validate compressed payload contents.
- **Study notes:** Demonstrates asymmetric selection expectations (`client` sees BROTLI selected, `server` sees ZLIB).

### `sources/security/gnutls/tests/tls13/cookie.c`
- **Purpose:** Tests custom cookie-like extension behavior across HelloRetryRequest path.
- **Important symbols/config:** `gnutls_session_ext_register` with ID `44`, `GNUTLS_EXT_FLAG_HRR`, extension payload `ext_data`.
- **Dependencies:** TLS 1.3 HRR forced via group-priority constraints.
- **Integration role:** Verifies extension sent by server in HRR context is echoed back by client.
- **Risks:** Uses nonstandard extension ID + override flags; can break if extension API semantics change.
- **Study notes:** Good example of custom extension send/recv callbacks and HRR-only emission.

### `sources/security/gnutls/tests/tls13/ext-parse.h`
- **Purpose:** Shared test helper for parsing ClientHello/ServerHello extensions and checking extension order.
- **Important symbols/config:** `SKIP8`, `SKIP16`, `find_client_extension`, `is_client_extension_last`, `find_server_extension`.
- **Dependencies:** `utils.h` for `fail/success/debug`, raw handshake datums.
- **Integration role:** Utility backbone for many TLS 1.3 handshake-structure tests.
- **Risks:** Manual parser assumptions (fixed offsets/legacy fields) can desync with format expectations; one server length check looks suspicious (`<` comparison).
- **Study notes:** Central place to understand how this test suite introspects extensions without full decoder APIs.

### `sources/security/gnutls/tests/tls13/hello_retry_request.c`
- **Purpose:** Verifies HRR behavior: legacy version field, session_id stability, extension ordering/consistency between first and second ClientHello.
- **Important symbols/config:** `ctx_st` tracks extensions/session_id, `hello_callback`, `GNUTLS_KEY_SHARE_TOP`, constrained groups to force HRR.
- **Dependencies:** `ext-parse.h`, eagain in-memory transport.
- **Integration role:** Regression guard for ClientHello regeneration correctness after HRR.
- **Risks:** Strict extension-position comparison may fail if intentional ordering policy changes.
- **Study notes:** Checks both semantic outcome (`gnutls_group_get`) and handshake-wire structure.

### `sources/security/gnutls/tests/tls13/hello_retry_request_psk.c`
- **Purpose:** Exercises HRR where first ClientHello has PSK but second omits it; expects failure from insufficient credentials.
- **Important symbols/config:** PSK callbacks, client hook unsets PSK credential on second CH (`GNUTLS_CRD_PSK` -> `NULL`), `HANDSHAKE_EXPECT`.
- **Dependencies:** PSK + TLS 1.3 HRR path, eagain harness.
- **Integration role:** Ensures library handles PSK-state changes across HRR consistently and fails with expected error.
- **Risks:** Behavior depends on precise hook timing (`GNUTLS_HOOK_PRE` on ClientHello).
- **Study notes:** Useful for understanding credential mutability during handshake.

### `sources/security/gnutls/tests/tls13/hello_retry_request_resume.c`
- **Purpose:** Tests HRR + session resumption and compares legacy session_id across initial and resumed HRR handshakes.
- **Important symbols/config:** session ticket capture (`ticket_callback`), `client_hello_callback` extracts session_id, references `TLS13_APPENDIX_D4` assumption.
- **Dependencies:** session tickets enabled server-side, handshake-defs internal macro assumptions.
- **Integration role:** Regression test for consistency of resumption metadata under HRR.
- **Risks:** Coupled to `TLS13_APPENDIX_D4` compile-time behavior; fails if policy changes.
- **Study notes:** Good trace of two-handshake client loop with persisted `session_data`.

### `sources/security/gnutls/tests/tls13/key_limits.c`
- **Purpose:** Checks automatic key update/rekey around record sequence limits.
- **Important symbols/config:** manual `gnutls_record_set_state` near wrap boundary, `gnutls_record_recv_seq` to observe seq reset, AES-GCM vs CHACHA expectations.
- **Dependencies:** eagain transport, TLS 1.3 record APIs, optional FIPS gating.
- **Integration role:** Guards cipher-specific key update limit behavior.
- **Risks:** Manipulating record state is invasive and tightly tied to internal limit semantics.
- **Study notes:** Explicitly expects update for AES-GCM, not for CHACHA20 (unless policy changes).

### `sources/security/gnutls/tests/tls13/key_share.c`
- **Purpose:** Validates ClientHello key_share contents for different `gnutls_init` key-share flags and priority strings.
- **Important symbols/config:** `GNUTLS_KEY_SHARE_TOP/TOP2/TOP3`, `TLS_EXT_KEY_SHARE`, `check_ks_contents`, `tls_id_to_group`.
- **Dependencies:** `ext-parse.h`, eagain harness.
- **Integration role:** Ensures key_share offer count and top-group selection align with configuration.
- **Risks:** Depends on group preference policy details (notably FFDHE ordering comments).
- **Study notes:** Broad matrix test; useful reference for expected group offer cardinality.

### `sources/security/gnutls/tests/tls13/key_update.c`
- **Purpose:** Exercises TLS 1.3 KeyUpdate flows (local update, peer-requested update, corked data interaction, callback accounting), with optional kTLS coverage.
- **Important symbols/config:** `gnutls_session_key_update`, `GNUTLS_KU_PEER`, handshake hook counts (`key_update_msg_inc/out`), case switch `test` 0..6.
- **Dependencies:** eagain harness or real sockets under `USE_KTLS`, cert setup.
- **Integration role:** Core regression matrix for post-handshake key update behavior and transport integration.
- **Risks:** Timing (`sec_sleep`) and callback count assumptions can be flaky across stack behavior changes.
- **Study notes:** Test 6 is the best minimal callback-observability case.

### `sources/security/gnutls/tests/tls13/key_update_multiple.c`
- **Purpose:** Verifies rate-limiting logic for multiple incoming KeyUpdate messages per time window.
- **Important symbols/config:** mirrors internal constants `KEY_UPDATES_WINDOW=1000`, `KEY_UPDATES_PER_WINDOW=8`, virtual time rollover.
- **Dependencies:** virt-time, eagain harness, handshake hooks.
- **Integration role:** Protects against KeyUpdate flooding and validates window reset behavior.
- **Risks:** Hardcoded constants must stay synced with library internals.
- **Study notes:** Distinguishes aggregation behavior (many outbound updates, limited inbound processing).

### `sources/security/gnutls/tests/tls13/multi-ocsp.c`
- **Purpose:** Tests sending/receiving multiple OCSP stapled responses (one per cert in chain) in TLS 1.3.
- **Important symbols/config:** cert index-specific OCSP assignment via `gnutls_certificate_set_ocsp_status_request_mem`, `check_response`.
- **Dependencies:** `ENABLE_OCSP`, `ocsp-common.h`, temp cert/key files.
- **Integration role:** Ensures chain-aware OCSP stapling retrieval with `gnutls_ocsp_status_request_get2`.
- **Risks:** Uses fixed-time override and synthetic “unknown” OCSP blobs; fragile if verification policy tightens.
- **Study notes:** Demonstrates multi-cert credential indexing and per-index OCSP attachment.

### `sources/security/gnutls/tests/tls13/no-auto-send-ticket.c`
- **Purpose:** Confirms `GNUTLS_NO_AUTO_SEND_TICKET` disables automatic NST emission and that manual ticket send counts work.
- **Important symbols/config:** `tickets_seen`, hook on `GNUTLS_HANDSHAKE_NEW_SESSION_TICKET`, `TLS13_TICKETS_TO_SEND`.
- **Dependencies:** internal handshake-defs, fork/socketpair setup.
- **Integration role:** Guards server ticket emission policy and resumption behavior under both auto/manual modes.
- **Risks:** Ticket-count assertions depend on compile-time default ticket constant.
- **Study notes:** Four scenario matrix in `doit()` is compact and complete.

### `sources/security/gnutls/tests/tls13/no-psk-exts.c`
- **Purpose:** Verifies no PSK-related extensions are sent when PSK is not negotiated by priorities, even if PSK creds are attached.
- **Important symbols/config:** checks `TLS_EXT_PSK` (41) and `TLS_EXT_PSK_KE` (45) in client and server hellos.
- **Dependencies:** `ext-parse.h`, handshake hooks, GNUTLS_NO_TICKETS.
- **Integration role:** Prevents accidental PSK-extension leakage in non-PSK handshakes.
- **Risks:** Uses handshake interruption after ServerHello; partial-handshake test by design.
- **Study notes:** Also validates `gnutls_reauth` invalid-request behavior on such session.

### `sources/security/gnutls/tests/tls13/ocsp-client.c`
- **Purpose:** Tests client certificate OCSP stapling transmission in TLS 1.3 with OCSP response check skipped.
- **Important symbols/config:** `GNUTLS_CERTIFICATE_SKIP_OCSP_RESPONSE_CHECK`, dual client certs indexed with distinct OCSP responses, `_test_cli_serv`.
- **Dependencies:** `ENABLE_OCSP`, temp file assembly, cert-common raw PEM blobs.
- **Integration role:** Confirms OCSP data can be attached to client-auth cert entries and retrieved by server.
- **Risks:** Huge embedded DER constants and skip-check flag reduce readability/strictness.
- **Study notes:** Valuable for index-based OCSP mapping semantics in client credentials.

### `sources/security/gnutls/tests/tls13/post-handshake-with-cert-auto.c`
- **Purpose:** Tests post-handshake client auth when client uses `GNUTLS_AUTO_REAUTH`.
- **Important symbols/config:** client flags include `GNUTLS_POST_HANDSHAKE_AUTH|GNUTLS_AUTO_REAUTH`; server drives `gnutls_reauth` with require/request modes.
- **Dependencies:** ext parser checks for extension 49, cert auth setup, socketpair.
- **Integration role:** Validates automatic reauth handling and repeated reauth rounds.
- **Risks:** Server loop handling of app-data interleaving is sensitive to timing/retries.
- **Study notes:** Compare with non-auto variant to see API behavioral differences.

### `sources/security/gnutls/tests/tls13/post-handshake-with-cert-pkcs11.c`
- **Purpose:** Post-handshake client auth using PKCS#11-backed client key/cert (SoftHSM + mock module).
- **Important symbols/config:** PKCS#11 init/provider setup, token/object import, PIN callback, cert request modes.
- **Dependencies:** SoftHSM tooling/config, `pkcs11/softhsm.h`, external module env (`P11MOCKLIB2`).
- **Integration role:** Ensures PHA works with hardware-token style private keys.
- **Risks:** Environment-heavy; external module/softhsm setup can cause non-crypto test failures.
- **Study notes:** Strong integration sample for `gnutls_certificate_set_x509_key_file` with PKCS#11 URLs.

### `sources/security/gnutls/tests/tls13/post-handshake-with-cert-ticket.c`
- **Purpose:** Verifies post-handshake cert auth info survives into resumed sessions when tickets are sent after reauth.
- **Important symbols/config:** ticket capture hook (ignores default tickets), reauth then optional `gnutls_session_ticket_send`, resumed session peer cert comparison.
- **Dependencies:** session tickets, handshake-defs, PEM->DER compare helper.
- **Integration role:** Covers cross-feature interaction: PHA + NST + resumption identity binding.
- **Risks:** Counter logic around default tickets is subtle and tied to `TLS13_TICKETS_TO_SEND`.
- **Study notes:** Critical check is `gnutls_certificate_get_peers` on resumed session.

### `sources/security/gnutls/tests/tls13/post-handshake-with-cert.c`
- **Purpose:** Manual post-handshake reauth flow with certificate auth, including multiple auth cycles and app-data interleaving during reauth.
- **Important symbols/config:** repeated `gnutls_reauth`, expected `GNUTLS_E_REAUTH_REQUEST`, error-path matrix for CERT_REQUIRE vs CERT_REQUEST.
- **Dependencies:** ext parsing for extension 49 presence/absence, fork/socketpair.
- **Integration role:** Baseline PHA cert-auth behavior test without AUTO_REAUTH.
- **Risks:** Explicit interleaved app data makes sequencing assumptions strict.
- **Study notes:** Best file to understand canonical PHA state machine expectations.

### `sources/security/gnutls/tests/tls13/post-handshake-with-psk.c`
- **Purpose:** Checks PHA behavior when initial handshake uses PSK key exchange.
- **Important symbols/config:** PSK creds and priorities (`+PSK:+ECDHE-PSK`), server later attaches certificate creds before reauth.
- **Dependencies:** PSK callback, ext parsing, cert material.
- **Integration role:** Ensures PHA cert request works even after PSK-authenticated initial handshake.
- **Risks:** Credential role switch after handshake (adding cert creds) is specialized and implementation-sensitive.
- **Study notes:** Confirms negotiated KX is `GNUTLS_KX_ECDHE_PSK`.

### `sources/security/gnutls/tests/tls13/post-handshake-without-cert.c`
- **Purpose:** Negative/absence test: without PHA enabled, extension 49 should be absent and `gnutls_reauth` should be invalid.
- **Important symbols/config:** no `GNUTLS_POST_HANDSHAKE_AUTH` flags, hello hook checks both hellos for absence.
- **Dependencies:** `ext-parse.h`, standard cert handshake harness.
- **Integration role:** Prevents accidental PHA enablement.
- **Risks:** Partial handshake interruption on server side by callback; by design.
- **Study notes:** Clean counterpart to PHA-enabled tests.

### `sources/security/gnutls/tests/tls13/prf-early.c`
- **Purpose:** Validates `gnutls_prf_early` outputs during resumed handshake (ClientHello stage) against fixed vectors.
- **Important symbols/config:** overridden `gnutls_rnd`, fixed handshake randoms, `TRY` macro vectors, session ticket resumption loop.
- **Dependencies:** Linux+GCC-only, virt-time, session tickets.
- **Integration role:** Ensures deterministic early-secret exporter behavior and hook timing correctness.
- **Risks:** Depends on symbol override of `gnutls_rnd`; skips if interposition fails.
- **Study notes:** Uses second session only for checks, first to obtain resumable state.

### `sources/security/gnutls/tests/tls13/prf.c`
- **Purpose:** Tests TLS 1.3 PRF/exporter interfaces (`gnutls_prf`, `gnutls_prf_rfc5705`) with fixed vectors and invalid-request cases.
- **Important symbols/config:** deterministic random override, `check_prfs`, expected hash `GNUTLS_DIG_SHA384`, explicit invalid `gnutls_prf` calls.
- **Dependencies:** Linux+GCC-only, fixed-priority single-cipher handshake.
- **Integration role:** Regression guard for exporter derivation correctness and API semantics under TLS 1.3.
- **Risks:** Same interposition dependency as `prf-early.c`.
- **Study notes:** Good reference for differences between legacy `gnutls_prf` and RFC5705 API behavior in TLS 1.3.

### `sources/security/gnutls/tests/tls13/psk-dumbfw.c`
- **Purpose:** Ensures PSK extension remains last in ClientHello even with `%DUMBFW` padding extension present.
- **Important symbols/config:** extension IDs `21` (padding) and `41` (PSK), `is_client_extension_last`, key share top flag.
- **Dependencies:** `ext-parse.h`, PSK client/server credentials.
- **Integration role:** Validates extension ordering rules that impact binder correctness/interoperability.
- **Risks:** Ordering assertions are strict and may fail if future rules intentionally reorder.
- **Study notes:** Tracks extension position via pointer offsets relative to handshake buffer base.

### `sources/security/gnutls/tests/tls13/psk-ext.c`
- **Purpose:** Pure parser-unit tests for internal PSK extension parser.
- **Important symbols/config:** `_gnutls13_psk_ext_parser_init`, iterators for identities/binders, multiple raw extension fixtures and expected errors.
- **Dependencies:** internal header `../lib/tls13/psk_ext_parser.h`, no network handshake.
- **Integration role:** Low-level decoding validation for binder/identity extraction logic.
- **Risks:** Raw binary fixtures are opaque; maintenance cost if parser format expectations evolve.
- **Study notes:** Includes both success and malformed-data negative cases.

### `sources/security/gnutls/tests/tls13/psk-ke-modes.c`
- **Purpose:** Regression for issue where server supporting one PSK KE mode failed to send NST when client offered multiple modes with server-precedence.
- **Important symbols/config:** `%SERVER_PRECEDENCE`, client `+ECDHE-PSK:+PSK`, server `+PSK`, hook tracks `NEW_SESSION_TICKET`.
- **Dependencies:** eagain harness, session tickets.
- **Integration role:** Ensures session resumption remains enabled in mixed PSK-KE preference scenarios.
- **Risks:** Narrow scenario; may miss adjacent preference edge cases.
- **Study notes:** Success criterion is specifically NST emission, not just handshake success.

### `sources/security/gnutls/tests/tls13/rnd-check-rollback-val.c`
- **Purpose:** Checks server random downgrade sentinel bytes in negotiated TLS1.2/TLS1.1 handshakes, including resumed sessions.
- **Important symbols/config:** compile-time mode (`TLS12`/`TLS11`), expected tail bytes `DOWNGRD\x01/\x00`, session tickets for resumption.
- **Dependencies:** fork/socketpair, cert creds, ticket key.
- **Integration role:** Verifies proper anti-downgrade random signaling from server side.
- **Risks:** Build-time macro selection required; each binary covers one variant.
- **Study notes:** Explicitly inspects last 8 bytes of server random.

### `sources/security/gnutls/tests/tls13/rnd-rollback-detection.c`
- **Purpose:** Verifies client detects forged downgrade markers and aborts with illegal parameter.
- **Important symbols/config:** server forces random via `gnutls_handshake_set_random` containing `DOWNGRD` marker while negotiating older TLS.
- **Dependencies:** compile-time variant macros (`TLS12`/`TLS11`), handshake harness.
- **Integration role:** Client-side rollback defense regression test.
- **Risks:** Expects specific error code (`GNUTLS_E_RECEIVED_ILLEGAL_PARAMETER`) and may be sensitive to alert mapping changes.
- **Study notes:** Complements `rnd-check-rollback-val.c` (valid marker use vs attack detection).

### `sources/security/gnutls/tests/tls13/supported_versions.c`
- **Purpose:** Parses ClientHello to verify `supported_versions` extension content/order and checks ServerHello legacy version behavior.
- **Important symbols/config:** extension ID `43`, manual parser macros, expected CH versions `{0x0304,0x0303,0x0301}`, SH legacy `0x0303`.
- **Dependencies:** handshake hook on server, cert test harness.
- **Integration role:** Wire-format conformance test for TLS 1.3 version negotiation signaling.
- **Risks:** Custom parser duplicates logic from shared helpers; strict expected list length (`size == 6`) could break with policy changes.
- **Study notes:** Captures TLS 1.3 “legacy_version + supported_versions extension” design explicitly.

