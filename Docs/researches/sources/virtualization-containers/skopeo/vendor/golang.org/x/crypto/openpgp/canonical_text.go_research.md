# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/canonical_text.go

Source group: `group-037601-aef5dfe2ab95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/canonical_text.go`
- **Purpose:** Implements `NewCanonicalTextHash`, a `hash.Hash` wrapper that normalizes text line endings for OpenPGP text signatures (RFC 4880 §5.2.1) before hashing.
- **Important symbols:** `canonicalTextHash` (`h hash.Hash`, `s int` state), `Write`, `Reset`, `Sum`, `Size`, `BlockSize`, and `newline` (`\r\n`).
- **Behavior detail:** `Write` converts lone `\n` to CRLF; existing `\r\n` effectively passes through; state `s` tracks a prior `\r` across chunk boundaries.
- **Dependencies:** Standard `hash` interface only; designed to be used by signature read/write paths (`hashForSignature` in `read.go`/`write.go`).
- **Integration role:** Critical for detached/text signature interoperability; both signing and verification must canonicalize identically.
- **Risks / notes:** Canonicalization is streaming and stateful, so incorrect reuse without `Reset` can corrupt results; behavior around isolated `\r` is preserved rather than normalized, worth noting in interop edge-case tests.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/keys.go`
- **Purpose:** Core OpenPGP key model and keyring parsing/selection: entities, identities, subkeys, serialization, and key generation.
- **Important symbols/config:**
  - Data types: `Entity`, `Identity`, `Subkey`, `Key`, `EntityList`, `KeyRing` interface.
  - Selection: `encryptionKey(now)`, `signingKey(now)`, `primaryIdentity()`, `KeysByIdUsage`.
  - Parsing: `ReadArmoredKeyRing`, `ReadKeyRing`, `ReadEntity`, `addUserID`, `addSubkey`.
  - Creation/serialization: `NewEntity`, `SerializePrivate`, `Serialize`, `SignIdentity`.
  - Config-sensitive calls rely on `packet.Config` (`Now`, `Hash`, `Random`, `Cipher`, `RSABits`, defaults).
- **Dependencies:** `crypto/rsa`, `io`, `time`, plus `openpgp/armor`, `openpgp/errors`, `openpgp/packet`.
- **Integration role:** Supplies keys and usage metadata consumed by message read/write flows (`ReadMessage`, `Encrypt`, `Sign`, detached signature checks).
- **Risks / limitations:**
  - Uses map iteration for identities; fallback “first identity” is nondeterministic when no primary flag is set.
  - Revocation and signature-policy handling is partial (explicit TODOs for direct signatures/revocation keys).
  - Default RSA size is `2048`; modern policy may require stronger/alternative algorithms.
  - Unsupported/bad keys are skipped in `ReadKeyRing`; partial keyring loads can mask input quality issues.
- **Study notes:** Good file for understanding trust/usage gating in this package (flags, expiry, revocation filtering) and where policy enforcement is intentionally minimal.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/read.go`
- **Purpose:** High-level parsing/decryption/signature-verification pipeline for OpenPGP messages, including detached signature verification.
- **Important symbols/config:**
  - `MessageDetails` as the central parse result contract.
  - `ReadMessage` packet preamble parsing (public-key/symmetric recipients), prompt loop, and decrypt path.
  - `readSignedMessage`, `hashForSignature`, `signatureCheckReader`, `checkReader`.
  - Detached verification: `CheckDetachedSignature`, `CheckArmoredDetachedSignature`.
  - Config affects decryption helpers and hash behavior via `packet.Config`.
- **Dependencies:** `crypto`, `hash`, `io`, `strconv`, `openpgp/armor`, `openpgp/errors`, `openpgp/packet`.
- **Integration role:** Consumer-facing entry point for verifying and decrypting inbound OpenPGP data; depends on `KeyRing` from `keys.go` and canonical text hashing from `canonical_text.go`.
- **Risks / limitations:**
  - Verification is **deferred until EOF** of `UnverifiedBody`; callers that stop early may trust unverified data.
  - Prompt callback can be called repeatedly “forever” until success/error; caller must enforce UX/security limits.
  - Only one-pass non-nested signature flow supported (`nested signatures` explicitly unsupported).
  - Package is explicitly deprecated/unmaintained except security fixes.
- **Study notes:** `UnverifiedBody` semantics are the main correctness trap; audit downstream code for full-read-to-EOF behavior.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/write.go`
- **Purpose:** High-level signing/encryption emit path for detached signatures, clear OpenPGP signed payloads, and encrypted payload construction.
- **Important symbols/config:**
  - Detached signing APIs: `DetachSign`, `DetachSignText`, armored variants.
  - Encryption/signing APIs: `Encrypt`, `Sign`, `SymmetricallyEncrypt`.
  - Internals: `writeAndSign`, `signatureWriter`, `intersectPreferences`, `hashToHashId`, `FileHints`.
  - Config-sensitive selection of hash/cipher/compression/time/random via `packet.Config`.
- **Dependencies:** `crypto`, `hash`, `io`, `strconv`, `time`, `openpgp/armor`, `openpgp/errors`, `openpgp/packet`, `openpgp/s2k`.
- **Integration role:** Outbound counterpart to `read.go`; algorithm negotiation uses recipient preferences from `keys.go` identities/subkeys.
- **Risks / limitations:**
  - Hash/cipher negotiation intersects recipient preferences; empty intersection hard-fails.
  - Defaults still include legacy options (`CAST5`, `SHA1`, `RIPEMD160`) for compatibility.
  - `signatureWriter` signs binary literal data only in this path (`SigTypeBinary`), while text canonicalization is only in detached text helpers.
  - Correctness depends on callers closing returned writers to flush signature/MDC data.
- **Study notes:** Review recipient preference intersection and configured override logic first; that code determines practical interop and cryptographic posture.

