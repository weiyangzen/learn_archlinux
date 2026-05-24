# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/shopspring/decimal/decimal-go.go

Source group: `group-034980-15a28499d235`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/shopspring/decimal/.gitignore`
- **Purpose:** Excludes repo-local/dev-environment artifacts from version control (`.git`, swap files, IntelliJ, VS Code workspace files).
- **Important symbols/config:** Patterns: `*.swp`, `.idea/`, `*.iml`, `*.code-workspace`.
- **Dependencies:** None (Git ignore syntax only).
- **Integration role:** Hygiene for the upstream `shopspring/decimal` source tree; no runtime effect in Podman tooling.
- **Risks:** None functionally; only affects contributor workflow.
- **Study notes:** Confirms this vendored subtree mirrors an upstream development repo layout.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/shopspring/decimal/CHANGELOG.md`
- **Purpose:** Version history and behavior changes across `v1.2.0`–`v1.4.0`.
- **Important symbols/config:**
  - Breaking Go version floor changes (dropped `<1.7`, later `<1.10`).
  - Added math APIs: `Ln`, improved `Pow`, `Exp`, constructors (`NewFromBigRat`, `NewFromUint64`), `Compare`.
  - Bugfixes in `Mod`, `QuoRem`, deep-copy behavior.
- **Dependencies:** References upstream PRs/issues and CI migration to GitHub Actions.
- **Integration role:** Key for auditing vendored behavior compatibility and potential regression sources.
- **Risks:** If Podman test tooling assumes older semantics (rounding/modulo/power), version drift can alter test outcomes.
- **Study notes:** Prioritize reading changes around division/modulo/rounding and serialization for cross-version reproducibility.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/shopspring/decimal/LICENSE`
- **Purpose:** Declares MIT license terms for `shopspring/decimal` and inherited MIT base (`oguzbilgic/fpd`).
- **Important symbols/config:** Permission grant + warranty disclaimer; attribution requirement.
- **Dependencies:** Legal dependency on preserving notice text in redistributions.
- **Integration role:** Enables compliant vendoring in Podman repo.
- **Risks:** Compliance risk if license text/attribution is removed from redistributed artifacts.
- **Study notes:** Dual attribution is explicit; keep both notice blocks intact.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/shopspring/decimal/README.md`
- **Purpose:** User-facing package overview, usage, constraints, and rationale vs `float64`/`big.Rat`.
- **Important symbols/config:**
  - Claims immutable `Decimal` behavior and exact fixed-point semantics.
  - Documents global options and Go requirement (`>=1.10`).
  - Calls out max scale bound (`2^31` digits after decimal).
- **Dependencies:** Links to GoDoc and alternative decimal libraries.
- **Integration role:** Canonical intent/spec guide for interpreting behavior in code.
- **Risks:** README-level guarantees may differ from edge-case runtime behavior (panic paths, performance costs).
- **Study notes:** Use as semantic contract; verify edge cases in code (`Pow`, rounding, serialization, concurrency).

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/shopspring/decimal/const.go`
- **Purpose:** Holds high-precision `ln(10)` constant and precision-adaptive lookup logic for logarithm computation.
- **Important symbols/config:**
  - `strLn10`: very long decimal literal.
  - `constApproximation{exact, approximations}`.
  - `newConstApproximation()` precomputes truncated approximations at doubling precisions.
  - `withPrecision(int32)` chooses smallest adequate approximation, else falls back to `exact`.
- **Dependencies:** `strings`, plus `Decimal` constructors (`RequireFromString`).
- **Integration role:** Supports `Decimal.Ln()` reduction step (`ln(10^k) = k*ln(10)`) with precision/performance balance.
- **Risks:** Precision-selection math is nontrivial; wrong index logic would bias logarithm results.
- **Study notes:** The indexing logic effectively approximates `O(log2(precision))` selection.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/shopspring/decimal/decimal-go.go`
- **Purpose:** Internal multiprecision decimal digit engine (ported from Go runtime formatting logic) used during float-to-decimal conversion and rounding.
- **Important symbols/config:**
  - Internal `type decimal` with fixed digit buffer `[800]byte`, point index `dp`, truncation flag.
  - Binary shift ops: `leftShift`, `rightShift`, `Shift`.
  - Rounding controls: `Round`, `RoundUp/Down`, `RoundedInteger`, `shouldRoundUp`.
  - `leftcheats` table optimizes left-shift digit growth estimation.
