# Research: sources/desktop/qtbase/doc/CMakeLists.txt

Source group: `group-013393-682477dc905f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/doc/CMakeLists.txt`

**Purpose**
- Ensures documentation support files (`global/`, `config/`) are copied/installed into doc output locations for both install artifacts and relevant build-tree scenarios.
- Adds CMake reconfigure dependencies so edits to doc config files are picked up automatically.

**Important symbols / configuration**
- `qt_path_join(doc_install_dir ${QT_INSTALL_DIR} ${INSTALL_DOCDIR})`: computes install destination for docs.
- `foreach(dir global config)`: processes two doc config directories.
- `qt_copy_or_install(DIRECTORY ${dir} DESTINATION ${doc_install_dir})`: Qt helper that handles copy/install behavior depending on build context.
- Conditional build-tree copy path:
  - Guard: `if(QT_SUPERBUILD OR "${PROJECT_NAME}" STREQUAL "QtBase")`
  - Destination: `${QtBase_BINARY_DIR}/${INSTALL_DOCDIR}`
  - Action: `file(COPY ${dir} DESTINATION ${destination})`
- Reconfigure dependency toggle:
  - Guard: `if(NOT QT_NO_SET_QTBASE_DOC_FILE_DEPS_COPYING)`
  - `file(GLOB_RECURSE files ... "${dir}/*")`
  - `_qt_internal_append_cmake_configure_depends(${files})`

**Dependencies**
- Qt CMake internals/macros: `qt_path_join`, `qt_copy_or_install`, `_qt_internal_append_cmake_configure_depends`.
- CMake built-ins: `foreach`, `if`, `file(COPY)`, `file(GLOB_RECURSE)`.
- Variables expected from wider build system: `QT_INSTALL_DIR`, `INSTALL_DOCDIR`, `QT_SUPERBUILD`, `PROJECT_NAME`, `QtBase_BINARY_DIR`, `QT_NO_SET_QTBASE_DOC_FILE_DEPS_COPYING`.

**Integration role**
- Sits in QtBase doc setup layer; bridges source doc config directories into:
  - install tree (always through Qt helper),
  - build tree (for superbuild / QtBase self-build cases).
- Ensures doc-generation workflows observe config-file edits via CMake reconfigure triggers.

**Risks / caveats**
- `GLOB_RECURSE` dependency tracking can be coarse and may increase reconfigure churn on many file changes.
- Current design uses configure-time copying; TODO notes potential build-time dependency model is unresolved and more complex.
- Behavior depends on multiple global variables/macros; misconfiguration can silently skip expected copy behavior.

**Study notes**
- Verify where `QT_NO_SET_QTBASE_DOC_FILE_DEPS_COPYING` is defined and when it is intentionally set.
- Trace `_qt_internal_append_cmake_configure_depends` implementation to confirm how robustly it handles added/removed files.
- If doc updates appear stale, check whether the build hits the `QT_SUPERBUILD` / `QtBase` branch and whether reconfigure was triggered.

