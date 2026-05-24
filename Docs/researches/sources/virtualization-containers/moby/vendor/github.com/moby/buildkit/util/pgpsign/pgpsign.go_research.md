# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/pgpsign/pgpsign.go

Source group: `group-033677-f4b2af39dc03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/pgpsign/pgpsign.go`

### Purpose
Utility layer for OpenPGP detached-signature verification in BuildKit vendored code. It provides:
- armored signature/keyring parsing,
- policy-aware signature verification,
- a digest-based verification path (for precomputed `go-digest` values),
- basic crypto-policy hardening (algorithms, key size, revocation, timestamp checks).

### Important symbols and configuration
- `VerifyPolicy`
  - `RejectExpiredKeys bool`: toggles strict key-expiry enforcement.
- `ParseArmoredDetachedSignature(data []byte)`
  - Decodes ASCII armor, scans packets, returns first `*packet.Signature` plus raw binary signature block.
- `ReadAllArmoredKeyRings(pubKeyData []byte)`
  - Parses concatenated armored key blocks (`PUBLIC KEY` or `PRIVATE KEY`) into one `openpgp.EntityList`.
- `VerifyArmoredDetachedSignature(...)`
  - End-to-end verify path:
  1. parse signature,
  2. parse keyring,
  3. enforce algo policy via `checkAlgoPolicy`,
  4. call `openpgp.CheckDetachedSignature`,
  5. post-check key usability (`checkEntityUsableForSigning`) and signature timestamp (`checkCreationTime`).
  - Notable config behavior: if expiry rejection is disabled, verification time is pinned to signature creation time (`packet.Config.Time`), allowing old signatures by now-expired keys.
- `VerifySignatureWithDigest(sig, keyring, dgst)`
  - Verifies using a precomputed digest; requires digest algorithm match via `signatureDigestAlgorithm`.
  - Uses `staticHash` to present a fixed digest as a `hash.Hash` to OpenPGP key verification.
- `checkAlgoPolicy(sig)`
  - Accepts hash only: SHA-256/384/512.
  - Accepts pubkey algo only: EdDSA/ECDSA/RSA/RSASignOnly.
- `checkEntityUsableForSigning(e, now, policy)`
  - Validates non-nil entity, optional key lifetime expiry, revocation status, and RSA minimum modulus 2048 bits.
- `checkEntityRevocation(e)`
  - Treats verifiable key-revocation signatures as hard failure.
- `checkCreationTime(sigTime, now)`
  - Rejects signatures more than 5 minutes in the future.

### Dependencies
- ProtonMail OpenPGP stack:
  - `github.com/ProtonMail/go-crypto/openpgp`
  - `github.com/ProtonMail/go-crypto/openpgp/armor`
  - `github.com/ProtonMail/go-crypto/openpgp/packet`
- Digest handling:
  - `github.com/opencontainers/go-digest`
- Error wrapping:
  - `github.com/pkg/errors`
- Go crypto/time stdlib (`crypto`, `rsa`, `sha256`, `sha512`, `time`, etc.)

### Integration role
- Acts as a hardened verification helper between BuildKit higher-level content/auth flows and low-level OpenPGP primitives.
- Supports both stream-based signed payload verification and digest-based verification, useful when payload hashing is already performed upstream (e.g., OCI/content-addressed workflows).

### Risks and edge cases
- Digest path correctness depends on caller supplying the exact OpenPGP-expected digest (`payload || OpenPGP hash suffix`); misuse can cause false failures or misunderstood guarantees.
- `ParseArmoredDetachedSignature` returns the first signature packet only; multi-signature bundles are not fully evaluated.
- Key expiry policy is optional; with `RejectExpiredKeys=false`, expired keys can validate historical signatures by design.
- Time-future check allows +5 minute skew only; systems with larger clock drift may fail verification.
- `ReadAllArmoredKeyRings` accepts private-key blocks too; broad input acceptance may be unnecessary depending on threat model.
- RSA check applies only to primary key; weak RSA subkeys are not explicitly size-checked in this file.

### Study notes
- Review OpenPGP packet/hash trailer rules to understand why digest verification needs the OpenPGP hash suffix.
- Compare `openpgp.CheckDetachedSignature` time semantics with `packet.Config.Time` override to reason about historical verification behavior.
- If extending policy, likely insertion points are `checkAlgoPolicy`, `checkEntityUsableForSigning`, and `checkCreationTime`.

