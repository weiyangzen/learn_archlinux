# Research: sources/security/gnutls/tests/tls12-rehandshake-cert-auto.c

Source group: `group-026706-13dcc2b747b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/security/gnutls/tests/tls-force-ems.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-force-ems.c)
- **Purpose:** Verifies Extended Master Secret (EMS) negotiation behavior, especially when forced/disabled and under FIPS mode.
- **Key symbols/config:** `try()`, `AES_GCM`, `%FORCE_SESSION_HASH`, `%NO_SESSION_HASH`, `FIPS_PUSH_CONTEXT/FIPS_POP_CONTEXT`, `HANDSHAKE_EXPECT`.
- **Dependencies/integration:** Uses `eagain-common.h` in-memory transport macros and `cert-common.h` test certs; driven by `doit()` in GnuTLS test runner.
- **Risks/study notes:** Expected client/server error-code ordering changes between FIPS and non-FIPS; this test encodes that subtle asymmetry explicitly.

### [sources/security/gnutls/tests/tls-force-etm.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-force-etm.c)
- **Purpose:** Tests Encrypt-then-MAC (EtM) negotiation and failure paths when `%FORCE_ETM` / `%NO_ETM` are used.
- **Key symbols/config:** `tests[]` matrix, `gnutls_session_etm_status()`, `GNUTLS_SFLAGS_ETM`, CBC vs GCM priority strings.
- **Dependencies/integration:** Real `socketpair+fork` client/server harness; uses `utils.h` + `cert-common.h`; skipped on Windows.
- **Risks/study notes:** Error expectations include transport-side effects (`PREMATURE_TERMINATION`) and can be timing-sensitive in parent/child flows.

### [sources/security/gnutls/tests/tls-neg-ext-key.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-neg-ext-key.c)
- **Purpose:** Validates TLS negotiation using externally provided private-key callbacks via `gnutls_privkey_import_ext2()`.
- **Key symbols/config:** `load_virt_privkey()`, `key_cb_sign_func()`, `try_with_key()`, `tests[]` covering RSA/ECDSA/RSA-PSS/Ed25519 and expected import/server failures.
- **Dependencies/integration:** Uses `gnutls_pcert_list_import_x509_raw` + `gnutls_certificate_set_key`; handshake via eagain test transport.
- **Risks/study notes:** Callback signs hash with TLS1 RSA flag path only; unsupported PK/sig combinations intentionally trigger `GNUTLS_E_INVALID_REQUEST`.

### [sources/security/gnutls/tests/tls-neg-ext4-key.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-neg-ext4-key.c)
- **Purpose:** Similar to ext2 test, but for richer `gnutls_privkey_import_ext4()` callback surface (sign-data/sign-hash/decrypt/info).
- **Key symbols/config:** `key_cb_info_func`, `key_cb_sign_data_func`, `key_cb_sign_hash_func`, `key_cb_decrypt_func`, broad TLS1.0–1.3 `tests[]`.
- **Dependencies/integration:** Same eagain in-memory handshake harness and certificate plumbing.
- **Risks/study notes:** Correct metadata reporting in `key_cb_info_func` is critical; wrong PK/sig capability signals can mis-negotiate or fail unexpectedly.

### [sources/security/gnutls/tests/tls-pthread.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-pthread.c)
- **Purpose:** Checks thread-safety pattern where one thread sends while another receives on the same session.
- **Key symbols/config:** `recv_thread()`, `do_thread_stuff()`, `do_reflect_stuff()`, flags `FLAG_CLI_DO_THREADS`, `FLAG_FALSE_START`, `FLAG_EARLY_START`.
- **Dependencies/integration:** `fork` splits client/server; `pthread` splits send/recv role; multiple protocol variants and start modes.
- **Risks/study notes:** Concurrency test can expose race-dependent regressions; behavior depends on non-blocking retry loops and orderly EOF handling.

### [sources/security/gnutls/tests/tls-record-size-limit-asym.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-record-size-limit-asym.c)
- **Purpose:** Verifies asymmetric `gnutls_record_set_max_recv_size()` behavior between client and server.
- **Key symbols/config:** `tests[]` with per-side max sizes and expected `error/size`; `start()` sends over-limit and boundary records both directions.
- **Dependencies/integration:** eagain transport + cert setup; covers TLS1.2, TLS1.3, and `NORMAL`.
- **Risks/study notes:** Easy to confuse local max-recv vs peer send-clamp semantics; test asserts both directions explicitly.

### [sources/security/gnutls/tests/tls-record-size-limit.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-record-size-limit.c)
- **Purpose:** Tests max record size APIs plus wire-level extension advertisement/parsing (`max_record_size` and `record_size_limit`).
- **Key symbols/config:** `handshake_callback()`, `ext_callback()`, `check_exts()`, macros `SKIP8/SKIP16`, `SERVER_PUSH_ADD`.
- **Dependencies/integration:** Hooks into handshake messages via `gnutls_handshake_set_hook_function`; parses raw extensions with `gnutls_ext_raw_parse`.
- **Risks/study notes:** Manual offset parsing of ClientHello/ServerHello is brittle to format assumptions; this is a low-level regression guard.

### [sources/security/gnutls/tests/tls-session-ext-override.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-session-ext-override.c)
- **Purpose:** Confirms session-level extension registration can override internal extension IDs when override flag is used.
- **Key symbols/config:** `gnutls_session_ext_register(...GNUTLS_EXT_FLAG_OVERRIDE_INTERNAL)`, `overridden_extension` (tested with `1`, `21`), ext send/recv callbacks.
- **Dependencies/integration:** `fork+socketpair` client/server; callback stores custom session data via `gnutls_ext_set_data`.
- **Risks/study notes:** Overriding built-in extension IDs is intentionally dangerous; this test ensures API behavior but not protocol safety of such overrides.

### [sources/security/gnutls/tests/tls-session-ext-register.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-session-ext-register.c)
- **Purpose:** Exercises custom per-session TLS extension registration and phase flags for TLS1.2/TLS1.3 hello messages.
- **Key symbols/config:** `TLSEXT_TYPE_SAMPLE`, `TLSEXT_TYPE_IGN`, flag combos (`CLIENT_HELLO`, `TLS12_SERVER_HELLO`, `TLS13_SERVER_HELLO`), `try()/try_common()`.
- **Dependencies/integration:** Uses `gnutls_ext_get_name2`, `gnutls_ext_get_data`, and a stress loop registering many global extensions.
- **Risks/study notes:** Expected handshake failures are part of validation; extension capacity limits are implementation-dependent and may change over time.

### [sources/security/gnutls/tests/tls-session-supplemental.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-session-supplemental.c)
- **Purpose:** Tests supplemental data exchange using **session-level** supplemental registration API.
- **Key symbols/config:** `gnutls_session_supplemental_register`, `gnutls_supplemental_send/recv`, `TLS_SUPPLEMENTALDATATYPE_SAMPLE`, `server_only` mode.
- **Dependencies/integration:** Forked client/server handshake with priority variants including TLS1.3+TLS1.2.
- **Risks/study notes:** Supplemental data is treated as TLS1.2-era behavior; `server_only` path asserts fallback expectations rather than extension exchange.

### [sources/security/gnutls/tests/tls-supplemental.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-supplemental.c)
- **Purpose:** Similar supplemental-data test, but using **global** registration (`gnutls_supplemental_register`).
- **Key symbols/config:** same sample data callbacks, `_gnutls_supplemental_deinit()` call, `server_only` mode.
- **Dependencies/integration:** `fork+socketpair`; integrates internal deinit hook.
- **Risks/study notes:** Uses an internal symbol and has a suspicious `registered` toggle pattern; useful for regression but not exemplar API style.

### [sources/security/gnutls/tests/tls-with-seccomp.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls-with-seccomp.c)
- **Purpose:** Validates TLS handshake/data path still works after applying seccomp syscall restrictions.
- **Key symbols/config:** `disable_system_calls()`, `run()` over TLS1.2/TLS1.3/default priority, `terminate()` watchdog.
- **Dependencies/integration:** Requires `HAVE_LIBSECCOMP`; skipped on Win/no-seccomp; forked socketpair client/server.
- **Risks/study notes:** Environment/policy dependent; failures may reflect seccomp profile incompatibility rather than TLS logic.

### [sources/security/gnutls/tests/tls10-cert-key-exchange.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls10-cert-key-exchange.c)
- **Purpose:** TLS1.0 certificate/key-exchange compatibility sweep.
- **Key symbols/config:** `try_x509`, `try_x509_cli`, `try_with_key`; modes for no client cert / `USE_CERT` / `ASK_CERT`.
- **Dependencies/integration:** Delegates core logic to `common-cert-key-exchange.h`.
- **Risks/study notes:** Legacy TLS1.0 and legacy KX paths may be policy-disabled in hardened builds/FIPS.

### [sources/security/gnutls/tests/tls10-cipher-neg.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls10-cipher-neg.c)
- **Purpose:** TLS1.0 cipher negotiation matrix with server-vs-client precedence behavior.
- **Key symbols/config:** `tests[]` (`AES-128-CBC`, `3DES`, `ARCFOUR`), `%SERVER_PRECEDENCE`, `not_on_fips`.
- **Dependencies/integration:** Uses shared `cipher-neg-common.c` test driver.
- **Risks/study notes:** Includes weak/obsolete ciphers; expected skips in FIPS/policy-constrained builds.

### [sources/security/gnutls/tests/tls10-prf.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls10-prf.c)
- **Purpose:** Unit-tests TLS1.0 PRF (`MD5+SHA1`) internal implementation against known vectors.
- **Key symbols/config:** internal `_gnutls_prf_raw`, `MATCH_FUNC` macro, cmocka test cases.
- **Dependencies/integration:** Depends on `cmocka` and helper hex parsers (`hex.h`).
- **Risks/study notes:** Tests internal ABI (`_gnutls_*`), so refactors can break linkage even if public behavior unchanged.

### [sources/security/gnutls/tests/tls10-server-kx-neg.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls10-server-kx-neg.c)
- **Purpose:** Exhaustive TLS1.0 server KX negotiation vs credential availability and parameter combinations.
- **Key symbols/config:** large `tests[]` with flags (`have_cert_cred`, `have_psk_cred`, `have_*_cert`, `have_*_dh_params`) and expected return codes.
- **Dependencies/integration:** Uses shared `server-kx-neg-common.c` execution harness.
- **Risks/study notes:** High combinatorial coverage but fragile expected codes if policy defaults change.

### [sources/security/gnutls/tests/tls11-cert-key-exchange.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls11-cert-key-exchange.c)
- **Purpose:** TLS1.1 counterpart of cert/KX matrix, including a negative RSA-PSS setup.
- **Key symbols/config:** helper calls from `common-cert-key-exchange.h`; explicit `try_with_key_fail` illegal config case.
- **Dependencies/integration:** Same harness model as TLS1.0/1.2 variants.
- **Risks/study notes:** TLS1.1 is deprecated in many policies; negative case checks unwanted-algorithm path.

### [sources/security/gnutls/tests/tls11-cipher-neg.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls11-cipher-neg.c)
- **Purpose:** TLS1.1 cipher negotiation and precedence test matrix.
- **Key symbols/config:** `tests[]` for AES/3DES/ARCFOUR with server/client precedence toggles.
- **Dependencies/integration:** Shared `cipher-neg-common.c`.
- **Risks/study notes:** Legacy cipher coverage mainly regression-oriented; many cases are security-obsolete.

### [sources/security/gnutls/tests/tls11-server-kx-neg.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls11-server-kx-neg.c)
- **Purpose:** TLS1.1 server KX/credential compatibility matrix.
- **Key symbols/config:** same flag pattern as TLS1.0 KX test with TLS1.1 priority strings.
- **Dependencies/integration:** Shared `server-kx-neg-common.c`.
- **Risks/study notes:** Very broad expected-error coverage; behavior can shift with algorithm-policy tightening.

### [sources/security/gnutls/tests/tls12-anon-upgrade.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-anon-upgrade.c)
- **Purpose:** Tests rehandshake upgrade from anonymous TLS1.2 KX to certificate-based KX.
- **Key symbols/config:** inline PEM cert/key blobs, initial ANON-ECDH handshake, then `gnutls_priority_set_direct` + second handshake.
- **Dependencies/integration:** eagain transport; checks negotiated KX and cert-chain visibility after upgrade.
- **Risks/study notes:** Uses legacy cipher preference (`ARCFOUR-128`) in client prio; modern policy may reject.

### [sources/security/gnutls/tests/tls12-cert-key-exchange.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-cert-key-exchange.c)
- **Purpose:** Major TLS1.2 cert/KX/signature negotiation suite for X.509 and Raw Public Key.
- **Key symbols/config:** extensive calls to `try_x509*`, `try_rawpk*`, `try_with_key_fail`; covers RSA-PSS, Ed25519, key-usage violations, optional GOST block.
- **Dependencies/integration:** Relies heavily on `common-cert-key-exchange.h`, `cert-common.h`, optional `ENABLE_GOST`.
- **Risks/study notes:** One of the highest-value compatibility guards; also high maintenance due policy/cert/sig evolution.

### [sources/security/gnutls/tests/tls12-cipher-neg.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-cipher-neg.c)
- **Purpose:** TLS1.2 cipher negotiation matrix across AEAD and legacy ciphers, with expected textual suite descriptors.
- **Key symbols/config:** `tests[]` includes `desc` fields, `%SERVER_PRECEDENCE`, `not_on_fips`.
- **Dependencies/integration:** Shared `cipher-neg-common.c` driver likely validates both cipher enum and human-readable description.
- **Risks/study notes:** Includes NULL/RC4/3DES coverage for regression; heavily policy-dependent.

### [sources/security/gnutls/tests/tls12-ffdhe.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-ffdhe.c)
- **Purpose:** Verifies TLS1.2 finite-field DH group negotiation, including RFC7919 FFDHE groups and mixed ECDHE/DHE priority cases.
- **Key symbols/config:** `tests[]` with expected `group`; checks `gnutls_group_get()` and `GNUTLS_SFLAGS_RFC7919`.
- **Dependencies/integration:** Uses ANON/PSK/CERT credential variants and eagain handshake harness.
- **Risks/study notes:** Group-selection assertions are sensitive to priority ordering and library policy defaults.

### [sources/security/gnutls/tests/tls12-invalid-key-exchanges.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-invalid-key-exchanges.c)
- **Purpose:** Negative TLS1.2 tests for invalid signature algorithm negotiation (notably TLS1.3-only ECDSA named-curve sigs).
- **Key symbols/config:** `try_with_key()` custom handshake with explicit expected server/client error codes.
- **Dependencies/integration:** Uses anon+cert credential setup and eagain transport.
- **Risks/study notes:** Focused regression for algorithm-compatibility boundary between TLS1.2 and TLS1.3 naming semantics.

### [sources/security/gnutls/tests/tls12-max-record.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-max-record.c)
- **Purpose:** Basic TLS1.2 max record size behavior test.
- **Key symbols/config:** client `gnutls_record_set_max_size(512)`, push macro `SERVER_PUSH_ADD` enforcing wire length bound.
- **Dependencies/integration:** eagain transport with cert trust.
- **Risks/study notes:** Narrow scenario (single limit value); complementary to broader record-size-limit tests.

### [sources/security/gnutls/tests/tls12-prf.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-prf.c)
- **Purpose:** Unit-tests TLS1.2 PRF output for SHA-256/SHA-384 (and optional GOST PRFs).
- **Key symbols/config:** `_gnutls_prf_raw`, `MATCH_FUNC` vectors, `ENABLE_GOST` conditional tests.
- **Dependencies/integration:** cmocka + vector parsing helpers.
- **Risks/study notes:** Internal-function linkage test; optional GOST vectors provide extra coverage where enabled.

### [sources/security/gnutls/tests/tls12-rehandshake-cert-2.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-rehandshake-cert-2.c)
- **Purpose:** Forked integration test for server- and client-initiated TLS1.1/1.2 rehandshake refusal/application-data interplay.
- **Key symbols/config:** two `test` modes in `start()`, assertions on `GNUTLS_E_REHANDSHAKE` and `GNUTLS_E_GOT_APPLICATION_DATA`.
- **Dependencies/integration:** `socketpair+fork`, anon+cert creds.
- **Risks/study notes:** Rehandshake behavior is subtle and historically buggy; this is a targeted protocol-state machine guard.

### [sources/security/gnutls/tests/tls12-rehandshake-cert-3.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-rehandshake-cert-3.c)
- **Purpose:** Validates repeated client-initiated rehandshake (`MAX_REHANDSHAKES=16`) where server changes cert request policy after first handshake.
- **Key symbols/config:** `gnutls_certificate_server_set_request(...REQUIRE -> IGNORE)`, looped handshake on `GNUTLS_E_REHANDSHAKE`.
- **Dependencies/integration:** forked client/server process model.
- **Risks/study notes:** Good stress for repeated renegotiation state cleanup and cert-request transitions.

### [sources/security/gnutls/tests/tls12-rehandshake-cert-auto.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-rehandshake-cert-auto.c)
- **Purpose:** Tests transparent client handling of server-initiated rehandshake via `GNUTLS_AUTO_REAUTH`.
- **Key symbols/config:** client session init flags `GNUTLS_CLIENT | GNUTLS_AUTO_REAUTH`, server does explicit `gnutls_rehandshake()+gnutls_handshake()`.
- **Dependencies/integration:** forked socketpair anon+cert credentials.
- **Risks/study notes:** Auto-reauth hides rehandshake events from app layer; this ensures no deadlock/regression in automatic path.

### [sources/security/gnutls/tests/tls12-rehandshake-cert.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-rehandshake-cert.c)
- **Purpose:** cmocka-based in-memory test of server-initiated rehandshake, including case with app-data during renegotiation.
- **Key symbols/config:** `test_rehandshake(...appdata)`, `MAX_REHANDSHAKES`, assertions on `GNUTLS_E_REHANDSHAKE` and `GNUTLS_E_GOT_APPLICATION_DATA`.
- **Dependencies/integration:** uses `cmocka-common.h` + eagain buffers (`reset_buffers`, push/pull callbacks).
- **Risks/study notes:** Tight state-machine assertions make it a strong regression signal for renegotiation logic changes.

### [sources/security/gnutls/tests/tls12-rehandshake-set-prio.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-rehandshake-set-prio.c)
- **Purpose:** Regression test for changing client priority string mid-session (to include TLS1.3) and still succeeding with TLS1.2 rehandshake.
- **Key symbols/config:** looped `gnutls_rehandshake(server)`; client runs `gnutls_priority_set_direct(client, "NORMAL", NULL)` before each handshake.
- **Dependencies/integration:** eagain in-memory harness; references historical bug (`1634736`) in file comment.
- **Risks/study notes:** Protects against session version/priorities cross-contamination between initial and renegotiated handshakes.

### [sources/security/gnutls/tests/tls12-rehandshake-ticket.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/tls12-rehandshake-ticket.c)
- **Purpose:** Tests TLS1.1/1.2 rehandshake with session tickets enabled, then disabled mid-session on server.
- **Key symbols/config:** `gnutls_session_ticket_enable_server`, internal `_gnutls_session_ticket_disable_server`, server-initiated rehandshake.
- **Dependencies/integration:** eagain transport, mutual cert auth setup, ticket key generation/free.
- **Risks/study notes:** Uses internal disable function (`_gnutls_*`), so it is tightly coupled to library internals and good for regression detection after ticket-state refactors.

