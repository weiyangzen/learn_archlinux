# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/helpers/helpers.go

Source group: `group-033077-52c6eb64c4d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/helpers/helpers.go`

### Purpose
Central utility layer for CFSSL certificate/key handling: parsing, encoding, validation windows, TLS setup, signature/hash labeling, CT/OCSP SCT processing, and byte loading from file/env. It normalizes many input formats (PEM/DER/PKCS#7/PKCS#12) into Go crypto/x509 types plus CFSSL error semantics.

### Important symbols and configuration
- Time/constants and policy helpers:
  - `OneYear`, `OneDay`
  - `InclusiveDate`, `Jul2012`, `Apr2015`
  - `MonthsValid`, `ValidExpiry` (CAB Forum-era max validity logic)
- Key/cert introspection and algorithm mapping:
  - `KeyLength`, `SignerAlgo`
  - `SignatureString`, `HashAlgoString`
  - `StringTLSVersion` (maps `"1.2"`, `"1.1"`, default TLS1.0)
- Cert encoding/parsing:
  - `EncodeCertificatesPEM`, `EncodeCertificatePEM`
  - `ParseCertificatesPEM`, `ParseCertificatePEM`, `ParseOneCertificateFromPEM`
  - `ParseCertificatesDER` (tries PKCS#7, PKCS#12, then raw x509)
  - `ParseSelfSignedCertificatePEM`
- Cert pool and TLS wiring:
  - `LoadPEMCertPool`, `PEMToCertPool`
  - `LoadClientCertificate`, `CreateTLSConfig`
- Private key handling:
  - `ParsePrivateKeyPEM`, `ParsePrivateKeyPEMWithPassword`, `GetKeyDERFromPEM`
- CSR handling:
  - `ParseCSR`, `ParseCSRPEM`, `ParseCSRDER`
- CT/OCSP:
  - `SerializeSCTList`, `DeserializeSCTList`
  - `SCTListFromOCSPResponse`
- Misc:
  - Delegation extension OID/constants: `DelegationUsage`, `DelegationExtension`
  - `ReadBytes` supports `env:` and `file:` prefixes

### Dependencies
- Go stdlib crypto stack: `crypto/*`, `x509`, `tls`, `pkix`, `asn1`, `pem`, `time`, `os`, `strings`.
- CFSSL internals:
  - `cferr` for typed/wrapped errors.
  - `derhelpers` for DER private key parsing.
  - `pkcs7` helper package for SignedData extraction.
  - `log` for debug/critical logging.
- External crypto ecosystem:
  - CT libs (`certificate-transparency-go`, TLS marshal/unmarshal, CT x509 helpers).
  - `golang.org/x/crypto/{ocsp,pkcs12}`.

### Integration role
This file is a foundational adapter used by higher-level CFSSL and Moby-vendored certificate workflows. It shields callers from format diversity and low-level parsing details, returning normalized objects (`*x509.Certificate`, `crypto.Signer`, `*x509.CertPool`, `*tls.Config`) with consistent CFSSL error classes for upstream handling.

### Risks and edge cases
- `ValidExpiry` encodes historical CAB rules (39/60/120 months); not a full modern BR policy engine.
- `StringTLSVersion` defaults unknown input to TLS 1.0, which can silently weaken transport if caller input is wrong.
- `ParseCertificatesDER` does `pkcs12data.(crypto.Signer)` without type-check guard; malformed/unsupported PKCS#12 key type could panic.
- `ParseSelfSignedCertificatePEM` verifies signature with certificate’s own key but does not assert full trust semantics.
- `ReadBytes("env:NAME")` returns empty bytes with no error if env var is unset.
- PEM parsing accepts PKCS#7 SignedData only; other PKCS#7 content types are rejected.
- `SCTListFromOCSPResponse` treats missing SCT extension as empty list, which callers must interpret correctly.

### Study notes
- Error model is deliberate: internal parse detail may be logged, but exported errors are often generalized CFSSL categories.
- Parsing paths are “progressive fallback” (PEM->x509 then PKCS#7; DER->PKCS#7 then PKCS#12 then x509), useful to map when debugging input failures.
- CT serialization/deserialization strictly checks for trailing bytes, showing a defensive pattern worth mirroring in other binary parsers.


