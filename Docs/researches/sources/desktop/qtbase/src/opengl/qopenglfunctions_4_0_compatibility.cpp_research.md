# Research: sources/desktop/qtbase/src/opengl/qopenglfunctions_4_0_compatibility.cpp

Source group: `group-014478-0b6990d6ed7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_4_0_compatibility.cpp`

**Purpose**
- Runtime bootstrap/lifecycle for `QOpenGLFunctions_4_0_Compatibility` (OpenGL 4.0 compatibility-profile wrapper).
- Binds this wrapper to versioned backend tables that hold resolved GL function pointers.

**Important symbols / configuration**
- `QOpenGLFunctions_4_0_Compatibility::initializeOpenGLFunctions()`
  - Guards with `isInitialized()`.
  - Uses `QOpenGLContext::currentContext()`.
  - Validates ownership (`owningContext`) and compatibility (`isContextCompatible`).
  - Acquires backends via `QAbstractOpenGLFunctionsPrivate::functionsBackend(...)` for:
    - Core: `1.0` … `4.0`
    - Deprecated: `1.0`, `1.1`, `1.2`, `1.3`, `1.4`, `3.3`
  - Increments per-backend `refs`.
- Destructor decrements each backend ref and asserts nonzero relaxed refcount after `deref()`.
- `isContextCompatible(QOpenGLContext*)`
  - Requires GL version `>= 4.0`.
  - Rejects `QSurfaceFormat::CoreProfile` (must be compatibility profile or no explicit core).
- `versionProfile()`: returns `(4,0)` + `CompatibilityProfile`.

**Dependencies**
- Qt OpenGL internals: `QAbstractOpenGLFunctions`, `QAbstractOpenGLFunctionsPrivate`, `QOpenGLVersionFunctionsBackend`.
- Context/format types: `QOpenGLContext`, `QSurfaceFormat`.

**Integration role**
- Acts as the non-inline control plane for the giant wrapper class declared in the header.
- Ensures function-pointer resolution happens once per context/backend version set.

**Risks**
- Misuse before `initializeOpenGLFunctions()` (header inlines assume backend pointers are valid).
- Profile/version mismatch silently prevents initialization (`isInitialized()` remains false).
- Refcount misuse would be catastrophic, though guarded by centralized backend/ref logic and asserts.

**Study notes**
- This file is generated (`glgen`) and mostly stable boilerplate.
- Real behavior differences vs core profile are encoded in which deprecated backends are attached and the compatibility check.

---

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_4_0_compatibility.h`

**Purpose**
- Declares the full API surface of OpenGL 4.0 compatibility profile as C++ methods.
- Provides inline forwarding wrappers from Qt methods to backend function tables.

**Important symbols / configuration**
- Compile gate: `#if !defined(QT_NO_OPENGL) && !QT_CONFIG(opengles2)` (desktop GL only; excluded for GLES2 builds).
- Class: `QOpenGLFunctions_4_0_Compatibility : public QAbstractOpenGLFunctions`.
- API surface is grouped by GL version/profile block:
  - Core functions `1.0` … `4.0`.
  - Deprecated functions (fixed-function and legacy pipeline), especially heavy in `1.x` plus some `3.3` compatibility symbols.
- Private backend pointers:
  - Core backends: `d_1_0_Core ... d_4_0_Core`.
  - Deprecated backends: `d_1_0_Deprecated ... d_1_4_Deprecated`, `d_3_3_Deprecated`.
  - `m_reserved_2_0_Deprecated` kept for binary compatibility (`Q_DECL_UNUSED_MEMBER`).
- Inline methods are thin one-liners calling `d_*->f.<Symbol>(...)`.

**Dependencies**
- `QtOpenGL/qtopenglglobal.h`, `QOpenGLVersionProfile`, `QOpenGLVersionFunctions`, `qopenglcontext.h`.
- Backend types (`QOpenGLFunctions_*_*Backend`) supplied by Qt OpenGL internals.

**Integration role**
- Primary user-facing typed entry point for compatibility-profile GL in Qt.
- Gives source-level API stability while backend tables abstract platform-specific symbol resolution.

**Risks**
- Very large generated header increases compile-time and debug noise.
- No runtime null checks in inlines; correctness depends on successful prior initialization.
- Because it exposes deprecated pipeline calls, portability to strict core/GLES paths is limited.

**Study notes**
- Treat as generated dispatch map, not hand-maintained logic.
- The presence/location of a function here indicates whether Qt exposes it for this profile; actual runtime availability still hinges on context compatibility and backend init.

---

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_4_0_core.cpp`

**Purpose**
- Runtime bootstrap/lifecycle for `QOpenGLFunctions_4_0_Core` (OpenGL 4.0 core-profile wrapper).

**Important symbols / configuration**
- `initializeOpenGLFunctions()`
  - Same structure as compatibility variant, but binds only core backends (`1.0` … `4.0`).
  - No deprecated backend acquisition.
- Destructor dereferences only core backend pointers with post-deref assert.
- `isContextCompatible(QOpenGLContext*)`
  - Requires version `>= 4.0`.
  - Does **not** explicitly reject compatibility profile; core wrapper accepts any context meeting version requirement per this code.
- `versionProfile()`: returns `(4,0)` + `CoreProfile`.

**Dependencies**
- Same Qt OpenGL context/backend machinery as compatibility `.cpp`.

**Integration role**
- Core-profile counterpart to the compatibility class; provides profile-specific initialization and backend binding policy.

**Risks**
- Subtle profile-policy asymmetry with compatibility class:
  - Compatibility class rejects core profile explicitly.
  - Core class only checks version.
- Same initialization-order risk: wrapper calls before successful init lead to invalid dereference in header inlines.

**Study notes**
- Generated boilerplate mirrors compatibility file with fewer backend families.
- Main analytical value is comparing context checks and backend sets across profile-specific wrappers.

