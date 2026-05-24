# Research: sources/desktop/qtbase/src/opengl/qopenglpixeltransferoptions.cpp

Source group: `group-014489-9a332f6d4eb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/opengl/qopenglpaintengine.cpp`
- Purpose: Core implementation of `QOpenGL2PaintEngineEx` rendering for `QPainter` over OpenGL (brush fills, strokes, images/pixmaps, text/glyphs, clipping, composition, and GL state sync).
- Important symbols/configuration: `QOpenGL2PaintEngineExPrivate`, `prepareForDraw()`, `updateBrushTexture()`, `updateBrushUniforms()`, `updateMatrix()`, `updateCompositionMode()`, `transferMode(EngineMode)`, stencil helpers (`fillStencilWithVertexArray`, `writeClip`, `resetClipIfNeeded`), texture cache path (`updateTexture`/`bindTexture`), glyph path (`drawCachedGlyphs`), constants for texture units and `GL_STENCIL_HIGH_BIT`.
- Dependencies: `QOpenGLEngineShaderManager`, `QOpenGLTextureCache`, `QOpenGL2GradientCache`, `QOpenGLTextureGlyphCache`, `QTriangulatingStroker`/`QDashedStrokeProcessor`, `qTriangulate`, `QOpenGLContext`/`QOpenGLFunctions`, plus `QPainter` state internals.
- Integration role: This is the bridge between high-level painter ops and low-level GL draw calls; it owns per-frame/per-context state dirtiness, shader-mode selection, VBO/VAO usage, clip/stencil behavior, and fallbacks for unsupported GPU/context features.
- Risks: High GL state fragility (explicitly warns about state cache invalidation when other code binds/activates textures), many feature-dependent branches (advanced blending, stencil availability, NPOT repeat, core vs compatibility profile), precision/snap-to-pixel behavior that can subtly affect text and transforms, and complex stencil clip lifecycle (`maxClip` rollover path).
- Study notes: Track dirty-flag propagation (`matrixDirty`, `brushUniformsDirty`, etc.) to understand correctness/perf; compare fallback paths (triangulation vs stencil) and text formats (`A8`, `A32`, `ARGB`) when investigating rendering differences.

## `sources/desktop/qtbase/src/opengl/qopenglpaintengine_p.h`
- Purpose: Private declarations and inline helpers backing the OpenGL2 paint engine implementation.
- Important symbols/configuration: `EngineMode` enum, texture unit macros, `QOpenGL2PaintEngineState` bitfields, `QOpenGL2PaintEngineEx` public/private interface, `QOpenGL2PaintEngineExPrivate` members and rendering entry points, `QT_GL_VERTEX_ARRAY_TRACKED_COUNT` (=3), inline `uploadData()`/`uploadIndexData()`.
- Dependencies: Private Qt GUI internals (`qpaintengineex_p.h`, shader manager private header, triangulation stroker internals), `QOpenGLBuffer`, `QOpenGLVertexArrayObject`.
- Integration role: Defines the state model and internal API contract used by `qopenglpaintengine.cpp`; concentrates engine state, GL resources, and helper methods.
- Risks: Private API (explicitly unstable), fixed tracked-attribute count may become brittle if shader layouts evolve, and inline upload helpers always allocate/refresh buffers (performance behavior tied to driver/VBO strategy).
- Study notes: Keep this header open while reading `.cpp`; member names map directly to the runtime state machine.

## `sources/desktop/qtbase/src/opengl/qopenglpixeltransferoptions.cpp`
- Purpose: Implements `QOpenGLPixelTransferOptions`, an implicitly-shared value object for GL unpack/pixel-store parameters used during texture uploads.
- Important symbols/configuration: `QOpenGLPixelTransferOptionsData` fields (`alignment`, `skipImages`, `skipRows`, `skipPixels`, `imageHeight`, `rowLength`, `lsbFirst`, `swapBytes`) and simple setters/getters.
- Dependencies: `QSharedData`/`QSharedDataPointer`.
- Integration role: Provides upload-time configuration data likely consumed by texture upload code paths (`QOpenGLTexture` and related uploaders).
- Risks: No validation in setters (invalid GL values can be stored and only fail/behave oddly later in GL calls).
- Study notes: Defaults match GL expectations (`alignment=4`, others mostly 0/false); this file is straightforward and low algorithmic risk.

