# Research: sources/graphics/vulkan-validation-layers/tests/unit/vertex_input_positive.cpp

Source group: `group-022165-d8c356c8b375`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/vertex_input.cpp`

**Purpose**
- Negative test suite for vertex-input validation, focused on ensuring the layer emits the exact expected VUIDs/warnings for invalid pipeline state, dynamic state, buffer bindings, and shader-input compatibility.

**Important symbols/configuration**
- `class NegativeVertexInput : public VkLayerTest`
- Heavy use of `CreatePipelineHelper::OneshotTest(...)` for compact “configure once, expect VUID(s)” checks.
- Core validators exercised through:
  - `VkVertexInputBindingDescription` / `VkVertexInputAttributeDescription`
  - `VkVertexInputBindingDivisorDescription` + `VkPipelineVertexInputDivisorStateCreateInfo`
  - Dynamic state paths: `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT`, `VK_DYNAMIC_STATE_VERTEX_INPUT_BINDING_STRIDE`
- Extension/feature gates repeatedly used:
  - `VK_EXT/KHR_vertex_attribute_divisor`, `VK_EXT_vertex_input_dynamic_state`
  - `VK_EXT_extended_dynamic_state`, `VK_EXT_provoking_vertex`
  - robustness/null-descriptor and 64-bit shader input feature toggles
- VUID strings are hard-coded expectations, including multi-error scenarios.

**Dependencies**
- `../framework/layer_validation_tests.h`
- `../framework/pipeline_helper.h`
- `error_message/log_message_type.h`
- Framework objects: `m_device`, `m_command_buffer`, `m_errorMonitor`, `VkShaderObj`, `vkt::Buffer`.

**Integration role**
- Acts as regression coverage for the vertex-input validator across:
  - Pipeline creation-time checks
  - Draw-time state validation (bound buffers, alignment/stride, dynamic rebinding)
  - Shader interface matching (missing attrs, type mismatch, struct/array/matrix/SPIR-V edge cases)
- Complements positive suite to prevent over-validation.

**Risks**
- Highly VUID-string-coupled: spec renumbering or message routing changes can break many tests.
- Capability-dependent skips can hide regressions on limited CI hardware.
- Large EXT/KHR duplication increases maintenance drift risk.
- Some tests intentionally expect multiple failures from one setup; ordering/priority changes can cause fragility.

**Study notes**
- Track patterns around `SetDesiredError`, `SetAllowedFailureMsg`, and multi-VUID expectations.
- Compare static vertex input vs dynamic vertex input paths (`vkCmdSetVertexInputEXT`).
- Useful anchor topics: divisor semantics, 64-bit location consumption, and binding/attribute-to-shader interface mapping.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/vertex_input_positive.cpp`

**Purpose**
- Positive/acceptance suite for vertex-input behavior: validates that legal edge cases do not produce false positives.

**Important symbols/configuration**
- `class PositiveVertexInput : public VkLayerTest`
- Similar helper stack (`CreatePipelineHelper`, `VkShaderObj`) but oriented to successful pipeline creation/draw.
- Covers accepted tricky cases:
  - Matrix/array/struct vertex inputs, including SPIR-V assembly-only interface layouts
  - 64-bit attribute compatibility and multi-location consumption
  - Non-linear bindings, dynamic state rebinding, stride override interactions
  - Extension-enabled relaxations (`nullDescriptor`, maintenance9, vertexAttributeRobustness, legacy vertex attributes)
- Uses explicit feature/extension gating to confirm behavior only when enabled.

**Dependencies**
- `vulkan_core.h`
- `../framework/layer_validation_tests.h`
- `../framework/pipeline_helper.h`
- `../framework/render_pass_helper.h`
- `test_framework.h`

**Integration role**
- Counterbalance to `vertex_input.cpp`: confirms validator permissiveness for valid-but-nontrivial usage patterns.
- Protects against regressions where fixes for negative cases become over-restrictive.

**Risks**
- Some tests rely on nuanced spec interpretations (component slicing, extra provided components, robustness interactions); spec clarifications can force updates.
- Device feature variability causes skip-heavy execution on some platforms, reducing effective coverage.
- Naming overlap with negative tests can make pairwise intent tracking harder during maintenance.

**Study notes**
- Read in tandem with negative tests for each theme (divisor, dynamic stride, missing attributes, struct/block locations).
- Pay attention to extension-mediated behavior flips: same setup can be invalid in negative suite and valid here with feature gates.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/video.cpp`

**Purpose**
- Large negative validation suite for Vulkan video APIs, spanning session creation, memory binding, coding scope, protected-content rules, profile compatibility, query semantics, and best-practices warnings.

**Important symbols/configuration**
- `class NegativeVideo : public VkVideoLayerTest`
- `class NegativeVideoBestPractices` tests warning-layer behavior.
- Central abstractions:
  - `VideoConfig` (profile/caps/format/session parameters)
  - `VideoContext` (session, params, resources, command buffer, query pools)
  - `VideoDPB` for reference picture resources
- Common validation mechanisms:
  - `m_errorMonitor->SetDesiredError(...)`
  - explicit VUID checks for create/bind/begin/end/control/query paths
- Broad coverage of optional features/extensions:
  - `videoMaintenance1/2`, protected memory, inline queries/session params
  - result-status-only queries, device-address query-copy commands.

**Dependencies**
- `../framework/video_objects.h`
- `utils/math_utils.h` (e.g., bit counting in query-result-size checks)
- Vulkan video KHR APIs via framework wrappers (`vk::...`).

**Integration role**
- Core conformance/regression guard for the video validation subsystem.
- Exercises both API-usage correctness and state-machine sequencing across command recording/submission.
- Includes best-practices channel tests, not just hard errors.

**Risks**
- Very hardware/profile dependent; many tests are gated by codec/profile/queue capabilities, so practical coverage varies widely.
- Heavy reliance on exact VUID mapping and nuanced profile compatibility rules makes maintenance sensitive to spec evolution.
- Potential guard-logic fragility in some queue-family selection branches can accidentally skip intended coverage if conditions are inverted.

**Study notes**
- Follow `VideoConfig` selection filters first; most test intent depends on capability shaping.
- Group tests mentally by lifecycle:
  - profile/query of capabilities
  - session/session-params creation
  - memory requirements/binding
  - begin/control/end coding
  - query interaction and result retrieval
- Compare hard-error tests vs `NegativeVideoBestPractices` warning tests to understand validator policy layers.

