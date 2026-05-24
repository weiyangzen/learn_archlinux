# Research: sources/security/openssl/test/tls13groupselection_test.c

Source group: `group-027105-846945f192f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/tls-provider.c`
- **Purpose:** Test-only OpenSSL provider implementing dummy TLS key exchange/KEM/signature plus keymgmt/encoder/decoder paths to exercise provider-TLS integration end-to-end.
- **Key symbols/config:** `XORKEY`, `PROV_XOR_CTX`, `PROV_XORKEMKEX_CTX`, `PROV_XORSIG_CTX`; fake groups (`xorgroup`, `xorkemgroup`), fake sigalgs (`xorhmacsig`, `xorhmacsha2sig`, `xorhmacsig12`), `private_constant`, many `OSSL_DISPATCH`/`OSSL_ALGORITHM` tables, `MAKE_ENCODER` / `MAKE_DECODER` macros.
- **Dependencies:** Heavy OpenSSL core/provider APIs (`core_dispatch`, `params`, `provider`, encoder/decoder/signature/keymgmt ops), ASN.1/X509/PKCS8 helpers, internal headers (`refcount`, `asn1`, `nelem`).
- **Integration role:** Dynamically registers TLS capabilities (`TLS-GROUP`, `TLS-SIGALG`), randomized private-use IDs, and custom OIDs/sigids in `tls_provider_init`; supports import/export + DER/PEM encode/decode so tests can generate/use keys/certs with provider-managed key types.
- **Risks:** Intentionally insecure algorithms; global mutable state (`dummy_group_names`, randomized ID memory) may be fragile under parallel test patterns; encoders/decoders are complex macro-generated code paths that are easy to regress.
- **Study notes:** Trace lifecycle by operation class: keymgmt (`xor_gen/import/export`) -> KEX/KEM (`xor_derive`/encap/decap) -> signature -> encoder/decoder; inspect `tls_prov_get_capabilities()` and `tls_provider_init()` first.

### `sources/security/openssl/test/tls13ccstest.c`
- **Purpose:** Verifies TLS 1.3 CCS behavior across normal, HRR, and early-data handshakes, including middlebox-compat toggles.
- **Key symbols/config:** Custom BIO filter (`watchccs_*`) parses raw TLS records and tracks globals: `sccsseen`, `ccsaftersh`, `ccsbeforesh`, `badccs`, `badvers`, `badsessid`; 12-case matrix in `test_tls13ccs()`.
- **Dependencies:** `ssltestlib` harness, `PACKET` parser utilities, OpenSSL SSL APIs.
- **Integration role:** Inserts filter BIOs between peers to validate wire-level ordering/version/session-id constraints not visible from high-level API only.
- **Risks:** Assumes full TLS records per write call; uses global mutable counters (single-test-thread expectation).
- **Study notes:** Case mapping is central: tests `0-11` differ by HRR/early-data and client/server `SSL_OP_ENABLE_MIDDLEBOX_COMPAT`.

### `sources/security/openssl/test/tls13encryptiontest.c`
- **Purpose:** Checks TLS 1.3 record encrypt/decrypt against known vectors.
- **Key symbols/config:** `RECORD_DATA refdata[]`, `multihexstr2buf()`, `load_record()`, `test_record()`, loop in `test_tls13_encryption()`.
- **Dependencies:** Internal record-layer APIs (`ossl_tls_record_method`, `record_local.h`, `recordmethod.h`) and EVP AES-GCM.
- **Integration role:** Validates low-level record-layer cipher path independent of full handshake.
- **Risks:** Tightly coupled to internal record interfaces and fixed vector assumptions; failures may reflect internal API changes rather than protocol bugs.
- **Study notes:** Each vector is tested both directions (encrypt then decrypt) with explicit sequence/IV/key setup.

### `sources/security/openssl/test/tls13groupselection_test.c`
- **Purpose:** Data-driven validation of TLS 1.3 group list syntax, negotiation outcomes, and HRR vs SH behavior.
- **Key symbols/config:** `tls13groupselection_tests[]` (56 scenarios), `SERVER_PREFERENCE`/`CLIENT_PREFERENCE`, expected markers `SYNTAX_FAILURE`/`NEGOTIATION_FAILURE`, callback `server_response_check_cb`.
- **Dependencies:** SSL test harness (`ssltestlib`), OpenSSL group APIs (`SSL_set1_groups_list`, `SSL_get_negotiated_group`, `SSL_group_to_name`).
- **Integration role:** Exercises parser semantics (`*`, `?`, `-`, `/`, `DEFAULT`), tuple inheritance/removal behavior, and server preference logic on both SSL and SSL_CTX surfaces.
- **Risks:** Assertions depend on specific default group composition (`TEST_DEFLT`), so default-list changes can break expectations.
- **Study notes:** `tls13groupselection_test()` intentionally runs each case twice (`WORK_ON_SSL_OBJECT` and `WORK_ON_CONTEXT`).

