# Research: sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_mixed_files/CMakeLists.txt

Source group: `group-015033-1474f0b01187`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_mixed_files/CMakeLists.txt`
- **Purpose:** Defines a Qt CMake test project validating `qt_wrap_cpp` with a mixed input list (headers + `.cpp` in one invocation).
- **Important symbols/configuration:**
  - `find_package(Qt6Core REQUIRED)` and `target_link_libraries(example PRIVATE Qt::Core)` establish Qt Core dependency.
  - `qt_wrap_cpp(generated_files TARGET example myobject1.h myobject2.h main.cpp)` is the key test line.
  - `target_sources(example PRIVATE ${generated_files})` injects generated moc sources into the target.
- **Dependencies:** CMake `>=3.22`, Qt6 Core, Qt-provided `qt_wrap_cpp`.
- **Integration role:** Acts as a regression/behavior test for Qt’s CMake API handling mixed moc inputs and target-aware codegen.
- **Risks:** If moc handling for source files changes, `main.cpp` processing or generated file wiring can break; ordering/duplication issues are possible when combining manual moc include patterns with generated sources.
- **Study notes:** Compare this with pure-header and pure-source `qt_wrap_cpp` tests to understand expected generator behavior boundaries.

### `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_mixed_files/main.cpp`
- **Purpose:** Minimal executable entry that instantiates three `QObject`-derived types, including one defined inline in this `.cpp`.
- **Important symbols/configuration:**
  - `class MyObject3 : public QObject { Q_OBJECT ... };` requires moc for this translation unit.
  - `#include "main.moc"` enables inline class moc integration in source.
- **Dependencies:** `QObject`, local headers `myobject1.h`, `myobject2.h`, moc-generated `main.moc`.
- **Integration role:** Verifies that `qt_wrap_cpp` can process a `.cpp` containing `Q_OBJECT` in the same mixed call used for headers.
- **Risks:** Double-moc generation risk if both automoc-like paths and explicit wrapping coexist; missing `main.moc` include would fail build/link for meta-object symbols.
- **Study notes:** This file is the “mixed-files” proof point; without `MyObject3`, the test would only validate header moc flow.

### `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_mixed_files/myobject1.cpp`
- **Purpose:** Implements `MyObject1` constructor.
- **Important symbols/configuration:** `MyObject1::MyObject1(QObject *parent) : QObject(parent) {}`.
- **Dependencies:** `myobject1.h`, Qt `QObject` base behavior.
- **Integration role:** Concrete source tied to moc-enabled header (`Q_OBJECT` in `myobject1.h`).
- **Risks:** Low; mostly a compile/link presence check.
- **Study notes:** Typical QObject constructor forwarding pattern; useful as baseline for moc-generated meta-object linkage.

### `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_mixed_files/myobject1.h`
- **Purpose:** Declares a QObject subclass used to exercise header-based moc generation.
- **Important symbols/configuration:** `Q_OBJECT`, `explicit MyObject1(QObject *parent = nullptr);`.
- **Dependencies:** `<QObject>`.
- **Integration role:** One of the header inputs to `qt_wrap_cpp`; should produce generated moc source.
- **Risks:** If moc not run, unresolved vtable/meta-object symbols appear at link time.
- **Study notes:** Minimal canonical moc header case; contrasts with `main.cpp` source-local moc case.

### `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_mixed_files/myobject2.cpp`
- **Purpose:** Implements `MyObject2` constructor.
- **Important symbols/configuration:** `MyObject2::MyObject2(QObject *parent) : QObject(parent) {}`.
- **Dependencies:** `myobject2.h`, Qt `QObject`.
- **Integration role:** Second concrete class confirming multi-file moc generation in same wrapping call.
- **Risks:** Low standalone risk; mainly contributes to multi-input coverage.
- **Study notes:** Mirrors `myobject1.cpp` to ensure test signal is about build-system behavior, not class complexity.

### `sources/desktop/qtbase/tests/auto/cmake/test_wrap_cpp_mixed_files/myobject2.h`
- **Purpose:** Declares second QObject subclass for header moc processing.
- **Important symbols/configuration:** `Q_OBJECT`, `explicit MyObject2(QObject *parent = nullptr);`.
- **Dependencies:** `<QObject>`.
- **Integration role:** Additional header in mixed `qt_wrap_cpp` call; helps validate multiple headers plus source together.
- **Risks:** Same moc/link risk profile as `myobject1.h` if generation pipeline regresses.
- **Study notes:** Paired with `myobject1.h` to test scale from single to multiple header entries in one wrapper call.

