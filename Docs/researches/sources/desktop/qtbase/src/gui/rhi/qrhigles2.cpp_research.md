# Research: sources/desktop/qtbase/src/gui/rhi/qrhigles2.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/gui/rhi/qrhigles2.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/gui/rhi/qrhigles2.cpp/chunk-4482163639e7-00001-of-00002_research.md` |
| 2 | 262144-305033 | `Docs/researches/chunks/sources/desktop/qtbase/src/gui/rhi/qrhigles2.cpp/chunk-4482163639e7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4482163639e7-00001-of-00002`

## `sources/desktop/qtbase/src/gui/rhi/qrhigles2.cpp` (chunk 1/2, bytes 0-262144)

### Purpose
Implements Qt RHI’s OpenGL/GLES backend core for:
- Context/surface bootstrap (`QRhiGles2InitParams`, `QRhiGles2::create`, `ensureContext`).
- Runtime capability detection and feature gating (`caps` matrix).
- Command recording and execution for render/compute/resource ops.
- Resource lifetime and deferred GL object destruction.
- Shader/program setup, reflection-driven uniform/sampler binding.
- Pipeline binary cache serialization/deserialization and load/save paths.

This backend intentionally emulates uniform-buffer behavior via per-uniform `glUniform*` updates instead of relying on real UBOs.

### Important symbols / configuration
- Init/config:
  - `QRhiGles2InitParams::{format,fallbackSurface,window,shareContext}`
  - `QRhiGles2InitParams::newFallbackSurface()` (thread/platform constraints; temporary context format resolution).
  - Optional context import via `QRhiGles2NativeHandles::context`.
- Core backend object:
  - `QRhiGles2` with `caps`, `ctx`, `f` (`QOpenGLExtensions`), `releaseQueue`, shader/pipeline caches.
- Capability gates:
  - Extensive `caps.*` flags derived from GL version + extensions (compute, draw indirect, multiview, timestamps, object labels, depth clamp, per-RT blend, etc.).
  - Feature reporting via `isFeatureSupported()` and limits via `resourceLimit()`.
- Command system:
  - Enqueue API methods (`set*`, `draw*`, `resourceUpdate`, pass begin/end) append `QGles2CommandBuffer::Command`.
  - `executeCommandBuffer()` interprets commands into GL calls with lightweight state tracking (`CommandBufferExecTrackedState`).
- Resource tracking/barriers:
  - `trackedRegisterBuffer/Texture`, `trackedBufferBarrier`, `trackedImageBarrier`, `enqueueBarriersForPass`, `BarriersForPass` command.
  - Uses conservative memory barriers (often full-class barrier masks after writes).
- Texture format mapping:
  - `toGlTextureFormat`, `toGlCompressedTextureFormat`, `isTextureFormatSupported`.
- Pipeline cache:
  - `pipelineCacheData()/setPipelineCacheData()` custom blob format with driver/arch checks.
  - `tryLoadFromDiskOrPipelineCache`, `trySaveToDiskCache`, `trySaveToPipelineCache`.
- Shader path:
  - `shaderSource()` picks best GLSL variant from baked `QShader`.
  - `compileShader`, `linkProgram`, uniform/sampler reflection helpers.

### Dependencies
- Qt GUI/OpenGL internals:
  - `QOpenGLContext`, `QOpenGLExtensions`, `QOffscreenSurface`, platform integration/QPA APIs.
  - `QShader`, `QShaderDescription`, `QOpenGLProgramBinaryCache`.
- GL API availability is dynamic:
  - Many functions resolved through `getProcAddress` for desktop-only/extension paths.
- Relies on RHI internal classes from `qrhigles2_p.h` (`QGles2*` resources, command buffer, pipelines, trackers).

### Integration role
This file is the central GLES backend implementation used by Qt RHI to provide a backend-agnostic rendering interface. It translates high-level QRhi commands into GL calls, mediates cross-pass hazards, and enforces backend feature/limit semantics consumed by higher-level Qt rendering code.

### Risks / caveats visible in this chunk
- Uniform emulation complexity:
  - No true UBO binding path; correctness depends on reflection offsets/std140 repacking and pipeline-SRB coupling logic.
- Conservative barrier strategy:
  - Correctness-first but potentially over-synchronizing (performance cost).
- Driver variability:
  - Numerous extension/version fallbacks; behavior may diverge across vendors (compressed formats, program binaries, MSAA resolve paths).
- Context/surface fragility:
  - Fallback/offscreen usage and window-handle validity checks indicate platform-specific failure modes.
- Readback/format limitations:
  - GLES path mostly assumes RGBA readback; partial format support behavior can be lossy.
- Cache compatibility:
  - Pipeline cache guarded by backend id/arch/driver string; strict matching avoids corruption but reduces reuse.
