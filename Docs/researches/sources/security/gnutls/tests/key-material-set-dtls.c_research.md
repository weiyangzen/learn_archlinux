# Research: sources/security/gnutls/tests/key-material-set-dtls.c

Source group: `group-026698-9ceeb2392994`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/hpke-tests.c`
- **Purpose:** End-to-end RFC 9180 conformance test for GnuTLS HPKE across many KEM/KDF/AEAD/mode combinations, including export-only mode.
- **Important symbols/config:** `test_hpke()` is the common harness; scenario builders `rfc9180_a11()` … `rfc9180_a74()` define known-answer vectors. Uses modes `BASE/PSK/AUTH/AUTH_PSK`, KEMs `X25519/P256/P521`, AEADs `AES_128_GCM/CHACHA20_POLY1305/AES_256_GCM/EXPORT_ONLY`.
- **Dependencies:** Public HPKE API (`gnutls_hpke_*`), key APIs (`gnutls_privkey/pubkey`), internal test hooks `_gnutls_hpke_set_ikme` and `_gnutls_hpke_get_seq`, plus `utils.h` test helpers.
- **Integration role:** High-value regression guard for interoperability and deterministic behavior (encapsulation output, ciphertext stream, exporter values, sequence advancement).
- **Risks:** Relies on internal/private symbols (fragile against refactors); very large static vectors are maintenance-heavy; export length argument in `gnutls_hpke_export` is hardcoded to `32` instead of using per-case `exporter_length` field.
- **Study notes:** `doit()` gates ChaCha20 test groups behind `!gnutls_fips140_mode_enabled()`, indicating expected FIPS policy differences.

### `sources/security/gnutls/tests/id-on-xmppAddr.c`
- **Purpose:** Verifies decoding of SAN `otherName` type `id-on-xmppAddr` from a PEM certificate fixture.
- **Important symbols/config:** Macro `should_succeed`; expected literal `id_on_xmppAddr`; call to `gnutls_x509_crt_get_subject_alt_name(..., 0, ...)` and check for `GNUTLS_SAN_OTHERNAME_XMPP`.
- **Dependencies:** X.509 APIs, `gnutls_load_file`, `utils.h`, fixture path `certs/id-on-xmppAddr.pem`.
- **Integration role:** Protects ASN.1 parsing/normalization path for XMPP identifiers in SAN.
- **Risks:** Only checks SAN index `0`; fixed 128-byte buffer may miss behavior for longer values.

### `sources/security/gnutls/tests/infoaccess.c`
- **Purpose:** Validates Authority Information Access retrieval API behavior, including success paths and error handling.
- **Important symbols/config:** Embedded PEM cert with OCSP AIA; repeated checks of `gnutls_x509_crt_get_authority_info_access` for `OID`, `GENERALNAME_TYPE`, `URI`, and `OCSP_URI`.
- **Dependencies:** X.509 parser/access APIs, `global_init()` and `fail()` utilities.
- **Integration role:** Regression coverage for AIA parsing, indexing semantics, and returned textual values.
- **Risks:** Uses `memcmp` on constant strings with API-returned length (safe here but brittle style); single-certificate fixture limits coverage breadth.

### `sources/security/gnutls/tests/init_roundtrip.c`
- **Purpose:** Ensures GnuTLS global init/deinit can be performed twice in sequence without failure.
- **Important symbols/config:** `global_init()`, `gnutls_global_deinit()`, optional debug success message.
- **Dependencies:** Test harness `utils.h`.
- **Integration role:** Lifecycle sanity check against regressions like stale global state (historically Gentoo bug referenced).
- **Risks:** Minimal scope; doesn’t test multi-threaded or mixed-object lifetime cases.

### `sources/security/gnutls/tests/insecure_key.c`
- **Purpose:** Confirms certificate validation flags insecure key sizes during handshake verification.
- **Important symbols/config:** Fixed-time callback `mytime`, `test_cli_serv`/`test_cli_serv_vf`, expected status `GNUTLS_CERT_INVALID | GNUTLS_CERT_INSECURE_ALGORITHM`.
- **Dependencies:** Certificate fixtures from `cert-common.h`, handshake test helpers, cert credential APIs.
- **Integration role:** Policy enforcement regression test for rejecting weak certificate keys.
- **Risks:** Time is hard-pinned; assumes fixture semantics remain stable; depends on helper behavior not shown in this file.

### `sources/security/gnutls/tests/iov.c`
- **Purpose:** Unit-test internal iovec block iterator and sync logic (`_gnutls_iov_iter_*`) under varied layouts.
- **Important symbols/config:** `tests[]` table, `exp_st` expected iterator states, `translate()` mutation + `_gnutls_iov_iter_sync()` roundtrip verification.
- **Dependencies:** Internal headers `gnutls_int.h` and `../lib/iov.h`, test utils.
- **Integration role:** Guards low-level record/data-path chunking correctness for scatter-gather buffers.
- **Risks:** Internal API coupling; failures can be subtle if iterator semantics change intentionally.

### `sources/security/gnutls/tests/ip-check.c`
- **Purpose:** Self-test for SAN IP matching against both textual hostname checks and raw binary IP checks.
- **Important symbols/config:** Embedded cert text+PEM (`pem_ips`) with IPv4/IPv6 SAN IPs; calls `gnutls_x509_crt_check_hostname` and `gnutls_x509_crt_check_ip`.
- **Dependencies:** X.509 APIs and parser accepting PEM content with prefixed textual dump.
- **Integration role:** Regression coverage for canonicalization and matching behavior for literal IP identities.
- **Risks:** Fixture includes verbose text before PEM; parser tolerance is implicitly assumed and could hide fixture-format fragility.

### `sources/security/gnutls/tests/ip-utils.c`
- **Purpose:** CMocka unit tests for CIDR conversion to RFC 5280 encoding and CIDR membership checks.
- **Important symbols/config:** Macros `MATCH_FUNC_OK/NOT_OK`, `CIDR_MATCH`, `CIDR_FAIL`; uses internal `ip_in_cidr` via `BUILD_IN_TESTS`.
- **Dependencies:** `cmocka`, `inet_pton`, public `gnutls_x509_cidr_to_rfc5280`, internal `../lib/x509/ip-in-cidr.h`.
- **Integration role:** Low-level deterministic validation of IP/CIDR logic used by certificate constraint checks.
- **Risks:** Skipped entirely on Windows (`exit(77)`); internal header inclusion increases churn risk.

### `sources/security/gnutls/tests/kdf-api.c`
- **Purpose:** Validates HKDF and PBKDF2 API outputs against RFC vectors and checks FIPS operation-state behavior.
- **Important symbols/config:** `test_hkdf`, `test_pbkdf2`, `gnutls_fips140_context_t`, `FIPS_PUSH_CONTEXT/FIPS_POP_CONTEXT`; asserts expand-length upper bound error.
- **Dependencies:** Crypto APIs (`gnutls_hkdf_*`, `gnutls_pbkdf2`), hex encode/decode helpers, FIPS context helpers from `utils.h`.
- **Integration role:** API correctness + compliance signaling test for non-approved vs error states.
- **Risks:** `is_mac_algo_hmac_approved_in_fips()` is currently unused; fixed `MAX_BUF` and hand-coded expectations can limit extensibility.

### `sources/security/gnutls/tests/key-export-pkcs8.c`
- **Purpose:** Verifies PKCS#8 export works after importing raw key components for multiple algorithms.
- **Important symbols/config:** Raw component fixtures for DSA/RSA/ECC/Ed25519/GOST; per-algo checks `check_dsa/rsa/ecc/ed25519/gost`.
- **Dependencies:** X.509 private-key raw import APIs and `gnutls_x509_privkey_export2_pkcs8`; optional `ENABLE_GOST`.
- **Integration role:** Ensures serialization path supports algorithm-specific key material forms.
- **Risks:** Prints exported ECC PEM to stderr (noisy in tests); many static fixtures increase maintenance burden.

### `sources/security/gnutls/tests/key-import-export.c`
- **Purpose:** Comprehensive import/export roundtrip and parameter-verification tests for x509/abstract privkey/pubkey APIs.
- **Important symbols/config:** Extensive fixed vectors; comparison helpers (`CMP`, `CMP_NO_LZ`); coverage for RSA optional params, DSA/ECC/Ed25519/GOST raw paths, X9.62 export/import, `GNUTLS_EXPORT_FLAG_NO_LZ`.
- **Dependencies:** `cert-common.h` fixtures, privkey/pubkey/x509 APIs, optional `ENABLE_DSA`/`ENABLE_GOST`.
- **Integration role:** Core regression suite for key material handling correctness and compatibility across API layers.
- **Risks:** Very broad and brittle to formatting/encoding changes; includes HPKE-related pubkey-derivation tests tied to RFC9180 vectors, so failures may conflate subsystems.

### `sources/security/gnutls/tests/key-material-dtls.c`
- **Purpose:** DTLS handshake test validating `gnutls_record_get_state()` key material/sequence numbers against PRF-derived expectations.
- **Important symbols/config:** Forked client/server over `socketpair`; anonymous DH/ECDH cipher suite with DTLS1.0 + AES-128-CBC/SHA1; checks read/write sequence counters and key blocks.
- **Dependencies:** DTLS APIs, anonymous credentials, test harness transport shims, `pkcs3` DH params from `utils.h`.
- **Integration role:** Protects record-layer state export behavior in DTLS (including epoch/sequence semantics).
- **Risks:** Uses legacy ciphers and DTLS1.0 only; compile-time skipped on Windows or without `ENABLE_ALPN`.

### `sources/security/gnutls/tests/key-material-set-dtls.c`
- **Purpose:** Tests `gnutls_record_set_state()` correctness on DTLS, especially sliding-window reset behavior.
- **Important symbols/config:** Client/server save initial seq state, exchange ~96 packets to move window, send `"reset"`, restore state, then verify `"ping"/"pong"` succeeds.
- **Dependencies:** DTLS APIs, anon credentials, socketpair/fork process harness.
- **Integration role:** Regression coverage for explicit DTLS record state rewinding/restoration logic.
- **Risks:** Timing/retransmission-sensitive; skipped on Windows or without `ENABLE_ALPN`; behavior tightly tied to DTLS window assumptions.

### `sources/security/gnutls/tests/key-openssl.c`
- **Purpose:** Exercises OpenSSL-style encrypted key import, password and pin-callback behavior, and malformed-input resilience.
- **Important symbols/config:** Multiple PEM fixtures (`DES-EDE3-CBC`, `AES-128-CBC`, lowercase IV hex); callback variants `good_pwd_cb`/`bad_pwd_cb`; huge newline-filled stress case expects `GNUTLS_E_BASE64_DECODING_ERROR`.
- **Dependencies:** `gnutls_x509_privkey_import_openssl`, `gnutls_x509_privkey_import2`, pin callback API.
- **Integration role:** Compatibility and robustness test for PEM decryption/parser edge cases.
- **Risks:** Allocates ~1GB buffer for fuzz-like newline test (resource-heavy/flaky under constrained environments); skipped in FIPS mode.

### `sources/security/gnutls/tests/key-usage-ecdhe-rsa.c`
- **Purpose:** Ensures key-usage violations are detected for ECDHE-RSA when server cert is restricted to key encipherment use.
- **Important symbols/config:** Two scenarios: server-side handshake rejection (`GNUTLS_E_NO_CIPHER_SUITES`) and client-side cert usage rejection (`GNUTLS_E_KEY_USAGE_VIOLATION` with `%DEBUG_ALLOW_KEY_USAGE_VIOLATIONS` on server).
- **Dependencies:** In-memory transport helpers from `eagain-common.h`, fixture certs, credential callback path (`cert_callback`) using `gnutls_pcert` + `gnutls_privkey`.
- **Integration role:** Validates key usage enforcement both during ciphersuite selection and peer verification stages.
- **Risks:** Debug-priority flag usage is test-specific and could be brittle across priority-string changes; static global key/cert callback state requires careful cleanup.

