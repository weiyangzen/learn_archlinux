# Research: sources/virtualization-containers/podman/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/verify.go

Source group: `group-035493-90fc2ee3b67c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/debug.go`
- **Purpose**: Minimal shim for Go internal `godebug` behavior used by copied parser logic without importing internal runtime packages.
- **Important symbols/config**:
  - `type legacyGodebugSetting int`
  - `Value() string` returns numeric flag value as string.
  - `IncNonDefault()` is a no-op placeholder for telemetry/counter semantics.
- **Dependencies**: `fmt` only.
- **Integration role**: Supports `parser.go` (`x509negativeserial`) so legacy parser compiles and preserves switch-like behavior.
- **Risks**: `IncNonDefault` does nothing, so observability/metric side effects from upstream godebug are intentionally lost.
- **Study notes**: This is compatibility scaffolding, not feature logic.

### `sources/virtualization-containers/podman/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/doc.go`
- **Purpose**: Declares package intent and divergence: forked subset of Go `crypto/x509` (Go 1.23-based) for certificate parsing.
- **Important symbols/config**: Package-level documentation explains why strict RFC behavior was relaxed for SCEP/Windows interoperability.
- **Dependencies**: None (doc file).
- **Integration role**: Defines design contract for all files in this folder: parsing-focused legacy behavior for PKCS7/SCEP.
- **Risks**: Explicitly accepts behavior that may conflict with stricter RFC 5280 validation in modern upstream.
- **Study notes**: Read this first; it frames why parser decisions may look “less strict” than stdlib.

### `sources/virtualization-containers/podman/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/oid.go`
- **Purpose**: Implements ASN.1 OID representation/parsing/serialization independent from stdlib limitations.
- **Important symbols/config**:
  - `type OID struct { der []byte }` canonical DER-backed form.
  - Constructors/parsers: `ParseOID`, `OIDFromInts`, `UnmarshalText`, `UnmarshalBinary`, `newOIDFromDER`.
  - Equality/interoperability: `Equal`, `EqualASN1OID`.
  - Encoding helpers: base-128 int/big-int encode/decode, overflow-safe `String()`.
  - `errInvalidOID` central validation error.
- **Dependencies**: `encoding/asn1`, `math/big`, `math/bits`, `bytes`, `strings`, `strconv`.
- **Integration role**: Utility layer for extension/policy OID handling in legacy x509 parsing.
- **Risks**:
  - Mixed `int`/`int32` safety paths; guarded, but portability assumptions matter.
  - Big-int path complexity in `String()` increases edge-case surface.
- **Study notes**: Focus on canonical DER checks (`0x80` minimal encoding rules) and first two arc constraints (`0..2`, `<40` rule).

### `sources/virtualization-containers/podman/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/parser.go`
- **Purpose**: Core DER X.509 certificate parser producing `*crypto/x509.Certificate` with legacy compatibility.
- **Important symbols/config**:
  - Entry points: `ParseCertificates`, `parseCertificate`.
  - ASN.1 decoding helpers: `parseASN1String`, `parseName`, `parseAI`, `parseValidity`, `parseExtension`.
  - Public key decode: `parsePublicKey` (RSA/ECDSA/Ed25519/DSA).
  - Extension processors: `processExtensions` + per-extension parsers (SAN, KU, EKU, NameConstraints, AKID, etc.).
  - Compatibility flag: `x509negativeserial` (from `legacyGodebugSetting`).
  - Notable relaxation: AKID criticality rejection is commented out in `parseAuthorityKeyIdentifier`.
- **Dependencies**: heavy stdlib crypto/x509/pkix/asn1/net/url/time + `golang.org/x/crypto/cryptobyte`.
- **Integration role**: Main engine used by pkcs7 flow to parse certificates where stdlib behavior may reject legacy inputs.
- **Risks**:
  - Security/compliance drift vs upstream `crypto/x509` due to selective relaxations.
  - Parsing complexity and many manual ASN.1 branches raise maintenance and regression risk.
  - Some features are intentionally disabled/commented (`X25519`, cert policies parsing).
- **Study notes**: Trace `parseCertificate -> processExtensions` for behavior differences; this is where policy outcomes are decided.

### `sources/virtualization-containers/podman/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/pkcs1.go`
- **Purpose**: Local struct for ASN.1 PKCS#1 RSA public key fields.
- **Important symbols/config**: `pkcs1PublicKey { N *big.Int; E int }`.
- **Dependencies**: `math/big`.
- **Integration role**: Used in `parsePublicKey` (RSA branch) as decode target before conversion to `rsa.PublicKey`.
- **Risks**: Minimal; correctness depends on surrounding validation in parser.
- **Study notes**: Pure data model, no logic.

### `sources/virtualization-containers/podman/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/verify.go`
- **Purpose**: Validation helpers for mailbox/domain parsing used in SAN/name-constraint handling.
- **Important symbols/config**:
  - `rfc2821Mailbox`, `parseRFC2821Mailbox`.
  - `domainToReverseLabels` for domain normalization/validation.
  - Includes pragmatic allowances (quoted strings, some escaped forms, practical domain leniency).
- **Dependencies**: `bytes`, `strings`.
- **Integration role**: Called by `parser.go` (`parseSANExtension`, `parseNameConstraintsExtension`) to vet RFC822/domain constraints.
- **Risks**:
  - Deliberate leniency for real-world certs can admit edge-case addresses/domains that strict parsers reject.
  - Domain validation is ASCII/printable-focused, not full IDNA processing.
- **Study notes**: Distinguish syntactic acceptance (parser) from trust semantics (chain validation not implemented here).

### `sources/virtualization-containers/podman/vendor/github.com/smallstep/pkcs7/internal/legacy/x509/x509.go`
- **Purpose**: Shared constants/types/OID tables and algorithm mapping utilities for parser behavior.
- **Important symbols/config**:
  - Algorithm enums and stringers: `SignatureAlgorithm`, `PublicKeyAlgorithm`, `ExtKeyUsage`, `KeyUsage`.
  - OID registries for signature/public key/curves/extensions/AIA/EKU.
  - Mapping functions: `getSignatureAlgorithmFromAI`, `getPublicKeyAlgorithmFromOID`, `namedCurveFromOID`, `extKeyUsageFromOID`.
  - RSA-PSS strict parameter matching (`pssParameters*`, `pssParameters` struct).
  - `isIA5String` ASCII enforcement helper.
- **Dependencies**: `crypto`, `crypto/x509`, `crypto/x509/pkix`, `encoding/asn1`, `crypto/elliptic`, `unicode`, blank hash imports for registration.
- **Integration role**: Semantic lookup/config backbone consumed throughout `parser.go`.
- **Risks**:
  - Static OID tables can lag standards/upstream support.
  - Strict RSA-PSS parameter policy may reject uncommon but technically possible encodings.
- **Study notes**: Treat this file as the compatibility policy matrix; parser decisions defer to these mappings.

