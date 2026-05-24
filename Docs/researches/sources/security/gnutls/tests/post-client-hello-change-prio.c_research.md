# Research: sources/security/gnutls/tests/post-client-hello-change-prio.c

Source group: `group-026701-f7376d157a04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/ocsp.c`
- **Purpose:** End-to-end OCSP API regression test: invalid-arg handling, request/response parse/print/export, nonce handling, response signature verification, EKU validation, and long-response verification.
- **Important symbols/config:** Large DER test vectors (`REQ1`, `RESP1/2/3`, `BLOG_RESP`, `long_resp`), fixed-time hook (`mytime`, `_then`), expected print strings (`REQ1INFO`, `RESP*INFO`), and scenario functions (`ocsp_invalid_calls`, `req_parse`, `resp_import`, `resp_verify`, `truncated_eku_check`, `long_resp_check`).
- **Dependencies:** `gnutls/ocsp.h`, `gnutls/x509.h`, trust-list APIs, test harness in `utils.h`; behavior depends on ASN.1 stack correctness (comment references libtasn1 updates).
- **Integration role:** High-value compatibility/security regression coverage for OCSP processing and verification semantics in libgnutls.
- **Risks/study notes:** Very brittle by design (exact string and byte comparisons), heavy static fixtures, time-sensitive checks rely on injected global time; good target when OCSP parser/printer/verify code changes.

### `sources/security/gnutls/tests/oids.c`
- **Purpose:** Verifies OID round-trip mappings for signature, public-key, and digest algorithms.
- **Important symbols/config:** `SELF_TEST_SIG/PK/DIG` macros; conditional GOST coverage behind `ENABLE_GOST` and non-FIPS mode.
- **Dependencies:** OID/name mapping APIs in core gnutls; FIPS mode runtime gate.
- **Integration role:** Detects accidental enum↔OID mapping regressions.
- **Risks/study notes:** Coverage is selective (not exhaustive for parameterized OIDs like RSA-PSS variants).

### `sources/security/gnutls/tests/openconnect-dtls12.c`
- **Purpose:** Simulates AnyConnect-style DTLS 1.2 resumption path using `gnutls_session_set_premaster` on both client/server.
- **Important symbols/config:** Shared premaster (`master`) and session ID (`sess_id`), socketpair/fork harness, expected session description strings per cipher/KX combo.
- **Dependencies:** DTLS APIs, POSIX sockets/process APIs; skipped on Windows.
- **Integration role:** Regression guard for OpenConnect interoperability semantics in DTLS12 resumed-like sessions.
- **Risks/study notes:** Depends on exact `gnutls_session_get_desc()` formatting and local process/socket behavior.

### `sources/security/gnutls/tests/openssl.c`
- **Purpose:** Verifies OpenSSL-compat MD5 API wrapper (`gnutls/openssl.h`) computes known digest.
- **Important symbols/config:** `MD5_Init/Update/Final` against `"abc"`.
- **Dependencies:** OpenSSL-compat layer; skipped in FIPS mode.
- **Integration role:** Protects legacy compatibility surface.
- **Risks/study notes:** Narrow test scope; MD5 intentionally non-FIPS.

### `sources/security/gnutls/tests/p11-kit-load.sh`
- **Purpose:** Validates PKCS#11 module loading behavior with p11-kit trust + SoftHSM under different init/operation paths.
- **Important symbols/config:** Generates temp p11-kit module config, initializes SoftHSM token, runs helper binaries (`pkcs11/list-tokens`, `list-objects`) and checks module/object counts.
- **Dependencies:** `pkg-config p11-kit-1`, `p11tool`, `softhsm2-util`, `libsofthsm2.so`, `p11-kit-trust.so`.
- **Integration role:** Runtime integration test for module discovery/load policy and trusted-module filtering.
- **Risks/study notes:** Environment/path sensitive; external tool availability strongly affects reproducibility.

