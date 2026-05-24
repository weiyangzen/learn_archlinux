# Research: sources/desktop/kwin/src/vulkan/vulkan_render_time_query.cpp

Source group: `group-011451-164b3475fb5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/vulkan/vulkan_device.cpp`
- **Purpose:** Core Vulkan device runtime for KWin: queue selection, command pool/buffer lifecycle, dma-buf image import, fence/semaphore fd interop, and memory allocation helpers.
- **Important symbols/config:** `VulkanDevice::importDmabuf()`, `queryFormats()`, `submit()`, `createCommandBuffer()`, `handleDeviceLoss()`. Format support is precomputed with usage bits `SAMPLED | COLOR_ATTACHMENT | TRANSFER_SRC | TRANSFER_DST`.
- **Dependencies:** Vulkan RAII (`vk::raii::*`), Linux dma-buf + sync fd (`FileDescriptor`, `fstat`), `FormatInfo`, `GraphicsBuffer`, `VulkanTexture`, Qt signals/logging.
- **Integration role:** Central service consumed by swapchain/texture/query code; abstracts cross-driver importability checks and synchronization handoff via sync fds.
- **Risks:** Heavy reliance on blocking primitives (`waitIdle`, query waits elsewhere), fd ownership transfer paths are subtle, partial device-loss handling (explicitly handled in `submit`), command buffer cleanup is polling-based (`isReadable()` checks).
- **Study notes:** Verify required Vulkan extensions/features for dma-buf + DRM modifiers + sync fd import/export; trace callers of `submit()` to ensure failures are handled.

## `sources/desktop/kwin/src/vulkan/vulkan_device.h`
- **Purpose:** Public contract/state for Vulkan device operations and loss signaling.
- **Important symbols/config:** `deviceLost` signal, `submit()`, `importDmabuf()`, `supportedFormats()`, `findMemoryType()`, `SubmittedCommand` queue.
- **Dependencies:** `drm_formats.h`, `filedescriptor.h`, Qt object model, Vulkan RAII.
- **Integration role:** Shared low-level API used by higher Vulkan components (`VulkanTexture`, `VulkanSwapchain`, render-time queries).
- **Risks:** Raw-pointer ownership assumptions (`GraphicsBuffer*`, `VulkanDevice*` users), no copy/move semantics by design.
- **Study notes:** Map where `deviceLost` is connected to resource invalidation across renderer subsystems.

## `sources/desktop/kwin/src/vulkan/vulkan_logging.cpp`
- **Purpose:** Defines Vulkan logging category instance.
- **Important symbols/config:** `Q_LOGGING_CATEGORY(KWIN_VULKAN, "kwin_vulkan", QtWarningMsg)`.
- **Dependencies:** Qt logging.
- **Integration role:** Enables consistent diagnostics across Vulkan files.
- **Risks:** Default threshold at warning may hide debug diagnostics unless runtime rules enable them.
- **Study notes:** Check runtime logging rules in KWin startup/config for Vulkan troubleshooting workflows.

## `sources/desktop/kwin/src/vulkan/vulkan_logging.h`
- **Purpose:** Declares shared Vulkan logging category.
- **Important symbols/config:** `Q_DECLARE_LOGGING_CATEGORY(KWIN_VULKAN)`.
- **Dependencies:** `QLoggingCategory`.
- **Integration role:** Imported by Vulkan modules for `qCWarning/qCDebug/qCCritical`.
- **Risks:** None significant; straightforward declaration header.
- **Study notes:** Keep include lightweight to avoid unnecessary compile coupling.

## `sources/desktop/kwin/src/vulkan/vulkan_render_time_query.cpp`
- **Purpose:** Implements GPU timestamp-based render duration measurement, fused with CPU clock points into `RenderTimeSpan`.
- **Important symbols/config:** `begin()` creates 2-slot timestamp pool and writes top-of-pipe stamp; `end()` writes bottom-of-pipe stamp; `query()` reads with `eWait|e64` and caches result.
- **Dependencies:** `VulkanDevice`, Vulkan query pool APIs, `RenderTimeQuery` interface, Qt signal connection to `deviceLost`.
- **Integration role:** Performance/telemetry utility for frame timing in Vulkan backend.
- **Risks:** `query()` blocks until results are ready; device loss resets state and nulls device pointer; timing is approximated by combining CPU start/end with GPU duration.
- **Study notes:** Confirm call sites avoid frequent blocking query on render-critical paths.

