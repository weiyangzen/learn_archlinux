# Research: sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_multiple_calls/CMakeLists.txt

Source group: `group-015038-4005a03d2a16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_multiple_calls/CMakeLists.txt`

**Purpose**
- Defines a focused CMake test project to validate that `qt_wrap_cpp` can be called multiple times for the same target across different directory scopes (root + subdirectory).

**Important symbols / configuration**
- `find_package(Qt6Core REQUIRED)`: pulls in Qt Core CMake package.
- `add_executable(example main.cpp)`: creates test target.
- `target_link_libraries(example PRIVATE Qt::Core)`: links Qt Core.
- `add_subdirectory(subdir)`: introduces another scope where a second `qt_wrap_cpp` call is expected.
- `qt_wrap_cpp(generated_files TARGET example main.cpp)`: wraps `main.cpp` for MOC generation while targeting `example`.

**Dependencies**
- CMake `>= 3.22`.
- Qt6 Core package and its CMake functions/macros (`qt_wrap_cpp`).

**Integration role**
- Part of Qt’s `tests/auto/cmake` suite; specifically exercises CMake API behavior for MOC wrapping when the same target is touched from multiple directory scopes.

**Risks / edge cases**
- Directory-scope variable behavior (`generated_files`) can be misleading if consumers expect cross-scope visibility.
- Potential duplicate/ordering issues in generated MOC sources when multiple `qt_wrap_cpp` calls reference the same target.
- Regression risk if Qt CMake internals change target property aggregation across subdirectories.

**Study notes**
- Correlate with `subdir/CMakeLists.txt` to confirm second `qt_wrap_cpp` call shape.
- Check whether this test is validating “no error” only or also validating generated-source correctness.

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_multiple_calls/main.cpp`

**Purpose**
- Minimal runtime source that forces MOC processing in the top-level scope while also instantiating QObject-based types from subdirectory headers.

**Important symbols / configuration**
- `class MyObject3 : public QObject { Q_OBJECT ... };`: local QObject type requiring MOC.
- Includes:
  - `"subdir/myobject1.h"`
  - `"subdir/myobject2.h"`
- `#include "main.moc"`: explicit inclusion of MOC output for this translation unit.

**Dependencies**
- `QObject` from Qt Core.
- Subdir-defined classes (`MyObject1`, `MyObject2`) likely also QObject-derived and MOC-relevant.

**Integration role**
- Acts as the root TU for target `example`; complements subdir sources so the test covers multi-scope wrapping on one target.

**Risks / edge cases**
- If MOC generation is not correctly attached, `main.moc` include will fail at compile time.
- If subdir objects rely on separate MOC wrapping and that call fails, link/compile errors can expose cross-scope handling bugs.

**Study notes**
- Inspect `subdir/myobject1.h`, `subdir/myobject2.h`, and subdir CMake to verify how many QObject/Q_OBJECT units are expected.
- This file is intentionally behavior-light; value is build-system validation, not runtime logic.

