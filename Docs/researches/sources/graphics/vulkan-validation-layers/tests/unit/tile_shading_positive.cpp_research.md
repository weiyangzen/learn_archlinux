# Research: sources/graphics/vulkan-validation-layers/tests/unit/tile_shading_positive.cpp

Source group: `group-022164-aaa9b88676c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/tile_shading.cpp`

- **Purpose**
  - Negative validation coverage for `VK_QCOM_tile_shading` across render pass, dynamic rendering, per-tile execution model, command-buffer inheritance/execute, synchronization, and forbidden commands inside per-tile scope.

- **Important symbols / configuration**
  - Fixture: `class NegativeTileShading : public TileShadingTest`.
  - Setup helpers used heavily: `InitBasicTileShading()`, `InitTileShadingRenderTarget()`, `InitRenderTarget()`.
  - Core structs/flags:
    - `VkRenderPassTileShadingCreateInfoQCOM`
    - `VkPerTileBeginInfoQCOM`, `VkPerTileEndInfoQCOM`
    - `VK_TILE_SHADING_RENDER_PASS_ENABLE_BIT_QCOM`
    - `VK_TILE_SHADING_RENDER_PASS_PER_TILE_EXECUTION_BIT_QCOM`
  - Tests assert specific VUID strings via `m_errorMonitor->SetDesiredError(...)`.

- **Dependencies**
  - Test framework wrappers (`vkt::*`, `CreatePipelineHelper`, `CreateComputePipelineHelper`, shader helpers).
  - Optional feature/extension gates per test (`dynamicRendering`, `synchronization2`, `transformFeedback`, `shaderObject`, `fragmentDensityMap`, `tileMemoryHeap`, etc.).

- **Integration role**
  - Acts as regression net for validation-layer rule enforcement and VUID mapping for new Qualcomm tile-shading behaviors.
  - Exercises both legacy and newer API paths (`CreateRenderPass`/`CreateRenderPass2`, classic render pass and dynamic rendering).

- **Risks**
  - High brittleness to spec/VUID renumbering and feature rule changes.
  - Many multi-feature permutations increase maintenance burden and skip-path complexity.
  - Some tests rely on optional hardware capabilities (`maxApronSize`, tile-memory eligibility), which can reduce execution coverage.

- **Study notes**
  - Coverage is organized by invalid state transitions:
    - entering/exiting per-tile execution at wrong scope,
    - incompatible command-buffer inheritance flags,
    - illegal commands inside per-tile region,
    - feature-flag mismatches for per-tile draw/dispatch.
  - Good reference for expected prohibitions when mixing tile shading with debug markers, queries, timestamps, wait events, transform feedback, and feedback-loop layouts.


## `sources/graphics/vulkan-validation-layers/tests/unit/tile_shading_positive.cpp`

- **Purpose**
  - Positive/allowed-path counterpart for tile shading: verifies legal usage patterns pass validation.

- **Important symbols / configuration**
  - Fixture: `class PositiveTileShading : public TileShadingTest`.
  - Defines shared fixture methods:
    - `TileShadingTest::InitBasicTileShading()` (enables required tile-shading features/extensions).
    - `TileShadingTest::InitTileShadingRenderTarget()` (builds tile-shading render pass/framebuffer, supports RP1/RP2 via `tile_shading_rp_config.use_render_pass2`).
  - Positive scenarios include:
    - per-tile execution with secondary command buffers,
    - valid resolve attachment,
    - dynamic rendering with tile-shading info,
    - legal sync/query/timestamp/TF/debug marker placement outside per-tile scope.

- **Dependencies**
  - Same framework/utilities as negative file plus render-target helpers and command-buffer wrappers.

- **Integration role**
  - Establishes “known-good” baselines so failures in negative tests are interpretable as true rule violations, not setup errors.
  - Shared init helpers here underpin many tile-shading tests in both files.

- **Risks**
  - If helper initialization changes, many tests can fail simultaneously.
  - Positive tests mostly assert absence of validation errors implicitly; subtle behavior regressions may pass if not explicitly checked.

- **Study notes**
  - Compare directly with `tile_shading.cpp` to understand boundaries of allowed vs forbidden command ordering.
  - `InitTileShadingRenderTarget()` is the central setup path to understand first when debugging tile-shading tests.


## `sources/graphics/vulkan-validation-layers/tests/unit/tooling.cpp`

- **Purpose**
  - Negative tests for tooling-related APIs, mainly private-data misuse and one diagnostic-checkpoint command-state case.

