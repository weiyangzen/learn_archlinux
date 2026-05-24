# Research: sources/desktop/qtbase/tests/auto/gui/image/qpicture/tst_qpicture.cpp

Source group: `group-016168-44004d7e5247`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qpicture/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qpicture` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qpicture`.
- **Dependencies**: Depends on build tooling naming the output binary exactly `tst_qpicture`.
- **Integration role**: Keeps local/build artifacts out of version control for this auto-test target.
- **Risks**: If build output name changes (platform suffixes, generator-specific names), artifacts may stop being ignored.
- **Study notes**: Minimal but signals expected test executable name, matching `qt_internal_add_test(tst_qpicture ...)`.

### `sources/desktop/qtbase/tests/auto/gui/image/qpicture/CMakeLists.txt`
- **Purpose**: Declares and wires the `tst_qpicture` Qt auto-test target.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ...`
  - Local project bootstrap for standalone runs (`cmake_minimum_required`, `project`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`).
  - Test target: `qt_internal_add_test(tst_qpicture SOURCES tst_qpicture.cpp LIBRARIES Qt::Gui)`.
- **Dependencies**:
  - Qt build internals when built out-of-tree as standalone.
  - `Qt::Gui` module only (core GUI/painter/image stack).
- **Integration role**: Connects this test into Qt’s automated test infrastructure while still allowing isolated execution.
- **Risks**:
  - Relies on internal Qt CMake functions (`qt_internal_add_test`), so portability outside Qt’s build environment is limited.
  - Missing explicit linkage to other modules is okay now, but future test growth may require added libraries.
- **Study notes**: Good example of dual-mode Qt test setup (in-tree vs standalone).

### `sources/desktop/qtbase/tests/auto/gui/image/qpicture/tst_qpicture.cpp`
- **Purpose**: Regression/behavior test suite for `QPicture` recording/playback, serialization compatibility, painter state handling, geometry bounds, and text baseline consistency.
- **Important symbols/config**:
  - Test class `tst_QPicture` with slots: `devType`, `paintingActive`, `boundingRect`, `swap`, `serialization`, `save_restore`, `boundaryValues(_data)`, `textBaseline`.
  - `Q_DECLARE_METATYPE(QDataStream::Version)` and `Q_DECLARE_METATYPE(QPicture)` for test/meta usage.
  - Helper `ensureSerializesCorrectly(...)` does bytewise compare (`memcmp`) of recorded picture payload after stream round-trip.
  - Custom `PaintEngine` + `Picture` override to inspect replayed painter font state (checks style name + hinting preference).
  - `paintStuff(...)` and `save_restore()` validate painter save/restore correctness across differing base states (historical regression note “task: 41469”).
  - `QTEST_MAIN(tst_QPicture)` and compile guard `#ifndef QT_NO_PICTURE`.
- **Dependencies**:
  - Qt test framework: `QTest`.
  - GUI stack: `QPicture`, `QPainter`, `QImage`, `QPixmap`, `QPaintEngine`, `QGuiApplication`, `QScreen`, `QFontDatabase`.
  - C runtime limits: `INT_MIN/INT_MAX`.
- **Integration role**:
  - Protects `QPicture` behavior across API evolution and `QDataStream` versions (`Qt_1_0` through current).
  - Ensures playback fidelity for stateful operations and text rendering alignment even with missing glyph fallback scenarios.
- **Risks / edge considerations**:
  - `textBaseline()` iterates all font families; runtime and determinism may vary by platform/font availability.
  - Serialization bytewise equality is strict and may fail if internal encoding intentionally changes; useful for compatibility, but brittle for refactors.
  - Boundary test asserts “no crash/overflow” implicitly (no explicit compare), so silent semantic issues could pass.
  - DPI normalization in `paintStuff()` assumes primary screen metrics and `QTEST_MAIN` attribute behavior; unusual display setups may expose flaky behavior.
- **Study notes**:
  - This file combines API contract checks and historical regression tests, not just unit-level logic.
  - The font hinting regression coverage is especially important: it validates post-Qt4.5 stream versioning correctness.
  - `save_restore()` compares rasterized images from direct painting vs picture playback, a strong end-to-end equivalence check.

