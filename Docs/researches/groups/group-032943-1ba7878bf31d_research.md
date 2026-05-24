### FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/ed25519/ed25519.go`

**Purpose**
- Provides an OpenPGP-facing Ed25519 wrapper (sign/verify, key generation, key validation, signature read/write) aligned with the OpenPGP crypto refresh.
- Adapts CIRCL’s Ed25519 types/operations into local `PublicKey`/`PrivateKey` structs used by this package.

**Important symbols / configuration**
- Constants re-exported from CIRCL:
  - `PublicKeySize`, `SeedSize`, `SignatureSize`.
- Types:
  - `PublicKey{ Point []byte }` (raw public point bytes).
  - `PrivateKey{ PublicKey; Key []byte }` where `Key` is RFC 8032 form (`seed || public`).
- Constructors:
  - `NewPublicKey()`, `NewPrivateKey(key PublicKey)`.
- Key material helpers:
  - `Seed()`, `MarshalByteSecret()`, `UnmarshalByteSecret(seed []byte)`.
- Crypto ops:
  - `GenerateKey(rand io.Reader)`, `Sign(priv, message)`, `Verify(pub, message, sig)`.
- Integrity check:
  - `Validate(priv)` recomputes key from seed and constant-time compares both full private and embedded public parts.
- Signature encoding:
  - `WriteSignature(io.Writer, sig)` writes raw bytes.
  - `ReadSignature(io.Reader)` reads fixed `SignatureSize` bytes.

**Dependencies**
- `github.com/cloudflare/circl/sign/ed25519` for core Ed25519 implementation.
- `github.com/ProtonMail/go-crypto/openpgp/errors` for `KeyInvalidError`.
- Stdlib: `io`, `crypto/subtle`.

**Integration role**
- Acts as a thin compatibility layer between OpenPGP code paths and CIRCL primitives.
- Keeps OpenPGP code working with explicit byte-level key/signature encoding conventions expected by packet/parsing layers.

**Risks / edge cases**
- `Seed()` slices `pk.Key[:SeedSize]` without length checks; malformed/short keys can panic.
- `UnmarshalByteSecret` does not validate seed length explicitly; behavior depends on CIRCL’s `NewKeyFromSeed`.
- `Sign` assumes valid private key and does not call `Validate`; misuse can fail unexpectedly.
- `WriteSignature`/`ReadSignature` use raw fixed-size bytes only (no versioning/framing), so caller must manage protocol framing externally.

**Study notes**
- Key invariant: `PrivateKey.Key == NewKeyFromSeed(Seed())` and `PublicKey.Point == Key[SeedSize:]`.
- Validation uses constant-time compare, reducing side-channel leakage during checks.
- Useful to cross-read call sites that populate `PrivateKey` to confirm length/invariant enforcement before `Seed()`/`Validate()`/`Sign()` are invoked.
