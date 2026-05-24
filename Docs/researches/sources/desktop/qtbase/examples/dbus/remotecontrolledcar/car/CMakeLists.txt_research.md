# Research: sources/desktop/qtbase/examples/dbus/remotecontrolledcar/car/CMakeLists.txt

Source group: `group-013504-92142519f5dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/dbus/remotecontrolledcar/car/CMakeLists.txt`
- **Purpose:** CMake build/install definition for the `car` example app, including DBus adaptor code generation and deploy-script generation.
- **Important symbols/configuration:** `qt_add_dbus_adaptor(...)` generates adaptor sources from `../common/car.xml`; `qt_add_executable(car ...)`; bundle flags (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`); `qt_generate_deploy_app_script(...)`.
- **Dependencies:** Links `Qt6::Core`, `Qt6::DBus`, `Qt6::Gui`, `Qt6::Widgets`.
- **Integration role:** Produces the executable that hosts the `Car` object and exposes it over session DBus; install rules support running as an example/bundle.
- **Risks:** The intentionally empty `parent_class` argument is a subtle build detail; easy to break if “cleaned up” without understanding generator behavior.
- **Study notes:** Compare with `car.pro` to understand Qt’s parallel support for CMake and qmake in examples.

## `sources/desktop/qtbase/examples/dbus/remotecontrolledcar/car/car.cpp`
- **Purpose:** Implements `Car` rendering and movement simulation in a `QGraphicsScene`.
- **Important symbols/configuration:** `startTimer(1000/33)` (~33 FPS); `accelerate/decelerate` clamp speed to `[-10, 10]`; steering clamp `[-30, 30]`; `timerEvent` applies rotation + forward translation.
- **Dependencies:** `QGraphicsObject` APIs (`setTransform`, `scene()`, `views()`), `QPainter`, Qt angle conversion helpers, `std::cos`.
- **Integration role:** Provides the slot methods expected to be invoked remotely (through generated DBus adaptor attached in `main.cpp`).
- **Risks:** Wraparound logic likely has a typo: in the final `while (dy > ...)` branch, decrement uses `viewRect.width()` instead of `viewRect.height()`. Also movement math is labeled “rough estimate,” so physics are intentionally approximate.
- **Study notes:** Paint geometry is hardcoded local coordinates; useful for learning `QGraphicsItem` transform composition order.

## `sources/desktop/qtbase/examples/dbus/remotecontrolledcar/car/car.h`
- **Purpose:** Declares the `Car` graphics object and its control surface.
- **Important symbols/configuration:** `Q_OBJECT`; public slots `accelerate`, `decelerate`, `turnLeft`, `turnRight`; state members `color`, `wheelsAngle`, `speed`.
- **Dependencies:** Inherits `QGraphicsObject`; uses `QBrush`, `QPainter`-related override signatures.
- **Integration role:** Slot API is the command interface that DBus adaptor exposes to external controller clients.
- **Risks:** No explicit bounds checking outside slot methods; safety depends on all state changes flowing through those slots/timer path.
- **Study notes:** Minimal, clean example of using Qt slots as remote-control hooks.

## `sources/desktop/qtbase/examples/dbus/remotecontrolledcar/car/car.pro`
- **Purpose:** qmake project file for the same example.
- **Important symbols/configuration:** `QT += dbus widgets`; `DBUS_ADAPTORS += ../common/car.xml`; `CONFIG += no_batch` with `QTBUG-96513` workaround note; install target path under Qt examples.
- **Dependencies:** Qt DBus + Widgets modules; qmake DBus adaptor generation pipeline.
- **Integration role:** Legacy/compat build path mirroring CMake setup.
- **Risks:** Build behavior divergence between qmake and CMake can occur if only one file gets updated.
- **Study notes:** Useful for tracing historical Qt build-system migration patterns.

## `sources/desktop/qtbase/examples/dbus/remotecontrolledcar/car/main.cpp`
- **Purpose:** App entry point: creates scene/view, instantiates `Car`, attaches DBus adaptor, registers DBus object/service.
- **Important symbols/configuration:** `CarInterfaceAdaptor` (generated from XML); `QDBusConnection::sessionBus()`; object path `"/Car"`; service name `"org.example.CarExample"`.
- **Dependencies:** `QApplication`, `QGraphicsScene/View`, Qt DBus connection APIs, generated `car_adaptor.h`.
- **Integration role:** Bridges GUI object lifecycle with DBus exposure, making local slots remotely callable.
- **Risks:** DBus registration return values are not checked; failures (service collision, bus unavailable) are silent.
- **Study notes:** This file is the key integration seam between generated DBus layer and runtime UI object.

