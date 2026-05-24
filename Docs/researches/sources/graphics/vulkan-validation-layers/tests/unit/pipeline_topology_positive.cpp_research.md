# Research: sources/graphics/vulkan-validation-layers/tests/unit/pipeline_topology_positive.cpp

Source group: `group-022145-3c62a590f130`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/pipeline_layout.cpp`

- **Purpose**
  - Negative tests for pipeline layout validation, mainly descriptor limit accounting, descriptor/shader interface matching, push descriptor constraints, and inline uniform block edge cases.
- **Important symbols/config**
  - `class NegativePipelineLayout : public VkLayerTest`
  - Helper struct/function: `ExcessDescriptorData`, `test_excess_descriptors(...)`
  - Frequent VUID assertions around `VkPipelineLayoutCreateInfo` (`03016`-`03043`, `03566`, `00286`, etc.) and pipeline layout/shader linkage (`07988`, `07990`, `10391`).
  - Extension/feature gates: descriptor indexing, maintenance3, fragment density map 2, push descriptor, mutable descriptor type, inline uniform block.
- **Dependencies**
  - Test framework wrappers (`VkLayerTest`, `CreatePipelineHelper`, `CreateComputePipelineHelper`, `OneOffDescriptorSet`, `vkt::*` RAII handles).
  - Vulkan property queries via `GetPhysicalDeviceProperties2(...)`.
  - Shader snippets in GLSL/SPIR-V ASM to trigger layout/type accessibility checks.
- **Integration role**
  - Exercises core validation’s descriptor accounting logic across per-stage, overall, and update-after-bind paths; catches regressions in VUID routing and shader-resource interface validation.
- **Risks**
  - Limit arithmetic and assumptions can be device-dependent (several conditional skips and conditional expected VUIDs).
  - Some cases rely on nuanced SPIR-V interpretation (e.g., combined image/sampler split usage, inline uniform block arrays).
  - Potential fragility if VUID mappings or extension interactions evolve.
- **Study notes**
  - This file is a map of descriptor-limit rule coverage: sampler/uniform/storage/image/input-attachment, static vs update-after-bind, and type/accessibility mismatches.
  - `test_excess_descriptors` centralizes repeated setup and is key to understanding multi-layout aggregation behavior.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/pipeline_layout_positive.cpp`

- **Purpose**
  - Positive regression test for a known descriptor interpretation corner case: separate `SAMPLED_IMAGE` and `SAMPLER` declarations sharing a binding that should be accepted as `COMBINED_IMAGE_SAMPLER`.
- **Important symbols/config**
  - `class PositivePipelineLayout`
  - Single test: `DescriptorTypeMismatchNonCombinedImageSampler`
  - Uses fragment SPIR-V ASM with same set/binding decorated for image + sampler.
- **Dependencies**
  - `CreatePipelineHelper`, `OneOffDescriptorSet`, `VkShaderObj`.
- **Integration role**
  - Guards against false-positive layout/type mismatch errors when HLSL-style lowering produces split declarations.
- **Risks**
  - Narrow scope; only covers one acceptance pattern.
- **Study notes**
  - Best read alongside the negative counterpart in `pipeline_layout.cpp` to see allowed vs disallowed descriptor typing patterns.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/pipeline_positive.cpp`

- **Purpose**
  - Broad positive coverage for graphics/compute pipeline creation and usage across many extensions, dynamic states, ignored-pointer paths, shader module identifier flows, and runtime command usage.
- **Important symbols/config**
  - `class PositivePipeline`
  - High-value themes:
    - Descriptor usage acceptance (`MissingDescriptorUnused`, combined-image-sampler partial consumption).
    - Robustness with ignored state pointers and rasterizer discard.
    - Dynamic rendering / tile image / extended dynamic state / shader module identifier / maintenance5 / portability-adjacent behavior.
    - Validation-layer settings toggles (`check_shaders` disabled scenarios).
- **Dependencies**
  - Core test helpers (`CreatePipelineHelper`, `CreateComputePipelineHelper`, `RenderPassSingleSubpass`, `vkt::*` resource wrappers).
  - Extensive extension/feature gating.
  - Command buffer execution to ensure no runtime validation issues after successful creation.
- **Integration role**
  - Acts as non-regression safety net for “must-accept” pipeline configurations, especially where spec says fields are ignored or dynamic state legalizes omitted static state.
- **Risks**
  - Very broad file; failures may be hard to triage quickly without categorizing by extension/state domain.
  - Some tests depend on uncommon features/extensions and may skip on many platforms, reducing effective coverage per run.
- **Study notes**
  - Organize mentally by domains: descriptor interface, dynamic state nullability/ignored fields, extension-specific pipeline structures, and shader-validation-disable behavior.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/pipeline_topology.cpp`

