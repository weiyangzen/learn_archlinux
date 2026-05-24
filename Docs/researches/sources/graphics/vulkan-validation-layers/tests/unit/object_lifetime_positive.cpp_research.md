# Research: sources/graphics/vulkan-validation-layers/tests/unit/object_lifetime_positive.cpp

Source group: `group-022142-d46e97175628`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/mesh_positive.cpp`
- **Purpose:** Positive coverage for mesh/task shader pipeline legality (both `VK_EXT_mesh_shader` and legacy `VK_NV_mesh_shader`) to ensure validation does not over-report.
- **Important symbols/config:** `class PositiveMesh : public MeshTest`, `MeshTest::InitBasicMeshAndTask()`, `CreatePipelineHelper`, `VkShaderObj`, `CmdDrawMeshTasksEXT`, and tests around null `pVertexInputState`/`pInputAssemblyState`.
- **Dependencies:** `layer_validation_tests.h`, `pipeline_helper.h`, shader snippets (GLSL/SPIR-V asm), feature gates (`meshShader`, `taskShader`, `shaderDrawParameters`, derivative features), and extension gates (`EXT/NV mesh shader`, `EXTENDED_DYNAMIC_STATE_3`, etc.).
- **Integration role:** Guards regression boundaries where mesh pipelines intentionally bypass classic vertex/input-assembly assumptions and where task payload/spec-constant interactions are valid.
- **Risks:** Heavy feature/extension matrix can cause broad skips on weaker drivers; mixed NV/EXT paths increase maintenance complexity; SPIR-V asm test is brittle to capability rule changes.
- **Study notes:** Track tests that use `OneshotTest(..., kErrorBit)` despite being “positive” as “no-unexpected-error” style checks; compare `DrawIndex*` and payload-sharing tests for shader interface compatibility rules.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/multiview.cpp`
- **Purpose:** Negative validation suite for multiview render pass and dynamic rendering rules; asserts specific VUID hits.
- **Important symbols/config:** `class NegativeMultiview`, `m_errorMonitor->SetDesiredError(...)`, `RenderPassMultiviewCreateInfo`, `viewMask/correlationMask`, multiview feature flags (`multiviewGeometryShader`, `multiviewMeshShader`, per-view QCOM features).
- **Dependencies:** Core test framework plus `pipeline_helper`, `descriptor_helper`, `render_pass_helper`, conversion helpers, and many extension/feature permutations (`KHR_multiview`, `KHR_dynamic_rendering`, `QCOM_*`, `EXT_transform_feedback`, etc.).
- **Integration role:** Encodes spec compliance expectations for command-state invalidation across subpasses, renderpass compatibility, per-view viewport/render-area constraints, attachment layer-count constraints, and shader built-in restrictions.
- **Risks:** Very VUID-string-coupled (spec churn risk), long multi-phase command buffer scenarios are fragile, and optional-extension branches (`rp2Supported`) can hide gaps in CI coverage.
- **Study notes:** The “UnboundResourcesAfterBeginRenderPassAndNextSubpass” test is a key state-reset model reference; also note mirrored render pass vs dynamic rendering variants for same semantic checks.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/multiview_positive.cpp`
- **Purpose:** Positive multiview coverage proving legal usage patterns should pass validation.
- **Important symbols/config:** `class PositiveMultiview`, render pass creation with nonzero view masks, push descriptors across subpasses, mesh shader multiview without illegal `Layer` built-in writes, dynamic rendering attachment layer compatibility.
- **Dependencies:** Same core framework and helpers (`layer_validation_tests`, `pipeline_helper`, `render_pass_helper`), plus required feature/extension gates (`multiview`, `dynamicRendering`, `meshShader`, `multiviewMeshShader`).
- **Integration role:** Counterbalance to `multiview.cpp`; prevents false positives when users follow valid multiview/rendering patterns.
- **Risks:** Narrow golden-path coverage relative to negative suite breadth; future spec clarifications around mesh per-primitive outputs may require shader snippet updates.
- **Study notes:** Compare directly with the negative `MeshShader` and dynamic rendering layer-count tests; these pairs define intended allow/deny boundaries.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/nvidia_best_practices.cpp`
- **Purpose:** Vendor best-practices warnings for NVIDIA (`validate_best_practices_nvidia`) rather than core validity errors.
- **Important symbols/config:** `class VkNvidiaBestPracticesLayerTest : VkBestPracticesLayerTest`, `kEnableNVIDIAValidation`, `SetDesiredFailureMsg(kPerformanceWarningBit, "...")`, tests for memory priority/pageable memory, queue async usage, pipeline switching, Z-cull direction heuristics, clear-color compression patterns.
- **Dependencies:** Best-practices framework, pipeline/ray-tracing helpers, timing (`sleep_for`) for reuse-allocation heuristic, dynamic rendering + sync2 for zcull scenarios.
- **Integration role:** Encodes performance guidance expectations and warning-trigger logic specific to NVIDIA paths, including state-history-sensitive diagnostics.
- **Risks:** Heuristic/timing-based tests (`ReuseAllocations`, zcull ratio behavior) can be flaky across environments; warnings may evolve with driver guidance and trigger churn.
- **Study notes:** Distinguish `Finish()` vs `VerifyFound()` usage to understand “warning should not fire here” control points; zcull tests are effectively temporal-state tracking tests, not single-call checks.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/object_lifetime.cpp`
- **Purpose:** Negative object lifetime and in-flight destruction validation: destroyed dependencies, invalid command buffer references, and leak/destruction misuse paths.
- **Important symbols/config:** `class NegativeObjectLifetime`, many `VUID-vkQueueSubmit-pCommandBuffers-00070` paths, explicit destroy-before-submit patterns, descriptor/pipeline/framebuffer/image/sampler/bufferView/event/semaphore/fence cases, external handle import-in-use checks.
- **Dependencies:** Core framework plus descriptor/renderpass/pipeline/external-memory helpers; feature-gated sync2/device-address/external-semaphore cases.
- **Integration role:** Central regression suite for lifetime tracking correctness and use-after-destroy detection across command recording, submission, and object graph ownership.
- **Risks:** Contains intentionally “messy” cleanup workarounds (`SetUnexpectedError`, manual raw `vk::FreeMemory`), disabled tests for known issues, and mock-ICD-only leak cases that may diverge from real drivers.
- **Study notes:** Useful map of lifetime VUIDs by object type; pay attention to tests that intentionally continue after expected failure to prevent resource leaks in the harness.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/object_lifetime_positive.cpp`
- **Purpose:** Positive lifetime behavior for legal null-handle frees/destroys and safe descriptor operations that include stale-but-not-invalid copy semantics.
- **Important symbols/config:** `class PositiveObjectLifetime`, broad “destroy/free null handles” sweep, `vkFreeCommandBuffers`/`vkFreeDescriptorSets` with mixed null entries, descriptor copy after source buffer destruction, mutable descriptor non-used binding case.
- **Dependencies:** Core framework + descriptor/pipeline helpers, optional mutable descriptor extension/feature.
- **Integration role:** Prevents overzealous lifetime validation by documenting accepted API edge behavior.
- **Risks:** Some positives depend on subtle spec interpretation (e.g., copying descriptor metadata from previously updated set), so future spec tightening could flip expected outcomes.
- **Study notes:** Pair with negative lifetime file to understand exact invalidation point distinctions: “object destroyed and used” vs “structure copied without immediate dereference.”

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/other_positive.cpp`
- **Purpose:** Broad positive “miscellaneous” validation smoke tests across API-version logic, extension dependency expressions, proc-addr behavior, enum/flag tolerance, and special extension interactions.
- **Important symbols/config:** `class VkPositiveLayerTest`, frequent `InitFramework/Init/InitState` permutations, feature toggles via `VkPhysicalDevice*Features*`, extension dependency-path checks, function-pointer resolution checks (`GetDeviceProcAddr`), calibrated timestamps, device fault reports.
- **Dependencies:** Core framework and Vulkan helpers; wide spread of optional/required extensions across maintenance, rendering, device group, calibrated timestamps, maintenance5/7, descriptor heap, shader object, etc.
- **Integration role:** Acts as compatibility net for parameter/stateless behavior and cross-extension/core promotion rules, reducing false positives in non-error API flows.
- **Risks:** Platform/driver-conditional branches (Android, Linux Mesa/device-select env var) can reduce coverage consistency; several tests rely on extension availability assumptions.
- **Study notes:** This file is a good index for dependency-expression semantics (“A and B or core version”), promoted-command name resolution behavior, and instance-vs-device function validation boundaries.

