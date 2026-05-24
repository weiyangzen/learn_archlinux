# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/signer/local/local.go

Source group: `group-033084-6c09114dca38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/signer/local/local.go`

### Purpose
Implements CFSSL’s in-process (“local”) X.509 signer: loads CA cert/key, validates signing policy, builds certificate templates from CSRs, applies policy/whitelists/linting, signs certs, optionally submits precerts to CT logs, and optionally persists issued cert metadata to certdb.

### Important symbols and configuration
- `type Signer`
  - Core state: `ca`, `priv`, `sigAlgo`, `policy`, optional `dbAccessor`, optional `lintPriv`.
- `NewSigner`, `NewSignerFromFile`
  - Initializes signer and policy.
  - Generates one-off ECDSA P-256 `lintPriv` when any profile/default enables linting (`LintErrLevel > 0`).
  - Supports encrypted CA key via `CFSSL_CA_PK_PASSWORD`.
- `Sign(req signer.SignRequest)`
  - Main issuance pipeline.
  - Parses CSR PEM, enforces CSR whitelist (`profile.CSRWhitelist`) and host override (`OverrideHosts`).
  - Applies subject merge (`PopulateSubjectFromCSR`), name whitelist checks (`NameWhitelist`), CA constraint/pathlen checks.
  - Serial handling: client-provided (`ClientProvidesSerialNumbers`) or generated random 20-byte RFC5280-compatible serial.
  - Enforces extension allowlist (`ExtensionWhitelist`) for custom extensions.
  - Fills validity/usages via `signer.FillTemplate`.
  - CT flow: creates poisoned precert (`CTPoisonOID`), submits to `profile.CTLogServers`, embeds SCT list extension (`SCTListOID`).
  - Persists issued cert record if `dbAccessor` is set.
- `lint(...)` and `LintError`
  - Pre-issuance zlint checks via `zlint.LintCertificateEx`; returns structured failing lint results above configured severity.
- `SignFromPrecert(...)`
  - Verifies issuer signature and poison extension, removes poison, adds SCT list, re-signs final cert (lint disabled here by design).
- Utility/accessors
  - `Info`, `Certificate`, `SigAlgo`, `Policy`, `SetPolicy`, DB accessor setters/getter, noop `SetReqModifier`.

### Dependencies
- Go crypto/x509 stack for cert creation/parsing.
- CFSSL packages: `config`, `signer`, `helpers`, `certdb`, `info`, `errors`.
- CT client libs: `certificate-transparency-go`, `client`, `jsonclient`.
- Linting: `zcrypto/x509`, `zlint/v3`.
- Stdlib networking/parsing for SAN host classification (`net`, `mail`, `url`).

### Integration role
Acts as the concrete signer backend for CFSSL local CA operations inside vendored Moby context. It is the enforcement point for issuance policy, SAN/subject constraints, CT integration, and issuance bookkeeping.

### Risks and edge cases
- `lintPriv` supports only ECDSA path in current switch; future non-ECDSA lint key types would fail until implemented.
- `SignFromPrecert` explicitly skips profile revalidation/lint reapplication; caller must ensure policy consistency.
- CT submission errors are hard-fail during issuance when CT servers are configured.
- CA pathlen enforcement is strict; misconfigured CA/profile can block intermediate issuance.
- Extension handling trusts hex-decoded caller values if OID is allowlisted; malformed semantic content may still pass this layer.
- DB insertion failure fails issuance return after cert signing step (operational coupling to storage availability).

### Study notes
- Read `signer.FillTemplate` and profile structs to understand final field precedence after CSR copy/overrides.
- Trace `profile.LintRegistry` construction elsewhere to see which lints are active.
- Confirm how `certdb.Accessor` failure is handled operationally in calling services (retry vs fail-fast).
- For CT behavior, compare `Sign` precert path vs `SignFromPrecert` path for production workflow choices.