- Chunk ends mid-function (`QGles2Texture::create()`), so texture allocation/upload completion and related error handling are incomplete in this view.

### Study notes for next chunk
- Continue from `QGles2Texture::create()` to confirm:
  - Actual texture storage allocation strategy by target/type/mips/samples.
  - Sampler default state and immutable-storage vs mutable-storage usage.
- Inspect remaining classes likely below:
  - `QGles2Sampler`, `QGles2TextureRenderTarget`, `QGles2GraphicsPipeline`, `QGles2ComputePipeline`, swapchain internals.
- Verify program creation flow end-to-end:
  - Attribute location binding, reflection integration, binary cache insertion points, and failure cleanup paths.

### Chunk 2: `chunk-4482163639e7-00002-of-00002`

## `sources/desktop/qtbase/src/gui/rhi/qrhigles2.cpp` (chunk `chunk-4482163639e7-00002-of-00002`)

### Purpose
This chunk implements the GLES-side lifecycle and wiring for core `QRhi` resources: textures/samplers, render targets, shader resource bindings, graphics/compute pipelines, command buffer/swapchain objects, and timestamp queries. It is the backend glue from high-level Qt RHI objects to concrete OpenGL/GLES objects.

### Important symbols and configuration
- `QGles2Texture`:
  - Texture storage/allocation paths for 1D/2D/3D/array/cubemap/multisample, mutable (`glTexImage*`) vs immutable (`glTexStorage*`) allocation.
  - `createFrom(NativeTexture)` imports external texture id (`owns = false`).
  - `specified` may stay `false` for compressed textures until real data upload.
- `QGles2Sampler::create()`:
  - Converts QRhi sampler enums into GL state (`glminfilter`, `glmagfilter`, wrap modes, compare func).
- `QGles2TextureRenderTarget::create()`:
  - Builds FBOs across many cases: textures vs renderbuffers, cube faces, array layers, multiview, multisample-resolve extension paths.
  - Handles depth/stencil attach quirks (`needsDepthStencilCombinedAttach`).
  - Tracks attachment resource ids via `QRhiRenderTargetAttachmentTracker`.
- `QGles2GraphicsPipeline::create()` / `QGles2ComputePipeline::create()`:
  - Program cache load/compile/link/save flow.
  - Extracts uniforms/samplers from `QShaderDescription` plus generated combined samplers mapping.
- `QGles2SwapChain::createOrResize()`:
  - Updates pixel size/depth-stencil sizing, stereo RT setup, timestamp prep.
- `QGles2SwapChainTimestamps`:
  - Query-object based GPU timestamp pair measurement.

Key feature/capability gates used throughout:
- `rhiD->caps.*` (`multisampledTexture`, `depthTexture`, `glesMultisampleRenderToTexture`, `glesMultiviewMultisampleRenderToTexture`, `maxDrawBuffers`, `timestamps`, etc.)
- `rhiD->rhiFlags` (`EnablePipelineCacheDataSave`, `EnableTimestamps`)
- RT flags like `DoNotStoreDepthStencilContents`, swapchain `sRGB`.

### Dependencies
- OpenGL/GLES API wrappers via `rhiD->f` and extension entry points (`glFramebufferTextureMultiviewOVR`, `glFramebufferTexture2DMultisampleEXT`, etc.).
- Qt RHI/Shader metadata types: `QRhi*`, `QShader`, `QShaderDescription`, attachment tracker, resource registration system.
- Internal backend services: context ensure, pipeline creation timing, cache systems, deferred release queue.

### Integration role
This is the backend execution layer where QRhi object creation/destruction and per-platform capability branching happen. It centralizes:
- Resource ownership/generation bookkeeping (`registerResource`, `unregisterResource`, `generation += 1`).
- Deferred GL object destruction safety.
- Shader reflection-driven runtime binding metadata.
- Swapchain render target state and GPU timestamp querying.

### Risks and edge cases
- Multiview + multisample depth has complex fallback behavior; may force throwaway depth texture and warn if flags don’t match intent.
- Heavy extension-path branching increases portability/debug complexity across drivers/devices.
- Imported native textures (`createFrom`) are non-owned; lifecycle mismatch risk if external owner frees early.
- Compressed textures defer specification; any path expecting immediate `glTexImage`-style allocation must tolerate `specified = false`.
- FBO completeness failures are only detected at creation (`glCheckFramebufferStatus`) and return `false`; callers must handle recreation/failure paths.

### Study notes
- Follow the repeated pattern: `destroy old -> ensure context -> create GL object -> label -> register`.
- For render targets, study attachment logic in this order: color attachments, depth/stencil, multiview/multisample special cases, completeness check.
- For pipelines, focus on cache miss/hit behavior and how uniforms/samplers are gathered from shader reflection and generated sampler mappings.
- Track capability flags first when reading any branch; most behavior pivots on `caps` and `rhiFlags`.