### `sources/security/gnutls/tests/p11-kit-trust.sh`
- **Purpose:** Tests retrieval of trust-store certs from p11-kit, including stapled constraints/extensions.
- **Important symbols/config:** `--provider-opts trusted,p11-kit:paths=...`, compares raw exported cert vs expected DER, then checks stapled variant contains Name Constraints.
- **Dependencies:** `p11tool`, `certtool`, `p11-kit-trust.so`.
- **Integration role:** Ensures trust-module export semantics and stapled metadata behavior.
- **Risks/study notes:** Grep-based assertions on textual certtool output can break if wording changes.

### `sources/security/gnutls/tests/parse_ca.c`
- **Purpose:** Ensures multiple concatenated PEM CA certs import correctly into trust store, and empty input is handled.
- **Important symbols/config:** `castr` contains two PEM certs; expects import count `2`, then `0` for empty datum.
- **Dependencies:** certificate credentials trust import API.
- **Integration role:** Basic parser robustness for PEM trust bundles.
- **Risks/study notes:** Minimal but useful for boundary behavior (`size=0`).

### `sources/security/gnutls/tests/pathbuf.c`
- **Purpose:** Unit test for internal path buffer helpers.
- **Important symbols/config:** `_gnutls_pathbuf_init/append/deinit`, boundary lengths around `GNUTLS_PATH_MAX` (`-1`, exact, `+1`).
- **Dependencies:** internal header `../lib/pathbuf.h`.
- **Integration role:** Guards safe path concatenation/length accounting internals.
- **Risks/study notes:** Uses `assert`; test process aborts on failure (hard fail style).

### `sources/security/gnutls/tests/pcert-list.c`
- **Purpose:** Tests `gnutls_pcert_list_import_x509_raw` behavior across flags, ordering, and list sizes.
- **Important symbols/config:** Multi-cert PEM chains (`server_cert`, `unsorted_server_cert`, `single_server_cert`, `isolated_server_cert`), flags like `FAIL_IF_EXCEED`, `SORT`, `FAIL_IF_UNSORTED`.
- **Dependencies:** abstract cert (`pcert`) and x509 import logic.
- **Integration role:** Ensures chain parsing/sorting semantics stay stable.
- **Risks/study notes:** Large static fixtures; correctness tied to chain ordering assumptions.

### `sources/security/gnutls/tests/pkcs1-digest-info.c`
- **Purpose:** Round-trip tests for BER DigestInfo encode/decode plus malformed input error handling.
- **Important symbols/config:** `encode_tests` and `decode_tests` vectors; expected failures (`TAG_ERROR`, `DER_ERROR`, `UNKNOWN_HASH_ALGORITHM`).
- **Dependencies:** `gnutls_encode_ber_digest_info`, `gnutls_decode_ber_digest_info`.
- **Integration role:** Protects PKCS#1 signature encoding primitives.
- **Risks/study notes:** Strong vector-based test; good canary for ASN.1 parser hardening changes.

### `sources/security/gnutls/tests/pkcs11-tool.sh`
- **Purpose:** Reproduces PKCS#11 Ed25519 interoperability path (OpenSC `pkcs11-tool` generated key used via `p11tool`/`certtool`).
- **Important symbols/config:** SoftHSM setup, `pkcs11-tool --keypairgen EC:edwards25519`, self-sign via PKCS#11 key references.
- **Dependencies:** `pkcs11-tool` (OpenSC), `softhsm2-util`, `p11tool`, `certtool`; skipped in forced FIPS.
- **Integration role:** Cross-tool compatibility regression for issue-driven scenario.
- **Risks/study notes:** External ecosystem/version sensitivity is high.

### `sources/security/gnutls/tests/pkcs12_encode.c`
- **Purpose:** Builds PKCS#12 structure with cert bags, friendly names/key IDs, bag encryption, and MAC generate/verify across hashes.
- **Important symbols/config:** Test matrix for bag encryption flags (3DES, RC2-40), FIPS context macros (`FIPS_PUSH_CONTEXT`), multiple `generate_mac2/verify_mac` calls.
- **Dependencies:** PKCS#12 + X.509 APIs, FIPS context APIs.
- **Integration role:** Coverage for PKCS#12 construction and compliance-aware behavior.
- **Risks/study notes:** Behavior differs in FIPS vs non-FIPS; RC2 path intentionally conditional.

