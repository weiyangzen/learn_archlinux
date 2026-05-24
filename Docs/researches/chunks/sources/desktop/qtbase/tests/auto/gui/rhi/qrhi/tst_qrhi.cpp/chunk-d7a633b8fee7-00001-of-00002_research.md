## `sources/desktop/qtbase/tests/auto/gui/rhi/qrhi/tst_qrhi.cpp` (CHUNK 1/2: bytes 0–262144)

### Purpose
Comprehensive Qt Test suite for `QRhi` (Qt Rendering Hardware Interface) behavior across backends (`Null`, OpenGL ES, Vulkan, D3D11/12, Metal).  
This chunk validates creation, capabilities, native handle interop/import, resource updates, render correctness, SRB/renderpass compatibility, swapchain/offscreen flows, and indirect draw paths.

### Important Symbols / Configuration
- **Backend gating macros**: `TST_GL`, `TST_VK`, `TST_D3D11`, `TST_D3D12`, `TST_MTL`.
- **Parameterized test plumbing**:
  - `rhiTestData()` and templated `rhiTestDataWithParam(...)`.
  - `QFETCH(QRhi::Implementation, impl)` + `QFETCH(QRhiInitParams *, initParams)`.
- **Lifecycle setup**:
  - `initTestCase()` configures GL default format/fallback surface, Vulkan instance/layers/extensions, D3D debug layers.
  - `cleanupTestCase()` destroys Vulkan instance and fallback surface.
- **Helper utilities**:
  - `submitResourceUpdates(...)` (offscreen frame submit path),
  - `imageRGBAEquals(...)` (fuzzy pixel compare),
  - `loadShader(...)`,
  - `createSimplePipeline(...)`, `createMRTBLPipeline(...)`,
  - `setWindowType(...)`.
- **Feature/limit probing** via `isFeatureSupported(...)`, `resourceLimit(...)`, `supportedSampleCounts()`, `pipelineCacheData()`.

### Dependencies
- Qt test/framework + GUI stack: `QTest`, `QWindow`, `QOffscreenSurface`, `QPainter`, `QImage`, `QShader`.
- Private/internal Qt APIs: `<private/qrhi_p.h>`, `QGuiApplicationPrivate`, `QPlatformIntegration`.
- Backend-native APIs conditionally: Vulkan (`QVulkanInstance`, `QVulkanFunctions`), OpenGL context/functions, D3D/Metal native handle structs.
- Embedded shader/assets from `:/data/*.qsb` and image assets like `:/data/qt256.png`.

### Integration Role
Acts as backend-conformance/regression coverage for Qt’s RHI abstraction.  
It checks that high-level API contracts map correctly to backend-specific behavior (orientation, resource lifetimes, readback timing, compatibility semantics, indirect draw behavior, multiview, per-target blending) and protects against known regressions (`QTBUG-*` references in comments/tests).

### Risks / Fragility Points
- **Environment-sensitive**: many `QSKIP` paths (offscreen platform, unsupported features, distro/driver quirks, SwiftShader).
- **Async timing**: swapchain readbacks depend on `MaxAsyncReadbackFrames`; potential flake risk.
- **Backend divergence**: Y-up/NDC differences, readback format/channel ordering, mip/layer behavior.
- **Private API usage** (`qrhi_p.h`) ties tests to internal Qt implementation details.
- **Chunk boundary**: file is truncated here mid-`pipelineCache()` continuation; full conclusions for cache behavior need chunk 2.

### Study Notes
- This file is a strong map of expected `QRhi` semantics; use it as executable spec.
- The most reusable patterns:
  - Offscreen frame for synchronous readback validation.
  - Feature-gated assertions before backend-specific checks.
  - SRB layout compatibility tests to separate **layout** from **bound resources**.
  - Indirect draw tests (baseline, custom stride, compute-written args, high draw count) as backend stress coverage.
