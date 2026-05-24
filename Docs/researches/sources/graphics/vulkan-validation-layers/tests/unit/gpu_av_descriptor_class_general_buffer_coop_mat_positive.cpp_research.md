# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_class_general_buffer_coop_mat_positive.cpp

Source group: `group-022126-7ea88a645a06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_class_general_buffer.cpp`
- **Purpose:** Large negative test suite for GPU-AV descriptor-class buffer bounds checking across graphics and compute paths; verifies that out-of-bounds (OOB) accesses produce expected validation IDs/messages in many pipeline/descriptor permutations.
- **Important symbols/configuration:**  
  - `NegativeGpuAVDescriptorClassGeneralBuffer` test fixture (inherits `GpuAVDescriptorClassGeneralBuffer`).  
  - Reusable helper `ShaderBufferSizeTest(...)` drives draw-based OOB scenarios with knobs for descriptor type, bound range/offset, shader objects, and device-address commands.  
  - Core expected diagnostics center on `VUID-*-uniformBuffers-06935`, `VUID-*-storageBuffers-06936`, shader-object variants (`*-None-08612`), and overflow/meta diagnostics like `"GPUAV-Overflow-Unknown"`.  
  - Frequent feature/extension gating: robustness2, pipeline robustness, GPL, shader object, mesh/task shaders, descriptor indexing/update-after-bind, push descriptors, device generated commands, descriptor buffer, device address commands.
- **Dependencies:** `layer_validation_tests.h`, `pipeline_helper.h`, `descriptor_helper.h`, GPU-AV shader constants (`gpuav_shaders_constants.h`), and helper wrappers (`CreatePipelineHelper`, `CreateComputePipelineHelper`, `OneOffDescriptorSet`, `OneOffDescriptorIndexingSet`, `vkt::SimpleGPL`).
- **Integration role:** Stresses GPU-AV instrumentation correctness for descriptor access tracking in real command recording patterns (draw/dispatch/indirect/device-address/GPL library linking) and regression-covers issue-specific bugs (e.g., mesh/task indirect, push descriptor case).
- **Risks/gaps:**  
  - Some assertions depend on exact error multiplicity (`kMaxErrorsPerCmd`, repeated count `3`) and can be brittle across driver/platform execution differences.  
  - Two tessellation tests are disabled, indicating known coverage gaps.  
  - Several tests rely on feature-rich hardware paths (mesh/task, cooperative-style behavior in other files, DGC) and may skip heavily in constrained environments.  
  - Regex-based “select instrumented shaders” tests validate metadata flow but can be fragile to naming/selection behavior changes.
- **Study notes:**  
  - Map test clusters by mechanism: baseline OOB, GPL linkage/instrumentation selection, descriptor partial binding/copy/update-after-bind, special SPIR-V patterns (spec constants, multi-entrypoint), and advanced command models (DGC, `*2KHR` device-address commands).  
  - `ShaderBufferSizeTest` is the key abstraction for understanding how this suite toggles pipeline mode and expected VUID families.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_class_general_buffer_coop_mat.cpp`
- **Purpose:** Negative tests focused on cooperative-matrix (`GL_KHR_cooperative_matrix`) buffer access instrumentation, ensuring GPU-AV catches OOB in `coopMatLoad`/`coopMatStore` and mixed access patterns.
- **Important symbols/configuration:**  
  - Fixture `NegativeGpuAVDescriptorClassGeneralBufferCoopMat` (inherits coop-mat base fixture).  
  - Uses `BasicComputeTest(...)` helper from the base class for many cases; explicit pipeline setup for dynamic stride/element and mixed descriptor scenarios.  
  - Coverage axes: store/load OOB, function-call indirection (`foo()`), struct-offset placement, element-size effects, mixed coop-mat + normal store OOB, dynamic stride/element inputs from buffer, robustness mismatch case.
- **Dependencies:** Same core test framework headers plus `"cooperative_matrix_helper.h"`; requires cooperative-matrix-capable device and checks `Has16x16UintProperty()`.
- **Integration role:** Extends generic descriptor-class validation into coop-mat-specific memory semantics where element/stride calculations differ from normal scalar/vector accesses.
- **Risks/gaps:**  
  - Highly dependent on cooperative matrix support details and subgroup-capability properties; many potential skips.  
  - Dynamic-stride/element tests assert specific “highest out of bounds access” byte offsets, which can be sensitive to instrumentation or lowering changes.  
  - `robustBufferAccess` is intentionally tested as insufficient for coop-mat robustness, so behavior differs from generic robust-buffer expectations.
- **Study notes:**  
  - Compare with positive coop-mat file to understand “safe mode” vs expected-error mode and robustness feature distinctions (`cooperativeMatrixRobustBufferAccess` vs generic robust buffer access).  
  - Mixed test (`Mix`) is useful for validating error coalescing across coop-mat and non-coop accesses in one dispatch.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_class_general_buffer_coop_mat_positive.cpp`
