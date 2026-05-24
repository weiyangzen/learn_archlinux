# Research: sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/simplerhiwidget.qrc

Source group: `group-013672-d1d1522185e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/CMakeLists.txt`
- **Purpose:** Defines the CMake build/install/deploy flow for the `simplerhiwidget` Qt Widgets + RHI example.
- **Important symbols/configuration:** `find_package(Qt6 ... GuiPrivate Widgets)`, `qt_add_executable(...)`, `qt_add_resources(...)` with embedded `.qsb` shaders, `qt_generate_deploy_app_script(...)`.
- **Dependencies:** `Qt6::Core`, `Qt6::Gui`, `Qt6::GuiPrivate`, `Qt6::Widgets`. `GuiPrivate` is explicitly required for `<rhi/qrhi.h>`.
- **Integration role:** Wires source files + shader assets into one runnable example app and sets platform packaging/install behavior.
- **Risks:** Uses private Qt API (`GuiPrivate` / `rhi/qrhi.h`), which is less stable across Qt versions; missing shader assets would fail runtime rendering.
- **Study notes:** Compare with `.pro` to see parallel qmake/CMake maintenance; this file is the modern Qt6 path.

## FILE: `sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/examplewidget.cpp`
- **Purpose:** Implements RHI resource setup and per-frame rendering of a rotating colored triangle inside `QRhiWidget`.
- **Important symbols/configuration:**  
  `vertexData` (pos+color interleaved), `getShader(...)` loading serialized `QShader` from resources, `initialize(...)` creating buffers/SRB/pipeline, `render(...)` updating uniform matrix and issuing draw calls.
- **Dependencies:** `QRhiWidget` lifecycle (`initialize/render`), `QRhi*` objects (`QRhiBuffer`, `QRhiGraphicsPipeline`, `QRhiShaderResourceBindings`, `QRhiCommandBuffer`), resource paths `:/shader_assets/*.qsb`.
- **Integration role:** Core rendering logic consumed by `main.cpp`; depends on resource packaging from build/qrc files.
- **Risks:** Minimal error handling (no explicit checks for shader load/pipeline create success); continuous `update()` drives constant redraw; assumes valid render target size (aspect calculation).
- **Study notes:** Good minimal template for QRhi pipeline setup, uniform updates via `updateDynamicBuffer`, and pass recording order.

## FILE: `sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/examplewidget.h`
- **Purpose:** Declares `ExampleRhiWidget` subclass and owns RHI resources.
- **Important symbols/configuration:** Inheritance from `QRhiWidget`; overrides `initialize(QRhiCommandBuffer*)` and `render(QRhiCommandBuffer*)`; members `m_vbuf`, `m_ubuf`, `m_srb`, `m_pipeline`, `m_viewProjection`, `m_rotation`.
- **Dependencies:** `<QRhiWidget>` plus private header `<rhi/qrhi.h>`, and Qt math/types used by implementation.
- **Integration role:** Defines the widget contract used by app entrypoint and implemented in `.cpp`.
- **Risks:** Tight coupling to private RHI headers; resource lifetime correctness depends on QRhiWidget lifecycle and reinit logic.
- **Study notes:** `m_rhi` change detection in `.cpp` is key to rebuilding GPU state when backend/context changes.

## FILE: `sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/main.cpp`
- **Purpose:** Application entrypoint creating a window with the custom RHI widget.
- **Important symbols/configuration:** `QApplication`, `ExampleRhiWidget`, `QVBoxLayout`, fixed initial window size `1280x720`, `app.exec()`.
- **Dependencies:** Qt Widgets runtime and `examplewidget.h`.
- **Integration role:** Bootstraps UI event loop and hosts rendering widget.
- **Risks:** No ownership issues in practice (Qt parent/layout takes ownership), but intentionally minimal app scaffolding (no controls/error UI).
- **Study notes:** Demonstrates simplest host setup; `QHBoxLayout` include is unused.

## FILE: `sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/simplerhiwidget.pro`
- **Purpose:** qmake build definition for the same example.
- **Important symbols/configuration:** `QT += gui-private widgets`, source/header/resource lists, install target under `$$[QT_INSTALL_EXAMPLES]/widgets/rhi/simplerhiwidget`.
- **Dependencies:** qmake toolchain and `gui-private` module.
- **Integration role:** Legacy/alternative build path mirroring CMake configuration.
- **Risks:** Dual build-system maintenance can drift from CMake over time.
- **Study notes:** Confirms private API requirement and resource bundling expectations.

## FILE: `sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/simplerhiwidget.qrc`
- **Purpose:** Declares shader binaries as Qt resources.
- **Important symbols/configuration:** `<qresource prefix="/">` with `shader_assets/color.vert.qsb` and `shader_assets/color.frag.qsb`.
- **Dependencies:** Runtime shader loading code in `getShader(":/shader_assets/...")`.
- **Integration role:** Enables packaged, path-stable shader access independent of filesystem.
- **Risks:** Resource path mismatch would silently produce invalid `QShader` and break rendering.
- **Study notes:** Resource prefixes must stay aligned with hardcoded lookup strings in `examplewidget.cpp`.

