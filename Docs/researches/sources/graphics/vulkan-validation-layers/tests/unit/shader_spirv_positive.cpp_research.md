# Research: sources/graphics/vulkan-validation-layers/tests/unit/shader_spirv_positive.cpp

Source group: `group-022155-247bef47bc23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_spirv.cpp`

- **Purpose**: Negative SPIR-V validation suite for Vulkan Validation Layers. Each `TEST_F(NegativeShaderSpirv, ...)` intentionally triggers validation failures and asserts expected VUIDs/messages.
- **Core symbols/patterns**:
  - `class NegativeShaderSpirv : public VkLayerTest`
  - `m_errorMonitor->SetDesiredError(...)` / `SetUnexpectedError(...)` / `VerifyFound()` as the main oracle.
  - Shader creation paths: `vk::CreateShaderModule`, `VkShaderObj` (GLSL/ASM), `CreatePipelineHelper`, `CreateComputePipelineHelper`.
  - `icd_spv_header` helper struct used to craft malformed SPIR-V headers.
- **Important configuration knobs**:
  - API/feature/extension gating via `SetTargetApiVersion`, `AddRequiredExtensions`, `AddRequiredFeature`, `InitFramework`, `InitState`.
  - SPIR-V environment targeting (`SPV_ENV_VULKAN_1_0/1_1/1_2/1_3`) is used to hit version-specific rules.
  - Many tests validate `VkPipelineShaderStageCreateInfo` behavior with maintenance5 module-in-`pNext` path.
- **Coverage themes**:
  - Shader module structural validity: code size alignment, null/invalid `pCode`, bad magic/header.
  - Capability/feature mismatches: 8/16-bit storage/int/float, subgroup rotate, shader clock, FMA, tile image, descriptor heap/untyped pointers, long vectors, memory scopes, relaxed extended instruction, etc.
  - Specialization constants: offset/size bounds, type-size mismatches, duplicate IDs, constant-data length consistency, pipeline-time specialization effects.
  - Layout/packing rule enforcement: uniformBufferStandardLayout, scalarBlockLayout, descriptor array counts (including spec constants/runtime arrays).
- **Dependencies**:
  - Vulkan core headers and VVL test framework headers (`layer_validation_tests.h`, `pipeline_helper.h`, `shader_helper.h`).
  - Implicit dependency on glslang/SPIRV-Tools behavior and exact validator diagnostics for some tests.
- **Integration role**:
  - Regression guard for stateless/runtime shader validation logic and VUID mapping.
  - Protects new extension/feature handling from silently bypassing checks (notably maintenance5/8/9 paths).
- **Risks/maintenance concerns**:
  - High brittleness to spec/VUID renumbering and diagnostic text changes.
  - Feature-conditional branching can hide regressions on limited CI hardware.
  - Some tests depend on driver/compiler behavior (`GTEST_SKIP` paths), reducing universal signal.
- **Study notes**:
  - Pair this with positive counterpart to see intended pass/fail boundary per feature.
  - Good reference index for “which VUID fires for which SPIR-V misuse” and specialization-constant edge cases.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_spirv_positive.cpp`

- **Purpose**: Positive SPIR-V validation suite proving valid shader/module/pipeline configurations do **not** emit errors under correct feature/extension enablement.
- **Core symbols/patterns**:
  - `class PositiveShaderSpirv : public VkLayerTest`
  - Uses `VkShaderObj`, `CreatePipelineHelper`, `CreateComputePipelineHelper`, and `OneshotTest(...)` to build valid pipelines.
  - No `SetDesiredError` for most tests; success is “no validation error”.
- **Important configuration knobs**:
  - Explicit capability enablement mirrors negative tests: `AddRequiredExtensions`, `AddRequiredFeature`, `SetTargetApiVersion`.
  - Uses optional extension checks and property probes (`GetPhysicalDeviceProperties2`, subgroup caps) to skip unsupported-but-valid scenarios.
  - Exercises both GLSL and SPIR-V ASM ingestion with specialization info.
- **Coverage themes**:
  - Valid use of non-semantic info, relaxed extended instructions, subgroup features, shader clock, geometry passthrough, FMA, long vectors, bfloat16/float8, push constant bank, maintenance8/9 behaviors.
  - Correct specialization handling across int8/16/32/64 and constant-data extension, including odd offsets/word-boundary cases.
  - Valid descriptor/spec-constant interactions and physical storage buffer patterns (including recursive buffer references).
- **Dependencies**:
  - Same VVL test framework; additionally includes `<spirv-tools/libspirv.h>` and `gtest`.
  - Runtime dependence on device feature support is heavily managed via `GTEST_SKIP`.
- **Integration role**:
  - Acts as complement to negative tests, preventing over-validation/false positives.
  - Encodes historical regressions (linked issue IDs) as “known-good” contracts.
- **Risks/maintenance concerns**:
  - Hardware/driver variability can reduce active coverage through skips.
  - Subtle reliance on front-end codegen (glslang/spirv-opt behavior) may shift over time.
  - Some tests validate absence of old errors after spec/tooling changes, so intent can be non-obvious without issue links.
- **Study notes**:
  - Best read alongside negative file by feature family (float controls, subgroup rotate, storage 8/16, specialization constants, maintenance extensions).
  - Tests with issue URLs are key regression anchors; prioritize those when tracking behavior changes.

