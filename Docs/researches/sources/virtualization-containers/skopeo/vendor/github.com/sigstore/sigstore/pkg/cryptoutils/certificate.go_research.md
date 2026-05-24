# Research: sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/certificate.go

Source group: `group-037402-8b9544897ff5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/certificate.go`
- **Purpose:** PEM/DER certificate utilities, CSR parsing, validity-window checks, and RFC5280-style serial generation.
- **Important symbols/config:**
  - `CertificatePEMType`
  - `MarshalCertificateToPEM`, `MarshalCertificatesToPEM`
  - `UnmarshalCertificatesFromPEM`, `UnmarshalCertificatesFromPEMLimited` (iteration guard)
  - `CheckExpiration(cert, epoch)`
  - `ParseCSR` (accepts `CERTIFICATE REQUEST` and `NEW CERTIFICATE REQUEST`)
  - `GenerateSerialNumber()` uses 159-bit upper bound.
- **Dependencies:** `crypto/x509`, `encoding/pem`, `crypto/rand`, `math/big`, `time`, `bytes`, `io`.
- **Integration role:** Core parsing/encoding boundary for cert material consumed by higher Sigstore workflows (loading chains, CSR intake, cert time checks).
- **Risks/edge cases:**
  - Unlimited `UnmarshalCertificatesFromPEM` can process arbitrarily many blocks; limited variant exists but must be chosen by caller.
  - PEM block type is not checked before `x509.ParseCertificate`; malformed/non-cert PEM yields parse errors.
  - `GenerateSerialNumber` can theoretically return `0` (not strictly positive).
  - `LoadCertificatesFromPEM` reads entire stream into memory.
  - `CheckExpiration` second error string wording is confusing (`NotBefore.After(epoch)` path).
- **Study notes:** Prefer `UnmarshalCertificatesFromPEMLimited` in untrusted-input paths; verify callers’ serial-number policy if strict positivity is required.

## `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/doc.go`
- **Purpose:** Package-level docs for `cryptoutils`.
- **Important symbols/config:** none.
- **Dependencies:** none beyond package declaration.
- **Integration role:** Documentation anchor for Go tooling.
- **Risks:** none.
- **Study notes:** Confirms package scope is broad cryptographic material handling utilities.

## `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/generic.go`
- **Purpose:** Shared PEM helper abstraction.
- **Important symbols/config:**
  - `type PEMType string`
  - `PEMEncode(typeStr, bytes)` wrapper around `pem.EncodeToMemory`.
- **Dependencies:** `encoding/pem`.
- **Integration role:** Centralized encoder used by cert/key helpers for consistent PEM block creation.
- **Risks:** No error path from `EncodeToMemory`; assumes caller handles correctness of `typeStr` and data.
- **Study notes:** Small but foundational utility reused throughout package.

## `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/password.go`
- **Purpose:** Password acquisition and `PassFunc` abstractions for key encryption/decryption flows.
- **Important symbols/config:**
  - `PassFunc`
  - `Read` global (defaults to `readPasswordFn`, overridable for fuzz/tests)
  - Source priority: `COSIGN_PASSWORD` env -> TTY (`term.ReadPassword`) -> piped `stdin`.
  - `StaticPasswordFunc`, `SkipPassword`, `GetPasswordFromStdIn(confirm)`.
- **Dependencies:** `os`, `io`, `fmt`, `errors`, `golang.org/x/term`.
- **Integration role:** Interactive/non-interactive password plumbing consumed by private-key helpers.
- **Risks/edge cases:**
  - `Read` is mutable global; potential test/runtime interference if changed concurrently.
  - Piped stdin path reads full stdin; may include trailing newline and may block on stream behavior.
  - Env-var passwords are convenient but operationally sensitive.
  - Password comparison is simple string equality (not constant-time; typically acceptable for local prompt confirmation).
- **Study notes:** Confirm how CLI callers normalize piped input/newlines before confirm flows.

