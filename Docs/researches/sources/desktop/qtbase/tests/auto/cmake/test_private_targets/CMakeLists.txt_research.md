# Research: sources/desktop/qtbase/tests/auto/cmake/test_private_targets/CMakeLists.txt

Source group: `group-014977-dd84557f8f20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_private_targets/CMakeLists.txt`

- **Purpose**
  - Minimal CMake-level regression test ensuring Qt private CMake package/targets are discoverable and linkable.
- **Important symbols/configuration**
  - `cmake_minimum_required(VERSION 3.16)`
  - `project(test_private_targets)`
  - `find_package(Qt6GuiPrivate REQUIRED)` (hard requirement for private GUI package)
  - `add_executable(testapp main.cpp)`
  - `target_link_libraries(testapp Qt::GuiPrivate)` (links private target, not public `Qt::Gui`)
- **Dependencies**
  - CMake 3.16+
  - Qt build/install that exports `Qt6GuiPrivate` package and `Qt::GuiPrivate` target.
- **Integration role**
  - Acts as an auto-test fixture under Qt’s CMake tests to validate private target export/consumption behavior.
- **Risks**
  - Tied to private-package export internals; can fail if private target naming/export rules change.
  - Environment must include private development artifacts, not just public Qt modules.
- **Study notes**
  - This file is intentionally small: most behavioral validation is delegated to `main.cpp` runtime return code.

---

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_private_targets/main.cpp`

- **Purpose**
  - Runtime sanity check that private Qt headers/classes are usable when linked through `Qt::GuiPrivate`.
- **Important symbols/configuration**
  - Includes private headers via two include styles:
    - `<private/qwindow_p.h>`, `<private/qobject_p.h>`
    - `<QtGui/private/qwindow_p.h>`, `<QtCore/private/qobject_p.h>`
  - `QGuiApplication app(argc, argv);`
  - `QWindow window;`
  - `QWindowPrivate::get(&window)` and `QObjectPrivate::get(&window)` validate private accessor availability.
  - `objectPrivate->signalIndex("destroyed()", &mo)` return value is used as process exit code; comment indicates expected `0`.
- **Dependencies**
  - Public Qt GUI/Core types (`QGuiApplication`, `QWindow`) plus private internals (`QWindowPrivate`, `QObjectPrivate`).
- **Integration role**
  - Complements CMake test by proving compile/link/runtime access to private APIs, not just package discovery.
- **Risks**
  - Uses private API (`*_p.h`, `*Private::get`), which is explicitly unstable and version-sensitive.
  - GUI app startup may depend on runtime platform plugin setup in headless CI.
  - Behavioral assumption (`destroyed()` signal index expected `0`) is implementation-coupled.
- **Study notes**
  - Duplicate include styles likely verify both unqualified `private/...` and module-qualified `QtX/private/...` header paths are usable in this test setup.


