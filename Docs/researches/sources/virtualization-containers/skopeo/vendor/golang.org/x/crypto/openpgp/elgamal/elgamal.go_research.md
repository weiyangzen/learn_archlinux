# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/elgamal/elgamal.go

Source group: `group-037603-ec7a2c5ce9f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/openpgp/elgamal/elgamal.go`

**Purpose**
Implements legacy ElGamal encryption/decryption for OpenPGP-compatible usage, including PKCS#1 v1.5-style padded message encoding inside ElGamal operations.

**Important symbols / configuration**
- `type PublicKey { G, P, Y *big.Int }`: ElGamal public parameters.
- `type PrivateKey { PublicKey; X *big.Int }`: private exponent with embedded public key.
- `Encrypt(random, pub, msg)`:
  - Enforces `len(msg) <= pLen-11`.
  - Encodes plaintext as `0x02 || PS(non-zero random) || 0x00 || M`.
  - Picks ephemeral `k` via `rand.Int(random, pub.P)`.
  - Returns `(c1, c2)` with `c1 = g^k mod p`, `c2 = y^k * m mod p`.
- `Decrypt(priv, c1, c2)`:
  - Computes `s = (c1^x)^-1 mod p`, recovers encoded message.
  - Validates padding shape in mostly constant-time checks (`subtle`).
  - Requires separator position `index >= 9` (minimum 8-byte PS).
- `nonZeroRandomBytes`: fills padding bytes and retries zeros byte-by-byte.

**Dependencies**
- Standard libs only: `crypto/rand`, `crypto/subtle`, `errors`, `io`, `math/big`.

**Integration role**
- Vendored under `golang.org/x/crypto/openpgp/...` for compatibility with OpenPGP ElGamal keys/messages in the container tooling dependency tree.
- Not general-purpose modern crypto; included for legacy interoperability.

**Risks / security notes**
- File-level deprecation warning: OpenPGP package deprecated; ElGamal compatibility/security concerns documented upstream.
- Explicit padding-oracle behavior on decryption error paths (adaptive CCA risk).
- No side-channel hardening beyond limited constant-time byte checks.
- `k` sampling includes `0` (`[0, p)`), so rare but possible weak encryption case (`k=0` makes `c1=1`, `c2=m mod p`).
- `Decrypt` assumes `em[0]` exists; malformed ciphertext yielding zero value (`s=0`) could cause panic from empty `em`.

**Study notes**
- This is PKCS#1 v1.5-style encoding logic transplanted to ElGamal, not OAEP-like modern padding.
- Good candidate to flag for migration/removal in security-sensitive paths; keep only when strict legacy OpenPGP interoperability is required.

