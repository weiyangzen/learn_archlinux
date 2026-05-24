# Research: sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_moc/CMakeLists.txt

Source group: `group-015034-05f645607769`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_moc/CMakeLists.txt`

**Purpose**
- Defines a Qt/CMake autotest project that validates `qt_wrap_cpp()` behavior for a `.cpp` file containing `Q_OBJECT` and an in-source `#include "main.moc"` pattern.

**Important symbols/configuration**
- `find_package(Qt6Core REQUIRED)`: ensures Qt Core package and CMake API are available.
- `add_executable(example main.cpp)`: test target under analysis.
- `qt_wrap_cpp(moc_files main.cpp TARGET example)`: requests MOC generation for `main.cpp`, scoped to `example`.
- Guard condition:
  - `if(NOT moc_files MATCHES "main\\.moc$") ... FATAL_ERROR`
  - Asserts the generated moc output list ends with `main.moc` (expected naming/content contract for this test).

**Dependencies**
- CMake >= 3.16.
- Qt6 Core CMake package (`Qt::Core` + Qt CMake helper commands).
- Source file `main.cpp`.

**Integration role**
- Part of QtBase CMake auto-tests; acts as a regression/contract check for `qt_wrap_cpp` output semantics in this specific usage pattern.

**Risks**
- Regex check is intentionally strict; if Qt/CMake changes output naming/path formatting, test may fail even if behavior is otherwise acceptable.
- Reliance on `qt_wrap_cpp` (legacy-style API) can be sensitive to policy/tooling shifts across Qt versions.

**Study notes**
- This is a behavior assertion test, not runtime functionality.
- Key verification axis: generated moc file list content (`moc_files`), not executable output.

---

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_moc/main.cpp`

**Purpose**
- Minimal QObject-bearing translation unit used to trigger MOC generation from a `.cpp` file and include generated code directly (`main.moc`).

**Important symbols/configuration**
- `class MyObject2 : public QObject { Q_OBJECT ... };`
  - `Q_OBJECT` macro is the trigger requiring MOC.
- `#include "main.moc"`
  - Expected generated include target that the CMake test validates.
- `int main() { return 0; }`
  - No runtime logic; build-time mechanics are the test focus.

**Dependencies**
- `<QObject>` from Qt Core.
- Generated file `main.moc` (produced via `qt_wrap_cpp` in CMake).

**Integration role**
- Serves as fixture input for the CMake test to confirm proper MOC wrapping and include naming for source-file-based QObject definitions.

**Risks**
- If MOC generation is not wired correctly, compile breaks at `#include "main.moc"`.
- Any change to expected include naming convention would require test updates.

**Study notes**
- Demonstrates the classic “include moc at end of cpp” pattern.
- Helpful reference for diagnosing CMake/Qt MOC integration issues in non-header QObject cases.

