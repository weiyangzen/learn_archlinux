# Research: sources/graphics/vulkan-validation-layers/tests/unit/ycbcr_positive.cpp

Source group: `group-022171-8fddc6fb808b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/ycbcr.cpp` (NegativeYcbcr)

**Purpose**
- Negative validation suite for YCbCr conversion and multi-planar image rules.
- Verifies that invalid API usage triggers the expected VUIDs across creation, binding, descriptors, copy commands, and shader usage.

**Important symbols / configuration**
- `class NegativeYcbcr : public VkLayerTest`
- Heavy use of:
  - `SetTargetApiVersion(...)`
  - `AddRequiredFeature(vkt::Feature::samplerYcbcrConversion)` and related feature gates
  - `AddRequiredExtensions(...)` for KHR/EXT paths (`bind_memory_2`, `maintenance6`, `shader_object`, DRM modifier, etc.)
  - `m_errorMonitor->SetDesiredError(...)` / `SetUnexpectedError(...)`
- Uses device profile layer hooks:
  - `PFN_vkSetPhysicalDeviceFormatPropertiesEXT`
  - `PFN_vkGetOriginalPhysicalDeviceFormatPropertiesEXT`
  - to force format-feature edge cases.

**Dependencies**
- Test framework wrappers: `vkt::Image`, `vkt::ImageView`, `vkt::SamplerYcbcrConversion`, `vkt::Sampler`, `OneOffDescriptorSet`, `CreatePipelineHelper`.
- Vulkan core + validation VUID mapping.
- Shader compilation paths: GLSL, SPIR-V ASM, Slang in specific tests.

**Integration role**
- Coverage of major invalid YCbCr/multiplane categories:
  - Sampler conversion creation constraints (format, chroma offsets/filter/reconstruction/swizzles).
  - Multiplane image/image-view format and aspect compatibility.
  - Copy/clear/layout/subresource-layout misuse.
  - Disjoint memory binding correctness (`BindImageMemory`, `BindImageMemory2`, plane-specific requirements).
  - Descriptor legality (immutable sampler expectations, mixed YCbCr/non-YCbCr arrays).
  - Runtime shader restrictions (`texelFetch`, `textureGather`, `ConstOffset`, non-uniform indexing).
- Includes disabled/spec-gap documentation tests (useful for tracking unresolved spec/validation behavior).

**Risks**
- Brittle to spec/VUID renumbering and validator message changes.
- Many tests are capability-conditional; coverage varies by device/driver.
- Some tests intentionally allow/expect multiple overlapping errors, which can be fragile across validation-layer refactors.

**Study notes**
- Good map of “what is forbidden” for YCbCr in Vulkan.
- Pay attention to VUID clusters around:
  - conversion create info (`0165x`, `0258x`, `04061`)
  - image/view format constraints (`0641x`, `01586`, `06658`, `12398`)
  - shader runtime checks (`12205`, `12206`, `10718`).
- Device profile layer manipulation is key to testing otherwise hard-to-reach feature-bit combinations.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/ycbcr_positive.cpp` (PositiveYcbcr)

**Purpose**
- Positive/regression suite ensuring valid YCbCr and multi-planar usage passes validation.
- Complements `ycbcr.cpp` by proving legal patterns for APIs that are easy to over-restrict.

**Important symbols / configuration**
- `class PositiveYcbcr : public VkLayerTest`
- Common setup:
  - `SetTargetApiVersion(...)` (1.1/1.2/1.3 depending on case)
  - `AddRequiredFeature(...)` / `AddRequiredExtensions(...)`
  - `RETURN_IF_SKIP(Init())`
- Representative valid-path tests:
  - `PlaneAspectNone` for `vkGetDeviceImageMemoryRequirements`.
  - Multiplane layout queries, plane copies, disjoint binding via `vk::BindImageMemory2`.
  - Descriptor + draw flows using YCbCr combined image samplers.
  - Descriptor indexing cases that are statically safe (constant/spec-constant indexing).

**Dependencies**
- Same internal helpers/framework as negative file.
- `spirv-tools` include used for SPIR-V assembly test shaders.
- Maintenance6 used where descriptor count limits/layout tracking are relevant.

**Integration role**
- Guards against false positives in validation:
  - legal multiplane copy/layout transitions,
  - valid descriptor setup for YCbCr,
  - accepted shader ops like `texture`, `textureSize`, `textureQueryLevels`,
  - valid image format list compatibility combinations.
- Ties to historical regressions/issues (`#2530`, `#7903`, `#10598`) as concrete reproducibility anchors.

**Risks**
- Positive tests may silently skip on unsupported hardware features/formats, reducing effective exercised surface.
- Some coverage depends on extension/property availability (e.g., maintenance6), so CI matrix breadth matters.

**Study notes**
- Use this file as the “allowed behavior baseline” when changing descriptor/image validation.
- The pair `ycbcr.cpp` + `ycbcr_positive.cpp` acts as a spec-boundary test matrix: invalid edge checks vs. legal counterexamples.

