# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pkcs12/bmp-string.go

Source group: `group-034251-d76c96b9a9a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pkcs12/bmp-string.go`
- **Purpose**: Encodes/decodes PKCS#12 BMPString password/attribute text as UCS-2 big-endian with optional NULL terminator handling.
- **Important symbols/config**
  - `bmpString(s string)`: rejects non-BMP runes (surrogate-pair-needed runes) and appends `0x0000` terminator.
  - `decodeBMPString([]byte)`: enforces even byte length, strips trailing terminator, decodes as UTF-16 code units.
- **Dependencies**: `unicode/utf16`, `errors`.
- **Integration role**: Used by higher-level decode paths for password preprocessing and friendlyName/CSP attribute decoding in PKCS#12 structures.
- **Risks**
  - UCS-2 limitation: non-BMP characters fail encode, which can break unusual passwords/attributes.
  - Terminator behavior differences across producers are partially normalized, but interoperability edge cases remain possible.
- **Study notes**: Implementation aligns with RFC 7292 BMPString expectations and explicitly treats PKCS#12 strings as BMP/UCS-2-oriented rather than full Unicode.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pkcs12/crypto.go`
- **Purpose**: Implements PKCS#12 PBE decryption primitives (algorithm selection, key/IV derivation, CBC decrypt, PKCS#7-like padding check).
- **Important symbols/config**
  - OIDs: `oidPBEWithSHAAnd3KeyTripleDESCBC`, `oidPBEWithSHAAnd40BitRC2CBC`.
  - `pbeCipher` interface + concrete `shaWithTripleDESCBC`, `shaWith40BitRC2CBC`.
  - `pbDecrypterFor(...)`: maps ASN.1 algorithm identifier to cipher+params.
  - `pbDecrypt(...)`: decrypts and validates padding; returns `ErrDecryption` on padding failure.
