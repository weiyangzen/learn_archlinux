### Chunk Notes: `sources/graphics/vulkan-validation-layers/tests/unit/wsi.cpp` (bytes `262144-325533`)

**Purpose**
- This chunk is the tail of `NegativeWsi` unit tests for WSI validation, focused on invalid `VK_EXT_present_timing` usage and swapchain image lifecycle misuse.
- It verifies that the validation layers emit expected VUIDs (and some `UNASSIGNED-*` diagnostics) for bad feature gating, invalid time-domain/present-stage combinations, and improper swapchain destruction/image access timing.

**Important Symbols / Configuration**
- Test fixture: `TEST_F(NegativeWsi, ...)`.
- Common setup pattern: `SetTargetApiVersion`, `AddSurfaceExtension`, `AddRequiredExtensions`, `AddRequiredFeature`, `Init()`, `InitSurface()`, `InitSwapchainInfo()`.
- Frequently required extensions/features:
- `VK_KHR_swapchain`, `VK_EXT_present_timing`, `VK_KHR_present_id_2`, `VK_KHR_present_wait_2`, `VK_KHR_calibrated_timestamps`.
- Features: `presentTiming`, `presentAtRelativeTime`, `presentAtAbsoluteTime`, `presentId2`, `presentWait2`, sometimes `synchronization2`.
- Key helpers/wrappers:
- `vku::InitStructHelper` for pNext-safe struct initialization.
- `vkt::Swapchain`, `vkt::Fence`, `vkt::Semaphore`, `m_default_queue`, `m_command_buffer`.
- `m_errorMonitor->SetDesiredError(...)/VerifyFound()` as the oracle.
- Representative VUID targets:
- `12227`, `12228`, `12229`, `12230`, `12231`, `12232`, `12238`, `12370`, `12371`, `12400`, `09246`, `01282`, plus `UNASSIGNED-non-acquired-swapchain-image-used`.

**Dependencies**
- Vulkan WSI + timing-related APIs: `GetSwapchainTimeDomainPropertiesEXT`, `SetSwapchainPresentTimingQueueSizeEXT`, `GetPastPresentationTimingEXT`, `GetCalibratedTimestampsKHR`, `AcquireNextImageKHR`, `QueuePresentKHR`.
- Surface capability queries via `GetPhysicalDeviceSurfaceCapabilities2KHR` and present mode queries.
- GTest skip paths (`GTEST_SKIP`) for unsupported platforms/capabilities (notably mock ICD and missing time domains).

**Integration Role**
- Provides negative regression coverage for validation logic across extension interaction boundaries (`present_timing` + `present_id2` + `present_wait2` + calibrated timestamps).
- Protects swapchain lifetime/image-ownership rules by asserting failures on:
- destroying swapchain while images are still in-flight or pending present,
- using swapchain images before acquire completion signaling,
- reusing images after present without reacquire.
- Exercises single-swapchain and multi-swapchain present-timing scenarios to validate cross-swapchain bookkeeping.

**Risks / Fragility**
- Capability-heavy tests can be environment-sensitive; many are skipped when required modes/domains aren’t exposed.
- Reliance on `UNASSIGNED-*` messages is less stable than strict VUID checks and may break with diagnostic wording changes.
- Timing-domain ID and stage-query assumptions can become brittle if spec/driver behavior evolves.
- Duplication across many tests increases maintenance cost and risk of inconsistent setup updates.

**Study Notes**
- Repeated pattern worth remembering: query capabilities/time domains first, then construct `VkPresentTimingInfoEXT` using returned `timeDomainId`.
- Several failures intentionally come from invalid combinations of `presentStageQueries`, `targetTimeDomainPresentStage`, and time domain.
- Swapchain image validity in these tests is synchronization-dependent: acquire signal must be waited before command submission; post-present image use requires reacquire.
- `DestroySwapchainInUse*` tests emphasize that “in use” includes both submitted command-buffer usage and queued present operations.
