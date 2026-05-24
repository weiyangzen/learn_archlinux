# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/moremath/moremath.go

Source group: `group-034013-54447bd3183c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/moremath/moremath.go`

### Purpose
Implements WebAssembly-compatible floating-point helpers for wazero, mainly to enforce Wasm NaN propagation and edge-case behavior (`min`, `max`, `nearest`, `ceil`, `floor`, `trunc`) instead of relying on host `math` defaults.

### Important symbols / configuration
- NaN bit constants:
  - `F32CanonicalNaNBits`, `F64CanonicalNaNBits`
  - `F32CanonicalNaNBitsMask`, `F64CanonicalNaNBitsMask`
  - payload/exponent helpers: `F32ArithmeticNaNPayloadMSB`, `F64ArithmeticNaNPayloadMSB`, `F32ExponentMask`, `F64ExponentMask`
  - example arithmetic NaNs: `F32ArithmeticNaNBits`, `F64ArithmeticNaNBits`
- Wasm-compatible ops:
  - Binary: `WasmCompatMin64/32`, `WasmCompatMax64/32`
  - Unary rounding family: `WasmCompatNearestF32/F64`, `WasmCompatCeilF32/F64`, `WasmCompatFloorF32/F64`, `WasmCompatTruncF32/F64`
- NaN handling internals:
  - `returnF32UniOp`, `returnF64UniOp` for unary result normalization
  - `returnF32NaNBinOp`, `returnF64NaNBinOp` for binary NaN selection/normalization
  - local NaN checks: `f32IsNaN`, `f64IsNaN` (`v != v`)

### Dependencies
- Only Go stdlib `math`.
- Uses `math.Float{32,64}bits/frombits` for exact payload-preserving NaN rewriting.

### Integration role
- Vendorized under wazero internals; likely called by Wasm numeric instruction implementations to make runtime behavior deterministic across CPU/OS and aligned with Wasm spec/reference interpreter behavior.
- Especially important for cross-platform correctness and spec tests around NaN payload/canonicalization and signed-zero cases.

### Risks / edge cases
- `WasmCompatNearest*` uses custom tie-breaking logic with a TODO referencing possible algorithm reconsideration; potential future behavioral drift vs evolving upstream expectations.
- Equality checks on float distances (`distToCeil == distToFloor`) are deliberate for midpoint detection but sensitive by design.
- NaN payload policy chooses first NaN operand in binary ops (`x` preferred if NaN), which is spec-compatible here but easy to break if refactored casually.
- Signed zero handling in min/max is explicit and critical (`-0` vs `+0`); regressions are subtle and high-impact for conformance.

### Study notes
- This file is a conformance shim, not a performance/math utility.
- Core pattern: compute via `math.*`, then post-process NaN/zero semantics to Wasm rules.
- If auditing behavior, prioritize:
  - NaN propagation paths in `returnF*UniOp` and `returnF*NaNBinOp`
  - midpoint rounding behavior in `WasmCompatNearest*`
  - `min/max` handling of infinities and signed zero.

