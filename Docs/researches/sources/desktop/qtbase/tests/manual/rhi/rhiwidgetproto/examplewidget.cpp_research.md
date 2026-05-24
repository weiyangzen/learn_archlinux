# Research: sources/desktop/qtbase/tests/manual/rhi/rhiwidgetproto/examplewidget.cpp

Source group: `group-017303-2eb2dc6dd2b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/rhiwidgetproto/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test target `rhiwidgetproto` for experimenting with `QRhiWidget`-based rendering in Widgets.
- **Important symbols/config:** `qt_internal_add_manual_test(...)` links `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`; embeds precompiled shaders via `qt_internal_add_resource(...)` under `:/texture.vert.qsb` and `:/texture.frag.qsb`.
- **Dependencies:** Qt internal CMake APIs and shader assets from `../shared/`.
- **Integration role:** Build-time glue connecting widget/proto sources with runtime resource lookup used in `ExampleRhiWidget::initScene()`.
- **Risks:** Resource alias/path mismatch would make shader loading fail (`Q_ASSERT(vs/fs.isValid())` later aborts in debug).
- **Study notes:** Confirms this is a manual/internal test, not a public module build recipe.

### `sources/desktop/qtbase/tests/manual/rhi/rhiwidgetproto/examplewidget.cpp`
- **Purpose:** Implements a concrete `QRhiWidget` subclass rendering a textured cube; supports live text texture updates and rotation updates.
- **Important symbols/config:**  
  - `ExampleRhiWidget::initialize()` handles QRhi/output-texture changes, DS/RT/RP lifecycle, projection setup.  
  - `initScene()` builds GPU resources: vertex/uniform buffers, texture/sampler, SRB, graphics pipeline, shader stages.  
  - `updateMvp()` and `updateCubeTexture()` queue `QRhiResourceUpdateBatch` updates.  
  - `render()` applies dirty flags, begins offscreen pass into widget texture, binds pipeline/resources/vertex inputs, draws 36 vertices.
- **Dependencies:** `QRhi*` ecosystem, `cube` geometry from `../shared/cube.h`, Qt painting (`QPainter`) to generate CPU-side texture content, serialized shaders from qrc.
- **Integration role:** Demonstrates intended subclass contract of `QRhiWidget` (`initialize` + `render`) and validates render-to-texture composition path.
- **Risks:**  
  - Uses `Q_ASSERT` for shader validity (debug hard-fail, release may continue with invalid pipeline state).  
  - Resource update batching is stateful (`scene.resourceUpdates` reused/null-reset); incorrect sequencing could drop updates if modified later.  
  - Uniform buffer sized `68` bytes (64 matrix + 4 flip flag) is layout-sensitive.
- **Study notes:** Good reference implementation for handling rhi/texture replacement and resize-safe render target rebuilds.

### `sources/desktop/qtbase/tests/manual/rhi/rhiwidgetproto/examplewidget.h`
- **Purpose:** Declares the demo renderer widget API and internal render state.
- **Important symbols/config:** `setCubeTextureText()` and `setCubeRotation()` set dirty flags + `update()`; `scene` struct owns RHI resources; `itemData` caches UI-driven state.
- **Dependencies:** Inherits local `QRhiWidget`; uses `QScopedPointer` for QRhi resource ownership.
- **Integration role:** Bridge between UI controls (`main.cpp`) and render-loop updates (`examplewidget.cpp`).
- **Risks:** Thread affinity assumed to be GUI thread; direct mutable shared state is not synchronized (acceptable for this usage).
- **Study notes:** Dirty-flag pattern avoids rebuilding resources every frame.

### `sources/desktop/qtbase/tests/manual/rhi/rhiwidgetproto/main.cpp`
- **Purpose:** Manual test UI harness for `ExampleRhiWidget`.
- **Important symbols/config:**  
  - `qputenv("QSG_INFO","1")` enables scenegraph/RHI diagnostics.  
  - Text field updates cube texture text; slider updates cube rotation.  
  - “Grab to image” invokes `grabTexture()` and optional PNG save.  
  - Explicit-size checkbox toggles fixed render texture size (`128x128`).  
  - Button reparenting toggles widget between child/top-level to exercise QRhi transition paths.
- **Dependencies:** Qt Widgets controls/dialogs; `ExampleRhiWidget`.
- **Integration role:** Drives code paths for resize, reparent, offscreen grab, and per-frame updates.
- **Risks:** Reparent toggling with `WA_DeleteOnClose` can be fragile if lifecycle assumptions change; `TEST_OFFSCREEN_GRAB` false by default so that path is mostly opt-in.
- **Study notes:** This file is effectively a scenario matrix for validating `QRhiWidget` behavior under state transitions.

### `sources/desktop/qtbase/tests/manual/rhi/rhiwidgetproto/rhiwidget.cpp`
- **Purpose:** Prototype/base implementation of `QRhiWidget`: QWidget that renders into an internal `QRhiTexture` and lets top-level composition consume it.
- **Important symbols/config:**  
  - Constructor checks `RhiBasedRendering` capability, configures default API per OS (Metal/D3D11/OpenGL), enables RHI mode.  
  - `paintEvent()` ensures QRhi + texture, calls virtual `initialize()` on texture-size change, records offscreen frame, calls virtual `render()`.  
  - `event()` handles `WindowChangeInternal` (invalidates exported texture) and `Show` (forces paint).  
  - `QRhiWidgetPrivate::ensureRhi()/ensureTexture()` manage compatibility, texture creation/rebuild, fallback handling.  
  - `grabTexture()` supports offscreen rendering/readback, including when widget is not in an onscreen hierarchy (creates dedicated `QBackingStoreRhiSupport` QRhi).
- **Dependencies:** Qt private internals (`QWidgetPrivate`, `QGuiApplicationPrivate`, `QPlatformIntegration`, `QBackingStoreRhiSupport`), QRhi API, backing-store RHI composition.
- **Integration role:** Core abstraction enabling subclasses (like `ExampleRhiWidget`) to supply GPU rendering while staying in QWidget-based UIs.
- **Risks:**  
  - Relies on Qt private APIs (`*_p.h`) and internal behavior; unstable across Qt versions.  
  - One-top-level/one-API constraint: mixed API requests in same window can break rendering.  
  - `grabTexture()` currently limited to `RGBA8`; other formats require custom readback.
- **Study notes:** The long docs inside this file are the primary contract for subclass authors, especially resource reset rules when `rhi`/`outputTexture` changes.

### `sources/desktop/qtbase/tests/manual/rhi/rhiwidgetproto/rhiwidget.h`
- **Purpose:** Public-facing prototype interface for the widget class.
- **Important symbols/config:** `Api` enum, debug-layer controls, texture format controls, `explicitSize` property/signal, virtual hooks `initialize()` and `render()`, and `grabTexture()`.
- **Dependencies:** `QWidget`, `QRhi` headers.
- **Integration role:** Declares extension points consumed by subclasses and properties used by UI harness (`setExplicitSize`).
- **Risks:** API is prototype/manual-test context, not guaranteed stable public Qt API.
- **Study notes:** Cleanly separates policy/configuration from implementation details in private header.

### `sources/desktop/qtbase/tests/manual/rhi/rhiwidgetproto/rhiwidget_p.h`
- **Purpose:** Private state container and QWidget-private override points for `QRhiWidget`.
- **Important symbols/config:**  
  - Overrides `texture()` to expose `t` unless `textureInvalid` is set.  
  - Stores `rhi`, render texture `t`, `config`, `format`, `explicitSize`, `offscreenRenderer`, and helper flags.  
  - Declares `ensureRhi()` / `ensureTexture()`.
- **Dependencies:** `QWidgetPrivate`, `QBackingStoreRhiSupport` private API.
- **Integration role:** Connects `QRhiWidget` into Qt backing-store composition pipeline by providing texture and RHI config to internals.
- **Risks:** Strong coupling to internal/private Qt structs and virtual hooks; high maintenance risk if internals shift.
- **Study notes:** `textureInvalid` is key during window changes to avoid exposing stale textures from old RHI contexts.

