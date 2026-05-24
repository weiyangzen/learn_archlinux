# Research: sources/desktop/qtbase/tests/auto/gui/image/CMakeLists.txt

Source group: `group-016117-c2a61da29552`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/CMakeLists.txt`

### Purpose
Defines which `qtbase` GUI image-related auto-test subdirectories are included in the build, with feature/platform gating for optional tests.

### Important symbols / configuration
- `if(TARGET Qt::Network AND NOT ANDROID)`  
  - Adds `qimagereader` tests only when `Qt::Network` target exists and platform is not Android (`QTBUG-87669` workaround/reference).
- `if(QT_FEATURE_ico)`  
  - Enables `qicoimageformat` tests only when ICO support is compiled in.
- `if(QT_FEATURE_movie)`  
  - Enables `qmovie` tests only when movie support is available.
- `if(QT_FEATURE_picture)`  
  - Enables `qpicture` tests only when picture feature is enabled.
- `if(QT_FEATURE_private_tests)`  
  - Enables `qpixmapcache` only for private test builds.

Always included subtests:
- `qpixmap`, `qimage`, `qimageiohandler`, `qimagewriter`, `qiconhighdpi`, `qicon`.

### Dependencies
- CMake target dependency: `Qt::Network` (for `qimagereader` path).
- Qt feature flags: `QT_FEATURE_ico`, `QT_FEATURE_movie`, `QT_FEATURE_picture`, `QT_FEATURE_private_tests`.
- Platform condition: `ANDROID`.

### Integration role
Acts as the orchestration layer for the image test suite tree under `tests/auto/gui/image`, controlling coverage breadth based on the current Qt build configuration and platform capabilities.

### Risks / pitfalls
- Test coverage is configuration-dependent; missing feature flags silently reduce executed test scope.
- Android builds skip `qimagereader`, which can hide regressions specific to that module on Android-related code paths.
- Private-test-only sections (`qpixmapcache`) may not run in standard CI pipelines, reducing visibility into cache internals.

### Study notes
- To understand actual runtime test coverage, inspect resolved CMake configure output and enabled `QT_FEATURE_*` values.
- Cross-check the linked bug reference (`QTBUG-87669`) if platform gating rationale is needed.
- Follow-up reading should target each listed subdirectory’s own `CMakeLists.txt` to map per-test dependencies and edge-case coverage.

