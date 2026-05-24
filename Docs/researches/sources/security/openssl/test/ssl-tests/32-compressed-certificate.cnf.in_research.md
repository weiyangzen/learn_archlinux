# Research: sources/security/openssl/test/ssl-tests/32-compressed-certificate.cnf.in

Source group: `group-027224-f6da42aee6b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/ssl-tests/19-mac-then-encrypt.cnf`
- **Purpose:** Generated execution config for 9 handshake tests around disabling Encrypt-then-MAC (EtM) and falling back to MAC-then-encrypt behavior.
- **Key config:** `Options = -EncryptThenMac`, cipher pairs (`AES128-SHA`, `AES128-SHA256`), TLSv1.2 and pinned TLSv1 cases; all expect `Success`.
- **Dependencies:** `${ENV::TEST_CERTS_DIR}` cert/key material; ssl test harness fields (`ExpectedResult`, `ssl_conf` mapping).
- **Integration role:** Runtime artifact consumed by OpenSSL ssl test runner; validates interoperability when EtM is disabled on server/client/both.
- **Risks/study notes:** TLSv1 tests force `@SECLEVEL=0` (legacy-only); behavior is policy-sensitive and intentionally weak cryptography for regression coverage.

### `sources/security/openssl/test/ssl-tests/19-mac-then-encrypt.cnf.in`
- **Purpose:** Source template defining EtM-disable tests before generation.
- **Key symbols:** `@tests`, `@tests_tls1_2`, `@tests_tls1`; feature gates via `disabled("tls1_2")`, `disabled("tls1")`, `$fips_mode`, `$fips_3_4`.
- **Dependencies:** `OpenSSL::Test::Utils` and shared globals (`$fips_mode`, `$fips_3_4`) from test framework.
- **Integration role:** Input to `generate_ssl_tests.pl` producing `.cnf`.
- **Risks/study notes:** Explicit early return for newer FIPS providers (`return if $fips_3_4`) means coverage differs by provider version.

### `sources/security/openssl/test/ssl-tests/20-cert-select.cnf`
- **Purpose:** Generated 59-case matrix for certificate/signature/cipher selection across TLS 1.2/1.3 and many key types.
- **Key config:** Multi-cert server blocks (`ECDSA`, `RSA`, `PSS`, `Ed25519`, `Ed448`, `DSA`, `ML-DSA`, SM2), `SignatureAlgorithms`, `Groups/Curves`, client-auth controls, and expected cert/sign/hash outputs.
- **Dependencies:** Large cert corpus in `TEST_CERTS_DIR`; harness expectation keys (`ExpectedServerCertType`, `ExpectedClientSignType`, alerts, etc.).
- **Integration role:** Core conformance regression set for cert-selection logic and algorithm negotiation.
- **Risks/study notes:** Case-insensitive parsing is intentionally stressed by randomized casing in source template; failures can be provider/policy gated (FIPS, disabled algs).

### `sources/security/openssl/test/ssl-tests/20-cert-select.cnf.in`
- **Purpose:** Authoritative generator template for cert-selection suite.
- **Key symbols:** `randcase()` with `srand(20)` for deterministic case-randomization; reusable server profiles (`$server`, `$server_pss`, `$server_tls_1_3`, etc.); many gated test arrays.
- **Dependencies:** `OpenSSL::Test::Utils` (`disabled`, `test_pem`), global mode flags (`$fips_mode`, `$fips_3_4`, `$fips_3_5`, `$no_deflt_libctx`).
- **Integration role:** Encodes negotiation intent and environment-conditional inclusion; emits stable generated `.cnf`.
- **Risks/study notes:** Subtle behavior depends on provider/libctx and protocol gates; comments capture semantic expectations (e.g., TLS1.3 groups not used for signature cert selection).

### `sources/security/openssl/test/ssl-tests/21-key-update.cnf`
- **Purpose:** Generated 4-case TLS 1.3 KeyUpdate behavior checks (client/server initiator; requested/not requested).
- **Key config:** `HandshakeMode = KeyUpdateClient|KeyUpdateServer`, `KeyUpdateType`, `ResumptionExpected = No`, all `Success`.
- **Dependencies:** Standard cert/key and peer verification defaults.
- **Integration role:** Regression coverage for post-handshake key update flow.
- **Risks/study notes:** Narrow scope; only checks successful control-flow combinations, not malformed KeyUpdate inputs.

