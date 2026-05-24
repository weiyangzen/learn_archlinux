# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/elgamal/elgamal.go

Source group: `group-035804-2fdebe4d4345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/openpgp/elgamal/elgamal.go`

**Purpose**
- Implements OpenPGP-compatible ElGamal encryption/decryption over `math/big`, including embedded PKCS#1 v1.5-style padding in the plaintext block format.
- Exists as legacy compatibility code in vendored `x/crypto/openpgp`; package is explicitly deprecated.

**Important symbols / configuration**
- `type PublicKey struct { G, P, Y *big.Int }`
  - ElGamal public parameters: generator `G`, prime modulus `P`, public value `Y = G^X mod P`.
- `type PrivateKey struct { PublicKey; X *big.Int }`
  - Adds private exponent `X`.
- `Encrypt(random io.Reader, pub *PublicKey, msg []byte) (c1, c2 *big.Int, err error)`
  - Enforces max message length `pLen-11` (`pLen = ceil(bitlen(P)/8)`).
  - Builds encoded message `EM = 0x02 || PS(nonzero random) || 0x00 || M`.
  - Picks ephemeral `k` via `rand.Int`, computes `c1 = G^k mod P`, `c2 = (Y^k * m) mod P`.
- `Decrypt(priv *PrivateKey, c1, c2 *big.Int) ([]byte, error)`
  - Computes shared secret inverse from `c1^X mod P`, recovers encoded message bytes.
  - Validates padding using `crypto/subtle` constant-time byte checks for delimiter search.
  - Rejects invalid format with `elgamal: decryption error`.
- `nonZeroRandomBytes(s []byte, rand io.Reader) error`
  - Fills padding string bytes, re-sampling zeros.

**Dependencies**
- `crypto/rand` for ephemeral `k`.
- `crypto/subtle` for constant-time comparisons/selects in padding parsing.
- `math/big` for modular exponentiation/inversion/multiplication.
- `io` and `errors` for entropy input and error handling.

**Integration role**
- Low-level primitive backing OpenPGP ElGamal packet handling in vendored crypto code.
- Not a general-purpose ElGamal API for new protocols; behavior is tightly coupled to OpenPGP-style padded message encoding.

**Risks / security notes**
- Upstream comments flag multiple issues:
  - Package and OpenPGP module deprecation.
  - ElGamal/OpenPGP ecosystem compatibility/security concerns (referenced ePrint paper).
  - No side-channel hardening overall.
- `Decrypt` is effectively a padding oracle surface if exposed to adaptive chosen-ciphertext contexts.
- `Decrypt` indexes `em[0]` without explicit empty check; malformed/crafted values that produce empty `s.Bytes()` could panic instead of returning error.
- PKCS#1 v1.5-like padding rules are legacy and fragile compared with modern AEAD/KEM approaches.

**Study notes**
- This code mirrors RSA PKCS#1 v1.5 encoding semantics but applied inside ElGamal arithmetic.
- Constant-time delimiter scan is present, but complete operation is not constant-time end-to-end due to big-int operations and broader design limits.
- For modernization reviews, treat this file as compatibility-only and a candidate for containment, not extension.

