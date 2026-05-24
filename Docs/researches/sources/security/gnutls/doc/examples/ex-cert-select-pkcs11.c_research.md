# Research: sources/security/gnutls/doc/examples/ex-cert-select-pkcs11.c

Source group: `group-026533-f9859477f9d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/doc/examples/Makefile.am`
- Purpose: Automake build recipe for GnuTLS `doc/examples`, defining which demo binaries and helper libraries are built.
- Important symbols/configuration: `AM_CFLAGS`, `AM_CPPFLAGS` include internal headers; `AM_CPPFLAGS += -D_GL_NO_LARGE_FILES -DNO_LIBCURL`; `LDADD` links `libgnutls.la`, gnulib libs, socket helpers; `noinst_PROGRAMS` gated by `ENABLE_OCSP`, `ENABLE_CXX`, `ENABLE_ANON`, `ENABLE_PKCS11`, `ENABLE_PSK`, `ENABLE_SRP`.
- Dependencies: Autotools conditionals, GnuTLS libs, gnulib, optional C++ and OCSP-related components.
- Integration role: Central switchboard for compiling all example clients/servers and `libexamples.la` shared helper code.
- Risks: Global `-DNO_LIBCURL` can make OCSP client example nonfunctional unless alternate fetch path is provided.
- Study notes: Map each conditional program to its corresponding auth mode to understand feature coverage.

### FILE: `sources/security/gnutls/doc/examples/ex-alert.c`
- Purpose: Utility to decode and print TLS alert conditions returned by GnuTLS I/O calls.
- Important symbols/configuration: `check_alert(session, ret)` checks `GNUTLS_E_WARNING_ALERT_RECEIVED` and `GNUTLS_E_FATAL_ALERT_RECEIVED`; special-cases `GNUTLS_A_NO_RENEGOTIATION`.
- Dependencies: `gnutls_alert_get`, `gnutls_alert_get_name`.
- Integration role: Shared diagnostic helper used by multiple examples via `examples.h`.
- Risks: Only handles alert-specific error codes; other nonfatal errors are left to callers.
- Study notes: Useful reference for proper alert introspection during recv/send error handling.

### FILE: `sources/security/gnutls/doc/examples/ex-cert-select-pkcs11.c`
- Purpose: TLS client demo using client cert/private key from PKCS#11 token with PIN callback.
- Important symbols/configuration: `KEY_URL`, `CERT_URL` PKCS#11 URIs; `pin_callback`; `gnutls_pkcs11_set_pin_function`; `CAFILE`; sends `MSG` after handshake.
- Dependencies: GnuTLS core/x509/pkcs11 APIs, `getpass()`, external `tcp_connect`/`tcp_close`.
- Integration role: Demonstrates smartcard/HSM-backed client auth path.
- Risks: No explicit server certificate verification; hardcoded token URLs and CA path; interactive PIN input limits automation.
- Study notes: Good example of separating trust anchor loading from token-backed key operations.

### FILE: `sources/security/gnutls/doc/examples/ex-cert-select.c`
- Purpose: TLS client demo with certificate selection callback using loaded PEM cert/key.
- Important symbols/configuration: global `gnutls_pcert_st pcrt`, `gnutls_privkey_t key`; `load_keys()` imports raw files; `cert_callback()` returns cert/key based on server request.
- Dependencies: GnuTLS abstract key APIs (`gnutls_privkey_*`, `gnutls_pcert_*`), external TCP helpers.
- Integration role: Shows custom client-certificate retrieval flow (`gnutls_certificate_set_retrieve_function2`).
- Risks: Minimal cleanup of global key/cert objects; no explicit server cert verification despite loading CA trust file.
- Study notes: Useful for understanding issuer list (`req_ca_rdn`) inspection and dynamic client cert selection.

### FILE: `sources/security/gnutls/doc/examples/ex-client-anon.c`
- Purpose: Minimal anonymous-auth TLS client over TCP.
- Important symbols/configuration: priority string `"PERFORMANCE:+ANON-ECDH:+ANON-DH"`; `LOOP_CHECK` retry macro for `E_AGAIN/E_INTERRUPTED`.
- Dependencies: GnuTLS anon client credentials, external TCP helpers.
- Integration role: Demonstrates unauthenticated key exchange mode and basic handshake/send/recv loop.
- Risks: Anonymous TLS has no peer authentication and is vulnerable to MITM.
- Study notes: Compare this flow against X.509/PSK examples to see auth model differences.

