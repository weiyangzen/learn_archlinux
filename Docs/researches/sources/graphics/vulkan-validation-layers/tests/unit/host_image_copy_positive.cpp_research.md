# Research: sources/graphics/vulkan-validation-layers/tests/unit/host_image_copy_positive.cpp

Source group: `group-022138-20385895b555`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/host_image_copy_positive.cpp`

- **Purpose**
  - Positive-path coverage for `VK_EXT_host_image_copy` (and Vulkan 1.4 core entry points), ensuring valid host↔image/image↔image operations do **not** trigger validation errors.
  - Acts as regression protection for layout handling, mip/layer region semantics, compressed formats, depth transitions, and memcpy flag behavior.

- **Important symbols / configuration**
  - `HostImageCopyTest::InitHostImageCopyTest()`: sets API 1.2, enables `VK_EXT_HOST_IMAGE_COPY_EXTENSION_NAME`, requires `hostImageCopy`, initializes common image CI (`VK_IMAGE_USAGE_HOST_TRANSFER_BIT` + transfer/color usage), queries `VkPhysicalDeviceHostImageCopyPropertiesEXT`.
  - `CopyLayoutSupported(...)`: helper verifying layouts are in both source and destination supported layout lists.
  - `TEST_F(PositiveHostImageCopy, BasicUsage)` and `BasicUsage14`: core end-to-end scenarios for EXT and 1.4-style commands (`vk::CopyMemoryToImageEXT` vs `vk::CopyMemoryToImage`, etc.).
  - Uses `VkHostImageLayoutTransitionInfo`, `vk::TransitionImageLayout*`, and `vk::GetImageSubresourceLayout2*` to validate layout transition + subresource host memcpy size path.
  - Regression-oriented tests: `CopyImageToMemoryMipLevel`, `CopyImageToMemoryLayers`, `CopyImageToImageLayers`, `CopyImageToImageMemcpyUsesSubresourceExtent`, `CompressedFormat`.

- **Dependencies**
  - Vulkan core + extension structs/commands.
  - Test harness wrappers: `vkt::Image`, command buffer/queue utilities, `vku::InitStructHelper`, `GetPhysicalDeviceProperties2`.
  - GTest and layer test framework macros (`RETURN_IF_SKIP`, `ASSERT_EQ`, `GTEST_SKIP`).

- **Integration role**
  - Complements negative validation tests by proving expected legal behavior succeeds across feature/extension/API-version variants.
  - Guards against validator overreach (false positives), especially where spec behavior changed/promoted in 1.4.

- **Risks / fragility**
  - Heavy capability gating; many paths skip on unsupported formats/layouts or MockICD.
  - Random pixel generation via `std::rand()` is deterministic only if seed policy is controlled elsewhere.
  - Assumes tight `width*height*4` host buffers for selected formats; compressed/depth cases are narrowly scoped.

- **Study notes**
  - Compare EXT-suffixed vs promoted 1.4 commands side by side (`BasicUsage` vs `BasicUsage14`).
  - Good reference for required preconditions before host image copy validation can be meaningfully exercised.
  - Issue links (`#12212`) indicate concrete prior validator bugs this file protects.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/image.cpp`

- **Purpose**
  - Large negative test suite for image/image-view/transfer/layout validation rules across core Vulkan + many extensions.
  - Verifies specific VUIDs fire for invalid usage; also checks multi-error and “unexpected error” behavior.

- **Important symbols / configuration**
  - Test fixture: `class NegativeImage : public ImageTest`.
  - Core validation pattern: create minimal repro object(s), `m_errorMonitor->SetDesiredError(...)`, execute API call, `VerifyFound()`.
  - High-coverage areas in this excerpt:
    - Copy/blit/resolve validity (`UsageBits`, `SampleCounts`, `BlitFormatTypes`, `BlitOffsets`, `BlitOverlap`, `BlitToDepth`, `ResolveDepthImage`).
    - Image view compatibility and subresource rules (`ImageView...` series, format classes, mutable format requirements, array/mip/layer bounds).
    - Limits and structural constraints (`ImageMinLimits`, `MaxLimits*`, queue family concurrent sharing checks).
    - Extension-specific rules:
      - `VK_KHR_maintenance5/6/8/11`
      - `VK_EXT_image_2d_view_of_3d`
      - `VK_EXT_image_compression_control`
      - `VK_EXT_astc_decode_mode`
      - `VK_EXT_image_view_min_lod`
      - `VK_MESA_image_alignment_control`
      - `VK_QCOM_image_processing`
      - `VK_EXT_separate_stencil_usage`, etc.
  - Uses helpers like `CreateImageTest`, `CreateImageViewTest`, `GetImageFormatProps`, `FormatFeaturesAreSupported`, and device profile layer hooks to spoof format features.

- **Dependencies**
  - Internal test framework and wrappers: `binding.h`, `test_framework.h`, `layer_validation_tests.h`, `descriptor_helper.h`, `image_utils.h`.
  - Vulkan extension entry points and feature/property query chains (`pNext` heavy).

- **Integration role**
  - Primary conformance-like safety net for the validation layer’s image rules.
  - Encodes historical regressions (issue links embedded) and ensures precise VUID mapping remains stable after validator changes.

- **Risks / fragility**
  - Very environment-dependent; many tests are gated by format/feature/extension support and can skip often.
  - Some tests rely on MockICD/device-profile-layer behavior; portability to real drivers varies.
  - VUID churn in spec/layer updates can cause high maintenance cost and brittle failures.

- **Study notes**
  - Best read by theme (blit/copy, image create limits, image view compatibility, extension-specific blocks) rather than sequentially.
  - Track repeated VUID families to understand validator rule topology.
  - Use this file as a catalog of “minimal invalid Vulkan image patterns” when authoring new negative tests.

