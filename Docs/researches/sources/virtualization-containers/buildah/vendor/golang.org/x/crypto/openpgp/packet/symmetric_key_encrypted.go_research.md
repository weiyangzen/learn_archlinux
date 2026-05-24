# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/packet/symmetric_key_encrypted.go

Source group: `group-028076-40dd7e4da0e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `compressed.go`
- **Purpose:** Parse and serialize OpenPGP compressed-data packets (`RFC 4880 §5.6`) and wrap inner packet streams.
- **Important symbols/config:** `Compressed`, `CompressionConfig{Level}`, constants mapping to `flate` levels, `SerializeCompressed`, `compressedWriteCloser`.
- **Dependencies:** `compress/flate`, `compress/zlib`, `compress/bzip2` (read-only), package `errors`.
- **Integration role:** Used before/after literal/signed packet payloads in encrypt/sign pipelines; writes packet header then compression algorithm byte + compressed stream.
- **Risks:** Writer side supports only ZIP/ZLIB; BZIP2 parse is supported but not serialization. Invalid compression levels fail at compressor creation time, not config construction.
- **Study notes:** `Close()` ordering matters (`compressor` then stream header writer) to flush all bytes.

### `config.go`
- **Purpose:** Central defaults for packet-level crypto/compression/time/random settings.
- **Important symbols/config:** `Config` fields (`Rand`, `DefaultHash`, `DefaultCipher`, `Time`, `DefaultCompressionAlgo`, `CompressionConfig`, `S2KCount`, `RSABits`) and getters (`Random`, `Hash`, `Cipher`, `Now`, `Compression`, `PasswordHashIterations`).
- **Dependencies:** `crypto`, `crypto/rand`, `time`.
- **Integration role:** Passed across serialization/sign/encrypt routines for consistent behavior.
- **Risks:** `PasswordHashIterations()` returns `0` when unset, relying on lower layers to apply default S2K count; callers may assume explicit nonzero.
- **Study notes:** Nil `*Config` is intentionally valid everywhere.

### `encrypted_key.go`
- **Purpose:** Handle PKESK packets (public-key-encrypted session key, `RFC 4880 §5.1`).
- **Important symbols/config:** `EncryptedKey`, `Decrypt`, `Serialize`, `SerializeEncryptedKey`, RSA/ElGamal helpers, `checksumKeyMaterial`.
- **Dependencies:** `crypto.Decrypter`, `rsa`, `elgamal`, MPI helpers from `packet`.
- **Integration role:** Bridges recipient public keys and symmetric session-key packets.
- **Risks:** Code comments note potential padding-oracle concerns around session-key decryption path. Limited algorithm support (RSA/ElGamal only).
- **Study notes:** Decrypt output format is `[cipher-id | session-key | 16-bit checksum]`.

### `literal.go`
- **Purpose:** Parse/serialize literal-data packet (`RFC 4880 §5.9`) metadata + body stream.
- **Important symbols/config:** `LiteralData{IsBinary,FileName,Time,Body}`, `SerializeLiteral`, `ForEyesOnly`.
- **Dependencies:** `encoding/binary`, packet stream header helpers.
- **Integration role:** Core packet carrying actual plaintext bytes before compression/encryption.
- **Risks:** Filename is truncated to 255 bytes by bytes, not rune-aware.
- **Study notes:** `Body` is streamed reader; parser leaves remaining payload consumption to caller.

### `ocfb.go`
- **Purpose:** Implement OpenPGP CFB mode (OCFB), including resync/no-resync variants.
- **Important symbols/config:** `NewOCFBEncrypter`, `NewOCFBDecrypter`, `OCFBResyncOption`, stream XOR implementations.
- **Dependencies:** `crypto/cipher`.
- **Integration role:** Used by symmetric encryption packet code for payload confidentiality and quick key check prefix handling.
- **Risks:** Returns `nil` stream on bad input sizes or prefix check failure; callers must handle.
- **Study notes:** No-resync mode is used for MDC packets; resync behavior differs by packet type.

### `one_pass_signature.go`
- **Purpose:** Parse/serialize one-pass signature packet (`RFC 4880 §5.4`).
- **Important symbols/config:** `OnePassSignature`, `onePassSignatureVersion`, `IsLast`.
- **Dependencies:** `s2k` hash-id mapping, `errors`.
- **Integration role:** Enables streaming verification where signature packet appears after data.
- **Risks:** Strict version/hash support checks reject unsupported legacy/unknown values.
- **Study notes:** `IsLast` controls nesting order for multiple one-pass signatures.

### `opaque.go`
- **Purpose:** Preserve unknown/unparsed packets and subpackets losslessly.
- **Important symbols/config:** `OpaquePacket`, `OpaqueReader`, `OpaqueSubpacket`, `OpaqueSubpackets`, `nextSubpacket`.
- **Dependencies:** `bytes`, `io`, packet read/write helpers.
- **Integration role:** Forward compatibility and tooling that needs raw packet access.
- **Risks:** Subpacket parser treats malformed lengths as structural errors; callers should expect partial extraction failure.
- **Study notes:** `Parse()` can re-attempt typed parsing by reconstructing header + contents.

### `packet.go`
- **Purpose:** Core packet framing/parsing/serialization infrastructure and shared enums/types.
- **Important symbols/config:** `readHeader`, `serializeHeader`, `serializeStreamHeader`, `Read`, `partialLengthReader/Writer`, packet/cipher/pubkey enums, MPI helpers.
- **Dependencies:** stdlib crypto blocks (`aes`, `des`, `rsa`), `cast5`, `errors`.
- **Integration role:** Entry point for decoding arbitrary packet streams and encoding packet headers.
- **Risks:** Package is explicitly deprecated/unmaintained except security fixes; some RFC edge compliance intentionally relaxed (leading-zero MPIs tolerated/emitted).
- **Study notes:** `Read` consumes full packet on parse error and maps unknown types to `UnknownPacketTypeError`.

### `private_key.go`
- **Purpose:** Parse, decrypt, and serialize OpenPGP private key packets (`RFC 4880 §5.5.3`).
- **Important symbols/config:** `PrivateKey`, constructors (`NewRSAPrivateKey`, etc.), `Decrypt`, per-algo parse/serialize helpers.
- **Dependencies:** RSA/DSA/ECDSA/ElGamal, `s2k`, CFB mode, SHA-1 checksum path.
- **Integration role:** Supplies signing/decryption material used by signature and PKESK decryption flows.
- **Risks:** Serialization currently writes unencrypted private keys only (`TODO` for encrypted output). `NewSignerPrivateKey` panics on unsupported signer types.
- **Study notes:** Supports `s2kType` 254/255 encrypted formats and legacy simple checksum or SHA-1 checksum validation.

### `public_key.go`
- **Purpose:** Parse/serialize v4 public keys and verify signatures/certifications.
- **Important symbols/config:** `PublicKey`, algorithm parsers, fingerprint/key-id derivation, `VerifySignature`, `VerifyKeySignature`, RFC 6637 ECDSA/ECDH support structs (`ecdsaKey`, `ecdhKdf`).
- **Dependencies:** RSA/DSA/ECDSA/ElGamal, elliptic curves P-256/384/521, SHA-1 fingerprinting.
- **Integration role:** Trust graph and signature verification backbone.
- **Risks:** Unsupported curves/OIDs and algorithms fail hard; some methods panic on impossible enum paths.
- **Study notes:** V4 fingerprint derives from serialized key packet prefix+body (not just modulus/exponent).

### `public_key_v3.go`
- **Purpose:** Backward-compatible handling for legacy v3 RSA public keys/signatures.
- **Important symbols/config:** `PublicKeyV3`, v3 parse/serialize, MD5 fingerprinting, v3 verify helpers.
- **Dependencies:** `md5`, `rsa`, MPI helpers.
- **Integration role:** Interop with old key material while discouraging generation/use.
- **Risks:** Security downgrade surface (v3 + MD5 era semantics); limited to RSA by design.
- **Study notes:** Key ID is low 64 bits of RSA modulus per RFC v3 rules.

### `reader.go`
- **Purpose:** Stateful packet reader with pushdown stack and unread queue.
- **Important symbols/config:** `Reader{q,readers}`, `Next`, `Push`, `Unread`, `maxReaders=32`.
- **Dependencies:** `errors`, `io`, core `Read`.
- **Integration role:** Drives recursive packet streams (compressed/encrypted nested packets) safely.
- **Risks:** Recursive packet bombs mitigated by `maxReaders`; exceeding returns structural error.
- **Study notes:** Unknown packet types are skipped, not fatal, when iterating with `Next()`.

### `signature.go`
- **Purpose:** Parse/serialize/sign v4 signature packets and signature subpackets (`RFC 4880 §5.2`).
- **Important symbols/config:** `Signature`, subpacket constants, `parseSignatureSubpacket`, `Sign`, `Serialize`, key flags constants.
- **Dependencies:** RSA/DSA/ECDSA, ASN.1 unwrap for ECDSA signer outputs, `s2k` hash mapping.
- **Integration role:** Certification, data signatures, key flags/preferences propagation.
- **Risks:** Critical unknown subpackets fail parsing; noncritical unknown are ignored. Requires creation-time subpacket in hashed area.
- **Study notes:** `HashSuffix` includes trailer (`0x04 0xff + len`) and is central to both sign and verify consistency.

### `signature_v3.go`
- **Purpose:** Parse/serialize legacy v3 signatures for compatibility.
- **Important symbols/config:** `SignatureV3`, parse rules for hashed-material length=5, RSA/DSA MPI signatures.
- **Dependencies:** `s2k`, binary/time helpers.
- **Integration role:** Validates older signatures against v3 key material paths.
- **Risks:** Legacy format, weaker security model; parser is strict on structure.
- **Study notes:** Supports v2/v3 packet version field acceptance but normalizes into v3 struct behavior.

### `symmetric_key_encrypted.go`
- **Purpose:** Handle S2K passphrase-protected session-key packets (`RFC 4880 §5.3`).
- **Important symbols/config:** `SymmetricKeyEncrypted`, `parse`, `Decrypt`, `SerializeSymmetricKeyEncrypted`, `maxSessionKeySizeInBytes`.
- **Dependencies:** `s2k`, CFB mode, cipher enum from `packet`.
- **Integration role:** Entry point for passphrase workflows before decrypting `SymmetricallyEncrypted` payload.
- **Risks:** Oversized encrypted session keys rejected; supports only known ciphers and parsed S2K forms.
- **Study notes:** If packet omits encrypted session key, derived key itself becomes session key.

### `symmetrically_encrypted.go`
- **Purpose:** Parse/decrypt/serialize symmetric encrypted data packets, including MDC (type 18).
- **Important symbols/config:** `SymmetricallyEncrypted`, `Decrypt`, `SerializeSymmetricallyEncrypted`, `seMDCReader`, `seMDCWriter`, `mdcPacketTagByte`.
- **Dependencies:** OCFB mode, SHA-1, constant-time compare, stream wrappers.
- **Integration role:** Main encrypted payload container for nested literal/compressed/signature packets.
- **Risks:** MDC uses SHA-1 per spec-era design; caller must `Close()` returned reader to force MDC verification.
- **Study notes:** MDC path uses `OCFBNoResync`; non-MDC path returns no-op closer.

### `userattribute.go`
- **Purpose:** Parse/serialize user attribute packets (typically photo IDs, `RFC 4880 §5.12`).
- **Important symbols/config:** `UserAttribute`, `NewUserAttributePhoto`, `ImageData`, `UserAttrImageSubpacket`.
- **Dependencies:** `image`, `image/jpeg`, `OpaqueSubpacket` serialization.
- **Integration role:** Stores non-text identity metadata attached to keys.
- **Risks:** Assumes JPEG and fixed 16-byte image header metadata layout.
- **Study notes:** `ImageData()` strips the 16-byte attribute image header and returns raw JFIF bytes.

### `userid.go`
- **Purpose:** Parse/build/serialize textual User ID packets (`RFC 4880 §5.11`).
- **Important symbols/config:** `UserId`, `NewUserId`, `parseUserId`, invalid-character filter.
- **Dependencies:** `strings`, packet header helpers.
- **Integration role:** Human identity binding used in certification signatures.
- **Risks:** Parsing is convention-based and heuristic; arbitrary user ID formats may not split cleanly into name/comment/email.
- **Study notes:** Constructor refuses `\x00`, `(`, `)`, `<`, `>` to mirror common GPG behavior.

