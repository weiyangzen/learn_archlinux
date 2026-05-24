# Research: sources/desktop/qtbase/src/corelib/doc/snippets/cmake-macros/deployment.cmake

Source group: `group-014145-7c7203a3870a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/doc/snippets/cmake-macros/deployment.cmake`

### Purpose
Documentation snippet showing the Qt CMake deployment flow: build an app, generate a deploy script, and run it at install time.

### Important symbols / configuration
- `cmake_minimum_required(VERSION 3.16...3.22)`: bounded CMake range for snippet validity.
- `find_package(Qt6 REQUIRED COMPONENTS Core)` + `qt_standard_project_setup()`: baseline Qt project setup.
- `qt_add_executable(MyApp main.cpp)`: defines app target.
- `install(TARGETS MyApp BUNDLE ... RUNTIME ...)`: platform-aware install locations.
- `qt_generate_deploy_script(...)` with:
  - `TARGET MyApp`
  - `OUTPUT_SCRIPT deploy_script`
  - `CONTENT` invoking `qt_deploy_runtime_dependencies(EXECUTABLE $<TARGET_FILE:MyApp>)`
- `install(SCRIPT ${deploy_script})`: executes generated deployment logic during install.

### Dependencies
- Qt6 CMake API (`qt_*` macros/functions), especially deployment helpers.
- CMake generator expressions (`$<TARGET_FILE:...>`).
- Runtime dependency scanner behavior is platform/toolchain dependent.

### Integration role
Acts as a canonical example for docs/tutorial users on packaging runtime deps via generated install scripts rather than ad hoc post-build steps.

### Risks / caveats
- Version pin (`3.16...3.22`) may lag newer CMake behavior.
- `CONTENT` is embedded string CMake code; quoting/escaping errors are easy in real projects.
- Deploy behavior differs across OSes (bundle vs runtime layout), so copy-paste may need platform adjustments.

### Study notes
- This snippet demonstrates the preferred “install-time deployment” pattern.
- Key concept: deployment logic is generated from target metadata, then executed through `install(SCRIPT ...)`.

---

## FILE: `sources/desktop/qtbase/src/corelib/doc/snippets/cmake-macros/examples.cmake`

### Purpose
Large snippet collection covering Qt CMake macro usage patterns (MOC wrapping, resources, plugins, Android packaging/permissions, target finalization, AUTOGEN graph config).

### Important symbols / configuration
- `qt_wrap_cpp(...)` variants:
  - Source-list mutation style (`qt_wrap_cpp(SOURCES myapp.h ...)`)
  - Target-aware mode (`TARGET myapp`)
  - `OPTIONS` and generator-expression escaping (`$<COMMA>`, `$<ANGLE-R>`).
- Resource APIs:
  - `qt_add_resources(...)` (source list or target-attached)
  - `qt_add_big_resources(...)` + `SKIP_AUTORCC ON`
  - `qt_add_binary_resources(...)` + `add_dependencies(myapp resources)`
- MOC direct generation: `qt_generate_moc(main.cpp main.moc TARGET myapp)`.
- Plugin control: `qt_import_plugins(...)` with include/exclude and include/exclude by type.
- Executable lifecycle:
  - simple `qt_add_executable(...)`
  - deferred finalization via `MANUAL_FINALIZATION` + `qt_finalize_target(...)`
  - project-level `qt_finalize_project()`.
- Android:
  - `qt_android_generate_deployment_settings(myapp)`
  - `qt_android_add_apk_target(myapp)`
  - `qt_add_android_permission(...)` with attributes.
- AUTOGEN graph tuning:
  - global `CMAKE_AUTOGEN_BETTER_GRAPH_MULTI_CONFIG`
  - per-target `AUTOGEN_BETTER_GRAPH_MULTI_CONFIG`.

### Dependencies
- Qt6 CMake macro layer across Core/Gui/Sql/Android-related modules.
- CMake generator expressions and target property model.
- Platform-specific backend tools (notably Android deploy/APK tooling).

### Integration role
Reference bank for docs: demonstrates idiomatic and edge-case forms of Qt CMake APIs, especially around generated code/resources and deployment customization.

### Risks / caveats
- Snippets are independent examples; combining them directly can create conflicting assumptions.
- `qt_wrap_cpp` and manual MOC patterns can overlap/conflict with AUTOGEN if used incorrectly.
- Escaped generator-expression examples are easy to misread and misuse.
- Android permission snippets require API-level awareness (`minSdkVersion 31` example).
- Plugin include/exclude choices can accidentally remove required runtime plugins.

### Study notes
- Treat each `#! [...]` block as isolated documentation unit.
- Compare `qt_wrap_cpp` options vs `target_compile_definitions(...)` approach shown in `_2` vs `_3`.
- Resource APIs are tiered by scale and output artifact style (embedded, big, binary).

---

## FILE: `sources/desktop/qtbase/src/corelib/doc/snippets/cmake-macros/examples.cpp`

### Purpose
Companion C++ snippet for `qt_wrap_cpp_4`, showing manual inclusion of generated MOC output in implementation.

### Important symbols / configuration
- `class MyApp : public QObject` with `Q_OBJECT` macro (requires MOC).
- `#include "myapp.moc"` at file end to include generated meta-object code inline.
- Minimal QObject-derived class for demonstration.

### Dependencies
- Qt Core QObject system and MOC code generation.
- Build setup that ensures `myapp.moc` is generated (e.g., via `qt_wrap_cpp` snippet counterpart).

### Integration role
Provides the source-side half of the CMake example, illustrating how generated MOC artifacts are consumed in translation units.

### Risks / caveats
- Missing/incorrect MOC generation causes include failure for `myapp.moc`.
- Pattern is valid but can be confused with AUTOMOC workflows where explicit include may be unnecessary/different.

### Study notes
- This snippet intentionally aligns with `qt_wrap_cpp(myapp myapp.cpp)` usage in `examples.cmake`.
- Good reference for understanding legacy/manual MOC integration mechanics.

