# Research: sources/desktop/qtbase/tests/auto/cmake/test_testlib_no_link_widgets/CMakeLists.txt

Source group: `group-015019-916b559eaa56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_testlib_no_link_widgets/CMakeLists.txt`

**Purpose**
- Defines a Qt/CMake regression test project (`no_link_widgets`) that validates a specific linkage/config interaction in Qt Test when Widgets-related macros are present.
- Intentionally sets up two executables to demonstrate expected failure/success behavior around `QTEST_MAIN` and `QT_WIDGETS_LIB`.

**Important symbols/configuration**
- `cmake_minimum_required(VERSION 3.16)`, `project(no_link_widgets)`.
- Optional inclusion of `FindPackageHints.cmake` for custom package hinting.
- `find_package(Qt6Widgets REQUIRED ...)` and `find_package(Qt6Test REQUIRED ...)`.
- Global include/define injection via:
  - `include_directories(${Qt6Widgets_INCLUDE_DIRS} ${Qt6Test_INCLUDE_DIRS})`
  - `add_compile_definitions(${Qt6Widgets_DEFINITIONS} ${Qt6Test_DEFINITIONS})`
- MOC generation:
  - `qt_generate_moc("main.cpp" "<build>/main.moc")`
- Two targets:
  - `core_test`: links `Qt6Core` + `Qt6Test` (expected to fail in this scenario).
  - `widgets_test`: links `Qt6Widgets` + `Qt6Test` (expected to succeed).

**Dependencies**
- Qt modules: `Qt6Widgets`, `Qt6Test`, and implicitly `Qt6Core` via link line.
- Qt CMake API: `qt_generate_moc`.
- Optional local helper: `FindPackageHints.cmake`.
- Source dependency: `main.cpp` in this test directory.

**Integration role**
- Acts as an auto-test fixture under QtBase CMake tests to ensure Qt Test behavior is correct when widget-related compile defs alter test entrypoint/link requirements.
- Serves as a negative/positive pair in CI: one target deliberately broken (`core_test`) and one valid (`widgets_test`) to prove the edge case.

**Risks / fragility**
- Uses legacy/global include/define patterns (`include_directories`, `add_compile_definitions`) which may leak settings across targets and make failures environment-sensitive.
- `core_test` is expected to fail; local/manual runs can appear “broken” unless the expected-failure semantics are understood.
- Comments indicate rerun/manual intervention may be needed after editing (`comment out core_test`), which can reduce test ergonomics.
- Reliance on `*_INCLUDE_DIRS`, `*_DEFINITIONS`, `*_LIBRARIES` variables can be less robust than modern imported targets.

**Study notes**
- Key behavior under test: defining widget-related macros changes QtTest/QTEST_MAIN expectations, causing link errors if Widgets/GUI libs are absent.
- Good file to study for Qt CMake negative-test design and intentional link-failure scenarios.
- Cross-check with `main.cpp` and surrounding CMake test harness to see how expected failure is asserted (this file alone documents intent but not assertion mechanism).

