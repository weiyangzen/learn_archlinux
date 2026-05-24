# Research: sources/desktop/qtbase/tests/auto/wasm/qwasmkeytranslator/CMakeLists.txt

Source group: `group-016669-f50ce3f35fca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/wasm/qwasmkeytranslator/CMakeLists.txt`

- **Purpose**
  - Declares and configures the `tst_qwasmkeytranslator` Qt autotest target for the WASM key translator test area.
  - Supports both in-tree Qt builds and standalone test builds.

- **Important symbols / configuration**
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`: gate to initialize a standalone CMake project only when not already inside Qt’s test/build context.
  - `cmake_minimum_required(VERSION 3.16)`: minimum CMake version for standalone mode.
  - `project(tst_qwasmkeytranslator LANGUAGES CXX)`: standalone project declaration.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: imports Qt internal test infrastructure for standalone execution.
  - `qt_internal_add_test(tst_qwasmkeytranslator ...)`: registers the test target with Qt’s internal test macro.
  - `SOURCES`: `tst_qwasmkeytranslator.cpp` is the only listed test source.
  - `DEFINES`: `QT_NO_FOREACH` disables Qt `foreach` macro usage (enforces modern iteration style / compatibility expectations).
  - `LIBRARIES`: links `Qt::Core`, `Qt::Gui`, `Qt::GuiPrivate`.

- **Dependencies**
  - Build-time: CMake >= 3.16 (standalone path), Qt6 build internals (`STANDALONE_TEST` component).
  - Link-time: public Qt modules (`Core`, `Gui`) plus private API (`GuiPrivate`), implying tighter coupling to Qt internals.

- **Integration role**
  - Fits into Qt’s automated test suite under `qtbase/tests/auto/wasm/...`.
  - Uses standard Qt internal test registration, so it integrates with Qt CI/test discovery conventions.

- **Risks**
  - Use of `Qt::GuiPrivate` can break with internal API refactors.
  - Single-source test target may hide complexity in `tst_qwasmkeytranslator.cpp`; no extra test data/config listed here.
  - Standalone-mode condition logic must remain aligned with broader Qt test build flags.

- **Study notes**
  - Next file to inspect for behavioral understanding: `tst_qwasmkeytranslator.cpp`.
  - Check how WASM-specific key translation expectations are encoded and whether private GUI internals are required for assertions or setup.

