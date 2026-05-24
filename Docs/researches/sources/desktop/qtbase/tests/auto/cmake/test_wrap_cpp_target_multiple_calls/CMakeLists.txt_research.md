# Research: sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_target_multiple_calls/CMakeLists.txt

Source group: `group-015046-07ff80744ffa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_target_multiple_calls/CMakeLists.txt`

- **Purpose:** Defines a Qt CMake auto-test project that verifies `qt_wrap_cpp()` can be invoked multiple times on the same target across directory scopes.
- **Important symbols/configuration:**
  - `cmake_minimum_required(VERSION 3.22)`
  - `project(test_wrap_cpp_target_multiple_calls)`
  - `find_package(Qt6Core REQUIRED)`
  - `add_executable(example main.cpp)`
  - `target_link_libraries(example PRIVATE Qt::Core)`
  - `add_subdirectory(subdir)` (likely where another `qt_wrap_cpp(example ...)` call occurs)
  - Local-scope call: `qt_wrap_cpp(example main.cpp)`
- **Dependencies:** CMake + Qt6 Core package; depends on `subdir` CMake logic (not shown) for the cross-scope part of the test.
- **Integration role:** This file is the top-level orchestration for the test case in Qt’s CMake test suite, wiring target creation, Qt linkage, and one wrapping call while delegating another scope to `subdir`.
- **Risks/edge cases:**
  - Duplicate MOC generation or duplicate source registration if `qt_wrap_cpp` handling is not idempotent.
  - Directory-scope behavior differences could cause ordering/path issues.
  - Behavior may vary with Qt/CMake macro implementation changes.
- **Study notes:** To fully validate intent, inspect `subdir/CMakeLists.txt` for the second `qt_wrap_cpp(example ...)` call and expected assertions in the surrounding test harness.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_target_multiple_calls/main.cpp`

- **Purpose:** Minimal runtime source that forces MOC processing in multiple classes so the wrapping behavior can be compiled/linked-tested.
- **Important symbols/configuration:**
  - Includes `<QObject>`, `"subdir/myobject1.h"`, `"subdir/myobject2.h"`.
  - Declares `class MyObject3 : public QObject { Q_OBJECT ... };` to require MOC for `main.cpp`.
  - `main()` instantiates `MyObject1`, `MyObject2`, `MyObject3`.
  - `#include "main.moc"` ensures generated MOC code for this TU is compiled in.
- **Dependencies:** Qt Core `QObject`; headers/types from `subdir` (not provided), likely also `Q_OBJECT`-based and wrapped via another `qt_wrap_cpp` call.
- **Integration role:** Acts as the concrete compile target input proving that MOC outputs from both top-level and subdirectory wrapping paths coexist on one executable target.
- **Risks/edge cases:**
  - Missing/incorrect MOC generation would surface as linker errors (vtable/meta-object symbols).
  - Include-path or generated-file path mismatches could break `main.moc` inclusion.
- **Study notes:** Check `subdir/myobject1.h` and `subdir/myobject2.h` for `Q_OBJECT` usage and how their MOC files are attached to `example`; that is central to this test’s multi-call semantics.

