# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/certificate.go

Source group: `group-033964-8029b602a2a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/certificate.go`
- **Purpose**: PEM/DER conversion and parsing for X.509 certs, validity-window checking, CSR parsing, and RFC 5280-style serial generation.
- **Important symbols/config**:
  - `CertificatePEMType = "CERTIFICATE"`.
  - `MarshalCertificateToPEM`, `MarshalCertificatesToPEM`.
  - `UnmarshalCertificatesFromPEM` and `UnmarshalCertificatesFromPEMLimited(iterations)` (defensive parse limit).
  - `CheckExpiration(cert, epoch)` checks `NotBefore/NotAfter`.
  - `ParseCSR` accepts PEM types `"CERTIFICATE REQUEST"` and `"NEW CERTIFICATE REQUEST"`.
  - `GenerateSerialNumber()` uses 159-bit random integer (positive, <=20 bytes).
- **Dependencies**: stdlib `crypto/x509`, `encoding/pem`, `crypto/rand`, `math/big`, `time`, `io`, `bytes`.
- **Integration role**: Core certificate I/O/validation helpers used by higher-level signing/verification flows in sigstore consumers.
- **Risks**:
  - `UnmarshalCertificatesFromPEM` has no bound; large PEM bundles can be resource-heavy.
  - `CheckExpiration` error text for `NotBefore` says “issued time ... is before ...” though condition is “issued after epoch” (message wording ambiguity).
  - `ParseCSR` only decodes first PEM block.
- **Study notes**: Compare where limited vs unlimited PEM decode is used; prefer limited path for untrusted input.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/doc.go`
- **Purpose**: Package doc stub for `cryptoutils`.
- **Important symbols/config**: No runtime symbols; documentation-only.
- **Dependencies**: none beyond package declaration.
- **Integration role**: Defines package intent (“handling cryptographic materials”) for generated docs.
- **Risks**: None functionally.
- **Study notes**: Useful anchor when mapping package boundaries in vendored sigstore code.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/generic.go`
- **Purpose**: Shared PEM encoding primitive.
- **Important symbols/config**:
  - `type PEMType string`.
  - `PEMEncode(typeStr, bytes)` wraps `pem.EncodeToMemory`.
- **Dependencies**: stdlib `encoding/pem`.
- **Integration role**: Central helper used by cert/public/private key marshaling to standardize PEM block creation.
- **Risks**: Minimal; no validation of block type/value semantics.
- **Study notes**: Track all `PEMType` constants across package to understand accepted serialization formats.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/password.go`
- **Purpose**: Password acquisition abstraction for key encryption/decryption flows.
- **Important symbols/config**:
  - `PassFunc func(bool) ([]byte,error)`.
  - `Read` var (defaults to `readPasswordFn`) for fuzz/test override.
  - Source precedence: `COSIGN_PASSWORD` env, terminal hidden input, then piped stdin.
  - `StaticPasswordFunc`, `SkipPassword`, `GetPasswordFromStdIn(confirm)`.
- **Dependencies**: stdlib `os`, `io`, `fmt`, `errors`; external `golang.org/x/term`.
- **Integration role**: Injected into private-key APIs (`pf PassFunc`) to decouple crypto operations from interactive input.
- **Risks**:
  - `COSIGN_PASSWORD` and piped stdin can leave secrets in process env/input streams.
  - Password compare uses `string(pw1) != string(pw2)` (not constant-time, though acceptable for equality check UX path).
- **Study notes**: Check caller behavior for newline trimming when reading piped stdin; raw `io.ReadAll` may include trailing newline.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/privatekey.go`
- **Purpose**: Generate, marshal/unmarshal, and optionally encrypt private keys; emit paired public key PEM.
- **Important symbols/config**:
  - PEM types: `"PRIVATE KEY"`, `"EC PRIVATE KEY"`, `"RSA PRIVATE KEY"`, `"ENCRYPTED SIGSTORE PRIVATE KEY"`, legacy `"ENCRYPTED COSIGN PRIVATE KEY"`.
  - `GeneratePEMEncodedECDSAKeyPair`, `GeneratePEMEncodedRSAKeyPair`.
  - `MarshalPrivateKeyToDER/PEM`, `MarshalPrivateKeyToEncryptedDER`.
  - `UnmarshalPEMToPrivateKey(pf)` supports PKCS#8, PKCS#1 RSA, SEC1 EC, encrypted variants.
  - Encryption via `encrypted.Encrypt/Decrypt` (`go-securesystemslib/encrypted`).
