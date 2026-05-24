# Research: sources/desktop/qtbase/src/opengl/qopengltextureblitter.cpp

Source group: `group-014490-633554b1543e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/opengl/qopenglshaderprogram.h`
- Purpose: Declares Qt’s high-level shader and program wrappers (`QOpenGLShader`, `QOpenGLShaderProgram`) for compile/link/bind and uniform/attribute updates.
- Important symbols/configuration: `ShaderTypeBit` includes vertex/fragment/geometry/tessellation/compute; `addCacheableShaderFromSource*`; large overload sets for `setUniformValue*`, `setUniformValueArray*`, `setAttribute*`; `hasOpenGLShaders()` and `hasOpenGLShaderPrograms()` capability checks.
- Dependencies: `QObject`, Qt math/vector/matrix/color types, OpenGL types (`GLuint`, `GLenum`), `QOpenGLContext`; PIMPL via `Q_DECLARE_PRIVATE`.
- Integration role: Core API used by higher-level Qt OpenGL utilities (including blitting) to hide raw GL program management and provide Qt-type-friendly uploads.
- Risks: Heavy overload surface increases misuse risk (wrong overload/type, string-based location lookups in hot paths); behavior is context-dependent but context ownership/lifetime constraints are not visible in this header.
- Study notes: Follow call order in usage sites: compile/add shaders -> `link()` -> `bind()` -> set attributes/uniforms; prefer cached integer locations over repeated name lookups.

## `sources/desktop/qtbase/src/opengl/qopengltexture.cpp`
- Purpose: Implements `QOpenGLTexture` lifecycle, storage allocation, data upload, feature detection, parameter setting, and texture-view creation across many GL targets/formats.
- Important symbols/configuration: `QOpenGLTexturePrivate::create/destroy`; `allocateMutableStorage()` vs `allocateImmutableStorage()` chosen by `isUsingImmutableStorage()`; large format helpers (`isSizedTextureFormat`, `isCompressedFormat`, pixel format/type compatibility maps); `hasFeature()` extension/version gate logic; auto-mipmap path (`autoGenerateMipMaps`).
- Dependencies: `QOpenGLTextureHelper` (DSA-style wrappers/simulation), `QOpenGLFunctions`, `QOpenGLContext`, private context internals, many Qt GUI value types.
- Integration role: Main bridge between Qt API and target-specific GL calls (`glTexture*`, `glCompressedTexture*`, parameter APIs), with defensive capability checks and warnings.
- Risks: Very branch-heavy target/format matrix is regression-prone; context-sharing constraints in `destroy()` can leave leaked GL objects if called under wrong context; compressed-format mutable-storage path has special no-op allocation behavior that can surprise callers; ES/vendor quirks (e.g., Mali immutable-storage blacklist) can diverge behavior by device.
- Study notes: Trace texture state machine as `setFormat/setSize/setMipLevels/setLayers/setSamples -> allocateStorage -> setData/setCompressedData`; pay attention to target-specific unsupported paths that only warn and return.

## `sources/desktop/qtbase/src/opengl/qopengltexture.h`
- Purpose: Public API declaration for `QOpenGLTexture`, exposing creation, storage, uploads, sampling/wrapping/LOD, and feature queries.
- Important symbols/configuration: Extensive GL-mapped enums (`Target`, `TextureFormat`, `PixelFormat`, `PixelType`, `Feature`, etc.); overload families for `setData` and `setCompressedData`; texture-view API; `Q_GADGET` + PIMPL.
- Dependencies: Qt OpenGL global exports, `QImage`, `QColor`, GL enums/constants, `QScopedPointer`.
- Integration role: User-facing contract implemented by `qopengltexture.cpp`, consumed by Qt rendering code and application GL paths.
- Risks: API is broad and low-level; many calls are valid only before storage allocation or under specific feature support; incorrect sequencing often fails at runtime with warnings rather than compile-time errors.
- Study notes: Use this as the authoritative contract/invariants list, then verify actual enforcement paths in `qopengltexture.cpp`.

## `sources/desktop/qtbase/src/opengl/qopengltexture_p.h`
- Purpose: Private implementation state and internal helpers for `QOpenGLTexture`.
- Important symbols/configuration: Core state (`textureId`, `target`, `bindingTarget`, format/class, dimensions, mip/layer/sample config, feature flags); helper methods for binding, storage allocation, uploads, wrap modes, texture views, mip computations.
- Dependencies: Private Qt headers (`qobject_p.h`), `QOpenGLTextureHelper`, `QOpenGLFunctions`, `QOpenGLContext`.
- Integration role: Internal backbone used by public API methods; centralizes state transitions and GL dispatch.
- Risks: This is non-stable private API; assumptions here (e.g., `maximumMipLevelCount`, `mipLevelSize`, feature flags) directly affect correctness across all texture targets.
- Study notes: Read alongside `qopengltexture.cpp`; most behavior complexity is driven by this struct’s fields and helper semantics.

