# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/elgamal/elgamal.go

Source group: `group-028074-0352fcf9e035`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/elgamal/elgamal.go`

- **Purpose**
  - Implements OpenPGP-oriented ElGamal encryption/decryption using `big.Int`.
  - Embeds PKCS#1 v1.5-style block formatting (`0x02 || PS(nonzero) || 0x00 || M`) before ElGamal math.
  - Package is explicitly deprecated and documented as not side-channel hardened.

- **Important symbols / behavior**
  - `type PublicKey { G, P, Y *big.Int }`: generator/modulus/public component.
  - `type PrivateKey { PublicKey; X *big.Int }`: private exponent plus embedded public key.
  - `Encrypt(random, pub, msg)`:
    - Enforces `len(msg) <= pLen - 11`.
    - Builds encoded message block and multiplies by shared secret `s = Y^k mod P`.
    - Returns `(c1, c2)` where `c1 = G^k mod P`, `c2 = s*m mod P`.
  - `Decrypt(priv, c1, c2)`:
    - Computes `s = (c1^X)^-1 mod P`, recovers encoded block via `s*c2 mod P`.
    - Constant-time scans for separator byte and validates minimal padding length (`index >= 9`).
  - `nonZeroRandomBytes`: fills padding string with non-zero octets.

- **Dependencies**
  - `crypto/rand` for ephemeral exponent generation.
  - `crypto/subtle` for constant-time byte comparisons/selects in padding parse.
  - `math/big` for modular exponentiation/inversion arithmetic.
  - `io`/`errors` for entropy input and error surfaces.

- **Integration role in repo**
  - Vendored legacy crypto primitive supporting OpenPGP ElGamal interoperability in upstream `x/crypto/openpgp` paths.
  - Not a general modern encryption primitive; likely present for compatibility with old key/material formats.

- **Risks / caveats**
  - Deprecated upstream; OpenPGP ElGamal has known ecosystem/security concerns.
  - Not fully side-channel resistant (package-level warning).
  - Decrypt returns distinguishable errors for invalid padding, enabling padding-oracle style misuse if exposed.
  - No explicit key/ciphertext domain validation (`P/G/Y`, `c1/c2` ranges, subgroup checks).
  - `k` is sampled with `rand.Int(random, pub.P)` (includes zero): rare but undesirable edge case (`k=0` gives `c1=1`, weakens confidentiality).
  - `Decrypt` reads `em[0]` without length guard; malformed inputs producing empty `s.Bytes()` could panic.

- **Study notes**
  - This is “ElGamal + PKCS#1 v1.5-like encoding,” not pure textbook ElGamal message handling.
  - Constant-time logic is partial: parsing avoids obvious bytewise branching, but overall algorithm/error model is still unsafe in adaptive-CCA contexts.
  - Treat as compatibility-only code during audits/migrations; prefer modern maintained primitives for new designs.

