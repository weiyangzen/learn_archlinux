# Research: sources/graphics/vulkan-validation-layers/tests/unit/shader_push_constants_positive.cpp

Source group: `group-022154-107c167a9e97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_limits.cpp`
- **Purpose:** Negative unit tests for shader-related device limits and runtime SPIR-V limit checks.
- **Important symbols/config:**
  - Test fixture: `NegativeShaderLimits : VkLayerTest`.
  - Uses `m_device->Physical().limits_` heavily (`maxSampleMaskWords`, `min/maxTexelGatherOffset`, `min/maxTexelOffset`, `maxFragmentDualSrcAttachments`, `maxComputeSharedMemorySize`, `maxFragmentOutputAttachments`, `maxFragmentCombinedOutputResources`).
  - Feature/extension gates: `dualSrcBlend`, `independentBlend`, `workgroupMemoryExplicitLayout`, `longVector`; `VK_KHR_workgroup_memory_explicit_layout`, `VK_EXT_shader_long_vector`.
  - VUID-focused assertions via `m_errorMonitor` and `CreatePipelineHelper::OneshotTest(...)`.
- **Dependencies:** `layer_validation_tests.h`, `pipeline_helper.h`, `VkShaderObj` (GLSL and SPIR-V ASM paths), command buffer draw path for runtime checks.
- **Integration role:** Verifies that validation layers reject out-of-limit shader constructs at module/pipeline creation and draw-time runtime SPIR-V validation.
- **Risks/fragility:**
  - Many tests are environment-constrained (`GTEST_SKIP`) and assume specific limits (e.g., exactly `4` output attachments, dual-src limit pattern).
  - SPIR-V ASM edge cases (signed/unsigned offset encodings) are easy to regress if validator semantics change.
- **Study notes:** Good reference for mapping shader-limit scenarios to concrete VUIDs (notably `00711`, `06376/06377`, `06435/06436`, `09239`, `06530`, `06272`, `06428`, `12296`).

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_limits_positive.cpp`
- **Purpose:** Positive counterparts proving legal-at-limit shader configurations pass validation.
- **Important symbols/config:**
  - Fixture: `PositiveShaderLimits`.
  - Covers valid `maxSampleMaskWords`, compute/task/mesh shared memory at exact limits, dual-source blend edge cases with blending effectively disabled, fragment outputs at boundary, long-vector with valid specialization override.
  - Uses API/feature gates for mesh/task and long vector paths.
- **Dependencies:** Same test framework and helpers; relies on `GetPhysicalDeviceProperties2(...)` for mesh and long-vector properties.
- **Integration role:** Guards against false positives in limit validation logic (especially boundary math and specialization-constant-adjusted sizes).
- **Risks/fragility:**
  - Device-dependent skips and assumptions (`maxFragmentOutputAttachments == 4`, dual-src test designed for limit=1).
  - Distinguishes “declared invalid factor” vs “ignored due to disabled blending”; behavior depends on dynamic/static state semantics.
- **Study notes:** Complements the negative file as a regression pair for off-by-one and “MAX vs ADD” shared-memory accounting behavior.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_mesh.cpp`
- **Purpose:** Negative tests for mesh/task shader limits and mesh-related capability constraints.
- **Important symbols/config:**
  - Fixture: `NegativeShaderMesh`.
  - Focus areas: `maxMeshSharedMemorySize`, `maxTaskSharedMemorySize`, `maxTaskPayloadSize`, combined payload/shared limits, specialization-constant-controlled sizes, derivative mode support gate (`meshAndTaskShaderDerivatives`).
  - Key VUIDs include `08754`, `08759`, `08758`, `08760`, `08755`, `10153`.
- **Dependencies:** mesh/task features/extensions (`VK_EXT_mesh_shader`), optional `VK_KHR_workgroup_memory_explicit_layout`, `VK_KHR_compute_shader_derivatives`; pipeline helper + SPIR-V/GLSL shader paths.
- **Integration role:** Ensures mesh/task validation catches over-limit memory layout/payload combinations, including cross-stage (task+mesh) aggregate constraints.
- **Risks/fragility:**
  - Several tests gated to MockICD due portability difficulty.
  - Multiple conditional expected errors depending on property relationships can mask regressions if limits change.
