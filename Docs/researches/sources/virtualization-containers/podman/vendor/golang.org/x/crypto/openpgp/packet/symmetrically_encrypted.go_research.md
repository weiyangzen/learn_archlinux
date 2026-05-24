# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/packet/symmetrically_encrypted.go

Source group: `group-035806-945493d7d43c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `compressed.go`
- **Purpose:** Parses and emits OpenPGP compressed-data packets (RFC 4880 §5.6), wrapping inner packet streams.
- **Important symbols/config:** `Compressed{Body}`, `CompressionConfig{Level}`, constants mapped to `flate` levels, `SerializeCompressed`, `compressedWriteCloser`.
- **Dependencies:** `compress/flate`, `compress/zlib`, `compress/bzip2`, `openpgp/errors`.
- **Integration role:** Used between literal data and encryption layers; `SerializeCompressed` writes packet header + algorithm byte + compressor stream.
- **Risks:** Parser accepts BZIP2 (`algo=3`) but serializer only supports ZIP/ZLIB; bad `Level` propagates writer-creation errors; caller must `Close()` returned writer or stream is incomplete.
- **Study notes:** Algorithm IDs are numeric OpenPGP codes; close order is compressor first, then stream-header writer.

### `config.go`
- **Purpose:** Central runtime defaults for packet operations (randomness, hash/cipher choices, compression, S2K iterations, keygen bits).
- **Important symbols/config:** `Config` fields and helpers `Random`, `Hash`, `Cipher`, `Now`, `Compression`, `PasswordHashIterations`.
- **Dependencies:** `crypto`, `crypto/rand`, `time`.
- **Integration role:** Passed through signing, key encryption, symmetric-key packet serialization, and session encryption paths.
- **Risks:** `nil *Config` is valid but can hide accidental defaulting; `S2KCount` validation/rounding is delegated downstream (not enforced here).
- **Study notes:** Defaults are SHA-256 and AES-128; `Compression()` returns `CompressionNone` when config is nil.

### `encrypted_key.go`
- **Purpose:** Handles Public-Key Encrypted Session Key (PKESK) packets (RFC 4880 §5.1).
- **Important symbols/config:** `EncryptedKey`, `Decrypt`, `Serialize`, `SerializeEncryptedKey`, `checksumKeyMaterial`, `encryptedKeyVersion=3`.
- **Dependencies:** `crypto.Decrypter`, `crypto/rsa`, `openpgp/elgamal`, MPI helpers from `packet`.
- **Integration role:** Bridges recipient public keys and symmetric session key material used by encrypted data packets.
- **Risks:** Explicit TODO notes potential PKCS#1 v1.5 padding-oracle concerns; checksum is integrity-lite (not authenticated); type assertions on key interfaces can panic if mismatched.
- **Study notes:** Decrypt output layout is `[cipherID | sessionKey | 2-byte checksum]`.

### `literal.go`
- **Purpose:** Parses/serializes literal data packets (RFC 4880 §5.9), carrying filename, mode, timestamp, and content stream.
- **Important symbols/config:** `LiteralData`, `ForEyesOnly`, `SerializeLiteral`.
- **Dependencies:** `encoding/binary`, `io`.
- **Integration role:** Represents payload packet usually nested inside compression/encryption/signature envelopes.
- **Risks:** Filename truncates to 255 bytes by byte-count (may cut UTF-8 rune); parser trusts filename length from packet.
- **Study notes:** Mode byte is `'b'` (binary) or `'t'` (text); `_CONSOLE` marks “for eyes only”.

### `ocfb.go`
- **Purpose:** Implements OpenPGP CFB variant (“OCFB”), including optional resynchronization behavior.
- **Important symbols/config:** `NewOCFBEncrypter`, `NewOCFBDecrypter`, `OCFBResyncOption` (`OCFBResync`, `OCFBNoResync`), stream structs.
- **Dependencies:** `crypto/cipher`.
- **Integration role:** Core primitive for symmetric packet encryption/decryption and quick key check via prefix bytes.
- **Risks:** Wrong prefix length or random prefix size yields nil decrypter; subtle state-machine logic is easy to misuse in custom callers.
- **Study notes:** MDC packets use `OCFBNoResync`; legacy encrypted packets can use resync mode.

### `one_pass_signature.go`
- **Purpose:** Parses/serializes one-pass signature packets (RFC 4880 §5.4) used for streaming verification.
- **Important symbols/config:** `OnePassSignature`, `onePassSignatureVersion=3`, `parse`, `Serialize`.
- **Dependencies:** `openpgp/s2k` hash-ID mapping, `encoding/binary`, `openpgp/errors`.
- **Integration role:** Precedes literal data in signed streams so verifier can hash as bytes arrive.
- **Risks:** Unknown hash IDs or bad version hard-fail; correctness depends on packet ordering with trailing `Signature`.
- **Study notes:** `IsLast` controls nested one-pass signature stack semantics.

### `opaque.go`
- **Purpose:** Supports lossless handling of unknown/unsupported packets and subpackets.
- **Important symbols/config:** `OpaquePacket`, `OpaqueReader`, `OpaqueSubpacket`, `OpaqueSubpackets`, `nextSubpacket`.
- **Dependencies:** `bytes`, `io`, `openpgp/errors`, shared header/subpacket helpers.
- **Integration role:** Enables round-tripping and deferred parsing without dropping binary contents.
- **Risks:** `io.ReadAll` can consume large memory on untrusted input; malformed subpacket lengths trigger structural errors.
- **Study notes:** `OpaquePacket.Parse()` reconstructs a synthetic header then re-enters normal `Read`.

### `packet.go`
- **Purpose:** Core packet framing/parsing/serialization utilities and key enums for algorithms/types.
- **Important symbols/config:** `readHeader`, `serializeHeader`, `serializeStreamHeader`, `Read`, `readLength`, partial readers/writers, enums (`packetType`, `PublicKeyAlgorithm`, `CipherFunction`, `CompressionAlgo`).
- **Dependencies:** stdlib crypto ciphers (`aes/des/rsa`), `cast5`, `openpgp/errors`.
- **Integration role:** Central dispatch layer used by all packet implementations.
- **Risks:** Partial-length and old/new format handling is complex; accepts MPIs with leading zeros (interoperability-friendly but spec-loose); package is explicitly deprecated/unmaintained except security fixes.
- **Study notes:** `Read` consumes remaining packet bytes on parse error to keep stream alignment.

### `private_key.go`
- **Purpose:** Parses, decrypts, and serializes private-key packets (RFC 4880 §5.5.3).
- **Important symbols/config:** `PrivateKey`, constructors (`NewRSA/DSA/ElGamal/ECDSA`, `NewSignerPrivateKey`), `Decrypt`, `Serialize`, algorithm-specific parsers.
- **Dependencies:** RSA/DSA/ECDSA, ElGamal, `s2k`, CFB mode, SHA-1 checksum path.
- **Integration role:** Supplies signing/decryption private material for signature and session-key decryption flows.
- **Risks:** Serialization TODO: encrypted private-key output unsupported; checksum options include SHA-1 or 16-bit sum (legacy); type assertions/panics possible on inconsistent key material.
- **Study notes:** On successful decrypt/parse, `Encrypted` flips false and `encryptedData` is cleared.

### `public_key.go`
- **Purpose:** Implements v4 public-key packet parsing/serialization, fingerprinting, and signature verification.
- **Important symbols/config:** `PublicKey`, constructors, algorithm parsers, `setFingerPrintAndKeyId`, verify methods (`VerifySignature`, `VerifyKeySignature`, `VerifyUserIdSignature`, revocation checks), ECDSA/ECDH OID/KDF helpers.
- **Dependencies:** RSA/DSA/ECDSA/elliptic, ElGamal, SHA-1 fingerprinting, `openpgp/errors`.
- **Integration role:** Identity anchor for encryption capability checks and all signature validation paths.
- **Risks:** Limited curve/OID support (P-256/384/521); unknown algorithms rejected; some paths panic on impossible enum states.
- **Study notes:** Fingerprint is SHA-1 over RFC-defined prefixed key material; key ID = fingerprint bytes 12..19.

### `public_key_v3.go`
- **Purpose:** Legacy v3 key support for parsing/verification compatibility (RSA-only in practice).
- **Important symbols/config:** `PublicKeyV3`, `parse`, `setFingerPrintAndKeyId` (MD5-based), `VerifySignatureV3`.
- **Dependencies:** `crypto/md5`, RSA, shared MPI/header helpers.
- **Integration role:** Backward compatibility for old key material and signatures.
- **Risks:** Weaker legacy format (MD5 fingerprinting, v3 semantics); should not be generated for new usage.
- **Study notes:** Enforces modulus length >= 8 bytes for key-id derivation per RFC rules.

### `reader.go`
- **Purpose:** High-level recursive packet reader with push/unread mechanics.
- **Important symbols/config:** `Reader`, `Next`, `Push`, `Unread`, `maxReaders=32`.
- **Dependencies:** `Read` from `packet.go`, `openpgp/errors`, `io`.
- **Integration role:** Drives streaming traversal across nested compressed/encrypted packet bodies.
- **Risks:** Recursive nesting attack mitigated by `maxReaders`; unknown packet types skipped, which can hide unsupported content unless caller checks elsewhere.
- **Study notes:** Reader stack pops on `io.EOF`, continuing with previous source.

### `signature.go`
- **Purpose:** Full v4 signature packet parse/sign/serialize and subpacket handling (RFC 4880 §5.2).
- **Important symbols/config:** `Signature`, subpacket parser (`parseSignatureSubpacket`), `buildHashSuffix`, `Sign`, `Serialize`, key flags constants.
- **Dependencies:** RSA/DSA/ECDSA signing APIs, ASN.1 for ECDSA signer compatibility, `s2k` hash-ID mapping.
- **Integration role:** Core certification, binding, user-id, revocation, and message-signature representation.
- **Risks:** Critical unknown subpackets correctly fail; many optional fields require hashed-area placement rules; misuse of `outSubpackets/rawSubpackets` can affect serialization fidelity.
- **Study notes:** `HashTag` is first two digest bytes for fast reject; trailer bytes implement RFC 5.2.4 canonical hashing.

### `signature_v3.go`
- **Purpose:** Legacy v3 signature parsing/serialization for backward compatibility.
- **Important symbols/config:** `SignatureV3`, `parse`, `Serialize`.
- **Dependencies:** `s2k` hash mapping, shared MPI helpers.
- **Integration role:** Works with `PublicKeyV3` validation paths.
- **Risks:** Legacy format/algorithms (RSA/DSA only); less secure and not recommended for new signatures.
- **Study notes:** Requires fixed hashed-material length of 5 (`sigtype + creation time`).

### `symmetric_key_encrypted.go`
- **Purpose:** Handles passphrase-protected session key packets (SKESK, RFC 4880 §5.3).
- **Important symbols/config:** `SymmetricKeyEncrypted`, `parse`, `Decrypt`, `SerializeSymmetricKeyEncrypted`, `maxSessionKeySizeInBytes`.
- **Dependencies:** `openpgp/s2k`, CFB mode, cipher helpers from `packet`.
- **Integration role:** Converts passphrase into key-encrypting key and optionally transports explicit session key.
- **Risks:** Uses unauthenticated CFB; wrong passphrase may only fail later depending on packet variant; oversized encrypted key rejected.
- **Study notes:** If no encrypted session key field exists, derived S2K output is used directly as session key.

### `symmetrically_encrypted.go`
- **Purpose:** Parses/decrypts/serializes symmetrically encrypted data packets, including MDC-protected variant.
- **Important symbols/config:** `SymmetricallyEncrypted`, `Decrypt`, `SerializeSymmetricallyEncrypted`, `seMDCReader`, `seMDCWriter`, `symmetricallyEncryptedVersion=1`.
- **Dependencies:** OCFB implementation, SHA-1, constant-time compare, `openpgp/errors`.
- **Integration role:** Main ciphertext container for encrypted packet payloads.
- **Risks:** MDC uses SHA-1 (protocol legacy); caller must `Close()` decrypted MDC reader to verify integrity; non-MDC mode lacks strong integrity.
- **Study notes:** MDC trailer is packet tag 19 + length + hash over plaintext stream and trailer header bytes.

### `userattribute.go`
- **Purpose:** Parses/serializes user-attribute packets (typically photo IDs).
- **Important symbols/config:** `UserAttribute`, `NewUserAttributePhoto`, `NewUserAttribute`, `ImageData`, `UserAttrImageSubpacket=1`.
- **Dependencies:** `image`, `image/jpeg`, `OpaqueSubpacket` helpers.
- **Integration role:** Attaches non-text identity metadata to keys, later certifiable by signatures.
- **Risks:** JPEG encode/decoded payload can be large; parser reads full packet into memory.
- **Study notes:** Photo subpacket prepends 16-byte image header before JFIF payload.

### `userid.go`
- **Purpose:** Handles User ID packets and conventional `Name (Comment) <email>` parsing/composition.
- **Important symbols/config:** `UserId`, `NewUserId`, `parseUserId`, `Serialize`, validation via `hasInvalidCharacters`.
- **Dependencies:** `io`, `strings`.
- **Integration role:** Human identity binding target for certifications (`VerifyUserIdSignature*` flows in key modules).
- **Risks:** Parser is heuristic/state-based (not full RFC grammar); meta-character rejection mirrors GnuPG behavior but may reject unusual valid text.
- **Study notes:** Raw packet stores one string; structured fields are convenience extraction only.

