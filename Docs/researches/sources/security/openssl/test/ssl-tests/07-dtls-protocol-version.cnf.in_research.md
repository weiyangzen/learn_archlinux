# Research: sources/security/openssl/test/ssl-tests/07-dtls-protocol-version.cnf.in

Source group: `group-027222-ff0f87d434f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/ssl-tests/03-custom_verify.cnf`
- **Purpose:** Generated concrete SSL test matrix for custom certificate verification callback behavior on client side.
- **Important symbols/config:** `VerifyMode=Peer`, `VerifyCAFile`, per-test `VerifyCallback` (`RejectAll`, `AcceptAll`, `RetryOnce`), and expected alerts (`HandshakeFailure`, `UnknownCA`).
- **Dependencies:** `${ENV::TEST_CERTS_DIR}` cert/key files, SSL test harness callback implementations.
- **Integration role:** Runtime input consumed by OpenSSL SSL test runner; validates callback override semantics with/without normal chain verification.
- **Risks:** Behavior is highly tied to callback semantics in harness; alert expectations can vary by protocol/library changes.
- **Study notes:** Distinguishes “verification enabled” vs “no verify” modes clearly; shows callback return can force success/failure when peer verification is active.

## `sources/security/openssl/test/ssl-tests/03-custom_verify.cnf.in`
- **Purpose:** Source template defining the 10 custom-verify scenarios that generate `03-custom_verify.cnf`.
- **Important symbols/config:** `@tests` array entries with `name`, `server`, `client`, `client.extra.VerifyCallback`, and `test.Expected*`.
- **Dependencies:** Perl generator path (`generate_ssl_tests.pl`), SSL harness support for named callbacks.
- **Integration role:** Canonical human-maintained spec; generated `.cnf` is derived artifact.
- **Risks:** Drift if `.cnf` edited manually; assumptions about callback side effects may break under API changes.
- **Study notes:** Comments are valuable: they explicitly encode intended semantics for “callback ignored when verify disabled”.

## `sources/security/openssl/test/ssl-tests/04-client_auth.cnf`
- **Purpose:** Generated 40-case client-auth matrix across flexible/TLSv1/TLSv1.1/TLSv1.2/DTLSv1/DTLSv1.2.
- **Important symbols/config:** `VerifyMode` (`Request`/`Require`), `ClientCAFile`, `VerifyCAFile`, `ClientSignatureAlgorithms`, `StrictCertCheck`, `Method=DTLS`, expected cert/signature metadata.
- **Dependencies:** Extensive test cert set (`ee-client-chain.pem`, RSA-PSS cert/key, multiple roots), protocol availability in build.
- **Integration role:** End-to-end interoperability/behavior regression coverage for mutual TLS and cert-request semantics.
- **Risks:** Alert expectations differ by protocol/version; many near-duplicate cases increase maintenance/debug cost.
- **Study notes:** Includes RSA-PSS acceptance/rejection and CA names list validation, not just handshake pass/fail.

## `sources/security/openssl/test/ssl-tests/04-client_auth.cnf.in`
- **Purpose:** Programmatic generator for client-auth scenarios, protocol-aware and feature-gated.
- **Important symbols/config:** `@protocols` conditional on `$fips_mode`; `anydisabled/disabled`; `randcase()` for case-randomized signature algorithm token; optional SCTP path; TLS1.2-only signature/hash expectations.
- **Dependencies:** `OpenSSL::Test`, `OpenSSL::Test::Utils`, `test_pem()`, build-time feature flags (`tls1_*`, `dtls*`, `sctp`).
- **Integration role:** Produces exhaustive matrix while adapting to compile/runtime capabilities.
- **Risks:** Conditional branches can hide regressions if features disabled; randomized casing (seeded) still adds subtle parsing coverage assumptions.
- **Study notes:** Key logic: `ExpectedServerAlert` for “require-fail” varies for flexible mode when TLS1.3 is available.

## `sources/security/openssl/test/ssl-tests/05-sni.cnf`
- **Purpose:** Generated SNI behavior tests for context switching, mismatch handling, and ClientHello callback path.
- **Important symbols/config:** `server` + `server2` contexts, client `ServerName`, server `ServerNameCallback` variants (`IgnoreMismatch`, `RejectMismatch`, `ClientHello*`, `ClientHelloNoV12`), expected `UnrecognizedName`.
- **Dependencies:** Harness support for custom SNI callbacks and server-name observation (`ExpectedServerName`).
- **Integration role:** Verifies SNI-driven context selection and rejection policy wiring.
- **Risks:** Callback-specific behavior is harness-defined; protocol downgrade expectation in `ClientHelloNoV12` is sensitive to version policy changes.
- **Study notes:** Test 8 explicitly checks callback-induced protocol outcome (`ExpectedProtocol = TLSv1.1`).

## `sources/security/openssl/test/ssl-tests/05-sni.cnf.in`
- **Purpose:** Template defining SNI core scenarios plus optional TLS1.1-specific ClientHello behavior test.
- **Important symbols/config:** `@tests`, `@tests_tls_1_1`, conditional `push` based on `disabled("tls1_1")` and `$fips_mode`.
- **Dependencies:** `OpenSSL::Test::Utils` for `disabled`.
- **Integration role:** Keeps baseline SNI behavior stable while conditionally adding legacy-protocol case.
- **Risks:** FIPS/disabled gating changes test count and can mask regressions on some builds.
- **Study notes:** Documents intended callback invocation even when client omits SNI.

