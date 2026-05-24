# Research: sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_moc_target/CMakeLists.txt

Source group: `group-015037-8522bed60b1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_moc_target/CMakeLists.txt`

**Purpose**
- Minimal CMake test project validating `qt_wrap_cpp()` behavior when given an existing target (`example`) and a mix of `.cpp` and header inputs that require MOC generation.

**Important symbols / configuration**
- `find_package(Qt6Core REQUIRED)`: ensures Qt Core CMake API and target are available.
- `add_executable(example ...)`: defines compilation unit with `main.cpp` and `myobject1.cpp`.
- `target_link_libraries(example PRIVATE Qt::Core)`: links QObject/QMetaObject runtime pieces.
- `qt_wrap_cpp(example main.cpp myobject1.h)`: explicit MOC wrapping for:
  - `main.cpp` (contains class with `Q_OBJECT` + `#include "main.moc"`)
  - `myobject1.h` (declares `Q_OBJECT` class)

**Dependencies**
- CMake >= 3.16.
- Qt6 Core package and its CMake functions/macros.
- Source files with QObject subclasses using `Q_OBJECT`.

**Integration role**
- Acts as an auto-test fixture under QtBase CMake tests, specifically probing manual wrap flow rather than relying solely on `AUTOMOC`.

**Risks / edge cases**
- Potential duplication/conflict if `AUTOMOC` is also enabled externally.
- Wrapping `.cpp` and also including `"main.moc"` relies on expected Qt MOC conventions; misconfiguration can cause missing/duplicate moc object symbols.

**Study notes**
- Compare with neighboring tests using `AUTOMOC` to understand expected distinction.
- Useful reference for projects needing explicit MOC control per target/file.

---

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_moc_target/main.cpp`

**Purpose**
- Provides a QObject subclass defined in a `.cpp` file (`MyObject2`) to verify moc generation from implementation files via `qt_wrap_cpp`.

**Important symbols / configuration**
- `class MyObject2 : public QObject { Q_OBJECT ... };`
- `#include "main.moc"` at file end, required for in-source QObject class moc inclusion pattern.
- `main()` instantiates `MyObject1` and `MyObject2` to ensure both translation/moc paths are exercised.

**Dependencies**
- `<QObject>` from QtCore.
- Local `"myobject1.h"` declaration.

**Integration role**
- One of two code paths in the test:
  - header-based QObject (`MyObject1`)
  - cpp-local QObject (`MyObject2`)
- Ensures build succeeds when moc output for `main.cpp` is generated and compiled correctly.

**Risks / edge cases**
- Removing `#include "main.moc"` can break build for cpp-local `Q_OBJECT`.
- If moc is not invoked for `main.cpp`, linker/compile errors around meta-object symbols are expected.

**Study notes**
- Demonstrates classic single-file QObject declaration pattern in tests.
- Useful for diagnosing moc issues specific to `.cpp`-declared QObject classes.

---

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_moc_target/myobject1.cpp`

**Purpose**
- Implements `MyObject1` constructor, giving a normal out-of-line QObject subclass implementation.

**Important symbols / configuration**
- `MyObject1::MyObject1(QObject *parent) : QObject(parent) {}`

**Dependencies**
- `"myobject1.h"` for class declaration.
- QObject base constructor from QtCore.

**Integration role**
- Companion implementation for header-defined `Q_OBJECT` class; ensures header moc output has a concrete class implementation to link with.

**Risks / edge cases**
- Low complexity; primary failure mode is mismatch with header signature or missing moc for `myobject1.h`.

**Study notes**
- Intentionally minimal; most test value is in build-system/moc wiring, not runtime behavior.

---

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_moc_target/myobject1.h`

**Purpose**
- Declares a standard QObject-derived class (`MyObject1`) with `Q_OBJECT`, used to validate moc generation from header input.

**Important symbols / configuration**
- `class MyObject1 : public QObject`
- `Q_OBJECT` macro triggers meta-object code requirement.
- Constructor with optional `QObject *parent = nullptr`.

**Dependencies**
- `#include <QObject>`
- Include guard via `#pragma once`.

**Integration role**
- Header-side moc test case paired with `qt_wrap_cpp(... myobject1.h)`.
- Provides contrast with `main.cpp`’s cpp-local QObject.

**Risks / edge cases**
- Any change removing `Q_OBJECT` weakens test coverage for moc header path.
- If class adds signals/slots later, moc correctness becomes more observable.

**Study notes**
- Canonical minimal QObject declaration; useful baseline when isolating CMake+moc regressions.

