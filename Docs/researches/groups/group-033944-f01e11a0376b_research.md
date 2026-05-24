## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/pki/x509/x509.go`

### Purpose
Implements Rekor’s X.509-backed PKI primitives:
- `Signature`: holds raw signature bytes and verifies them using Sigstore verifier loaders.
- `PublicKey`: normalizes three input forms (raw public key, single cert, cert chain) and exposes identity/subject/email/canonical-encoding helpers.

### Important symbols and configuration
- `EmailAddressOID`: ASN.1 OID constant for email (`1.2.840.113549.1.9.1`), defined but not directly used in this file.
- `NewSignatureWithOpts(r, opts...)`: reads full signature bytes and stores verifier load options (`sigsig.LoadOption`).
- `Signature.Verify(...)`:
  - Requires initialized signature.
  - Requires `k` to be `*PublicKey`.
  - Selects verification key from `key.key`, `key.cert`, or first cert in `key.certs` (after chain verification if chain provided).
  - Uses `sigsig.LoadVerifierWithOpts` and `VerifySignature`.
- `NewPublicKey(r)`:
  - PEM decode required.
  - If concatenated PEM blocks exist, treats input as cert chain and parses with limit `10` (`UnmarshalCertificatesFromPEMLimited`).
  - Supports PEM `PUBLIC KEY` and `CERTIFICATE`.
- `PublicKey.CanonicalValue()`: marshals back to PEM based on stored variant.
- `CryptoPubKey()`: returns crypto public key from cert/chain/key.
- `EmailAddresses()`: takes email SANs from leaf cert only, filters with `govalidator.IsEmail`, lowercases.
- `Subjects()`: returns SAN-derived subjects via `cryptoutils.GetSubjectAlternateNames` from leaf cert.
- `Identities()`:
  - For raw key: DER-encodes key, SHA-256 fingerprint.
  - For cert/chain: uses leaf cert raw bytes, SHA-256 fingerprint.
- `verifyCertChain(...)`:
  - Expects leaf-first, root-last ordering.
  - Uses last cert as trust root, middle certs as intermediates.
  - Verifies leaf with `ExtKeyUsageAny`.
  - Sets `CurrentTime` to `leaf.NotBefore` (permits currently expired certs).

### Dependencies
- Go stdlib: `crypto`, `crypto/x509`, `pem`, `asn1`, hashing/encoding/io.
- Sigstore/Rekor:
  - `github.com/sigstore/sigstore/pkg/signature` (verifier loading + verify call).
  - `github.com/sigstore/sigstore/pkg/cryptoutils` (PEM/DER marshal/unmarshal, SAN extraction).
  - `github.com/sigstore/rekor/pkg/pki/identity` (identity struct return type).
- External validator: `github.com/asaskevich/govalidator` for email filtering.

### Integration role
This file is the X.509 adapter layer between Rekor PKI interfaces and Sigstore crypto operations:
- Accepts submitted key/cert material in common PEM forms.
- Converts to canonical representation for storage/comparison.
- Supplies identity/fingerprint extraction used by higher-level Rekor identity and verification flows.
- Enforces basic cert-chain validity when chain-based verification is used.

### Risks and edge cases
- Chain verification assumptions:
  - Requires caller-provided order (leaf→...→root); wrong order fails.
  - Trusts provided root cert directly; no external trust store anchoring.
- Time handling in chain verification (`CurrentTime = NotBefore`) intentionally bypasses expiration checks; good for transparency-log historical artifacts, but weaker for “currently valid” semantics.
- Only first cert (leaf) drives `Subjects`, `EmailAddresses`, `CryptoPubKey`, and identity for chains.
- `Signature.Verify` type-asserts strictly to `*PublicKey`; incompatible wrappers fail.
- `EmailAddressOID` appears unused here (could indicate legacy/expected use elsewhere).

### Study notes
- Contrast fingerprint semantics:
  - Raw key identity hashes DER public key.
  - Cert identity hashes full cert DER (`cert.Raw`), not subject key info.
- Understand where chain verification is and is not applied:
  - Applied in `Signature.Verify` only when `PublicKey` has `certs`.
  - Not applied in helper accessors (`Subjects`, `Identities`, etc.).
- If auditing trust/security behavior, start with `verifyCertChain` policy choices (root source, usage, time).
