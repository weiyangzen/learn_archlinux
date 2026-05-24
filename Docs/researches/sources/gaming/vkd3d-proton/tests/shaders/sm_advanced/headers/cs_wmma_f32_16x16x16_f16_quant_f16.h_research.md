# Research: sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wmma_f32_16x16x16_f16_quant_f16.h

Source group: `group-018397-ac17eea3ea52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_wave16.h`
- **Purpose**: Embedded precompiled DXIL blob for a compute-shader test variant that enforces/targets **wave size 16**.
- **Important symbols/config**:
  - `cs_wave_size_wave16_code_dxil[]` (raw DXIL container bytes)
  - `cs_wave_size_wave16_dxil` (`D3D12_SHADER_BYTECODE` wrapper)
  - `UNUSED_ARRAY_ATTR` macro to suppress unused warnings on GCC/Clang.
  - The `PSV0` metadata differs from other wave variants; this file’s metadata encodes the wave-size-specific profile (16).
- **Dependencies**: Requires `BYTE` and `D3D12_SHADER_BYTECODE` type definitions from D3D12/VKD3D test includes.
- **Integration role**: Included by shader-test harness code that binds this exact bytecode without runtime compilation.
- **Risks**:
  - Opaque binary artifact; hard to review behavior from source control diffs.
  - If HLSL source changes but blob is not regenerated, tests can silently drift.
- **Study notes**: Disassemble with DXIL tooling (`dxc /dumpbin`, `llvm-dis`-style DXIL paths) to verify wave-size metadata and instruction-level behavior.

---

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_wave32.h`
- **Purpose**: Same wave-size test family as above, but for **wave size 32**.
- **Important symbols/config**:
  - `cs_wave_size_wave32_code_dxil[]`
  - `cs_wave_size_wave32_dxil`
  - Same `UNUSED_ARRAY_ATTR` pattern.
  - `PSV0` metadata field values differ from wave16/wave64 and encode 32-specific constraints.
- **Dependencies**: Same D3D12 basic types/macros as other generated shader headers.
- **Integration role**: Used by test paths validating wave-size handling/translation for 32-lane waves.
- **Risks**:
  - Binary-only reviewability.
  - Regeneration/version skew across wave16/32/64 variants can invalidate comparison tests.
- **Study notes**: Compare disassembly side-by-side with wave16 and wave64 to confirm only intended metadata/ops differ.

---

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_wave64.h`
- **Purpose**: Third wave-size variant for **wave size 64** coverage.
- **Important symbols/config**:
  - `cs_wave_size_wave64_code_dxil[]`
  - `cs_wave_size_wave64_dxil`
  - `UNUSED_ARRAY_ATTR` handling.
  - `PSV0` metadata shows the 64-sized configuration counterpart.
- **Dependencies**: Same as sibling wave-size headers.
- **Integration role**: Completes 16/32/64 coverage matrix for shader-model-advanced wave behavior tests.
- **Risks**:
  - Hard-to-audit blob updates.
  - Platform/device differences may expose hidden assumptions in wave-size expectations.
- **Study notes**: Useful anchor file for vendor-specific wave behavior checks when diagnosing test failures.

---

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wmma_alloca.h`
- **Purpose**: Embedded DXIL for a WMMA-focused compute shader that appears to test **alloca/local allocation interactions** with WMMA paths.
- **Important symbols/config**:
  - `cs_wmma_alloca_code_dxil[]`
  - `cs_wmma_alloca_dxil`
  - Larger blob than wave-size files; includes `main` symbol and richer metadata sections.
- **Dependencies**: D3D12 types; test harness that dispatches advanced SM shaders.
- **Integration role**: Used by WMMA test scenarios where local storage/lifetime can affect lowering/translation correctness.
- **Risks**:
  - WMMA codegen is backend-sensitive; stale blobs can mask regressions.
  - Binary size/complexity increases debugging cost.
- **Study notes**: Prioritize extracting resource bindings and control-flow structure from disassembly when triaging WMMA regressions.

---

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wmma_copy_transpose_fp16.h`
- **Purpose**: WMMA test blob likely covering **FP16 copy/transpose** behavior before/around matrix operations.
- **Important symbols/config**:
  - `cs_wmma_copy_transpose_fp16_code_dxil[]`
  - `cs_wmma_copy_transpose_fp16_dxil`
  - Metadata indicates compute-shader entrypoint `main` with substantial IR payload.
- **Dependencies**: Same D3D12 core type requirements; WMMA-capable test path.
- **Integration role**: Validates data-layout transforms (copy/transpose) used in FP16 WMMA workflows.
- **Risks**:
  - Layout bugs are subtle and can pass compilation but fail numerically.
  - No readable source context in this header itself.
- **Study notes**: Pair this blob with expected tensor/matrix layout assertions in the corresponding C test file.

---

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wmma_element_wise.h`
- **Purpose**: WMMA-related DXIL likely testing **element-wise operations** around matrix fragments/results.
- **Important symbols/config**:
  - `cs_wmma_element_wise_code_dxil[]`
  - `cs_wmma_element_wise_dxil`
  - Very large payload, suggesting broad instruction/resource coverage.
- **Dependencies**: D3D12 shader bytecode consumer and WMMA-capable execution path.
- **Integration role**: Exercises post-/pre-WMMA scalar/vector element transforms for correctness.
- **Risks**:
  - High complexity reduces confidence from superficial diffs.
  - Potential mismatch between intended math and embedded blob if regeneration is skipped.
- **Study notes**: This is a key candidate for automated disassembly diffing in CI when toolchain changes.

---

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wmma_extract_insert.h`
- **Purpose**: WMMA test shader for **fragment/component extract/insert** semantics.
- **Important symbols/config**:
  - `cs_wmma_extract_insert_code_dxil[]`
  - `cs_wmma_extract_insert_dxil`
  - Standard generated-header structure with entrypoint + metadata chunks.
- **Dependencies**: D3D12 `BYTE`/`D3D12_SHADER_BYTECODE`; advanced shader-model test harness.
- **Integration role**: Verifies correctness of moving values into/out of WMMA fragment representations.
- **Risks**:
  - Extract/insert bugs often appear as off-by-lane/index errors and are hard to inspect from binary.
- **Study notes**: When failures occur, inspect lane indexing and resource index arithmetic in disassembly first.

---

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wmma_f32_16x16x16_f16_quant_f16.h`
- **Purpose**: WMMA DXIL blob for a mixed-precision path implied by filename: **F32 accumulation / 16x16x16 tile / F16 quantized inputs/ops**.
- **Important symbols/config**:
  - `cs_wmma_f32_16x16x16_f16_quant_f16_code_dxil[]`
  - `cs_wmma_f32_16x16x16_f16_quant_f16_dxil`
  - Naming indicates tile shape + precision contract, even though source HLSL is not present here.
- **Dependencies**: Same shader bytecode type dependencies; hardware/driver support for advanced WMMA-related ops.
- **Integration role**: Precision-sensitive coverage point for tensor-like WMMA execution and quantized FP16 handling.
- **Risks**:
  - Precision/rounding regressions can be backend-specific and non-obvious.
  - Binary-only artifact limits semantic review.
- **Study notes**: Track this file closely during compiler/backend upgrades; numeric tolerance checks in tests are especially important here.

