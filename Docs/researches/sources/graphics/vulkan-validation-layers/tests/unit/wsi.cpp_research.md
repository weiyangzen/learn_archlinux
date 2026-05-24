# Research: sources/graphics/vulkan-validation-layers/tests/unit/wsi.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/tests/unit/wsi.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/wsi.cpp/chunk-3a7c881f4b4c-00001-of-00002_research.md` |
| 2 | 262144-325533 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/wsi.cpp/chunk-3a7c881f4b4c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3a7c881f4b4c-00001-of-00002`

## [sources/graphics/vulkan-validation-layers/tests/unit/wsi.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/wsi.cpp) (CHUNK 1/2)

**Purpose**
- Large negative-test suite for Vulkan WSI validation paths (`class NegativeWsi : public WsiTest`).
- Verifies that invalid WSI/swapchain/display/present usage triggers the expected VUIDs (and selected warnings/unassigned diagnostics).

**Important symbols / configuration**
- Test harness patterns:
  - `AddSurfaceExtension()`, `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`, `SetTargetApiVersion(...)`
  - `RETURN_IF_SKIP(Init...)` and many `GTEST_SKIP()` guards for capability/platform gating.
  - `m_errorMonitor->SetDesiredError(...)`, `SetAllowedFailureMsg(...)`, `VerifyFound()`.
- Core helper objects:
  - `m_swapchain`, `m_surface`, `m_command_buffer`, `m_default_queue`, `m_device`.
  - Wrapper types `vkt::Swapchain`, `vkt::Fence`, `vkt::Semaphore`, `vkt::Image`, `vkt::DeviceMemory`, etc.
  - Struct init helper `vku::InitStructHelper()`.
- Strong platform branching via `#if defined(VK_USE_PLATFORM_...)` (Win32, Wayland, Xcb, Xlib, Android).

**Dependencies**
- Internal framework headers (`layer_validation_tests.h`, pipeline/render pass helpers).
- Generated Vulkan function pointers and Vulkan struct helpers.
- Native platform headers for surface creation tests (Wayland/X11/Xcb/Win32).

**Integration role**
- Acts as regression/spec-conformance coverage for WSI validation layer behavior across:
  - Swapchain creation parameters
  - Acquire/present synchronization and layout rules
  - Device-group masks
  - Maintenance/present-ID/present-wait extensions
  - Display-plane/surface construction paths
- VUID strings are the contract between this test file and validation-layer diagnostics.

**Risks / fragility**
- High environment sensitivity: many tests depend on real surface support, queue families, present modes, device groups, and extension availability.
- Driver/ICD variability handled with skips and allowed-failure paths; still susceptible to flaky behavior.
- Some tests intentionally rely on race-prone sync states (pending waits/signaled semaphores), so ordering assumptions are delicate.
- Contains mock-ICD-only and real-driver-only paths; portability of failures is limited.
- Chunk is incomplete (cuts off at `PresentTimingsQueueSize`), so full-file conclusions are partial.

**Study notes**
- Useful way to read: group tests by theme rather than linearly:
  1. Swapchain creation validity (`minImageCount`, `imageUsage`, `format`, `extent`, flags/pNext).
  2. Acquire/present sync correctness (binary vs timeline semaphore, signaled fence, missing acquire wait).
  3. Device-group mask correctness.
  4. WSI extension feature-gating (maintenance1, present ID/wait v1/v2, present timing, compression control).
  5. Platform-specific surface creation/display plane tests.
- Repeated construction of `VkSwapchainCreateInfoKHR` suggests potential utility refactors, but current explicitness helps VUID-focused readability.

### Chunk 2: `chunk-3a7c881f4b4c-00002-of-00002`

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
