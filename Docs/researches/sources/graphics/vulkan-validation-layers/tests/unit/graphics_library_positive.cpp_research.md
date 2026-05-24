# Research: sources/graphics/vulkan-validation-layers/tests/unit/graphics_library_positive.cpp

Source group: `group-022137-337d9b7262fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/graphics_library_positive.cpp`

**Purpose**
- Positive-path regression suite for `VK_EXT_graphics_pipeline_library` (GPL): verifies many legal GPL construction/linking permutations do **not** trigger validation errors.

**Important symbols / configuration**
- `GraphicsLibraryTest::InitBasicGraphicsLibrary()` is the common gate: enables GPL extension + `graphicsPipelineLibrary` feature.
- Fixture: `PositiveGraphicsLibrary`.
- Core helper flow is `CreatePipelineHelper` with subset initializers:
  - `InitVertexInputLibInfo`, `InitPreRasterLibInfo`, `InitFragmentLibInfo`, `InitFragmentOutputLibInfo`, `InitShaderLibInfo`.
- Frequent link path: `VkPipelineLibraryCreateInfoKHR` + executable `VkGraphicsPipelineCreateInfo`.
- Heavy coverage of dynamic state and extension interactions:
  - Dynamic rendering, independent descriptor sets, primitive topology dynamic state, alpha-to-one dynamic state, descriptor heap flags2, mesh shader, custom resolve, legacy dithering, shader module identifier, multiview.
- Uses SPIR-V helpers (`GLSLToSPV`, `ASMtoSPV`, `vkt::GraphicsPipelineLibraryStage`) and Vulkan wrappers (`vkt::Pipeline`, `vkt::PipelineLayout`, `OneOffDescriptorSet`).

**Dependencies**
- Test framework headers: `layer_validation_tests.h`, `pipeline_helper.h`, `descriptor_helper.h`, `test_framework.h`.
- SPIRV-Tools (`<spirv-tools/libspirv.h>`).
- Vulkan extension/feature toggles across many tests.

**Integration role**
- Acts as the “no false positives” counterpart to negative GPL tests; many cases are tied to prior bug reports/issues, so this file is key for preventing regressions in validation logic around ignored/required state at subset creation and link time.

**Risks**
- Very high combinatorial surface; coverage is broad but hard to reason about holistically.
- Many tests are feature/format dependent and may skip often on some drivers, reducing effective CI signal.
- Some tests only assert pipeline creation/initialization, so command-time behavior coverage is uneven.

**Study notes**
- Best read by scenario buckets: subset creation, linking semantics, dynamic state/ignored pointers, descriptor layout compatibility, dynamic rendering, and extension-specific regressions.
- Cross-reference issue URLs embedded in test descriptions/comments to understand the original failure mode each case protects.


### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/host_image_copy.cpp`

**Purpose**
- Negative validation suite for `VK_EXT_host_image_copy`: ensures invalid host copy/layout transition usage triggers expected VUIDs.

**Important symbols / configuration**
- Fixture: `NegativeHostImageCopy : HostImageCopyTest`.
- Common setup via `InitHostImageCopyTest()` and shared fixture state (`image_ci`, `width`, `height`, `format`, supported copy layouts).
- Main API coverage:
  - `vk::CopyMemoryToImageEXT`
  - `vk::CopyImageToMemoryEXT`
  - `vk::CopyImageToImageEXT`
  - `vk::TransitionImageLayoutEXT`
- Validation harness pattern:
  - `m_errorMonitor->SetDesiredError(...)`
  - optional `SetUnexpectedError(...)` / `SetAllowedFailureMsg(...)`
  - API call + `VerifyFound()`.
- Rule families covered:
  - Layout legality and property-supported layouts
  - Usage flags (`HOST_TRANSFER`, stencil usage rules)
  - Bound memory/no-memory/sparse-unbound cases
  - Offsets/extents/subresource bounds
  - 1D/3D constraints
  - Aspect-mask correctness (color/depth/stencil/planar)
  - Compressed format block alignment/row constraints
  - Feature-gated behavior (`synchronization2`, zero-init memory, local read, fragment density map).

**Dependencies**
- `layer_validation_tests.h` + HostImageCopy fixture utilities (`CopyLayoutSupported`, `FindSupportedDepthStencilFormat`, feature helpers).
- Vulkan wrapper types (`vkt::Image`) and direct Vulkan struct/API usage.

**Integration role**
- Primary guardrail for host-image-copy validation correctness and VUID mapping, including regressions tied to Khronos/VVL issue threads.

**Risks**
- VUID-string-coupled tests are brittle to spec/VUID churn.
- Significant skip paths due to format/feature support can hide regressions on limited hardware.
- Fixture-global `image_ci` is mutated repeatedly; tests generally reset critical fields, but this pattern is easy to misuse in future edits.

**Study notes**
- Analyze by API surface first (to-image, from-image, image-to-image, transition), then by constraint type (layout/usage/geometry/aspect/compression/features).
- Disabled overlap tests indicate known unresolved or flaky coverage areas worth tracking separately.