## `sources/desktop/qtbase/src/opengl/qopengltextureblitter.cpp`
- Purpose: Implements a lightweight textured-quad blitter with shader variants and reusable buffers/VAO.
- Important symbols/configuration: Embedded GLSL strings (GLSL 100/150, 2D/rectangle/external OES); `QOpenGLTextureBlitterPrivate::Program` cache; `targetToProgramIndex`; `prepareProgram()` uniform/attrib setup; transform helpers for normalized vs rectangle textures.
- Dependencies: `QOpenGLShaderProgram`, `QOpenGLBuffer`, `QOpenGLVertexArrayObject`, `QOpenGLFunctions`, `QOpenGLExtraFunctions`, current `QOpenGLContext`.
- Integration role: Convenience rendering utility for showing texture/FBO results without duplicating shader+quad setup.
- Risks: Requires correct context and explicit `create()`/`bind()` sequencing; assumes caller preserves compatible GL state between `bind()` and `blit()`; unsupported target falls back with warning; rectangle path depends on querying texture level width/height.
- Study notes: Follow lazy program compilation path (`create()` builds 2D first, others on demand); source-origin flip is done via texture matrix, avoiding CPU image flips.

## `sources/desktop/qtbase/src/opengl/qopengltextureblitter.h`
- Purpose: Public interface for the blitter utility class.
- Important symbols/configuration: `Origin` enum (top-left vs bottom-left), `create/destroy`, target capability checks, `bind/release`, swizzle/opacity controls, two `blit` overloads, static transform helpers.
- Dependencies: OpenGL enums, Qt matrix classes, PIMPL private class.
- Integration role: Thin API shell over `qopengltextureblitter.cpp`, intended for 2D compositing paths and FBO-to-screen presentation.
- Risks: API does not enforce lifecycle/state at compile time; misuse (no `create()`, wrong target support) leads to runtime failure paths.
- Study notes: Use `targetTransform()`/`sourceTransform()` helpers to avoid manual NDC/UV math mistakes.

## `sources/desktop/qtbase/src/opengl/qopengltexturecache.cpp`
- Purpose: Implements per-share-group GL texture cache for `QImage`/`QPixmap` uploads, with cleanup hooks and size-bounded eviction.
- Important symbols/configuration: Global wrapper (`QOpenGLTextureCacheWrapper`) installs `QImagePixmapCleanupHooks`; env knob `QT_OPENGL_TEXTURE_CACHE_SIZE`; cache lookup by `cacheKey`; upload path through `QOpenGLTextureUploader::textureImage`; result flags via `BindResultFlag::NewTexture`.
- Dependencies: `QOpenGLSharedResource` infrastructure, `QOpenGLTextureUploader`, `QImagePixmapCleanupHooks`, `QPlatformPixmap`, `QOpenGLFunctions`, mutex + `QCache`.
- Integration role: Reduces repeated texture uploads for UI/images; keeps GPU resources coherent with image/pixmap lifecycle events.
- Risks: Correctness depends on cleanup hooks and stable cache keys; painting-active images/pixmaps bypass reuse (safety over performance); context-group lifetime management is critical since freeing is deferred via shared-resource guards.
- Study notes: Cache cost uses uploader-reported size/1024; invalidation is key-driven and broadcast across managed resources.

## `sources/desktop/qtbase/src/opengl/qopengltexturecache_p.h`
- Purpose: Private declarations for texture cache and cached-entry wrapper.
- Important symbols/configuration: `QOpenGLTextureCache` inherits `QOpenGLSharedResource`; mutex-protected `QCache<quint64, QOpenGLCachedTexture>`; `BindResult` struct with flags; `QOpenGLCachedTexture` owning `QOpenGLSharedResourceGuard`.
- Dependencies: Private OpenGL context/resource headers, texture uploader private API, Qt containers/synchronization.
- Integration role: Defines internal cache ownership and resource cleanup contracts used by `qopengltexturecache.cpp`.
- Risks: Private ABI; cache/free semantics tied to Qt’s shared-resource framework and context share groups.
- Study notes: Key behavior is in implementation, but this header shows thread-safety boundary (`m_mutex`) and lifetime model (`QOpenGLSharedResourceGuard::free()`).

