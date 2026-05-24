# Research: sources/desktop/qtbase/src/opengl/qopenglfunctions_3_3_compatibility.cpp

Source group: `group-014476-e7ce89a5838e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/opengl/qopenglfunctions_3_2_compatibility.h`

- **Purpose:** Auto-generated wrapper class exposing OpenGL 3.2 **compatibility profile** API through Qt (`QOpenGLFunctions_3_2_Compatibility`), including both modern core and many deprecated fixed-function calls.
- **Important symbols/configuration:**
  - Compile guards: `!QT_NO_OPENGL` and `!QT_CONFIG(opengles2)` (desktop GL only, not GLES2).
  - Class: `QOpenGLFunctions_3_2_Compatibility : QAbstractOpenGLFunctions`.
  - Static hooks: `isContextCompatible(QOpenGLContext*)`, `versionProfile()`.
  - Backend members split by GL version/profile (`d_1_0_Core ... d_3_2_Core`, `d_1_0_Deprecated ... d_1_4_Deprecated`).
  - ABI placeholders: `m_reserved_2_0_Deprecated`, `m_reserved_3_0_Deprecated` for binary compatibility.
- **Dependencies:** `QOpenGLVersionProfile`, `QOpenGLVersionFunctions` backend types, `QOpenGLContext`, and internal backend function tables (`backend->f.*` calls).
- **Integration role:** Public-facing, inlined dispatch layer. Each `gl*` method forwards directly to resolved function pointers in per-version backend objects.
- **Risks:**
  - Must call `initializeOpenGLFunctions()` before use; otherwise backend pointers can be null.
  - Context/profile mismatch can make compatibility/deprecated paths unavailable.
  - Generated file: manual edits are fragile and overwritten.
- **Study notes:** Good file to understand Qt’s dispatch pattern (`glXxx` -> `d_*->f.Xxx`). For init/lifetime logic, pair with corresponding `.cpp` implementation class patterns.

---

## FILE: `sources/desktop/qtbase/src/opengl/qopenglfunctions_3_2_core.cpp`

- **Purpose:** Runtime initialization/lifetime management for `QOpenGLFunctions_3_2_Core`.
- **Important symbols/configuration:**
  - Constructor zero-inits backend pointers.
  - Destructor decrements backend refcounts (`refs.deref()`) with `Q_ASSERT` sanity checks.
  - `initializeOpenGLFunctions()` resolves per-version core backends (`1.0` through `3.2`) via `QAbstractOpenGLFunctionsPrivate::functionsBackend(...)`.
  - `isContextCompatible(...)`: requires GL version `>= 3.2`.
  - `versionProfile()`: returns version `3.2`, profile `QSurfaceFormat::CoreProfile`.
- **Dependencies:** `qopenglfunctions_3_2_core.h`, `QOpenGLContext`, `QSurfaceFormat`, internal backend/refcount infrastructure.
- **Integration role:** Binds the header’s inline wrappers to concrete backend tables for the current context.
- **Risks:**
  - Initialization is context-sensitive; wrong/non-current context means unusable function table.
  - Uses version check only; profile compatibility behavior depends on context format semantics.
- **Study notes:** This file is the key lifecycle anchor: resolve-on-init, refcount-on-destroy, and context gating.

---

## FILE: `sources/desktop/qtbase/src/opengl/qopenglfunctions_3_2_core.h`

- **Purpose:** Auto-generated API surface for OpenGL 3.2 **core profile** only (`QOpenGLFunctions_3_2_Core`), with inline forwarding methods.
- **Important symbols/configuration:**
  - Same desktop-GL compile guards as compatibility variant.
  - Declares core functions from GL `1.0` to `3.2` (no large deprecated fixed-function block).
  - Private backend pointers only for core backends (`d_1_0_Core ... d_3_2_Core`).
  - Static `isContextCompatible` / `versionProfile` declarations used by factory/init logic.
- **Dependencies:** `QOpenGLVersionFunctions` backend classes, `QOpenGLContext`, `QAbstractOpenGLFunctions`.
- **Integration role:** Main typed interface developers use when they want explicit 3.2 core-function access without deprecated API exposure.
- **Risks:**
  - Inline wrappers assume valid backend pointers post-init.
  - Easy to misuse if called before init or with incompatible context.
- **Study notes:** Compare against `3_2_compatibility.h` to see exactly what Qt omits in core profile wrappers (deprecated API set).

---

## FILE: `sources/desktop/qtbase/src/opengl/qopenglfunctions_3_3_compatibility.cpp`

- **Purpose:** Initialization/lifetime logic for OpenGL 3.3 **compatibility profile** wrapper (`QOpenGLFunctions_3_3_Compatibility`).
- **Important symbols/configuration:**
  - Resolves core backends `1.0`..`3.3` plus deprecated backends (`1.0`..`1.4`, `3.3_Deprecated`).
  - Destructor dereferences all resolved backend objects with asserts.
  - `isContextCompatible(...)` requires:
    - version `>= 3.3`
    - **not** `QSurfaceFormat::CoreProfile` (explicitly rejects core-only contexts).
  - `versionProfile()`: version `3.3`, `CompatibilityProfile`.
- **Dependencies:** `qopenglfunctions_3_3_compatibility.h`, `QOpenGLContext`, `QSurfaceFormat`, backend factory/refcount internals.
- **Integration role:** Context-gated binder for compatibility-profile API where fixed-function/deprecated calls may still be needed.
- **Risks:**
  - Fails on core-profile contexts even if version is high enough.
  - Same init-order/current-context requirements as other wrappers.
- **Study notes:** This file clearly shows Qt’s profile-level split: version check alone is insufficient; profile policy is enforced at compatibility gate.