- **Purpose**
  - Negative tests for topology/rasterization constraints: invalid polygon modes, point-size requirements, primitive restart legality, adjacency/patch-list restrictions, and dynamic topology draw-time validity.
- **Important symbols/config**
  - `class NegativePipelineTopology`
  - Shared shader constant: `NoPointSizeVertShader`.
  - Key VUID clusters:
    - Polygon mode support (`01507`, `01414`)
    - Point-list point-size requirements (`08773`, draw-time `10748`)
    - Primitive restart/topology restrictions (`06252`, `06253`, `00429`, `00430`, `09637`, `10909`)
    - Patch-list topology validity (`08889`, `10286`, `10747`)
- **Dependencies**
  - `CreatePipelineHelper`, dynamic state commands (`vk::CmdSetPrimitiveTopologyEXT`, `vk::CmdSetPrimitiveRestartEnableEXT`), extension property queries.
- **Integration role**
  - Verifies both create-time and draw-time topology validation paths, including interactions with dynamic state and `dynamicPrimitiveTopologyUnrestricted`.
- **Risks**
  - Behavior is sensitive to optional extension properties; many tests bifurcate on queried capabilities.
- **Study notes**
  - Distinguish tests that fail at pipeline creation from those that intentionally create valid pipelines and fail at draw time via dynamic state changes.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/pipeline_topology_positive.cpp`

- **Purpose**
  - Positive topology/rasterization tests ensuring legal point-size/topology combinations pass, including dynamic topology usage and maintenance5 relaxations.
- **Important symbols/config**
  - `class PositivePipelineTopology`
  - Coverage includes:
    - Point-size writes via function, loose builtin variable, struct member access chain.
    - Geometry/tessellation combinations with point-list.
    - Dynamic primitive topology within valid topology class.
    - Polygon mode `FILL` acceptance even when non-solid is unavailable.
- **Dependencies**
  - Same core pipeline helpers plus shader sources in GLSL/SPIR-V ASM, dynamic state commands.
- **Integration role**
  - Counterbalances negative topology tests by locking in accepted behavior and preventing over-validation.
- **Risks**
  - Device/feature-gated branches (geometry, tessellation, maintenance4/5, dynamic topology restrictions) may skip often.
- **Study notes**
  - `PointSizeStructMemberWritten` is a nuanced SPIR-V/output-validation case worth revisiting when touching point-size analysis logic.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/portability_subset.cpp`

- **Purpose**
  - Negative validation suite for `VK_KHR_portability_subset`: ensures restricted features/properties produce expected errors across device creation, image/image view/sampler, pipeline state, descriptors, shader capabilities, and instance portability enumeration.
- **Important symbols/config**
  - `class NegativePortabilitySubset`, `class VkPortabilitySubsetTest`
  - Central pattern: query portability features/properties, force specific toggles `VK_FALSE`, then assert corresponding VUIDs (`04450`-`04468`, `06325`-`06327`, `07362`/`07363`, `06559`).
- **Dependencies**
  - Portability feature/property structs:
    - `VkPhysicalDevicePortabilitySubsetFeaturesKHR`
    - `VkPhysicalDevicePortabilitySubsetPropertiesKHR`
  - Standard pipeline/descriptor helpers and runtime shader tests.
- **Integration role**
  - Protects portability-subset conformance boundaries and prevents layers from silently accepting non-portable usage.
- **Risks**
  - Format-dependent tests may hit unrelated VUIDs (explicitly noted in comments, e.g., `02273` unexpected).
  - Some portability constraints are platform/runtime-specific; coverage can vary by environment.
- **Study notes**
  - This file is effectively a portability VUID checklist; useful for tracing which API surface each portability feature flag is supposed to gate.

