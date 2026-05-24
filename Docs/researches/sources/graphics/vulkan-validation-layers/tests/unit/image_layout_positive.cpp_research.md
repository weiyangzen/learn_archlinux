# Research: sources/graphics/vulkan-validation-layers/tests/unit/image_layout_positive.cpp

Source group: `group-022139-f6acff908040`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/unit/image_drm.cpp`
- **Purpose:** Negative validation suite for `VK_EXT_image_drm_format_modifier` and related APIs; verifies invalid usage emits correct VUIDs.
- **Important symbols/config:** `NegativeImageDrm : ImageDrmTest`, heavy use of `CreateImageTest`, `CreateImageViewTest`, `m_errorMonitor->SetDesiredError`, DRM structs (`VkImageDrmFormatModifierListCreateInfoEXT`, `...ExplicitCreateInfoEXT`, `VkPhysicalDeviceImageDrmFormatModifierInfoEXT`), memory-plane aspects (`VK_IMAGE_ASPECT_MEMORY_PLANE_*_BIT_EXT`).
- **Coverage focus:** pNext chain correctness, tiling constraints, explicit-vs-list modifier exclusivity, image format query constraints, multi-planar plane-aspect validation, memory requirements APIs (`vkGetDeviceImageMemoryRequirements*`), and extension interaction (compression control, external memory, maintenance11 behavior switch).
- **Dependencies:** Relies on `ImageDrmTest` helpers (`InitBasicImageDrm`, `GetFormatModifier`) plus Vulkan core/EXT/KHR entrypoints and the test harness wrappers (`vkt::Image`, `vkt::DeviceMemory`).
- **Integration role:** Acts as regression guard for validation-layer logic around DRM-modifier image creation/query/binding and cross-feature compatibility checks.
- **Risks:** Hardware/driver variability causes many skip paths; VUID expectations are version/extension-sensitive; `Basic2` indexes `mods[1]` after only checking `mods.empty()`, which is a potential out-of-bounds risk when only one modifier is returned.
- **Study notes:** Most failures are structural (wrong chain/layout/aspect) rather than execution-heavy; useful file for mapping VUID families `0226x`, `0231x`, `067xx`, `09433`, `12399` to concrete misuse patterns.

### `sources/graphics/vulkan-validation-layers/tests/unit/image_drm_positive.cpp`
- **Purpose:** Positive counterpart proving valid DRM-modifier usage paths do not trigger validation errors.
- **Important symbols/config:** `ImageDrmTest::InitBasicImageDrm()` (API 1.2 + DRM modifier extension + YCbCr conversion), `ImageDrmTest::GetFormatModifier(...)` (filters modifiers by required feature bits and plane count), `PositiveImageDrm` tests for creation, external memory, mutable formats, subresource layout, and physical-device format queries.
- **Dependencies:** Same test framework; relies on `vkGetPhysicalDeviceFormatProperties2`, `vkGetPhysicalDeviceImageFormatProperties2`, DRM modifier pNext chains, and optional external-memory FD extension.
- **Integration role:** Prevents false positives by documenting accepted chains/combinations that must remain valid as negative checks evolve.
- **Risks:** Strong dependence on runtime capabilities leads to many `GTEST_SKIP`s; one code smell in `PhysicalDeviceImageDrmFormatModifierInfoConcurrent` allocates queue-family property storage but calls the query with `nullptr` again (likely harmless, but suspicious dead pattern).
- **Study notes:** `GetFormatModifier` is the key utility to understand all DRM tests; many positives first preflight with format-property queries before creating/binding images.

### `sources/graphics/vulkan-validation-layers/tests/unit/image_layout.cpp`
- **Purpose:** Large negative suite for image layout tracking/validation across transfer, compute, graphics, render pass, and dynamic rendering paths.
- **Important symbols/config:** `NegativeImageLayout : ImageTest`; repeated use of `SetDesiredError` with layout VUIDs; command variants (`CmdCopyImage`, `CmdBlitImage`, `CmdDispatch*`, dynamic rendering begin/end, pipeline barriers with `VkImageMemoryBarrier`/`VkImageMemoryBarrier2`).
- **Coverage focus:** Invalid declared layouts, mismatch between declared/current layout at submit time, illegal transitions in render pass scope, descriptor/image layout mismatches, array-layer/subresource tracking, queue capability constraints (compute/transfer depth-copy feature bits), and dynamic-rendering attachment/resolve layout correctness (color/depth/stencil/FSR/FDM).
- **Dependencies:** Includes pipeline/descriptor/render-pass helpers, synchronization2, dynamic rendering, timeline semaphore, maintenance8/10, fragment shading rate, fragment density map, push descriptors, mutable descriptors (one test disabled).
- **Integration role:** Core stress file for the layer’s layout state machine and record-time vs submit-time error reporting.
- **Risks:** Very VUID-string brittle; extensive feature/queue/format gating increases environment-dependent behavior; disabled mutable-descriptor test indicates known platform/tooling instability.
- **Study notes:** `VUID-vkCmdDraw-None-09600` appears as the generic submit-time layout mismatch sentinel; compare with command-specific VUIDs to separate immediate parameter validation from tracked-state validation.

### `sources/graphics/vulkan-validation-layers/tests/unit/image_layout_positive.cpp`
- **Purpose:** Positive layout-tracking/regression suite ensuring complex but valid transitions and usages are accepted.
- **Important symbols/config:** `PositiveImageLayout : ImageTest`; scenarios cover barrier compatibility by usage, imageless framebuffer tracking, subresource-specific transitions, descriptor subresource correctness (internal/external state), 3D-image slice semantics, timeline semaphore ordering, dynamic rendering attachment tracking, and separate depth/stencil layout flows.
- **Dependencies:** Same helper stack (`pipeline_helper`, `descriptor_helper`, `render_pass_helper`) plus many feature gates (dynamicRendering, synchronization2, maintenance9, timelineSemaphore, fragment shading rate, fragment density map, separateDepthStencilLayouts).
- **Integration role:** Regression protection against over-validation and against prior bugs called out in linked GitHub issues (slice handling, remaining layers, timeline ordering, dynamic rendering state propagation).
- **Risks:** Some tests are “no-crash/no-error” style without deep postconditions; `MultipleLayoutChanges` explicitly notes manual-inspection intent and may not catch pointer-lifetime bugs unless they manifest.
- **Study notes:** Strong companion to `image_layout.cpp`: negative tests assert failure edges, positive tests encode accepted edge semantics for the same subsystems.

### `sources/graphics/vulkan-validation-layers/tests/unit/image_positive.cpp`
- **Purpose:** Broad positive image-object suite for creation/view/memory/binding/format/extension combinations beyond layout-only behavior.
- **Important symbols/config:** `ImageTest::DefaultImageInfo()` baseline create template; `PositiveImage : ImageTest`; tests include ownership transfer correctness, memory aliasing reuse, mutable format views, format-list chains, compression control, 3D/2D-compat views, sliced views, block-texel compatibility, maintenance extensions, corner-sampled images, and special flags like `VK_IMAGE_CREATE_ALIAS_SINGLE_LAYER_DESCRIPTOR_BIT_KHR`.
- **Dependencies:** `layer_validation_tests.h`, `sync_helper.h`, `utils/image_utils.h`, plus many extension/feature gates (`maintenance*`, `image_format_list`, `image_compression_control`, `image_2d_view_of_3d`, `image_sliced_view_of_3d`, Mesa alignment control, etc.).
- **Integration role:** Provides a large “known-good” matrix to keep validation permissive where spec allows advanced image usage.
- **Risks:** Capability-gated skips can reduce effective coverage; several tests assert only successful creation path; minor naming/maintenance smell (e.g., `MultpilePNext` typo) but functionally fine.
- **Study notes:** `DefaultImageInfo()` plus targeted pNext chaining patterns are useful starting points when authoring new image validation tests.

