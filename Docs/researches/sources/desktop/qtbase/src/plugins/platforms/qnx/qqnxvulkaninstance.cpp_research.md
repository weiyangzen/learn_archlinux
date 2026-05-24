# Research: sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxvulkaninstance.cpp

Source group: `group-014596-b18d84bae600`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxvulkaninstance.cpp`

- Purpose: QNX-specific Vulkan platform-instance glue for Qt QPA; creates QNX `VkSurfaceKHR`, checks present support, and hooks frame-pacing notifications before present.
- Important symbols/configuration:
  - `createOrAdoptInstance()` enables `VK_QNX_screen_surface` and resolves `vkGetPhysicalDeviceScreenPresentationSupportQNX`.
  - `supportsPresent(...)` prefers QNX queue-family check (no surface required), then falls back to `vkGetPhysicalDeviceSurfaceSupportKHR`.
  - `presentAboutToBeQueued()` calls `QQnxWindow::windowPosted()` to arm update throttling.
  - `createSurface(QQnxWindow*)` resolves `vkCreateScreenSurfaceQNX` lazily and builds `VkScreenSurfaceCreateInfoQNX`.
- Dependencies: `QBasicPlatformVulkanInstance`, `QVulkanInstance`, `QQnxWindow`, Vulkan QNX WSI entry points, Qt logging category `lcQpaQnxVulkan`.
- Integration role: Bridge between `QVulkanInstance` and QNX Screen window handles; consumed by `QQnxVulkanWindow::surface()` and Qt’s platform window update loop.
- Risks:
  - `supportsPresent()` returns `true` on fallback API error (`vkGetPhysicalDeviceSurfaceSupportKHR` failure), which can mask unsupported queues.
  - Uses `static_cast<QQnxWindow*>` from `window->handle()` with no runtime type guard.
- Study notes: Compare behavior with other Qt backends (Wayland/Xcb) for present-check error policy and pre-present pacing semantics.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxvulkaninstance.h`

- Purpose: Declares QNX Vulkan instance adapter class used by the QNX platform plugin.
- Important symbols/configuration:
  - Enforces `VK_USE_PLATFORM_SCREEN_QNX` and compile-time guard against mismatched `vulkan.h` include state.
  - `QQnxVulkanInstance : QBasicPlatformVulkanInstance` overrides instance creation, present support, and pre-present hook.
  - Holds function pointers: `PFN_vkCreateScreenSurfaceQNX`, `PFN_vkGetPhysicalDeviceScreenPresentationSupportQNX`.
- Dependencies: Qt private Vulkan platform abstraction, `QLoggingCategory`, Vulkan QNX WSI types, `QQnxWindow`.
- Integration role: Central Vulkan WSI capability/lifetime owner for QNX-specific window surfaces.
- Risks: Relies on private Qt API (`qbasicvulkanplatforminstance_p.h`), so ABI/internal changes upstream can break plugin code.
- Study notes: Header comments document why `presentQueued()` is intentionally not overridden on QNX (ICD posts internally).

## FILE: `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxvulkanwindow.cpp`

- Purpose: Vulkan-specialized QNX platform window that disables libscreen buffer path and owns `VkSurfaceKHR` lifecycle.
- Important symbols/configuration:
  - Constructor sets `SCREEN_PROPERTY_USAGE = SCREEN_USAGE_VULKAN` before window init.
  - `pixelFormat()` returns `-1` to block `QQnxWindow::setBufferSize()` buffer creation.
  - `surface()` lazily creates surface via `QQnxVulkanInstance::createSurface(this)`.
  - Destructor destroys surface via platform Vulkan instance handle if available.
- Dependencies: `QQnxWindow`, `QQnxVulkanInstance`, `QVulkanInstance`, QNX Screen window properties.
- Integration role: Concrete `QPlatformWindow` for Vulkan `QWindow`s in QNX plugin.
- Risks:
  - If `window()->vulkanInstance()` is already gone in destructor, surface destroy path is skipped; validate whether cleanup is guaranteed elsewhere.
  - `surface()` returns pointer to `m_surface` even when creation fails (value remains `VK_NULL_HANDLE`), requiring callers to inspect handle value.
