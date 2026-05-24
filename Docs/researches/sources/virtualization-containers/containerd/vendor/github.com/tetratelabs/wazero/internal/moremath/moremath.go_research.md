# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/moremath/moremath.go

Source group: `group-029008-9eeaf69c4489`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/moremath/moremath.go`

**Purpose**
- Implements WebAssembly-compatible floating-point helpers for `wazero`, especially where Go `math` behavior differs from Wasm requirements.
- Central focus is NaN propagation/canonicalization and signed-zero/tie-breaking semantics for min/max/rounding-like ops.

**Important symbols and configuration**
- NaN bit constants:
  - `F32CanonicalNaNBits`, `F64CanonicalNaNBits`
  - Masks: `F32CanonicalNaNBitsMask`, `F64CanonicalNaNBitsMask`
  - Payload/exp helpers: `F32ArithmeticNaNPayloadMSB`, `F64ArithmeticNaNPayloadMSB`, `F32ExponentMask`, `F64ExponentMask`
  - Example arithmetic NaNs: `F32ArithmeticNaNBits`, `F64ArithmeticNaNBits`
- Wasm-compatible ops:
  - Binary: `WasmCompatMin32/64`, `WasmCompatMax32/64`
  - Unary rounding family: `WasmCompatNearestF32/F64`, `WasmCompatCeil*`, `WasmCompatFloor*`, `WasmCompatTrunc*`
- NaN plumbing helpers:
  - `returnF32UniOp`, `returnF64UniOp` for unary result normalization
  - `returnF32NaNBinOp`, `returnF64NaNBinOp` for binary NaN propagation
  - Local NaN checks via `v != v` (`f32IsNaN`, `f64IsNaN`)

**Dependencies**
- Only standard library `math`.
- No external runtime state; behavior is pure/functional per call.

**Integration role**
- Shared numeric correctness layer under `internal/moremath` for Wasm execution paths.
- Ensures deterministic cross-architecture behavior (not relying on host FP quirks), matching Wasm spec expectations for NaN/sign handling.

**Risks / edge cases**
- `WasmCompatNearestF32/F64` has explicit TODO referencing possible algorithm reconsideration; tie logic (`ceil/2`, even check) is subtle and high-risk for regressions.
- Equality checks on floating distances (`distToCeil == distToFloor`) depend on exact representability; usually intentional for half-way cases but worth targeted tests.
- Comment typos (`returnF32UniOp` named in 64-bit comment, and `returnF64NaNBinOp` in 32-bit comment) can mislead maintenance, though code behavior is clear.
- Constants are spec-sensitive; any Wasm spec evolution may require updates.

**Study notes**
- Read this file alongside Wasm NaN propagation rules and wazero tests for min/max/nearest to confirm behavioral guarantees.
- When auditing call sites, verify all Wasm float instructions use these wrappers instead of raw `math.*` where NaN/sign-zero semantics matter.

