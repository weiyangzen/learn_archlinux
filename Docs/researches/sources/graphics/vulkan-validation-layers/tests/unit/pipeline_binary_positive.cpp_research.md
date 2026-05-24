# Research: sources/graphics/vulkan-validation-layers/tests/unit/pipeline_binary_positive.cpp

Source group: `group-022144-20985fad2be2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/pipeline.cpp`

**Purpose**
- Large negative-test suite for pipeline validation across creation-time and command-time checks (graphics + compute), including core Vulkan and many extension/feature-gated paths.

**Important symbols/configuration**
- `class NegativePipeline : public VkLayerTest`
- Core harness patterns: `RETURN_IF_SKIP(Init...)`, `InitRenderTarget(...)`, `m_errorMonitor->SetDesiredError(...)`, `VerifyFound()`.
- Heavy use of helpers: `CreatePipelineHelper`, `CreateComputePipelineHelper`, `RenderPassSingleSubpass`, `OneOffDescriptorSet`, `vkt::Buffer/Image/View/PipelineLayout`.
- Frequent API/feature gating: `SetTargetApiVersion`, `AddRequiredExtensions`, `AddOptionalExtensions`, `AddRequiredFeature`.
- `CreatePipelineHelper::OneshotTest(...)` is the dominant one-off validation pattern.

**Dependencies**
- Vulkan headers (`vulkan_core.h`) plus internal framework headers:
  - `layer_validation_tests.h`
  - `pipeline_helper.h`
  - `descriptor_helper.h`
  - `render_pass_helper.h`
  - `shader_helper.h`
- Some tests depend on profile-layer hooks (`LoadDeviceProfileLayer`) to mutate limits/format features.

**Integration role**
- Acts as broad regression net for pipeline VUID coverage: bad handles, wrong bind point, render pass compatibility, dynamic rendering constraints, descriptor/pipeline layout mismatch, extension-specific state validation, and draw/dispatch-time pipeline state requirements.
- Includes issue-driven regressions (explicit issue links in comments), helping prevent reintroducing known validation bugs.

**Risks**
- Very brittle to spec/VUID churn and message-string changes (some tests match exact VUIDs, others match text fragments).
- Coverage is highly environment-dependent due to many conditional skips (feature/property/extension/platform gates).
- High complexity in a single file makes maintenance and root-cause debugging slower.
- Some tests intentionally stack multiple expected errors in one command path, which can become sensitive to validation ordering changes.

**Study notes**
- Best read by theme, not linearly: bind/use errors, pipeline-create state rules, renderpass/dynamic-rendering compatibility, extension-specific blocks, then pipeline flags/caches/binaries interactions.
- Track `OneshotTest` call sites first; they show concise “mutate one field -> expected VUID” patterns useful for adding new tests.


## `sources/graphics/vulkan-validation-layers/tests/unit/pipeline_advanced_blend.cpp`

**Purpose**
- Negative coverage focused on `VK_EXT_blend_operation_advanced` pipeline rules.

**Important symbols/configuration**
- `class NegativePipelineAdvancedBlend : public VkLayerTest`
- Property probes via `VkPhysicalDeviceBlendOperationAdvancedPropertiesEXT`.
- Advanced blend state structs:
  - `VkPipelineColorBlendAttachmentState`
  - `VkPipelineColorBlendStateCreateInfo`
  - `VkPipelineColorBlendAdvancedStateCreateInfoEXT`
- Key scenarios: invalid advanced ops, independent-blend restrictions, max advanced-blend attachment count (render pass + dynamic rendering), unsupported advanced-blend properties.

**Dependencies**
- `layer_validation_tests.h`, `pipeline_helper.h`
- Runtime dependence on device-reported advanced-blend properties.

**Integration role**
- Concentrated VUID coverage for advanced-blend constraints (`advancedBlendAllOperations`, `advancedBlendIndependentBlend`, `advancedBlendMaxColorAttachments`, overlap/premultiplied property rules).