### `sources/security/openssl/test/ssl-tests/21-key-update.cnf.in`
- **Purpose:** Minimal template defining the 4 KeyUpdate scenarios.
- **Key symbols:** `@tests` with explicit `HandshakeMode` and `KeyUpdateType` pairs.
- **Dependencies:** Harness default server/client base settings.
- **Integration role:** Source-of-truth for generated key-update `.cnf`.
- **Risks/study notes:** No feature gating here; assumes harness/environment handles protocol availability.

### `sources/security/openssl/test/ssl-tests/22-compression.cnf`
- **Purpose:** Generated 8 tests for TLS compression negotiation in TLS1.3 vs TLS<=1.2.
- **Key config:** `Options = Compression` permutations on both peers; `CompressionExpected` differs by protocol (always `No` in TLS1.3; only `Yes` when both enable in TLS1.2 case).
- **Dependencies:** Security level lowered to `SECLEVEL=1` for broad compatibility.
- **Integration role:** Confirms protocol-era differences in compression support behavior.
- **Risks/study notes:** Compression is legacy-risky; test intentionally validates disabled-by-design behavior in TLS1.3.

### `sources/security/openssl/test/ssl-tests/22-compression.cnf.in`
- **Purpose:** Template for TLS compression expectation matrix.
- **Key symbols:** `@tests_tls1_3`, `@tests_tls1_2`, conditional pushes with `disabled`/`alldisabled`.
- **Dependencies:** `OpenSSL::Test::Utils` feature checks.
- **Integration role:** Drives generated suite only when relevant protocol families are enabled.
- **Risks/study notes:** Test presence is highly build-option dependent; absence may hide regressions in minimal builds.

### `sources/security/openssl/test/ssl-tests/23-srp.cnf`
- **Purpose:** Generated SRP and aSRP handshake tests (good/bad password), TLS1.2-only.
- **Key config:** `CipherString = SRP|aSRP`, `MaxProtocol = TLSv1.2`, per-side extra SRP credentials sections.
- **Dependencies:** SRP-capable build and SRP ciphers; standard cert chain still present.
- **Integration role:** Validates SRP auth success and expected failure mode (`ServerFail`) on bad credentials.
- **Risks/study notes:** Legacy feature scope; no TLS1.3 coverage by design.

### `sources/security/openssl/test/ssl-tests/23-srp.cnf.in`
- **Purpose:** Template for SRP credential and failure-path checks.
- **Key symbols:** `extra` blocks for `SRPUser`/`SRPPassword`, comment notes server fails first on bad Finished.
- **Dependencies:** SRP support in library build.
- **Integration role:** Structured source for generated SRP `.cnf`.
- **Risks/study notes:** Assumes deterministic fail-side behavior; useful when debugging alert direction mismatches.

### `sources/security/openssl/test/ssl-tests/24-padding.cnf`
- **Purpose:** Single generated TLS1.3 test for record padding configuration acceptance.
- **Key config:** `RecordPadding` set differently on server (`64`) and client (`11`), TLS1.3 pinned.
- **Dependencies:** TLS1.3 support and standard cert/verify inputs.
- **Integration role:** Smoke test for record-padding option plumbing.
- **Risks/study notes:** Does not verify actual wire padding length, only handshake success.

### `sources/security/openssl/test/ssl-tests/24-padding.cnf.in`
- **Purpose:** Minimal template for record-padding test.
- **Key symbols:** one `@tests` entry with TLS1.3 min/max and `RecordPadding`.
- **Dependencies:** Harness defaults and TLS1.3 availability.
- **Integration role:** Source file for generated padding config.
- **Risks/study notes:** Thin coverage; good candidate for extension if padding semantics regress.

### `sources/security/openssl/test/ssl-tests/25-cipher.cnf`
- **Purpose:** Generated cipher-selection suite (11 tests) for TLS1.2 preference rules plus TLS1.3 SM4 suites.
- **Key config:** `Options = ServerPreference,PrioritizeChaCha`, ordered `CipherString` lists, TLS1.3 `CipherSuites` with expected protocol/cipher.
- **Dependencies:** Optional algorithms (`chacha/poly1305`, `sm3/sm4`) and FIPS policy affect inclusion (from source template).
- **Integration role:** Confirms client-vs-server ordering effects and specialized ChaCha prioritization logic.
- **Risks/study notes:** Naming says “version negotiation” in template header but content is cipher negotiation; potential reader confusion.

### `sources/security/openssl/test/ssl-tests/25-cipher.cnf.in`
- **Purpose:** Template controlling cipher preference and optional suite coverage.
- **Key symbols:** base `@tests`, `@tests_poly1305`, `@tests_sm4`; gating on `disabled(...)` and `$fips_mode`.
- **Dependencies:** `OpenSSL::Test::Utils` capability checks.
- **Integration role:** Encodes expected cipher outcome under different ordering and option flags.
- **Risks/study notes:** Optional test blocks disappear in FIPS/minimal builds; results should be interpreted with build metadata.

