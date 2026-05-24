# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/ecc/goldilocks/twist_basemult.go

Source group: `group-033088-fd4be70f1d1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/ecc/goldilocks/constants.go`
- **Purpose:** Defines immutable domain parameters for Goldilocks and its 4-isogenous twist.
- **Important symbols/configuration:** `genX`, `genY` (base point), `paramD=-39081`, `paramDTwist=-39082`, subgroup `order`, `residue448 = 2^448 mod order`, `invFour = 1/4 mod order`.
- **Dependencies:** `fp448.Elt` for field elements, local `Scalar` type.
- **Integration role:** Shared constants consumed by curve checks, point ops, scalar reduction, isogeny mapping, and precomputation.
- **Risks:** Any byte-level constant corruption silently breaks correctness/security; endianness assumptions are critical.
- **Study notes:** Confirm these values against Ed448/Goldilocks specs before modifying any arithmetic path.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/ecc/goldilocks/curve.go`
- **Purpose:** Public curve API wrapper over internal point/twist machinery.
- **Important symbols/configuration:** `Curve` methods: `Identity`, `IsOnCurve`, `Generator`, `Order`, `Double`, `Add`, `ScalarMult`, `ScalarBaseMult`, `CombinedMult`.
- **Dependencies:** `fp448` ops; `Point`, `Scalar`, `twistCurve`; constants from `constants.go`.
- **Integration role:** Routes scalar multiplication through twist/isogeny (`divBy4` + push/pull), exposing constant-time regular mult and non-constant-time combined mult.
- **Risks:** `CombinedMult` explicitly variable-time; `IsOnCurve` assumes internal extended-coordinate consistency (`ta*tb`, `xy=tz`).
- **Study notes:** The `/4` scalar adjustment is tied to 4-isogeny design; changing isogeny code requires revalidating this path.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/ecc/goldilocks/isogeny.go`
- **Purpose:** Implements push/pull maps between Goldilocks and twist coordinates.
- **Important symbols/configuration:** `Curve.push`, `twistCurve.push`, and reciprocal `pull` wrappers.
- **Dependencies:** `fp448` arithmetic; `Point` and `twistPoint` layouts.
- **Integration role:** Central bridge enabling twist-based scalar multiplication while keeping Goldilocks public API.
- **Risks:** Formula-level sign differences (`D=A` vs `D=-A`) are subtle; a small mistake invalidates mapping.
- **Study notes:** Variable aliasing (`a,b,c,...` sharing struct fields) is optimized but harder to audit; trace formulas carefully when reviewing.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/ecc/goldilocks/point.go`
- **Purpose:** Goldilocks point representation, encoding/decoding, equality, and group operations.
- **Important symbols/configuration:** `Point{x,y,z,ta,tb}`, `FromAffine`, `FromBytes`, `ToBytes`, `ToAffine`, `Add`, `Double`, `Neg`, `IsEqual`, `IsIdentity`.
- **Dependencies:** `fp448` field ops/inversion/sqrt; curve constants and checks.
- **Integration role:** Main point type exposed to callers and used by curve wrappers.
- **Risks:** Many methods mutate receiver (`ToAffine`, `Add`, `Double`); unexpected aliasing can cause bugs. Decode path is validity-sensitive (canonical `y`, sqrt existence, sign-bit rules).
- **Study notes:** `FromBytes` follows EdDSA-style compressed form (`y` + sign bit of `x`); `Add` uses Hisil et al. twisted Edwards formulas.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/ecc/goldilocks/scalar.go`
- **Purpose:** Scalar arithmetic modulo subgroup order using 56-byte little-endian representation.
- **Important symbols/configuration:** `ScalarSize=56`, `_N=7`, helpers `add/sub/mulWord`, reduction via `residue448`, `modOrder`, `FromBytes`, `Add/Sub/Mul/Neg/Red`, `divBy4`.
- **Dependencies:** `encoding/binary`, `math/bits`; constants `order`, `invFour`, `residue448`.
- **Integration role:** Supports all scalar math for scalar multiplication pipelines.
- **Risks:** Limb/endianness mistakes are catastrophic; reduction logic depends on tight invariants (e.g., bounded iteration in `modOrder`).
- **Study notes:** `FromBytes` performs streaming reduction for long inputs; short inputs `<56` bytes are copied directly (already below `2^440`, safely below the ~446-bit order).

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/ecc/goldilocks/twist.go`
- **Purpose:** Scalar multiplication on the twist curve (constant-time single-scalar, variable-time combined).
- **Important symbols/configuration:** `twistCurve`, signed-digit recoding (`recodeScalar`, 113 digits), `subYDiv16`, `omegaFix=7`, `omegaVar=5`, `CombinedMult`.
- **Dependencies:** `crypto/subtle`, `math/bits`, CIRCL `internal/conv`, `math` (NAF), `fp448`, local precompute types/tables.
- **Integration role:** Core execution engine used by `Curve.ScalarMult`/`ScalarBaseMult`/`CombinedMult`.
- **Risks:** `CombinedMult` uses BigInt/NAF and branching (non-constant-time); only suitable where timing leakage is acceptable (e.g., verification).
- **Study notes:** Scalar normalization (zero/even handling with conditional copies/negation) keeps recoding and ladder behavior regular.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/ecc/goldilocks/twistPoint.go`
- **Purpose:** Twist point arithmetic and precomputation-friendly coordinate forms.
- **Important symbols/configuration:** `twistPoint`, `preTwistPointAffine{addYX,subYX,dt2}`, `preTwistPointProy{...,z2}`, `Double`, `mixAdd`, `mixAddZ1`, `coreAddition`, `oddMultiples`, conditional ops `cneg/cmov`.
- **Dependencies:** `fp448`.
- **Integration role:** Supplies the low-level formulas used by both variable-base and fixed-base scalar multiplication.
- **Risks:** In-place updates and field aliasing are dense; `oddMultiples` mutates the input point object during table generation.
- **Study notes:** `coreAddition` is specialized for twisted Edwards with `A=-1`; precompute structs encode exactly what mixed-add formulas need.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/ecc/goldilocks/twistTables.go`
- **Purpose:** Static precomputed tables for fast fixed-base and combined multiplication.
- **Important symbols/configuration:** `tabFixMult [fxV][fx2w1]preTwistPointAffine`, `tabVerif [1<<(omegaFix-2)]preTwistPointAffine` (odd multiples of `phi(G)`).
- **Dependencies:** `fp448`; size constants from `twist_basemult.go` and `twist.go`.
- **Integration role:** Lookup source for `groupMLSB.Lookup` (base mult) and `CombinedMult` fixed-generator path.
- **Risks:** Data-only file with very high integrity sensitivity; manual edits are error-prone and hard to review.
- **Study notes:** Treat as generated/preverified constants; prefer regeneration tooling over hand modification.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/ecc/goldilocks/twist_basemult.go`
- **Purpose:** Fixed-base scalar multiplication on twist using MLSB-set recoding and precomputed tables.
- **Important symbols/configuration:** MLSB params `fxT=448`, `fxV=2`, `fxW=3`, `fx2w1`; `ScalarBaseMult`; adapter `groupMLSB` implementing `mlsb` group interface; table lookup via `tabFixMult`.
- **Dependencies:** `crypto/subtle`, `github.com/cloudflare/circl/math/mlsbset`, local twist point/table types.
- **Integration role:** High-performance `kG` backend called from public `Curve.ScalarBaseMult` through isogeny.
- **Risks:** Uses `panic` on unexpected `mlsb` errors/invariants; safe under expected constants but brittle if upstream API/params change.
- **Study notes:** Same scalar parity/zero normalization pattern as variable-base path; final conditional negate restores signed recoding result.

