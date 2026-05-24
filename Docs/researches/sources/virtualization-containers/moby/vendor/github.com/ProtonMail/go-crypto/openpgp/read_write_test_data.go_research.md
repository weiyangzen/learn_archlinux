# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/read_write_test_data.go

Source group: `group-032938-29c6467b41a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/canonical_text.go`

- **Purpose:** Implements RFC 4880 text canonicalization (`\n`/`\r\n` normalization to CRLF) before hashing for text-mode signatures.
- **Important symbols/config:**
  - `NewCanonicalTextHash(h hash.Hash)` wraps a hash.
  - `canonicalTextHash{h, s}` keeps hash + small state machine (`s`) across writes.
  - `writeCanonical(cw, buf, s)` does streaming newline normalization.
- **Dependencies:** Go `hash`, `io`; used by signature read/write flows.
- **Integration role:** Used by `wrapHashForSignature`/text signatures so signing and verification hash the same canonical bytes.
- **Risks:** Subtle state handling at buffer boundaries (`\r` split across writes) is correctness-critical.
- **Study notes:** Verify behavior with mixed line endings and chunked writes.

---

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/hash.go`

- **Purpose:** Thin adapter mapping OpenPGP hash IDs to `crypto.Hash` and names.
- **Important symbols/config:**
  - `HashIdToHash`, `HashIdToString`, `HashToHashId`.
- **Dependencies:** `internal/algorithm`.
- **Integration role:** Central conversion layer used by read/write/keygen code paths.
- **Risks:** Logic is delegated; any mapping drift in `internal/algorithm` affects interoperability.
- **Study notes:** This file is intentionally minimal; review mapping tables in `internal/algorithm` for policy details.

---

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/key_generation.go`

- **Purpose:** Creates entities, identities, subkeys, self-signatures, and key material (RSA/ECC/modern curves), including v6 behavior.
- **Important symbols/config:**
  - `NewEntity`, `AddUserId`, `AddSigningSubkey`, `AddEncryptionSubkey`.
  - `writeKeyProperties` sets preferences: hash/cipher/compression/AEAD, key flags, lifetimes.
  - `newSigner` / `newDecrypter` choose algorithm by `packet.Config`.
  - `generateRSAKeyWithPrimes` supports deterministic/prepopulated-prime RSA generation.
- **Dependencies:** `packet`, `internal/algorithm`, `internal/ecc`, curve/key packages (`ed25519`, `ed448`, `x25519`, `x448`, `ecdh`, etc.).
- **Integration role:** Entry point for new OpenPGP key material consumed by serialization, encryption, and signing workflows.
- **Risks:**
  - Accepts RSA sizes down to 1024 (legacy-compatibility vs modern security expectations).
  - Misconfigured `packet.Config` (unsupported curves/hash/cipher) causes errors.
  - v6 restrictions are strict (legacy OIDs rejected).
- **Study notes:** Track v4 vs v6 differences: v6 stores preferences on direct-key signatures; v4 on primary UID self-signatures.

---

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/keys.go`

- **Purpose:** Core key model (`Entity`, `Identity`, `Subkey`, `Key`), key selection, keyring lookup, parse/serialize, revocation handling.
- **Important symbols/config:**
  - Selection: `EncryptionKey`, `SigningKey*`, `CertificationKey*`, `PrimarySelfSignature`.
  - Parsing: `ReadArmoredKeyRing`, `ReadKeyRing`, `ReadEntity`, `addUserID`, `addSubkey`.
  - Serialization: `Serialize`, `SerializePrivate`, `SerializePrivateWithoutSigning`.
  - Key protection: `EncryptPrivateKeys`, `DecryptPrivateKeys`.
- **Dependencies:** `armor`, `packet`, `errors`, `time`, `io`.
- **Integration role:** Backbone object model used by higher-level read/write APIs and tests.
- **Risks:**
  - Signature validity/expiry/revocation checks are nuanced; ordering and latest-signature selection matter.
  - Parsing tolerates unsupported/bad keys by skipping; callers may miss partial failures if not inspected.
  - v6 requires valid direct-key self-signatures; absence is fatal.
- **Study notes:** Focus on `PrimarySelfSignature` behavior split (v4 identity vs v6 direct-key) and candidate key selection rules (newest valid subkey).

---

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/keys_test_data.go`

