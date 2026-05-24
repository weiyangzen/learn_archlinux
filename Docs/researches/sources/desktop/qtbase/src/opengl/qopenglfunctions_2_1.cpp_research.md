# Research: sources/desktop/qtbase/src/opengl/qopenglfunctions_2_1.cpp

Source group: `group-014474-92ae4a8ec220`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_2_0.h`

- **Purpose:** Auto-generated Qt wrapper class `QOpenGLFunctions_2_0` exposing OpenGL 1.0–2.0 APIs (core + large deprecated surface) as Qt member functions.
- **Important symbols/config:**  
  `QOpenGLFunctions_2_0 : QAbstractOpenGLFunctions`; static `isContextCompatible()`/`versionProfile()` declarations; backend pointers (`d_1_0_Core` … `d_2_0_Core`, plus deprecated backends); `m_reserved_2_0_Deprecated` kept for binary compatibility.
- **Dependencies:** `qtopenglglobal.h`, `QOpenGLVersionProfile`, `QOpenGLVersionFunctions`, `QOpenGLContext`; compile-gated by `!QT_NO_OPENGL && !QT_CONFIG(opengles2)`.
- **Integration role:** Public API layer that forwards every GL call to resolved backend function tables (`d_x_y_*->f.*`). It is the callable facade above backend resolution/lifetime logic implemented in corresponding `.cpp`.
- **Risks:** Calls assume successful `initializeOpenGLFunctions()`; otherwise backend pointers may be null. Deprecated entry points imply incompatibility with core-profile-only contexts. File is generated; manual edits are non-persistent.
- **Study notes:** Useful as a map of Qt-exposed GL 2.0 surface area and which calls are routed to core vs deprecated backends.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_2_1.cpp`

- **Purpose:** Runtime initialization/lifetime logic for `QOpenGLFunctions_2_1`.
- **Important symbols/config:**  
  Constructor zeroes backend pointers; destructor dereferences backend refcounts with `Q_ASSERT` checks; `initializeOpenGLFunctions()` binds per-version backends; `isContextCompatible()` requires version `>= 2.1` and rejects `QSurfaceFormat::CoreProfile`; `versionProfile()` returns `(2,1)`.
- **Dependencies:** `qopenglfunctions_2_1.h`, `qopenglcontext.h`, `QAbstractOpenGLFunctionsPrivate::functionsBackend`, backend `versionStatus()` factories.
- **Integration role:** Bridges current `QOpenGLContext` to generated inline wrappers in the header by resolving and refcounting backend tables once per context.
- **Risks:** Initialization depends on having the correct current context and ownership match; incompatibility path silently leaves object uninitialized (`isInitialized()` false). Core-profile contexts are intentionally rejected.
- **Study notes:** Key file to understand backend acquisition/refcount discipline and context-compatibility policy.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_2_1.h`

- **Purpose:** Auto-generated declaration + inline forwarding for OpenGL 2.1 wrapper, effectively 2.0 surface plus 2.1 additions.
- **Important symbols/config:**  
  Adds 2.1 core matrix-uniform entry points (`glUniformMatrix*xfv` variants) and `d_2_1_Core`; keeps broad deprecated API blocks; includes BC placeholder `m_reserved_2_0_Deprecated`.
- **Dependencies:** Same Qt OpenGL headers as 2.0 variant; same OpenGL-disabled/GLES2 compile guards.
- **Integration role:** Call-site facade used by Qt/OpenGL clients; each inline method dispatches into versioned backend structs set up by `.cpp` initialization.
- **Risks:** Same null-backend risk pre-init; compatibility-profile assumption due deprecated functions; generated-file overwrite risk.
- **Study notes:** Compare with `qopenglfunctions_2_0.h` to isolate exactly what 2.1 contributes (only matrix uniform non-square variants plus backend/version profile changes).

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_3_0.cpp`

- **Purpose:** Runtime initialization/lifecycle management for `QOpenGLFunctions_3_0`.
- **Important symbols/config:**  
  Resolves/refcounts backends from 1.0 core through 3.0 core plus deprecated 1.0–1.4; `isContextCompatible()` requires `>= 3.0` and rejects core profile; `versionProfile()` returns `(3,0)`.
- **Dependencies:** `qopenglfunctions_3_0.h`, `qopenglcontext.h`, Qt backend factory/private API.
- **Integration role:** Extends the same pattern used in 2.x wrappers to include 3.0 backend while still exposing compatibility-era deprecated pathways.
- **Risks:** Non-core-profile requirement can surprise users creating strict core contexts. Refcount/assert logic assumes backend management invariants hold globally.
- **Study notes:** Shows Qt’s design choice: versioned wrappers can still be compatibility-oriented rather than core-profile-safe, even at GL 3.0.

