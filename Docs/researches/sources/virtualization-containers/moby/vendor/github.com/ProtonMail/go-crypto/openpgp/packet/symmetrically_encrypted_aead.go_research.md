# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/symmetrically_encrypted_aead.go

Source group: `group-032951-09087536b256`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/aead_config.go`
- **Purpose:** Defines AEAD runtime defaults and chunk-size encoding/decoding rules for OpenPGP AEAD streams.
- **Important symbols/config:** `CipherSuite{Cipher,Mode}`, `AEADConfig{DefaultMode,ChunkSize}`, `Mode()`, `ChunkSizeByte()`, `decodeAEADChunkSize`.
- **Dependencies/integration:** Used by SEIPDv2/SKESK/PKESK paths to choose AEAD mode and chunk framing.
- **Risks/study notes:** `Mode()` panics on unsupported mode (not error-returning); chunk size is clamped to 2^6..2^22 bytes and 32-bit systems cap decoded size to `1<<30`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/aead_crypter.go`
- **Purpose:** Core chunked AEAD encrypt/decrypt engine with per-chunk nonce/index handling and final summary-tag validation.
- **Important symbols/config:** `aeadCrypter`, `aeadDecrypter.Read/Close/openChunk/validateFinalTag`, `aeadEncrypter.Write/Close/sealChunk`, `computeNextNonce`, `incrementIndex`.
- **Dependencies/integration:** Shared by `AEADEncrypted` and SEIPDv2 (`symmetrically_encrypted_aead.go`); relies on `cipher.AEAD`, `packetType`, and OpenPGP associated-data layout.
- **Risks/study notes:** Nonce behavior differs by packet type (SEIPDv2 uses fixed nonce + mutable index bytes; AEAD packet XORs trailing 8 bytes). `append` on associated data slices can allocate; correctness depends on index increment and final-tag check on `Close()`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/aead_encrypted.go`
- **Purpose:** Parser/decrypter for AEAD Encrypted Data Packet (tag 20).
- **Important symbols/config:** `AEADEncrypted{cipher,mode,chunkSizeByte,Contents,initialNonce}`, `parse`, `decrypt`, `associatedData`.
- **Dependencies/integration:** Feeds `aeadDecrypter`; validates cipher IDs via `internal/algorithm`; supports only EAX/OCB here.
- **Risks/study notes:** Mode support is intentionally narrower than enum in other paths; parse rejects unknown nonce lengths and unsupported mode values early.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/compressed.go`
- **Purpose:** Handles compressed packet parsing/serialization and decompression-size limiting.
- **Important symbols/config:** `Compressed`, `CompressionConfig.Level`, `SerializeCompressed`, `decompressionReader`, `LimitReader`, `LimitedBodyReader`.
- **Dependencies/integration:** Uses `flate`, `zlib`, `bzip2`; interposed by higher-level packet readers before literal/signature parsing.
- **Risks/study notes:** `decompressionReader` drains remaining compressed bytes on EOF to keep packet boundaries aligned; `LimitReader` fails with `ErrMessageTooLarge` once budget exhausted.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/config.go`
- **Purpose:** Central policy/config surface for crypto choices, compatibility flags, hardening toggles, and defaults.
- **Important symbols/config:** `Config` fields (cipher/hash/compression/S2K/AEAD/v6/reject lists/sequence checks/decompressed limits), helper getters, `BoolPointer`, global `V5Disabled`.
- **Dependencies/integration:** Consumed across key generation, signing, encryption/decryption, packet reading, and security policy checks.
- **Risks/study notes:** Many “secure-by-default” booleans default via nil-pointer logic; changing defaults (e.g., intended recipients, strict sequence) has broad behavioral impact.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/config_v5.go`
- **Purpose:** Build-tag-gated initializer that disables v5 parsing when `!v5`.
- **Important symbols/config:** `init() { V5Disabled = true }`.
- **Dependencies/integration:** Influences `parse` behavior in public/private key, signature, SKESK, etc.
- **Risks/study notes:** Behavior depends on build tags, not runtime config; easy source of environment-specific interoperability differences.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/encrypted_key.go`
- **Purpose:** PKESK parse/decrypt/serialize for v3/v6 and multiple public-key algorithms.
- **Important symbols/config:** `EncryptedKey`, `Decrypt`, `Serialize`, `SerializeEncryptedKeyAEAD*`, algorithm-specific serializers, checksum helpers.
- **Dependencies/integration:** Integrates RSA/ElGamal/ECDH/X25519/X448 modules and session-key setup for subsequent symmetric packet decryption.
- **Risks/study notes:** Includes TODO about padding-oracle-safe RSA handling; v6 metadata checks use fingerprint matching; v3 x25519/x448 enforce AES-only.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/literal.go`
- **Purpose:** Parse/serialize literal data packets (file metadata + payload stream).
- **Important symbols/config:** `LiteralData{Format,IsBinary,FileName,Time,Body}`, `ForEyesOnly`, `SerializeLiteral`.
- **Dependencies/integration:** Terminal payload object in message packet chains; metadata also reused by v5 signature metadata binding.
- **Risks/study notes:** Filename truncated to 255 bytes on serialization; parser trusts filename length byte from stream.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/marker.go`
- **Purpose:** Marker packet support (must contain `"PGP"`).
- **Important symbols/config:** `Marker`, `markerString`, `parse`, `SerializeMarker`.
- **Dependencies/integration:** Reader paths explicitly skip marker packets.
- **Risks/study notes:** Strict equality check; malformed marker raises structural error.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/notation.go`
- **Purpose:** Represents and serializes notation subpacket payloads.
- **Important symbols/config:** `Notation{Name,Value,IsCritical,IsHumanReadable}`, `getData`.
- **Dependencies/integration:** Used by signature subpacket build/parse.
- **Risks/study notes:** Length fields are 16-bit in encoded notation payload; caller must ensure name/value sizes fit expected OpenPGP constraints.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/ocfb.go`
- **Purpose:** Implements OpenPGP CFB mode with optional resync behavior.
- **Important symbols/config:** `NewOCFBEncrypter`, `NewOCFBDecrypter`, `OCFBResyncOption`, stream `XORKeyStream`.
- **Dependencies/integration:** Used by MDC and legacy symmetric encryption/session-key handling.
- **Risks/study notes:** Different resync requirements across packet types are security-sensitive; wrong mode breaks interoperability and integrity checks.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/one_pass_signature.go`
- **Purpose:** Parse/serialize One-Pass Signature packets (v3/v6).
- **Important symbols/config:** `OnePassSignature` fields (`Salt`, `KeyFingerprint` for v6), `parse`, `Serialize`.
- **Dependencies/integration:** Pairs with trailing `Signature` packet validation in streaming message flows.
- **Risks/study notes:** v6 enforces salt length by hash algorithm and derives KeyID from fingerprint prefix; malformed lengths fail structurally.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/opaque.go`
- **Purpose:** Stores unknown/unparsed packets and subpackets losslessly.
- **Important symbols/config:** `OpaquePacket`, `Parse()`, `OpaqueReader`, `OpaqueSubpacket`, `OpaqueSubpackets`, `nextSubpacket`.
- **Dependencies/integration:** Enables forward compatibility and signature-preserving workflows when full semantic parsing is unavailable.
- **Risks/study notes:** Subpacket length decoding is strict; truncated/zero-length subpackets produce structural errors.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/packet.go`
- **Purpose:** Core packet framing: header/length parsing, packet dispatch, serialization primitives, enums/constants.
- **Important symbols/config:** `Read`, `ReadWithCheck`, `readHeader/readLength`, `serializeHeader/Length`, `packetType`, crypto algorithm enums.
- **Dependencies/integration:** Foundation for all packet types; all higher-level readers/writers depend on this contract.
- **Risks/study notes:** Correct handling of old/new and partial lengths is critical; unknown critical tags (<40) treated as hard errors.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/packet_sequence.go`
- **Purpose:** Pushdown automaton enforcing legal OpenPGP message packet sequences.
- **Important symbols/config:** `SequenceVerifier`, states/symbols, `Next`, transition functions (`fromOpenPGPMessage`, etc.).
- **Dependencies/integration:** Used by `CheckReader` via `ReadWithCheck` to reject malformed packet orderings.
- **Risks/study notes:** Logic accepts/loops via `redo` transitions; correctness of transition table defines strictness and false-positive/false-negative validation behavior.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/packet_unsupported.go`
- **Purpose:** Wraps known packet types that fail with `UnsupportedError`, preserving partial parsed state.
- **Important symbols/config:** `UnsupportedPacket{IncompletePacket,Error}`, `parse`.
- **Dependencies/integration:** Returned by `Reader.NextWithUnsupported`.
- **Risks/study notes:** Only converts `UnsupportedError`; other parse failures propagate as normal errors.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/padding.go`
- **Purpose:** Handles padding packet (tag 21) parse/serialize.
- **Important symbols/config:** `type Padding int`, `parse`, `SerializePadding`.
- **Dependencies/integration:** Packet stream noise/randomization support per crypto-refresh.
- **Risks/study notes:** Serialization entropy quality depends on supplied `rand` reader.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/private_key.go`
- **Purpose:** Parse/serialize/decrypt/encrypt private key packets across RSA/DSA/ElGamal/ECC/modern curves and v4/v5/v6 variants.
- **Important symbols/config:** `PrivateKey`, `S2KType`, constructors, `parse`, `Decrypt*`, `Encrypt*`, `applyHKDF`, `additionalData`, key-parameter validators.
- **Dependencies/integration:** Central secret-key material handler for signing/decryption operations; tightly coupled to `PublicKey`, `s2k`, AEAD/CFB.
- **Risks/study notes:** Complex version/S2K/AEAD matrix; strict structural checks prevent weak combos (e.g., Argon2 without AEAD). Private key bytes remain in memory slices; no explicit memory wiping.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/private_key_test_data.go`
- **Purpose:** Embedded hex fixtures for secret-key parsing/compat tests.
- **Important symbols/config:** `privKeyRSAHex`, `privKeyElGamalHex`, `pkcs1PrivKeyHex`.
- **Dependencies/integration:** Test-only supporting data.
- **Risks/study notes:** Static key material should remain restricted to tests/non-production code paths.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/public_key.go`
- **Purpose:** Public key parse/serialize/fingerprinting and signature verification across multiple algorithms and versions.
- **Important symbols/config:** `PublicKey`, constructors, `parse*` per algo, `setFingerprintAndKeyId`, `Verify*` family, `Curve`, `BitLength`, v6 compatibility checks.
- **Dependencies/integration:** Core trust and verification layer; used by signature, keybinding, revocation, encryption recipient selection.
- **Risks/study notes:** Version-specific fingerprint/KeyID derivation differs; v6 rejects deprecated OIDs/EdDSA legacy encoding; curve/KDF validation is strict and interoperability-sensitive.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/public_key_test_data.go`
- **Purpose:** Public key and fingerprint test vectors for algorithm coverage.
- **Important symbols/config:** fingerprints and packet hex blobs for RSA/DSA/ECDSA/ECDH/EdDSA plus sample ECC material.
- **Dependencies/integration:** Test validation of parser/fingerprint logic.
- **Risks/study notes:** Useful baseline when changing key parsing/fingerprint code paths.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/reader.go`
- **Purpose:** Stateful packet reader stack with unread/push mechanics and optional strict sequence enforcement.
- **Important symbols/config:** `Reader`, `Next`, `NextWithUnsupported`, `Push`, `maxReaders=32`, `CheckReader`.
- **Dependencies/integration:** Primary streaming ingress API for packet consumers.
- **Risks/study notes:** Recursion cap protects against packet-quine style abuse; handling differences between `Next` and `NextWithUnsupported` affect caller error strategy.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/recipient.go`
- **Purpose:** Model/serialize Intended Recipient Fingerprint subpacket payload.
- **Important symbols/config:** `Recipient{KeyVersion,Fingerprint}`, `Serialize`.
- **Dependencies/integration:** Attached to signatures (`IntendedRecipients`) for recipient-binding checks.
- **Risks/study notes:** No internal length/version validation here; validation occurs during signature parsing/building.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/signature.go`
- **Purpose:** Full signature packet parse/build/sign/serialize pipeline for v4/v5/v6 and multiple public-key algorithms.
- **Important symbols/config:** `Signature` struct and subpacket fields, `parseSignatureSubpacket`, `PrepareSign/PrepareVerify`, `Sign*`, `Serialize`, v6 salt helpers.
- **Dependencies/integration:** Works with `PublicKey` verification methods, `PrivateKey` signing material, notation/recipient/config policies.
- **Risks/study notes:** Large, policy-dense parser; critical subpacket handling and hashed/unhashed placement are security-sensitive. v5 metadata hashing and v6 salt rules are key interoperability traps.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/symmetric_key_encrypted.go`
- **Purpose:** SKESK packet parse/decrypt/serialize (v4 legacy and v5/v6 AEAD forms).
- **Important symbols/config:** `SymmetricKeyEncrypted`, `parse`, `Decrypt`, `SerializeSymmetricKeyEncrypted*`, `getEncryptedKeyAeadInstance`.
- **Dependencies/integration:** Produces session key for subsequent SEIPD/AEAD payload decryption.
- **Risks/study notes:** Version-dependent key wrap semantics; v6 uses HKDF context binding. Packet size guards (`maxSessionKeySizeInBytes`) avoid unbounded reads.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/symmetrically_encrypted.go`
- **Purpose:** High-level wrapper for symmetrically encrypted data packets (SEIPDv1 MDC and SEIPDv2 AEAD).
- **Important symbols/config:** `SymmetricallyEncrypted`, `parse`, `Decrypt`, `SerializeSymmetricallyEncrypted`.
- **Dependencies/integration:** Routes to `decryptMdc`/`decryptAead` and corresponding serializers; used after SKESK/PKESK session-key recovery.
- **Risks/study notes:** Caller must keep AEAD support flag consistent across SKESK/PKESK and SEIPD serialization.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/symmetrically_encrypted_aead.go`
- **Purpose:** SEIPDv2 AEAD parsing/decryption/serialization and key+nonce derivation.
- **Important symbols/config:** `parseAead`, `associatedData`, `decryptAead`, `serializeSymmetricallyEncryptedAead`, `getSymmetricallyEncryptedAeadInstance`.
- **Dependencies/integration:** Uses `aeadEncrypter/aeadDecrypter`; HKDF-SHA256 derives per-message encryption key and nonce prefix.
- **Risks/study notes:** Enforces AES block-size requirement and chunk-size byte bounds; associated-data bytes must match spec exactly or tag checks fail.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/symmetrically_encrypted_mdc.go`
- **Purpose:** SEIPDv1 MDC decrypt/encrypt support and legacy CFB packet handling.
- **Important symbols/config:** `decryptMdc`, `seMDCReader`, `seMDCWriter`, `serializeSymmetricallyEncryptedMdc`, `mdcPacketTagByte`.
- **Dependencies/integration:** Uses OCFB mode and SHA-1 MDC trailer validation.
- **Risks/study notes:** Integrity only checked on full read/`Close()`. Partial reads without close can miss MDC failure.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/userattribute.go`
- **Purpose:** Parse/serialize user-attribute packets, primarily photo (JPEG) subpackets.
- **Important symbols/config:** `UserAttribute`, `NewUserAttributePhoto`, `ImageData`, `UserAttrImageSubpacket`.
- **Dependencies/integration:** Uses opaque subpacket utilities and JPEG encoding.
- **Risks/study notes:** Assumes image subpacket header layout; only JPEG construction helper is provided.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/packet/userid.go`
- **Purpose:** User ID packet model plus conventional name/comment/email construction/parsing.
- **Important symbols/config:** `UserId`, `NewUserId`, `parseUserId`, `Serialize`, invalid-character checks.
- **Dependencies/integration:** Used in identity certification signature workflows.
- **Risks/study notes:** `parseUserId` is convention-based, not full RFC mailbox parser; malformed-but-common strings may parse unexpectedly.

