# Research: sources/graphics/vulkan-validation-layers/tests/unit/debug_printf_shader_debug_info.cpp

Source group: `group-022114-1579332664d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/debug_extensions.cpp`

**Purpose**
- Negative coverage for debug-related Vulkan extensions (`VK_EXT_debug_report`, `VK_EXT_debug_marker`, `VK_EXT_debug_utils`).
- Verifies validation messages include debug object names/labels and that invalid usage triggers expected VUIDs.

**Important symbols / configuration**
- Test fixture: `NegativeDebugExtensions : VkLayerTest`.
- Common setup knobs: `AddRequiredExtensions(...)`, `RETURN_IF_SKIP(Init())`, `IsPlatformMockICD()` guards.
- Heavy use of `m_errorMonitor->SetDesiredError(...)` / `SetDesiredErrorRegex(...)` to assert exact validation behavior.
- Callback plumbing via `DebugUtilsLabelCheckData`, `DebugUtilsCallback`, and custom lambdas for label/message inspection.

**Dependencies**
- Test framework wrappers: `vkt::Buffer`, `vkt::DeviceMemory`, `vkt::CommandPool`, `vkt::Swapchain`, etc.
- Vulkan debug entry points: `vk::SetDebugUtilsObjectNameEXT`, `vk::DebugMarkerSetObjectNameEXT`, `vk::DebugMarkerSetObjectTagEXT`, label commands, messenger APIs.
- Surface/swapchain helpers for swapchain-image debug marker cases.

**Integration role**
- Acts as regression net for object-tracker, parameter validation, and message formatting paths in validation layers.
- Confirms cross-object/device ownership errors and command-buffer label-stack validation timing (record-time vs submit-time).

**Risks**
- Mock ICD skip paths reduce coverage for handle/name realism.
- Some assertions rely on precise message text; fragile against wording changes.
- Multi-layer interactions (core/object_tracker/parameter_validation) can make failures noisy and harder to localize.

**Study notes**
- Good map of VUID families for debug naming/tagging (`0149x`, `0258x`, `07874`, `01912/01913`, etc.).
- `LayerInfoMessages` is useful for startup-status diagnostics behavior (info/perf warning emission).
- `SetDeviceHandle` and `MultiObjectBindImage` emphasize enriched diagnostics with object names/counts.


## `sources/graphics/vulkan-validation-layers/tests/unit/debug_extensions_positive.cpp`

**Purpose**
- Positive-path companion tests for debug utils/marker APIs: ensures legal usage does **not** trigger validation failures.

**Important symbols / configuration**
- Fixture: `PositiveDebugExtensions : VkLayerTest`.
- Covers valid object naming for `VkBuffer` and `VkDevice`.
- Valid label stack behavior across primary/secondary command buffers and multi-submit patterns.
- Swapchain image debug marker naming/tagging with correct object type (`IMAGE_EXT`).

**Dependencies**
- Same framework helpers as negative file, plus `VK_EXT_debug_utils` and/or `VK_EXT_debug_marker`.
- Uses debug messenger creation mostly as runtime context consistency.

**Integration role**
- Baseline sanity checks preventing over-validation regressions.
- Complements negative tests by proving intended valid paths remain accepted.

**Risks**
- Mostly “no-error” assertions; weaker at catching subtle output formatting regressions.
- Some scenarios are minimal and may miss edge combinations covered in negative suite.

**Study notes**
- Useful as canonical examples of correct debug naming and label pairing sequences.
- Compare directly with negative variants to understand exact failure boundaries.


## `sources/graphics/vulkan-validation-layers/tests/unit/debug_printf_ray_tracing.cpp`

**Purpose**
- Validates GPU-AV Debug Printf behavior in ray tracing pipelines, including GLSL and Slang multi-entrypoint shaders.
- Ensures emitted printf messages and invocation counts match expected ray traversal behavior.

**Important symbols / configuration**
- Fixture: `NegativeDebugPrintfRayTracing : DebugPrintfTests` (despite name, many tests are functional/positive checks).
- `InitFrameworkWithPrintfBufferSize(...)` configures layer settings:
  - `printf_enable = true`
  - `printf_buffer_size` custom size
- Required RT stack: `VK_KHR_ray_tracing_pipeline`, acceleration structure, buffer device address; some tests add maintenance1 + indirect2 feature.
- Uses `vkt::rt::Pipeline`, AS blueprints (`tlas`/`blas`), descriptor writes, `CmdTraceRaysKHR`, `CmdTraceRaysIndirect2KHR`.
- Tracks invocation counts with host-visible storage `debug_buffer` + atomic increments in shaders.

**Dependencies**
- GPU-AV/printf framework helpers (`gpu_av_helper.h`), RT helpers (`ray_tracing_objects.h`), descriptor helpers.
- Slang support gate: `CheckSlangSupport()` for multi-entrypoint scenarios.

**Integration role**
- Regression coverage for debug printf instrumentation in complex RT execution graphs:
  - multiple raygen/miss/closest-hit entrypoints
  - recursive `TraceRay` from closest-hit
  - direct vs indirect trace commands
  - deferred pipeline build path

