# Research: sources/desktop/qtbase/src/opengl/qopenglcompositorbackingstore.cpp

Source group: `group-014470-558017f6bef3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/opengl/CMakeLists.txt`
- Purpose: Defines the `OpenGL` Qt module build graph (sources, feature-gated files, docs, tracepoints).
- Important symbols/configuration: `qt_internal_add_module(OpenGL)`, feature gates `QT_FEATURE_opengles2`, `QT_FEATURE_vulkan`, `QT_FEATURE_egl`, `APPLE`; compile defines disabling legacy Qt patterns (`QT_NO_FOREACH`, etc.); explicit `NO_UNITY_BUILD_SOURCES`/`NO_PCH_SOURCES`.
- Dependencies: Private deps on `Qt::CorePrivate`, `Qt::GuiPrivate`; public deps on `Qt::Core`, `Qt::Gui`; optional Vulkan headers target.
- Integration role: Central switchboard selecting GL ES vs desktop GL function implementations, compositor support under EGL, Vulkan convenience helpers, and module docs/trace instrumentation.
- Risks: Feature-matrix complexity can cause platform-only breakage; mismatched source inclusion between GLES and desktop paths can hide compile/runtime regressions.
- Study notes: Start here when tracing “why a file is/ isn’t built” on a platform.

## FILE: `sources/desktop/qtbase/src/opengl/qopengl2pexvertexarray.cpp`
- Purpose: Builds vertex arrays from `QVectorPath` for OpenGL paint engine geometry submission.
- Important symbols/configuration: `addPath()`, `addCentroid()`, `addClosingLine()`, `lineToArray()`, `boundingRectDirty`; bezier tessellation via `QBezier::pointAt()` with adaptive threshold.
- Dependencies: `QVectorPath`, `QPainterPath::ElementType`, `QBezier`, `QDataBuffer`-backed storage from header.
- Integration role: Converts high-level painter paths (including curves and subpaths) into linearized vertices and stop indices for fill/outline rendering.
- Risks: Uses `reinterpret_cast` from raw path points; assumes first path element exists; curve subdivision heuristic trades quality vs performance; non-convex fill uses centroid fan strategy that can be fragile for complex self-intersections.
- Study notes: Key behavior difference is `outline` vs filled path handling (centroid insertion + closing lines).

