# Research: sources/desktop/qtbase/src/plugins/platforms/vkkhrdisplay/qvkkhrdisplayvulkaninstance.cpp

Source group: `group-014597-705d4bd7a9b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/vkkhrdisplay/CMakeLists.txt`
- **Purpose**: Declares and wires the `qvkkhrdisplay` Qt QPA platform plugin build target.
- **Important symbols/config**:  
  - `qt_internal_add_plugin(QVkKhrDisplayIntegrationPlugin ...)` sets plugin type `platforms`, output name `qvkkhrdisplay`, and default activation when `"vkkhrdisplay"` is listed in `QT_QPA_PLATFORMS`.
  - `QT_NO_FOREACH` define is enforced for this target.
  - Conditional link extensions via `qt_internal_extend_target` for `QT_FEATURE_freetype` and `TARGET Qt::InputSupportPrivate`.
- **Dependencies**: Core/Gui public+private Qt libs, `Qt::FbSupportPrivate`, optional `WrapFreetype::WrapFreetype`, optional `Qt::InputSupportPrivate`.
- **Integration role**: Build-time root that decides whether runtime plugin has font/input support based on feature flags and target availability.
- **Risks**: Reliance on private Qt modules (`*Private`) increases ABI fragility across Qt internals.
- **Study notes**: Check this file first when feature behavior differs by build configuration (input stack, font stack).

### `sources/desktop/qtbase/src/plugins/platforms/vkkhrdisplay/main.cpp`
- **Purpose**: Plugin entrypoint registering a `QPlatformIntegrationPlugin` implementation.
- **Important symbols/config**:
  - `QVkKhrDisplayIntegrationPlugin` with `Q_PLUGIN_METADATA(... FILE "vkkhrdisplay.json")`.
  - `create()` returns `QVkKhrDisplayIntegration` only if platform key matches `vkkhrdisplay` (case-insensitive).
- **Dependencies**: Qt plugin/QPA interfaces and local integration class.
- **Integration role**: Runtime factory bridge between plugin loader and concrete platform integration.
- **Risks**: Minimal; wrong key or metadata mismatch would make plugin undiscoverable.
- **Study notes**: Confirms key path is `vkkhrdisplay` and maps directly to JSON `Keys`.

### `sources/desktop/qtbase/src/plugins/platforms/vkkhrdisplay/qvkkhrdisplayintegration.cpp`
- **Purpose**: Implements the QPA backend behavior for screen/window/backing-store/input/theme/services on VK_KHR_display.
- **Important symbols/config**:
  - `QVkKhrDisplayScreen`: starts with dummy geometry, later updated from Vulkan instance via `setVk()`.
  - `QVkKhrDisplayWindow`: enforces fullscreen geometry and lazily creates/stores `VkSurfaceKHR`.
  - `QVkKhrDisplayBackingStore`: raster stub (`QImage`) with no real flush output.
  - `initialize()`: adds screen, creates input context, installs VT handler, conditionally creates input handlers.
  - `createInputHandlers()` env toggles: `QT_QPA_DISABLE_INPUT`, `QT_QPA_NO_LIBINPUT`, `QT_QPA_TSLIB`; fallback to evdev managers.
  - Native resource key `"vksurface"` via `nativeResourceForWindow()`.
- **Dependencies**: QPA core interfaces, QtGui private Unix components, `QtFbSupport` VT handler, optional InputSupport handlers (`libinput`, `evdev`, `tslib`), Vulkan instance wrapper.
- **Integration role**: Central runtime coordinator between Qt windowing abstractions and raw display/Vulkan surface path.
- **Risks**:
  - Fullscreen-only geometry may break apps expecting window management semantics.
  - Backing store is effectively non-presenting; non-Vulkan rendering paths are weak.
  - Uses `window()->vulkanInstance()->handle()` static cast assumptions.
  - Deferred screen resize can race app startup assumptions; it tries to recover by forcing top-level geometry reset.