- **Purpose:** Positive coverage for cooperative-matrix descriptor-class buffer validation; ensures valid accesses and robustness-enabled paths do not produce GPU-AV OOB failures.
- **Important symbols/configuration:**  
  - Fixture `PositiveGpuAVDescriptorClassGeneralBufferCoopMat`.  
  - Implements shared base helpers:  
    - `GpuAVDescriptorClassGeneralBufferCoopMat::InitCooperativeMatrixKHR(bool safe_mode)`  
    - `GpuAVDescriptorClassGeneralBufferCoopMat::BasicComputeTest(...)`  
  - Key positive scenarios: baseline matmul/load/store sizing, BDA-containing struct path, unsafe-mode optimization path, robustness feature path, forced robustness via layer setting (`gpuav_force_on_robustness`), dynamic stride+element valid configuration.
- **Dependencies:** Cooperative matrix extension + Vulkan memory model extension; `CooperativeMatrixHelper` property probing; standard pipeline/descriptor helpers.
- **Integration role:** Provides the “no false positives” counterpart to coop-mat negatives and centralizes reusable coop-mat test bootstrap used by both positive and negative suites.
- **Risks/gaps:**  
  - Correctness depends on hardware advertising compatible cooperative-matrix properties, so runtime skips may hide regressions on CI without broad device coverage.  
  - Forced-robustness behavior depends on layer setting plumbing, so failures can stem from config path regressions rather than access analysis itself.
- **Study notes:**  
  - `BasicComputeTest` toggles GPU-AV safe mode based on whether an error is expected; this is a key control point when interpreting coop-mat test behavior across files.  
  - The BDA test here is logically “nested payload struct in SSBO,” not generic pointer arithmetic stress.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_class_general_buffer_positive.cpp`
- **Purpose:** Positive test suite for general buffer descriptor-class instrumentation, validating accepted patterns across graphics/compute, descriptor models, and shader forms.
- **Important symbols/configuration:**  
  - Fixture `PositiveGpuAVDescriptorClassGeneralBuffer`.  
  - Implements reusable helper `GpuAVDescriptorClassGeneralBuffer::ComputeStorageBufferTest(...)` (compute pipeline setup + optional expected error).  
  - Positive scenarios mirror many negative themes: partial bindings used safely, GPL and GPL independent sets, non-inlined GPL modules, multi-entrypoint SPIR-V, atomics (including descriptor indexing and descriptor-buffer API), spec constants, loops with safe bounds/early breaks, mesh/task indirect valid bindings, push descriptor sequencing.
- **Dependencies:** Core framework headers and Vulkan feature gating across robustness2, GPL, descriptor buffer, push descriptor, mesh/task, shader integer capabilities, Slang support (`CheckSlangSupport()`).
- **Integration role:** Balances the negative suite by preventing over-reporting regressions; confirms GPU-AV instrumentation/layout selection logic stays compatible with advanced pipeline-layout and descriptor-binding patterns.
- **Risks/gaps:**  
  - Many tests are “silent pass” (submit without expected error), so debugging failures may require deeper logs than direct VUID matching tests.  
  - Feature-heavy paths can skip frequently, reducing effective runtime coverage depending on CI hardware.  
  - Some comments indicate subtle layout/stride semantics (e.g., SPIR-V `ArrayStride`) that are easy to regress if instrumentation assumptions change.
- **Study notes:**  
  - `InternalPipelineLayoutSelection` is key for understanding GPU-AV internal descriptor-set binding compatibility under GPL + independent sets.  
  - Pair each positive test with its negative analog to quickly identify intended boundary conditions and expected VUID trigger points.

