# Research: sources/desktop/qtbase/src/opengl/qopenglfunctions_3_2_compatibility.cpp

Source group: `group-014475-e7ce334bbd69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_3_0.h`

- **Purpose:** Auto-generated Qt OpenGL wrapper class `QOpenGLFunctions_3_0` exposing OpenGL APIs up to 3.0, including both core and many deprecated/compatibility-era entry points.
- **Important symbols/configuration:**
  - Class: `QOpenGLFunctions_3_0 : QAbstractOpenGLFunctions`.
  - Init/lifecycle hooks declared: constructor, destructor, `initializeOpenGLFunctions()`.
  - Compatibility gates: compiled only when `!QT_NO_OPENGL && !QT_CONFIG(opengles2)`.
  - Backend members split by version/profile family: `d_1_0_Core ... d_3_0_Core`, plus deprecated backends `d_1_0_Deprecated ... d_1_4_Deprecated`.
  - BC placeholders: `m_reserved_2_0_Deprecated`, `m_reserved_3_0_Deprecated`.
  - Friend: `QOpenGLVersionFunctionsFactory`; static helpers `isContextCompatible`, `versionProfile`.
- **Dependencies:** `QtOpenGL/qtopenglglobal.h`, `QOpenGLVersionProfile`, `QOpenGLVersionFunctions`, `QOpenGLContext`; runtime backend dispatch via backend structs’ `f.*` function pointers.
- **Integration role:** This header is effectively the API surface + inline dispatch layer; each wrapper forwards to resolved backend function pointers for the active context/version backend.
- **Risks:**
  - Must call `initializeOpenGLFunctions()` first; wrappers directly dereference backend pointers.
  - Generated file: manual edits are non-persistent.
  - Very large inline surface can increase compile time and symbol/debug noise.
  - Mix of deprecated APIs can encourage accidental legacy path usage in newer render code.
- **Study notes:** Treat as dispatch glue, not business logic. For behavior issues, inspect backend resolution and context compatibility code (in matching `.cpp`/backend factory), not individual wrapper bodies.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_3_1.cpp`

- **Purpose:** Implements lifecycle and backend binding for `QOpenGLFunctions_3_1`.
- **Important symbols/configuration:**
  - Constructor zero-initializes core backend pointers `d_1_0_Core ... d_3_1_Core`.
  - Destructor decrements backend refcounts and asserts refs remain valid.
  - `initializeOpenGLFunctions()`:
    - Early return if already initialized.
    - Uses `QOpenGLContext::currentContext()`.
    - Verifies owning-context/current-context relation and `isContextCompatible`.
    - Resolves each required backend via `QAbstractOpenGLFunctionsPrivate::functionsBackend(...)`.
    - Increments backend refs and marks base initialized.
  - `isContextCompatible`: requires context version `>= 3.1`.
  - `versionProfile`: returns profile with version `(3,1)`.
- **Dependencies:** `qopenglfunctions_3_1.h`, `qopenglcontext.h`, `QAbstractOpenGLFunctionsPrivate`, backend classes for OpenGL 1.0–3.1 core.
- **Integration role:** Connects high-level wrapper API (declared/inlined in header) to per-context backend implementations and shared backend cache/refcounting.
- **Risks:**
  - Context mismatch or missing current context prevents initialization.
  - Version check is format-based; real driver quirk/extension edge cases are handled elsewhere.
  - Refcount/assert assumptions rely on backend cache correctness.
- **Study notes:** This is the key place to understand ownership, initialization ordering, and backend sharing semantics for GL 3.1 wrappers.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_3_1.h`

- **Purpose:** Declares and inlines `QOpenGLFunctions_3_1`, exposing OpenGL core APIs up to 3.1 through Qt’s function-wrapper system.
- **Important symbols/configuration:**
  - Declares all OpenGL 1.0–3.1 **core** methods (not compatibility/deprecated block here).
  - 3.1 additions include uniform block APIs, instancing (`glDraw*Instanced`), buffer texture (`glTexBuffer`), and copy buffer subdata.
  - Backend pointers: `d_1_0_Core ... d_3_1_Core`.
  - Same compile guards as other desktop OpenGL wrappers (`!QT_NO_OPENGL && !QT_CONFIG(opengles2)`).
- **Dependencies:** Same Qt OpenGL headers/context types as 3.0 wrapper; function forwarding relies on backend `f.*` tables.
- **Integration role:** Public-facing API + inline trampolines; relies on `.cpp` init path to wire backend pointers.
- **Risks:**
  - Null backend dereference if called pre-init.
  - Auto-generated, high-volume wrappers can hide errors in call sites because bodies are mechanically thin.
- **Study notes:** Compare this header with `3_0` and `3_2_compatibility` variants to see Qt’s matrix: version-specific + core/compatibility profile-specific wrapper classes.

## `sources/desktop/qtbase/src/opengl/qopenglfunctions_3_2_compatibility.cpp`

- **Purpose:** Implements lifecycle/backend setup for `QOpenGLFunctions_3_2_Compatibility`, including both core and deprecated compatibility APIs.
- **Important symbols/configuration:**
  - Constructor initializes pointers for core backends `1.0–3.2` and deprecated backends `1.0–1.4`.
  - Destructor derefs all acquired backends and asserts ref validity.
  - `initializeOpenGLFunctions()` resolves both core and deprecated backend families and refs each.
  - `isContextCompatible` requires:
    - GL version `>= 3.2`
    - profile is **not** `QSurfaceFormat::CoreProfile` (must allow compatibility).
  - `versionProfile` sets version `(3,2)` + `CompatibilityProfile`.
- **Dependencies:** `qopenglfunctions_3_2_compatibility.h`, `qopenglcontext.h`, backend factory/private infrastructure.
- **Integration role:** Enables legacy/compatibility API access on 3.2+ compatibility contexts, complementing core-only wrappers.
- **Risks:**
  - Fails on core-profile contexts by design.
  - Same initialization ordering and refcount lifecycle sensitivity as other wrappers.
  - Legacy API exposure can increase portability risk on platforms/drivers favoring core-only paths.
- **Study notes:** This file is a clear reference for how Qt differentiates core vs compatibility wrappers: version threshold + explicit profile gating + deprecated backend binding.

