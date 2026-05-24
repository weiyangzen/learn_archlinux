# Research: sources/desktop/qtbase/src/tools/qtwaylandscanner/Qt6WaylandCompositorMacros.cmake

Source group: `group-014735-d89ac1f5458d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/tools/qtwaylandscanner/CMakeLists.txt`

- **Purpose**: Defines the `qtwaylandscanner` host tool target and exports companion CMake macro files used by downstream Qt Wayland consumers.
- **Important symbols/config**:
  - `qt_get_tool_target_name(target_name qtwaylandscanner)`
  - `qt_internal_add_tool(...)` with `TOOLS_TARGET WaylandScanner` (special routing)
  - `EXTRA_CMAKE_FILES` / `EXTRA_CMAKE_INCLUDES` for `Qt6WaylandClientMacros.cmake` and `Qt6WaylandCompositorMacros.cmake`
  - `qt_internal_return_unless_building_tools()` gates build to tool-enabled configurations.
  - `qt_record_extra_package_dependency(qtwaylandscanner WaylandScanner "")` forces package-level dependency recording.
- **Dependencies**:
  - Qt internal build helpers/macros.
  - External `WaylandScanner` package (non-Qt scanner package expectation).
- **Integration role**:
  - Connects the executable tool and macro-distribution layer so `find_package(...)` users get both the binary target and generation macros.
- **Risks**:
  - Hidden coupling to `WaylandScanner` package naming/availability.
  - “special case/abuse” comment indicates non-obvious build-system behavior that can break in refactors.
- **Study notes**:
  - Track how `TOOLS_TARGET WaylandScanner` propagates into installed package metadata.
  - Verify host-build expectations for cross-compilation scenarios.

---

## `sources/desktop/qtbase/src/tools/qtwaylandscanner/Qt6WaylandClientMacros.cmake`

- **Purpose**: Provides `qt6_generate_wayland_protocol_client_sources(...)` to generate both Wayland C stubs and Qt C++ wrappers for client-side protocols.
- **Important symbols/config**:
  - Args: `NO_INCLUDE_CORE_ONLY`, `PRIVATE_CODE`, `PUBLIC_CODE`, `FILES`, `__QT_INTERNAL_WAYLAND_INCLUDE_DIR`.
  - Hard checks for `Wayland::Scanner` and `Qt6::qtwaylandscanner` targets.
  - Policy `QTP0006`: controls default between `public-code` vs `private-code` if caller omits explicit choice.
  - Per protocol file outputs:
    - `wayland-<name>-client-protocol.h`
    - `wayland-<name>-protocol.c`
    - `qwayland-<name>.h`
    - `qwayland-<name>.cpp`
  - Adds generated outputs via `target_sources(...)`; marks `SKIP_UNITY_BUILD_INCLUSION ON`.
- **Dependencies**:
  - External Wayland scanner executable target.
  - Qt’s `qtwaylandscanner` executable target.
  - Target properties `_qt_module_interface_name`, `_qt_module_has_headers`.
- **Integration role**:
  - Acts as the build-time glue from XML protocol specs to compilable artifacts consumed by Qt Wayland client modules/app targets.
- **Risks**:
  - Policy-driven fallback can silently change generated ABI/API style across Qt versions/config.
  - Output naming collisions possible if duplicate protocol basenames land in same binary dir.
  - `--add-include` is string-injected; malformed include values can break generated compile units.
- **Study notes**:
  - Compare outputs for `PUBLIC_CODE` vs `PRIVATE_CODE` to understand behavioral/API differences.
  - Confirm include-dir resolution path for module vs non-module targets.

---

## `sources/desktop/qtbase/src/tools/qtwaylandscanner/Qt6WaylandCompositorMacros.cmake`

