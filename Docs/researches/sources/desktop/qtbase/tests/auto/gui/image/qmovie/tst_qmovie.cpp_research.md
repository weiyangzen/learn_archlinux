# Research: sources/desktop/qtbase/tests/auto/gui/image/qmovie/tst_qmovie.cpp

Source group: `group-016165-b3d048b59932`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qmovie/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qmovie` in this test directory.
- **Important symbols/config**: Single entry `tst_qmovie`.
- **Dependencies**: Tied to local build artifact naming from Qt test build conventions.
- **Integration role**: Keeps repo clean when building/running this auto test out-of-tree or in-source.
- **Risks**: If binary naming changes, stale artifacts may no longer be ignored.
- **Study notes**: Minimal file; confirms expected test target name used by build scripts.

### `sources/desktop/qtbase/tests/auto/gui/image/qmovie/CMakeLists.txt`
- **Purpose**: Defines and configures the `tst_qmovie` auto test, test data collection, resources, and feature-gated behavior.
- **Important symbols/config**:
  - `qt_internal_add_test(tst_qmovie ...)` with `tst_qmovie.cpp`.
  - `TESTDATA` populated via `file(GLOB_RECURSE ... animations/* multiframe/*)`.
  - `qt_internal_add_resource(... "resources" ...)` embeds selected files.
  - Conditional extensions:
    - `TARGET Qt::Widgets` => link `Qt::Widgets`.
    - `QT_FEATURE_gif` => define `QTEST_HAVE_GIF`.
    - `QT_FEATURE_jpeg` => define `QTEST_HAVE_JPEG`.
- **Dependencies**:
  - Qt modules: `Qt::Gui`, `Qt::TestPrivate`, optionally `Qt::Widgets`.
  - Build internals: `Qt6BuildInternals` for standalone mode.
- **Integration role**: Bridges source test code with Qt feature matrix, ensuring tests only compile/run where relevant codecs/modules exist.
- **Risks**:
  - `GLOB_RECURSE` can pick up unexpected files if directory contents drift.
  - Resource list in CMake can diverge from any separate `.qrc` declaration.
- **Study notes**: Feature defines directly gate test rows/paths in `tst_qmovie.cpp` (`QTEST_HAVE_GIF`).

### `sources/desktop/qtbase/tests/auto/gui/image/qmovie/resources.qrc`
- **Purpose**: Declares three animation files in a Qt resource collection.
- **Important symbols/config**:
  - `<qresource>` entries for `comicsecard.gif`, `corrupt.gif`, `trolltech.gif`.
- **Dependencies**: Requires corresponding files under `animations/`.
- **Integration role**: Supports `:/animations/...` resource-path loading patterns (used by at least `infiniteLoop()` test logic style).
- **Risks**:
  - In this directory, CMake already declares resources via `qt_internal_add_resource`; this file may be legacy/duplicative depending on build path.
- **Study notes**: Does **not** include the multiframe ICO used by separate tests.

### `sources/desktop/qtbase/tests/auto/gui/image/qmovie/tst_qmovie.cpp`
- **Purpose**: Comprehensive unit/auto tests for `QMovie` behavior: lifecycle, frame navigation/timing, property bindings, scaling, thread-creation case, and multi-frame non-GIF image support.
- **Important symbols/config**:
  - Test class `tst_QMovie` with slots for each scenario.
  - Data-driven tests: `playMovie_data()`, `setScaledSize_data()`.
  - Feature guards:
    - `#ifdef QTEST_HAVE_GIF` for GIF-specific rows.
    - `#ifndef QT_NO_WIDGETS` for UI/event-loop playback tests.
    - `#ifndef QT_NO_ICO` for multi-frame ICO scenario.
  - Core helpers/APIs: `QTestEventLoop`, `QSignalSpy`, `QTRY_COMPARE`, `QProperty`, `bindableSpeed`, `bindableCacheMode`.
- **Dependencies**:
  - Qt Test stack (`QTest`, private property helper).
  - `QMovie`, `QThread`, optional `QLabel`.
  - Test assets via `QFINDTESTDATA(...)` and embedded resource path `:animations/corrupt.gif`.
- **Integration role**: Validates runtime correctness of `QMovie` across codec availability and module configuration; catches regressions in animation timing, state machine transitions, binding support, and format handling.
- **Risks**:
  - Timing-sensitive assertions (`frameDelay`, elapsed-time bounds, event-loop waits) may be flaky on slow/loaded CI.
  - Mixed use of filesystem test data and resource-path data can hide packaging/config mismatches.
  - `playMovieCreatedInThread()` checks construction/move interplay but still depends on deterministic thread completion (`wait(30s)`).
- **Study notes**:
  - `setSpeed(0)` test explicitly verifies movie remains `Running` without advancing frames.
  - `multiFrameImage()` documents expected `nextFrameDelay()` range (processing-time-adjusted).
  - There is a comment typo (`chacheMode`) but behavior under test is clear.

