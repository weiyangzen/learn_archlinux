# Research: sources/desktop/kwin/src/wayland/tools/qtwaylandscanner.cpp

Source group: `group-011459-e11380f9256f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/wayland/tools/.clang-format`
- **Purpose:** Prevent automatic reformatting in this directory.
- **Important configuration:** `DisableFormat: true`, `SortIncludes: false`.
- **Integration role:** Protects a vendored/forked code-generator source where formatting churn would hurt patch portability against upstream Qt.
- **Risks:** Tooling that expects normal clang-format behavior may silently skip this subtree.
- **Study notes:** Treat formatting diffs here as intentional/manual, not style violations.

### `sources/desktop/kwin/src/wayland/tools/CMakeLists.txt`
- **Purpose:** Build and expose `qtwaylandscanner_kde`, including cross-compilation-safe paths, and provide helper function `ecm_add_qtwayland_server_protocol_kde(...)`.
- **Important symbols/configuration:**
  - Standalone mode bootstrap when this dir is root (`cmake_minimum_required`, `project`, `CMAKE_CXX_STANDARD 20`, `find_package(Qt6 Core)`, `find_package(ECM ...)`).
  - Cross-build modes:
    - Use prebuilt host scanner via `QTWAYLANDSCANNER_KDE_EXECUTABLE`.
    - Or build native scanner with `ExternalProject_Add(native_qtwaylandscanner_kde)` using `KF6_HOST_TOOLING`/`NATIVE_PREFIX`.
  - Host build path compiles local `qtwaylandscanner.cpp`.
  - Custom function `ecm_add_qtwayland_server_protocol_kde` wraps `ecm_add_wayland_server_protocol` and adds custom commands that generate:
    - `qwayland-server-<basename>.h`
    - `qwayland-server-<basename>.cpp`
- **Dependencies:** Qt6 Core, ECM, WaylandScanner, `ecm_add_wayland_server_protocol`, CMake ExternalProject module.
- **Integration role:** Bridges Wayland XML protocol definitions into generated Qt/KWin server bindings, while keeping host-tool generation workable during target cross-builds.
- **Risks:**
  - Cross-compile setup is brittle if `KF6_HOST_TOOLING`/`NATIVE_PREFIX` is wrong.
  - Generated output uses shell redirection (`>`) in custom command; portability depends on generator/shell behavior.
- **Study notes:** This file is the build-time contract for all scanner-generated server protocol sources in this subtree.

### `sources/desktop/kwin/src/wayland/tools/README.md`
- **Purpose:** Documents why this scanner exists as a temporary fork.
- **Key statements:**
  - Upstream home is QtWayland’s `qtwaylandscanner`.
  - Fork carries crucial fixes not available in Qt 5.15, including an API change not patchable downstream.
  - Patches should still be upstreamed first and cherry-picked here.
  - Planned removal target: Plasma 6.
- **Integration role:** Governance note for maintenance strategy (temporary divergence, upstream-first policy).
- **Risks:** “Temporary” forks often outlive plan; risk of drift from upstream QtWayland behavior.
- **Study notes:** Use this as policy guidance when evaluating whether to modify forked code versus backport upstream commits.

### `sources/desktop/kwin/src/wayland/tools/qtwaylandscanner.cpp`
- **Purpose:** Forked code generator that parses Wayland protocol XML and emits C++ wrapper code for Qt Wayland client/server APIs.
- **Important symbols/configuration:**
  - Central class: `Scanner`.
  - Modes (`Option`): `ClientHeader`, `ServerHeader`, `ClientCode`, `ServerCode`.
  - CLI parsing: supports legacy positional args and flags (`--header-path`, `--prefix`, `--add-include`, `--basename`).
  - XML model structs: `WaylandInterface`, `WaylandEvent`, `WaylandArgument`, `WaylandEnum`, `WaylandEnumEntry`.
  - Type mapping helpers: `waylandToCType`, `waylandToQtType`.
  - Filtering/prefix behavior: `ignoreInterface`, `stripInterfaceName`.
  - Output generation is direct `printf`-based source emission.
- **Dependencies:**
  - Runtime tool depends on QtCore (`QCoreApplication`, `QFile`, `QXmlStreamReader`).
  - Generated code depends on Wayland C API types/functions and Qt types/macros.
- **Integration role:** Core build-time generator used by CMake custom commands to produce protocol bindings consumed by KWin Wayland components.
- **Risks:**
  - Manual string-based codegen is fragile; small logic errors can produce invalid/incorrect C++.
  - XML compatibility assumptions may break on schema edge cases (argument attributes/types).
  - Memory management uses raw pointer `m_xml`; simple but non-RAII.
  - Generated logging string in one path appears to include `%s` placeholders without formatting args, reducing diagnostics quality.
  - Complex `new_id` handling and client/server branching is correctness-sensitive for protocol ABI behavior.
- **Study notes:**
  - Best entry points: `parseArguments()`, `process()`, then each mode block in `process()`.
  - For behavior diffs vs upstream Qt, focus on type mapping, request/event handler signatures, and global removal race workaround (`globalRemove()` delayed destroy timer).