**Risks**
- Property-gated skips can hide regressions on devices that support “too much” (tests become no-op).
- Some failures combine advanced-blend and generic attachment-count/render-pass checks, so expected error sets may shift with validation ordering.

**Study notes**
- Understand three property axes first: `advancedBlendAllOperations`, `advancedBlendIndependentBlend`, `advancedBlendMaxColorAttachments`; they explain nearly all branching in this file.


## `sources/graphics/vulkan-validation-layers/tests/unit/pipeline_binary.cpp`

**Purpose**
- Negative tests for `VK_KHR_pipeline_binary` lifecycle and creation contracts, including allocator consistency, capture-data requirements, and `pNext` legality.

**Important symbols/configuration**
- `class NegativePipelineBinary : public VkLayerTest`
- Main structs/APIs:
  - `VkPipelineCreateInfoKHR`, `VkPipelineBinaryKeyKHR`, `vk::GetPipelineKeyKHR`
  - `VkPipelineBinaryCreateInfoKHR`, `VkPipelineBinaryHandlesInfoKHR`, `vk::CreatePipelineBinariesKHR`
  - `VkReleaseCapturedPipelineDataInfoKHR`, `vk::ReleaseCapturedPipelineDataKHR`
  - `VkPipelineBinaryInfoKHR`, `vk::DestroyPipelineBinaryKHR`
  - `VkPipelineCreateFlags2CreateInfo` with `VK_PIPELINE_CREATE_2_CAPTURE_DATA_BIT_KHR`
- Coverage includes both compute and graphics pipeline creation paths.

**Dependencies**
- `layer_validation_tests.h`, `pipeline_helper.h`
- Requires multiple feature/extension combos (`maintenance5`, `pipelineBinaries`, sometimes `pipelineCreationCacheControl`).

**Integration role**
- Validates strict state-machine behavior for binary capture/release/use and checks invalid flag/chain combinations that should be rejected by validation.

**Risks**
- Highly dependent on extension support and runtime properties (e.g., internal cache behavior); many branches skip.
- Allocator-matching tests are sensitive to object ownership semantics and can be implementation-fragile if helper behavior changes.
- Complex chained `pNext` permutations can become stale as spec language evolves.

**Study notes**
- Follow the intended binary workflow to reason about failures:
  1. Create pipeline with capture-data flag.
  2. Export binaries (`CreatePipelineBinariesKHR`).
  3. Optionally release captured data.
  4. Re-import binaries via `VkPipelineBinaryInfoKHR` during pipeline creation.
- Most negative cases break exactly one step or one ownership rule in that flow.


## `sources/graphics/vulkan-validation-layers/tests/unit/pipeline_binary_positive.cpp`

**Purpose**
- Positive-path companion for pipeline binary feature: proves valid flows succeed (no false-positive validation errors).

**Important symbols/configuration**
- `class PositivePipelineBinary : public VkLayerTest`
- Tests cover:
  - Create binary handles from a pipeline.
  - Extract binary data + key and recreate binaries from raw data.
  - Recreate pipelines from binaries (`VkPipelineBinaryInfoKHR` in `pNext`).
  - `GetPipelineKeyKHR` with pipeline info and global (`nullptr`) usage.
  - End-to-end draw using a pipeline created from binaries.

**Dependencies**
- Same framework helpers as negative file.
- Requires `maintenance5` + `pipelineBinaries`; draw test needs render-target setup and non-MockICD path.

**Integration role**
- Guards against over-validation by ensuring canonical binary workflows remain accepted.
- Serves as executable reference for how this extension is expected to be used in tests.

**Risks**
- Assumptions about binary count can be narrow in some tests (explicit single-binary expectation in one path; fixed-size arrays in draw test path sized to 2).
- Heavy dependence on driver behavior for binary export/import means potential portability gaps across ICDs.

**Study notes**
- Use this file as the “known good” baseline when debugging failures in `pipeline_binary.cpp`; it demonstrates the same APIs in valid order with successful outcomes.