### `sources/security/openssl/test/tls13secretstest.c`
- **Purpose:** Verifies TLS 1.3 secret schedule derivation (early, handshake, master, traffic secrets/keys/IVs) against vectors.
- **Key symbols/config:** Static vector buffers (`early_secret`, `handshake_secret`, `client_hts`, etc.), `test_secret()`, `full_hash` toggle.
- **Dependencies:** Internal TLS APIs (`ssl_local.h`, `ssl_unwrap.h`) and many mocked SSL internals in-file to isolate secret derivation.
- **Integration role:** Unit-level correctness check for HKDF-based secret derivation independent of full state machine.
- **Risks:** Mocked functions may diverge from real behavior over time; this test intentionally bypasses much of runtime wiring.
- **Study notes:** `full_hash` switch simulates handshake transcript progression before `tls13_generate_master_secret()` checks.

### `sources/security/openssl/test/tls13tickettest.c`
- **Purpose:** Tests session ticket issuance/resumption behavior in TLS 1.2/1.3 across enable/disable/cache/num_tickets/ciphersuite-mismatch scenarios.
- **Key symbols/config:** `struct stats`, message parsers `parse_ch_exts`/`parse_sh_exts`, callbacks (`sess_new_cb`, `msg_cb`, `info_cb`), test cases `test_tls12_*` and `test_tls13_*`.
- **Dependencies:** SSL APIs, `PACKET` parser, `ssltestlib`.
- **Integration role:** Observes handshake messages/extensions and session callbacks to verify policy behavior (NST count, reuse success/failure, extension presence).
- **Risks:** Asserts exact ticket counts (`1`, `2`, etc.) and specific extension observations; behavior changes in ticket timing/policy could require updates.
- **Study notes:** `ticket_disable()` combines `SSL_OP_NO_TICKET` + `SSL_SESS_CACHE_OFF` as the “hard disable” policy under test.

### `sources/security/openssl/test/trace_api_test.c`
- **Purpose:** Validates trace category mapping and trace output/callback behavior.
- **Key symbols/config:** `test_trace_categories()`, `test_trace_channel()`, `test_trace_callback()`, constants for expected formatted trace output.
- **Dependencies:** `openssl/trace.h`, BIO memory channel, testutil framework.
- **Integration role:** Ensures category-name/number API consistency and verifies prefix/suffix/string limiting/masking behavior in trace emission.
- **Risks:** Output-format assertions are strict; minor formatting changes can break tests.
- **Study notes:** Trace channel tests are compiled only when tracing is enabled (`!OPENSSL_NO_TRACE`).

### `sources/security/openssl/test/uitest.c`
- **Purpose:** Tests UI password input flow for both legacy PEM callback wrapping and current apps UI method.
- **Key symbols/config:** `test_pem_password_cb`, `test_old`, `test_new_ui`.
- **Dependencies:** UI APIs (`UI_UTIL_wrap_read_pem_callback`, `UI_process`), apps UI helpers (`apps_ui.h`), testutil.
- **Integration role:** Guards compatibility between old-style callbacks and newer UI abstraction.
- **Risks:** Small surface; mostly regression protection for callback plumbing.
- **Study notes:** `test_old` verifies callback userdata propagation via `UI_add_user_data`.

### `sources/security/openssl/test/upcallstest.c`
- **Purpose:** Tests provider-to-core upcalls for dynamic OID/sigid registration and lookup.
- **Key symbols/config:** Builtin provider init `obj_provider_init`, OID constants (`SIG_OID`, `DIGEST_OID`, etc.), `obj_create_test()`.
- **Dependencies:** Provider framework, object database APIs (`OBJ_txt2nid`, `OBJ_find_sigid_algs`, `OBJ_find_sigid_by_algs`).
- **Integration role:** Confirms provider-created algorithm identifiers become visible and queryable in libctx object tables, including digestless signature IDs.
- **Risks:** Subtle compatibility with object lookup semantics; includes negative test for invalid digest name acceptance.
- **Study notes:** Good reference for minimal builtin-provider wiring in tests.

