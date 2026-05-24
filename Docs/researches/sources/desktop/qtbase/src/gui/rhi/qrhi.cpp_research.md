# Research: sources/desktop/qtbase/src/gui/rhi/qrhi.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/gui/rhi/qrhi.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/gui/rhi/qrhi.cpp/chunk-2b54e4d08546-00001-of-00002_research.md` |
| 2 | 262144-471742 | `Docs/researches/chunks/sources/desktop/qtbase/src/gui/rhi/qrhi.cpp/chunk-2b54e4d08546-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2b54e4d08546-00001-of-00002`

## `sources/desktop/qtbase/src/gui/rhi/qrhi.cpp` (chunk `chunk-2b54e4d08546-00001-of-00002`)

### Purpose
This chunk is the core API-contract layer for Qt’s Rendering Hardware Interface (QRhi): it documents backend-agnostic behavior in depth and implements many small foundational methods for resource/value types used by all backends.

### Important symbols and configuration
- Backend wiring via compile-time switches:
  - `#include "qrhinull_p.h"` always
  - `#ifndef QT_NO_OPENGL` (`qrhigles2_p.h`)
  - `#if QT_CONFIG(vulkan)` (`qrhivulkan_p.h`)
  - `#ifdef Q_OS_WIN` (`qrhid3d11_p.h`, `qrhid3d12_p.h`)
  - `#if QT_CONFIG(metal)` (`qrhimetal_p.h`)
- Logging categories:
  - `QRHI_LOG_INFO` with env override from `QSG_INFO` to `qt.rhi.general`
  - `QRHI_LOG_RUB` (`qt.rhi.rub`)
- API-wide enums/docs are concentrated here (`QRhi::Feature`, `Flag`, `ResourceLimit`, etc.), effectively defining portability/behavior contracts.
- Implemented helpers:
  - `QRhiImplementation::shaderDescVariableFormatToVertexInputFormat(...)`
  - `QRhiImplementation::byteSizePerVertexForVertexInputFormat(...)`
  - `QRhiImplementation::updateLayoutDesc(...)`
- Core object methods:
  - `QRhiResource` ctor/id generation, `deleteLater()`, `setName()`, `globalResourceId()`, `rhi()`
  - Base/default no-op or unsupported returns (`createFrom`, `nativeTexture`, `nativeBuffer`, shading-rate map creation, etc.) that backends override.
- Many static factory builders for `QRhiShaderResourceBinding` (`uniformBuffer`, `sampledTexture`, `imageLoadStore`, `bufferLoadStore`, etc.) and layout/content comparison logic (`isLayoutCompatible`, `operator==` partially shown).

### Dependencies
- Qt private GUI/RHI headers (`qrhi_p.h` and backend private headers).
- Qt logging infrastructure (`QLoggingCategory`, `qloggingregistry_p.h`).
- Shader reflection/types via `QShaderDescription`.
- Qt value/container types (`QImage`, `QByteArray`, `QVector`, etc.).

### Integration role
This file acts as the “contract + shared utility” spine between high-level renderers (Qt Quick/Quick3D/custom engines) and concrete backend implementations (Vulkan/Metal/D3D/OpenGL/Null). Backends plug into these abstractions; callers rely on the documented lifecycle/feature semantics here.

### Risks and sharp edges highlighted in this chunk
- Resource lifetime hazards inside a frame (`beginFrame`/`endFrame`) despite deferred native destruction.
- Heavy reliance on correct feature probing before using advanced paths (multiview, VRS, texture view formats, depth resolve, indirect draw, etc.).
- Strict flag/type compatibility requirements (texture/buffer usage flags must match intended operations).
- Portability pitfalls explicitly called out (alignment, backend-specific limits, unsupported combinations, array bindings completeness).
- Partial chunk ends mid-`QRhiShaderResourceBinding::operator==`; full comparison behavior not visible yet.

### Study notes
- Treat this file as normative behavior documentation, not just implementation.
- Follow-up reading should continue in chunk 2 for:
  - completion of binding equality logic,
  - remaining resource/pipeline/swapchain classes,
  - backend interaction points that consume these contracts.

### Chunk 2: `chunk-2b54e4d08546-00002-of-00002`

## `sources/desktop/qtbase/src/gui/rhi/qrhi.cpp` (chunk 2/2) Research Notes

### Purpose
This chunk is the core contract-and-plumbing layer of Qt RHI after type declarations: it mixes API docs with concrete utility/runtime code that enforces resource/pipeline rules, delegates command recording to backend implementations, and provides lifecycle, capability, and diagnostics behavior.

### Important symbols / configuration
- `QRhiShaderResourceBinding` comparison/hash/debug:
  - `operator==`, `operator!=`, `qHash(...)`, `QDebug operator<<`.
  - Handles binding types: uniform buffer, sampled texture(s), texture, sampler, image load/store, storage buffer.
