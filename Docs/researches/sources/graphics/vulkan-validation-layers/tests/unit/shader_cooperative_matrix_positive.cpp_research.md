# Research: sources/graphics/vulkan-validation-layers/tests/unit/shader_cooperative_matrix_positive.cpp

Source group: `group-022152-dca2faa87158`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/secondary_command_buffer_positive.cpp`
- **Purpose:** Positive coverage for secondary command buffer behavior (render pass continuation, barriers, events, nested command buffers, dynamic rendering/custom resolve) to ensure validation does **not** emit false errors.
- **Important symbols/config:** `PositiveSecondaryCommandBuffer`, many `TEST_F(...)` cases; heavy use of `VkCommandBufferInheritanceInfo`, `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`, `vk::CmdExecuteCommands`, dynamic rendering inheritance structs, nested CB extension/feature gates.
- **Dependencies:** `layer_validation_tests.h`, `descriptor_helper.h`, `pipeline_helper.h`, `render_pass_helper.h`; wrappers in `vkt::*` (`CommandBuffer`, `Image`, `Framebuffer`, `Event`, etc.).
- **Integration role:** Regression guard for synchronization/layout bookkeeping across primary-secondary boundaries and newer features (`VK_EXT_nested_command_buffer`, `VK_EXT_custom_resolve`, sync2).
- **Risks:** High feature/extension matrix; tests can silently skip depending on driver support, leaving coverage gaps. Some tests intentionally use unusual inheritance values (e.g., null framebuffer), so helper behavior changes can break assumptions.
- **Study notes:** Map each test to its referenced issue URL/VUID scenario; track which positive cases correspond to known prior false positives.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/shader_64bit_indexing.cpp`
- **Purpose:** Negative tests for `VK_EXT_shader_64bit_indexing` and related SPIR-V/runtime rules.
- **Important symbols/config:** `NegativeShader64BitIndexing`; checks `length64`, untyped-pointer ops (`OpUntypedArrayLengthKHR`), cooperative vector 64-bit offsets, descriptor heap `OpConstantSizeOfEXT`; expected VUIDs like `11807`, `11808`, `11798`, `11758`, `11475`.
- **Dependencies:** `layer_validation_tests.h`, `pipeline_helper.h`, `shader_object_helper.h`; uses both pipeline path and shader-object path.
- **Integration role:** Ensures validation enforces opt-in semantics (feature + flags) and rejects illegal 64-bit-indexing usage across APIs.
- **Risks:** VUID churn is likely as extension/spec evolves; many tests require multiple feature gates and extension combos.
- **Study notes:** Compare each negative case with the positive twin in `shader_64bit_indexing_positive.cpp` to understand minimum-valid enablement.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/shader_64bit_indexing_positive.cpp`
- **Purpose:** Positive counterpart for 64-bit indexing: verifies accepted usage when enabled via pragma, pipeline flags, or shader-object flags.
- **Important symbols/config:** `PositiveShader64BitIndexing`; uses `VK_PIPELINE_CREATE_2_64_BIT_INDEXING_BIT_EXT`, `VK_SHADER_CREATE_64_BIT_INDEXING_BIT_EXT`, plus untyped pointer/cooperative vector/descriptor heap combinations.
- **Dependencies:** same test framework + pipeline/shader-object helpers; GLSL and SPIR-V ASM inputs.
- **Integration role:** Prevents over-validation and confirms feature-flag propagation paths are honored.
- **Risks:** Easy to regress if flag plumbing changes in helpers or core validation state.
- **Study notes:** Treat as canonical “known-good” enablement patterns for this extension family.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/shader_compute.cpp`
- **Purpose:** Broad negative validation suite for compute shaders (workgroup size, shared memory limits, specialization constants, execution modes, dispatch limits, feature-dependent capabilities).
- **Important symbols/config:** `NegativeShaderCompute`; extensive VUID assertions (`06429/06430/06431/06432`, `06530`, etc.); tests SPIR-V forms (`WorkgroupSize`, `LocalSizeId`, explicit layout capabilities), runtime dispatch checks (`vkCmdDispatch`, `vkCmdDispatchBaseKHR`).
- **Dependencies:** `layer_validation_tests.h`, `pipeline_helper.h`, standard library (`<algorithm>`).
- **Integration role:** Core safety net for compute validation correctness, including shader-module and command-recording-time checks.
- **Risks:** Device-limit-dependent behavior and specialization-path edge cases can cause fragile expectations; some tests rely on suppression of secondary/unexpected messages.
- **Study notes:** Useful reference for where validation happens: module creation vs pipeline creation vs command recording.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/shader_compute_positive.cpp`
- **Purpose:** Positive compute tests ensuring legal combinations pass (WorkgroupSize precedence, valid LocalSizeId usage, bounded shared memory, zero-init workgroup memory with feature enabled).
- **Important symbols/config:** `PositiveShaderCompute`; `CreateComputePipelineHelper::OneshotTest` used heavily; validates precedence rule “`WorkgroupSize` overrides `LocalSize/LocalSizeId`”.
- **Dependencies:** `layer_validation_tests.h`, `pipeline_helper.h`.
- **Integration role:** Counterbalances negative suite to protect against false positives in common compute shader configurations.
- **Risks:** Subtle dependence on physical limits and maintenance4 feature availability; skips can reduce effective CI coverage.
- **Study notes:** Pair with corresponding negative tests to quickly isolate whether a failure is under-validation or over-validation.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/shader_cooperative_matrix.cpp`
- **Purpose:** Negative tests for cooperative matrix (KHR/NV), including specialization misuse, unsupported stages/scopes, dimension/property mismatches, signedness flags, and Vulkan-version requirements.
- **Important symbols/config:** `NegativeShaderCooperativeMatrix : CooperativeMatrixTest`; uses `InitCooperativeMatrixKHR()`, `CooperativeMatrixHelper`, many feature toggles (`cooperativeMatrixFlexibleDimensions`, `cooperativeMatrixWorkgroupScope`, etc.), and issue-linked regressions.
- **Dependencies:** `vulkan_core.h`, test framework, pipeline/shader-object helpers, `cooperative_matrix_helper.h`, `shader_helper.h`.
- **Integration role:** Validates complex property-driven rules against `VkCooperativeMatrixPropertiesKHR` and related NV extensions.
- **Risks:** Highly implementation-dependent; many tests guarded by runtime property queries and may skip often. Multiple allowed-failure messages can mask secondary regressions.
- **Study notes:** Start from helper queries (`HasValidProperty`, `SupportsStage`) to understand why each test expects pass/skip/fail.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/shader_cooperative_matrix_positive.cpp`
- **Purpose:** Positive cooperative matrix coverage: valid KHR/NV usage, subgroup-size requirements, version/flag interactions, and newer scalar types (bfloat16/float8/int8).
- **Important symbols/config:** `PositiveShaderCooperativeMatrix`; defines `CooperativeMatrixTest::InitCooperativeMatrixKHR`; dynamically builds GLSL from queried cooperative matrix properties.
- **Dependencies:** `spirv.hpp`, test framework, pipeline/shader-object helpers, `cooperative_matrix_helper.h`.
- **Integration role:** Confirms validator accepts legal cooperative matrix programs across capability variants and creation paths (pipeline + shader object).
- **Risks:** Heavy dependence on device capabilities and mock-ICD assumptions for some tests; dynamic shader generation can obscure failures without logging substitutions.
- **Study notes:** Good template for property-driven shader synthesis and feature-gated positive testing.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/shader_cooperative_vector.cpp`
- **Purpose:** Negative tests for `VK_NV_cooperative_vector`, covering host/device matrix-convert commands and SPIR-V semantic constraints.
- **Important symbols/config:** `NegativeShaderCooperativeVector`; setup helpers (`SetupConvert...`, `RunSPIRVTest`); validates alignment, size, overlap, supported component/layout/type combinations, and cooperative-vector instruction rules.
- **Dependencies:** test framework + `pipeline_helper.h`; uses `vkt::Buffer` with device addresses.
- **Integration role:** Protects command validation and shader validation for emerging cooperative-vector functionality, including training mode.
- **Risks:** Many narrowly-scoped VUID checks; structural changes in conversion rules or component support tables may invalidate multiple tests at once.
- **Study notes:** `RunSPIRVTest` is the key abstraction for quickly adding SPIR-V rule regressions.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/shader_cooperative_vector_positive.cpp`
- **Purpose:** Positive cooperative vector tests for host/device conversion calls and valid SPIR-V usage (including training ops).
- **Important symbols/config:** `PositiveShaderCooperativeVector`; tests `vkConvertCooperativeVectorMatrixNV`, `vkCmdConvertCooperativeVectorMatrixNV`, and valid `coopVec*` shader operations with required feature sets.
- **Dependencies:** test framework + `pipeline_helper.h`; device-address buffers for command path.
- **Integration role:** Ensures validation allows supported cooperative-vector command and shader patterns.
- **Risks:** Training-related cases depend on queried `VkPhysicalDeviceCooperativeVectorPropertiesNV`; skip-heavy on unsupported platforms.
- **Study notes:** Use this file as baseline when debugging false positives in cooperative-vector enablement.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/shader_debug_info.cpp`
- **Purpose:** Negative tests for error reporting quality with `NonSemantic.Shader.DebugInfo` metadata (source file/line/column extraction, continued source strings, variable naming, different debug-info revisions).
- **Important symbols/config:** `NegativeShaderDebugInfo`; many SPIR-V ASM shaders with `OpExtInstImport "NonSemantic.Shader.DebugInfo.100/101"`; assertions target textual diagnostics (not just VUID IDs), including source snippets and symbol names.
- **Dependencies:** `spirv-tools/libspirv.h`, test framework, `pipeline_helper.h`.
- **Integration role:** Guards diagnostics pipeline so validation messages include accurate source mapping and human-meaningful context.
- **Risks:** Brittle string-match expectations; minor formatter/message wording changes can fail tests even when validation logic is correct.
- **Study notes:** Distinguish tests validating VUID detection from tests validating message rendering and debug-source reconstruction behavior.

