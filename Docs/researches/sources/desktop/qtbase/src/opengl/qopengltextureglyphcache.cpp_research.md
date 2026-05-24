# Research: sources/desktop/qtbase/src/opengl/qopengltextureglyphcache.cpp

Source group: `group-014491-211fd639a0f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/opengl/qopengltextureglyphcache.cpp`
- **Purpose:** Implements GPU-backed glyph atlas behavior for `QOpenGLTextureGlyphCache` (allocation, resize, upload, and cleanup of glyph texture data).
- **Important symbols/config:** `createTextureData`, `resizeTextureData`, `fillTexture`, `clear`; helper loaders `load_glyph_image_to_texture` and `_region_...`; atomic `m_serialNumber`; compile/runtime branches for `QT_CONFIG(opengles2)`, `Q_BYTE_ORDER`, `Q_OS_WASM`, and context workarounds (`workaround_brokenFBOReadBack`, `workaround_brokenTexSubImage`).
- **Dependencies:** `QImageTextureGlyphCache` base class, `QOpenGLContext` internals (`qopenglcontext_p.h`), `QOpenGL2PaintEngineExPrivate`, shader source snippets, `QOpenGLFunctions`, and draw-helper swizzle (`ARGB2RGBA`).
- **Integration role:** Core text-rendering path for Qt’s OpenGL paint engine; bridges CPU glyph raster data into a GL texture atlas and preserves atlas contents across growth.
- **Risks:** Heavy GL state mutation during resize/blit (viewport/tests/texture bindings), format-conversion edge cases across endian/ES/core-profile paths, CPU-side per-pixel rewrites for 32-bit glyph images, and strict requirement for a current context.
- **Study notes:** Track two execution modes: paint-engine-assisted (`pex`) vs standalone shader blit; verify fallback path that mirrors atlas via `QImage` when FBO readback is broken.

## `sources/desktop/qtbase/src/opengl/qopengltextureglyphcache_p.h`
- **Purpose:** Private declarations for OpenGL glyph cache and its shared GL resource wrapper.
- **Important symbols/config:** `QOpenGLGlyphTexture` (`QOpenGLSharedResource` subclass), `QOpenGLTextureGlyphCache`, `FilterMode`, inline accessors (`texture/width/height/contextGroup/serialNumber`), and `setPaintEnginePrivate`.
- **Dependencies:** Private Qt GUI/OpenGL internals (`qtextureglyphcache_p.h`, `qopenglcontext_p.h`), shader program, buffer, and VAO classes.
- **Integration role:** Defines ownership/lifetime contract between glyph cache instances and context-share-group GL resources.
- **Risks:** Private API churn risk; raw pointer members (`m_textureResource`, `pex`, `m_blitProgram`) require disciplined lifecycle handling.
- **Study notes:** `QOpenGLGlyphTexture::freeResource()` only deletes texture when width/height are nonzero; correctness depends on consistent initialization/invalidation flow.

## `sources/desktop/qtbase/src/opengl/qopengltexturehelper.cpp`
- **Purpose:** Runtime resolver and dispatcher for texture operations via real DSA (`GL_EXT_direct_state_access`) or Qt’s bind-based emulation.
- **Important symbols/config:** Constructor function-pointer wiring; `dsa_*` wrappers; `qt_*` emulation wrappers; RAII `TextureBinder`; extension gates (`GL_EXT_direct_state_access`, `GL_NV_texture_multisample`, `GL_OES_texture_3D`); AMD Radeon HD blacklist for DSA.
- **Dependencies:** `QOpenGLContext::getProcAddress`, `QOpenGLExtensions` private internals, platform/API-version checks (desktop GL vs GLES2/3).
- **Integration role:** Compatibility shim used by higher-level texture code to call a uniform “DSA-like” API across heterogeneous drivers.
- **Risks:** Large matrix of optional entry points; behavior depends on correct extension detection and non-null proc addresses; emulation path temporarily rebinds texture state (restored via RAII, but still sensitive to call ordering).
- **Study notes:** Read together with header typedef/member-pointer design to understand how dispatch is switched once at construction.

## `sources/desktop/qtbase/src/opengl/qopengltexturehelper_p.h`
- **Purpose:** Private API surface for `QOpenGLTextureHelper`, including DSA-like wrappers, pixel-transfer helpers, and raw GL function pointers.
- **Important symbols/config:** High-level `glTexture*`/`glCompressedTexture*` methods, optional `QOpenGLPixelTransferOptions` save/restore, extensive member-function-pointer typedefs for dispatch, and raw proc-pointer storage for multiple GL generations.
- **Dependencies:** `qopengl.h`, `qopenglfunctions.h`, `qopenglpixeltransferoptions.h`, `qopengltexture.h`, and Qt private global/config headers.
- **Integration role:** Central low-level utility for texture upload/storage/parameter calls used by Qt OpenGL texture abstractions.
- **Risks:** Private header with high ABI/API instability; many function pointers imply failure modes if initialization is incomplete or called on unsupported contexts.
- **Study notes:** The extra `bindingTarget` argument is key to emulated DSA correctness; follow this when auditing target/binding mismatches.

