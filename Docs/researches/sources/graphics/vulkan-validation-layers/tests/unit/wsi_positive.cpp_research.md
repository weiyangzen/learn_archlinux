# Research: sources/graphics/vulkan-validation-layers/tests/unit/wsi_positive.cpp

Source group: `group-022170-8bd3cb408b66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/wsi_positive.cpp`

- **Purpose**
  - Positive WSI coverage for Vulkan Validation Layers: exercises valid surface/swapchain/present/acquire flows so VVL does **not** emit false positives.
  - Focuses heavily on synchronization retirement semantics (acquire fences/semaphores, present fences, old/new swapchain transitions), plus extension-specific WSI paths.

- **Important symbols/configuration**
  - `class PositiveWsi : public WsiTest` is the fixture for all tests.
  - Helpers:
    - `WsiTest::FindPhysicalDeviceGroup()` for device-group tests.
    - `WsiTest::GetDisplayAndDisplayMode()` for display-surface tests.
  - Common setup knobs:
    - `AddSurfaceExtension()`, `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`, `SetTargetApiVersion(...)`.
    - `Init()/InitFramework()/InitState()/InitSurface()/InitSwapchain()/InitSwapchainInfo()`.
  - Frequently exercised APIs/extensions:
    - Core WSI: `vkAcquireNextImageKHR`, `vkQueuePresentKHR`, `vkGetPhysicalDeviceSurface*`, `VK_KHR_swapchain`.
    - Maintenance/sync: `VK_EXT_surface_maintenance1`, `VK_EXT_swapchain_maintenance1`, present fences, `vkReleaseSwapchainImagesEXT`.
    - Present-ID/wait/timing: `VK_KHR_present_id(_2)`, `VK_KHR_present_wait(_2)`, `VK_EXT_present_timing`.
    - Platform-specific surface creation: Wayland/XCB/Xlib/Win32/display paths.

- **Dependencies**
  - Internal test framework wrappers (`vkt::Swapchain`, `vkt::Fence`, `vkt::Semaphore`, `vkt::CommandBuffer`, `CreatePipelineHelper`, `RenderPassSingleSubpass`).
  - Platform/windowing APIs under compile guards (`VK_USE_PLATFORM_*`).
  - MockICD checks used to stabilize or skip certain scenarios.

- **Integration role**
  - Regression shield for previously reported VVL bugs (many tests reference GitHub issues).
  - Validates VVL internal state tracking across complex lifecycle events:
    - image acquire/present retirement,
    - semaphore/fence in-use transitions,
    - oldSwapchain image reuse/destruction order,
    - mixed KHR/KHR2 capability query caching,
    - shared-present and multi-swapchain edge behavior.
  - Complements negative tests by proving accepted usage patterns remain accepted.

- **Risks / fragility**
  - Some tests are timing/non-determinism sensitive (image index sequences, queue progress, present timing availability).
  - Platform and driver variability cause frequent `GTEST_SKIP`; CI coverage can be fragmented.
  - Tests that assume specific acquire order (`image_index == 0/1`) may be brittle across implementations.
  - Present-timing tests rely on time domains and may not produce data quickly; loop-based polling can still fail intermittently.

- **Study notes**
  - Read by thematic cluster, not linearly: surface creation, swapchain creation variants, acquire/present sync retirement, oldSwapchain semantics, timing/present-id features.
  - When investigating WSI validation regressions, start from tests referencing the same extension and issue IDs.
  - The strongest signal in this file is sync-object lifetime correctness after acquire/present operations, especially with maintenance1/present-fence features.