- **Study notes**: If behavior issues appear, inspect lifecycle ordering: `initialize()` → Vulkan instance creation callback → `setVk()` geometry correction.

### `sources/desktop/qtbase/src/plugins/platforms/vkkhrdisplay/qvkkhrdisplayintegration.h`
- **Purpose**: Declares `QVkKhrDisplayIntegration` API surface and owned platform services state.
- **Important symbols/config**:
  - Inherits both `QPlatformIntegration` and `QPlatformNativeInterface`.
  - Overrides for window/backing store/event dispatcher/Vulkan instance/native resources.
  - State pointers: font DB, services, input context, VT handler, primary screen.
- **Dependencies**: QPA interfaces plus forward declarations for Vulkan wrapper and framebuffer VT helper.
- **Integration role**: Contract defining how this platform backend plugs into Qt’s QPA.
- **Risks**: Raw pointer ownership/manual deletion requires lifecycle discipline; destructor correctness is critical.
- **Study notes**: Header confirms scope is internal backend, not stable public API.

### `sources/desktop/qtbase/src/plugins/platforms/vkkhrdisplay/qvkkhrdisplayvulkaninstance.cpp`
- **Purpose**: Vulkan-platform instance specialization that enables `VK_KHR_display`, chooses display/mode/plane, and creates `VkSurfaceKHR` directly from display planes.
- **Important symbols/config**:
  - `createOrAdoptInstance()` loads required proc addresses and selects physical device (env override `QT_VK_PHYSICAL_DEVICE_INDEX`).
  - `chooseDisplay()` enumerates displays/modes/planes; env overrides `QT_VK_DISPLAY_INDEX`, `QT_VK_MODE_INDEX`.
  - `createSurface()` builds `VkDisplaySurfaceCreateInfoKHR` and calls `vkCreateDisplayPlaneSurfaceKHR`.
  - Created callback hook notifies integration to update screen geometry once display mode is known.
- **Dependencies**: `QBasicPlatformVulkanInstance` base behavior, Vulkan KHR_display extension functions, Qt env helpers.
- **Integration role**: Hardware-facing adapter that translates Qt Vulkan instance lifecycle into concrete display-plane presentation setup.
- **Risks**:
  - Strong dependence on `VK_KHR_display` availability and driver correctness.
  - Plane selection is heuristic (“first suitable”); multi-display/plane edge cases may misroute output.
  - Limited error recovery: many failure paths only warn and stop.
- **Study notes**: Debug logs are rich and effectively part of diagnosability; valuable for bring-up on embedded/DRM-like targets.

### `sources/desktop/qtbase/src/plugins/platforms/vkkhrdisplay/qvkkhrdisplayvulkaninstance.h`
- **Purpose**: Declares internal Vulkan instance helper for this plugin.
- **Important symbols/config**:
  - Extends `QBasicPlatformVulkanInstance`.
  - Exposes `createSurface()`, `displaySize()`, and callback registration `setCreatedCallback()`.
  - Stores Vulkan handles/function pointers and selected display/mode/plane state.
- **Dependencies**: QtGui private Vulkan platform header, Vulkan core/KHR types.
- **Integration role**: Shared state and API boundary used by integration/window classes to obtain surfaces and screen size.
- **Risks**: Internal/private header explicitly unstable across versions.
- **Study notes**: `displaySize()` is the source of truth for final screen geometry after Vulkan init.

### `sources/desktop/qtbase/src/plugins/platforms/vkkhrdisplay/vkkhrdisplay.json`
- **Purpose**: Plugin metadata key registration.
- **Important symbols/config**: `"Keys": ["vkkhrdisplay"]`.
- **Dependencies**: Consumed by Qt plugin loader through `Q_PLUGIN_METADATA`.
- **Integration role**: Runtime selection token (`-platform vkkhrdisplay` / matching platform name resolution).
- **Risks**: Key mismatch with code/CMake would break plugin activation.
- **Study notes**: Simple but critical linkage point among JSON, `main.cpp`, and build defaults.