- `QRhiGraphicsPipeline`, `QRhiSwapChain`, `QRhiComputePipeline`, `QRhiCommandBuffer`:
  - Mostly contract docs + thin forwarding wrappers into backend (`m_rhi->...`).
  - Key flags/features documented (e.g. `UsesShadingRate`, `UsesIndirectDraws`, swapchain HDR formats, debug marker behavior).
- `QRhiImplementation` core helpers:
  - Resource leak reporting in destructor (`QT_RHI_LEAK_CHECK` in release).
  - Texture format math: `isCompressedFormat`, `compressedFormatInfo`, `textureFormatInfo`, `isStencilSupportingFormat`.
  - Validation: `sanityCheckGraphicsPipeline`, `sanityCheckShaderResourceBindings`, `sanityCheckResourceOwnership`.
  - Sample count fallback logic: `effectiveSampleCount`.
  - Backend factory: `QRhiImplementation::newInstance(...)` with compile/platform guards (`QT_CONFIG(vulkan)`, `QT_NO_OPENGL`, `Q_OS_WIN`, `QT_CONFIG(metal)`, `QRHI_D3D12_AVAILABLE`).
- `QRhi` lifecycle/frame control:
  - `create`, `probe`, `enumerateAdapters`, `beginFrame/endFrame`, `beginOffscreenFrame/endOffscreenFrame`, `finish`, `releaseCachedResources`, `pipelineCacheData` APIs.
  - `updateSwapChainProxyData` (notably Metal main-thread proxy path).
- `QRhiResourceUpdateBatch` + private pool logic:
  - Buffer/texture upload/copy/readback/gen-mips command collection.
  - Pool growth strategy up to 64 batches, reuse heuristics, memory trimming.
- `QRhiPassResourceTracker`:
  - Registers per-pass buffer/texture access and stage, detects conflicting use, computes conservative “earlier stage” for barriers.
- Misc utilities:
  - `QRhiGlobalObjectIdGenerator::newId()` atomic ID source.
  - `clampedSubResourceUploadSize(...)` clamps invalid upload regions with warning.

### Dependencies
- Strong QtCore/QtGui internals usage: `QDebug`, `QWarning`, `QThread`, `QByteArray`, `QImage`, `QMatrix4x4`, atomics, containers.
- Backend-specific classes referenced behind compile flags: `QRhiNull`, `QRhiVulkan`, `QRhiGles2`, `QRhiD3D11`, `QRhiD3D12`, `QRhiMetal`.
- Relies on private/internal structures (`QRhiImplementation`, `QRhiResourceUpdateBatchPrivate`) and backend virtual dispatch surface.

### Integration role
This code is the central mediator between high-level QRhi public API calls and backend-native execution:
- Defines API invariants and expected call ordering (frame/pass/resource semantics).
- Routes all recording and resource actions to backend implementations.
- Supplies generic validation, fallback decisions, batching, and diagnostics shared by all backends.
- Encodes cross-backend compatibility behavior (coordinate conventions, sample count negotiation, feature checks).

### Risks / edge cases
- Hash quality risk: `qHash(QRhiShaderResourceBinding)` hashes only key pointer fields for some types (not all compared fields), increasing collision likelihood (correctness preserved by `operator==`).
- Validation asymmetry:
  - Some checks are debug-only (`sanityCheckShaderResourceBindings` duplicate detection, only first 64 bindings checked).
  - Misuse often warns but continues (can defer failures to backend/native API).
- Resource update pool exhaustion:
  - Hard cap at 64 batches; `nextResourceUpdateBatch()` can return null after warning.
- Lifetime/thread hazards:
  - Many APIs require strict frame/pass windows and non-cached per-frame objects.
  - Swapchain sizing docs highlight non-atomic/live surface size vs stable `currentPixelSize()`.
- Silent clamping behavior:
  - `clampedSubResourceUploadSize()` corrects out-of-bounds uploads by shrinking, which can hide upstream bugs if warnings are ignored.
- Cross-backend feature variance:
  - Extensive “supported-if-feature” behavior means portability bugs if callers assume availability (indirect multi-draw, base instance, wide lines, HDR, multiview, etc.).

### Study notes
- Treat this file as the QRhi “behavior spec + default glue”; backend files implement actual GPU/API calls.
- For debugging rendering issues, correlate:
  - Validation warnings here,
  - backend feature reports (`isFeatureSupported`, `resourceLimit`),
  - and pass/resource sequencing around `beginPass/endPass`, `setShaderResources`, update-batch submission.
- For performance analysis, focus on:
  - update-batch reuse/trim logic,
  - pipeline cache APIs,
  - and sample count fallback behavior.