### `sources/security/openssl/test/ssl-tests/26-tls13_client_auth.cnf`
- **Purpose:** Generated 14-case TLS1.3 client auth suite, including post-handshake auth (PHA).
- **Key config:** `VerifyMode` variants (`Request`, `Require`, `RequestPostHandshake`, `RequirePostHandshake`), `HandshakeMode = PostHandshakeAuth`, extra flags `EnablePHA`/`ForcePHA`, expected alerts and cert/sign metadata.
- **Dependencies:** TLS1.3 support, client cert chains, CA files, PSS signature support.
- **Integration role:** Broad regression net for TLS1.3 mTLS semantics and PHA edge cases.
- **Risks/study notes:** Success/failure depends on both policy and PHA capability negotiation; mismatch often manifests as side-specific fail (`ClientFail` vs `ServerFail`).

### `sources/security/openssl/test/ssl-tests/26-tls13_client_auth.cnf.in`
- **Purpose:** Template for TLS1.3 client-auth and PHA behavior matrix.
- **Key symbols:** deterministic `randcase()` (`srand(26)`) for case-insensitive sigalg parsing; extensive expected fields including CA names and alerts.
- **Dependencies:** `OpenSSL::Test::Utils::test_pem`, TLS1.3 and cert assets.
- **Integration role:** Canonical declarative spec behind generated 26-*.cnf.
- **Risks/study notes:** `ForcePHA`/`EnablePHA` interactions are subtle and are primary negative-path coverage points.

### `sources/security/openssl/test/ssl-tests/27-ticket-appdata.cnf`
- **Purpose:** Generated 4 tests for session-ticket app-data persistence across resumption in TLS1.2 and TLS1.3.
- **Key config:** `Options = SessionTicket`, `HandshakeMode = Resume`, `SessionTicketAppData` extra field and `ExpectedSessionTicketAppData`.
- **Dependencies:** Session ticket support and resumption path in harness.
- **Integration role:** Validates opaque app-data attach/retrieval behavior in session tickets.
- **Risks/study notes:** Empty-string expectation cases verify default/absence semantics; useful for regression on ticket metadata handling.

### `sources/security/openssl/test/ssl-tests/27-ticket-appdata.cnf.in`
- **Purpose:** Template defining ticket app-data tests split by protocol generation.
- **Key symbols:** `@tests12`, `@tests13`; conditional inclusion by `disabled("tls1_2")` / `disabled("tls1_3")` and key-exchange availability.
- **Dependencies:** `OpenSSL::Test::Utils`.
- **Integration role:** Ensures both legacy and TLS1.3 resumption ticket paths are exercised when enabled.
- **Risks/study notes:** TLS1.3 block additionally depends on EC/DH availability due handshake mechanics.

### `sources/security/openssl/test/ssl-tests/28-seclevel.cnf`
- **Purpose:** Generated 6 tests for security level policy effects with RSA/P-384/Ed448 certs.
- **Key config:** `CipherString = ...@SECLEVEL=n`, optional `Groups`, TLS1.2 pin for one case; expected mix of `Success`/`ServerFail`.
- **Dependencies:** Ed448/ECX availability and corresponding CA files.
- **Integration role:** Regression checks around policy enforcement and sigalg availability at high security levels.
- **Risks/study notes:** Includes order-sensitive behavior (load cert then set seclevel) that may differ from CLI usage patterns.

### `sources/security/openssl/test/ssl-tests/28-seclevel.cnf.in`
- **Purpose:** Template describing security-level boundary behavior and gating.
- **Key symbols:** `@tests`, `@tests_ec`, `@tests_ec_non_fips`, `@tests_tls1_2`; comments explain failure mechanics at SECLEVEL 5.
- **Dependencies:** `OpenSSL::Test::Utils`, `$fips_mode`, `disabled("ecx")`, `disabled("tls1_2")`.
- **Integration role:** Captures nuanced policy expectations not obvious from raw handshake outcomes.
- **Risks/study notes:** FIPS/non-FIPS divergence is explicit; results must be interpreted with provider mode.

### `sources/security/openssl/test/ssl-tests/29-dtls-sctp-label-bug.cnf`
- **Purpose:** Generated 4 DTLS/SCTP compatibility tests around legacy SCTP label-length bug mode.
- **Key config:** `Method = DTLS`, `UseSCTP = Yes`, toggles `EnableClientSCTPLabelBug`/`EnableServerSCTPLabelBug`; success only when both sides match.
- **Dependencies:** DTLS + SCTP-enabled build/runtime.
- **Integration role:** Guards interop mode for legacy SCTP peers.
- **Risks/study notes:** Asymmetric bug-mode settings intentionally fail (`ClientFail`), clarifying compatibility contract.