**Risks**
- Geometric hit/miss assumptions are partly implicit (noted by in-code TODO), so behavior may be scene-sensitive.
- High message volume; depends on buffer sizing and deterministic ordering/counting.
- Runtime-heavy; potential flakiness on constrained or divergent RT implementations.

**Study notes**
- Strong reference for expected shader invocation multiplicities and how they translate into message counts.
- Slang single-module multi-entrypoint tests are key for regression tied to issue `#9559`.
- Cross-check via both error monitor messages and mapped counter buffer is a robust validation pattern.


## `sources/graphics/vulkan-validation-layers/tests/unit/debug_printf_shader_debug_info.cpp`

**Purpose**
- Verifies verbose debug-printf metadata quality: pipeline/shader object identity, source line mapping, command index, stage-specific context.

**Important symbols / configuration**
- Fixture: `NegativeDebugPrintfShaderDebugInfo : DebugPrintfTests`.
- Layer setting forced on:
  - `printf_verbose = true` via `VkLayerSettingsCreateInfoEXT`.
- Core checks:
  - object naming propagation (`PipelineHandle`, `ShaderObjectHandle`)
  - line mapping from SPIR-V `OpLine` and `NonSemantic.Shader.DebugInfo.100 DebugLine`
  - command-buffer dispatch index reporting
  - stage context reporting (`GlobalInvocationID`, fragment coords)
  - multi-entrypoint SPIR-V module stage attribution.
- Contains disabled tests for debug label region text (`DISABLED_DebugLabelRegion1/2`), linked to issue `#8924`.

**Dependencies**
- Pipeline helpers (`CreateComputePipelineHelper`, `CreatePipelineHelper`), shader compilation/SPIR-V assembly paths.
- Optional shader object extension/feature for shader-object-specific test.

**Integration role**
- Ensures debug printf output is actionable for developers, not only present.
- Covers metadata plumbing from shader debug info and command recording context into validation messages.

**Risks**
- String-literal exact match assertions are brittle to formatting changes.
- Handwritten SPIR-V assembly tests are precise but harder to maintain.
- Disabled tests indicate known gaps/instability around debug label region reporting.

**Study notes**
- Best file for understanding “developer ergonomics” expectations of debug printf output.
- Demonstrates both source-level GLSL and low-level SPIR-V debug info paths.


## `sources/graphics/vulkan-validation-layers/tests/unit/descriptor_buffer.cpp`

**Purpose**
- Extensive negative test matrix for `VK_EXT_descriptor_buffer` and related feature interactions.
- Asserts validation layer enforcement for layout flags, binding semantics, descriptor extraction (`vkGetDescriptorEXT`), address/range/alignment, capture-replay, and command usage.

**Important symbols / configuration**
- Fixture: `NegativeDescriptorBuffer : DescriptorBufferTest`.
- Frequent setup path: `InitBasicDescriptorBuffer(...)`; variant paths add extensions/features (`maintenance5/6`, push descriptors, mutable descriptor, inline uniform block, texel buffer alignment, AS, buffer device address, etc.).
- Central state:
  - `descriptor_buffer_properties` (limits/alignment/capabilities)
  - `m_errorMonitor` VUID assertions, often multiple per call.
- Key APIs under test:
  - `vkCmdBindDescriptorBuffersEXT`
  - `vkCmdSetDescriptorBufferOffsetsEXT`
  - `vkCmdBindDescriptorBufferEmbeddedSamplersEXT`
  - `vkGetDescriptorSetLayoutSizeEXT`, `vkGetDescriptorSetLayoutBindingOffsetEXT`
  - `vkGetDescriptorEXT`
  - Opaque capture descriptor data APIs.

**Dependencies**
- Framework abstractions for descriptor sets/layouts/pipelines/buffers/images/samplers.
- Ray tracing objects only for AS-related descriptor/capture tests.
- Spec-driven VUID coverage across many extension combinations.

**Integration role**
- Core conformance/regression shield for descriptor-buffer validation logic.
- Exercises state invalidation boundaries between legacy descriptor sets and descriptor-buffer paths.
- Validates address-to-buffer tracking and edge conditions around identical device addresses/shared memory.

**Risks**
- Large, dense file with many VUID-coupled assertions; sensitive to spec churn and VUID renumbering.
- Some tests are platform-conditional or MockICD-focused, so real-driver coverage can vary.
- High combinatorial complexity increases maintenance burden and potential for brittle assumptions.

**Study notes**
- Read in thematic slices:
  1. Layout/feature gating (`08000`-range rules).
  2. Binding and offsets (`08047+`, `0806x`, `09006`, `1180x`).
  3. `vkGetDescriptorEXT` pointer/type/address/range/alignment correctness (`0801x`-`1227x` and `10894/11364` paths).
  4. Capture-replay and opaque data (`0807x`/`0810x` families).
- Useful for mapping descriptor-buffer spec language directly to practical failing call patterns.

