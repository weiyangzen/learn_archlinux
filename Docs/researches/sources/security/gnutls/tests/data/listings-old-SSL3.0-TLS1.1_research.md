# Research: sources/security/gnutls/tests/data/listings-old-SSL3.0-TLS1.1

Source group: `group-026720-d429b925b843`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/tests/data/large-cert.pem`
- Purpose: PEM-encoded X.509 test certificate with an unusually large extension payload to stress certificate parsing/size handling in GnuTLS tests.
- Important symbols/configuration: `CN=server-1`, issuer `CN=CA-00`, very long validity (`2018-07-26` to `9999-12-31`), SAN includes `localhost`, RSA key, and a massive custom extension block.
- Dependencies: Consumed by GnuTLS cert parsing/verification test binaries and PEM/X.509 loaders.
- Integration role: Negative/edge-case fixture for memory bounds, DER length handling, and extension decoding behavior.
- Risks: Can mask parser bugs if tests only check “loads/doesn’t load” without strict extension semantics; huge size may trigger OOM/time issues on constrained runners.
- Study notes: Decode with `certtool -i`/`openssl x509 -text` to map unknown OIDs and confirm whether the long extension is intentionally non-semantic filler.

## `sources/security/gnutls/tests/data/listings-DTLS1.0`
- Purpose: Golden output for cipher/protocol listing under priority `NORMAL:-VERS-ALL:+VERS-DTLS1.0`.
- Important symbols/configuration: DTLS1.0-only protocol line; CBC+SHA1 suites with RSA/DHE/ECDHE.
- Dependencies: Tied to GnuTLS priority-string parser and `gnutls-cli --priority ... --list` style output.
- Integration role: Regression baseline ensuring protocol filtering selects DTLS1.0 set.
- Risks: Legacy crypto (SHA1/CBC) may change across policy updates, causing brittle expected-output failures.
- Study notes: Compare against current defaults to see whether this file represents frozen historical behavior.

## `sources/security/gnutls/tests/data/listings-SSL3.0`
- Purpose: Expected listing for SSL3.0 with explicit `+ARCFOUR-128`.
- Important symbols/configuration: Priority string enables SSL3.0 and RC4 suites (`*_ARCFOUR_128_SHA1`).
- Dependencies: Priority parser + algorithm enable/disable policy.
- Integration role: Validates that explicit RC4 inclusion affects suite enumeration for SSL3.0.
- Risks: SSL3.0/RC4 are deprecated; builds with stricter crypto policy may intentionally diverge.
- Study notes: Useful to identify “policy vs parser” failures when tests break on hardened systems.

## `sources/security/gnutls/tests/data/listings-SSL3.0-TLS1.1`
- Purpose: Baseline for mixed-version enablement (`SSL3.0`, `TLS1.0`, `TLS1.1`).
- Important symbols/configuration: `NORMAL:-VERS-ALL:+VERS-TLS1.0:+VERS-SSL3.0:+VERS-TLS1.1`.
- Dependencies: Version filtering and suite compatibility mapping.
- Integration role: Confirms multi-version ordering/selection behavior.
- Risks: Output can drift if SSL3.0 is compiled out.
- Study notes: Cross-check with `listings-old-SSL3.0-TLS1.1` to detect behavior-history changes.

## `sources/security/gnutls/tests/data/listings-TLS1.0`
- Purpose: Expected cipher/protocol listing for TLS1.0-only mode.
- Important symbols/configuration: `+VERS-TLS1.0`; same CBC/SHA1 family as adjacent legacy listings.
- Dependencies: Priority-string version filtering.
- Integration role: Regression anchor for TLS1.0 enumeration.
- Risks: System crypto policy may suppress TLS1.0 in runtime contexts.
- Study notes: Distinguish library capability tests from policy-enforced runtime behavior.

## `sources/security/gnutls/tests/data/listings-TLS1.1`
- Purpose: Expected listing for TLS1.1-only mode.
- Important symbols/configuration: `+VERS-TLS1.1`; suite set mirrors TLS1.0 case.
- Dependencies: Protocol gating logic.
- Integration role: Checks TLS1.1 inclusion and consistent suite output format.
- Risks: TLS1.1 deprecation can invalidate assumptions on modern hardened configs.
- Study notes: Good candidate for conditional testing by policy profile.

## `sources/security/gnutls/tests/data/listings-legacy1`
- Purpose: Minimal legacy-priority expected output selecting one RSA GCM suite.
- Important symbols/configuration: `NONE:+VERS-TLS-ALL:+MAC-ALL:+RSA:+AES-128-GCM:+SIGN-ALL:+COMP-NULL`.
- Dependencies: Token combinator logic in priority engine.
- Integration role: Verifies narrow suite construction from granular tokens.
- Risks: `+VERS-TLS-ALL` but result only TLS1.0–1.2; assumptions may break if TLS1.3 handling changes.
- Study notes: Demonstrates how `NONE` baseline plus additive tokens yields deterministic single-suite output.

## `sources/security/gnutls/tests/data/listings-legacy2`
- Purpose: Same pattern as legacy1 but for CAMELLIA-256-GCM.
- Important symbols/configuration: `+CAMELLIA-256-GCM`, resulting `TLS_RSA_CAMELLIA_256_GCM_SHA384`.
- Dependencies: CAMELLIA support compiled/enabled.
- Integration role: Confirms legacy algorithm availability and naming stability.
- Risks: Optional algorithm removal can cause expected empty listing.
- Study notes: Useful probe for build-time crypto feature matrix.

## `sources/security/gnutls/tests/data/listings-legacy3`
- Purpose: Legacy listing with `+CTYPE-OPENPGP` added.
- Important symbols/configuration: Same cipher outcome as legacy2 despite certificate-type token.
- Dependencies: OpenPGP cert-type support path in priority evaluation.
- Integration role: Tests that enabling OpenPGP cert type does not unexpectedly alter suite selection here.
- Risks: If OpenPGP support is removed, parsing may fail or behavior diverge.
- Study notes: Compare directly with legacy2/legacy4 to isolate cert-type token effects.

## `sources/security/gnutls/tests/data/listings-legacy4`
- Purpose: Legacy listing with explicit `-CTYPE-OPENPGP`.
- Important symbols/configuration: Same resulting suite/protocol lines as legacy2/legacy3.
- Dependencies: Cert-type toggling in priority parser.
- Integration role: Ensures explicit exclusion of OpenPGP does not perturb this RSA X.509 suite set.
- Risks: Subtle parser regressions could change behavior only under cert-type toggles.
- Study notes: Triad (legacy2/3/4) is a focused differential test set.

## `sources/security/gnutls/tests/data/listings-old-SSL3.0-TLS1.1`
- Purpose: Historical baseline for the same mixed-version priority as `listings-SSL3.0-TLS1.1`.
- Important symbols/configuration: Includes `Protocols: VERS-TLS1.0, VERS-SSL3.0, VERS-TLS1.1` (note SSL3.0 listed).
- Dependencies: Output-format and protocol-reporting behavior from older versions.
- Integration role: Backward-compat regression reference during transitions.
- Risks: Duplication can cause confusion about which expected file is authoritative in a given test.
- Study notes: Track which test harness references `old` vs non-`old` fixture to interpret failures.

## `sources/security/gnutls/tests/data/pkcs7-cat-ca.pem`
- Purpose: Certificate chain fixture used in PKCS#7/Catalog verification tests (Microsoft-oriented chain material).
- Important symbols/configuration: Multiple PEM cert blocks; includes malformed headers `-----ABEGIN CERTIFICATE-----` for two blocks.
- Dependencies: PEM reader robustness, PKCS#7 chain-building/verification code.
- Integration role: Tests handling of mixed/possibly malformed chain inputs and trust path extraction.
- Risks: Malformed PEM delimiters may intentionally force partial parse behavior; if unintended, can create flaky/implicit test assumptions.
- Study notes: Verify whether malformed headers are expected by matching test assertions (e.g., expected cert count).

## `sources/security/gnutls/tests/data/test2.cat`
- Purpose: Raw binary Microsoft catalog (`.cat`) sample for PKCS#7/CMS decoding tests.
- Important symbols/configuration: Contains OIDs under `1.3.6.1.4.1.311.*`, embedded signer/cert data, and signed attributes.
- Dependencies: CMS/PKCS#7 parser, ASN.1 decoder, Microsoft catalog attribute handling.
- Integration role: Primary input for extraction tests that produce decoded metadata and payload dumps.
- Risks: Non-UTF8/binary content is easy to corrupt via text tooling; line-ending normalization can break tests.
- Study notes: Treat as binary fixture; inspect with ASN.1 tools rather than text editors.

## `sources/security/gnutls/tests/data/test2.cat.data`
- Purpose: Extracted eContent payload from `test2.cat`, likely used to validate detached-content decoding.
- Important symbols/configuration: Microsoft-specific attribute blocks (`1.3.6.1.4.1.311.12.*`) and UTF-16LE-like strings (file/OS attributes).
- Dependencies: Output of catalog content extraction path.
- Integration role: Golden intermediate artifact to compare against parser output.
- Risks: Encoding-sensitive; accidental transcoding will invalidate binary-equivalent comparisons.
- Study notes: Compare bytewise with extracted content from current parser to isolate extraction regressions.

## `sources/security/gnutls/tests/data/test2.cat.out`
- Purpose: Canonical decoded output for `test2.cat` including signer info, cert PEM, and PKCS#7 PEM.
- Important symbols/configuration:  
  `eContent Type: 1.3.6.1.4.1.311.10.1`, signer serial `1656c8...`, `Signature Algorithm: RSA-SHA1`, expected cert count `1`.
- Dependencies: Test driver output formatting and PEM re-encoding behavior.
- Integration role: Golden-text regression target for end-to-end catalog parse/print path.
- Risks: Extremely format-sensitive (whitespace/order/hex casing); harmless formatting changes can fail tests.
- Study notes: When failures occur, classify first as semantic vs formatting drift before updating fixture.

