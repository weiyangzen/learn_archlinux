# Research: sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/testdata/qml_project/CMakeLists.txt.expected

Source group: `group-016631-e3bf5d54e9ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `CMakeLists.txt.expected`
**Purpose**
- Golden/expected CMake output for a Qt test fixture (`qt_cmake_create`) validating generation for a QML app project.

**Important symbols/configuration**
- `cmake_minimum_required(VERSION 3.16)`
- `project(qml_project LANGUAGES CXX)`
- `find_package(Qt6 REQUIRED COMPONENTS Gui Qml Quick Core)`
- `qt_standard_project_setup(REQUIRES 6.8)` (expects Qt 6.8+ feature baseline)
- `qt_add_executable(qml_project main.cpp)`
- `qt_add_qml_module(qml_project URI qml_project QML_FILES TestComponent.qml main.qml)`
- `set_property(... RUNTIME_OUTPUT_NAME "qml_projectapp")`
- `target_link_libraries(... Qt::Gui Qt::Qml Qt::Quick Qt::Core)`

**Dependencies**
- CMake + Qt6 CMake API/macros.
- QML files are embedded/packaged via `qt_add_qml_module`.

**Integration role**
- Test oracle for generated build script correctness (module URI, linked components, executable target shape, output naming).

**Risks**
- Tight coupling to exact generated formatting/content can make tests brittle when generator behavior evolves.
- `REQUIRES 6.8` may fail under older Qt environments used in CI/dev setups.

**Study notes**
- The `qrc:/qt/qml/qml_project/main.qml` load path in `main.cpp` aligns with the `URI qml_project` module packaging convention.

---

## `TestComponent.qml`
**Purpose**
- Minimal custom QML type used to ensure extra QML files are included in module generation.

**Important symbols/configuration**
- `import QtQuick`
- Root `Item {}`

**Dependencies**
- `QtQuick` module only.

**Integration role**
- Referenced by `main.qml` as `TestComponent {}` to validate module type discovery/availability.

**Risks**
- Functionally empty; won’t catch behavioral/runtime issues beyond type resolution.

**Study notes**
- Good as a smoke-test artifact for packaging, not for UI logic validation.

---

## `main.cpp`
**Purpose**
- Standard Qt Quick app bootstrap for loading QML from compiled resources/module path.

**Important symbols/configuration**
- `QGuiApplication app(argc, argv);`
- `QQmlApplicationEngine engine;`
- Load URL: `qrc:/qt/qml/qml_project/main.qml`
- `objectCreated` connection exits with `-1` if root object creation fails.
- `Qt::QueuedConnection` used for deferred failure handling.

**Dependencies**
- Qt Core/Gui/Qml/Quick runtime.
- QML resource availability matching module packaging.

**Integration role**
- Runtime entry point proving generated CMake + QML module setup produces a launchable app.

**Risks**
- Hardcoded QRC path is sensitive to URI/resource layout changes.
- Failure handling only checks root object creation for that URL; deeper QML runtime issues may appear after startup.

**Study notes**
- This is a canonical Qt template pattern used in many generated Qt Quick projects.

---

## `main.qml`
**Purpose**
- Primary QML UI document for smoke testing app startup and component wiring.

**Important symbols/configuration**
- Imports: `QtQuick`, `QtQuick.Window`
- `Window { width: 640; height: 480; visible: true; title: "Hello World" }`
- Centered `Text` message.
- Instantiates `TestComponent {}`.

**Dependencies**
- Built-in Qt Quick/Window types.
- Local module type `TestComponent` resolved from packaged QML module.

**Integration role**
- Confirms module import/type registration and that app displays a basic window when loaded by `main.cpp`.

**Risks**
- No explicit `import qml_project`; relies on engine/module context behavior from packaging.
- UI-only smoke content; limited coverage of interaction/state paths.

**Study notes**
- Presence of `TestComponent` is key for validating multi-file QML module handling in the generator test.

