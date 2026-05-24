# Research: sources/desktop/qtbase/examples/dbus/remotecontrolledcar/remotecontrolledcar.pro

Source group: `group-013503-18d90df659c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/dbus/remotecontrolledcar/CMakeLists.txt`

- **Purpose**
  - Top-level CMake entry for the `remotecontrolledcar` Qt example.
  - Defines project metadata and composes the example from two subprojects: `car` and `controller`.

- **Important symbols / configuration**
  - `cmake_minimum_required(VERSION 3.16)`: sets minimum CMake version.
  - `project(remotecontrolledcar LANGUAGES CXX)`: C++-only project declaration.
  - `find_package(Qt6 REQUIRED COMPONENTS Core DBus Gui Widgets)`: hard requirement on these Qt6 modules.
  - `qt_standard_project_setup()`: applies Qt’s standard CMake defaults/conventions.
  - `add_subdirectory(car)` / `add_subdirectory(controller)`: delegates real build logic to child dirs.

- **Dependencies**
  - Build system: CMake 3.16+.
  - Framework: Qt6 `Core`, `DBus`, `Gui`, `Widgets`.
  - Structural dependency on sibling build scripts under `car/` and `controller/`.

- **Integration role**
  - Acts as the aggregation layer wiring both producer/consumer sides of the DBus example into one build tree.
  - Provides a canonical CMake path for modern Qt builds.

- **Risks / caveats**
  - Fails configure early if any listed Qt component is missing.
  - Assumes subdirectories exist and are valid CMake projects.
  - `qt_standard_project_setup()` behavior can vary with Qt version/toolchain defaults, affecting flags or install behavior.

- **Study notes**
  - Compare with child `car`/`controller` CMake files to see DBus interface ownership and executable targets.
  - Useful reference for migrating from qmake-style `subdirs` to CMake aggregation.

---

## `sources/desktop/qtbase/examples/dbus/remotecontrolledcar/remotecontrolledcar.pro`

- **Purpose**
  - Legacy qmake top-level project file for the same example layout.

- **Important symbols / configuration**
  - `TEMPLATE = subdirs`: declares a meta-project that builds child projects.
  - `SUBDIRS = car \ controller`: ordered child project list.

- **Dependencies**
  - qmake-based Qt build flow.
  - Expects `car` and `controller` subprojects to provide their own `.pro` definitions.

- **Integration role**
  - qmake equivalent of the CMake aggregator; keeps legacy and modern build systems aligned for the same example structure.

- **Risks / caveats**
  - Build order and inter-target assumptions are implicit unless refined in child `.pro` files.
  - Dual build-system maintenance (CMake + qmake) can drift if updates are applied unevenly.

- **Study notes**
  - Cross-check feature parity against `CMakeLists.txt`; discrepancies indicate migration gaps.
  - If auditing deprecation readiness, this file marks qmake compatibility scope only (no direct module list here).

