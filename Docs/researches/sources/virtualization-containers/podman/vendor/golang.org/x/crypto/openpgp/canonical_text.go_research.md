# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/canonical_text.go

Source group: `group-035802-2b18456ab761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/canonical_text.go`
- **Purpose**: Implements RFC 4880 text-signature canonicalization by normalizing line endings to `\r\n` before hashing.
- **Important symbols**:
  - `NewCanonicalTextHash(h hash.Hash)`: wraps a hash with canonical-text preprocessing.
  - `canonicalTextHash.Write`: stateful scanner (`s` state) that rewrites bare `\n` to CRLF.
  - `newline = []byte{'\r','\n'}` and pass-through methods (`Sum`, `Reset`, `Size`, `BlockSize`) to satisfy `hash.Hash`.
- **Dependencies**: Go stdlib `hash`; used by signature verification/signing paths for text signatures.
- **Integration role**: Called via `hashForSignature(..., packet.SigTypeText)` in read/write flows to ensure sender/verifier hash the same canonical text bytes.
- **Risks/notes**:
  - Stateful across writes (`s` tracks trailing `\r`), so chunk boundaries matter and are handled explicitly.
  - The code drops standalone `\r` normalization behavior into stream handling implicitly; correctness relies on RFC canonical-text expectations.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/keys.go`
- **Purpose**: Core key model and keyring/entity parsing/serialization logic for OpenPGP identities, subkeys, and signatures.
- **Important symbols/config**:
  - Types: `Entity`, `Identity`, `Subkey`, `Key`, `EntityList`, `KeyRing`.
  - Selection logic: `encryptionKey(now)`, `signingKey(now)`, `primaryIdentity()`.
  - Parsing: `ReadArmoredKeyRing`, `ReadKeyRing`, `ReadEntity`, `addUserID`, `addSubkey`, `readToNextPublicKey`.
  - Creation/export: `NewEntity` (default RSA 2048), `SerializePrivate`, `Serialize`, `SignIdentity`.
  - Usage/revocation filtering: `KeysByIdUsage`, `DecryptionKeys`, `shouldReplaceSubkeySig`.
- **Dependencies**: `crypto/rsa`, `time`, `io`, `openpgp/armor`, `openpgp/errors`, `openpgp/packet`.
- **Integration role**: Supplies trusted key material and key selection to message encrypt/sign/verify routines (`read.go`/`write.go`), and handles armored/binary keyring ingest.
- **Risks/notes**:
  - `ReadKeyRing` tolerates unsupported/structural issues and skips forward; can hide partial keyring corruption while still succeeding.
  - `primaryIdentity()` iterates a map; if no primary-id flag, fallback identity choice is non-deterministic.
  - `NewEntity` hardcodes RSA generation pattern; modern algorithm agility is limited in this legacy package.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/read.go`
- **Purpose**: Parses encrypted/signed OpenPGP messages, performs decryption, and verifies inline or detached signatures.
- **Important symbols/config**:
  - `MessageDetails`: central output (encryption/signature metadata plus `UnverifiedBody` stream).
  - `ReadMessage`: packet-level decryption flow (public-key envelopes + symmetric fallback + prompt loop).
  - `readSignedMessage`: handles compression, one-pass signature setup, and literal payload handoff.
  - `hashForSignature`: chooses raw hash vs canonical-text wrapper (`NewCanonicalTextHash`) by signature type.
  - Readers: `checkReader` (MDC close check) and `signatureCheckReader` (streaming hash + trailing signature verification).
  - Detached APIs: `CheckDetachedSignature`, `CheckArmoredDetachedSignature`.
- **Dependencies**: `crypto`, `io`, `hash`, `strconv`, `armor/errors/packet` subpackages; blank import for `crypto/sha256`.
- **Integration role**: Runtime ingress path for PGP message consumption, key lookup via `KeyRing`, and trust decision after full body read.
- **Risks/notes**:
  - Data is only trustworthy after consuming `UnverifiedBody` to EOF; callers can misuse partial reads.
  - Prompt callback may loop indefinitely on wrong credentials by design.
  - Package is explicitly deprecated/unmaintained except security fixes (noted in file header), affecting long-term reliability choices.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/write.go`
- **Purpose**: Produces detached signatures, signed messages, encrypted messages, and symmetric passphrase-encrypted payloads.
- **Important symbols/config**:
  - Signing entry points: `DetachSign`, `DetachSignText`, `ArmoredDetachSign*`, internal `detachSign`.
  - Encryption entry points: `Encrypt`, `SymmetricallyEncrypt`, `Sign`, shared `writeAndSign`.
  - Metadata: `FileHints` (`IsBinary`, `FileName`, `ModTime`) embedded in literal packet.
  - Negotiation helpers: `intersectPreferences`, `hashToHashId`.
  - Streaming signature finalization: `signatureWriter` writes trailing signature on `Close`.
- **Dependencies**: `crypto`, `hash`, `io`, `strconv`, `time`, `openpgp/{armor,errors,packet,s2k}`.
- **Integration role**: Outbound counterpart to `read.go`; emits packet structure expected by parser/verifier, including one-pass signature + literal + final signature flow.
- **Risks/notes**:
  - `io.Copy(wrappedHash, message)` in `detachSign` ignores copy error return; potential silent read failure before signing.
  - Algorithm negotiation intersects recipient preferences; no common set returns hard error.
  - Hash/cipher defaults include older algorithms (`SHA1`, `RIPEMD160`, `CAST5`) for compatibility, with security tradeoff in legacy ecosystems.

