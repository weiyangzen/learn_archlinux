# Research: sources/desktop/qtbase/tests/manual/rhi/vrs/vrs_metaltest.mm

Source group: `group-017320-c49dd395061c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/vrs/CMakeLists.txt`

**Purpose**
- Defines a Qt manual test target `vrs` for QRhi Variable Rate Shading experiments.

**Important symbols / configuration**
- `qt_internal_add_manual_test(vrs ...)` creates the test binary with `vrs.cpp`.
- Links `Qt::Gui` and `Qt::GuiPrivate` (private RHI/testing APIs are required).
- Bundles shader/texture assets via `qt_internal_add_resource` and `QT_RESOURCE_ALIAS`:
  - `texture.vert.qsb`
  - `texture.frag.qsb`
  - `qt256.png`
- `qt_internal_extend_target(... CONDITION QT_FEATURE_metal ...)` conditionally adds `vrs_metaltest.mm`.
- Includes shared ImGui integration:
  - `imgui_base=../shared/imgui`
  - `include(${imgui_base}/imgui.cmakeinc)`

**Dependencies**
- Qt build internals macros (`qt_internal_*`).
- Shared test framework/resources under `../shared/`.
- Metal-specific Objective-C++ source when feature-enabled.

**Integration role**
- Build glue between shared manual RHI test infrastructure, VRS sample code, and optional platform backend hooks (Metal).

**Risks**
- Heavy reliance on internal/private Qt build APIs/macros makes this unsuitable as stable external CMake pattern.
- Resource paths are relative to neighboring shared test assets; repo moves can break build.

**Study notes**
- Good reference for how Qt internal tests package `.qsb` shaders and attach optional backend-specific sources by feature flag.

---

### FILE: `sources/desktop/qtbase/tests/manual/rhi/vrs/vrs.cpp`

**Purpose**
- Interactive manual test app for QRhi Variable Rate Shading (per-draw and map/image-based), with ImGui controls and visualization.

**Important symbols / configuration**
- Global state struct `d` stores all GPU resources, toggles, feature flags, map objects, and per-instance transforms.
- `CUBE_COUNT = 10`; instanced-like loop uses dynamic UBO offsets (one draw per cube).
- Pipeline:
  - `QRhiGraphicsPipeline::UsesShadingRate` enabled.
  - Vertex/fragment shaders loaded from resources (`:/texture.vert.qsb`, `:/texture.frag.qsb`).
- Feature probes in `customInit()`:
  - `QRhi::VariableRateShading`
  - `QRhi::VariableRateShadingMap`
  - `QRhi::VariableRateShadingMapWithTexture`
  - also caches `supportedShadingRates(sampleCount)`.
- Two rendering paths:
  - Direct to swapchain.
  - Texture-based offscreen RT (`d.outTexture` + `d.texRt`) then shown in ImGui.
- Rate map application logic:
  - Deferred via `d.applyRateMapPending` and processed in `customBeforeFrame()` (safe point before `beginFrame`).
  - Recreates RT/pass descriptor/pipeline when toggling shading map on/off.
- Image-based VRS map path:
  - Creates `R8UI` texture with `UsedAsShadingRateMap`.
  - Builds `QRhiShadingRateMap` from texture.
  - Also builds RGBA copy for ImGui visualization.
- Metal-native fallback path (`QT_CONFIG(metal)` + map support):
  - Creates `QRhiShadingRateMap` from backend-native pointer (`quint64` payload).

**Dependencies**
- Shared test framework (`examplefw.h`) and geometry (`cube.h`).
- Qt RHI classes (`QRhi*`, swapchain, pipeline, resource updates).
- ImGui renderer integration from shared infrastructure.
- `QPainter` + `QImage` used to synthesize shading-rate image.
- Optional external symbols from `vrs_metaltest.mm`: `makeRateMap`, `releaseRateMap`.

**Integration role**
- Serves as the primary behavioral testbed for backend VRS support, exercising:
  - capability reporting,
  - per-draw shading rate API,
  - shading-rate map attachment to swapchain/offscreen targets,
  - runtime reconfiguration constraints.

**Risks**
- Global mutable singleton-style state (`d`) increases coupling and makes lifecycle errors easier.
- Resource lifetime is mixed: most objects in `releasePool`, but `initialUpdates` and native map have custom paths.
- Frequent pipeline/RT recreation on UI toggles may mask subtle backend synchronization issues.
- Image map encoding uses magic value `0xA` for “4x4”; backend interpretation assumptions are implicit.
- Potential undefined context for `sampleCount` UI print (`ImGui::Text("Sample count: %d", sampleCount);`) depends on external symbol from framework; easy to break if not provided.

**Study notes**
- Key pattern: defer swapchain/renderpass-affecting changes to pre-frame hook (`customBeforeFrame`) rather than mid-frame UI callback.
- Demonstrates practical handling of `ubufAligned()` and dynamic offsets for multiple object draws.
- Useful cross-backend example for both abstract (`QRhiShadingRateMap::createFrom(texture)`) and native-handle map creation.

---

### FILE: `sources/desktop/qtbase/tests/manual/rhi/vrs/vrs_metaltest.mm`

**Purpose**
- Metal-specific helper to create/release `MTLRasterizationRateMap` used by the manual test’s native VRS-map path.

**Important symbols / configuration**
- `makeRateMap(QRhi *rhi, QSize outputSizeInPixels)`:
  - extracts `MTLDevice` from `QRhiMetalNativeHandles`.
  - builds `MTLRasterizationRateMapDescriptor` and one layer (`8x8` zones).
  - defaults sample storage to `1.0`, then lowers border rows/columns to `0.25`.
- `releaseRateMap(void *map)` manually sends Objective-C `release`.

**Dependencies**
- `<Metal/Metal.h>`
- Qt RHI native handles (`<rhi/qrhi.h>`, `QRhiMetalNativeHandles`).

**Integration role**
- Supplies backend-native object for `vrs.cpp` when using Metal path where texture-based VRS image path is not selected.

**Risks**
- Manual retain/release ownership is fragile; mismatch with Qt backend retention behavior can leak or over-release.
- Hardcoded 8x8 zone count and simplistic edge-only scaling are explicitly incomplete and non-general.

**Study notes**
- Good example of bridging Qt’s backend-agnostic `QRhi` with platform-native objects through `nativeHandles()` and opaque pointer handoff.

