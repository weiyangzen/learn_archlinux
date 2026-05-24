# Research: sources/desktop/qtbase/tests/auto/gui/qvulkan/tst_qvulkan.cpp

Source group: `group-016262-53303d16e91d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/qvulkan/CMakeLists.txt`

- **Purpose**: Declares and wires the `tst_qvulkan` auto test target for Qt Gui Vulkan functionality.
- **Key configuration/symbols**:
  - Conditional standalone setup when not building inside full Qt tree: `cmake_minimum_required(3.16)`, `project(...)`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qvulkan ...)` with source `tst_qvulkan.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate` (test reaches private Qt internals).
- **Dependencies**: Qt internal CMake API and Qt private modules; requires a build env with Vulkan-capable Qt Gui stack.
- **Integration role**: Entry point that makes this Vulkan test participate in Qt’s auto-test infrastructure in both in-tree and standalone modes.
- **Risks**:
  - Reliance on private Qt targets can break with internal API refactors.
  - Standalone path depends on `Qt6BuildInternals` availability/version match.
- **Study notes**:
  - This file is minimal by design; real behavioral coverage is entirely in `tst_qvulkan.cpp`.
  - Good indicator that this is an internal regression/behavioral test, not public API sample code.

### FILE: `sources/desktop/qtbase/tests/auto/gui/qvulkan/tst_qvulkan.cpp`

- **Purpose**: End-to-end behavioral test suite for `QVulkanInstance`, `QVulkanWindow`, and `QVulkanWindowRenderer` lifecycle, capability querying, API-version handling, rendering, and framebuffer grabbing.
- **Important symbols/configuration**:
  - Test class: `tst_QVulkan` with slots:
    - `vulkanInstance`, `vulkanCheckSupported`, `vulkanVersionRequest`, `vulkan11`
    - `vulkanPlainWindow`, `vulkanWindow`, `vulkanWindowRenderer`, `vulkanWindowGrab`
  - Custom renderer/window harness:
    - `TestVulkanWindow : QVulkanWindow`
    - `TestVulkanRenderer : QVulkanWindowRenderer`
    - Global counters in `TestVulkan testVulkan` verify callback ordering/counts.
  - Platform guards:
    - Android API-level skip for pre-Android 10 in plain window test.
    - QNX skips and expected-fail paths for known Mesa/V3D issues.
  - Utility: `waitForUnexposed(QWindow*)` to stabilize hide/destroy exposure transitions.
- **Dependencies**:
  - Qt modules: `QtGui` Vulkan classes, `QtCore` timing/container utilities, `QTest`, `QSignalSpy`.
  - Vulkan API types/functions through Qt wrappers (`QVulkanFunctions`, `QVulkanDeviceFunctions`).
  - Runtime dependency on driver/ICD presence; many tests conditionally `QSKIP`.
- **Integration role**:
  - Acts as regression coverage for Qt’s Vulkan abstraction layer across initialization, extension/layer filtering, version negotiation, surface/present paths, window recreation, renderer callbacks, and image readback correctness.
  - Exercises both public-facing behavior (`isValid`, `grab`, `supportsPresent`) and internal lifecycle sequencing expectations.
- **Risks / fragility points**:
  - Environment-sensitive: GPU/driver/platform differences can change outcomes; many defensive skips indicate expected variability.
  - Global mutable state (`testVulkan`) could be brittle if tests become parallelized.
  - Timing/event-loop dependence (`QTRY_VERIFY`, custom wait loop) may cause intermittent failures on slow CI or unusual compositors.
  - Validation layer request in `vulkanWindowGrab` (`VK_LAYER_KHRONOS_validation`) may silently not apply depending on availability.
  - Vulkan 1.1 behavior differs by spec/implementation; code already handles part of this but still carries platform-specific exceptions.
- **Study notes**:
  - `vulkanVersionRequest` captures a subtle spec transition: invalid requested API version may fail on 1.0 semantics but succeed in 1.1+ instance creation.
  - `preInitResources` explicitly checks availability of physical device and surface before full resource init, documenting expected callback contract.
  - Grab test verifies rendered clear color with small fuzz tolerance (`<=1` per channel), showing intended pixel stability expectations rather than exact byte-perfect guarantees.

