# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/symmetrically_encrypted.go

Source group: `group-029113-0cf6bdef2453`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/compressed.go`
- **Purpose:** Parse and serialize OpenPGP compressed-data packets (RFC 4880 §5.6).
- **Important symbols/config:** `Compressed{Body}`, `CompressionConfig.Level`, `SerializeCompressed`, `compressedWriteCloser`; level constants map to `flate`.
- **Dependencies:** `compress/flate`, `compress/zlib`, `compress/bzip2`, package helpers (`readFull`, `serializeStreamHeader`), `openpgp/errors`.
- **Integration role:** Wraps literal/inner packets with compression during encryption pipelines; unwraps to packet stream during read.
- **Risks:** Parse supports BZIP2 (`algo=3`) but serialization only supports ZIP/ZLIB; unsupported algorithms fail late with `UnsupportedError`.
- **Study notes:** Close order in `compressedWriteCloser.Close()` is critical: compressor first, then stream header writer.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/config.go`
- **Purpose:** Central defaulting layer for randomness, hash/cipher selection, time source, compression, and S2K iteration count.
- **Important symbols/config:** `Config` fields; methods `Random`, `Hash`, `Cipher`, `Now`, `Compression`, `PasswordHashIterations`.
- **Dependencies:** `crypto`, `crypto/rand`, `time`, `io`.
- **Integration role:** Shared by key generation, signatures, symmetric/public-key encryption serializers.
- **Risks:** `S2KCount==0` returns `0`, relying on downstream `s2k.Serialize` default behavior; caller may assume explicit count was set.
- **Study notes:** Nil `*Config` is intentionally valid everywhere; defaults are SHA-256 + AES-128 + `rand.Reader`.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/encrypted_key.go`
- **Purpose:** Handle PKESK packets (public-key encrypted session key, RFC 4880 §5.1).
- **Important symbols/config:** `EncryptedKey` fields, `parse`, `Decrypt`, `Serialize`, `SerializeEncryptedKey`, RSA/ElGamal helper serializers.
- **Dependencies:** `crypto.Decrypter`, `crypto/rsa`, `elgamal`, MPI helpers, packet header helpers.
- **Integration role:** Bridges recipient public keys and content-encryption session keys for hybrid encryption.
- **Risks:** Code comments acknowledge padding-oracle concerns (PKCS#1 v1.5 path); decrypted block length assumptions can panic on malformed ciphertext.
- **Study notes:** `checksumKeyMaterial` is OpenPGP’s simple 16-bit checksum, not an authenticity check.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/literal.go`
- **Purpose:** Parse/serialize literal-data packets (RFC 4880 §5.9).
- **Important symbols/config:** `LiteralData` (`IsBinary`, `FileName`, `Time`, `Body`), `ForEyesOnly`, `SerializeLiteral`.
- **Dependencies:** `encoding/binary`, stream-header helper.
- **Integration role:** Core container for message/file bytes inside compressed/encrypted packet layers.
- **Risks:** Filename truncated to 255 bytes on serialize; metadata loss possible.
- **Study notes:** `Body` is streaming `io.Reader`; packet consumers can process large payloads incrementally.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/ocfb.go`
- **Purpose:** Implements OpenPGP CFB variant with optional resync step (RFC 4880 §13.9).
- **Important symbols/config:** `NewOCFBEncrypter`, `NewOCFBDecrypter`, `OCFBResyncOption` (`OCFBResync`/`OCFBNoResync`).
- **Dependencies:** `crypto/cipher`.
- **Integration role:** Used by symmetrically-encrypted packet code for both classic and MDC forms.
- **Risks:** Prefix check only provides probabilistic wrong-key detection; no integrity/authentication by itself.
- **Study notes:** Resync behavior differs between packet types; callers must choose correctly (MDC paths use `OCFBNoResync`).

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/one_pass_signature.go`
- **Purpose:** Parse/serialize one-pass signature packets (RFC 4880 §5.4) for streaming signed data.
- **Important symbols/config:** `OnePassSignature`, `onePassSignatureVersion`, `parse`, `Serialize`.
- **Dependencies:** `s2k` hash ID mapping, `encoding/binary`, packet header helper.
- **Integration role:** Enables verification while consuming data before trailing signature packet arrives.
- **Risks:** Unknown hash IDs/versions hard-fail; expected for strict parser behavior.
- **Study notes:** `IsLast` controls nesting order when multiple one-pass signatures are stacked.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/opaque.go`
- **Purpose:** Preserve unknown/unparsed packets and subpackets without data loss.
- **Important symbols/config:** `OpaquePacket`, `OpaqueReader`, `OpaqueSubpacket`, `OpaqueSubpackets`, `nextSubpacket`.
- **Dependencies:** `bytes`, `io`, `openpgp/errors`, shared header/subpacket serializers.
- **Integration role:** Compatibility shim for unsupported packet types and forward-compat parsing workflows.
- **Risks:** `Parse()` reparses via reconstructed header; malformed content sets `Reason` and returns opaque fallback.
- **Study notes:** Subpacket length decoding mirrors RFC 4880 variable-length rules and returns structural truncation errors.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/packet.go`
- **Purpose:** Core packet framing/parsing/serialization and shared enums/utilities for the whole package.
- **Important symbols/config:** `Read`, `readHeader`, `serializeHeader`, partial-length reader/writer, `Packet` interface, algorithm enums.
- **Dependencies:** stdlib crypto ciphers (`aes`, `des`, `rsa`), `cast5`, `errors`, `bufio`.
- **Integration role:** Dispatch point that maps packet tags to concrete structs and enforces packet boundary handling.
- **Risks:** Package is deprecated/unmaintained except security fixes; some RFC deviations are explicit (leading-zero MPIs tolerated/emitted).
- **Study notes:** Partial length support is full duplex (`partialLengthReader` + `partialLengthWriter`), enabling streaming unknown-size packets.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/private_key.go`
- **Purpose:** Parse, decrypt, and serialize private-key packets (RFC 4880 §5.5.3).
- **Important symbols/config:** `PrivateKey`, `Decrypt`, `parsePrivateKey` by algorithm, constructors (`NewRSAPrivateKey`, etc.).
- **Dependencies:** `s2k`, `cipher.NewCFBDecrypter`, RSA/DSA/ECDSA/ElGamal types, MPI helpers.
- **Integration role:** Supplies signing/decryption primitives consumed by signature and PKESK logic.
- **Risks:** Serialization currently writes only unencrypted private keys (`TODO` notes lack encrypted-key serialize support); SHA-1 checksum mode is legacy.
- **Study notes:** `PrivateKey` may hold concrete keys or `crypto.Signer`/`crypto.Decrypter` interfaces for flexible key backends.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/public_key.go`
- **Purpose:** Parse/serialize v4 public keys, compute fingerprint/key ID, and verify signatures.
- **Important symbols/config:** `PublicKey`, algorithm-specific parsers, ECDSA/ECDH OID/KDF structs, verify methods (`VerifySignature`, `VerifyKeySignature`, etc.).
- **Dependencies:** RSA/DSA/ECDSA/elliptic, SHA-1 fingerprinting, `elgamal`, `errors`.
- **Integration role:** Trust graph anchor for identity binding, subkey binding, revocation checks, and signature validation.
- **Risks:** Only selected curves/OIDs supported (P-256/384/521); unsupported EC params fail.
- **Study notes:** Cross-signature enforcement for signing subkeys is implemented (`EmbeddedSignature` check in `VerifyKeySignature`).

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/public_key_v3.go`
- **Purpose:** Compatibility support for legacy v3 RSA public keys/signatures.
- **Important symbols/config:** `PublicKeyV3`, MD5-based fingerprinting, `DaysToExpire`, `VerifySignatureV3`.
- **Dependencies:** `crypto/md5`, RSA, MPI helpers, shared signature-hash helpers.
- **Integration role:** Enables parsing/verification of old key material without generating new v3 keys.
- **Risks:** Inherently weaker legacy design (MD5 fingerprints, old formats); should be treated as read-only compatibility.
- **Study notes:** Key ID derives from low 8 bytes of modulus per RFC 4880 legacy rule.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/reader.go`
- **Purpose:** Higher-level packet iterator with push/pop reader stack and unread queue.
- **Important symbols/config:** `Reader.Next`, `Push`, `Unread`, `maxReaders=32`.
- **Dependencies:** `Read` dispatcher, `errors.UnknownPacketTypeError`.
- **Integration role:** Used by message parsers to descend into compressed/encrypted nested packet streams safely.
- **Risks:** Depth cap mitigates recursive packet-quine DoS (CVE-2013-4402 context); exceeding cap returns structural error.
- **Study notes:** Unknown packet types are skipped, while structural/parse errors abort.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/signature.go`
- **Purpose:** v4 signature packet parsing, subpacket handling, signing, and serialization (RFC 4880 §5.2).
- **Important symbols/config:** `Signature` fields, subpacket parsers/builders, `Sign`, `SignUserId`, `SignKey`, `Serialize`, key flags constants.
- **Dependencies:** RSA/DSA/ECDSA signing, ASN.1 unwrap for generic ECDSA signers, `s2k` hash ID mapping.
- **Integration role:** Central for certification, binding, revocation, and data signatures.
- **Risks:** Strict handling of unknown critical subpackets causes hard failure (correct but compatibility-sensitive); embedded signatures parsed recursively.
- **Study notes:** `HashSuffix` + trailer construction is critical for RFC-compliant signature hashing.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/signature_v3.go`
- **Purpose:** Parse/serialize older v3 signatures for backward compatibility.
- **Important symbols/config:** `SignatureV3`, v3 hashed-material format, `Serialize`.
- **Dependencies:** `s2k` hash mapping, MPI helpers, shared enums.
- **Integration role:** Allows validation/transport of legacy signatures when paired with v3/v4 key handling paths.
- **Risks:** Legacy format security limitations; not intended for new signature creation.
- **Study notes:** Supports RSA and DSA only, matching v3 expectations in this implementation.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/symmetric_key_encrypted.go`
- **Purpose:** Handle SKESK packets (passphrase-protected session keys, RFC 4880 §5.3).
- **Important symbols/config:** `SymmetricKeyEncrypted`, `parse`, `Decrypt`, `SerializeSymmetricKeyEncrypted`, `maxSessionKeySizeInBytes`.
- **Dependencies:** `s2k` parse/serialize, CFB mode from `crypto/cipher`, packet header helpers.
- **Integration role:** Passphrase entry point for decrypting/opening encrypted message data.
- **Risks:** Uses unauthenticated CFB for encrypted session key field as per format; malformed lengths/ciphers return structural/unsupported errors.
- **Study notes:** If no encrypted session key is present, derived S2K key is used directly as data-encryption key.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/symmetrically_encrypted.go`
- **Purpose:** Parse/decrypt/serialize symmetrically encrypted data packets, including MDC-protected variant.
- **Important symbols/config:** `SymmetricallyEncrypted{MDC}`, `Decrypt`, `SerializeSymmetricallyEncrypted`, `seMDCReader`, `seMDCWriter`.
- **Dependencies:** OCFB mode (`ocfb.go`), SHA-1 MDC hashing, constant-time compare, packet streaming headers.
- **Integration role:** Carries encrypted inner packets for both passphrase and public-key encrypted messages.
- **Risks:** Non-MDC mode has no integrity protection; MDC uses SHA-1 (protocol legacy) and strict trailer checks on close.
- **Study notes:** Callers must `Close()` decrypted MDC readers to force final integrity verification.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/userattribute.go`
- **Purpose:** Parse/serialize user attribute packets (typically photo JPEG subpackets, RFC 4880 §5.12).
- **Important symbols/config:** `UserAttribute`, `NewUserAttributePhoto`, `ImageData`, `UserAttrImageSubpacket`.
- **Dependencies:** `image`, `image/jpeg`, `OpaqueSubpacket` helpers.
- **Integration role:** Attaches non-text identity metadata to keys for certification workflows.
- **Risks:** No MIME/content validation beyond subtype convention; consumers must treat extracted bytes as untrusted image data.
- **Study notes:** Photo subpacket format includes fixed 16-byte image header before raw JPEG data.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/packet/userid.go`
- **Purpose:** Handle User ID packets and convention-based parsing of `Name (Comment) <Email>`.
- **Important symbols/config:** `UserId`, `NewUserId`, `parseUserId`, `Serialize`.
- **Dependencies:** `strings`, packet header serializer.
- **Integration role:** Human identity binding target for signature certification packets.
- **Risks:** Parser is heuristic/state-machine based on delimiters; unusual formatting may parse imperfectly but raw `Id` is preserved.
- **Study notes:** `NewUserId` rejects metacharacters (`()<>` and NUL) to mirror common GnuPG behavior.