- **Dependencies**: stdlib crypto packages + external `github.com/secure-systems-lab/go-securesystemslib/encrypted`.
- **Integration role**: Key material lifecycle utilities for sigstore-style keypair generation/import/export compatibility.
- **Risks**:
  - For encrypted PEM blocks, if `pf == nil` or returns `nil` password, code attempts parse without decrypting; failure mode depends on content.
  - `pf(true)` confirmation semantics are delegated to caller implementation; weak caller UX could bypass confirmation.
- **Study notes**: Review encryption format/version details in `go-securesystemslib/encrypted` to assess interoperability and KDF strength.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/publickey.go`
- **Purpose**: Public key parse/serialize, key-ID derivation, equality checks, and lightweight key policy validation.
- **Important symbols/config**:
  - PEM types: `"PUBLIC KEY"`, `"RSA PUBLIC KEY"`.
  - `UnmarshalPEMToPublicKey`, `MarshalPublicKeyToDER/PEM`.
  - `SKID(pub)` computes SHA-1 of SPKI BIT STRING per RFC 5280.
  - `EqualKeys` supports RSA/ECDSA/Ed25519; mismatch error includes SKID hex.
  - `ValidatePubKey` (deprecated) only checks RSA sizes `{2048,3072,4096}` and ECDSA curves `{P256,P384,P521}`.
- **Dependencies**: stdlib crypto/x509/asn1, `slices` (Go 1.21+), SHA-1 (intentional for SKID standard use).
- **Integration role**: Public key normalization and policy gate before trust/signature workflows.
- **Risks**:
  - SHA-1 is weak generally, but used here for RFC SKID compatibility (non-signature use).
  - `ValidatePubKey` explicitly deprecated; relying on it may miss stronger policy checks.
- **Study notes**: Identify call sites still using `ValidatePubKey`; migrate to `goodkey.ValidatePubKey` where available.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/safestring.go`
- **Purpose**: Generate cryptographically random URL-safe tokens.
- **Important symbols/config**:
  - `GenerateRandomURLSafeString(entropyLength uint) string`.
  - Entropy bits rounded up to bytes: `(entropyLength + 7)/8`.
  - Encoded with `base64.RawURLEncoding` (no padding).
- **Dependencies**: stdlib `crypto/rand`, `encoding/base64`.
- **Integration role**: Utility for random identifiers/challenges where URL-safe text is needed.
- **Risks**:
  - `rand.Read` error is ignored (`_, _ = rand.Read`); potential silent weak/empty randomness on failure.
  - Output entropy may exceed requested bits due to byte rounding.
- **Study notes**: Consider whether callers need exact-bit masking and whether ignored RNG errors should be propagated.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/sans.go`
- **Purpose**: Encode/decode `OtherName` SAN extension and aggregate SAN strings from certificates.
- **Important symbols/config**:
  - OIDs: `OIDOtherName = 1.3.6.1.4.1.57264.1.7`, `SANOID = 2.5.29.17`.
  - `OtherName` struct with UTF-8 explicit tag 0 value.
  - `MarshalOtherNameSAN(name, critical)` builds SAN extension.
  - `UnmarshalOtherNameSAN(exts)` expects exactly one matching `OtherName`.
  - `GetSubjectAlternateNames(cert)` merges DNS/email/IP/URI + optional OtherName.
- **Dependencies**: stdlib `crypto/x509`, `crypto/x509/pkix`, `encoding/asn1`, `fmt`, `errors`.
- **Integration role**: Supports Fulcio-style identity embedding in cert SANs and extraction for identity checks/display.
- **Risks**:
  - `UnmarshalOtherNameSAN` errors on multiple OtherNames; strictness may reject otherwise parseable certs.
  - `GetSubjectAlternateNames` suppresses `OtherName` parse errors, potentially hiding malformed extension issues.
- **Study notes**: Compare this custom OID handling with upstream Fulcio identity expectations and any RFC-conformance constraints in verifier code.