### FILE: `sources/security/gnutls/doc/examples/ex-client-dtls.c`
- Purpose: Basic DTLS client over UDP with X.509 authentication.
- Important symbols/configuration: `gnutls_init(...|GNUTLS_DATAGRAM)`, `gnutls_dtls_set_mtu(1000)`, SNI and `gnutls_session_set_verify_cert("www.example.com",0)`.
- Dependencies: GnuTLS DTLS APIs, external UDP helpers.
- Integration role: Client counterpart for DTLS server behavior and datagram-specific handshake/retransmit patterns.
- Risks: Hardcoded hostname may mismatch local test certs; note on potential `GNUTLS_E_LARGE_PACKET` handling is informational only.
- Study notes: Good reference for DTLS-specific shutdown (`GNUTLS_SHUT_WR`) guidance.

### FILE: `sources/security/gnutls/doc/examples/ex-client-psk.c`
- Purpose: TLS client using pre-shared key authentication.
- Important symbols/configuration: identity `"test"`, key `"DEADBEEF"` interpreted as `GNUTLS_PSK_KEY_HEX`; priority append `-KX-ALL:+ECDHE-PSK:+DHE-PSK:+PSK`.
- Dependencies: GnuTLS PSK client credentials, external TCP helpers.
- Integration role: Shows modern priority API use (`gnutls_set_default_priority_append`) for PSK-only negotiation.
- Risks: Static demo credentials; no server identity verification beyond PSK trust model.
- Study notes: Useful for migration from older `gnutls_priority_set_direct` usage.

### FILE: `sources/security/gnutls/doc/examples/ex-client-resume.c`
- Purpose: X.509 client example focused on TLS session resumption across two connections.
- Important symbols/configuration: two-iteration loop; `gnutls_session_get_data2`/`gnutls_session_set_data`; `gnutls_session_is_resumed`.
- Dependencies: GnuTLS certificate credentials + session ticket/state APIs, external TCP helpers.
- Integration role: Demonstrates state capture/restore for reconnect performance.
- Risks: `goto end` inside loop reduces robustness; no detailed verification error reporting path.
- Study notes: Compare with non-resume client to isolate what resumption needs (stored opaque session blob).

### FILE: `sources/security/gnutls/doc/examples/ex-client-srp.c`
- Purpose: TLS client using SRP credentials (plus cert credentials for SRP-RSA/SRP-DSS suites).
- Important symbols/configuration: `USERNAME/PASSWORD`, priority `"NORMAL:+SRP:+SRP-RSA:+SRP-DSS"`, trust file `CAFILE`.
- Dependencies: GnuTLS SRP + certificate APIs, external TCP helpers, `check_alert`.
- Integration role: Demonstrates password-authenticated key exchange client mode.
- Risks: Hardcoded credentials and limited error/retry handling; explicit trust file path dependency.
- Study notes: Shows dual credential registration (`GNUTLS_CRD_SRP` and `GNUTLS_CRD_CERTIFICATE`) for hybrid suites.

### FILE: `sources/security/gnutls/doc/examples/ex-client-x509-3.1.c`
- Purpose: X.509 TLS client using GnuTLS 3.1-style verification callback approach.
- Important symbols/configuration: `_verify_certificate_callback`, `gnutls_certificate_set_verify_function`, hostname stored in session ptr.
- Dependencies: GnuTLS x509 APIs and callback verification APIs, external TCP helpers.
- Integration role: Legacy API pattern preserved for compatibility/documentation.
- Risks: Uses callback model superseded by simpler session verification APIs in newer examples.
- Study notes: Good for understanding explicit status printing and return of `GNUTLS_E_CERTIFICATE_ERROR` from callback.

### FILE: `sources/security/gnutls/doc/examples/ex-client-x509.c`
- Purpose: Modernized X.509 client with built-in session verification call.
- Important symbols/configuration: `gnutls_session_set_verify_cert(session, "www.example.com", 0)`; prints status on `GNUTLS_E_CERTIFICATE_VERIFICATION_ERROR`.
- Dependencies: GnuTLS core/x509 APIs, external TCP helpers.
- Integration role: Baseline “recommended” client pattern in this examples set.
- Risks: Hardcoded SNI/hostname and localhost socket helper can conflict in test environments.
- Study notes: Useful side-by-side with `ex-client-x509-3.1.c` to understand API evolution.