- **Important symbols / configuration**
  - Fixture: `class NegativeTooling : public VkLayerTest`.
  - Focus areas:
    - `vkCreatePrivateDataSlot*` without `privateData` feature.
    - `vkSetPrivateData` / `vkGetPrivateData` with wrong object types, wrong handles, destroyed handles, cross-device handles, destroyed slot.
    - `vkCmdSetCheckpointNV` called in invalid command-buffer state.
  - Uses Vulkan 1.3 core and EXT entrypoints depending on test.

- **Dependencies**
  - `VK_EXT_private_data`, Vulkan 1.3 core private-data commands, and `VK_NV_device_diagnostic_checkpoints`.

- **Integration role**
  - Validates object-lifetime and object-ownership checks in core/extension tooling paths.
  - Confirms layer catches invalid handle/type combinations, including multi-device scenarios.

- **Risks**
  - Handle-validity tests can be sensitive to mock ICD/platform differences (some tests already gate on `IsPlatformMockICD()`).
  - Changes in object-tracking internals may require VUID expectation updates.

- **Study notes**
  - Useful for understanding distinction between:
    - “wrong object type” vs “bad handle” diagnostics,
    - same-device vs foreign-device handle validation.


## `sources/graphics/vulkan-validation-layers/tests/unit/tooling_positive.cpp`

- **Purpose**
  - Positive validation for tooling-info and private-data workflows (extension and core forms).

- **Important symbols / configuration**
  - Fixture: `class PositiveTooling : public VkLayerTest`.
  - Scenarios:
    - `vkGetPhysicalDeviceToolPropertiesEXT` and core `vkGetPhysicalDeviceToolProperties`.
    - `vkCreate/Set/Get/DestroyPrivateDataSlot*` for sampler and device objects.
  - Uses `m_errorMonitor->SetError(...)` to fail manually if expected data is missing/mismatched.

- **Dependencies**
  - `VK_EXT_tooling_info`, `VK_EXT_private_data`, and Vulkan 1.3 core private-data/tooling commands.

- **Integration role**
  - Confirms baseline valid API behavior and expected visibility of validation layer/tool metadata.

- **Risks**
  - Tool enumeration checks are environment-sensitive (layer presence/configuration).
  - Loop compares `tool_properties[0].name` inside an index loop; functionally often fine if first entry is expected, but it weakens search correctness if ordering changes.

- **Study notes**
  - Good quick reference for canonical private-data lifecycle usage in tests.
  - Mock ICD skips are expected and intentional.


## `sources/graphics/vulkan-validation-layers/tests/unit/transform_feedback.cpp`

- **Purpose**
  - Broad negative coverage for `VK_EXT_transform_feedback`: feature gating, command ordering/state machine, parameter bounds, buffer usage/memory validity, pipeline compatibility, render-pass/subpass interactions, and runtime SPIR-V constraints.

- **Important symbols / configuration**
  - Fixture: `class NegativeTransformFeedback : public VkLayerTest` with helper `InitBasicTransformFeedback()`.
  - Shader seed: `kXfbVsSource` SPIR-V ASM with `OpExecutionMode Xfb`.
  - Major command families tested:
    - `CmdBindTransformFeedbackBuffersEXT`
    - `CmdBeginTransformFeedbackEXT`
    - `CmdEndTransformFeedbackEXT`
    - `CmdDrawIndirectByteCountEXT`
  - Includes dynamic-SPIR-V generation to trigger limits (`XfbStride`, `Stream`, `Offset`, `OpEmitStreamVertex`, per-stream data limits).

- **Dependencies**
  - `VK_EXT_transform_feedback`, optional `geometryShader`, `geometryStreams`, `maintenance7`, dynamic rendering features.
  - Pipeline helpers, shader ASM compiler path (`VkShaderObj::CreateFromASM`), command-buffer and render-pass framework wrappers.

- **Integration role**
  - Core regression suite for transform-feedback validation logic and shader-interface rules.
  - Bridges command validation with pipeline/shader validation (runtime SPIR-V VUIDs).

- **Risks**
  - Highly property-dependent (`maxTransformFeedback*` limits) and thus device/profile variability can alter exercised branches.
  - Dynamic SPIR-V construction is powerful but complex; easier to break when spec/property semantics shift.
  - Some tests intentionally collect multiple expected/unexpected VUIDs, which can become fragile with validator refactors.

- **Study notes**
  - Read in layers:
    1. feature/state-machine tests,
    2. argument bounds/usage tests,
    3. render-pass and command-buffer interaction tests,
    4. runtime SPIR-V limit/decoration tests.
  - This file is a strong map of transform-feedback invariants enforced by the validation layers.

