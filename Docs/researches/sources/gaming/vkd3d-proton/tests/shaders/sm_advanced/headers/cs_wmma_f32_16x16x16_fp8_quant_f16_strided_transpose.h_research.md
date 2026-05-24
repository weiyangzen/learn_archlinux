# Research: sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wmma_f32_16x16x16_fp8_quant_f16_strided_transpose.h

Source group: `group-018398-d0ab10d3c665`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `cs_wmma_f32_16x16x16_f16_quant_f16_at.h`
- **Purpose**: Embeds precompiled DXIL for a compute-shader WMMA test path (`f32` accumulate, `16x16x16`, `f16` data with `f16` quantization), variant suffix `at`.
- **Important symbols/config**:  
  - `cs_wmma_f32_16x16x16_f16_quant_f16_at_code_dxil[]` (raw bytecode blob)  
  - `cs_wmma_f32_16x16x16_f16_quant_f16_at_dxil` (`D3D12_SHADER_BYTECODE` wrapper)  
  - `UNUSED_ARRAY_ATTR` macro for GCC warning suppression.
- **Dependencies**: Requires `BYTE`, `D3D12_SHADER_BYTECODE` (D3D12 headers/types) and whatever test harness consumes these symbols.
- **Integration role**: Header-only shader artifact consumed by advanced shader-model tests; avoids runtime compilation and pins exact shader binary.
- **Risks**: Opaque binary; source behavior isn’t inspectable here. Any compiler/toolchain regeneration can silently change hashes/behavior.
- **Study notes**: DXBC container markers (`DXBC`, `SFI0`, `ISG1`, `OSG1`, `PSV0`, `HASH`, `DXIL`) and entrypoint string `main` are visible; functional semantics are not.

## `cs_wmma_f32_16x16x16_f16_quant_f16_bt.h`
- **Purpose**: Same test family as above, `bt` variant.
- **Important symbols/config**: `..._bt_code_dxil[]`, `..._bt_dxil`, `UNUSED_ARRAY_ATTR`.
- **Dependencies**: Same D3D12 type dependencies.
- **Integration role**: Provides a distinct compiled kernel variant (different hash/blob) for matrix/layout permutation coverage.
- **Risks**: Variant meaning (`bt`) is inferred from naming only; actual algorithmic delta is hidden in bytecode.
- **Study notes**: Container/chunk structure matches other WMMA headers; blob identity differs by hash.

## `cs_wmma_f32_16x16x16_f16_quant_f16_ct.h`
- **Purpose**: `ct` variant of the same WMMA `f16_quant_f16` compute shader.
- **Important symbols/config**: `..._ct_code_dxil[]`, `..._ct_dxil`.
- **Dependencies**: D3D12 bytecode types + test harness includes.
- **Integration role**: Expands coverage for another operand/transpose/layout mode.
- **Risks**: Cannot verify numerical path or resource binding from this header alone.
- **Study notes**: Same container layout, separate hash, entrypoint `main`.

## `cs_wmma_f32_16x16x16_f16_quant_f16_ot.h`
- **Purpose**: `ot` variant in the same `f16_quant_f16` WMMA test set.
- **Important symbols/config**: `..._ot_code_dxil[]`, `..._ot_dxil`.
- **Dependencies**: Same as sibling headers.
- **Integration role**: Additional binary variant likely paired with test parameterization for orientation/transpose cases.
- **Risks**: High maintenance friction if one variant is regenerated and peers are not.
- **Study notes**: Structurally identical wrapper pattern; only blob contents/hash differ.

## `cs_wmma_f32_16x16x16_f16_quant_fp8.h`
- **Purpose**: WMMA compute shader using `f16` path with `fp8` quantization.
- **Important symbols/config**: `..._quant_fp8_code_dxil[]`, `..._quant_fp8_dxil`.
- **Dependencies**: D3D12 types and compile-time inclusion by tests.
- **Integration role**: Covers mixed-precision quantized input format path (`fp8`) for the same tile/accumulator family.
- **Risks**: Blob is notably different shape/size from some siblings; easy to mismatch expectations if test metadata is wrong.
- **Study notes**: Still a `main` DXIL blob, but binary footprint/chunk internals differ from `quant_f16` variants.

## `cs_wmma_f32_16x16x16_fp8.h`
- **Purpose**: Non-quant-suffixed `fp8` WMMA kernel variant (`f32` accumulate, `16x16x16`).
- **Important symbols/config**: `..._fp8_code_dxil[]`, `..._fp8_dxil`.
- **Dependencies**: Same D3D12 definitions.
- **Integration role**: Baseline fp8 path used for comparison against quantized fp8 variants.
- **Risks**: Naming similarity with quantized variants can cause wrong artifact selection in harness wiring.
- **Study notes**: Same header pattern; distinct hash and blob size identify it as a separate compiled kernel.

## `cs_wmma_f32_16x16x16_fp8_quant_f16.h`
- **Purpose**: WMMA fp8 kernel with `f16` quantization metadata/path.
- **Important symbols/config**: `..._fp8_quant_f16_code_dxil[]`, `..._fp8_quant_f16_dxil`.
- **Dependencies**: D3D12 bytecode wrapper type.
- **Integration role**: Mixed fp8 + f16-quant case for advanced precision/layout validation.
- **Risks**: Behavior is binary-only; precision/rounding assumptions must be validated by external test outputs.
- **Study notes**: Similar outer structure to fp8/f16 family; only compiled payload differs.

## `cs_wmma_f32_16x16x16_fp8_quant_f16_strided.h`
- **Purpose**: Strided-memory variant of `fp8_quant_f16`.
- **Important symbols/config**: `..._strided_code_dxil[]`, `..._strided_dxil`.
- **Dependencies**: Same.
- **Integration role**: Exercises non-contiguous memory addressing path in WMMA tests.
- **Risks**: Stride logic bugs are difficult to inspect from blob; regressions may appear only on specific drivers/hardware.
- **Study notes**: Treat as separate kernel, not a runtime flag on base shader.

## `cs_wmma_f32_16x16x16_fp8_quant_f16_strided_transpose.h`
- **Purpose**: Strided + transpose variant of `fp8_quant_f16`.
- **Important symbols/config**: `..._strided_transpose_code_dxil[]`, `..._strided_transpose_dxil`.
- **Dependencies**: Same D3D12 compile-time types.
- **Integration role**: Adds combined memory-layout stress case (stride + transpose) for correctness coverage.
- **Risks**: Highest combinational complexity among related variants; easy to miss mismatch between expected layout and selected blob.
- **Study notes**: Naming indicates composition of behaviors; internals remain opaque.

## `cs_wmma_f32_16x16x16_fp8_quant_f32.h`
- **Purpose**: WMMA fp8 path with `f32` quantization-related variant.
- **Important symbols/config**: `..._fp8_quant_f32_code_dxil[]`, `..._fp8_quant_f32_dxil`.
- **Dependencies**: D3D12 type definitions.
- **Integration role**: Provides alternative quant precision mode (`f32`) to compare against `fp8_quant_f16`.
- **Risks**: Similar naming across quant modes can cause accidental cross-linking in tests.
- **Study notes**: Same embedding pattern as all files in this set; distinction is entirely in blob identity and symbol names.

