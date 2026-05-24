# Research: sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wmma_fp32_fp8_special_conversions.h

Source group: `group-018399-e0b0cc555969`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cs_wmma_fp16_fp8_conversions.h`
- **Purpose:** Embedded DXIL for a WMMA test shader focused on FP16↔FP8 conversion behavior.
- **Important symbols/config:**  
  - `cs_wmma_fp16_fp8_conversions_code_dxil[]` (raw DXIL container bytes)  
  - `cs_wmma_fp16_fp8_conversions_dxil` (`D3D12_SHADER_BYTECODE` view)  
  - `UNUSED_ARRAY_ATTR` macro gate for `__GNUC__`
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`, and the test harness that consumes these bytecode objects.
- **Integration role:** Acts as a precompiled shader artifact used by SM-advanced WMMA tests (likely compute-path validation in vkd3d-proton).
- **Risks / study notes:** Opaque blob; source-level intent is inferred from filename only. Reproducibility depends on original compiler version/options. Best next step is DXIL disassembly (`dxcompiler -dumpbin`, `llvm-dis` path) and hash/checksum mapping.

### `cs_wmma_fp32_fp8_conversions.h`
- **Purpose:** Precompiled DXIL for FP32↔FP8 WMMA conversion tests.
- **Important symbols/config:**  
  - `cs_wmma_fp32_fp8_conversions_code_dxil[]`  
  - `cs_wmma_fp32_fp8_conversions_dxil`  
  - `UNUSED_ARRAY_ATTR` + `#undef` cleanup
- **Dependencies:** Same D3D12 type layer and test loader paths as above.
- **Integration role:** Coverage for different precision-conversion paths than FP16 case; likely checks FP8 packing/rounding with FP32 inputs/outputs.
- **Risks / study notes:** Binary-only review limits semantic confidence. Keep artifact/source sync strict, or test failures become hard to root-cause.

### `cs_wmma_fp32_fp8_special_conversions.h`
- **Purpose:** DXIL for “special” FP32↔FP8 conversion cases (likely NaN/Inf/denorm/saturation edge behavior).
- **Important symbols/config:**  
  - `cs_wmma_fp32_fp8_special_conversions_code_dxil[]`  
  - `cs_wmma_fp32_fp8_special_conversions_dxil`
- **Dependencies:** D3D12 shader bytecode structs + SM advanced test framework.
- **Integration role:** Edge-case counterpart to normal conversion shaders; validates exceptional numeric handling in WMMA pipelines.
- **Risks / study notes:** Filename suggests critical corner-case coverage, but exact rules are not inspectable without disassembly/source.

### `cs_wmma_fp8_fp32_conversions.h`
- **Purpose:** DXIL blob for FP8→FP32 conversion-focused WMMA testing.
- **Important symbols/config:**  
  - `cs_wmma_fp8_fp32_conversions_code_dxil[]`  
  - `cs_wmma_fp8_fp32_conversions_dxil`
- **Dependencies:** Same bytecode/type dependencies.
- **Integration role:** Complements bidirectional conversion suite; useful for validating unpack/expand behavior from FP8 formats.
- **Risks / study notes:** Directional asymmetry (pack vs unpack) can hide bugs if only one direction is checked; this file helps balance that.

### `cs_wmma_layout_assumptions.h`
- **Purpose:** Precompiled shader validating WMMA layout assumptions (tile/register/resource layout contracts).
- **Important symbols/config:**  
  - `cs_wmma_layout_assumptions_code_dxil[]`  
  - `cs_wmma_layout_assumptions_dxil`
- **Dependencies:** D3D12 shader bytecode integration in tests.
- **Integration role:** Guards implicit assumptions that downstream WMMA tests rely on; likely foundational sanity check.
- **Risks / study notes:** “Assumptions” tests are brittle across driver/compiler changes. If this breaks, many higher-level WMMA tests may become noisy.

### `cs_wmma_lds_layout.h`
- **Purpose:** DXIL for WMMA tests around LDS/shared-memory layout interactions.
- **Important symbols/config:**  
  - `cs_wmma_lds_layout_code_dxil[]`  
  - `cs_wmma_lds_layout_dxil`