### `sources/security/gnutls/tests/pkcs12_s2k.c`
- **Purpose:** Validates internal PKCS#12 string-to-key derivation against known vectors.
- **Important symbols/config:** `_gnutls_pkcs12_string_to_key` with predefined salts/passwords and external test vectors (`tv[]`).
- **Dependencies:** internal headers (`gnutls_int.h`, `x509_int.h`), internal MAC mapping (`mac_to_entry`).
- **Integration role:** Low-level crypto KDF regression test.
- **Risks/study notes:** Internal API coupling; compile-time `PKCS12_BROKEN_KEYGEN` changes expected vector.

### `sources/security/gnutls/tests/pkcs12_s2k_pem.c`
- **Purpose:** Regression test for historical PKCS#12 PEM key-decryption bug using many encrypted key samples.
- **Important symbols/config:** `keys[]` table (password + PEM blob + expected result).
- **Dependencies:** `gnutls_x509_privkey_import_pkcs8`.
- **Integration role:** Prevents regressions in PKCS#12 PEM decryption path.
- **Risks/study notes:** Uses `main` (standalone style) unlike most `doit` tests.

### `sources/security/gnutls/tests/pkcs12_simple.c`
- **Purpose:** Tests `gnutls_pkcs12_simple_parse` chain/extras extraction and direct private-key import from PKCS#12 blob.
- **Important symbols/config:** Expects chain size `1`, extras size `4`; source file path via env `PKCS12_MANY_CERTS_FILE`.
- **Dependencies:** PKCS#12 parse APIs, file loading, non-suite-B curve build option.
- **Integration role:** Practical decode/parse validation for multi-cert PKCS#12.
- **Risks/study notes:** Compiled out unless `ENABLE_NON_SUITEB_CURVES`; fixture file dependency.

### `sources/security/gnutls/tests/pkcs7-cat-parse.c`
- **Purpose:** Parses PKCS7 catalog, verifies embedded data OID and raw embedded DER content bytes.
- **Important symbols/config:** `gnutls_pkcs7_get_embedded_data_oid`, `..._get_embedded_data(...RAW...)`, fixed expected OID `1.3.6.1.4.1.311.10.1`.
- **Dependencies:** PKCS7 APIs and static PEM fixture.
- **Integration role:** Validates Microsoft catalog-style embedded-data handling.
- **Risks/study notes:** Byte-exact comparison; strong determinism.

### `sources/security/gnutls/tests/pkcs7-cat.sh`
- **Purpose:** CLI-level certtool tests for PKCS7 catalog verification, info decoding, and data extraction.
- **Important symbols/config:** `--p7-verify` with different `--attime`, compares outputs with golden files.
- **Dependencies:** `certtool`, optional valgrind wrapper, test data files.
- **Integration role:** End-user tool regression for PKCS7 catalog workflows.
- **Risks/study notes:** Golden-output drift risk if certtool formatting changes.

### `sources/security/gnutls/tests/pkcs7-gen.c`
- **Purpose:** Generates and re-imports signed PKCS7 with custom signed/unsigned attributes, then verifies attribute retrieval and signature.
- **Important symbols/config:** `gnutls_pkcs7_add_attr`, `gnutls_pkcs7_sign`, `get_signature_info`, `get_attr`, `verify_direct`; fixed test time via `mytime`.
- **Dependencies:** PKCS7 + privkey/x509 abstraction APIs.
- **Integration role:** Coverage for PKCS7 signing metadata and attribute encoding/decoding.
- **Risks/study notes:** Attribute index expectations are strict and order-dependent.