### `sources/security/openssl/test/ssl-tests/29-dtls-sctp-label-bug.cnf.in`
- **Purpose:** Template for SCTP label-bug interop matrix.
- **Key symbols:** four simple tests with explicit expected outcomes.
- **Dependencies:** `OpenSSL::Test::Utils` and SCTP capability.
- **Integration role:** Source for generated DTLS/SCTP bug-compat `.cnf`.
- **Risks/study notes:** Coverage is binary (match/mismatch); no partial behavior checks.

### `sources/security/openssl/test/ssl-tests/30-extended-master-secret.cnf`
- **Purpose:** Generated 7 TLS1.2 tests for disabling Extended Master Secret (EMS), including resumption.
- **Key config:** `Options = -ExtendedMasterSecret`, SHA/SHA256 cipher variants, one resume path, `FIPSversion = <=3.1.0`.
- **Dependencies:** TLS1.2 support and FIPS-version-aware harness logic.
- **Integration role:** Ensures backward-compat handling for EMS-disabled contexts under allowed provider versions.
- **Risks/study notes:** Explicit FIPS version bound indicates expected behavior changed after 3.1.0.

### `sources/security/openssl/test/ssl-tests/30-extended-master-secret.cnf.in`
- **Purpose:** Template defining EMS-disable compatibility tests.
- **Key symbols:** `@tests_tls1_2`; includes `resume_server`/`resume_client` for resume case; per-test `FIPSversion` constraint.
- **Dependencies:** `OpenSSL::Test::Utils`, TLS1.2 availability.
- **Integration role:** Declarative source feeding generated EMS suite.
- **Risks/study notes:** Only TLS1.2 covered; no TLS1.3 EMS concept applies.

### `sources/security/openssl/test/ssl-tests/32-compressed-certificate.cnf`
- **Purpose:** Generated 8 TLS1.3 tests for certificate compression tx/rx option permutations, with and without mTLS.
- **Key config:** `Options` toggling `TxCertificateCompression`/`RxCertificateCompression`; `CompressCertificates = Yes`; all expect `Success`.
- **Dependencies:** TLS1.3 and cert compression support in build/provider; mTLS certs for tests 4–7.
- **Integration role:** Option-plumbing and interoperability smoke tests for compressed certificate extension handling.
- **Risks/study notes:** Assertions focus on success, not algorithm choice/compression ratio.

### `sources/security/openssl/test/ssl-tests/32-compressed-certificate.cnf.in`
- **Purpose:** Template for cert-compression negotiation coverage.
- **Key symbols:** 8-case matrix with non-mTLS and mTLS variants; repeated `our @tests` declaration (harmless but stylistically redundant).
- **Dependencies:** `OpenSSL::Test::Utils::test_pem` for mTLS assets.
- **Integration role:** Generator input for the corresponding `.cnf`.
- **Risks/study notes:** Header/license is old-format and outdated year range; may warrant metadata cleanup, not functional change.

### `sources/security/openssl/test/ssl-tests/protocol_version.pm`
- **Purpose:** Perl helper that programmatically generates large protocol negotiation and resumption test sets.
- **Key symbols:** `generate_version_tests`, `generate_resumption_tests`, `expected_result`, protocol arrays (TLS/DTLS, FIPS/non-FIPS), enablement detection via `disabled/anydisabled/alldisabled`.
- **Dependencies:** `OpenSSL::Test`, `OpenSSL::Test::Utils`, `List::Util`; build feature flags (tls versions, ec/dh, sctp).
- **Integration role:** Central logic for expected outcome computation and test matrix construction used by version-related suites.
- **Risks/study notes:** Complex boundary math (`undef` min/max, TLS1.3 special-case) is high-regression-risk; comments document subtle client/server fail-side expectations.

### `sources/security/openssl/test/ssl-tests/ssltests_base.pm`
- **Purpose:** Shared base module for ssl test templates.
- **Key symbols:** `test_pem()` path helper, global mode flags (`$fips_mode`, `$no_deflt_libctx`, `$fips_3_4`, `$fips_3_5`), `%base_server`, `%base_client`.
- **Dependencies:** Environment variable `TEST_CERTS_DIR`; Perl `$^O` for VMS path behavior.
- **Integration role:** Provides defaults and global switches consumed by many `.cnf.in` templates.
- **Risks/study notes:** This file is a coupling point; changes to defaults or flags ripple across all generated SSL tests.