## FILE: `sources/desktop/qtbase/src/opengl/qopengl2pexvertexarray_p.h`
- Purpose: Private data structures/API for 2D paint-engine vertex accumulation.
- Important symbols/configuration: `QOpenGLPoint`, `QOpenGLRect`, `QOpenGL2PEXVertexArray`; inline `addRect()`, `addQuad()`, `addVertex()`.
- Dependencies: `QRectF`, private `qdatabuffer_p.h`, `qvectorpath_p.h`, GL types from `qopenglcontext_p.h`.
- Integration role: Defines memory layout and utility conversion operators used by renderer-side path/rect upload.
- Risks: Private ABI (explicit warning) can change anytime; conversion operators may hide copies; bounding box initialized with sentinels.
- Study notes: `addRect()` duplicates one corner intentionally to form line list style geometry.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglbuffer.cpp`
- Purpose: Implements `QOpenGLBuffer` lifecycle and data/mapping operations over GL buffer objects.
- Important symbols/configuration: `QOpenGLBufferPrivate` (`ref`, `guard`, `usagePattern`, `funcs`), `create()/destroy()/bind()/release()`, `allocate()/write()/read()`, `map()/mapRange()/unmap()`.
- Dependencies: `QOpenGLContext`, `QOpenGLExtensions`, `QOpenGLSharedResourceGuard`, `QOpenGLContextGroup`, core GL buffer APIs.
- Integration role: Public Qt wrapper that enforces context-group ownership and abstracts extension-dependent map/read behavior.
- Risks: Shallow-copy semantics (no COW) can surprise callers; many methods assume current/bound context correctness; ES build disables read path; wrong context group in `bind()` hard-fails.
- Study notes: `create()` recreates extensions object per current context; `stop` conditions include `GL_CONTEXT_LOST` handling during read.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglbuffer.h`
- Purpose: Public API declaration for GL buffer objects in Qt OpenGL module.
- Important symbols/configuration: enums mirror GL constants (`Type`, `UsagePattern`, `Access`, `RangeAccessFlag`), move support (`since 6.5` in docs), shallow-copy class with explicit `destroy()`.
- Dependencies: `QtOpenGL/qtopenglglobal.h`, `QtGui/qopengl.h`, private d-pointer.
- Integration role: Stable interface used by Qt/OpenGL applications and internal engine code for VBO/IBO/PBO operations.
- Risks: API shape implies value semantics but actually shared mutable state.
- Study notes: `Q_DECLARE_SHARED(QOpenGLBuffer)` exists, but semantics are reference-style, not copy-on-write.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglcompositor.cpp`
- Purpose: Internal singleton compositor that draws window texture lists into one target surface/context.
- Important symbols/configuration: static `compositor`, `update()` via single-shot timer, `renderAll()`, `render()`, `ensureCorrectZOrder()` with multi-case sorting rules, `BlendStateBinder`.
- Dependencies: `QOpenGLTextureBlitter`, `QOpenGLFramebufferObject`, `QPlatformTextureList`, `QWindow`, GL fixed-function state calls.
- Integration role: Core composition path for platform plugins without native window manager, including grab-to-image/FBO support.
- Risks: Global singleton and mutable GL state; correctness depends on plugin-managed lifecycle/context targeting; z-order logic is policy-heavy and easy to regress.
- Study notes: Two-pass rendering of `StacksOnTop` textures preserves widget-overlays/embedded GL content semantics.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglcompositor_p.h`
- Purpose: Private interface for compositor and compositor-window adapter contract.
- Important symbols/configuration: abstract `QOpenGLCompositorWindow` (`sourceWindow()`, `textures()`, compositing hooks, backing store accessors); `QOpenGLCompositor` API surface and `topWindowChanged` signal.
- Dependencies: Qt Core object model/signals, `QOpenGLTextureBlitter`, window/context/FBO forward declarations.
- Integration role: Defines what QPA window handles must provide to participate in GL composition.
- Risks: Private header contract can shift; implementations must honor lifetime and callback expectations.
- Study notes: `GrabOrientation` encodes origin handling for readback workflows.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglcompositorbackingstore.cpp`
- Purpose: Backing store implementation that uploads raster `QImage` content into GL texture(s) for compositor consumption.
- Important symbols/configuration: `updateTexture()`, `flush()`, `rhiFlush()`, `notifyComposited()`, dirty-region upload logic with ES2 fallback path.
- Dependencies: `QPlatformBackingStore`, `QRhi`/`QRhiTexture`, `QOpenGLCompositor`, `QPlatformTextureList`, raw GL texture upload APIs.
- Integration role: Bridges QWidget raster rendering and compositor texture list, including mixed paths with `QOpenGLWidget/QQuickWidget` textures.
- Risks: Context-current assumptions are strict; texture locking/unlocking lifecycle must be balanced; ES2 path may copy subimages (perf cost).
- Study notes: Uses `createFrom({m_bsTexture,0})` to wrap native GL texture in QRhi texture for unified composition input.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglcompositorbackingstore_p.h`
- Purpose: Private declaration for OpenGL compositor backing store state and overrides.
- Important symbols/configuration: members for raster image, dirty region, native GL texture id, QRhi wrapper, locked widget texture list.
- Dependencies: QPA backing store APIs and QRhi forward types.
- Integration role: Captures the data model enabling deferred texture upload and compositing synchronization.
- Risks: Multiple ownership domains (Qt object, GL resource, QRhi wrapper) require strict destruction order.
- Study notes: `textures()` returns compositable list combining widget textures + raster backing texture.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglcustomshaderstage.cpp`
- Purpose: Implements attach/detach lifecycle of user custom fragment shader stage for OpenGL2 paint engine.
- Important symbols/configuration: `setOnPainter()`, `removeFromPainter()`, `setUniformsDirty()`, `setInactive()`, stored `m_source`.
- Dependencies: `QOpenGLEngineShaderManager`, `QOpenGL2PaintEngineEx`, `QPainter`, `QPointer`.
- Integration role: Hook point for injecting custom `customShader(...)` code into engine shader pipeline.
- Risks: Only valid with `QPaintEngine::OpenGL2`; manager coupling is stateful; repeated set/remove misuse can leave confusing warnings.
- Study notes: Destructor proactively tells shader manager/shared shader cache to remove custom-stage references.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglcustomshaderstage_p.h`
- Purpose: Private class declaration for custom shader stage extension point.
- Important symbols/configuration: virtual `setUniforms(QOpenGLShaderProgram*)`, protected `setSource()`, non-copyable/non-movable.
- Dependencies: `QOpenGLShaderProgram`, painter forward declarations.
- Integration role: Base class for engine consumers needing runtime shader customization.
- Risks: Private API stability not guaranteed; consumers must manage attachment lifecycle explicitly.
- Study notes: Source is opaque `QByteArray`; manager compares source text for cache cleanup.