## `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/privatekey.go`
- **Purpose:** Private key generation, marshal/unmarshal, PEM typing, and optional Sigstore/Cosign encryption.
- **Important symbols/config:**
  - PEM type constants: `PRIVATE KEY`, `EC PRIVATE KEY`, `RSA PRIVATE KEY`, encrypted Sigstore/Cosign types.
  - `GeneratePEMEncodedECDSAKeyPair`, `GeneratePEMEncodedRSAKeyPair`.
  - `MarshalPrivateKeyToDER/PEM`, `MarshalPrivateKeyToEncryptedDER`.
  - `UnmarshalPEMToPrivateKey` supports PKCS#8, PKCS#1 RSA, SEC1 EC, encrypted PEM types.
- **Dependencies:** Go `crypto/*`, `x509`, `encoding/pem`; external `github.com/secure-systems-lab/go-securesystemslib/encrypted`.
- **Integration role:** Main private-key I/O and keypair provisioning layer for signing material.
- **Risks/edge cases:**
  - Encrypted PEM path depends on `PassFunc`; nil/incorrect password yields parse/decrypt failures.
  - RSA key generation accepts caller-provided bit length without internal policy checks.
  - Error behavior differs by PEM type and decryption path; callers should surface context-rich errors upstream.
- **Study notes:** Track compatibility expectations between legacy Cosign encrypted type and new Sigstore encrypted type.

## `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/publickey.go`
- **Purpose:** Public key PEM/DER conversion, key identity hashing (SKID), key equality checks, and basic validation.
- **Important symbols/config:**
  - `PublicKeyPEMType`, `PKCS1PublicKeyPEMType`
  - `UnmarshalPEMToPublicKey`, `MarshalPublicKeyToDER/PEM`
  - `SKID` (SHA-1 over SubjectPublicKey BIT STRING per RFC guidance)
  - `EqualKeys` (RSA/ECDSA/Ed25519 only)
  - `ValidatePubKey` (**deprecated**) size/curve checks.
- **Dependencies:** `crypto` key types, `x509`, `asn1`, `pkix`, `sha1`, `slices`, `hex`.
- **Integration role:** Public-key normalization and diagnostics used around verification and policy checks.
- **Risks/edge cases:**
  - `EqualKeys` rejects unsupported key families.
  - SHA-1 is intentional for SKID derivation, but may trigger security lint/policy concerns outside this context.
  - `ValidatePubKey` is deprecated and intentionally narrow; callers needing stronger checks should migrate.
- **Study notes:** Verify whether downstream code still relies on deprecated `ValidatePubKey` semantics.

## `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/safestring.go`
- **Purpose:** Generate URL-safe random strings from cryptographic entropy.
- **Important symbols/config:** `GenerateRandomURLSafeString(entropyLength uint)`.
- **Dependencies:** `crypto/rand`, `encoding/base64`.
- **Integration role:** Token/nonces-like helper where URL-safe output is needed.
- **Risks/edge cases:**
  - `rand.Read` error is ignored; failure would be silent.
  - Entropy is rounded up to bytes, so effective entropy may exceed requested bits.
  - `entropyLength == 0` returns empty string (caller must handle if non-empty required).
- **Study notes:** Good candidate for hardened error-handling if used in security-critical token issuance.

## `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/cryptoutils/sans.go`
- **Purpose:** Build/parse X.509 SAN `OtherName` (Fulcio-specific OID) and aggregate SAN strings.
- **Important symbols/config:**
  - `OIDOtherName` (`1.3.6.1.4.1.57264.1.7`), `SANOID` (`2.5.29.17`)
  - `OtherName` struct (`utf8`, explicit tag 0)
  - `MarshalOtherNameSAN(name, critical)`
  - `UnmarshalOtherNameSAN(exts)` (expects exactly one matching `OtherName`)
  - `GetSubjectAlternateNames(cert)` merges DNS/email/IP/URI + optional OtherName.
- **Dependencies:** `crypto/x509`, `crypto/x509/pkix`, `encoding/asn1`, `errors`, `fmt`.
- **Integration role:** Fulcio identity extraction/serialization support around certificate identity SAN handling.
- **Risks/edge cases:**
  - Parser is strict: errors on zero or multiple matching OtherName values.
  - OID is hardcoded to Sigstore/Fulcio-style OtherName; generic OtherName SANs are treated as unexpected.
  - `GetSubjectAlternateNames` suppresses `UnmarshalOtherNameSAN` errors, potentially hiding malformed extensions.
- **Study notes:** Distinguish this helper from general SAN parsing; it is intentionally opinionated for Sigstore identity conventions.

