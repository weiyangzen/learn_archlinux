# Research: sources/desktop/qtbase/examples/corelib/bindableproperties/bindableproperties.pro

Source group: `group-013429-10419341e1bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/corelib/bindableproperties/CMakeLists.txt`

### Purpose
Top-level CMake entry for the `bindableproperties` Qt6 example suite. It defines the example project, pulls in sub-examples, and configures installation/deployment for runnable targets.

### Important symbols / configuration
- `cmake_minimum_required(VERSION 3.16)`: baseline CMake version.
- `project(bindableproperties LANGUAGES CXX)`: C++-only project scope.
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`: hard dependency on Qt6 Core/Gui/Widgets.
- `qt_standard_project_setup()`: applies Qt-recommended default CMake setup.
- `add_subdirectory(shared|subscription|bindablesubscription)`: composes example from three child dirs.
- `install(TARGETS subscription bindablesubscription ...)`: installs only two app targets.
- `qt_generate_deploy_app_script(...)` + `install(SCRIPT ...)`: generates and installs deploy scripts per app target; `NO_UNSUPPORTED_PLATFORM_ERROR` avoids failing on unsupported deployment platforms.

### Dependencies
- External: CMake 3.16+, Qt6 Core/Gui/Widgets modules.
- Internal: subdirectories must define `subscription` and `bindablesubscription` targets; `shared` likely provides shared code consumed by those apps.

### Integration role
Acts as orchestration layer for build/install/deploy of example executables. It is the point where subprojects are aggregated and where packaging behavior is standardized.

### Risks / gotchas
- Both deploy script generations reuse variable name `deploy_script`; safe here because each is installed immediately, but easy to break if refactored.
- If subdirectory target names change, `install(TARGETS ...)` and deploy generation will fail.
- `shared` is built but not directly installed here; install completeness depends on downstream linkage/runtime layout.

### Study notes
- Compare each subdirectory’s `CMakeLists.txt` to trace how bindable-property logic is split between shared library/code and app frontends.
- Review generated deploy scripts behavior per platform (especially with `NO_UNSUPPORTED_PLATFORM_ERROR`).

---

## `sources/desktop/qtbase/examples/corelib/bindableproperties/bindableproperties.pro`

### Purpose
Legacy qmake aggregator project for the same example family.

### Important symbols / configuration
- `TEMPLATE = subdirs`: meta-project that builds child projects.
- `SUBDIRS = bindablesubscription subscription`: only these two subprojects are listed.

### Dependencies
- qmake build system (legacy path), with subproject `.pro` files expected under listed directories.

### Integration role
Provides qmake-era build entrypoint parallel to CMake-based setup.

### Risks / gotchas
- Divergence from CMake: `shared` is present in CMake but absent from `SUBDIRS`. This may be intentional (indirect inclusion) or stale config drift.
- No explicit install/deploy behavior here, unlike CMake file; packaging parity may differ by build system.

### Study notes
- Check whether `shared` is pulled transitively by the listed qmake subprojects.
- Validate whether qmake and CMake build graphs are functionally equivalent or if qmake config is partially outdated.