## FILE: `sources/desktop/qtbase/src/opengl/qopengldebug.cpp`
- Purpose: Implements `QOpenGLDebugMessage` value type and `QOpenGLDebugLogger` runtime over `GL_KHR_debug`.
- Important symbols/configuration: manual fallback GL debug constants/typedefs; enum conversion helpers; proc pointers (`glDebugMessageControl`, `glDebugMessageCallback`, etc.); context-destruction cleanup slot.
- Dependencies: `QOpenGLContext`, `QOpenGLFunctions`, `QOffscreenSurface`, QObject private API, GL debug extension entry points.
- Integration role: Unified debug-log access, message filtering, custom message insertion, push/pop debug groups, async/sync callback streaming.
- Risks: Strong current-context requirements (especially `stopLogging()`); callback threading can be cross-thread; relies on driver behavior with multiple explicit workarounds for buggy implementations.
- Study notes: `initialize()` dynamically chooses `KHR`-suffixed symbols on GLES; preserves/restores pre-existing GL debug callback and debug-output flags.

## FILE: `sources/desktop/qtbase/src/opengl/qopengldebug.h`
- Purpose: Public API for OpenGL debug messages/logging.
- Important symbols/configuration: `QOpenGLDebugMessage` enums/flags (`Source`, `Type`, `Severity`), `QOpenGLDebugLogger` methods for init, logging modes, filters, group stack, message retrieval.
- Dependencies: QtCore shared-data/flags/metatype and `QOpenGLContext`.
- Integration role: User-facing abstraction to consume and control GL debug output without raw extension handling.
- Risks: API can be called in invalid state unless `initialize()`/context discipline is followed.
- Study notes: Signal `messageLogged` semantics vary by logging mode and driver threading behavior.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglengineshadermanager.cpp`
- Purpose: Builds, caches, selects, and binds shader programs for the OpenGL2 paint engine pipeline.
- Important symbols/configuration: `QOpenGLEngineSharedShaders`, `QOpenGLShaderStorage` (thread-local shared-resource maps), `findProgramInCache()`, `useCorrectShaderProg()`, snippet table population by core-vs-legacy profile.
- Dependencies: shader source table header, `QOpenGLShaderProgram`, `QOpenGLContextPrivate::active_engine`, `CachedShader` disk cache, `QOpenGLCustomShaderStage`.
- Integration role: Central policy engine mapping painter state (brush source, mask, opacity, composition, geometry complexity) to concrete GLSL program combinations.
- Risks: State-combinatorics are large; fallback warnings indicate unsupported/invalid mode combos; cache key for custom stage is source text only; hardcoded cache trimming heuristic.
- Study notes: Attribute enablement is synchronized with chosen program each bind; custom stage only honored for image/texture source paths.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglengineshadermanager_p.h`
- Purpose: Private declarations and design rationale for paint-engine shader pipeline and program metadata.
- Important symbols/configuration: `SnippetName` enum, attribute locations (`QT_*_ATTR`), `QOpenGLEngineShaderProg` cache key fields, manager enums (`MaskType`, `PixelSrcType`, `Uniform`, `OpacityMode`).
- Dependencies: Qt OpenGL + painter internals, private context/custom-stage headers.
- Integration role: Defines the compile-time vocabulary used by shader manager and shader source tables.
- Risks: Tight coupling between enum ordering and snippet table population; private header evolution can silently break external/internal forks.
- Study notes: Large explanatory comment block is key for understanding pipeline stage decomposition and why partial shaders are combined.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglengineshadersource_p.h`
- Purpose: Contains GLSL snippet library (legacy + GLSL 150 core) used to assemble runtime shader programs.
- Important symbols/configuration: `qopenglsl*` string constants for vertex position/main, source-pixel stages, mask stages, composition snippets, and `_core` variants.
- Dependencies: Included by shader manager; assumes matching `SnippetName` enum mapping.
- Integration role: Source-of-truth for shader behavior across brush types, gradients, texture/image sampling, masking, and advanced composition mode hooks.
- Risks: Stringly-typed shader assembly is fragile; missing implementations explicitly noted (`RgbMaskWithGamma*` placeholders); platform-specific ordering hacks (e.g., WASM vertex snippet order).
- Study notes: Core-profile snippets replace deprecated GLSL syntax (`attribute/varying`, `gl_FragColor`) with modern `in/out` and explicit fragment outputs.