## `sources/desktop/qtbase/src/opengl/qopengltextureuploader.cpp`
- **Purpose:** Chooses upload format/path for `QImage` data and performs `glTexImage2D` with minimal conversion when possible.
- **Important symbols/config:** `QOpenGLTextureUploader::textureImage`; `BindOptions` effects (`PremultipliedAlpha`, `UseRedForAlphaAndLuminance`, `SRgb`, `PowerOfTwo`); large format switch covering integer, float, grayscale, alpha, and 10-bit/16-bit variants; optional swizzle setup.
- **Dependencies:** Current `QOpenGLContext`, `QOpenGLExtensions`, `QImage` format conversion/scaling, context version/profile/extension capabilities.
- **Integration role:** Shared uploader path for Qt texture binding code, balancing fidelity, compatibility, and runtime conversion cost.
- **Risks:** Hidden CPU cost from format conversion and scaling; sRGB/premultiplied interactions are easy to misuse; upload path assumes current context and mutates texture parameters (swizzle) as side effects.
- **Study notes:** Build a mapping table: `QImage::Format -> (externalFormat, internalFormat, pixelType, conversion fallback)`; this is the quickest way to reason about correctness/perf.

## `sources/desktop/qtbase/src/opengl/qopengltextureuploader_p.h`
- **Purpose:** Private declaration of texture uploader utility and bind-option flags.
- **Important symbols/config:** `QOpenGLTextureUploader::BindOption` enum and `textureImage()` static API.
- **Dependencies:** Qt size/OpenGL globals and private context headers.
- **Integration role:** Small façade used by internal GL texture code to invoke consistent upload behavior.
- **Risks:** Private header (no compatibility guarantees); flag combinations can materially change color handling and data conversion.
- **Study notes:** `SRgbBindOption` and `UseRedForAlphaAndLuminanceBindOption` are mutually constrained in implementation; callers should not combine semantically conflicting options.

## `sources/desktop/qtbase/src/opengl/qopengltimerquery.cpp`
- **Purpose:** Implements `QOpenGLTimerQuery` and `QOpenGLTimeMonitor` for GPU timing via core/ARB timer queries with EXT fallback.
- **Important symbols/config:** Private classes `QOpenGLTimerQueryPrivate`, `QOpenGLTimeMonitorPrivate`, and `QExtTimerQueryHelper`; methods `create/destroy`, `begin/end`, `recordTimestamp`, `waitForResult`, `recordSample`, `waitForIntervals`; extension/version gates for `GL_ARB_timer_query` and `GL_EXT_timer_query`.
- **Dependencies:** `QOpenGLQueryHelper`, `QOpenGLContext`, `QSurfaceFormat`, Qt object private framework.
- **Integration role:** Internal implementation behind public QtOpenGL profiling/timing classes used by apps and tools to measure GPU-side latency/intervals.
- **Risks:** Blocking result retrieval can stall CPU; EXT fallback cannot provide true timestamps (interval emulation differences); strict context-affinity lifecycle; destructor context-switch logic is sensitive to current-context availability.
- **Study notes:** Distinguish semantics: core/ARB path records absolute timestamps, EXT path composes elapsed-query intervals; this affects interpretation of samples vs intervals.

## `sources/desktop/qtbase/src/opengl/qopengltimerquery.h`
- **Purpose:** Public QtOpenGL API declarations for timer query and multi-sample time monitor wrappers.
- **Important symbols/config:** `QOpenGLTimerQuery` and `QOpenGLTimeMonitor` interfaces; compile-time gate excludes OpenGL ES2 builds.
- **Dependencies:** `QObject`, OpenGL types, Qt OpenGL module export machinery.
- **Integration role:** User-facing profiling API layered over the private implementation in `qopengltimerquery.cpp`.
- **Risks:** API availability differs by build config/platform; runtime support still depends on actual GL version/extensions even when class is compiled in.
- **Study notes:** Public API is intentionally thin; behavioral guarantees and fallbacks are mostly defined in the private `.cpp` logic.

## `sources/desktop/qtbase/src/opengl/qopenglversionfunctions.cpp`
- **Purpose:** Auto-generated infrastructure for versioned OpenGL function backends and per-context function-object lifecycle management.
- **Important symbols/config:** `QOpenGLContextVersionData` cleanup and context attachment, `QOpenGLVersionFunctionsStorage::backend` lazy backend creation/caching, macro-driven backend `init()` generation (`QT_OPENGL_IMPLEMENT`), `QAbstractOpenGLFunctions` ownership/initialization helpers.
- **Dependencies:** `QOpenGLContext`/private data, generated version-function macros and backend classes, Qt containers and debug utilities.
- **Integration role:** Core plumbing enabling `QOpenGLFunctions_X_Y[_Profile]` classes to resolve function pointers safely per context and profile.
- **Risks:** Context lifetime coupling is critical; misuse across contexts can leave stale initialization state; auto-generated nature means manual edits are non-persistent and should occur in generator inputs.
- **Study notes:** For debugging function-resolution issues, start from `QOpenGLContextVersionData::forContext()` and backend `init()` proc-address loop, then verify context/profile match.

