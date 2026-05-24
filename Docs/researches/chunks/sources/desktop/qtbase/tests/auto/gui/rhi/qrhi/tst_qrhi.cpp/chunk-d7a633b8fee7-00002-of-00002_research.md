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