### FILE: `sources/security/gnutls/doc/examples/ex-crq.c`
- Purpose: Generate RSA key and X.509 certificate request (CSR), then print both.
- Important symbols/configuration: `gnutls_sec_param_to_pk_bits(...MEDIUM)`, DN OIDs, challenge password, `gnutls_x509_crq_sign2(...GNUTLS_DIG_SHA1)`.
- Dependencies: GnuTLS x509 key/CSR APIs.
- Integration role: Standalone PKI artifact generation demo.
- Risks: Uses SHA-1 in CSR signature example; prints private key to stdout; minimal error checking.
- Study notes: Good API map for CSR assembly lifecycle (init -> populate -> sign -> export).

### FILE: `sources/security/gnutls/doc/examples/ex-cxx.cpp`
- Purpose: C++ wrapper (`gnutlsxx`) client example with X.509 trust file.
- Important symbols/configuration: `gnutls::client_session`, `gnutls::certificate_credentials`, `session.set_priority("NORMAL", NULL)`.
- Dependencies: C++ gnutlsxx bindings, C TCP helpers via `extern "C"`.
- Integration role: Demonstrates C++ API surface and exception-based control flow.
- Risks: Trust file is local `ca.pem`; no explicit hostname verification call shown.
- Study notes: Review alongside C clients to map one-to-one API concepts.

### FILE: `sources/security/gnutls/doc/examples/ex-ocsp-client.c`
- Purpose: Build OCSP request, query responder, print and verify OCSP response.
- Important symbols/configuration: `_generate_request`, `_response_info`, `_verify_response`; nonce generation/checking; optional OCSP URI extraction from cert AIA.
- Dependencies: GnuTLS OCSP/x509/crypto APIs, `read-file.h`, optional libcurl (`#ifndef NO_LIBCURL`).
- Integration role: End-to-end OCSP status checking demo outside handshake context.
- Risks: If built with `NO_LIBCURL`, request transport path is omitted; many `exit(1)` fast-fail branches; limited validation depth.
- Study notes: Useful reference for nonce-based replay protection and OCSP verify flag interpretation.

### FILE: `sources/security/gnutls/doc/examples/ex-pkcs11-list.c`
- Purpose: Enumerate PKCS#11 certificate objects and print decoded cert info.
- Important symbols/configuration: `gnutls_pkcs11_obj_list_import_url4` with `GNUTLS_PKCS11_OBJ_FLAG_CRT|...WITH_PRIVKEY`; placeholder `URL`.
- Dependencies: GnuTLS pkcs11 + x509 APIs.
- Integration role: Token object discovery helper example.
- Risks: `URL` is placeholder and must be replaced; minimal error reporting/cleanup on early failure.
- Study notes: Good starting point for token browsing before selecting cert/key URLs.

### FILE: `sources/security/gnutls/doc/examples/ex-pkcs12.c`
- Purpose: Helper function `write_pkcs12()` to package cert + encrypted PKCS#8 key into `.p12`.
- Important symbols/configuration: PKCS#12 bags, friendly names, key ID, MAC generation, exports to `OUTFILE`.
- Dependencies: GnuTLS pkcs12 APIs plus stdio file I/O.
- Integration role: Shared utility in `libexamples.la` for PKCS#12 creation workflows.
- Risks: Uses weak RC2-40 bag encryption for cert; fixed key ID; writes binary data with text-mode `"w"` open.
- Study notes: Clear example of bag composition and cert/key association semantics in PKCS#12.

### FILE: `sources/security/gnutls/doc/examples/ex-serv-anon.c`
- Purpose: Anonymous-auth TLS echo server over TCP.
- Important symbols/configuration: listens on `PORT 5556`; priority `"NORMAL:+ANON-ECDH:+ANON-DH"`; loops handshake then echo.
- Dependencies: POSIX sockets and GnuTLS anon server credentials.
- Integration role: Server counterpart to anonymous client tests.
- Risks: No authentication by design; single-threaded; limited hardening/error isolation.
- Study notes: Good baseline for socket + GnuTLS server loop structure.

