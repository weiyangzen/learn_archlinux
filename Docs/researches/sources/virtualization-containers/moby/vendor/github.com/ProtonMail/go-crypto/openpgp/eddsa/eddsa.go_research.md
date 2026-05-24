# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/eddsa/eddsa.go

Source group: `group-032945-de4457f8644f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/eddsa/eddsa.go`

**Purpose**
- Thin OpenPGP-oriented EdDSA wrapper around internal curve abstractions (`ecc.EdDSACurve`).
- Defines key structs and serialization helpers, plus keygen/sign/verify/validate entry points.

**Important symbols / configuration**
- `type PublicKey { X []byte; curve ecc.EdDSACurve }`
  - `X`: public point bytes in internal normalized form.
  - `curve`: concrete EdDSA backend (curve + algorithm behavior).
- `type PrivateKey { PublicKey; D []byte }`
  - Embeds `PublicKey`; `D` is private scalar/secret bytes.
- Constructors:
  - `NewPublicKey(curve)` and `NewPrivateKey(key)` only wire structs; they do not validate material.
- Encoding/decoding:
  - `MarshalPoint` / `UnmarshalPoint`
  - `MarshalByteSecret` / `UnmarshalByteSecret`
  - Errors on decode failure (`failed to parse EC point` / `failed to parse scalar`).
- Crypto ops:
  - `GenerateKey(rand, c)` delegates fully to `c.GenerateEdDSA`.
  - `Sign(priv, message)` returns split `(r,s)` after `curve.MarshalSignature`.
  - `Verify(pub, message, r, s)` reconstructs sig via `UnmarshalSignature`; rejects parse failure.
  - `Validate(priv)` calls `curve.ValidateEdDSA(pubX, D)`.

**Dependencies**
- Internal: `github.com/ProtonMail/go-crypto/openpgp/internal/ecc` (core cryptographic behavior).
- Stdlib: `errors`, `io`.
- No direct algorithm math here; all sensitive logic is in `ecc.EdDSACurve` implementations.

**Integration role**
- Adapter layer between OpenPGP packet/key handling and curve-specific EdDSA implementation.
- Normalizes API surface for callers that need OpenPGP-style key/signature marshaling (`r,s` split signature format).

**Risks / caveats**
- Struct fields are exported (`X`, `D`) and mutable; misuse can bypass invariants if callers set raw bytes without `Unmarshal*`/`Validate`.
- `NewPrivateKey` copies `PublicKey` by value; shared/mismatched state risks if caller expects deep copy semantics for slices.
- `Sign` assumes `priv.PublicKey.curve` is initialized and consistent with key bytes; nil/inconsistent curve would fail downstream.
- Secret material (`D`) is stored as plain `[]byte`; no zeroization lifecycle in this file.
- Validation is opt-in (`Validate` not enforced during construction/signing).

**Study notes**
- To understand correctness/security, inspect `ecc.EdDSACurve` contract and concrete implementations: generation, signature canonicalization, malleability checks, and point/scalar encoding rules.
- Check how OpenPGP packet code consumes `(r,s)` and whether it enforces curve/key consistency before calling `Verify`.
- Review caller paths for when `Validate` is invoked (or skipped).

