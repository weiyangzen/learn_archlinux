# Research: sources/desktop/qtbase/src/opengl/qopenglframebufferobject.cpp

Source group: `group-014471-50782f9df420`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/opengl/qopenglframebufferobject.cpp`

- **Purpose**
  - Implements `QOpenGLFramebufferObject` and `QOpenGLFramebufferObjectFormat`: FBO creation, color/depth/stencil attachment setup, multisample handling, readback (`toImage`), and framebuffer blitting.
- **Important symbols/configuration**
  - `QOpenGLFramebufferObjectPrivate::init`, `initTexture`, `initColorBuffer`, `initDepthStencilAttachments`, `checkFramebufferStatus`.
  - `effectiveInternalFormat()` selects default `GL_RGBA8` vs `GL_RGBA` based on desktop GL vs GLES.
  - `FramebufferRestorePolicy` controls post-blit binding restoration cost/behavior.
  - Debug helpers `QT_RESET_GLERROR` / `QT_CHECK_GLERROR`; many fallback `#ifndef GL_*` constants.
- **Dependencies**
  - Public/private Qt GL stack: `QOpenGLContext`, `QOpenGLFunctions`, `QOpenGLExtensions`, `QOpenGLContextPrivate`, `QOpenGLSharedResourceGuard`, `QImage`.
  - Trace instrumentation via `qtopengl_tracepoints_p.h`.
- **Integration role**
  - Central bridge between high-level Qt rendering paths (`QPainter` + `QOpenGLPaintDevice`) and raw OpenGL FBO operations.
  - Supports MRT (`addColorAttachment`, indexed `toImage`, indexed blit) and multisample resolve via intermediate non-MSAA FBO.
- **Risks**
  - Heavy GL state mutation (framebuffer binding/read buffer), with partial restoration depending on API choice.
  - `toImage()`/`glReadPixels()` can stall GPU pipeline; multisample readback depends on blit support.
  - Extension/platform variability (GLES, WebAssembly, packed depth-stencil support) can silently downgrade attachment strategy.
  - `takeTexture()` transfers ownership and invalidates internal guard; next `bind()` may allocate new textures unexpectedly.
- **Study notes**
  - Track lifetime model: resource guards own GL ids and free in context/share-group-safe way.
  - Follow sample-count flow carefully: `requestedSamples` vs actual `format.samples()`.
  - Note internal-format-specific readback paths (`RGB10_A2`, `RGBA16`, float formats) and premultiplied image outputs.

## `sources/desktop/qtbase/src/opengl/qopenglframebufferobject.h`

- **Purpose**
  - Public API for FBO usage/configuration and `QOpenGLFramebufferObjectFormat`.
- **Important symbols/configuration**
  - `Attachment` enum (`NoAttachment`, `CombinedDepthStencil`, `Depth`).
  - Blit overloads + `FramebufferRestorePolicy`.
  - Texture ownership APIs: `texture()`, `textures()`, `takeTexture(...)`.
  - Format knobs: samples, mipmap, attachment, target, internal format.
- **Dependencies**
  - Depends on Qt OpenGL globals, `qopengl.h`, `QPaintDevice` types, Qt containers/types (`QList`, `QSize`, `QImage`).
- **Integration role**
  - Stable facade used by Qt rendering clients and custom OpenGL code while hiding private implementation in `d_ptr`.
- **Risks**
  - API permits operations that mutate global GL state (`bind/release`, `setAttachment`, `blitFramebuffer`); misuse can break caller state.
  - Semantics differ for multisample FBOs (no texture exposure).
- **Study notes**
  - Read this together with cpp docs: many behavioral caveats are documented there (context-current requirement, multisample constraints).

## `sources/desktop/qtbase/src/opengl/qopenglframebufferobject_p.h`

- **Purpose**
  - Internal/private implementation declarations for FBO format storage and FBO runtime state.
- **Important symbols/configuration**
  - `QOpenGLFramebufferObjectFormatPrivate`: refcounted COW payload (`samples`, `attachment`, `target`, `internal_format`, `mipmap`).
  - `QOpenGLFramebufferObjectPrivate`: resource guards for FBO/depth/stencil, `requestedSamples`, `valid`, `colorAttachments`.
  - `ColorAttachment` struct holds per-attachment size/format/resource guard.
- **Dependencies**
  - Private Qt headers: `qopenglcontext_p.h`, `qopenglextensions_p.h`; uses `QVarLengthArray`.
- **Integration role**
  - Defines the state model used by the public class; key for cross-context resource lifetime and feature probing.
