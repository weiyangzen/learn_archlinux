# Research: sources/desktop/qtbase/src/gui/opengl/qopenglprogrambinarycache.cpp

Source group: `group-014362-114df7ef269c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/opengl/qopenglfunctions.h`

- Purpose: Defines `QOpenGLFunctions`, Qt’s compatibility wrapper over core GLES2 + common OpenGL 1.x calls, with runtime-resolved function pointers and a stable API for Qt code.
- Important symbols/config:
- `QOpenGLFunctions::OpenGLFeature` + `openGLFeatures()/hasOpenGLFeature()` expose capability flags used by higher layers.
- `initializeOpenGLFunctions()` is required before use; wrappers assert `d_ptr` is initialized.
- `QOpenGLFunctionsPrivate` stores a generated function table (`f.*`) via macro-expanded declarations.
- Extensive `#undef gl*` block prevents macro collisions from GLEW/extension headers.
- `Q_ENABLE_OPENGL_FUNCTIONS_DEBUG` optional macro injects `glGetError()` checks and hard-crash-on-error behavior for debugging.
- Android + GLES2 path often bypasses function table and calls global `::gl*` directly.
- Dependencies: `qopengl.h`, `qopenglcontext.h`, Qt config macros (`QT_CONFIG(opengles2)`), OpenGL ABI typedefs, `QOpenGLContext::currentContext()` for default FBO remap in `glBindFramebuffer`.
- Integration role: Core low-level bridge used across Qt GUI/OpenGL stack, including shader/program/caching code paths needing portable GL dispatch.
- Risks:
- Using methods before initialization triggers assertions.
- Macro conflicts with external GL loaders are explicitly handled but include-order mistakes can still break builds.
- Debug macro intentionally dereferences null on GL error; dangerous outside controlled debugging.
- `glBindFramebuffer(0)` remaps to Qt default FBO, which may surprise code expecting raw default framebuffer semantics.
- Study notes: The macro pattern (`QT_OPENGL_FUNCTIONS` list + union of pointer array/typed struct) is key to understanding how Qt keeps declarations synchronized with dispatch storage.

### `sources/desktop/qtbase/src/gui/opengl/qopenglprogrambinarycache.cpp`

- Purpose: Implements on-disk and in-memory shader program binary cache for faster GL program startup/relink, with environment validation and per-driver compatibility checks.
- Important symbols/config:
- Logging category: `lcOpenGLProgramDiskCache`.
- File header constants: `BINSHADER_MAGIC`, `BINSHADER_VERSION`, `BINSHADER_QTVERSION`, pointer-size stamp.
- Cache key: SHA-1 over concatenated shader sources (`ProgramDesc::cacheKey()`).
- Cache dirs: prefers `GenericCacheLocation/qtshadercache-<abi>/`, falls back to app `CacheLocation`.
- Header validation: magic/version/Qt version/arch check via `verifyHeader()`.
- Runtime GL env binding: stores and validates `GL_VENDOR`, `GL_RENDERER`, `GL_VERSION` before loading cached binary.
- Alignment handling: pads header so binary payload is 4-byte aligned for strict ARM implementations.
- GLES2<3 path uses `glProgramBinaryOES/glGetProgramBinaryOES` resolved by `getProcAddress`.
- Dependencies: `QOpenGLContext`, `QOpenGLExtraFunctions`, filesystem APIs (`QStandardPaths`, `QSaveFile`, `QFile`), hashing (`QCryptographicHash`), UNIX `mmap` + safe fd wrappers, mutex/cache containers.
- Integration role: Shared infrastructure used by Qt OpenGL and QRhi OpenGL backend to persist/reload linked program binaries across runs when supported.
- Risks:
- Cache invalidation is coarse but intentional (Qt version, pointer size, and GL env strings); driver updates with unchanged strings can still yield stale binaries.
- Load failures trigger file deletion (`DeferredFileRemove`), which is good for recovery but can hide intermittent driver issues.
- Support gating depends on extension/version checks and nonzero `GL_NUM_PROGRAM_BINARY_FORMATS`; platform quirks may disable caching unexpectedly.
- Concurrency is guarded by `QMutex`, but external multi-process cache contention still relies on atomic file semantics.
- Study notes: `setProgramBinary()` clears prior GL errors first, then validates both `glGetError()` and `GL_LINK_STATUS`; this two-step validation is central to robust cache reuse.

### `sources/desktop/qtbase/src/gui/opengl/qopenglprogrambinarycache_p.h`

- Purpose: Private declarations for program binary caching and support detection; explicitly non-public Qt API.
- Important symbols/config:
- `QOpenGLProgramBinaryCache::ShaderDesc` and `ProgramDesc` define cache identity inputs (`QShader::Stage` + source bytes).
- `load()` and `save()` are primary API for restoring/persisting program binaries by key + GL program id.
- `MemCacheEntry` and `QCache<QByteArray, MemCacheEntry>` add in-process cache tier.
- GLES2 compatibility members for OES function pointers and one-time init flag.
- `QOpenGLProgramBinarySupportCheck` derives from `QOpenGLSharedResource` for share-group-scoped capability probing.
- `QOpenGLProgramBinarySupportCheckWrapper` uses `QOpenGLMultiGroupSharedResource` for managed reuse.
- Dependencies: Qt private GL context resource framework (`qopenglcontext_p.h`), core threading/cache/logging types, RHI shader stage enum (`rhi/qshader.h`).
- Integration role: Defines the boundary between higher-level shader/program systems and cache implementation; also enables QRhi OpenGL backend reuse without depending on `QOpenGLShaderProgram`.
- Risks:
- Private header can change across Qt versions; downstream code should not rely on ABI/API stability.
- Share-group-level support caching is “good enough” by design, but mixed-profile edge cases may still exist.
- Study notes: The comment about independence from `QOpenGLShader(Program)` is architectural: this module is deliberately low-level so both classic GL and QRhi paths can share it.

### `sources/desktop/qtbase/src/gui/opengl/qt_attribution.json`

- Purpose: Declares third-party attribution metadata for OpenGL-related generated headers bundled/used by Qt GUI.
- Important symbols/config:
- Two attribution entries: `opengl-headers` (`qopenglext.h`) and `opengl-es2-headers` (`qopengles2ext.h`).
- Tracks source (`khronos.org`), revision-like versions, PURLs, license (`MIT`), and license file (`LICENSE.KHRONOS.txt`).
- Dependencies: Qt’s attribution/compliance tooling and documentation pipeline (`QDocModule: qtgui`).
- Integration role: Compliance artifact supporting legal/license disclosure for redistributed Khronos-derived headers.
- Risks:
- Stale revision/version metadata can cause compliance drift if generated headers are updated without refreshing attribution.
- Study notes: This file is metadata-only, but it is operationally important for release/legal audits and should stay synchronized with actual header generation inputs.

