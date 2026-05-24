# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/signer/signer.go

Source group: `group-033083-7cc9b21fdcaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/signer/signer.go`

**Purpose**
- Core CFSSL signer primitives for turning CSR input + signing policy into an `x509.Certificate` template ready for issuance.
- Defines request/subject/extension data structures, signer interface contract, default signature algorithm selection, CSR parsing, template population, SKI derivation, and certificate policy extension encoding.
- Also defines CT-related OIDs (`CTPoisonOID`, `SCTListOID`) used by higher-level precert/SCT flows.

**Important symbols and configuration**
- `type Signer interface`: integration contract (`Info`, policy getters/setters, DB accessor wiring, `SigAlgo`, `Sign`, request modifier hook).
- `type SignRequest`: signing payload fields; key knobs include `Hosts`, `Request` (CSR PEM/DER payload string), `Profile`, explicit `Serial`, validity overrides (`NotBefore`/`NotAfter`), `ReturnPrecert`, and `Metadata` for certdb persistence.
- `Profile(s, profileName)`: resolves named profile, falls back to default profile, errors if none.
- `DefaultSigAlgo(priv crypto.Signer)`: selects signature algorithm by CA key type/size/curve.
- `ParseCertificateRequest(...)`: parses CSR, validates CSR signature, builds certificate template, preserves SANs and selected extensions, handles BasicConstraints + DelegationUsage + optional extension copying via `profile.CopyExtensions`.
- `ComputeSKI(...)`: computes SKI as SHA-1 over `SubjectPublicKeyInfo.SubjectPublicKey` bytes.
- `FillTemplate(...)`: applies policy-driven defaults and overrides:
  - Key usages from profile (`profile.Usages()`), expiry/backdate/notBefore/notAfter behavior.
  - CA constraints (`IsCA`, path length), CA SAN stripping.
  - OCSP/CRL/Issuer URLs.
  - Certificate policies (`addPolicies`) and optional `OCSPNoCheck` extension.
- `addPolicies(...)`: manually ASN.1-encodes certificate policies and policy qualifiers (`id-qt-cps`, `id-qt-unotice`) into extension `2.5.29.32`.

**Dependencies**
- Go crypto/x509 stack (`crypto/*`, `crypto/x509`, `pkix`, `asn1`, `time`).
- CFSSL internal packages:
  - `config` (signing profiles, policy fields/usages)
  - `csr` (basic constraints struct)
  - `helpers` (delegation usage OID)
  - `cfssl/errors` wrapper (`cferr`)
  - `certdb` accessor interface
  - `info` API types

**Integration role**
- Sits at the boundary between API-level signing requests and certificate construction logic.
- Reused by concrete signer implementations that hold CA key/cert and execute actual `x509.CreateCertificate`.
- Encapsulates policy application logic so upstream handlers can pass request/profile data without replicating PKI semantics.

**Risks / edge cases**
- `DefaultSigAlgo` may return SHA-1 variants for weak/legacy key sizes/curves; acceptable for compatibility but security-sensitive.
- `FillTemplate` backdating defaults to 5 minutes if unspecified; affects validity semantics and audit expectations.
- `SignRequest.NotBefore/NotAfter` bypass backdating/expiry computation when provided; caller must ensure safe bounds.
- `CopyExtensions` can propagate CSR extensions; policy hygiene is critical to avoid unintended extension issuance.
- `ComputeSKI` uses SHA-1 by convention (standard SKI derivation), but SHA-1 may trigger policy concerns in strict environments.
- CA template path clears SAN/email/URI when `IsCA`; expected behavior but easy to miss in debugging.

**Study notes**
- Read alongside concrete signer implementation(s) to see where `ParseCertificateRequest` + `FillTemplate` are invoked in issuance flow.
- Trace profile fields in CFSSL config schema (`Expiry`, `Backdate`, `OCSPNoCheck`, `Policies`, `CAConstraint`) to understand runtime behavior.
- CT OIDs are declared here but consumed elsewhere; map call paths for `ReturnPrecert`/SCT population in related files.

