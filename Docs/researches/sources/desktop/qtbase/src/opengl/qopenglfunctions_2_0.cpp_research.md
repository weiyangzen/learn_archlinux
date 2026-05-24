# Research: sources/desktop/qtbase/src/opengl/qopenglfunctions_2_0.cpp

Source group: `group-014473-6277040114ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_4.h`
- **Purpose:** Auto-generated API wrapper class `QOpenGLFunctions_1_4` exposing OpenGL 1.0–1.4 (core + deprecated) through Qt’s versioned function system.
- **Important symbols/configuration:** `QOpenGLFunctions_1_4`, `initializeOpenGLFunctions()`, static `isContextCompatible()`/`versionProfile()`, backend pointers `d_1_0_Core ... d_1_4_Deprecated`, compile gates `!QT_NO_OPENGL` and `!QT_CONFIG(opengles2)`.
- **Dependencies:** `QAbstractOpenGLFunctions`, `QOpenGLVersionProfile`, `QOpenGLVersionFunctions` backend types, `QOpenGLContext`, GL typedefs/enums.
- **Integration role:** Inline methods are thin dispatchers to resolved backend function tables (`d_*->f.*`), so callers use a stable Qt C++ interface while runtime binding stays context-specific.
- **Risks:** Very large generated surface area; all calls assume successful initialization and valid backend pointers; deprecated-function coverage implies incompatibility with strict core-profile contexts.
- **Study notes:** Pair with the corresponding `.cpp` initializer logic to understand when backend pointers are populated and what context/profile checks gate availability.

### `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_5.cpp`
- **Purpose:** Runtime initialization/lifecycle implementation for `QOpenGLFunctions_1_5`.
- **Important symbols/configuration:** ctor zero-inits backend members; dtor decrements backend refcounts with `Q_ASSERT`; `initializeOpenGLFunctions()` binds backends via `QAbstractOpenGLFunctionsPrivate::functionsBackend`; compatibility check requires version `>= 1.5` and rejects `QSurfaceFormat::CoreProfile`.
- **Dependencies:** `qopenglfunctions_1_5.h`, `qopenglcontext.h`, `QOpenGLContext::currentContext()`, `QSurfaceFormat`, backend/refcount infrastructure.
- **Integration role:** Central bridge from a live `QOpenGLContext` to cached backend function tables for GL 1.0–1.5 core plus 1.0–1.4 deprecated APIs.
- **Risks:** If no current/incompatible context, initialization silently leaves object unusable (`isInitialized()==false`); debug-only asserts won’t protect release builds; context ownership/currentness assumptions are critical.
- **Study notes:** Compare with other versioned `.cpp` files to see the repeated generation pattern and exact backend set per GL version.

### `sources/desktop/qtbase/src/opengl/qopenglfunctions_1_5.h`
- **Purpose:** Auto-generated declaration + inline dispatch layer for OpenGL 1.5 wrapper class.
- **Important symbols/configuration:** Adds 1.5 core APIs (buffer/query ops like `glBindBuffer`, `glBufferData`, `glMapBuffer`, `glBeginQuery`) on top of 1.4 surface; backend members include `d_1_5_Core`; “OpenGL 1.5 deprecated functions” section is intentionally empty.
- **Dependencies:** Same Qt OpenGL wrapper stack as 1.4 header; relies on backend types exposing per-version function tables.
- **Integration role:** Public interface consumed by Qt/client code; actual calls are inlined to backend function pointers after `.cpp` initialization.
- **Risks:** Same initialization/null-pointer hazard as other wrappers; raw GL semantics are preserved (no extra validation/safety); generated file warns edits are non-persistent.
- **Study notes:** Focus on the delta vs `1_4.h` (new VBO/query methods and `d_1_5_Core`) when tracking feature evolution.

### `sources/desktop/qtbase/src/opengl/qopenglfunctions_2_0.cpp`
- **Purpose:** Initialization and compatibility logic for `QOpenGLFunctions_2_0`.
- **Important symbols/configuration:** Same pattern as 1.5, but includes `d_2_0_Core`; compatibility requires version `>= 2.0` and non-core profile.
- **Dependencies:** `qopenglfunctions_2_0.h`, `qopenglcontext.h`, `QSurfaceFormat`, backend cache/refcount system.
- **Integration role:** Assembles backend chain for core 1.0–2.0 plus deprecated 1.0–1.4 functions, enabling the 2.0 wrapper to expose legacy + programmable-era entry points through one object.
- **Risks:** Same runtime failure mode when context/profile mismatch; strong reliance on correct backend cache lifecycle and context binding discipline.
- **Study notes:** Useful reference for how Qt handles transition to GL 2.0 while still loading legacy deprecated backends in compatibility-style contexts.