### FILE: `sources/security/gnutls/doc/examples/ex-serv-dtls.c`
- Purpose: DTLS echo server with X.509, cookie verification, and client-address-bound transport callbacks.
- Important symbols/configuration: `priv_data_st`; `gnutls_dtls_cookie_verify/send`; custom `push_func`, `pull_func`, `pull_timeout_func`; priority cache with default append.
- Dependencies: GnuTLS DTLS/certificate APIs, UDP sockets/select/getnameinfo.
- Integration role: Most complete datagram-server example, including anti-DoS stateless cookie step.
- Risks: Complex manual transport logic is easy to misuse; hardcoded cert/CRL files; no concurrency.
- Study notes: Key file for understanding DTLS replay/address filtering and handshake prestate management.

### FILE: `sources/security/gnutls/doc/examples/ex-serv-psk.c`
- Purpose: TLS echo server supporting both X.509 and PSK key exchanges.
- Important symbols/configuration: `pskfunc()` returns static `DE AD BE EF`; priority cache adds PSK KX; prints connected PSK username when relevant.
- Dependencies: GnuTLS cert + PSK server credentials, TCP sockets.
- Integration role: Demonstrates mixed-auth server configuration in one session policy.
- Risks: Static PSK and simplistic callback; demo cert/CRL file assumptions; single-process loop.
- Study notes: Useful to see runtime KX inspection via `gnutls_kx_get(session)`.

### FILE: `sources/security/gnutls/doc/examples/ex-serv-srp.c`
- Purpose: TLS-SRP echo server with optional certificate-based SRP suites.
- Important symbols/configuration: SRP password files `tpasswd`, `tpasswd.conf`; priority string disables all KX except SRP variants.
- Dependencies: GnuTLS SRP + cert APIs, TCP sockets.
- Integration role: Server reference for SRP client interoperability tests.
- Risks: Hardcoded credential files and weak operational controls; no client cert verification.
- Study notes: Highlights SRP credential file integration (`gnutls_srp_set_server_credentials_file`).

### FILE: `sources/security/gnutls/doc/examples/ex-serv-x509.c`
- Purpose: X.509 TLS echo server with OCSP stapling support.
- Important symbols/configuration: loads CA/CRL/cert/key; `gnutls_certificate_set_ocsp_status_request_file`; optional DH params based on version macro.
- Dependencies: GnuTLS certificate/priority APIs and TCP sockets.
- Integration role: Canonical certificate-authenticated server demo with stapled OCSP response attachment.
- Risks: Hardcoded file paths and single-threaded design; uses blocking loop and minimal fault isolation.
- Study notes: Good reference for server-side OCSP stapling configuration.

### FILE: `sources/security/gnutls/doc/examples/ex-session-info.c`
- Purpose: Print negotiated session/auth/key-exchange details.
- Important symbols/configuration: `print_info(session)` inspects `gnutls_auth_get_type`, `gnutls_kx_get`, `gnutls_group_get`; invokes `print_x509_certificate_info`.
- Dependencies: GnuTLS session/introspection APIs, optional SRP/PSK accessors.
- Integration role: Shared diagnostics function for examples needing richer handshake introspection.
- Risks: Output-only helper; assumes caller already has valid session state.
- Study notes: Useful map of auth-type-dependent telemetry points.

### FILE: `sources/security/gnutls/doc/examples/ex-verify-ssh.c`
- Purpose: Certificate callback combining PKI validation with SSH-style TOFU public-key pinning.
- Important symbols/configuration: `gnutls_certificate_verify_peers3`; `gnutls_verify_stored_pubkey`; `gnutls_store_pubkey`.
- Dependencies: GnuTLS cert verification and stored key DB APIs.
- Integration role: Advanced trust model example beyond plain CA validation.
- Risks: Example returns certificate error on unknown/mismatch by default; interactive trust decision path is only commented, not implemented.
- Study notes: Good conceptual template for first-use trust onboarding flows.

