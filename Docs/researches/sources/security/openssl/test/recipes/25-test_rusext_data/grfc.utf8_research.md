# Research: sources/security/openssl/test/recipes/25-test_rusext_data/grfc.utf8

Source group: `group-027157-4d8a3f19d565`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/recipes/25-test_rusext_data/grfc.msb`

- **Purpose**: Text fixture for an X.509 CA certificate using Russian GOST crypto and Russian-language subject/issuer/extensions, rendered with escaped Unicode sequences (`\U....`) instead of literal UTF-8 characters.
- **Important symbols/configuration**:
  - Signature/PKI algorithms: `GOST R 34.11-94` + `GOST R 34.10-2001`.
  - CA semantics: `Basic Constraints: critical, CA:TRUE`; `Key Usage` includes cert/CRL signing.
  - Russian certificate metadata fields: `OGRN`, `INN`, Cyrillic org/location names.
  - Nonstandard/policy OIDs present in output: `1.3.6.1.4.1.311.21.1`, certificate policies (`KC1`, `KC2`, Any Policy).
  - Contains full PEM block; decoded textual header and PEM correspond to the same cert.
- **Dependencies**:
  - OpenSSL test harness for `25-test_rusext`.
  - Build/runtime support for GOST algorithm identifiers in certificate parsing/printing.
  - Stable text rendering rules for escaped multibyte output.
- **Integration role**:
  - Golden-output style baseline for verifying OpenSSL pretty-print behavior for Russian extensions and escaped-name formatting mode.
- **Risks**:
  - Fragile against formatting changes in OpenSSL text output (spacing, labels, escaping style).
  - Depends on exact encoding-render behavior; locale/terminal differences can cause mismatches if test normalization is weak.
  - Cert validity dates are fixed test data; any test that interprets “current validity” instead of static text could become flaky.
- **Study notes**:
  - Compare with `grfc.utf8`: content/cert bytes are effectively the same, but human-readable name rendering differs (escaped vs literal UTF-8).
  - Useful for tracing how OpenSSL maps ASN.1 string data to display encodings.

## `sources/security/openssl/test/recipes/25-test_rusext_data/grfc.utf8`

- **Purpose**: Companion fixture of the same certificate as `grfc.msb`, but rendered with literal UTF-8 Cyrillic text in issuer/subject/extension display.
- **Important symbols/configuration**:
  - Same serial, validity window, GOST signature algorithms, CA extensions, SKI, policy entries, and PEM payload as `grfc.msb`.
  - Human-readable fields include literal Russian strings (e.g., street/org/CN, CryptoPro tool info).
- **Dependencies**:
  - OpenSSL parsing and display path for UTF-8 output.
  - Test environment that preserves UTF-8 file content and comparison fidelity.
- **Integration role**:
  - Acts as UTF-8 expected-output baseline to validate correct non-ASCII rendering of Russian certificate extensions and DN attributes.
- **Risks**:
  - Encoding corruption risk if repository/tooling mishandles UTF-8 normalization.
  - Output drift risk if OpenSSL label wording or formatting changes between versions.
- **Study notes**:
  - Primary value is differential testing against `grfc.msb` to ensure both escaped and UTF-8 render paths remain correct.
  - Since PEM block matches, differences should be presentation-only, not certificate semantics.

