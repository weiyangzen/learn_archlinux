# Research: sources/virtualization-containers/moby/vendor/github.com/digitorus/timestamp/signing_cert_v2_struct.go

Source group: `group-033285-f2cb87f74913`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/digitorus/timestamp/LICENSE`
- **Purpose**: Declares upstream licensing terms for vendored `digitorus/timestamp` code.
- **Important configuration/terms**: BSD 2-Clause; requires retaining copyright + license text in source/binary redistributions.
- **Dependencies**: None (legal metadata).
- **Integration role**: Governs how Moby can redistribute this vendored TSP implementation.
- **Risks**: Compliance risk if notices are removed from redistributed source/binaries.
- **Study notes**: Standard permissive license with warranty/liability disclaimer; low legal friction but attribution requirements remain mandatory.

### `sources/virtualization-containers/moby/vendor/github.com/digitorus/timestamp/README.md`
- **Purpose**: High-level package description: Go implementation of RFC3161 Time-Stamp Protocol.
- **Important symbols/configuration**: Signals RFC3161 scope; badges indicate CI/lint/security/docs status upstream.
- **Dependencies**: Conceptual dependency on RFC3161; no code-level details here.
- **Integration role**: Orientation doc for maintainers using the vendored package.
- **Risks**: Minimal; README is sparse, so implementation details must be learned from code.
- **Study notes**: Use this as scope confirmation only; protocol behavior is defined in `timestamp.go` + ASN.1 struct files.

### `sources/virtualization-containers/moby/vendor/github.com/digitorus/timestamp/borrowed.go`
- **Purpose**: Shared crypto/ASN.1 helpers borrowed from Go/x/crypto internals.
- **Important symbols/configuration**:
  - `hashOIDs`: map of `crypto.Hash` ↔ ASN.1 OIDs (SHA1/256/384/512).
  - `getHashAlgorithmFromOID`, `getOIDFromHashAlgorithm`: conversion helpers.
  - `asn1BitLength`: computes ASN.1 bit-string effective length.
- **Dependencies**: `crypto`, `encoding/asn1`.
- **Integration role**: Foundation utilities used by request/response parse and generation paths in `timestamp.go`.
- **Risks**:
  - Limited hash set (no SHA3 etc.) can reject otherwise valid inputs.
  - Borrowed code divergence from stdlib could require future sync.
- **Study notes**: Treat `crypto.Hash(0)` as “unknown/unsupported” sentinel throughout callers.

### `sources/virtualization-containers/moby/vendor/github.com/digitorus/timestamp/rfc3161_struct.go`
- **Purpose**: Internal ASN.1 model for RFC3161 request/response/TST fields.
- **Important symbols/configuration**:
  - `request`, `messageImprint`, `response`, `pkiStatusInfo`, `tstInfo`, `accuracy`, `qcStatement`.
  - ASN.1 tags/defaults (`optional`, `default:false`, context tags `0/1`).
  - `pkiStatusInfo.FailureInfo()` maps bit positions to local `FailureInfo` enum.
- **Dependencies**: `crypto/x509/pkix`, `encoding/asn1`, `math/big`, `time`.
- **Integration role**: Serialization/deserialization schema used directly by `ParseRequest`, `ParseResponse`, `populateTSTInfo`.
- **Risks**:
  - Tag/default mismatch would break interoperability.
  - `FailureInfo()` returns first matched flag only, not full multi-flag set.
- **Study notes**: This file is schema-centric; behavior lives in `timestamp.go`.

### `sources/virtualization-containers/moby/vendor/github.com/digitorus/timestamp/signing_cert_v2_struct.go`
- **Purpose**: ASN.1 structures for ESS `SigningCertificateV2` signed attribute.
- **Important symbols/configuration**:
  - `issuerAndSerial`, `generalNames`, `essCertIDv2`, `signingCertificateV2`.
  - `essCertIDv2.HashAlgorithm` optional (defaults to SHA-256 behavior).
- **Dependencies**: `crypto/x509/pkix`, `encoding/asn1`, `math/big`.
- **Integration role**: Used by `populateSigningCertificateV2Ext` to embed signer-cert binding in PKCS#7 signed attributes.
- **Risks**:
  - Encoding mistakes here directly affect verifier acceptance.
  - SHA-1 explicitly unsupported for v2 path in calling logic.
- **Study notes**: Critical for compliance with modern TSA signing attribute expectations.

### `sources/virtualization-containers/moby/vendor/github.com/digitorus/timestamp/timestamp.go`
- **Purpose**: Core RFC3161 logic: request creation/parsing, response parsing, timestamp token creation/signing, status/error handling.
- **Important symbols/configuration**:
  - Enums: `FailureInfo`, `Status` + `String()` methods.
  - Types: public `Request`, `Timestamp`, `RequestOptions`, `ParseError`.
  - Parse/build APIs: `ParseRequest`, `(*Request).Marshal`, `ParseResponse`, `Parse`, `CreateRequest`, `CreateResponseWithOpts`, `CreateResponse`, `CreateErrorResponse`.
  - Signing internals: `populateTSTInfo`, `populateSigningCertificateV2Ext`, `generateSignedData`, `digestAlgorithmToOID`.
  - Extension handling split: parsed `Extensions` vs outbound `ExtraExtensions`.
  - Qualified timestamp OID handling (`1.3.6.1.5.5.7.1.3`) and QC statement insertion.
- **Dependencies**:
  - Stdlib crypto/ASN.1/X.509/time/io packages.
  - External: `github.com/digitorus/pkcs7` for SignedData parsing/verification/building.
  - Internal helpers/types from other files (`hashOIDs`, ASN.1 structs, `asn1BitLength`).
- **Integration role**:
  - Primary package surface consumed by callers in vendored context.
  - Bridges RFC3161 data model to PKCS#7 signing/verification primitives.
- **Risks**:
  - `CreateRequest` uses `opts.hash()` before nil-checking `opts`; nil `opts` can panic despite comment claiming defaults.
  - Read loop in `CreateRequest` ignores non-EOF read errors (can hash partial data silently).
  - `ParseResponse` treats any status `>0` as error; informational statuses (e.g., waiting) are not modeled distinctly.
  - Algorithm support bounded to SHA1/256/384/512 mappings.
  - Signature verification in `Parse` only when certs are present in token; behavior differs if token omits certs.
- **Study notes**:
  - Check callers for `CreateRequest(..., nil)` safety and possible local guard patch.
  - Validate whether partial-read tolerance is acceptable for your threat model.
  - Understand `AddTSACertificate`/`SkipCertificates` behavior when producing detached certificate responses.