## `sources/security/openssl/test/ssl-tests/06-sni-ticket.cnf`
- **Purpose:** Generated 17-case matrix for SNI context switching vs session ticket availability (TLS1.2 only).
- **Important symbols/config:** Client/server/server2 `Options` toggling `SessionTicket` / `-SessionTicket`, `ServerNameCallback=IgnoreMismatch`, expected `SessionTicketExpected` and `SessionIdExpected`.
- **Dependencies:** Ticket implementation semantics in TLS1.2 and harness fields for session-id/ticket assertions.
- **Integration role:** Regression checks that ticket capability depends on final SNI-selected context and option settings.
- **Risks:** TLS1.3 intentionally excluded; assumptions may not transfer to modern ticket model.
- **Study notes:** Includes explicit “broken ticket” case where handshake succeeds but ticket must be rejected.

## `sources/security/openssl/test/ssl-tests/06-sni-ticket.cnf.in`
- **Purpose:** Generator building Cartesian product over client/server/server2 ticket options plus SNI target.
- **Important symbols/config:** `generate_tests()` loops over option combinations; `expected_result()` encodes ticket support logic; extra broken-ticket test prepended.
- **Dependencies:** Test harness for `BrokenSessionTicket` and SNI callback behavior.
- **Integration role:** Single-source logic for expected ticket outcome consistency across all combinations.
- **Risks:** Logical rule in `expected_result()` is easy to misread; changing context-switch semantics requires updating this function.
- **Study notes:** Clear inline rationale explains why each “No” case occurs.

## `sources/security/openssl/test/ssl-tests/07-dtls-protocol-version.cnf`
- **Purpose:** Generated 64-case DTLS version-negotiation matrix over min/max constraints on both peers.
- **Important symbols/config:** `MinProtocol`, `MaxProtocol`, expected negotiated protocol or fail (`ClientFail`/`ServerFail`), `Method=DTLS`, lowered security level for legacy compatibility.
- **Dependencies:** DTLSv1/DTLSv1.2 support in build/runtime.
- **Integration role:** Broad compatibility/regression net for version selection edge cases.
- **Risks:** Large matrix is hard to debug manually; pass/fail attribution can vary with handshake state transitions.
- **Study notes:** Cases systematically cover unconstrained, partially constrained, and disjoint version ranges.

## `sources/security/openssl/test/ssl-tests/07-dtls-protocol-version.cnf.in`
- **Purpose:** Minimal template delegating DTLS test generation to shared version module.
- **Important symbols/config:** `use protocol_version;` and `generate_version_tests("DTLS", $fips_mode)`.
- **Dependencies:** `protocol_version` Perl module and its feature/FIPS logic.
- **Integration role:** Reuses common generator so DTLS and other protocol families share negotiation-test construction patterns.
- **Risks:** Most logic is indirect; understanding failures requires inspecting `protocol_version`.
- **Study notes:** Good entry point for tracing cross-file generation architecture.

## `sources/security/openssl/test/ssl-tests/08-npn.cnf`
- **Purpose:** Generated 22-case NPN test suite, including SNI interplay, ALPN precedence interactions, and resumption behavior.
- **Important symbols/config:** `NPNProtocols`, optional `ALPNProtocols`, `MaxProtocol=TLSv1.2`, `HandshakeMode=Resume`, `ResumptionExpected`, SNI context fields.
- **Dependencies:** NPN support (legacy, TLS<=1.2), SNI callback hooks, resumption-capable harness.
- **Integration role:** Validates legacy NPN negotiation rules and compatibility/precedence edges.
- **Risks:** NPN is deprecated; behavior can be brittle in modern builds or partially disabled feature sets.
- **Study notes:** Explicit tests ensure ALPN wins when both available, except where SNI-switch changes supported extensions.

## `sources/security/openssl/test/ssl-tests/08-npn.cnf.in`
- **Purpose:** Declarative NPN scenario source for generation of concrete config.
- **Important symbols/config:** `@tests` cases for match/mismatch, empty lists, SNI context switch, resumption server/client capability changes, ALPN-vs-NPN precedence.
- **Dependencies:** Generator + harness support for NPN and ALPN expectation fields.
- **Integration role:** Canonical spec of expected NPN semantics under varied context/resumption states.
- **Risks:** Subtle semantics around resumption and extension preference can be implementation-sensitive.
- **Study notes:** Comments emphasize scope limit: NPN only up to TLSv1.2.

## `sources/security/openssl/test/ssl-tests/09-alpn.cnf`
- **Purpose:** Generated 18-case ALPN test suite (normal + resumption + SNI + empty-list edges).
- **Important symbols/config:** `ALPNProtocols`, SNI `server2` switching, `HandshakeMode=Resume`, mismatch alert `NoApplicationProtocol`.
- **Dependencies:** ALPN-enabled TLS stack and harness expectation checks.
- **Integration role:** Core regression coverage for protocol advertisement/selection and alert behavior.
- **Risks:** Empty-list behavior can differ between implementations; alert expectations are strict and may shift with policy updates.
- **Study notes:** Includes both “no support” and “empty list” cases, which are behaviorally distinct.

## `sources/security/openssl/test/ssl-tests/09-alpn.cnf.in`
- **Purpose:** Template source for ALPN behavior tests across initial and resumed handshakes.
- **Important symbols/config:** Declarative cases for selection order, SNI-selected context behavior, resume-time capability changes, mismatch failures.
- **Dependencies:** SSL test generator and ALPN-capable handshake callbacks in harness.
- **Integration role:** Human-readable ALPN contract feeding generated `.cnf`.
- **Risks:** Resume-time expectations assume extension renegotiation behavior that can vary by implementation details.
- **Study notes:** Unlike NPN, ALPN mismatch is expected to hard-fail (`NoApplicationProtocol`) in defined scenarios.