### `sources/security/gnutls/tests/pkcs7-pad.c`
- **Purpose:** Constant-time safety test for internal `_gnutls_pkcs7_unpad` under valgrind tainting.
- **Important symbols/config:** Marks block undefined/defined around unpad call; checks valid/invalid padding cases.
- **Dependencies:** internal symbol `_gnutls_pkcs7_unpad`, optional valgrind memcheck headers/runtime.
- **Integration role:** Side-channel hardening regression for PKCS7 padding check.
- **Risks/study notes:** Best signal when run under valgrind; without it, only functional checks apply.

### `sources/security/gnutls/tests/pkcs7-verify-double-free.c`
- **Purpose:** Regression for PKCS7 verify path memory-safety issue (double-free class).
- **Important symbols/config:** Imports root/intermediate/EE certs, named trust list entries, calls `gnutls_pkcs7_verify`.
- **Dependencies:** PKCS7 verify + trust-list APIs.
- **Integration role:** Security regression guard for verification teardown paths.
- **Risks/study notes:** Return value from final verify call is not asserted here; test mainly ensures safe execution path.

### `sources/security/gnutls/tests/pkcs7.c`
- **Purpose:** Corpus-style parser test over DER PKCS7 samples in `pkcs7-interesting`, with per-file expected error codes.
- **Important symbols/config:** `.der` + optional `.err` discovery, `gnutls_pkcs7_import`, optional `gnutls_pkcs7_print` full decode.
- **Dependencies:** filesystem traversal (`opendir/readdir`), loader utility, pkcs7 parser.
- **Integration role:** Fuzz-corpus-like regression to catch parser crashes/acceptance changes.
- **Risks/study notes:** Directory/file-type handling can vary on platforms (`d_type` conditional).

### `sources/security/gnutls/tests/pkcs8-key-decode-encrypted.c`
- **Purpose:** Verifies encrypted PKCS#8 decode failure on empty password and success on correct password.
- **Important symbols/config:** One encrypted key fixture; expects `GNUTLS_E_DECRYPTION_FAILED` then success.
- **Dependencies:** x509 private key import PKCS#8 path.
- **Integration role:** Password handling correctness regression.
- **Risks/study notes:** Very targeted single-fixture test.

### `sources/security/gnutls/tests/pkcs8-key-decode.c`
- **Purpose:** Basic decode/import test for unencrypted PKCS#8 private key.
- **Important symbols/config:** single PEM key fixture, `gnutls_x509_privkey_import`.
- **Dependencies:** x509 private key parser.
- **Integration role:** Sanity check for PKCS#8 clear key path.
- **Risks/study notes:** Minimal breadth.

### `sources/security/gnutls/tests/pkgconfig.sh`
- **Purpose:** Validates pkg-config metadata usability and linkability for dynamic/static gnutls consumers.
- **Important symbols/config:** Checks for bad `-R` flags in static deps, compiles tiny program with `pkg-config --libs` and `--libs --static`.
- **Dependencies:** `pkg-config`, compiler, generated `gnutls.pc`, nettle pc file.
- **Integration role:** Packaging/distribution QA (developer integration correctness).
- **Risks/study notes:** Toolchain/environment dependent; skips on sanitize CFLAGS.

### `sources/security/gnutls/tests/post-client-hello-change-prio.c`
- **Purpose:** Ensures server `post_client_hello` callback can override priorities mid-handshake (used by mod_gnutls-like workflows).
- **Important symbols/config:** `post_client_hello_callback`, mutable `override_prio`, handshake cases expecting TLS1.2/TLS1.3 success or version failure.
- **Dependencies:** eagain handshake harness + cert fixtures.
- **Integration role:** Regression for dynamic per-connection policy adjustment.
- **Risks/study notes:** Sensitive to handshake error-code expectations and protocol-default shifts.