- **Dependencies:** Same D3D12/test harness path.
- **Integration role:** Verifies local-data-share indexing/layout conventions used in matrix-tile staging.
- **Risks / study notes:** LDS layout bugs are architecture-sensitive; binary fixture may pass on one compiler/runtime and regress on another.

### `cs_wmma_lds_transpose.h`
- **Purpose:** Embedded shader for LDS transpose operations in WMMA workflows.
- **Important symbols/config:**  
  - `cs_wmma_lds_transpose_code_dxil[]`  
  - `cs_wmma_lds_transpose_dxil`
- **Dependencies:** D3D12 shader bytecode plumbing.
- **Integration role:** Tests transpose logic in shared-memory staging paths, usually critical for matmul data orientation.
- **Risks / study notes:** Transpose kernels are common correctness/perf hotspots; disassembly review should confirm expected address arithmetic and wave usage.

### `cs_wmma_matrix_length.h`
- **Purpose:** DXIL test artifact for WMMA matrix-length/dimension handling.
- **Important symbols/config:**  
  - `cs_wmma_matrix_length_code_dxil[]`  
  - `cs_wmma_matrix_length_dxil`
- **Dependencies:** Shared D3D12 and harness dependencies.
- **Integration role:** Likely checks tile-size/matrix-shape assumptions and boundary handling in WMMA intrinsics.
- **Risks / study notes:** Dimension tests often catch off-by-one and shape mismatch errors; ensure this remains paired with explicit expected outputs in the test driver.

### `cs_wmma_multi_matmul.h`
- **Purpose:** Precompiled shader for multiple WMMA matmul operations in one test scenario.
- **Important symbols/config:**  
  - `cs_wmma_multi_matmul_code_dxil[]`  
  - `cs_wmma_multi_matmul_dxil`
- **Dependencies:** Same bytecode infrastructure.
- **Integration role:** Stress/coverage for chained or repeated WMMA matmul behavior, likely increasing register/LDS pressure versus simple kernels.
- **Risks / study notes:** Multi-op kernels can expose scheduling/resource-limit issues not seen in single-op tests.

### `cs_wmma_special_conversions.h`
- **Purpose:** DXIL for WMMA “special conversions” (general conversion corner cases beyond the fp32_fp8-special file).
- **Important symbols/config:**  
  - `cs_wmma_special_conversions_code_dxil[]`  
  - `cs_wmma_special_conversions_dxil`
- **Dependencies:** D3D12 bytecode type and test loader.
- **Integration role:** Additional edge-case conversion coverage in WMMA advanced suite.
- **Risks / study notes:** Overlap with other conversion fixtures can hide gaps; mapping each fixture to explicit case matrix is recommended.

### `helper_lane_only_wave_ops.h`
- **Purpose:** Embedded DXIL helper shader for lane/wave-op behavior involving helper lanes.
- **Important symbols/config:**  
  - `helper_lane_only_wave_ops_code_dxil[]`  
  - `helper_lane_only_wave_ops_dxil`  
  - Unlike most `cs_*` files, this blob metadata includes `SV_Position`/`SV_Target`, suggesting a pixel-stage path.
- **Dependencies:** Same low-level types plus pipeline-stage-specific test setup.
- **Integration role:** Likely validates wave-op semantics under helper-lane conditions, which are often graphics-stage specific.
- **Risks / study notes:** Stage mismatch risk is notable (filename “helper lane” vs repo area “sm_advanced”). Confirm harness binds this as intended stage, not compute by naming convention.

### Cross-file observation
- All files follow the same artifact wrapper pattern: raw byte array + `D3D12_SHADER_BYTECODE` + GCC unused-attribute shim.  
- Main maintainability risk is **binary opacity**: without source/disassembly, debugging semantic regressions is expensive.  
- Best study workflow: group by test intent (conversion/layout/LDS/matmul/wave-op), disassemble each blob, and maintain a manifest linking filename → expected behavior → reference source/compile command.

