# Research: sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/certificate.go

Source group: `group-027830-66acf42c9978`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `certificate.go`
- **Purpose**: Core X.509 certificate helpers for PEM/DER conversion, PEM chain parsing, expiration checks, CSR parsing, and RFC5280-compliant serial generation.
- **Important symbols/config**:
  - `CertificatePEMType = "CERTIFICATE"`.
  - `MarshalCertificateToPEM`, `MarshalCertificatesToPEM`.
  - `UnmarshalCertificatesFromPEM` and bounded variant `UnmarshalCertificatesFromPEMLimited(iterations int)`.
  - `CheckExpiration(cert, epoch)` checks `NotBefore/NotAfter` against caller-supplied time.
  - `ParseCSR` accepts PEM types `"CERTIFICATE REQUEST"` and `"NEW CERTIFICATE REQUEST"`.
  - `GenerateSerialNumber` uses 159-bit randomness to keep serial positive and <=20 bytes.
- **Dependencies**: stdlib only (`crypto/x509`, `encoding/pem`, `crypto/rand`, `math/big`, `time`, etc.).
- **Integration role**: Utility layer likely reused by key/cert loading and signing flows in sigstore/buildah vendored code.
- **Risks**:
  - Unbounded `UnmarshalCertificatesFromPEM` can parse arbitrarily long input (DoS/memory risk); limited variant mitigates if adopted by callers.
  - `LoadCertificatesFromPEM` reads full stream into memory.
  - `CheckExpiration` message for `NotBefore.After(epoch)` says “issued time ... is before ...” (wording appears inverted).
- **Study notes**:
  - Verify call sites prefer `UnmarshalCertificatesFromPEMLimited`.
  - Confirm how callers set `epoch` (current time vs signature/rekor-integrated timestamp).

### `doc.go`
- **Purpose**: Package-level documentation marker for `cryptoutils`.
- **Important symbols/config**: No runtime symbols.
- **Dependencies**: None beyond package declaration.
- **Integration role**: Improves generated Go docs; no behavior impact.
- **Risks**: None.
- **Study notes**: Treat as documentation-only file.

### `generic.go`
- **Purpose**: Minimal PEM abstraction shared across key/cert helpers.
- **Important symbols/config**:
  - `type PEMType string`.
  - `PEMEncode(typeStr PEMType, bytes []byte) []byte`.
- **Dependencies**: stdlib `encoding/pem`.
- **Integration role**: Common encoding primitive used by private/public/certificate marshaling functions.
- **Risks**: No validation of `typeStr` or payload; relies on callers.
- **Study notes**: Central constant typing (`PEMType`) helps avoid string drift across files.

### `password.go`
- **Purpose**: Password acquisition and prompting abstraction for private-key encryption/decryption flows.
- **Important symbols/config**:
  - `PassFunc func(bool) ([]byte,error)` callback contract (`bool` means confirmation desired).
  - `Read` variable (defaults to `readPasswordFn`) is overridable for fuzz/tests.
  - `readPasswordFn` priority: `COSIGN_PASSWORD` env -> TTY hidden input -> piped `stdin`.
  - `StaticPasswordFunc`, `SkipPassword`, `GetPasswordFromStdIn(confirm bool)`.
- **Dependencies**: stdlib + `golang.org/x/term`.
- **Integration role**: Injected into key generation/marshal/unmarshal APIs in `privatekey.go`.
- **Risks**:
  - `COSIGN_PASSWORD` in env may be exposed via process environment inspection.
  - Piped input uses `io.ReadAll(os.Stdin)` (can include trailing newline; caller must tolerate).
  - Password comparison uses string conversion (not constant-time; acceptable for equality UX but worth noting).
- **Study notes**:
  - Check callers trim newline for piped secrets if needed.
  - Verify non-interactive environments intentionally rely on env/piped behavior.

### `privatekey.go`
- **Purpose**: Private-key generation, PKCS#8 marshaling, PEM conversion, and optional sigstore/cosign-style encrypted key handling.
- **Important symbols/config**:
  - PEM constants: `"PRIVATE KEY"`, `"EC PRIVATE KEY"`, `"RSA PRIVATE KEY"`, `"ENCRYPTED SIGSTORE PRIVATE KEY"`, legacy `"ENCRYPTED COSIGN PRIVATE KEY"`.
  - `GeneratePEMEncodedECDSAKeyPair`, `GeneratePEMEncodedRSAKeyPair`.
  - `MarshalPrivateKeyToDER/PEM`, `MarshalPrivateKeyToEncryptedDER`.
  - `UnmarshalPEMToPrivateKey` supports PKCS8, PKCS1 RSA, SEC1 EC, encrypted sigstore/cosign blocks.
  - `pemEncodeKeyPair` controls encryption based on `PassFunc` behavior (`nil` password => unencrypted).
