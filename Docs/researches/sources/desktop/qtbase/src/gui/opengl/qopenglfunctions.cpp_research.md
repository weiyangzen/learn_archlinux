# Research: sources/desktop/qtbase/src/gui/opengl/qopenglfunctions.cpp

Source group: `group-014361-60fbfcb514a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/opengl/qopenglfunctions.cpp`

- **Purpose**: Implements Qt’s runtime OpenGL function-resolution layer for `QOpenGLFunctions`, `QOpenGLExtraFunctions`, and `QOpenGLExtensions`, so apps can call GLES2+/GLES3+ style APIs across desktop GL and OpenGL ES without directly binding platform GL entry points.
- **Primary behavior**: Resolves function pointers from `QOpenGLContext`, caches per-context-group feature/extension bitmasks, and provides compatibility fallbacks where symbols are absent.

- **Important symbols/configuration**
- `QOpenGLFunctionsPrivateEx`: Shared per-share-group cache object (`m_features`, `m_extensions`) with invalidation hooks via `QOpenGLSharedResource`.
- `qt_gl_functions_resource` + `qt_gl_functions(...)`: global shared-resource registry for context-group-scoped resolver state.
- `qt_gl_resolve_features()`: computes `QOpenGLFunctions::OpenGLFeature` flags using context type/version/profile + extension-name checks.
- `qt_gl_resolve_extensions()`: computes `QOpenGLExtensions::OpenGLExtension` flags; includes GLES/desktop branching and special platform guards.
- `getProcAddress(...)`: tries base GL symbol, then common suffix variants (`ARB`, `OES`, `EXT`, `ANGLE`, `NV`) if unresolved.
- `QT_OPENGL_IMPLEMENT(...)`: macro-generated `init()` that fills function-pointer arrays from generated name tables.
- Non-ES fallback shims (`qopenglfSpecialClearDepthf`, `...DepthRangef`, `...IsProgram`, etc.) used when symbols are unavailable.
- Platform conditionals: `!QT_CONFIG(opengles2)`, `Q_OS_WASM` (no texture swizzle in WebGL2), `Q_OS_ANDROID` (Samsung BGRA blacklist), `Q_OS_INTEGRITY` include path.

- **Dependencies**
- Qt GUI/OpenGL internals: `QOpenGLContext`, `QOpenGLContextGroup`, `QOpenGLExtensionMatcher`, `QSurfaceFormat`, shared-resource infra.
- QPA/native interface for Android device-name workaround.
- GL runtime symbols and driver-reported extension strings.

- **Integration role**
- Core bridge between high-level Qt rendering code and actual driver entry points.
- Ensures one-time per-context-group capability detection; `openGLFeatures()` / `openGLExtensions()` are lazy and cached.
- Supports both direct wrapper usage and inherited usage from rendering classes.
- `QOpenGLExtensions::discardFramebuffer()` chooses `InvalidateFramebuffer` vs legacy discard extension.
- `flushShared()` provides cross-context synchronization heuristic (`glFlush` for known vendors, otherwise `glFinish`).

- **Risks / caveats**
- Heavy reliance on “current context” precondition; misuse without current/shared context can warn or fail silently (`d_ptr == nullptr` paths).
- Extension-string and vendor-string heuristics can be inaccurate on buggy drivers.
- Fallback symbol-suffix probing may resolve unexpected extension variants on exotic stacks.
- `flushShared()` vendor-based policy is heuristic, not spec-guaranteed; may impact performance (`glFinish`) or correctness if vendor detection is wrong.
- Android model blacklist is hardcoded and may age.

- **Study notes**
- Most of this file is API documentation blocks for wrappers; concrete logic is concentrated in resolver/capability sections and a few extension helpers.
- To understand full wrapper surface, cross-read generated macros/tables (`QT_OPENGL_FUNCTIONS`, `QT_OPENGL_EXTRA_FUNCTIONS`) from related headers/private headers.
- Capability computation differs significantly between GLES and desktop GL; version/profile checks are as important as extension checks.