## `sources/desktop/qtbase/src/opengl/qopenglpixeltransferoptions.h`
- Purpose: Public API declaration for pixel transfer/unpack options in QtOpenGL.
- Important symbols/configuration: Copy/move-enabled implicitly-shared class, `swap()`, and API for all unpack controls.
- Dependencies: `QtOpenGL` global exports, `QSharedDataPointer`.
- Integration role: Header-level contract consumed by users and internal texture upload paths.
- Risks: Header guard name uses “UPLOAD” wording while class is “TRANSFER” (naming inconsistency only, not functional).
- Study notes: Pairs directly with the `.cpp`; no hidden behavior beyond shared-data semantics.

## `sources/desktop/qtbase/src/opengl/qopenglqueryhelper_p.h`
- Purpose: Private runtime function-pointer loader/wrapper for OpenGL query APIs (timer/query support).
- Important symbols/configuration: `QOpenGLQueryHelper` constructor resolves `glGetQueryObject*`, `glBeginQuery`/`glEndQuery`, `glQueryCounter`, etc.; inline wrapper methods forward to function pointers.
- Dependencies: `QOpenGLContext::getProcAddress`, desktop-only (`!QT_CONFIG(opengles2)`).
- Integration role: Utility layer for classes like `QOpenGLTimerQuery` to avoid duplicating proc-resolution code.
- Risks: No null checks before invoking function pointers; correctness depends on caller gating by extension/version support.
- Study notes: When debugging crashes here, verify extension/version probing in caller code rather than this helper.

## `sources/desktop/qtbase/src/opengl/qopenglshadercache_p.h`
- Purpose: Placeholder/private shader cache interface.
- Important symbols/configuration: `CachedShader` class with no-op constructor and methods (`isCached/load/store` always false).
- Dependencies: Forward declarations only (`QOpenGLShaderProgram`, `QOpenGLContext`).
- Integration role: Stub compatibility point; real binary-cache behavior for programs appears elsewhere (`QOpenGLProgramBinaryCache` in shader program code).
- Risks: Easy to misread as active caching; this implementation intentionally does nothing.
- Study notes: Treat as dead/simple shim unless another platform/config replaces it.

## `sources/desktop/qtbase/src/opengl/qopenglshaderprogram.cpp`
- Purpose: Main implementation of `QOpenGLShader` and `QOpenGLShaderProgram`: shader creation/compilation, program assembly/link/bind, attribute/uniform APIs, optional program-binary disk cache flow, and tessellation/geometry/compute capability handling.
- Important symbols/configuration: `QOpenGLShaderPrivate`, `QOpenGLShaderProgramPrivate`, shader type support helpers (`supportsGeometry/Compute/Tessellation`), source preprocessing (`findVersionDirectivePosition`, qualifier defines, optional `#line` insertion, blend-equation header), cacheable shader path (`addCacheableShader*`, `linkBinary`, `QOpenGLProgramBinaryCache`), extensive `setAttribute*`/`setUniform*` overloads.
- Dependencies: `QOpenGLExtraFunctions`, `QOpenGLContext` internals, `QOpenGLVersionFunctionsFactory`, `QOpenGLProgramBinaryCache`, `QSurfaceFormat`, many Qt math/value types.
- Integration role: Foundational OpenGL abstraction used widely by Qt rendering components, including the OpenGL paint engine’s shader manager.
- Risks: Strong context affinity/resource-group assumptions (invalid cross-context use warns/fails), shader source is treated as trusted input (explicit security warning), driver-specific workarounds (Intel compatibility `#version 110`, Mesa `#line` exclusion), and API limitations for modern GLSL features (some matrix/uint uniform notes).
- Study notes: For performance/debugging, follow the `addCacheableShader* -> link() -> linkBinary()` path and confirm when fallback compilation happens; for compile errors, inspect source rewriting around version/precision injection.

