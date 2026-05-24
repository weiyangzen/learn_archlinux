# Research: sources/desktop/qtbase/tests/manual/qvulkaninstance/qvulkaninstance.pro

Source group: `group-017269-bf70dae96916`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qvulkaninstance/CMakeLists.txt`
- Purpose: Defines a Qt manual test target `qvulkaninstance` using CMake (`qt_internal_add_manual_test`).
- Important symbols/configuration: Links `Qt::Gui` and `Qt::GuiPrivate`; compiles only `main.cpp`; marks test as `GUI`.
- Dependencies: Qt internal build macros and private GUI API availability.
- Integration role: Build-system entry for running the Vulkan instance lifecycle sample under `qtbase/tests/manual`.
- Risks: Uses private Qt API linkage (`GuiPrivate`), so compatibility is tied to Qt internals and not stable public API.
- Study notes: Compare with `.pro` file to see dual support for CMake and qmake test builds.

### `sources/desktop/qtbase/tests/manual/qvulkaninstance/main.cpp`
- Purpose: Manual Vulkan/Qt window test that creates a `QVulkanInstance`, selects a physical device/queues, creates a swapchain, and continuously presents cleared frames (animated green channel).
- Important symbols/configuration:
  - `VWindow : QWindow` with `VulkanSurface`.
  - Constants: `MAX_SWAPCHAIN_BUFFERS=16`, `FRAME_LAG=2`.
  - Lifecycle methods: `init()`, `recreateSwapChain()`, `createDefaultRenderPass()`, `render()`, `buildDrawCalls()`, `releaseSwapChain()`, `releaseResources()`.
  - Event hooks: `QEvent::UpdateRequest` drives render loop; `QEvent::PlatformSurface` handles surface-destruction ordering.
  - Vulkan setup choices: first physical device, `VK_KHR_swapchain`, `VK_PRESENT_MODE_FIFO_KHR`, default color format fallback `VK_FORMAT_B8G8R8A8_UNORM`.
- Dependencies:
  - Qt: `QGuiApplication`, `QWindow`, `QVulkanInstance`, `QVulkanFunctions`, `QVulkanDeviceFunctions`, logging/events.
  - Vulkan: instance/device/swapchain/renderpass/command/fence/semaphore APIs via function pointers.
- Integration role: Exercises Qt Vulkan platform integration and teardown/recreate behavior, especially around window expose/unexpose and platform surface destruction.
- Risks:
  - Separate present queue path is discovered but effectively unsupported at present (`Q_ASSERT(m_vkGfxQueue == m_vkPresQueue)`).
  - Physical device selection is naive (always first device).
  - Device proc pointers are cached once; after full device recreation this can be fragile on some drivers.
  - Hard cap `MAX_SWAPCHAIN_BUFFERS` can abort on unusual surface capabilities.
- Study notes:
  - Good reference for correct swapchain-before-surface destruction handling in Qt (`PlatformSurface` event).
  - Demonstrates fence/semaphore throttling pattern (`FRAME_LAG`) and per-image command buffer ownership.

### `sources/desktop/qtbase/tests/manual/qvulkaninstance/qvulkaninstance.pro`
- Purpose: qmake project definition for the same manual test app.
- Important symbols/configuration: `TEMPLATE = app`, `TARGET = qvulkaninstance`, `QT += gui-private`, `SOURCES += main.cpp`.
- Dependencies: qmake toolchain plus Qt private GUI module.
- Integration role: Legacy/parallel build metadata for environments still using qmake instead of CMake.
- Risks: Same private-API coupling risk as CMake target (`gui-private`).
- Study notes: Confirms this test is intentionally minimal (single source file) and build-system-agnostic within Qt’s test infrastructure.

