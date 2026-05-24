# Research: sources/desktop/qtbase/tests/manual/rhi/stereo/CMakeLists.txt

Source group: `group-017313-422985e0b09c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/tests/manual/rhi/stereo/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/rhi/stereo/CMakeLists.txt)
- **Purpose:** Defines the `stereo` manual test target in Qt’s CMake flow.
- **Important symbols/config:** `qt_internal_add_manual_test(stereo ...)`, links `Qt::Gui` + `Qt::GuiPrivate`; resource aliasing via `QT_RESOURCE_ALIAS` for `color.vert.qsb` and `color.frag.qsb`; embeds them with `qt_internal_add_resource`.
- **Dependencies:** `main.cpp`, `window.cpp/.h`, shader binaries in `../shared/`.
- **Integration role:** Build-system entry for Qt’s internal/manual RHI stereo test; ensures shader assets are available at runtime as `:/color.*.qsb`.
- **Risks:** Uses private Qt API (`GuiPrivate`), so this is non-stable and test-only by design.
- **Study notes:** Compare with `stereo.pro` to track parity between CMake and qmake-era test wiring.

### [sources/desktop/qtbase/tests/manual/rhi/stereo/main.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/rhi/stereo/main.cpp)
- **Purpose:** App entrypoint; configures surface format and launches the stereo `Window`.
- **Important symbols/config:** `QSurfaceFormat` depth/stencil sizes; `fmt.setStereo(true)` requests left/right stereo buffers; `QSurfaceFormat::setDefaultFormat(fmt)` applies globally; constructs `Window w{QRhi::Vulkan}`.
- **Dependencies:** Qt GUI app lifecycle (`QGuiApplication`), `window.h`, and backend support in `Window`.
- **Integration role:** Establishes process-wide graphics format before window creation and ensures swapchain cleanup (`w.releaseSwapChain()`).
- **Risks:** Comment says OpenGL-only support, but code instantiates Vulkan (`QRhi::Vulkan`) -> likely stale comment or backend drift; can confuse debugging/portability expectations.
- **Study notes:** Verify runtime behavior on platforms without Vulkan or stereo-capable swapchain support.

### [sources/desktop/qtbase/tests/manual/rhi/stereo/stereo.pro](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/rhi/stereo/stereo.pro)
- **Purpose:** qmake project definition for the same manual test.
- **Important symbols/config:** `CONFIG += console`; `QT += gui-private`; sources/headers list; `RESOURCES = stereo.qrc`.
- **Dependencies:** `main.cpp`, `window.cpp/.h`, `stereo.qrc`.
- **Integration role:** Legacy/parallel build path for environments still using qmake.
- **Risks:** Dual build metadata (`CMakeLists.txt` + `.pro`) can diverge over time.
- **Study notes:** Check whether CI still exercises qmake path or this is maintenance-only.

### [sources/desktop/qtbase/tests/manual/rhi/stereo/stereo.qrc](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/rhi/stereo/stereo.qrc)
- **Purpose:** Qt resource collection for shader binaries.
- **Important symbols/config:** Aliases `color.vert.qsb` and `color.frag.qsb` under root resource prefix.
- **Dependencies:** Files in `../shared/`.
- **Integration role:** Enables shader loading via resource URLs used in `Window::getShader(":/...")`.
- **Risks:** Relative paths to shared assets can break if directory layout changes.
- **Study notes:** Resource aliases match CMake aliases, preserving runtime path consistency across build systems.

### [sources/desktop/qtbase/tests/manual/rhi/stereo/window.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/rhi/stereo/window.cpp)
- **Purpose:** Core rendering implementation for stereoscopic manual demo using QRhi.
- **Important symbols/config:**  
  - Backend/surface selection in constructor (`OpenGLES2`, `Vulkan`, `D3D11/12`).  
  - Lifecycle hooks: `exposeEvent`, `event`, `releaseSwapChain`, `render`.  
  - RHI setup: swapchain, depth-stencil, render pass descriptor, immutable vertex buffer (`cube`), two uniform buffers (`m_ubuf`, `m_ubuf2`) for left/right eye, two SRBs, graphics pipeline with shader packs.  
  - Frame recording: uploads cube once, updates per-eye MVP, renders separate passes to `LeftBuffer` and `RightBuffer`.
- **Dependencies:** `window.h`; Qt RHI + shader APIs (`qrhi`, `qshader`); shared mesh data `../shared/cube.h`; compiled shader resources.
- **Integration role:** Demonstrates stereo path at QRhi level by explicitly targeting left/right render targets in one frame loop.
- **Risks:**  
  - No null-check after `QRhi::create(...)`; failures can lead to dereference crash.  
  - Pipeline depth/cull state is set **after** `m_ps->create()`; depending on QRhi semantics this may be ineffective unless recreated.  
  - Continuous `QTimer::singleShot(0, ...)` render loop can run hot (test app acceptable, but not production-like).
- **Study notes:** Good reference for per-eye resource binding strategy; validate whether stereo swapchain support differs per backend/platform.

### [sources/desktop/qtbase/tests/manual/rhi/stereo/window.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/rhi/stereo/window.h)
- **Purpose:** Declares `Window` class managing QRhi stereo rendering and window events.
- **Important symbols/config:** `Window(QRhi::Implementation)` backend injection; protected RHI/swapchain members; private init/resize/render/record methods; state flags for exposure/swapchain validity; two UBO/SRB sets for stereo eyes.
- **Dependencies:** `QWindow`, `QOffscreenSurface`, `rhi/qrhi.h`, and Vulkan instance when enabled.
- **Integration role:** Central state holder connecting Qt window lifecycle with per-frame RHI command recording.
- **Risks:** Resource ownership is clean (`std::unique_ptr`), but correctness depends on event ordering and explicit `releaseSwapChain()` calls.
- **Study notes:** Header clearly separates lifecycle control (`init`, `render`, `releaseSwapChain`) from per-frame content generation (`recordFrame`), useful for tracing render-flow bugs.

