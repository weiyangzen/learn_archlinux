# Research: sources/desktop/qtbase/tests/auto/gui/rhi/qrhi/tst_qrhi.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/gui/rhi/qrhi/tst_qrhi.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/gui/rhi/qrhi/tst_qrhi.cpp/chunk-d7a633b8fee7-00001-of-00002_research.md` |
| 2 | 262144-362729 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/gui/rhi/qrhi/tst_qrhi.cpp/chunk-d7a633b8fee7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d7a633b8fee7-00001-of-00002`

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

### Chunk 2: `chunk-d7a633b8fee7-00002-of-00002`

## CHUNK Notes: `sources/desktop/qtbase/tests/auto/gui/rhi/qrhi/tst_qrhi.cpp` (chunk `d7a633b8fee7-00002-of-00002`)

### Purpose
This chunk is the backend-compatibility and regression-heavy half of `tst_QRhi`, focused on advanced `QRhi` texture/buffer behavior and cross-API feature validation. It exercises correctness of:
- texture creation/import (multisample, format matrix, native GL import),
- 3D/1D textures (uploads, copies, mipmaps, render targets),
- float/10-bit render targets,
- tessellation pipelines and interface-block ABI mapping,
- storage buffer compute and runtime-sized arrays,
- half-precision vertex attributes,
- lifetime safety when `QRhi` is destroyed before child resources.

### Important symbols / configuration
Key test functions in this chunk:
- `textureWithSampleCount`, `textureFormats`
- `textureImportOpenGL`, `renderbufferImportOpenGL`
- `threeDimTexture`, `oneDimTexture`
- `leakedResourceDestroy`
- `renderToFloatTexture`, `renderToRgb10Texture`
- `tessellation`, `tessellationInterfaceBlocks`
- `storageBuffer`, `storageBufferRuntimeSizeCompute`, `storageBufferRuntimeSizeGraphics`
- `halfPrecisionAttributes`

Common patterns/config:
- `rhiTestData()`/`QFETCH(...)` matrix-tests multiple `QRhi::Implementation` backends.
- Frequent `isFeatureSupported(...)` gates and platform skips (Android/QNX/Null/Vulkan/D3D specifics).
- Offscreen frame flow: `beginOffscreenFrame` -> pass/compute -> readback -> verify.
- Shader assets loaded via `loadShader(":/data/*.qsb")`.
- Validation via pixel-count heuristics, exact pixel checks, and explicit buffer byte-offset checks.

### Dependencies
- Qt Test (`QVERIFY`, `QCOMPARE`, `QSKIP`, `QFAIL`), Qt GUI/Image (`QImage`, `QColor`), Qt RHI (`QRhi*` classes), OpenGL types/functions under `#ifdef TST_GL`.
- Internal helpers referenced but not shown in this chunk: `submitResourceUpdates`, `imageRGBAEquals`, `createSimplePipeline`, `loadShader`, `isAndroidOpenGLSwiftShader`.
- Relies on shader reflection metadata (`QShaderDescription::StorageBlock`, member offsets/sizes).

### Integration role
This is a high-value integration/ABI conformance suite for Qt RHI across Vulkan/Metal/OpenGL/D3D/Null. It verifies not only “does it render” but also:
- resource update semantics,
- backend quirks handling (orientation, feature presence),
- shader interface layout correctness (especially tessellation/storage buffers),
- import/interoperability paths with native GL objects.

### Risks / fragility points
- Backend- and driver-specific behavior is intentionally encoded; many skips indicate known instability zones.
- Hardcoded numeric expectations (pixel thresholds, exact byte offsets in storage buffers) are brittle if shader layouts or packing rules change.
- Comments flag known bugs/workarounds (Android SDK 31/36 issues, SwiftShader, Vulkan copy/RT ordering quirks, Null backend mipmap limitations).
- Tessellation tests depend on non-D3D shader asset readiness (explicitly skipped on D3D11/12).

### Study notes
- Treat this as **conformance + regression history**: comments often explain why odd ordering/guards exist.
- To understand failures, inspect corresponding `:/data/*.qsb` shader sources and reflection output first.
- For storage-buffer tests, focus on std140/std430 stride assumptions and reflected member offsets.
- For image-based assertions, track `isYUpInFramebuffer()` vs `isYUpInNDC()` flips before comparing output.