## `sources/desktop/kwin/src/vulkan/vulkan_render_time_query.h`
- **Purpose:** Interface for Vulkan-backed `RenderTimeQuery` implementation.
- **Important symbols/config:** `begin(...)`, `end(...)`, overridden `query()`, internal `m_cpuProbe`, `m_result` cache.
- **Dependencies:** `core/renderbackend.h`, `vulkan_device.h`, chrono, Qt QObject.
- **Integration role:** Type used where generic render-time queries are consumed.
- **Risks:** Lifetime coupling via raw `VulkanDevice*` mitigated by `deviceLost` reset.
- **Study notes:** Useful reference for adding non-blocking timing paths later.

## `sources/desktop/kwin/src/vulkan/vulkan_swapchain.cpp`
- **Purpose:** Manages Vulkan-compatible buffer slot pool backed by `GraphicsBufferAllocator`, including acquire/release fence tracking and buffer age.
- **Important symbols/config:** `VulkanSwapchainSlot::isBusy()`, `VulkanReleasePoint::addReleaseFence()` (merges sync fds), `VulkanSwapchain::acquire()/release()/resetBufferAge()/create()`.
- **Dependencies:** `GraphicsBuffer`, `GraphicsBufferAllocator`, `SyncReleasePoint`, `VulkanDevice::importDmabuf()`, `VulkanTexture`.
- **Integration role:** Bridge between allocator-managed dma-buf buffers and Vulkan textures for rendering pipelines needing reusable back buffers.
- **Risks:** Slot growth is demand-driven (can increase memory use), import failures after allocation can strand temporary resources depending on allocator semantics, busy-state depends on sync-fd readability correctness.
- **Study notes:** Track how consumers use `age()` for damage tracking and when `resetBufferAge()` is invoked.

## `sources/desktop/kwin/src/vulkan/vulkan_swapchain.h`
- **Purpose:** Declares swapchain slot and swapchain classes for buffer lifecycle and synchronization.
- **Important symbols/config:** `VulkanSwapchainSlot` members (`m_releaseFd`, `m_releasePoint`, `m_age`), `VulkanSwapchain::create/acquire/release`.
- **Dependencies:** DRM format types (`ModifierList`), `FileDescriptor`, forward-declared core Vulkan/graphics classes.
- **Integration role:** API boundary used by render path to obtain recyclable render targets with explicit release signaling.
- **Risks:** Shared ownership via `shared_ptr` and friend access requires disciplined mutation patterns.
- **Study notes:** Good entry point to understand KWin’s explicit fence-based reuse model.

## `sources/desktop/kwin/src/vulkan/vulkan_texture.cpp`
- **Purpose:** Vulkan image wrapper with upload/download/update helpers and QImage format conversions.
- **Important symbols/config:** `qImageToVulkanFormat()`, `allocate()`, `upload()`, `update()`, `download()`, fixed use of `vk::ImageLayout::eGeneral`.
- **Dependencies:** `VulkanDevice` for memory alloc/submit/wait, Vulkan copy commands, Qt `QImage`, KWin `Region`.
- **Integration role:** Utility layer for both imported and internally allocated Vulkan images; supports CPU<->GPU image transfer paths.
- **Risks:** Multiple `waitIdle()` calls make updates/downloads synchronous and potentially expensive; `update()` allocates `HostVisible` memory without explicitly requesting coherence/flush logic; submit results are not strongly checked by callers here.
- **Study notes:** Candidate for async transfer refactor with caller-provided command buffers and explicit barriers/synchronization.

## `sources/desktop/kwin/src/vulkan/vulkan_texture.h`
- **Purpose:** Public texture wrapper API and factory methods.
- **Important symbols/config:** Static factories `allocate()/upload()`, mutators `update()`, accessor `handle()/format()/size()`.
- **Dependencies:** `Region`, Qt image/size types, Vulkan RAII.
- **Integration role:** Common texture abstraction used by swapchain and rendering code.
- **Risks:** Holds raw `VulkanDevice*` (lifetime must outlive texture); non-copyable/non-movable semantics enforce explicit ownership.
- **Study notes:** Check all users for device-loss behavior since texture object itself has no direct loss callback.

