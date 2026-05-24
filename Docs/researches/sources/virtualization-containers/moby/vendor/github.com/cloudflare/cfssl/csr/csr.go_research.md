# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/csr/csr.go

Source group: `group-033075-619c00059044`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/csr/csr.go`

### Purpose
Implements CFSSL CSR request modeling and CSR/key generation logic. It maps JSON/YAML request structs into `x509.CertificateRequest`, generates private keys (`rsa`/`ecdsa`/`ed25519`), emits PEM/DER CSR material, and supports limited CA/extension embedding.

### Important symbols and configuration
- `Name`: Subject fields (`C/ST/L/O/OU/E`, `SerialNumber`, custom `OID` map).
- `KeyRequest`:
  - Fields: `A` (`algo`), `S` (`size`).
  - Defaults via `NewKeyRequest()`: `ecdsa` + P-256.
  - `Generate()` enforces:
    - RSA: 2048–8192.
    - ECDSA: P-256/384/521 only.
    - Ed25519: seed-based key derivation.
  - `SigAlgo()` maps key params to X.509 signature algorithms.
- `CertificateRequest`: Core API payload (`CN`, `Names`, `Hosts`, `KeyRequest`, `CA`, `DelegationEnabled`, `Extensions`, `CRL`).
- `CAConfig`: CA CSR controls (`PathLength`, `PathLenZero`, `Expiry`, `Backdate`).
- `ParseRequest(req)`: Generates private key PEM + CSR PEM from request.
- `GenerateDER(priv, req)` / `Generate(priv, req)`: Build CSR from existing signer; classify `Hosts` into IP/email/URI/DNS SANs.
- `ExtractCertificateRequest(cert)`: Reverse-maps an existing cert into request template.
- `Generator{Validator}` + `ProcessRequest`: Validation wrapper over `ParseRequest`.
- Extension helpers:
  - `appendCAInfoToCSR`: adds basic constraints extension (`2.5.29.19`, critical).
  - `appendExtensionsToCSR`: appends caller extensions.

### Dependencies
- Go crypto/x509 stack: `crypto/*`, `x509`, `pkix`, `asn1`, `pem`.
- Parsing helpers: `net`, `mail`, `url`, `strconv`, `strings`.
- CFSSL internals:
  - `cfssl/errors` (`cferr`) for typed wrapping.
  - `helpers` for signer algo, CSR parsing, delegation extension.
  - `helpers/derhelpers` for Ed25519 private key marshal.
  - `log` for operational logging.

### Integration role
Vendored CFSSL component used by higher-level certificate issuance flows (likely in Moby vendor context) to:
1. Accept structured CSR intent.
2. Optionally validate via external policy (`Generator.Validator`).
3. Produce key + CSR artifacts for downstream signing/CA pipelines.

### Risks / edge cases
- `ParseRequest` explicitly skips semantic validation; correctness depends on external validator.
- `GenerateDER` host classification order can misclassify ambiguous strings (URI vs DNS precedence after email parse).
- `IsNameEmpty` ignores `E`, `SerialNumber`, and custom OIDs.
- `DelegationEnabled` uses `tpl.Extensions` when appending (`append(tpl.Extensions, ...)`) rather than current `ExtraExtensions`; may be unintended behavior.
- `CRL` field exists in `CertificateRequest` but is not consumed in this file.
- `appendExtensionsToCSR` never errors despite returning `error` (API shape implies future checks but none currently).

### Study notes
- Understand division of responsibility: this package focuses on construction, not policy.
- Track how `helpers.DelegationExtension` is interpreted by issuers to confirm delegation semantics.
- Review call sites of `Generator.Validator` to assess real validation guarantees.
- Compare extension behavior with Go `x509.CertificateRequest` expectations, especially `Extensions` vs `ExtraExtensions`.