### `sources/security/openssl/test/user_property_test.c`
- **Purpose:** Verifies interaction of default property queries with provider loading and fetch timing.
- **Key symbols/config:** `MYPROPERTIES` (`foo.bar=yes`), minimal digest provider (`testprovmd`), `test_default_props_and_providers()` with four ordering modes.
- **Dependencies:** Provider/EVP fetch/property APIs.
- **Integration role:** Confirms property resolution works whether defaults are set before provider load, after load, or after first fetch (with refetch).
- **Risks:** Fetch-cache behavior assumptions can become brittle if property cache rules change.
- **Study notes:** Pattern demonstrates how to build a tiny test provider advertising one algorithm + property string.

### `sources/security/openssl/test/v3-cert1.pem`
- **Purpose:** Static X.509 certificate fixture for v3/x509 extension tests.
- **Important content:** PEM-encoded legacy certificate with older signature algorithm and vintage subject fields.
- **Dependencies/integration:** Consumed by test binaries expecting certificate-file input (e.g., path length / extension parsing tests).
- **Risks:** Fixture is opaque; failures usually indicate parser/validation behavior changes, not fixture edits.
- **Study notes:** Treat as immutable test vector.

### `sources/security/openssl/test/v3-cert2.pem`
- **Purpose:** Second PEM certificate fixture for X.509 extension/name tests.
- **Important content:** Demo-style subject/issuer data and email-containing subject attributes.
- **Dependencies/integration:** Used where multiple certificate inputs or comparison scenarios are needed.
- **Risks:** Same as other fixtures: regressions may be semantic shifts in parser/validator.
- **Study notes:** Keep paired with tests that assume exact encoded content.

### `sources/security/openssl/test/v3_ca_exts.cnf`
- **Purpose:** Minimal OpenSSL config fragment defining CA extension set.
- **Important config:** `basicConstraints=critical, CA:true`, `keyUsage=cRLSign,keyCertSign`, `subjectKeyIdentifier=hash`, `authorityKeyIdentifier=keyid:always`.
- **Dependencies/integration:** Used in tests that invoke X509v3 extension parsing/building from config.
- **Risks:** Config syntax is strict; tiny edits can alter extension criticality/semantics.
- **Study notes:** Represents canonical CA extension profile for test generation.

### `sources/security/openssl/test/v3ext.c`
- **Purpose:** Regression tests for X.509v3 extension handling, especially RFC3779 AS/IP resources plus pathlen and syntax checks.
- **Key symbols/config:** `test_pathlen`, `test_asid`, `test_addr_ranges`, `test_addr_fam_len`, `test_ext_syntax`, `test_addr_subset`; data tables `ranges[]` and `extvalues[]`.
- **Dependencies:** X509/X509V3 APIs, ASN.1 helpers, config parser (`NCONF_*`), RFC3779 structures (`ASIdentifiers`, `IPAddrBlocks`).
- **Integration role:** Exercises canonicalization, subset logic, malformed-family rejection, and parser acceptance/rejection boundaries.
- **Risks:** Feature-gated (`OPENSSL_NO_RFC3779`); many edge-case assertions are sensitive to parser/canonicalizer behavior changes.
- **Study notes:** `test_ext_syntax()` is a useful corpus for accepted vs rejected `sbgp-ipAddrBlock` strings.

### `sources/security/openssl/test/v3nametest.c`
- **Purpose:** Validates hostname/email name matching behavior and `GENERAL_NAME_cmp` correctness (including regression coverage for CVE-2023-0286).
- **Key symbols/config:** Large `names[]` corpus, explicit `exceptions[]` allowlist, cert-building helpers (`set_cn*`, `set_altname_*`), `test_GENERAL_NAME_cmp()` with DER-encoded fixtures.
- **Dependencies:** X509/X509V3 APIs; deprecated interfaces guarded by `!OPENSSL_NO_DEPRECATED_4_1`.
- **Integration role:** Protects compatibility of `X509_check_host`, `X509_check_email`, wildcard/IDNA edge behavior, and GENERAL_NAME comparison semantics.
- **Risks:** Behavior is partly policy-driven and exception-list-based; changes in matching rules can require curated exception updates.
- **Study notes:** The DER fixture matrix intentionally compares distinct pointer instances to test value-based equality, not pointer identity.