- **Dependencies:** No external packages in file; used by higher-level constructors.
- **Integration role:** Critical conversion primitive behind `NewFromFloat` path in `decimal.go`.
- **Risks:** Fixed-size 800-digit buffer can set `trunc` when exceeded; behavior is deliberate but can affect extreme precision conversions.
- **Study notes:** This is not the public `Decimal` type; it is a conversion helper focused on binary-float exactness boundaries.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/shopspring/decimal/decimal.go`
- **Purpose:** Core library implementation of immutable fixed-point `Decimal`, arithmetic, transcendental functions, rounding modes, conversions, and SQL/JSON/XML/Binary interfaces.
- **Important symbols/config:**
  - Global mutable knobs: `DivisionPrecision`, `PowPrecisionNegativeExponent`, `MarshalJSONWithoutQuotes`, `ExpMaxIterations`.
  - Core type: `Decimal{ value *big.Int, exp int32 }` representing `value * 10^exp`.
  - Constructors/parsers: `NewFromString`, `NewFromFloat*`, `NewFromBigInt/BigRat`, formatted parsing.
  - Arithmetic/comparison: `Add/Sub/Mul/Div/DivRound/QuoRem/Mod`, `Cmp/Equal/...`.
  - Advanced math: `Pow*`, `ExpTaylor`, `ExpHullAbrham`, `Ln`, trig (`Sin/Cos/Tan/Atan`).
  - Serialization/DB: `Marshal/Unmarshal JSON/Binary/Text`, `Scan/Value`, `NullDecimal`.
- **Dependencies:** Heavy use of `math/big`, `math`, `database/sql/driver`, `encoding/binary`, `regexp`, `strconv`, `strings`, `fmt`.
- **Integration role:** Main vendored precision-decimal dependency likely used by test/tool components needing deterministic non-float math and DB/JSON interoperability.
- **Risks:**
  - Multiple panic paths (division by zero, invalid float inputs, exponent overflow, unsupported `RoundCash` interval).
  - Global config variables are package-level mutable state (test interference/data races if changed concurrently).
  - `factorials` cache is global and mutated without synchronization in `ExpTaylor` (concurrency risk).
  - Some transcendental/trig code is approximation-heavy and converts constants via `float`, limiting true arbitrary precision and increasing allocation/CPU cost.
- **Study notes:** For reliability-focused usage, prefer basic fixed-point ops + explicit rounding; treat transcendental and global settings as controlled/isolated features.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/shopspring/decimal/rounding.go`
- **Purpose:** Implements shortest-roundtrip decimal digit reduction for float conversion (ported from Go’s formatting internals).
- **Important symbols/config:**
  - `floatInfo` metadata (`mantbits`, `expbits`, `bias`) with presets for `float32`/`float64`.
  - `roundShortest(...)` computes upper/lower floating-point bounds and rounds internal decimal digits to minimal reconstructible representation.
- **Dependencies:** Uses internal helper type/functions from `decimal-go.go` (`decimal`, `Round*`, `Shift`).
- **Integration role:** Used by `newFromFloat` conversion path to avoid excess digits while preserving round-trip correctness.
- **Risks:** Subtle correctness-critical algorithm; modifications can break exact float parsing/printing invariants.
- **Study notes:** Treat as low-level numeric core; regression testing around boundary mantissa/exponent cases is essential.

