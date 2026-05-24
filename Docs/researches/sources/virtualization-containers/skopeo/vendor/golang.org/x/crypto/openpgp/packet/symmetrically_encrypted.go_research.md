# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/symmetrically_encrypted.go

Source group: `group-037605-2f5500849edd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/compressed.go`
- **Purpose:** Parse and emit OpenPGP compressed-data packets (RFC 4880 §5.6).
- **Important symbols/config:** `Compressed{Body}`, `CompressionConfig{Level}`, `SerializeCompressed`, `compressedWriteCloser`; re-exports flate levels (`NoCompression`, `BestSpeed`, etc.).
- **Dependencies:** `compress/flate`, `compress/zlib`, `compress/bzip2` (read-only), package `errors`.
- **Integration role:** Wraps packet streams so inner literal/signature packets can be read/written through a decompressor/compressor.
- **Risks:** Parsing accepts BZIP2 (`algo=3`), but serialization only supports ZIP/ZLIB; unsupported algos error at runtime. Compression level validation is delegated to stdlib constructors.
- **Study notes:** Close order in `compressedWriteCloser` matters: compressor closes first, then stream header writer.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/config.go`
- **Purpose:** Central runtime defaults/config for randomness, hash/cipher choice, compression, time, S2K, RSA key size.
- **Important symbols/config:** `Config` fields + helpers `Random()`, `Hash()`, `Cipher()`, `Now()`, `Compression()`, `PasswordHashIterations()`.
- **Dependencies:** `crypto/rand`, `crypto`, `time`.
- **Integration role:** Called by key/sign/encryption paths to avoid repeated nil/default handling.
- **Risks:** `PasswordHashIterations()` returns `0` for nil/zero, relying on downstream `s2k.Serialize` defaulting behavior.
- **Study notes:** Defaults are SHA-256 and AES-128; compression default is none unless explicitly set.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/encrypted_key.go`
- **Purpose:** Public-key encrypted session-key packet (PKESK) parse/decrypt/serialize (RFC 4880 §5.1).
- **Important symbols/config:** `EncryptedKey`, `Decrypt`, `SerializeEncryptedKey`, RSA/ElGamal-specific helpers, `checksumKeyMaterial`.
- **Dependencies:** `crypto/rsa`, `crypto.Decrypter`, `elgamal`, MPI helpers from package.
- **Integration role:** Carries per-recipient session key for subsequent symmetric data decryption.
- **Risks:** Contains explicit TODO about padding-oracle-safe session-key decryption; checksum is weak 16-bit additive integrity check.
- **Study notes:** `Decrypt` sets `CipherFunc` and `Key` only after successful crypt/decode/checksum.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/literal.go`
- **Purpose:** Literal data packet parse/serialize (RFC 4880 §5.9).
- **Important symbols/config:** `LiteralData{IsBinary,FileName,Time,Body}`, `ForEyesOnly()`, `SerializeLiteral`.
- **Dependencies:** `encoding/binary`, streaming header helpers.
- **Integration role:** Core plaintext payload wrapper inside compressed/encrypted packet layers.
- **Risks:** Filename truncated to 255 bytes on serialization; parse trusts declared filename length within packet body.
- **Study notes:** `FileName == "_CONSOLE"` is treated as “for eyes only”.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/ocfb.go`
- **Purpose:** Implements OpenPGP CFB mode (with and without resync) used in packet encryption.
- **Important symbols/config:** `NewOCFBEncrypter`, `NewOCFBDecrypter`, `OCFBResyncOption` (`OCFBResync`/`OCFBNoResync`).
- **Dependencies:** `crypto/cipher`.
- **Integration role:** Used by symmetric packet code to produce/consume OpenPGP prefix + stream encryption.
- **Risks:** Caller must supply correct prefix size and random block-sized seed; wrong data returns nil decrypter (key check failure).
- **Study notes:** No-resync mode is required for MDC-protected packets.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/one_pass_signature.go`
- **Purpose:** One-pass signature packet parse/serialize (RFC 4880 §5.4).
- **Important symbols/config:** `OnePassSignature`, `onePassSignatureVersion`, `IsLast` flag.
- **Dependencies:** `s2k` hash-ID mapping, `errors`.
- **Integration role:** Enables streaming verification order (signature packet appears before literal data, final signature appears later).
- **Risks:** Limited to recognized hash IDs; unsupported versions/algorithms error.
- **Study notes:** `IsLast` encodes nested one-pass signature stacking semantics.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/opaque.go`
- **Purpose:** Preserve unknown/unparsed packets and subpackets as raw bytes.
- **Important symbols/config:** `OpaquePacket`, `OpaqueReader`, `OpaqueSubpacket`, `OpaqueSubpackets`, `nextSubpacket`.
- **Dependencies:** `bytes`, `io`, package `errors`.
- **Integration role:** Forward compatibility and tooling use-case (store/split/reparse packet data safely).
- **Risks:** Subpacket length parsing must be exact; malformed lengths return structural errors.
- **Study notes:** `OpaquePacket.Parse()` rebuilds a packet header then reuses normal `Read` dispatcher.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/packet.go`
- **Purpose:** Core packet framing/parsing/dispatch + shared enums/utilities.
- **Important symbols/config:** `Read`, `readHeader`, `serializeHeader`, partial-length reader/writer, `packetType`, `PublicKeyAlgorithm`, `CipherFunction`, `CompressionAlgo`, MPI helpers.
- **Dependencies:** stdlib crypto blocks (`aes`, `des`, `rsa`), `cast5`, `errors`.
- **Integration role:** Entry point for all packet decoding/encoding; every packet type hangs off this file.
- **Risks:** Package is explicitly deprecated/unmaintained except security fixes; some RFC tolerance choices (e.g., leading-zero MPIs) trade strictness for compatibility.
- **Study notes:** Handles both old/new packet formats and OpenPGP partial body lengths for streaming.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/private_key.go`
- **Purpose:** Parse/decrypt/serialize private-key packets (RFC 4880 §5.5.3).
- **Important symbols/config:** `PrivateKey`, constructors (`NewRSAPrivateKey`, etc.), `Decrypt(passphrase)`, per-algo parse/serialize helpers.
- **Dependencies:** RSA/DSA/ECDSA, `elgamal`, `s2k`, `cipher` CFB, `sha1`.
- **Integration role:** Supplies signing/decryption private material after optional passphrase unwrap.
- **Risks:** `Serialize` only writes unencrypted private keys (`TODO` for encrypted output). SHA-1 checksum mode and mod-64k checksum are legacy mechanisms.
- **Study notes:** Supports `crypto.Signer` (RSA/ECDSA) and RSA `crypto.Decrypter` compatibility paths.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/public_key.go`
- **Purpose:** V4 public-key packet parse/serialize/fingerprint/signature verification.
- **Important symbols/config:** `PublicKey`, `New*PublicKey` constructors, ECDSA/ECDH RFC6637 structures (`ecdsaKey`, `ecdhKdf`), verification methods.
- **Dependencies:** RSA/DSA/ECDSA/elliptic, `elgamal`, `sha1`, `errors`.
- **Integration role:** Identity anchor for signature validation, encryption capability checks, key metadata.
- **Risks:** Fingerprint uses SHA-1 per spec (legacy concern); curve support is limited to P-256/P-384/P-521 OIDs.
- **Study notes:** Supports ECDH parsing metadata but reuses `ecdsa.PublicKey` storage for curve point convenience.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/public_key_v3.go`
- **Purpose:** Legacy v3 public key support (mostly RSA), parse/serialize/verify.
- **Important symbols/config:** `PublicKeyV3`, `parse`, MD5 fingerprint derivation, `VerifySignatureV3`.
- **Dependencies:** `crypto/md5`, `crypto/rsa`.
- **Integration role:** Backward compatibility for old key material/signatures.
- **Risks:** V3 + MD5 are weak/obsolete; code explicitly discourages generating new v3 keys.
- **Study notes:** Key ID is low 64 bits of modulus per RFC 4880 legacy rules.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/reader.go`
- **Purpose:** Higher-level packet reader with pushdown stack + unread queue.
- **Important symbols/config:** `Reader{q,readers}`, `Next`, `Push`, `Unread`, `maxReaders=32`.
- **Dependencies:** `Read` dispatcher, `errors`.
- **Integration role:** Enables nested packet traversal (compressed/encrypted inner streams) while controlling recursion depth.
- **Risks:** Crafted recursive packets can loop; `maxReaders` is the mitigation (references CVE-2013-4402).
- **Study notes:** Unknown packet types are skipped; non-unknown parse errors stop iteration.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/signature.go`
- **Purpose:** V4 signature parse/sign/serialize + subpacket handling.
- **Important symbols/config:** `Signature` struct, subpacket constants/types, `parseSignatureSubpacket`, `Sign`, `Serialize`, `buildHashSuffix`.
- **Dependencies:** RSA/DSA/ECDSA, `s2k` hash-ID mapping, ASN.1 unwrap for generic ECDSA signers.
- **Integration role:** Core certification and data-signature engine for key/user/subkey relationships.
- **Risks:** Strict handling of critical unknown subpackets can reject packets; embedded signature checks are security-critical for subkey binding.
- **Study notes:** Keeps both parsed semantic fields and raw subpacket stream for round-trip behavior.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/signature_v3.go`
- **Purpose:** Legacy v3 signature parse/serialize compatibility.
- **Important symbols/config:** `SignatureV3`, `parse`, `Serialize`.
- **Dependencies:** `s2k` hash mapping, MPI helpers.
- **Integration role:** Allows validating older signatures alongside v4 flows.
- **Risks:** Limited algorithm set (RSA/DSA); older format security is weaker.
- **Study notes:** Enforces hashed-material length byte `==5` per v3 layout.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/symmetric_key_encrypted.go`
- **Purpose:** Symmetric-key encrypted session key (SKESK) packet parse/decrypt/serialize (RFC 4880 §5.3).
- **Important symbols/config:** `SymmetricKeyEncrypted`, `maxSessionKeySizeInBytes=64`, `Decrypt`, `SerializeSymmetricKeyEncrypted`.
- **Dependencies:** `s2k` for passphrase stretching, CFB mode.
- **Integration role:** Passphrase-based entrypoint to obtain session key for encrypted data packets.
- **Risks:** Rejects oversized optional encrypted session keys; depends on caller passphrase correctness and legacy CFB construction.
- **Study notes:** If no encrypted key bytes are present, derived S2K key is directly treated as session key.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/symmetrically_encrypted.go`
- **Purpose:** Symmetric encrypted data packet parse/decrypt/serialize, including MDC-protected variant.
- **Important symbols/config:** `SymmetricallyEncrypted{MDC,...}`, `Decrypt`, `seMDCReader`, `SerializeSymmetricallyEncrypted`, `mdcPacketTagByte`.
- **Dependencies:** OCFB mode, `sha1`, constant-time compare.
- **Integration role:** Carries encrypted packet stream payload; final layer around literal/compressed data.
- **Risks:** Uses SHA-1 MDC per RFC legacy design; integrity check only completes on full read/`Close()`.
- **Study notes:** MDC mode switches to `OCFBNoResync`, and prefixes/hash handling differ from non-MDC packets.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/userattribute.go`
- **Purpose:** User attribute packet support, mainly photo subpackets (RFC 4880 §5.12).
- **Important symbols/config:** `UserAttribute`, `NewUserAttributePhoto`, `ImageData`, `UserAttrImageSubpacket`.
- **Dependencies:** `image`, `image/jpeg`, `OpaqueSubpacket` utilities.
- **Integration role:** Stores extra identity metadata (e.g., signed JPEG thumbnails) alongside user IDs.
- **Risks:** `ImageData` only checks minimum length and subtype; does not validate image header semantics deeply.
- **Study notes:** Photo builder writes RFC image header then JPEG payload.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/packet/userid.go`
- **Purpose:** User ID packet creation/parsing and conventional field extraction.
- **Important symbols/config:** `UserId{Id,Name,Comment,Email}`, `NewUserId`, `parseUserId`, `hasInvalidCharacters`.
- **Dependencies:** `strings`, `io`.
- **Integration role:** Human-readable identity binding for public keys and associated certifications.
- **Risks:** Parsing is convention-based state machine, not full RFC grammar; malformed strings may yield partial fields.
- **Study notes:** Constructor rejects `(` `)` `<` `>` and NUL to mirror GPG behavior and avoid ambiguous encoding.

