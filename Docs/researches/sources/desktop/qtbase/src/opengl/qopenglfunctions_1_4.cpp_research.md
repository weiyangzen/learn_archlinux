# Research: sources/desktop/qtbase/src/opengl/qopenglfunctions_1_4.cpp

Source group: `group-014472-2c8594af3441`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_2.h`

- **Purpose**
  - Auto-generated Qt wrapper class `QOpenGLFunctions_1_2` exposing OpenGL 1.0/1.1/1.2 APIs (both core and deprecated) as member functions.
  - Provides inline dispatch from Qt methods to backend-resolved GL function pointers.

- **Important symbols/configuration**
  - Compile guard: `#if !defined(QT_NO_OPENGL) && !QT_CONFIG(opengles2)` (desktop GL only; excluded for GLES2 builds).
  - Class: `QOpenGLFunctions_1_2 : public QAbstractOpenGLFunctions`.
  - Private compatibility/version hooks: `isContextCompatible(QOpenGLContext*)`, `versionProfile()`.
  - Backend pointers split by version and profile:
    - `d_1_0_Core`, `d_1_1_Core`, `d_1_2_Core`
    - `d_1_0_Deprecated`, `d_1_1_Deprecated`, `d_1_2_Deprecated`
  - Most methods are `inline` passthroughs to `d_*->f.<GLSymbol>(...)`.

- **Dependencies**
  - Qt OpenGL infra: `QAbstractOpenGLFunctions`, `QOpenGLVersionProfile`, backend classes (`QOpenGLFunctions_*_Backend`).
  - Context type: `QOpenGLContext`.
  - GL typedefs/enums (`GLenum`, `GLsizei`, etc.) from Qt/OpenGL headers.

- **Integration role**
  - Public API layer consumed by Qt apps/modules wanting typed access to OpenGL 1.2 without raw `getProcAddress`.
  - Works with factory/private backend cache to reuse resolved function tables per context.

- **Risks**
  - Calls before successful `initializeOpenGLFunctions()` can dereference null backend pointers.
  - Many deprecated fixed-function APIs are unavailable in core profile contexts.
  - File is generated; manual edits are lost on regeneration.
  - Runtime safety relies on compatibility checks done at init time, not per call.

- **Study notes**
  - Key architectural pattern: thin inline wrappers + backend indirection.
  - Useful to compare with `*_1_3.h` to see version extension strategy (append new backend and methods).

---

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_3.cpp`

- **Purpose**
  - Implements lifecycle and initialization logic for `QOpenGLFunctions_1_3`.

- **Important symbols/configuration**
  - Constructor zero-initializes all backend pointers (1.0–1.3 core/deprecated).
  - Destructor decrements backend refcounts (`refs.deref()`) and asserts nonzero after deref.
  - `initializeOpenGLFunctions()`:
    - Early-out if already initialized.
    - Uses `QOpenGLContext::currentContext()`.
    - Verifies ownership/current-context relation and `isContextCompatible`.
    - Acquires backends via `QAbstractOpenGLFunctionsPrivate::functionsBackend(...)`, stores typed pointers, increments refs.
    - Marks base initialized via `QAbstractOpenGLFunctions::initializeOpenGLFunctions()`.
  - `isContextCompatible()`:
    - Requires GL version `>= 1.3`.
    - Rejects `QSurfaceFormat::CoreProfile`.
  - `versionProfile()` returns version `(1,3)`.

- **Dependencies**
  - `qopenglfunctions_1_3.h`, `qopenglcontext.h`.
  - `QAbstractOpenGLFunctionsPrivate`, `QOpenGLVersionFunctionsBackend`, `QSurfaceFormat`.

- **Integration role**
  - Bridge between public wrappers and per-context backend cache/resolution.
  - Enforces version/profile gating for safe use of deprecated API exposure.

- **Risks**
  - Requires valid current context; misuse outside context scope causes init failure.
  - Core-profile exclusion may surprise users on modern contexts.
  - Refcount assertions are debug-time checks; production relies on correct ownership discipline.

- **Study notes**
  - Canonical template used by adjacent versioned classes (`1_2`, `1_4`, etc.); mainly version/backends differ.

---

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_3.h`

- **Purpose**
  - Declares and inlines full OpenGL 1.3 wrapper surface (`QOpenGLFunctions_1_3`), including inherited 1.0–1.2 sets plus 1.3 additions.

- **Important symbols/configuration**
  - Same desktop-GL compile gating as other files.
  - 1.3 **core** additions visible here:
    - Compressed texture APIs (`glCompressedTexImage*`, `glCompressedTexSubImage*`, `glGetCompressedTexImage`)
    - `glSampleCoverage`, `glActiveTexture`
  - 1.3 **deprecated** additions:
    - Transpose matrix APIs (`glLoadTransposeMatrix*`, `glMultTransposeMatrix*`)
    - Multi-texture coordinate family (`glMultiTexCoord*`)
    - `glClientActiveTexture`
  - Backend members include `d_1_3_Core` and `d_1_3_Deprecated`, in addition to 1.0–1.2.

- **Dependencies**
  - Same Qt OpenGL stack: version profile/functions headers + `QOpenGLContext`.
  - Backend structs containing `f` function tables.

- **Integration role**
  - Header-only call path for GL invocations (fast inline dispatch), while `.cpp` handles initialization/compatibility/refcounting.
  - Gives one class covering legacy fixed-function + newer 1.3 multitexturing/compressed texture entry points.

- **Risks**
  - Large legacy API surface increases accidental dependency on deprecated GL.
  - Inline direct dispatch assumes correct initialization; no per-call guard.
  - Generated source means fixes must happen in generator or upstream specs, not manual edits.

- **Study notes**
  - Good reference for mapping OpenGL version features into Qt wrapper layers.
  - Compare with `1_2.h` to isolate exactly what 1.3 introduced in this binding.

---

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_4.cpp`

- **Purpose**
  - Same initialization/lifecycle implementation pattern as `1_3.cpp`, specialized for `QOpenGLFunctions_1_4`.

- **Important symbols/configuration**
  - Manages backend pointers for versions 1.0–1.4 (core + deprecated).
  - `initializeOpenGLFunctions()` resolves and refs all required backends up to `QOpenGLFunctions_1_4_*Backend`.
  - `isContextCompatible()` requires GL `>= 1.4` and non-core profile.
  - `versionProfile()` sets `(1,4)`.

- **Dependencies**
  - `qopenglfunctions_1_4.h`, `qopenglcontext.h`.
  - Same private backend cache and refcount infrastructure.

- **Integration role**
  - Extends the same Qt versioned-function wrapper mechanism one GL version forward.
  - Ensures callers get a complete, context-bound 1.4-capable dispatch table.

- **Risks**
  - Same context/current-thread correctness constraints as 1.3.
  - Core profile contexts are intentionally blocked due to deprecated API inclusion.
  - Boilerplate-generated nature can hide subtle generator-level bugs across many similar files.

- **Study notes**
  - Useful for understanding Qt’s scalable codegen approach: per-version class + incremental backend set + uniform init contract.

