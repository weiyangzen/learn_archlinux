# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/ecdsa/ecdsa.go

Source group: `group-032942-15a17ba1b3b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/ecdsa/ecdsa.go`

### Purpose
Implements OpenPGP-compatible ECDSA key handling and signature operations, delegating curve/math specifics to the internal `ecc` abstraction (per RFC 6637 section 5, as noted in file header).

### Important symbols and configuration
- `type PublicKey { X, Y *big.Int; curve ecc.ECDSACurve }`
  - Stores affine public point and bound curve implementation.
- `type PrivateKey { PublicKey; D *big.Int }`
  - Embeds `PublicKey` plus private scalar.
- Constructors:
  - `NewPublicKey(curve ecc.ECDSACurve)`
  - `NewPrivateKey(key PublicKey)`
- Encoding/decoding helpers:
  - `MarshalPoint` / `UnmarshalPoint`
  - `MarshalIntegerSecret` / `UnmarshalIntegerSecret`
  - Parse failures return explicit errors (`failed to parse EC point/scalar`).
- Crypto ops:
  - `GenerateKey(rand, curve)` uses `curve.GenerateECDSA`.
  - `Sign(rand, priv, hash)` delegates to `curve.Sign`.
  - `Verify(pub, hash, r, s)` delegates to `curve.Verify`.
  - `Validate(priv)` delegates to `curve.ValidateECDSA`.

### Dependencies
- Standard library:
  - `errors`, `io`, `math/big`
- Internal package:
  - `github.com/ProtonMail/go-crypto/openpgp/internal/ecc`
- Core dependency is the `ecc.ECDSACurve` interface/implementation, which defines keygen, marshal/unmarshal, sign/verify, and validation behavior.

### Integration role
- Thin adapter layer between OpenPGP key/signature flows and curve-specific ECC backend.
- Keeps wire-format and operation entry points stable while allowing different curves via `ecc.ECDSACurve`.
- Likely consumed by higher OpenPGP packet/key handling code in vendor tree.

### Risks / edge cases
- Curve must be initialized; methods assume non-nil `curve` and valid key fields.
- `Sign`/`Verify` do no local prechecks for nil coordinates/scalars.
- `Validate` uses `priv.D.Bytes()`; zero/nil scalar handling relies on curve implementation.
- Security properties (nonce generation, canonicalization, side-channel behavior) are entirely in `ecc` backend, not enforced here.

### Study notes
- To understand correctness/security, inspect `ecc.ECDSACurve` contract and concrete implementations.
- Trace how serialized point/scalar formats map to OpenPGP packet structures.
- Verify whether higher layers call `Validate` consistently after parse/import.

