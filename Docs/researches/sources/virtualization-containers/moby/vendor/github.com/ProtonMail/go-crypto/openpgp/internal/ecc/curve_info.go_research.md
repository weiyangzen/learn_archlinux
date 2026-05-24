# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/ecc/curve_info.go

Source group: `group-032949-a6d0329f5a6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/ecc/curve25519.go`
- **Purpose**: Implements OpenPGP-facing X25519 ECDH behavior (keygen, encaps/decaps, key serialization) with Curve25519-specific encoding rules.
- **Important symbols/config**: `curve25519` type; `MarshalBytePoint`/`UnmarshalBytePoint` (`0x40` prefix handling); `MarshalByteSecret`/`UnmarshalByteSecret` (reverse byte order + clamping + truncated-leading-zero handling); `Encaps`/`Decaps`; `ValidateECDH`; helper `copyReversed`.
- **Dependencies**: `github.com/cloudflare/circl/dh/x25519` for math; `crypto/subtle` for constant-time compare; OpenPGP `errors`.
- **Integration role**: Concrete `ECDHCurve` implementation selected from curve registry by OID/gen name; bridges native X25519 format and OpenPGP packet/MPI conventions.
- **Risks**: `UnmarshalBytePoint` validates only length, not explicit prefix value; `copy` into fixed-size keys truncates/zero-pads silently if caller passes wrong sizes; `MaskSecret` for `genericCurve` is defined here (cross-file placement can reduce maintainability).
- **Study notes**: Pay attention to endian conversion and clamping rationale; comments tie behavior to RFC6637 and OpenPGP crypto-refresh draft sections.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/ecc/curve_info.go`
- **Purpose**: Central curve registry mapping OpenPGP identifiers to concrete curve implementations.
- **Important symbols/config**: `CurveInfo { GenName, Oid, Curve }`; global `Curves` list (NIST, secp256k1, Curve25519/448, Ed25519/448, Brainpool); lookup helpers `FindByCurve`, `FindByOid`, `FindEdDSAByGenName`, `FindECDSAByGenName`, `FindECDHByGenName`.
- **Dependencies**: stdlib `elliptic`, `bytes`; ProtonMail `bitcurves`, `brainpool`, and internal `encoding.OID`.
- **Integration role**: Entry point used by packet parsing/serialization to resolve algorithm metadata from OID or generator name.
- **Risks**: `FindByCurve` matches only by `GetCurveName()` string; duplicate `GenName` values (`Curve25519` reused for Ed25519, `Curve448` reused for Ed448) make gen-name lookups type-dependent and order-sensitive for wrong API usage.
- **Study notes**: Distinguish “generator name” usage by algorithm class (ECDH/ECDSA/EdDSA), not globally unique identity.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/ecc/curves.go`
- **Purpose**: Defines abstraction interfaces for ECC algorithm families.
- **Important symbols/config**: `Curve`, `ECDSACurve`, `EdDSACurve`, `ECDHCurve` method contracts for marshal/unmarshal, keygen, sign/verify, encaps/decaps, and validation.
- **Dependencies**: stdlib `io`, `math/big`.
- **Integration role**: Core polymorphic boundary allowing higher OpenPGP code to operate over multiple curve families uniformly.
- **Risks**: Interface complexity is high; subtle differences in encoding semantics are pushed to implementers, so misuse across curve types can cause silent incompatibility.
- **Study notes**: Use this file as the “contract reference” before reading implementations.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/ecc/ed25519.go`
- **Purpose**: Implements Ed25519 EdDSA operations plus OpenPGP-specific key/signature encoding.
- **Important symbols/config**: `ed25519` type; `MarshalBytePoint`/`UnmarshalBytePoint` (`0x40` prefix); `UnmarshalByteSecret` restores stripped leading zeros to seed size; `MarshalSignature` splits into `(R,S)` 32-byte halves; `UnmarshalSignature` re-pads; `getEd25519Sk` reconstructs expanded private key format; `ValidateEdDSA`.
- **Dependencies**: `github.com/cloudflare/circl/sign/ed25519`; `crypto/subtle`; OpenPGP `errors`.
- **Integration role**: Concrete `EdDSACurve` for Ed25519 used by OpenPGP key material parsing and signature ops.
- **Risks**: Prefix value is not checked explicitly in unmarshal; signature split assumes caller provides full native signature length; private/public concatenation logic relies on slice capacity + trailing bytes correctness.
- **Study notes**: Distinguish OpenPGP seed storage from library private key layout (seed||public).

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/ecc/ed448.go`
- **Purpose**: Implements Ed448 EdDSA operations and its OpenPGP encoding conventions.
- **Important symbols/config**: `ed448` type; point/secret marshal/unmarshal with mandatory `0x40` prefix; `MarshalSignature` puts full signature into `R` (prefixed) and empty `S`; `Sign`/`Verify` use empty context string; `getEd448Sk`; `ValidateEdDSA`.
- **Dependencies**: `github.com/cloudflare/circl/sign/ed448`; `crypto/subtle`; OpenPGP `errors`.
- **Integration role**: Concrete `EdDSACurve` for Ed448; handles OpenPGP’s non-ECDSA-like signature field mapping.
- **Risks**: Strict length checks can reject non-canonical but potentially tolerated inputs; prefix byte content isn’t validated beyond length.
- **Study notes**: Ed448 differs materially from Ed25519 in signature packet representation (`R` carries native signature, `S` zero MPI semantics).

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/ecc/generic.go`
- **Purpose**: Generic short-Weierstrass implementation for ECDSA + ECDH over `elliptic.Curve`.
- **Important symbols/config**: `genericCurve{Curve elliptic.Curve}`; pass-through marshal/unmarshal for byte forms; integer point/secret marshal helpers; `GenerateECDH`/`GenerateECDSA`; ECDH `Encaps`/`Decaps` via `ScalarMult`; `Sign`/`Verify`; `validate` used by `ValidateECDSA` and `ValidateECDH`.
- **Dependencies**: stdlib `crypto/ecdsa`, `crypto/elliptic`, `math/big`, `io`, `fmt`; OpenPGP `errors`.
- **Integration role**: Shared implementation for NIST, secp256k1, Brainpool entries in registry.
- **Risks**: `Encaps` panics on invalid recipient point (`panic("invalid point")`) instead of returning error; `Decaps` does not check `elliptic.Unmarshal` result before `ScalarMult`; safety depends on upstream validation.
- **Study notes**: Validation is “recompute Q=dG and compare,” plus infinity-point check; read this when auditing key consistency checks.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/ecc/x448.go`
- **Purpose**: Implements OpenPGP-facing X448 ECDH including encoding, keygen, encaps/decaps, validation.
- **Important symbols/config**: `x448` type; point/secret prefix handling (`0x40`); `generateKeyPairBytes`; `GenerateECDH`; `Encaps`/`Decaps`; `ValidateECDH`.
- **Dependencies**: `github.com/cloudflare/circl/dh/x448`; `crypto/subtle`; OpenPGP `errors`.
- **Integration role**: Concrete `ECDHCurve` for Curve448 OID in registry.
- **Risks**: `ValidateECDH` error string says `"curve25519 public point"` (likely copy/paste bug, misleading diagnostics); unmarshal logic checks length only, not prefix byte value; silent truncation/zero-padding on wrong input lengths due to `copy`.
- **Study notes**: Encoding differs from Curve25519 secret handling (X448 keeps prefixed-native form rather than endian reversal/clamping path).

