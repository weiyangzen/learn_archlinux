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
