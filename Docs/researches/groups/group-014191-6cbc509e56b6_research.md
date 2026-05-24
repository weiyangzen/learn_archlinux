## FILE: `sources/desktop/qtbase/src/corelib/doc/src/cmake/policy/qtp0002.qdoc`

**Purpose**
Documents Qt CMake policy **QTP0002** (introduced in Qt 6.6): Android path-related target properties can contain generator expressions, but results must be valid JSON strings.

**Important symbols / configuration**
- Policy key: `QTP0002`
- Affected target properties:
  - `QT_QML_IMPORT_PATH`
  - `QT_QML_ROOT_PATH`
  - `QT_ANDROID_PACKAGE_SOURCE_DIR`
  - `QT_ANDROID_EXTRA_PLUGINS`
  - `QT_ANDROID_EXTRA_LIBS`
- Behavior:
  - `OLD`: no generator expressions; implicit path-to-JSON escaping/conversion.
  - `NEW`: generator expressions allowed; evaluated value must already be valid JSON-safe string.

**Dependencies**
- Qt CMake policy mechanism (`qt_policy`).
- CMake generator expressions (`$<...>`).
- Android deployment settings JSON generation pipeline.

**Integration role**
- Defines migration semantics for Android deployment metadata generation in Qt/CMake builds.
- Guides users to set policy explicitly when using computed paths.

**Risks**
- `NEW` can fail builds if existing path literals relied on old implicit escaping (especially backslashes).
- `OLD` with generator expressions can produce malformed deployment settings JSON.
- Cross-platform path formatting (`\` vs `/`) is a practical failure point.

**Study notes**
- Main takeaway: with `NEW`, treat property values as JSON-sensitive output, not raw filesystem path text.
- Prefer normalized forward-slash paths when possible.
- `\qtpolicydeprecatedbehavior` indicates `OLD` path is legacy and likely to be removed over time.

---

## FILE: `sources/desktop/qtbase/src/corelib/doc/src/cmake/policy/qtp0003.qdoc`

**Purpose**
Documents **QTP0003** (`since 6.7`): default library type for Qt CMake API targets may follow `BUILD_SHARED_LIBS`.

**Important symbols / configuration**
- Policy key: `QTP0003`
- Affected Qt CMake APIs: `qt_add_library`, `qt_add_plugin`, `qt_add_qml_module` (and `qt6_add_library` example).
- Behavior:
  - `OLD`: default type follows Qt build mode (shared/static).
  - `NEW`: if `BUILD_SHARED_LIBS` is set, it controls default; otherwise fallback to Qt build mode.

**Dependencies**
- CMake variable `BUILD_SHARED_LIBS`.
- Qt’s CMake wrapper commands and their default target-type logic.

**Integration role**
- Aligns Qt target creation with standard CMake project-wide shared/static conventions.
- Important for mixed ecosystems where non-Qt targets already depend on `BUILD_SHARED_LIBS`.

**Risks**
- Silent artifact-type changes after switching to `NEW` (ABI, packaging, plugin loading expectations).
- Inconsistent behavior if policy set timing is wrong (must be set before target creation).
- Potential confusion in projects expecting Qt-build-type dominance.

**Study notes**
- Set policy early and explicitly in top-level CMake to avoid per-target ambiguity.
- Audit downstream install/export rules when default type changes.

---

## FILE: `sources/desktop/qtbase/src/corelib/doc/src/cmake/policy/qtp0006.qdoc`

**Purpose**
Documents **QTP0006** (`since 6.12`): default Wayland protocol code generation mode changes to `PRIVATE_CODE`.

**Important symbols / configuration**
- Policy key: `QTP0006`
- Affected functions:
  - `qt_generate_wayland_protocol_client_sources`
  - `qt_generate_wayland_protocol_server_sources`
- Behavior when neither `PUBLIC_CODE` nor `PRIVATE_CODE` is passed:
  - `OLD`: acts as `PUBLIC_CODE`; emits deprecation warning.
  - `NEW`: acts as `PRIVATE_CODE`; no deprecation warning.
  - Unset policy: emits `AUTHOR_WARNING`; behaves as `PUBLIC_CODE` for compatibility.

**Dependencies**
- Qt Wayland CMake generation helpers.
- Qt policy system and CMake warning channels (`AUTHOR_WARNING`).

**Integration role**
- Controls visibility/default exposure of generated Wayland protocol sources.
- Supports transition away from legacy implicit public-code behavior.

**Risks**
- Changing to `NEW` may alter symbol visibility/API surface assumptions for generated code.
- Leaving policy unset causes warning noise and non-deterministic team expectations.
- Legacy builds may depend on implicitly public generated artifacts.

**Study notes**
- Explicitly pass `PUBLIC_CODE`/`PRIVATE_CODE` for clarity, independent of policy defaults.
- If migrating to `NEW`, review consumers expecting public generated interfaces.
- `\qtpolicydeprecatedbehavior` signals legacy path deprecation pressure.
