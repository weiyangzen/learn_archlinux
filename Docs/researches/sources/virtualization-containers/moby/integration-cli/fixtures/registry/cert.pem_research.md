# Research: sources/virtualization-containers/moby/integration-cli/fixtures/registry/cert.pem

Source group: `group-032705-8749b540dbc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration-cli/fixtures/registry/cert.pem`

### Purpose
PEM-encoded X.509 certificate fixture for registry-related integration tests. It provides deterministic TLS material for test scenarios rather than production trust.

### Important Symbols / Configuration
- Format: `-----BEGIN CERTIFICATE-----` PEM block.
- Type: X.509 v3, self-issued/self-signed (`Issuer == Subject`).
- Subject/Issuer: `C=XX, L=Default City, O=Default Company Ltd, CN=localhost`.
- Validity window: **Mar 14, 2016 19:03:06 GMT** to **Mar 14, 2017 19:03:06 GMT** (expired).
- Key: RSA 2048-bit, exponent 65537.
- Signature algorithm: `sha256WithRSAEncryption`.
- Extensions:
- `Basic Constraints: CA:TRUE`
- Subject Key Identifier and Authority Key Identifier are identical (typical for self-signed certs).
- No Subject Alternative Name extension is visible in this cert.

### Dependencies
- Consumed by TLS/X.509 stacks used in integration tests (Go crypto/x509 / OpenSSL-equivalent behavior in runtime/tooling).
- Operationally depends on matching test private key and registry fixture wiring (outside this file).

### Integration Role
Acts as static test input under `integration-cli/fixtures/registry`, likely used to bootstrap HTTPS registry endpoints or trust-chain behavior in integration tests where `CN=localhost` is expected.

### Risks
- Expired cert can cause failures in tests that enforce current-time validity unless tests explicitly bypass/ignore validity checks.
- `CA:TRUE` may broaden trust semantics in tests if loaded as a CA certificate unintentionally.
- Missing SAN may fail hostname validation in modern TLS clients that require SAN over CN.
- Placeholder identity fields (`Default Company Ltd`, `C=XX`) can hide real-world hostname/PKI edge cases.

### Study Notes
- Treat as intentionally non-production crypto material.
- When debugging flaky TLS tests, check whether failures come from:
- certificate time validation,
- SAN/CN hostname verification rules,
- whether this cert is used as endpoint cert vs trust anchor.