- **Purpose:** Large corpus of static test fixtures (hex and armored blocks) for edge cases across key formats, revocation, expiration, signatures, v5/v6, curves, notations, cross-signatures.
- **Important symbols/config:** Numerous constants like `revokedKeyHex`, `missingCrossSignatureKey`, `v6PrivKey`, `curve448PrivateKey`, etc.
- **Dependencies:** None at runtime; consumed by tests.
- **Integration role:** Enables regression tests for parser/validator interoperability and corner-case behavior.
- **Risks:** Fixture sprawl can hide intent; if constants drift from test names, failures become hard to diagnose.
- **Study notes:** Pair each fixture with corresponding tests to understand why each malformed/legacy sample exists.

---

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/read.go`

- **Purpose:** Reads/decrypts/verifies OpenPGP messages (encrypted, signed, detached signatures, armored signatures).
- **Important symbols/config:**
  - `ReadMessage` parses packet envelope, finds decryption key/passphrase via `PromptFunction`.
  - `MessageDetails` captures decryption/signature metadata and post-read verification status.
  - `readSignedMessage`, `signatureCheckReader`, `checkReader` enforce deferred verification/MDC checks at EOF.
  - Detached verification: `VerifyDetachedSignature*`, `CheckDetachedSignature*`.
  - `checkMessageSignatureDetails` applies revocation/expiry/critical-notation policy.
- **Dependencies:** `packet`, `armor`, `errors`, `internal/algorithm`, hash packages.
- **Integration role:** Main ingress for consuming PGP content in applications.
- **Risks:**
  - Data is not trustworthy until `UnverifiedBody` is fully consumed (EOF triggers checks).
  - Unknown critical notation causes signature failure.
  - Unauthenticated encryption is blocked unless explicitly allowed.
- **Study notes:** Follow EOF paths carefully; integrity and signature status are finalized there.

---

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/read_write_test_data.go`

- **Purpose:** Additional fixtures for end-to-end read/write tests: signatures, encrypted messages, specific key types, malformed packets, v5/v6 samples.
- **Important symbols/config:** `signedInput`, `detachedSignatureHex`, `signedEncryptedMessageHex`, `unknownHashFunctionHex`, many key blocks.
- **Dependencies:** None at runtime; test-only constants.
- **Integration role:** Exercises interoperability and failure paths in `read.go`/`write.go`.
- **Risks:** Very large literals reduce maintainability; provenance/comments are important for long-term trust.
- **Study notes:** Useful map of supported/unsupported formats and expected failure classes.

---

## `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/write.go`

- **Purpose:** Produces OpenPGP outputs: detached signatures, signed data, encrypted/symmetrically encrypted messages, armor variants.
- **Important symbols/config:**
  - Signing APIs: `DetachSign*`, `Sign`, `signatureWriter`.
  - Encryption APIs: `Encrypt*`, `EncryptSplit*`, `SymmetricallyEncrypt`.
  - Negotiation helpers: `intersectPreferences`, `intersectCipherSuites`, `selectHash`, `acceptableHashesToWrite`, `handleCompression`.
  - `createSignaturePacket` sets signature metadata (issuer, notations, lifetimes, version-aware behavior).
- **Dependencies:** `packet`, `armor`, `internal/algorithm`, Go crypto/hash/time/io.
- **Integration role:** Main egress for generating interoperable OpenPGP packets from `Entity` objects.
- **Risks:**
  - Algorithm negotiation intersections can fall back; defaults must align with spec/interoperability expectations.
  - AEAD is only enabled if config and all recipients support it.
  - Text signatures depend on canonicalization correctness.
- **Study notes:** Trace `encrypt` pipeline: recipient preference intersection -> session key wrapping -> encrypted payload -> optional compression -> literal+optional signature writing.

