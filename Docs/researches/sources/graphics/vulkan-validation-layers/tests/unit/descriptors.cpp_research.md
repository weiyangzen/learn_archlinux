# Research: sources/graphics/vulkan-validation-layers/tests/unit/descriptors.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/tests/unit/descriptors.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/descriptors.cpp/chunk-40421885fa9d-00001-of-00002_research.md` |
| 2 | 262144-307126 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/descriptors.cpp/chunk-40421885fa9d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-40421885fa9d-00001-of-00002`

## `sources/graphics/vulkan-validation-layers/tests/unit/descriptors.cpp` (chunk `00001/00002`)
### Purpose
- Large negative-test suite for Vulkan descriptor validation behavior in ValidationLayers.
- Verifies that invalid API usage triggers the expected VUIDs/warnings across descriptor pool, set layout, allocation, update, bind, and lifetime/synchronization paths.

### Important symbols/configuration
- `class NegativeDescriptors : public VkLayerTest` is the test fixture.
- Test gating pattern:
  - `RETURN_IF_SKIP(Init())`, `SetTargetApiVersion(...)`
  - `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`
  - frequent `GTEST_SKIP()` for unsupported limits/features.
- Validation oracle pattern:
  - `m_errorMonitor->SetDesiredError(...)` / `SetDesiredWarning(...)` / `VerifyFound()`
  - heavily VUID-driven (exact string checks).
- Core helper objects:
  - `OneOffDescriptorSet`, `vkt::DescriptorPool`, `vkt::DescriptorSetLayout`, `vkt::PipelineLayout`
  - `CreatePipelineHelper`, `CreateComputePipelineHelper`
  - `vkt::Buffer`, `vkt::Image`, `vkt::ImageView`, `vkt::Sampler`
  - command recording/submission via `m_command_buffer`, `m_default_queue`.
- Prominent tested feature areas in this chunk:
  - pool/set allocation limits and type mismatches
  - dynamic offsets and alignment/range bounds
  - descriptor write/copy validity (null handles, bad bindings, array overruns)
  - immutable samplers, input attachments, image layout compatibility
  - descriptor/resource lifetime invalidation (destroyed buffer/image/view/sampler after binding)
  - mutable descriptors (`VK_EXT_mutable_descriptor_type`)
  - inline uniform blocks (`VK_EXT_inline_uniform_block`)
  - descriptor indexing flags (`VK_EXT_descriptor_indexing`)
  - host-only descriptor pools/layouts
  - render-pass attachment vs descriptor image subresource overlap hazards.

### Dependencies
- Vulkan core: `<vulkan/vulkan_core.h>`.
- Validation test framework and wrappers:
  - `../framework/layer_validation_tests.h`
  - `../framework/pipeline_helper.h`
  - `../framework/descriptor_helper.h`
  - `../framework/render_pass_helper.h`
  - `../framework/ray_tracing_objects.h`
  - `generated/vk_function_pointers.h`, `utils/cast_utils.h`.

### Integration role
- Acts as conformance/regression coverage for descriptor-related validation logic.
- Protects against regressions in VUID mapping, feature-gated checks, and draw/dispatch-time hazard detection.
- Serves as executable spec examples for expected behavior under many extension/version combinations.

### Risks and maintenance concerns
- High brittleness to spec/VUID renumbering and message-text changes.
- Vendor/driver variability causes skips and disabled cases (`DISABLED_*` tests), reducing continuous coverage for some hazards.
- Very large monolithic file raises review and refactor difficulty.
- Some tests intentionally rely on warning paths (legacy/compat behavior), which can change with validation policy.

### Study notes
- Read by thematic clusters rather than test-by-test:
  - allocation/pool invariants
  - descriptor write/copy structural validity
  - bind-time compatibility (`pipeline layout`, `set range`, `dynamic offsets`)
  - lifetime invalidation from destroyed resources
  - extension-specific rules (indexing, mutable, inline uniform).
- Track repeated VUID families (`0031x`, `0197x`, `08600`, `08114`, etc.) to map spec sections quickly.
- This chunk is partial and ends mid-test (`IncompatibleDescriptorFlagsWithBindingFlags`), so final conclusions on file-level completeness should wait for chunk `00002/00002`.

### Chunk 2: `chunk-40421885fa9d-00002-of-00002`

## `sources/graphics/vulkan-validation-layers/tests/unit/descriptors.cpp` (chunk `...00002-of-00002`)

### Purpose
This chunk is a dense set of `TEST_F(NegativeDescriptors, ...)` cases that verify descriptor-related validation failures (and warnings) across allocation, update, binding, pipeline-layout compatibility, templates, immutable samplers, and acceleration-structure descriptor paths.

### Important symbols and configuration
- Test harness pattern:
  - `SetTargetApiVersion(...)`
  - `AddRequiredExtensions(...)` / `AddRequiredFeature(...)`
  - `RETURN_IF_SKIP(Init())`
  - `m_errorMonitor->SetDesiredError(...)` / `SetDesiredWarning(...)` / `VerifyFound()`
- Core helper/wrapper types:
  - `OneOffDescriptorSet`, `vkt::DescriptorPool`, `vkt::DescriptorSetLayout`, `vkt::PipelineLayout`
  - `vkt::DescriptorUpdateTemplate`, `vkt::Buffer`, `vkt::Image`, `vkt::Sampler`
  - `CreateComputePipelineHelper`, `VkShaderObj`
- Major validation targets (examples):
  - Inline uniform block limits (`maxInlineUniformTotalSize`, per-stage/per-set limits)
  - Pool/layout type mismatch on allocation (`WrongType` warning path)
  - Push descriptors missing info (`vkCmdPushDescriptorSetKHR`)
  - Mutable descriptor support query misuse (`vkGetDescriptorSetLayoutSupport`)
  - Empty layout write (`dstBinding` invalid)
  - Descriptor set layout compatibility with differing immutable samplers (`00358`, dispatch-time `08600`)
  - Invalid alignment/offset via normal writes and template writes (`00328`)
  - Acceleration structure descriptor update misuse (`02382`, `03579`, `03580`, arraylength)
  - Invalid handles via template updates (buffer, view, sampler, image view)
  - NV partitioned AS type mismatch vs layout expectation (`00319`)

### Dependencies
- Vulkan core versions 1.1/1.2/1.3 behavior gates.
- Extension/feature coverage:
  - `VK_KHR_push_descriptor`
  - `VK_EXT_mutable_descriptor_type`
  - `VK_KHR_descriptor_update_template`
  - `VK_KHR_acceleration_structure` + `VK_KHR_buffer_device_address`
  - `VK_NV_partitioned_acceleration_structure`
  - `VK_KHR_maintenance4`
  - `samplerFilterMinmax`, `inlineUniformBlock`, etc.
- Relies on validation-layer VUID strings and warning IDs as expected outputs.

### Integration role
This chunk acts as regression protection for descriptor validation logic, especially edge conditions where descriptor metadata, immutable sampler identity, template payload shape, or feature-specific descriptor types interact. It covers both API entry-point validation and command-time binding/dispatch validation.

### Risks / fragility
- High coupling to exact VUID/warning strings; spec or layer message updates can break tests without behavior regressions.
- Device-limit-dependent logic (`maxInlineUniformTotalSize`, per-stage counts) can be sensitive across implementations.
- Some tests intentionally allow secondary failures (`SetAllowedFailureMsg`), which can mask unexpected extra diagnostics.
- Handle-lifetime/destruction scenarios (maintenance4 variants) are subtle and easy to misinterpret when modifying tests.

### Study notes
- Treat this file as a catalog of “how to force specific descriptor VUIDs.”
- Compare paired paths: direct `vkUpdateDescriptorSets` vs `vkUpdateDescriptorSetWithTemplate`.
- The immutable-sampler compatibility tests are key for understanding “identically defined” layout matching versus handle equality.
- Acceleration-structure tests demonstrate correct/incorrect `pNext` payload contracts and count semantics.
