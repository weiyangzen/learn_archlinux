# Research: sources/virtualization-containers/containerd/vendor/gopkg.in/inf.v0/rounder.go

Source group: `group-029308-e7f21941f8a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/gopkg.in/inf.v0/LICENSE`
- **Purpose:** BSD-3-Clause-style license for vendored `gopkg.in/inf.v0` code.
- **Key terms:** Allows source/binary redistribution with or without modification, but requires retaining copyright + license text and disallows endorsement use of Google/contributor names without permission.
- **Warranty/liability posture:** Standard “AS IS” disclaimer; excludes implied warranties and damages liability.
- **Integration role:** Defines legal reuse conditions for this vendored decimal library inside containerd’s source tree.
- **Risks/compliance notes:** Binary redistributions must include the license text in docs/materials; missing attribution in downstream packaging is the main compliance risk.
- **Study note:** Treat this as a permissive license with attribution/notice obligations, not copyleft.

### `sources/virtualization-containers/containerd/vendor/gopkg.in/inf.v0/dec.go`
- **Purpose:** Core arbitrary-precision decimal type `Dec` (`unscaled big.Int` + `scale int32`) and operations (construction, compare, arithmetic, division with rounding, parsing/formatting, gob/text serialization).
- **Important symbols/config:**
  - `type Dec`, `type Scale int32`, `scaleSize=4`.
  - Constructors: `NewDec`, `NewDecBig`.
  - Arithmetic: `Add`, `Sub`, `Mul`, `Neg`, `Abs`, `Cmp`.
  - Division paths: `QuoRound`, `QuoExact`, internal `quo`, `quoRem`.
  - Scale helpers: `upscale`, `rescale`, `exp10` + `exp10cache`.
  - Parsing/printing: `String`, `SetString`, `Scan`, `Format`.
  - Encoding: `GobEncode`, `GobDecode`, `MarshalText`, `UnmarshalText`.
- **Dependencies:** Go stdlib only: `math/big`, `fmt`, `io`, `strings`.
- **Integration role:** Provides deterministic decimal math for consumers needing exact base-10 behavior (especially where binary float is unacceptable). Vendored form suggests it is an indirect dependency retained for build reproducibility.
- **Risks:**
  - No explicit divide-by-zero guard in quotient paths; underlying `math/big` operations can panic on zero divisor.
  - `GobDecode` checks only `len(buf)==0`; too-short buffers can cause slicing panic (`len < scaleSize+1`).
  - `Scale` is `int32`; extreme scale manipulations can overflow.
  - `SetString`/`Scan` accept only plain decimals (no exponent notation), which may surprise callers.
  - `rescale` with negative shift truncates via integer division (precision loss), though typical internal upscale path avoids this.
- **Study notes:**
  - Value model is `unscaled * 10^-scale`; multiple representations can be numerically equal.
  - Division behavior is intentionally explicit via `Rounder`; there is no bare `Div`.
  - `QuoExact` computes required finite decimal scale via denominator factorization (2s and 5s).

### `sources/virtualization-containers/containerd/vendor/gopkg.in/inf.v0/rounder.go`
- **Purpose:** Defines rounding strategy abstraction used by `Dec.QuoRound`/`Dec.Round`.
- **Important symbols/config:**
  - `type Rounder` (backed by internal `rounder` interface).
  - Predefined modes: `RoundDown`, `RoundUp`, `RoundFloor`, `RoundCeil`, `RoundHalfDown`, `RoundHalfUp`, `RoundHalfEven`, `RoundExact`.
  - `UseRemainder()` controls whether division remainder must be computed.
  - `roundHalf(...)` shared implementation for half-rounding variants.
  - `intSign` lookup maps sign decisions to `-1/0/+1` adjustments.
- **Dependencies:** `math/big` only.
- **Integration role:** Central policy layer that separates quotient computation from rounding semantics; enables exact-only mode (`RoundExact`) and multiple IEEE-style rounding behaviors.
- **Risks:**
  - Correctness is highly sensitive to sign/remainder normalization assumptions from `quoRem`.
  - Half-round logic is bit-length/sign based and compact but nontrivial; regression risk if modified without exhaustive tests.
  - API naming/docs mention `Quo()` in comments while implementation uses `QuoRound`/`QuoExact`, which can confuse maintainers.
- **Study notes:**
  - Base quotient is truncation toward zero; rounders then conditionally adjust by one unit in last place at target scale.
  - `RoundExact` returns `nil` when remainder is nonzero, which is a key control-flow contract for callers.