### `sources/security/gnutls/tests/pqc-hybrid-kx.sh`
- **Purpose:** Validates PQC hybrid group exposure and TLS1.3 handshake behavior in CLI/server tools.
- **Important symbols/config:** Checks consistency between `--list` “Groups” and “Public Key Systems”, runs handshakes for `X25519-KYBER768`, `SECP256R1-MLKEM768`, `SECP384R1-MLKEM1024`, `X25519-MLKEM768`; negative tests for standalone KEM groups; config override disabling X25519.
- **Dependencies:** `gnutls-cli`, `gnutls-serv`, shared test helpers, pregenerated certs.
- **Integration role:** Feature gating and interoperability checks for post-quantum hybrid KX.
- **Risks/study notes:** Build/feature matrix dependent; log-string matching can break with output format changes.

### `sources/security/gnutls/tests/prf.c`
- **Purpose:** Verifies `gnutls_prf` and RFC5705 exporter outputs against fixed vectors in a controlled TLS1.0/RSA session with injected premaster/randoms.
- **Important symbols/config:** `master`, `sess_id`, `hrnd`/`hsrnd`, `TRY`/`TRY_OLD` macros, cross-check that old/new PRF APIs match without context.
- **Dependencies:** local client/server handshake harness, cert fixtures.
- **Integration role:** Cryptographic derivation regression test for exporter/PRF APIs.
- **Risks/study notes:** Highly deterministic; skipped on Windows or if ALPN disabled in this file’s guard.

### `sources/security/gnutls/tests/priorities-groups.c`
- **Purpose:** Tests parsed priority strings produce expected group and ECC-curve lists.
- **Important symbols/config:** `gnutls_priority_group_list`, `gnutls_priority_ecc_curve_list`; multiple priority expressions with `GROUP-*`, `CURVE-*`.
- **Dependencies:** priority parser/list APIs.
- **Integration role:** Ensures consistency between group and curve configuration logic.
- **Risks/study notes:** Depends on stable ordering semantics.

### `sources/security/gnutls/tests/priorities.c`
- **Purpose:** Validates priority string semantics via expected cipher-suite count and cipher count across profiles and edits.
- **Important symbols/config:** `try_prio`, `try_prio_err`, expected counts adjusted for FIPS mode.
- **Dependencies:** priority parsing APIs; per-suite iteration API.
- **Integration role:** Broad regression guard for the priority language and profile presets.
- **Risks/study notes:** Count-based assertions may need updates when default policy/cipher inventory changes.

### `sources/security/gnutls/tests/priority-init2.c`
- **Purpose:** Tests `gnutls_priority_init2(...DEF_APPEND)` behavior, syntax errors/positions, default-priority overrides, and handshake effect.
- **Important symbols/config:** test matrix (`tests[]`), direct access to `_gnutls_default_priority_string`, checks ETM negotiation and protocol version outcomes.
- **Dependencies:** priority parser, handshake harness, cert verification helpers.
- **Integration role:** Regression for combined default+user priority processing and error reporting.
- **Risks/study notes:** Relies on internal default-priority symbol and precise error pointer behavior.

### `sources/security/gnutls/tests/priority-mix.c`
- **Purpose:** Ensures repeated calls to `gnutls_priority_set_direct` override as expected and do not leave inconsistent state.
- **Important symbols/config:** server `SECURE256` then `NORMAL`; client `PFS:%PROFILE_ULTRA` then `NORMAL`; full handshake and cert verify.
- **Dependencies:** handshake harness, cert fixtures.
- **Integration role:** Regression for runtime priority replacement semantics.
- **Risks/study notes:** Time fixed via custom time callback; verifies practical negotiated compatibility.

### `sources/security/gnutls/tests/priority-set.c`
- **Purpose:** Confirms a shared `gnutls_priority_t` can be set on a session and then deinitialized safely without breaking handshake.
- **Important symbols/config:** `gnutls_priority_init`, `gnutls_priority_set(server, cache)`, immediate `gnutls_priority_deinit(cache)`.
- **Dependencies:** handshake harness + cert fixtures.
- **Integration role:** Memory/lifetime correctness check for priority cache objects.
- **Risks/study notes:** Focused lifetime test; minimal post-handshake assertions.

