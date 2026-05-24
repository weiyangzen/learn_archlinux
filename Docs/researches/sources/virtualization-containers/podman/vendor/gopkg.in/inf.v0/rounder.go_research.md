# Research: sources/virtualization-containers/podman/vendor/gopkg.in/inf.v0/rounder.go

Source group: `group-036032-d0ffcfbe5f56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/gopkg.in/inf.v0/LICENSE`
- **Purpose:** Defines redistribution terms for vendored `gopkg.in/inf.v0` under a BSD-3-Clause-style license.
- **Important terms/configuration:** Requires retaining copyright + disclaimer in source/binary redistributions; includes non-endorsement clause for Google/contributors; provides full warranty/liability disclaimer.
- **Dependencies:** None (legal artifact).
- **Integration role:** Governs legal use/distribution of this vendored decimal library within Podman’s source and binaries.
- **Risks:** Compliance risk if notices/disclaimer are dropped in downstream packaging or documentation.
- **Study notes:** Treat as third-party license metadata; ensure release processes preserve attribution text.

## `sources/virtualization-containers/podman/vendor/gopkg.in/inf.v0/dec.go`
- **Purpose:** Core arbitrary-precision decimal implementation (`Dec`) using `big.Int` unscaled value + decimal `Scale` exponent model.
- **Important symbols/configuration:** `type Dec`, `type Scale int32`, constructors `NewDec`/`NewDecBig`, arithmetic (`Add`, `Sub`, `Mul`, `Neg`, `Abs`, `Cmp`), division/rounding entrypoints (`QuoRound`, `QuoExact`, internal `quoRem`), parsing/formatting (`SetString`, `String`, `Format`, `Scan`), serialization (`GobEncode`/`GobDecode`, `MarshalText`/`UnmarshalText`), caches (`exp10cache`).
- **Dependencies:** Standard library `math/big`, `fmt`, `io`, `strings`.
- **Integration role:** Provides exact decimal math primitives for vendored consumers that need base-10 precision and explicit rounding behavior (no float conversion path).
- **Risks:** No explicit divide-by-zero guards in quotient paths (can panic via `big.Int` operations); `GobDecode` length validation is minimal and malformed short buffers may panic; mutable exposure via `UnscaledBig()` allows external mutation; `Scale` is `int32` (possible overflow/wrap in extreme operations); comments already note potential performance overhead from deep copying.
- **Study notes:** Key design is “no implicit context”; scale handling drives correctness. Trace `quo -> quoRem -> Rounder` for division semantics and `upscale/rescale` for alignment behavior.

## `sources/virtualization-containers/podman/vendor/gopkg.in/inf.v0/rounder.go`
- **Purpose:** Defines pluggable rounding strategies used by `Dec.QuoRound`/`Dec.Round`.
- **Important symbols/configuration:** `type Rounder` (interface wrapper), built-ins `RoundDown`, `RoundUp`, `RoundFloor`, `RoundCeil`, `RoundHalfDown`, `RoundHalfUp`, `RoundHalfEven`, `RoundExact`; `UseRemainder()` controls whether quotient remainder is required; `roundHalf` helper encapsulates tie-breaking.
- **Dependencies:** Standard library `math/big`; tightly coupled to `Dec` and quotient remainder contract from `dec.go`.
- **Integration role:** Separates arithmetic from policy, letting callers choose deterministic decimal rounding mode per operation.
- **Risks:** Correctness is sensitive to sign/remainder normalization assumptions from `quoRem`; behavior can be non-obvious for negative values without tests; `RoundExact` returns `nil` on inexact results and callers must handle that path.
- **Study notes:** Verify understanding by mapping each mode to IEEE/decimal rounding intent and testing positive/negative tie cases (`±x.5`) against `RoundHalf*` implementations.

