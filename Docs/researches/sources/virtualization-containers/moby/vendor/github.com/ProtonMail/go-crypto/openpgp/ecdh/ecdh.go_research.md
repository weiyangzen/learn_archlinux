# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/ecdh/ecdh.go

Source group: `group-032941-80622bcdb0d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/ecdh/ecdh.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/ecdh/ecdh.go)

**Purpose**
Implements OpenPGP ECDH session-key encryption/decryption per RFC 6637 §8, including key generation, point/scalar marshal helpers, KDF-based KEK derivation, and AES key-wrap/unwrap.

**Important symbols / configuration**
- `type KDF { Hash, Cipher }`: selects hash and symmetric algorithm used in RFC6637 KDF and KEK size.
- `type PublicKey { curve, Point, KDF }`, `type PrivateKey { PublicKey, D }`: key containers; `curve` is `ecc.ECDHCurve`.
- `GenerateKey(...)`: produces `(public point, private scalar)` via curve backend.
- `Encrypt(...)`:
  - Enforces `msg` max 40 bytes.
  - PKCS5-like pad to 40 bytes (OpenPGP ECDH wrapped payload format).
  - Uses `curve.Encaps` to derive shared secret `zb`.
  - Calls `buildKey(...)` to derive KEK `z`.
  - Wraps padded payload with `keywrap.Wrap`.
- `Decrypt(...)`:
  - Uses `curve.Decaps`.
  - Tries `buildKey` 3 variants (`normal`, `stripLeading`, `stripTrailing`) for legacy interop bugs.
  - `keywrap.Unwrap`, then strips padding by last-byte length.
- `buildKey(...)`:
  - Builds RFC6637 `Param` with curve OID, alg IDs, `"Anonymous Sender    "`, recipient fingerprint.
  - Hash input: `0x00000001 || ZB || Param`.
  - Returns leftmost bytes sized to `Cipher.KeySize()`.

**Dependencies**
- `openpgp/aes/keywrap`: RFC3394 wrap/unwrap.
- `openpgp/internal/algorithm`: hash/cipher IDs, constructors, key sizes.
- `openpgp/internal/ecc`: ECDH curve operations, point/scalar encoding, encaps/decaps/validation.
- Standard `bytes`, `errors`, `io`.

**Integration role**
This is the core ECDH PKESK primitive in ProtonMail’s vendored OpenPGP stack: upstream packet logic supplies `curveOID`/`fingerprint` and session-key payload; this file performs cryptographic transform and interop handling.

**Risks / edge cases**
- `Decrypt` padding removal does not explicitly validate padding byte range before slicing (`m[:len(m)-pad]`), so malformed plaintext could panic if `pad > len(m)`.
- No explicit checks on `curveOID`/`fingerprint` lengths here; correctness is delegated to callers/packet layer.
- Interop fallback (`stripLeading`/`stripTrailing`) increases compatibility but can mask producer inconsistencies and complicate debugging.

**Study notes**
- The 3-pass `buildKey` in decrypt is intentional backward compatibility:
  - missing leading zeros (old Go crypto bug),
  - missing trailing zeros in little-endian interpretation (old OpenPGP.js bug).
- `MarshalBytePoint`/`UnmarshalBytePoint` and secret marshal helpers are curve-abstraction boundaries; actual encoding rules live in `ecc.ECDHCurve` implementations.


