# Research: sources/gaming/vkd3d-proton/tests/shaders/shaders/ps_immediate_constant_buffer.ps_5_0.ps_6_0.hlsl

Source group: `group-018391-0a73650ca2bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cs_msad.cs_5_0.cs_6_0.hlsl`
- **Purpose:** Minimal compute-shader test for `msad4` intrinsic behavior and codegen parity across SM5.0/SM6.0.
- **Important symbols/config:** `StructuredBuffer<uint4> Inputs`, `RWStructuredBuffer<uint4> Outputs`, `[numthreads(1,1,1)]`, `SV_DispatchThreadID`.
- **Dependencies:** Relies on HLSL `msad4` builtin and typed buffer load/store support.
- **Integration role:** Likely used by shader-test harness to validate translation/execution of integer SIMD-style intrinsic output packing.
- **Risks:** Assumes dispatch size matches buffer length; no bounds guard on `thr`.
- **Study notes:** `msad4(Inputs[thr].x, Inputs[thr].yz, Inputs[thr].wwww)` intentionally mixes scalar/swizzle forms, useful for checking operand lowering and swizzle correctness.

### `cs_root_constant_indexing.cs_5_0.cs_6_0.hlsl`
- **Purpose:** Tests indexing into constant-buffer arrays with runtime group ID.
- **Important symbols/config:** `cbuffer data_t : register(b0) { uint4 in_data[12]; }`, `RWStructuredBuffer<uint> out_data : register(u0)`, uses `SV_GROUPID` (not thread ID).
- **Dependencies:** Constant-buffer binding at `b0`, UAV binding at `u0`, dispatch/group dimensions chosen by harness.
- **Integration role:** Exercises root-constant/cbuffer indexing path and mapping of `SV_GROUPID.x` to array/UAV index.
- **Risks:** No bounds checks; correctness depends on dispatching at most 12 groups on X and matching UAV length.
- **Study notes:** Reads `.x` lane only; keeps expected output simple for harness comparisons.

### `ps_derivative_hoisting.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Pixel-shader stress test for derivative legality/hoisting in presence of varying control flow and masked lanes.
- **Important symbols/config:** `quad_values`, `values[4]` cbuffer; `RWStructuredBuffer<float4> RWBuf`; derivatives `ddx_fine`, `ddy_fine`, `ddx_coarse`, `ddy_coarse`; per-lane `coord` from `SV_Position`.
- **Dependencies:** Requires pixel stage with UAV writes, derivative ops support, and quad-based execution semantics.
- **Integration role:** Verifies compiler/backend keeps derivative ops valid across control-flow transforms and does not write from discarded/masked lanes.
- **Risks:** Behavior depends on quad formation and rasterization details; early `return` must correctly suppress UAV writes.
- **Study notes:** Comments indicate explicit intent to test hoisting conditions (`OpVariable` mention) and static-indexed constant derivative path (`values[0]`).

### `ps_immediate_constant_buffer.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Tests immediate/static constant arrays (int/uint/float) and dynamic indexing by global `index`.
- **Important symbols/config:** Global `uint index`; `static const` arrays with special bit patterns (`0x7f800000`, `0xff800000`, `0x7fc00000`).
- **Dependencies:** Correct constant folding/materialization and integer/bit-pattern to float conversion in return packing.
- **Integration role:** Validates constant-buffer/immediate-constant emission and cross-type conversion consistency between shader models.
- **Risks:** Out-of-range `index` is undefined; harness must constrain index to `[0,5]`.
- **Study notes:** Includes INF/NaN encodings in `uint_array`, useful for checking exact bit preservation through float conversion channel.

### `ps_varying_mixed.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Pixel-shader test for mixed interpolation qualifiers and type handling.
- **Important symbols/config:** `nointerpolation uint a : A`, `nointerpolation float b : B`, returns `float2(float(vin.a), vin.b)`.
- **Dependencies:** Requires matching vertex output semantics/types and correct flat interpolation behavior.
- **Integration role:** Paired with `vs_varying_mixed` to validate varyings transport and nointerpolation semantics across stages.
- **Risks:** Type conversion `uint -> float` can hide large-integer precision effects, though likely intentional for test simplicity.
- **Study notes:** Minimal body isolates linkage/interpolation rather than arithmetic complexity.

### `vs_derivative_hoisting.vs_5_0.vs_6_0.hlsl`
- **Purpose:** Fullscreen-triangle-style vertex shader feeding UV/position inputs for derivative-focused pixel test.
- **Important symbols/config:** `SV_VertexID` branch emits 3 clip-space positions; `uv = pos.xy * float2(10, 15)`.
- **Dependencies:** Standard VS pipeline and rasterization to form quads in PS stage.
- **Integration role:** Upstream producer for `ps_derivative_hoisting`; creates spatially varying UVs so derivatives are non-zero and predictable.
- **Risks:** None major; assumes draw uses 3 vertices with IDs 0..2.
- **Study notes:** Uses oversized triangle coordinates (`+3`) to cover full render target with one triangle.

### `vs_varying_mixed.vs_5_0.vs_6_0.hlsl`
- **Purpose:** Vertex-side source for mixed-varying interpolation test.
- **Important symbols/config:** `cbuffer cbuf : register(b0) { uint a; uint b; }`; outputs `nointerpolation` `a` and `b` as `a+vid`, `b+vid`; custom clip-space triangle positions.
- **Dependencies:** Bound cbuffer at `b0`; semantic linkage with `ps_varying_mixed` (`A`, `B`, `SV_Position`).
- **Integration role:** Validates stage interface packing, flat interpolation, and integer/float varying transport.
- **Risks:** `b` stored as `uint` in cbuffer but emitted to `float` varying (`vout.b = b + vid`), so large values may lose precision when interpreted as float.
- **Study notes:** Geometry differs from derivative VS but still forms a full-coverage triangle pattern for simple raster behavior.