- **Purpose**: Provides `qt6_generate_wayland_protocol_server_sources(...)` for compositor/server-side protocol code generation.
- **Important symbols/config**:
  - Args: `PUBLIC_CODE`, `PRIVATE_CODE`, `FILES`, `__QT_INTERNAL_WAYLAND_INCLUDE_DIR`.
  - Same strict target checks as client macro.
  - `QTP0006` policy fallback logic mirrors client side.
  - Per protocol file outputs:
    - `wayland-<name>-server-protocol.h`
    - `wayland-<name>-protocol.c`
    - `qwayland-server-<name>.h`
    - `qwayland-server-<name>.cpp`
  - Uses `Wayland::Scanner --include-core-only` for server header/code generation.
- **Dependencies**:
  - `Wayland::Scanner`, `Qt6::qtwaylandscanner`, and target metadata properties for include path inference.
- **Integration role**:
  - Server-side counterpart of client macros; wires generated protocol bindings into compositor targets.
- **Risks**:
  - No `SKIP_UNITY_BUILD_INCLUSION` call here (unlike client macro), so unity-build interactions may differ.
  - Shared output `.c` filename pattern (`wayland-<name>-protocol.c`) can collide with client generation if same dir/target layout is unusual.
- **Study notes**:
  - Audit whether missing unity-build exclusion is intentional.
  - Validate mixed client+server generation in single target/binary directory layouts.

---

## `sources/desktop/qtbase/src/tools/qtwaylandscanner/qtwaylandscanner.cpp`

- **Purpose**: Implements the `qtwaylandscanner` CLI that parses Wayland XML protocol files and emits Qt-flavored C++ headers/sources plus bridge code around wayland-scanner outputs.
- **Important symbols/config**:
  - Core class: `Scanner` with modes `ClientHeader`, `ServerHeader`, `ClientCode`, `ServerCode`.
  - CLI parsing:
    - Positional: `mode specfile [headerPath] [prefix]` (legacy)
    - Flags: `--header-path=`, `--prefix=`, `--build-macro=`, `--add-include=`
  - XML model structs:
    - `WaylandInterface`, `WaylandEvent`, `WaylandArgument`, `WaylandEnum`, `WaylandEnumEntry`.
  - Type mapping helpers:
    - `waylandToCType(...)`, `waylandToQtType(...)`, `newIdArgument(...)`.
  - Filtering/customization:
    - `stripInterfaceName(...)`, `ignoreInterface(...)` (`wl_display`, and server-side `wl_registry`).
  - Codegen emits:
    - Export macro logic (`Q_WAYLAND_*_<PROTOCOL>_EXPORT`) with `--build-macro` import/export selection.
    - Client wrappers (`QtWayland::...`) and server wrappers (`QtWaylandServer::...`) with listener/dispatch scaffolding.
- **Dependencies**:
  - QtCore (`QCoreApplication`, `QFile`, `QFileInfo`, `QXmlStreamReader`, `QByteArray`, `QString`, etc.).
  - Wayland C API symbols referenced in generated code (`wl_resource_*`, `wl_proxy_*`, `wl_global_*`, listener structs).
- **Integration role**:
  - Sits between protocol XML and final Qt-consumable wrapper layer; complements external `wayland-scanner` by generating Qt-specific OO wrappers and signatures.
- **Risks**:
  - String-based code generation is brittle; escaping/format issues are easy to introduce.
  - Preprocessor protocol macro uses uppercase protocol name without `-` normalization (comment acknowledges mismatch risk).
  - Limited argument parsing strictness: unknown options fail hard; mixed legacy/new args could be error-prone.
  - Generated code behavior depends on protocol correctness; XML schema assumptions are implicit.
- **Study notes**:
  - Focus on `printEvent`, `printEventHandlerSignature`, and per-mode `if (m_option == ...)` blocks to understand emitted API shapes.
  - Trace `new_id` handling carefully; client/server branches differ for interface/version argument emission.
  - Compare generated output against upstream `wayland-scanner` for compatibility edge cases.

