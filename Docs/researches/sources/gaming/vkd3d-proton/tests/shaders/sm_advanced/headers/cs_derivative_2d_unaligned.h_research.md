# Research: sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_derivative_2d_unaligned.h

Source group: `group-018395-22ee6c76d856`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_derivative_1d.h`
- **Purpose:** Embeds precompiled DXIL for the 1D compute-derivative advanced shader test.
- **Key symbols/config:** `cs_derivative_1d_code_dxil[]`, `cs_derivative_1d_dxil`; GCC-only `UNUSED_ARRAY_ATTR` wrapper prevents unused warnings.
- **Dependencies:** Requires `BYTE` and `D3D12_SHADER_BYTECODE` types from D3D12/vkd3d headers.
- **Integration role:** Included by test code to run deterministic shader-bytecode validation without runtime compilation.
- **Risks/study notes:** Opaque blob is hard to review; behavioral changes must be done in shader source and regenerated, not hand-edited.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_derivative_2d_aligned.h`
- **Purpose:** Precompiled DXIL for 2D derivative path with aligned execution assumptions.
- **Key symbols/config:** `cs_derivative_2d_aligned_code_dxil[]`, `cs_derivative_2d_aligned_dxil`, same unused-attribute pattern.
- **Dependencies:** Same D3D12 bytecode typing and compiler-attribute macro logic.
- **Integration role:** Lets tests explicitly pick the aligned 2D derivative variant.
- **Risks/study notes:** Easy for aligned/unaligned variants to drift; keep regeneration workflow disciplined.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_derivative_2d_unaligned.h`
- **Purpose:** Precompiled DXIL for 2D derivative path under unaligned conditions.
- **Key symbols/config:** `cs_derivative_2d_unaligned_code_dxil[]`, `cs_derivative_2d_unaligned_dxil`.
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`, GCC attribute guard.
- **Integration role:** Counterpart to aligned shader; used to validate correctness when quad/dispatch alignment differs.
- **Risks/study notes:** Naming carries semantic meaning; accidental file mix-ups can invalidate test intent.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_dynamic_texture_offset.h`
- **Purpose:** Embeds DXIL for dynamic texture-offset behavior in compute shaders.
- **Key symbols/config:** `cs_dynamic_texture_offset_code_dxil[]`, `cs_dynamic_texture_offset_dxil`.
- **Dependencies:** Standard D3D12 bytecode struct + compiler attribute handling.
- **Integration role:** Exercises descriptor/sample addressing paths that depend on dynamic offset math.
- **Risks/study notes:** Offset-related bugs are subtle; if failures appear, disassemble DXIL and verify resource index math.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_integer_sampling.h`
- **Purpose:** Precompiled compute shader covering integer sampling semantics.
- **Key symbols/config:** `cs_integer_sampling_code_dxil[]`, `cs_integer_sampling_dxil`.
- **Dependencies:** Same D3D12 type dependencies and unused-array macro.
- **Integration role:** Provides a fixed binary for integer sampling conformance in advanced shader-model tests.
- **Risks/study notes:** Integer sampling behavior can differ across backends; keep this blob aligned with authoritative shader source.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_multisample_uav.h`
- **Purpose:** Embedded DXIL for multisample UAV-related compute behavior.
- **Key symbols/config:** `cs_multisample_uav_code_dxil[]`, `cs_multisample_uav_dxil`.
- **Dependencies:** `BYTE` array + `D3D12_SHADER_BYTECODE` wrapper.
- **Integration role:** Validates advanced UAV/multisample feature handling in vkd3d-proton shader tests.
- **Risks/study notes:** Multisample/UAV interactions are backend-sensitive; stale blobs can mask or create false regressions.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_pack_s16_s8_clamp.h`
- **Purpose:** Precompiled shader for signed 16-bit to signed 8-bit packing with clamp semantics.
- **Key symbols/config:** `cs_pack_s16_s8_clamp_code_dxil[]`, `cs_pack_s16_s8_clamp_dxil`.
- **Dependencies:** Standard bytecode embedding pattern.
- **Integration role:** One matrix entry in pack/clamp correctness coverage.
- **Risks/study notes:** Signedness/clamp edge cases are easy to regress; keep variant naming and test mapping explicit.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_pack_s16_u8_clamp.h`
- **Purpose:** Precompiled shader for signed 16-bit to unsigned 8-bit packing with clamp.
- **Key symbols/config:** `cs_pack_s16_u8_clamp_code_dxil[]`, `cs_pack_s16_u8_clamp_dxil`.
- **Dependencies:** Same shared D3D12 bytecode infrastructure.
- **Integration role:** Covers mixed signed→unsigned pack/clamp behavior.
- **Risks/study notes:** Wrong variant selection gives plausible but incorrect results; keep call sites explicit.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_pack_s32_s8_clamp.h`
- **Purpose:** Precompiled signed 32-bit to signed 8-bit pack/clamp shader.
- **Key symbols/config:** `cs_pack_s32_s8_clamp_code_dxil[]`, `cs_pack_s32_s8_clamp_dxil`.
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`, unused attribute macro.
- **Integration role:** Extends pack/clamp coverage to 32-bit source path.
- **Risks/study notes:** 32-bit clamp boundaries are critical; regenerate blob when shader logic or expected saturation rules change.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_pack_s32_u8_clamp.h`
- **Purpose:** Precompiled signed 32-bit to unsigned 8-bit pack/clamp shader variant.
- **Key symbols/config:** `cs_pack_s32_u8_clamp_code_dxil[]`, `cs_pack_s32_u8_clamp_dxil`.
- **Dependencies:** Same embedding scaffolding.
- **Integration role:** Completes signed32→unsigned8 clamp test path.
- **Risks/study notes:** Signed-to-unsigned saturation is a common backend mismatch point.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_pack_u16_u8.h`
- **Purpose:** Precompiled unsigned 16-bit to unsigned 8-bit packing shader.
- **Key symbols/config:** `cs_pack_u16_u8_code_dxil[]`, `cs_pack_u16_u8_dxil`.
- **Dependencies:** Standard D3D12 bytecode wrapper types/macros.
- **Integration role:** Verifies unsigned narrowing and packing behavior.
- **Risks/study notes:** Unsigned-only variants can hide signed-path bugs; keep test matrix complete.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_pack_u32_u8.h`
- **Purpose:** Precompiled unsigned 32-bit to unsigned 8-bit packing shader.
- **Key symbols/config:** `cs_pack_u32_u8_code_dxil[]`, `cs_pack_u32_u8_dxil`.
- **Dependencies:** Same as all embedded DXIL headers.
- **Integration role:** 32-bit unsigned narrowing coverage in pack tests.
- **Risks/study notes:** Large-value truncation/saturation behavior should be verified against source-level intent when regenerating.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_packed_dot2add.h`
- **Purpose:** Precompiled packed arithmetic shader for dot2-add style operations.
- **Key symbols/config:** `cs_packed_dot2add_code_dxil[]`, `cs_packed_dot2add_dxil`.
- **Dependencies:** D3D12 bytecode types + GCC unused guard macro.
- **Integration role:** Tests packed-dot instruction lowering and numeric behavior.
- **Risks/study notes:** Packed arithmetic is instruction-selection sensitive; disassembly is useful when diagnosing backend differences.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_packed_i8dot.h`
- **Purpose:** Embedded DXIL for signed 8-bit packed dot product path.
- **Key symbols/config:** `cs_packed_i8dot_code_dxil[]`, `cs_packed_i8dot_dxil`.
- **Dependencies:** Shared bytecode embedding definitions.
- **Integration role:** Validates i8 dot-product semantics in advanced SM tests.
- **Risks/study notes:** Signed i8 accumulation/extension rules can diverge across implementations; keep this binary synced with source shader.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_packed_u8dot.h`
- **Purpose:** Embedded DXIL for unsigned 8-bit packed dot product path.
- **Key symbols/config:** `cs_packed_u8dot_code_dxil[]`, `cs_packed_u8dot_dxil`.
- **Dependencies:** Standard embedding pattern (`BYTE` + `D3D12_SHADER_BYTECODE`).
- **Integration role:** Complements i8dot variant for unsigned packed-dot coverage.
- **Risks/study notes:** Signed/unsigned confusion is a primary regression risk; variant pairing should remain explicit in test code.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_quad_swap_2d_sm60.h`
- **Purpose:** Precompiled quad-swap 2D shader targeting SM 6.0 feature level.
- **Key symbols/config:** `cs_quad_swap_2d_sm60_code_dxil[]`, `cs_quad_swap_2d_sm60_dxil`.
- **Dependencies:** D3D12 bytecode struct and compile-guard macro.
- **Integration role:** Baseline shader-model-specific coverage for quad operations.
- **Risks/study notes:** SM-version-specific paths can diverge; keep SM60 and SM66 outputs generated from clearly versioned shader sources.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_quad_swap_2d_sm66.h`
- **Purpose:** Precompiled quad-swap 2D shader for SM 6.6 path.
- **Key symbols/config:** `cs_quad_swap_2d_sm66_code_dxil[]`, `cs_quad_swap_2d_sm66_dxil`.
- **Dependencies:** Same D3D12 embedding pattern.
- **Integration role:** Validates newer shader-model behavior against SM60 baseline.
- **Risks/study notes:** Feature availability/semantics differences between SM60 and SM66 make accidental cross-use high risk.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_quad_swap_2d_unaligned.h`
- **Purpose:** Precompiled unaligned-dispatch variant for 2D quad-swap tests.
- **Key symbols/config:** `cs_quad_swap_2d_unaligned_code_dxil[]`, `cs_quad_swap_2d_unaligned_dxil`.
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`, `UNUSED_ARRAY_ATTR`.
- **Integration role:** Ensures quad-swap behavior remains correct when thread layout is not neatly aligned.
- **Risks/study notes:** Unaligned variants are especially sensitive to lane mapping assumptions; keep dedicated coverage and avoid reusing aligned blobs.

