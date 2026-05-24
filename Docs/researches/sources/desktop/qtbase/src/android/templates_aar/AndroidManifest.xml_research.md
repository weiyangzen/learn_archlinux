# Research: sources/desktop/qtbase/src/android/templates_aar/AndroidManifest.xml

Source group: `group-014123-ad2ea094b822`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/android/templates_aar/.gitignore`

**Purpose**
Defines ignored files/directories for the Android AAR template workspace so generated IDE/build artifacts do not enter source control.

**Important symbols/configuration**
- Ignores common Android/Gradle outputs: `.gradle/`, `build/`, `.cxx`, `.externalNativeBuild`, `captures/`, `local.properties`.
- Ignores IDE/editor metadata: `.idea/`, `.qtcreator/`, `.zed/`, `.settings/`, `.project`, `*.iml`.
- Ignores transient/user files: `*.swp`, `*.tmp`, `.DS_Store`, `*.pro.user*`, `CMakeLists.txt.user*`.

**Dependencies**
- No code dependency; behavior depends on Git ignore semantics.
- Implicitly aligned with Android Gradle + CMake + Qt Creator workflows.

**Integration role**
Packaged with Qt Android AAR templates and copied/installed by the template CMake file for downstream project scaffolding.

**Risks**
- Overly broad or outdated ignore rules could hide files developers actually need to track.
- Missing patterns could lead to noisy repos when template consumers initialize VCS.

**Study notes**
- This is hygiene/config only; no runtime effect.
- Useful indicator of expected toolchain artifacts in generated AAR projects.

---

## `sources/desktop/qtbase/src/android/templates_aar/AndroidManifest.xml`

**Purpose**
Provides a minimal Android manifest template for Qt-generated AAR projects, with token placeholders to be replaced during generation.

**Important symbols/configuration**
- `<manifest ... package="org.qtproject.example">` default package seed.
- Placeholder tokens:
  - `-- %%INSERT_VERSION_CODE%% --`
  - `-- %%INSERT_VERSION_NAME%% --`
  - `<!-- %%INSERT_PERMISSIONS -->`
  - `<!-- %%INSERT_FEATURES -->`
- Declares `android` and `tools` XML namespaces.

**Dependencies**
- Depends on Qt’s Android deployment/template substitution pipeline to inject real values.
- Consumed by Android build tools once placeholders are resolved.

**Integration role**
Acts as one of the core input templates copied into Qt install data and reused when creating AAR packaging outputs.

**Risks**
- If token replacement fails, manifest becomes invalid and build/publish fails.
- Default package value may be inappropriate if not overridden in generation flow.

**Study notes**
- File intentionally minimal; this is a scaffold, not final app/library manifest content.
- Presence of permissions/features hooks suggests configurable capability injection per target.

---

## `sources/desktop/qtbase/src/android/templates_aar/CMakeLists.txt`

**Purpose**
Registers and installs/copies Android AAR template files (`.gitignore`, `AndroidManifest.xml`) as part of QtBase build/install machinery.

**Important symbols/configuration**
- `set(templates_aar_files ...)` central file list for this template set.
- `add_custom_target(Qt${QtBase_VERSION_MAJOR}AndroidAarTemplates SOURCES ...)` creates a source-only custom target.
- `qt_path_join(destination ${QT_INSTALL_DIR} ${INSTALL_DATADIR} "src/android/templates_aar")` computes install path.
- `qt_copy_or_install(FILES ... DESTINATION ...)` handles install/copy strategy.
- `if(NOT QT_WILL_INSTALL) qt_internal_copy_at_build_time(...)` ensures files are available in build-tree workflows.

**Dependencies**
- Qt CMake helper macros/functions: `qt_path_join`, `qt_copy_or_install`, `qt_internal_copy_at_build_time`.
- Variables from broader Qt build context: `QtBase_VERSION_MAJOR`, `QT_INSTALL_DIR`, `INSTALL_DATADIR`, `QT_WILL_INSTALL`.

**Integration role**
Bridges source templates into Qt distribution layout so Android tooling can consume standardized AAR template assets.

**Risks**
- Destination path mismatch could break template discovery in downstream tooling.
- Adding new template files requires updating `templates_aar_files`; omission silently drops assets.
- Behavior differs by `QT_WILL_INSTALL`, so packaging vs in-build usage paths must stay consistent.

**Study notes**
- This is distribution plumbing, not build logic for Android binaries.
- Custom target is mainly for source grouping/visibility and build-time copy orchestration.

