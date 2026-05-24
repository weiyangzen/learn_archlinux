# Research: sources/desktop/sddm/data/themes/CMakeLists.txt

Source group: `group-017521-cf76e41559e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/sddm/data/themes/CMakeLists.txt`

### Purpose
Build/install orchestration for SDDM theme assets and per-theme translations.  
It iterates a fixed theme list (`elarun`, `maldives`, `maya`), compiles `.ts` translation sources into Qt `.qm`, generates `metadata.desktop` from templates, and installs theme directories plus generated metadata.

### Important Symbols / Configuration
- `set(THEMES elarun maldives maya)`: authoritative in-repo theme set handled by this script.
- `TRANSLATIONS_DIR="${THEME}/translations"`: convention for theme-local i18n sources.
- `file(GLOB TRANSLATION_SOURCES ".../*.ts")`: auto-discovers translation source files.
- `set_source_files_properties(... OUTPUT_LOCATION ...)`: forces generated translation outputs into build-tree theme translation paths.
- `qt_add_translation(QM_FILES "${TRANSLATION_SOURCES}")`: Qt translation compilation step.
- `configure_file("${THEME}/metadata.desktop.in" "${THEME}/metadata.desktop" @ONLY)`: template expansion for per-theme metadata.
- `install(DIRECTORY "${THEME}" ...)` with excludes:
  - excludes `*.in`, `*.ts`, `.gitattributes` from installed theme directory copy.
- `install(FILES "${CMAKE_CURRENT_BINARY_DIR}/${THEME}/metadata.desktop" ...)`: installs generated metadata explicitly.
- `list(APPEND THEMES_QM_FILES ${QM_FILES})` + `add_custom_target(themes-translation ...)`: aggregate target for translation artifacts.

### Dependencies
- CMake core commands (`set`, `foreach`, `file`, `install`, `configure_file`, etc.).
- Qt CMake integration providing `qt_add_translation`.
- External variables expected from parent build:
  - `CMAKE_CURRENT_BINARY_DIR`
  - `DATA_INSTALL_DIR`

### Integration Role
This file is the theme packaging/i18n layer under SDDM data themes:
- Converts source translation files to runtime translation binaries.
- Ensures metadata is generated from `.in` templates at configure/build time.
- Defines install layout under `${DATA_INSTALL_DIR}/themes/...`.
- Exposes `themes-translation` custom target likely used by broader build workflows.

### Risks / Caveats
- `file(GLOB ...)` can miss newly added `.ts` files unless CMake reconfigure is triggered.
- Fixed `THEMES` list means new theme directories are ignored unless manually added.
- Reuse of `QM_FILES` inside loop depends on `qt_add_translation` behavior; accumulation relies on explicit `list(APPEND ...)`.
- Install exclusions are pattern-based; unexpected files may still ship unless explicitly filtered.

### Study Notes
- Verify where `DATA_INSTALL_DIR` is defined to understand final install paths.
- Check higher-level CMake includes to see whether `themes-translation` is invoked in default targets/CI.
- Compare each theme directory structure (`metadata.desktop.in`, `translations/*.ts`) against assumptions hardcoded here.