- **Dependencies**: stdlib crypto packages + `github.com/secure-systems-lab/go-securesystemslib/encrypted`.
- **Integration role**: Main private-key IO boundary for sigstore-style key material in vendored consumers.
- **Risks**:
  - If encrypted PEM is provided but `pf` is nil (or returns nil password), code attempts PKCS8 parse of still-encrypted bytes, yielding parse errors rather than explicit “missing password”.
  - Encryption algorithm/parameters are delegated to external `encrypted` library; security properties depend on that implementation/version.
  - `MarshalPrivateKeyToEncryptedDER` hard-fails on nil password, but keypair generator path silently falls back to plaintext if password nil.
- **Study notes**:
  - Audit caller expectations around nil `PassFunc` and nil returned password.
  - Confirm compatibility requirements for legacy `"ENCRYPTED COSIGN PRIVATE KEY"`.

### `publickey.go`
- **Purpose**: Public-key parse/marshal helpers, key equality checks, SKID generation, and basic key policy validation.
- **Important symbols/config**:
  - PEM constants: `"PUBLIC KEY"`, `"RSA PUBLIC KEY"`.
  - `UnmarshalPEMToPublicKey`, `MarshalPublicKeyToDER/PEM`.
  - `SKID(pub)` computes SHA-1 over SPKI subjectPublicKey bitstring (RFC5280 method).
  - `EqualKeys(first, second)` supports RSA/ECDSA/Ed25519 and emits SKID-based mismatch diagnostics.
  - `ValidatePubKey` (deprecated) allows RSA 2048/3072/4096; ECDSA P-256/P-384/P-521; Ed25519 accepted.
- **Dependencies**: stdlib crypto/x509/asn1/hex + Go `slices`.
- **Integration role**: Key canonicalization and compatibility checks for verification/signing pipelines.
- **Risks**:
  - SHA-1 usage is intentional for SKID/RFC compatibility, not collision-resistant identity.
  - `ValidatePubKey` is explicitly deprecated; callers should migrate to stronger validation (`goodkey.ValidatePubKey`).
  - Error message typo: “supported supported”.
- **Study notes**:
  - Distinguish SKID diagnostic use from security assertions.
  - Locate and assess remaining call sites using deprecated validator.

### `safestring.go`
- **Purpose**: Generate cryptographically random URL-safe tokens with requested entropy length.
- **Important symbols/config**:
  - `GenerateRandomURLSafeString(entropyLength uint) string`.
  - Entropy bytes computed as `(entropyLength + 7) / 8`, then `base64.RawURLEncoding`.
- **Dependencies**: stdlib `crypto/rand`, `encoding/base64`.
- **Integration role**: Utility for nonce/token generation without padding and URL escaping issues.
- **Risks**:
  - Ignores `rand.Read` error (`_, _ = rand.Read(b)`), so catastrophic RNG failure yields predictable/zeroed output handling ambiguity.
  - Actual entropy may exceed requested bits due to byte rounding.
- **Study notes**:
  - Consider whether callers need exact-bit entropy or minimum-bit entropy.
  - If hard security boundary, error-returning API would be safer.

### `sans.go`
- **Purpose**: Encode/decode SAN `OtherName` values (Fulcio-focused UTF-8 variant) and aggregate SAN extraction from certificates.
- **Important symbols/config**:
  - OIDs: `OIDOtherName = 1.3.6.1.4.1.57264.1.7`, `SANOID = 2.5.29.17`.
  - `OtherName` ASN.1 struct with UTF-8 `Value`.
  - `MarshalOtherNameSAN(name, critical)` builds SAN extension payload.
  - `UnmarshalOtherNameSAN(exts)` validates SAN extension structure, extracts exactly one matching OtherName.
  - `GetSubjectAlternateNames(cert)` merges DNS/email/IP/URI plus optional OtherName.
- **Dependencies**: stdlib `crypto/x509`, `crypto/x509/pkix`, `encoding/asn1`.
- **Integration role**: Bridges standard x509 SAN fields with sigstore/Fulcio-specific identity embedding.
- **Risks**:
  - `UnmarshalOtherNameSAN` fails if multiple matching OtherName values exist (strictness may reject otherwise valid certs with multi-identity SAN design).
  - `GetSubjectAlternateNames` silently ignores OtherName parse errors, potentially masking malformed extension issues.
  - OID handling is specialized; non-Fulcio OtherName OIDs are rejected.
- **Study notes**:
  - Verify whether strict single-OtherName expectation matches all cert profiles in this repo.
  - If used for security decisions, consider surfacing parse errors instead of ignoring them in aggregate helper.

