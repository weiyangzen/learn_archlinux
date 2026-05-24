# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/elgamal/elgamal.go

Source group: `group-032946-33520f45ab9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/elgamal/elgamal.go`

**Purpose**
- Implements OpenPGP-oriented ElGamal public-key encryption/decryption with PKCS#1 v1.5-style encoded message block (`0x02 || PS || 0x00 || M`).
- Defines key types and core primitives used by higher OpenPGP packet logic in the vendored `go-crypto` stack.

**Important symbols / behavior**
- `type PublicKey { G, P, Y *big.Int }`: group generator/modulus/public component.
- `type PrivateKey { PublicKey; X *big.Int }`: embeds public key plus secret exponent.
- `Encrypt(random, pub, msg)`:
  - Enforces max plaintext size: `len(msg) <= pLen-11`.
  - Builds padded block with non-zero random padding (`nonZeroRandomBytes`).
  - Samples ephemeral `k`, computes `c1 = g^k mod p`, `c2 = y^k * m mod p`.
- `Decrypt(priv, c1, c2)`:
  - Computes shared secret inverse, recovers encoded message, then constant-time-ish parses padding delimiter.
  - Rejects invalid formatting with `elgamal: decryption error`.
- `nonZeroRandomBytes`: fills padding bytes and retries any zero octets.

**Dependencies**
- `crypto/rand`, `io`: entropy and byte reads.
- `math/big`: modular arithmetic.
- `crypto/subtle`: constant-time byte comparisons/selects.
- `errors`: sentinel error strings.

**Integration role**
- Low-level asymmetric primitive under OpenPGP workflows in vendored ProtonMail `go-crypto`.
- Not general-purpose ElGamal API; specifically shaped by legacy PKCS#1 v1.5-like encoding expectations in this package.

**Risks / caveats**
- Padding-oracle caveat is explicitly documented; exposing decryption errors to attackers is dangerous under adaptive CCA.
- `Decrypt` reads `em[0]` without explicit empty-length guard; malformed ciphertext yielding zero plaintext integer (`s.Bytes()==[]`) can panic (DoS risk).
- `Encrypt` chooses `k` via `rand.Int(random, pub.P)` (includes `0`), which is non-ideal for ElGamal ephemeral exponent selection.
- Legacy padding scheme is brittle by modern standards; code itself warns RSA should generally be preferred.

**Study notes**
- Track where callers validate ciphertext/public parameters (`c1/c2` ranges, key sanity), because this file assumes trusted structure.
- Compare with modern OpenPGP hardening guidance: constant-time parsing helps, but oracle/error-channel handling must be done at protocol boundary.
- Since this is vendored code, patch strategy should consider upstream ProtonMail `go-crypto` status before local divergence.