- **Dependencies**: `crypto/des`, `crypto/cipher`, vendored `internal/rc2`, `crypto/x509/pkix`, `encoding/asn1`, `bytes`.
- **Integration role**: Central decrypt layer used for encrypted safe contents and shrouded private keys (`decryptable` abstraction reused by multiple PKCS#12 object types).
- **Risks**
  - Only legacy algorithms supported (3DES/40-bit RC2 + SHA-1 based derivation), limited compatibility/security posture.
  - Padding errors are generic; correctness relies on strict block-size and padding checks.
- **Study notes**: Useful seam for understanding algorithm support limits and where `NotImplementedError` originates for unsupported PBE OIDs.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pkcs12/errors.go`
- **Purpose**: Defines package-level error vocabulary.
- **Important symbols/config**
  - `ErrDecryption`: padding/decryption failure.
  - `ErrIncorrectPassword`: MAC mismatch/password failure.
  - `NotImplementedError`: typed error for unsupported PKCS#12 features/algorithms.
- **Dependencies**: `errors`.
- **Integration role**: Shared error contracts across decode/decrypt/MAC paths; callers can branch on semantics.
- **Risks**: Some failure modes may collapse into broad errors, reducing precise root-cause visibility.
- **Study notes**: Distinguish password-auth failures (`ErrIncorrectPassword`) vs structural/algorithm unsupported (`NotImplementedError`).

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pkcs12/mac.go`
- **Purpose**: Verifies PKCS#12 MAC integrity over AuthSafe content.
- **Important symbols/config**
  - `macData`, `digestInfo` ASN.1 models.
  - `oidSHA1` only supported digest OID.
  - `verifyMac(...)`: derives MAC key via PKCS#12 PBKDF ID=3 and validates with HMAC-SHA1.
- **Dependencies**: `crypto/hmac`, `crypto/sha1`, `crypto/x509/pkix`, `encoding/asn1`.
- **Integration role**: Gatekeeper before processing authenticated safe contents; drives incorrect-password detection.
- **Risks**
  - SHA-1-only support limits compatibility with stronger MAC algorithms in newer/non-default producers.
  - Iteration count comes from input; very high values can affect performance.
- **Study notes**: Password correctness is primarily validated here before expensive bag processing.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pkcs12/pbkdf.go`
- **Purpose**: Implements PKCS#12 RFC 7292 Appendix B.2 key derivation (not PBKDF2), used for key/IV/MAC key generation.
- **Important symbols/config**
  - `sha1Sum`, `fillWithRepeats`.
  - `pbkdf(hash, u, v, salt, password, r, ID, size)` with diversifier IDs:
    - `ID=1` key material
    - `ID=2` IV
    - `ID=3` MAC key
  - Uses `math/big` arithmetic for block update step `(I_j + B + 1) mod 2^v`.
- **Dependencies**: `crypto/sha1`, `bytes`, `math/big`.
- **Integration role**: Core derivation routine consumed by both encryption/decryption setup and MAC verification.
- **Risks**
  - SHA-1 and legacy PKCS#12 KDF are cryptographically dated.
  - Complex byte/big-int block math is correctness-sensitive; subtle bugs would break interoperability/security.
- **Study notes**: Comments embed RFC algorithm steps verbatim, making this file the authoritative implementation map.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pkcs12/pkcs12.go`
- **Purpose**: Main PKCS#12 decode pipeline: parse PFX, verify MAC, decrypt authenticated safe parts, convert safe bags to PEM or single cert/key pair.
- **Important symbols/config**
  - ASN.1/PFX models: `pfxPdu`, `contentInfo`, `encryptedData`, `safeBag`, `pkcs12Attribute`.
  - Public APIs: `ToPEM(...)`, `Decode(...)`.
  - Internal flow: `getSafeContents(...)`, strict `unmarshal(...)` (rejects trailing ASN.1 data), `convertBag(...)`, `convertAttribute(...)`.
  - Content/OID constraints: expects v3 PFX, password-protected `data`, authenticated safe length 2, known bag/content types.
- **Dependencies**: `crypto/x509`, `crypto/rsa`, `crypto/ecdsa`, `encoding/asn1`, `encoding/pem`, `encoding/hex`, plus local crypto/mac/safebag helpers.
- **Integration role**: Entry point consumed by callers wanting TLS-ready key/cert material from `.p12/.pfx`.
- **Risks**
  - Intentionally narrow support (frozen package): many valid PKCS#12 variants return `NotImplementedError`.
  - `Decode` assumes exactly one cert and one key; multi-item bundles must use `ToPEM`.
  - Empty-password interoperability workaround (`nil` retry) may still miss nonstandard producer quirks.
- **Study notes**: This file defines practical compatibility boundaries and is the best place to trace end-to-end error surfacing.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pkcs12/safebags.go`
- **Purpose**: Decodes specific safe bag payload types (X.509 cert bag, PKCS#8 shrouded key bag).
- **Important symbols/config**
  - OIDs: `oidCertTypeX509Certificate`, `oidPKCS8ShroundedKeyBag`, `oidCertBag`.
  - `decodePkcs8ShroudedKeyBag(...)`: ASN.1 parse -> `pbDecrypt` -> `x509.ParsePKCS8PrivateKey`.
  - `decodeCertBag(...)`: validates cert bag subtype and returns raw certificate bytes.
- **Dependencies**: `crypto/x509`, `encoding/asn1`, `errors`, plus local decrypt/unmarshal helpers.
- **Integration role**: Type-specific payload decoding used by higher-level bag conversion in `pkcs12.go`.
- **Risks**
  - Only X.509 cert bag subtype supported; other cert bag formats fail.
  - Private-key parse failures propagate after successful decrypt, so malformed PKCS#8 remains a common failure point.
- **Study notes**: Clean separation between container-layer decode and payload-layer parse makes this a good debugging checkpoint for “decrypt succeeded, parse failed” cases.