- **Study notes:** Strong source for understanding how validation treats per-stage limits vs combined limits and specialization-resolved array sizes.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_mesh_positive.cpp`
- **Purpose:** Positive mesh/task tests proving valid near-limit configurations and spec-constant overrides are accepted.
- **Important symbols/config:**
  - Fixture: `PositiveShaderMesh`.
  - Validates payload/shared split at/under combined limit, spec constant reduction, and task shared memory where default literal is over-limit but specialization makes it valid.
- **Dependencies:** Same mesh/task extension and property querying as negative file.
- **Integration role:** Prevents false positives in mesh/task limit checks, especially specialization constant resolution timing.
- **Risks/fragility:**
  - MockICD-only gating for payload/shared combined tests limits coverage on real drivers.
- **Study notes:** Best read together with `shader_mesh.cpp` for exact invalid-vs-valid threshold construction patterns.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_object_positive.cpp`
- **Purpose:** Broad positive coverage for `VK_EXT_shader_object` workflows (creation, binding, dynamic rendering, descriptors, dynamic states, mesh/task usage, binaries, descriptor heap/buffer, independent sets, custom resolve).
- **Important symbols/config:**
  - Fixture: `PositiveShaderObject : ShaderObjectTest`; setup helpers `InitBasicShaderObject`, `InitBasicMeshShaderObject`, `CreateMinimalShaders`.
  - Frequent use of dynamic rendering and explicit dynamic state commands (`CmdSet*EXT`).
  - Tests linked/unlinked shader creation, binary shader round-trip (`GetShaderBinaryDataEXT`), secondary command buffers, descriptor sets/layout compatibility, push/specialization constants, independent sets (`VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR`), descriptor heap mapping.
- **Dependencies:** `shader_object_helper.h`, `descriptor_helper.h`, `shader_helper.h`, `shader_templates.h`, and Vulkan extension feature matrix (shader object, dynamic rendering, mesh shader, descriptor buffer/heap, maintenance, line/discard/custom resolve, etc.).
- **Integration role:** Serves as a major “valid usage” regression suite ensuring shader-object path does not over-report errors across many advanced extension interactions.
- **Risks/fragility:**
  - Very extension-heavy; high skip rate possible on limited hardware.
  - Some tests rely on binary shader support not present on MockICD.
  - Large surface area increases maintenance cost when Vulkan dynamic-state requirements evolve.
- **Study notes:** This file is a practical catalog of correct shader-object command sequencing and minimal required dynamic state sets.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_push_constants.cpp`
- **Purpose:** Negative push-constant validation tests for layout declaration, ranges, stage coverage, command-time updates, specialization-size effects, and 8-bit push-constant storage feature gating.
- **Important symbols/config:**
  - Fixture: `NegativeShaderPushConstants`.
  - Checks invalid `VkPushConstantRange` values, layout/shader mismatches (`layout-07987`, `layout-10069`), bad `CmdPushConstants` parameters (`00368`..`00371`), missing updates before draw (`08601`), multiple-entrypoint handling, BDA pointer alignment/size expectations, and storagePushConstant8 requirements.
- **Dependencies:** pipeline/shader helpers, shader-object helper (for shader-create push constant range validation), SPIR-V ASM for multi-entrypoint and pointer cases.
- **Integration role:** Critical for enforcing strict push-constant correctness at both creation-time and command recording/draw-time.
- **Risks/fragility:**
  - Some historically ambiguous lifetime/spec areas are intentionally commented out; coverage is partial there.
  - Multi-entrypoint/SPIR-V assembly tests depend on precise entrypoint-use analysis behavior.
- **Study notes:** Useful map of push-constant validation split: API struct validity, shader interface compatibility, and runtime “was data fully set” checks.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_push_constants_positive.cpp`
- **Purpose:** Positive tests for legal push-constant usage patterns, including overlap, multi-entrypoint ordering, compatibility across layouts, statically unused blocks, offsets, physical storage buffer pointers, and specialization-resolved sizes.
- **Important symbols/config:**
  - Fixture: `PositiveShaderPushConstants`.
  - Demonstrates valid overlapping stage-specific ranges, entrypoint-order independence, compatible layout transitions across draws, and buffer-reference pointers in scalar layout.
  - Includes SPIR-V ASM case with multiple push-constant structs where only one is used.
- **Dependencies:** same core framework/pipeline helper; uses buffer device address + scalar block layout for physical storage buffer cases.
- **Integration role:** Protects against over-strict validation and regressions in nuanced push-constant compatibility rules.
- **Risks/fragility:**
  - Several tests encode subtle spec interpretations (static use, compatibility across pipeline layout bindings); these are sensitive to spec clarifications.
- **Study notes:** Best companion to negative push-constant file for understanding accepted edge semantics (especially compatibility and specialization-constant-driven sizing).