- **Risks**
  - Private API explicitly unstable; external consumers should not rely on it.
  - Correctness depends on synchronized lifetime between guard objects and active/shared GL contexts.
- **Study notes**
  - Default internal format selection includes a no-current-context fallback path, important for safety and portability.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_0.cpp`

- **Purpose**
  - Generated implementation of `QOpenGLFunctions_1_0` initialization and compatibility checks.
- **Important symbols/configuration**
  - `initializeOpenGLFunctions()` resolves backend dispatch tables (`Core` + `Deprecated`) from current context.
  - `isContextCompatible()` requires GL version >= 1.0 and rejects core profile.
  - Destructor decrements backend refs with assertions.
- **Dependencies**
  - `QOpenGLContext`, `QAbstractOpenGLFunctionsPrivate::functionsBackend`, backend version-status types.
- **Integration role**
  - Runtime binding layer enabling portable function calls through Qt wrappers instead of direct GL symbol linkage.
- **Risks**
  - Must be initialized against a compatible/current context; wrong context ownership can leave wrappers unusable.
- **Study notes**
  - Pattern is repeated across versioned function classes; useful baseline for understanding higher versions.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_0.h`

- **Purpose**
  - Generated wrapper declaration+inline dispatch for OpenGL 1.0 functions (core + deprecated/fixed-function set).
- **Important symbols/configuration**
  - Compile guard: excluded when `QT_NO_OPENGL` or `QT_CONFIG(opengles2)` (desktop GL only).
  - Massive inline forwarding methods call backend function tables (`d_1_0_Core`, `d_1_0_Deprecated`).
- **Dependencies**
  - `QOpenGLVersionProfile`, `QOpenGLVersionFunctions`, `QOpenGLContext`.
- **Integration role**
  - High-performance call surface with minimal wrapper overhead once initialized.
- **Risks**
  - Inlines assume successful initialization; null backend pointers would be fatal if misused.
  - Includes deprecated fixed-function API surface, not valid in modern core profiles.
- **Study notes**
  - Treat as generated artifact; behavioral logic is mostly in init/compat checks, not in per-function inlines.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_1.cpp`

- **Purpose**
  - Generated initialization/compat implementation for OpenGL 1.1 wrappers.
- **Important symbols/configuration**
  - Resolves four backends: `1.0 Core`, `1.1 Core`, `1.0 Deprecated`, `1.1 Deprecated`.
  - `isContextCompatible()` requires >= 1.1 and non-core-profile.
- **Dependencies**
  - Same Qt OpenGL function-backend infrastructure as 1.0.
- **Integration role**
  - Extends 1.0 wrapper model with 1.1 symbols while preserving fixed-function coverage.
- **Risks**
  - Same initialization and context-ownership sensitivity as other versioned wrappers.
- **Study notes**
  - Compare to 1.0/1.2 cpp to see standardized generation pattern and backend layering.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_1.h`

- **Purpose**
  - Generated declarations/inlines for OpenGL 1.1 wrappers, including inherited 1.0 API and 1.1 additions.
- **Important symbols/configuration**
  - Adds 1.1 core (`glBindTexture`, `glDrawArrays`, `glDrawElements`, etc.) and 1.1 deprecated client-state APIs (`glVertexPointer`, `glEnableClientState`, etc.).
  - Still guarded out on GLES2 builds.
- **Dependencies**
  - Desktop GL backend structs for 1.0/1.1 core+deprecated tables.
- **Integration role**
  - Consolidated API surface for legacy desktop GL codepaths requiring 1.1-level functions.
- **Risks**
  - Deprecated client-state/fixed-function APIs are fragile with modern GL pipelines and invalid in core profiles.
- **Study notes**
  - The API breadth is large; practical usage should focus on explicitly needed subsets to reduce legacy coupling.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_2.cpp`

- **Purpose**
  - Generated initialization/compat implementation for OpenGL 1.2 wrappers.
- **Important symbols/configuration**
  - Resolves six backend tables: 1.0/1.1/1.2, each with core + deprecated variants.
  - `isContextCompatible()` requires >= 1.2 and non-core-profile.
- **Dependencies**
  - Same `QOpenGLContext` and backend factory/refcount machinery.
- **Integration role**
  - Continues Qt’s versioned-dispatch ladder, enabling apps to request explicit GL level wrappers.
- **Risks**
  - Backend pointer validity depends on calling `initializeOpenGLFunctions()` under the correct current context.
- **Study notes**
  - No per-function logic here; important content is lifecycle and compatibility gating consistency across versions.

