# Research: sources/desktop/qtbase/src/android/java/CMakeLists.txt

Source group: `group-014096-4b95473eebfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/android/java/CMakeLists.txt`

### Purpose
Defines how QtBase’s Android Java resources and binding sources are tracked and copied/installed into Qt’s data tree, and adds a cleanup step for obsolete loader Java files in newer versions.

### Important symbols / configuration
- `resource_directories`: `res/` and `src/` trees treated as Android Java/resource payload.
- `java_bindings`: core binding classes:
  - `QtActivity.java`
  - `QtService.java`
  - `QtApplication.java`
- `strings_resouces`: localized `strings.xml` files across many `values-*` locales.  
  Note: variable name is misspelled (`resouces`), but consistently used.
- `xml_resources`: `res/xml/qtprovider_paths.xml`.
- `add_custom_target(Qt${QtBase_VERSION_MAJOR}AndroidBindings ...)`: source-only target to surface these files in build graph/IDE.
- `qt_path_join(destination ...)`: computes install/copy destination under `${QT_INSTALL_DIR}/${INSTALL_DATADIR}/src/android/java`.
- `qt_copy_or_install(DIRECTORY ...)`: installs or copies resource directories.
- `if(NOT QT_WILL_INSTALL) qt_internal_copy_at_build_time(...)`: ensures build-tree availability for non-install workflows.
- Version gate:
  - `if ("${PROJECT_VERSION}" GREATER_EQUAL "6.7")`
  - removes `QtLoader.java`, `QtActivityLoader.java`, `QtServiceLoader.java` from destination.

### Dependencies
- Qt CMake helper macros/functions: `qt_path_join`, `qt_copy_or_install`, `qt_internal_copy_at_build_time`.
- CMake built-ins: `add_custom_target`, `file(REMOVE)`, `foreach`.
- Variables expected from broader Qt build: `QtBase_VERSION_MAJOR`, `QT_INSTALL_DIR`, `INSTALL_DATADIR`, `QT_WILL_INSTALL`, `PROJECT_VERSION`.

### Integration role
Acts as the packaging bridge between QtBase Android Java/resource sources and the final Qt install/build output layout consumed by downstream Android app packaging and runtime integration.

### Risks / edge cases
- `file(REMOVE ...)` runs at configure time; if files are generated later, cleanup may miss them.
- Misspelled variable `strings_resouces` is harmless now but raises maintenance/readability risk.
- Version-string comparison correctness depends on CMake’s version semantics and format of `PROJECT_VERSION`.
- Non-clean build behavior is explicitly handled, implying historical stale-file issues can reappear if destination logic changes.

### Study notes
- Investigate where `Qt${QtBase_VERSION_MAJOR}AndroidBindings` is referenced to confirm whether it is purely organizational or used as a dependency hook.
- Track evolution around Qt 6.7 loader-class move to understand jar/package boundary changes.
- Validate whether all locale files are intentionally curated here or generated/managed elsewhere.