- Study notes: Confirm call ordering guarantees around `QWindow::setVulkanInstance()` and platform window teardown.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxvulkanwindow.h`

- Purpose: Declares Vulkan window subclass over `QQnxWindow`.
- Important symbols/configuration:
  - `surface()` accessor for `VkSurfaceKHR`.
  - Overrides `pixelFormat()` and `resetBuffers()` (`resetBuffers()` no-op for Vulkan path).
  - Stores `VkSurfaceKHR m_surface`.
- Dependencies: `QQnxWindow`, `QQnxVulkanInstance`, Vulkan types.
- Integration role: Type split that routes Vulkan windows away from raster/EGL buffer management.
- Risks: Minimal in header; correctness depends on cpp lifecycle coordination with Vulkan instance.
- Study notes: Small surface area; most behavior is inherited from `QQnxWindow`.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxwindow.cpp`

- Purpose: Core QNX `QPlatformWindow` implementation handling creation, grouping, geometry, visibility, focus, buffering, z-order, desktop-manager notifications, and update pacing.
- Important symbols/configuration:
  - Environment debug toggles from `QNX_SCREEN_DEBUG` (`fps`, `posts`, `blits`, `updates`, `cpu_time`, `gpu_time`, `statistics`).
  - Root/child window policy via `needRootWindow`, `qnxInitialWindowGroup`, cover-window exceptions.
  - Buffer path in `setBufferSize()` with `MAX_BUFFER_COUNT`, transparency policy, and alpha handling.
  - Focus/activation orchestration in `requestActivateWindow()`/`setFocus()` including modal-blocking redirect.
  - Frame pacing: `windowPosted()`, `requestUpdate()`, `handlePostEvent()` with atomics `m_waitingForPost` and `m_fallbackQueued`.
  - Foreign-window group move protection using temporary context permissions.
- Dependencies: QNX Screen API (`screen_*`), `QQnxIntegration`, `QQnxScreen`, event thread registration, Qt GUI internals (`QWindowSystemInterface`, `QGuiApplicationPrivate`, `QHighDpi`).
- Integration role: Backbone window primitive for all QNX platform window variants (raster, OpenGL/EGL, Vulkan subclass).
- Risks:
  - `joinWindowGroup()` uses unchecked `screen_join_window_group` / `screen_leave_window_group` calls (no error macro), so failures can be silent.
  - `notifyManager()` creates screen events without explicit destroy in shown code; verify ownership semantics to avoid leaks.
  - Activation/focus is complex and manually emits Qt focus events; potential divergence from actual compositor state in edge races.
  - Contains legacy `Q_FOREACH`; maintainability/perf modernization opportunity.
  - Stray line-continuation backslash in `joinWindowGroup()` condition is easy to miss during edits.
- Study notes:
  - Trace lifecycle path: constructor -> `initWindow()` -> visibility/expose -> update pulses.
  - Re-check fullscreen policy (`FullScreenApplication`) and cover-window exclusions for behavior parity with eglfs intent.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxwindow.h`

- Purpose: Public class contract for QNX platform windows used by plugin internals.
- Important symbols/configuration:
  - Abstract hooks: `pixelFormat()`, `resetBuffers()`.
  - Native handles exposure: `nativeHandle()`, `screenContext()`.
  - Group/focus/update APIs: `joinWindowGroup`, `requestActivateWindow`, `requestUpdate`, `handlePostEvent`.
  - State fields for hierarchy, exposure, buffer state, post-event throttling atomics.
  - `MAX_BUFFER_COUNT` fixed to 2.
- Dependencies: Qt QPA (`QPlatformWindow`), QNX Screen types, optional EGL include, cover abstraction.
- Integration role: Shared base for concrete backends like Vulkan window class.
- Risks:
  - Enum values: `DesktopNotifyPosition` and `DesktopNotifyVisible` are both `0x2`; this collapses two flags and can alter notification logic.
  - Heavy reliance on mutable shared state/atomics increases coupling with event-thread behavior.
- Study notes: Verify whether duplicate enum flag is intentional; if not, this is a high-value correctness cleanup candidate.