### FILE: `sources/security/gnutls/doc/examples/ex-verify.c`
- Purpose: Manual certificate chain verification against custom CA/CRL trust list.
- Important symbols/configuration: globals `ca_list`, `crl_list`; `verify_certificate_chain`; callback `print_details_func`; named-cert then chain verification.
- Dependencies: GnuTLS x509 trust list APIs.
- Integration role: Shared utility for explicit chain-policy experiments outside automatic session verification.
- Risks: Requires external initialization of CA/CRL globals; disables CRL checks in named verification step before fallback.
- Study notes: Important for understanding low-level trust-list verification flow and callback detail reporting.

### FILE: `sources/security/gnutls/doc/examples/ex-x509-info.c`
- Purpose: Print human-readable details from peer X.509 cert.
- Important symbols/configuration: `print_x509_certificate_info`; one-line cert print; activation/expiration, serial, key algo/bits, DN/issuer DN.
- Dependencies: GnuTLS x509 APIs, peer certificate retrieval.
- Integration role: Shared certificate introspection helper called by session info routines.
- Risks: `bin2hex` increments pointer by 2 while writing 3-char chunks (`"xx "`), producing imperfect formatting behavior.
- Study notes: Useful checklist of common certificate fields to extract programmatically.

### FILE: `sources/security/gnutls/doc/examples/examples.h`
- Purpose: Shared prototypes for helper functions used across example programs.
- Important symbols/configuration: declarations for alert handling, verification callbacks, session/cert info, PKCS#12 writer.
- Dependencies: GnuTLS types in signatures (`gnutls_session_t`, `gnutls_datum_t`).
- Integration role: Contract header for `libexamples.la` helper modules and example clients/servers.
- Risks: Declares `verify_certificate()` not shown in this file set; header/API drift is possible.
- Study notes: Start here to map cross-file helper relationships quickly.

### FILE: `sources/security/gnutls/doc/examples/print-ciphersuites.c`
- Purpose: Print enabled cipher suites for a provided priority string.
- Important symbols/configuration: `print_cipher_suite_list(priorities)`; iterates with `gnutls_priority_get_cipher_suite_index`; prints suite ID bytes and protocol version.
- Dependencies: GnuTLS priority and ciphersuite info APIs.
- Integration role: Utility for analyzing policy strings and negotiated candidate suites.
- Risks: Requires CLI arg; no output when absent; exits on priority parse errors.
- Study notes: Handy for validating custom priority expressions used in other examples.

### FILE: `sources/security/gnutls/doc/examples/tcp.c`
- Purpose: Minimal helper for TCP connect/close used by many client examples.
- Important symbols/configuration: hardcoded `SERVER 127.0.0.1`, `PORT 5556`; `tcp_close` does `shutdown(..., SHUT_RDWR)` then `close`.
- Dependencies: POSIX sockets, IPv4-only addressing.
- Integration role: Shared transport stub to keep protocol examples focused on GnuTLS logic.
- Risks: Hardcoded endpoint and process-exit-on-connect-failure reduce reuse.
- Study notes: Replace with configurable resolver/socket setup for production-grade code.

### FILE: `sources/security/gnutls/doc/examples/udp.c`
- Purpose: Minimal helper for UDP “connect”/close used by DTLS client example.
- Important symbols/configuration: hardcoded `SERVER 127.0.0.1`, `PORT 5557`; sets DF/PMTU discovery socket options when available.
- Dependencies: POSIX UDP sockets and optional platform MTU socket flags.
- Integration role: Shared DTLS transport setup helper.
- Risks: IPv4-only hardcoding; exits on connect failure; no dynamic MTU/error adaptation.
- Study notes: Good foundation for DTLS testing; expand with runtime endpoint config.

### FILE: `sources/security/gnutls/doc/examples/verify.c`
- Purpose: Verification callback demonstrating `gnutls_certificate_verify_peers` with typed validation data.
- Important symbols/configuration: `gnutls_typed_vdata_st data[2]` for DNS hostname and key-purpose OID (`GNUTLS_KP_TLS_WWW_SERVER`); prints status text.
- Dependencies: GnuTLS certificate verification APIs.
- Integration role: Reusable callback for examples wanting stricter host + EKU checks in one call.
- Risks: Returns generic certificate error on callback failures; assumes session ptr hostname is set by caller.
- Study notes: Key example for modern typed verification inputs versus older manual hostname checks.

