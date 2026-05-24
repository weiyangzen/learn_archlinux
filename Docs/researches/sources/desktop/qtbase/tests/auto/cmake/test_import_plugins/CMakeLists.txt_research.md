# Research: sources/desktop/qtbase/tests/auto/cmake/test_import_plugins/CMakeLists.txt

Source group: `group-014960-232eaa3c9204`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/cmake/test_import_plugins/CMakeLists.txt`

**Purpose**
- Defines a CMake/CTest matrix that validates Qt static plugin import behavior across default, manual, blacklist/override, generator-expression, recursive-dependency, and finalizer-mode scenarios.

**Important Symbols / Configuration**
- `find_package(Qt6 COMPONENTS REQUIRED MockPlugins1 MockPlugins2)`: base test modules; `MockPlugins3` is expected transitively via `find_dependency`.
- `create_test_executable(...)` function:
  - Parses flags: `FINALIZER_MODE`, `QT_WRAPPER`, `ADD_EXECUTABLE_ARGS`.
  - Generates per-target `*_check.cpp` from `check.cpp.in` with `EXPECTED_PLUGINS`.
  - Chooses `qt_add_executable` vs `add_executable`.
  - Links `Qt6::MockPlugins1`, registers `add_test(...)`.
  - Sets `qt_set_finalizer_mode(... MODES static_plugins)` to `ENABLE`/`DISABLE`.
  - Exports final target name back with `PARENT_SCOPE`.
- `qt_import_plugins(...)` coverage:
  - `INCLUDE`, `EXCLUDE`, `INCLUDE_BY_TYPE`, `EXCLUDE_BY_TYPE`.
  - Generator expressions like `$<1:...>` and `$<0:...>`.
- Finalization behavior checks:
  - Explicit `qt_finalize_target(...)` in most cases.
  - Missing finalization in finalizer mode tested as “no plugins linked”.
  - `qt_add_executable` manual vs auto deferred finalization (`CMAKE_VERSION >= 3.19` gate).
- Platform guard:
  - `if(NOT WIN32)` for empty static plugin arrays (Windows compile limitation).

**Dependencies**
- Qt CMake APIs/macros: `qt_import_plugins`, `qt_finalize_target`, `qt_set_finalizer_mode`, `qt_add_executable`.
- Local sources: `main.cpp`, generated `*_check.cpp` from template.
- CTest (`enable_testing`, `add_test`).

**Integration Role**
- Acts as the scenario driver for this test folder: produces many executables, each asserting expected static plugin set at runtime.

**Risks / Fragility**
- Known behavior mismatch tracked in comments (`QTBUG-93501`) around `QMock3Plugin` default linking and `PLUGIN_EXTENDS` parity vs qmake.
- Relies on transitive package discovery internals (`QMock5PluginConfig.cmake` -> `MockPlugins3`); changes in config/package wiring could break assumptions.
- Target name mutation (`_finalizer` suffix) and `PARENT_SCOPE` usage can be easy to misuse in future edits.

**Study Notes**
- The test intentionally compares “regular import mode” and “finalizer mode” for equivalence.
- Read this file together with `main.cpp` to understand pass/fail criteria; this CMake file defines expected sets, C++ enforces them.

---

### `sources/desktop/qtbase/tests/auto/cmake/test_import_plugins/check.cpp.in`

**Purpose**
- Template for generating per-test expected plugin data compiled into each test executable.

**Important Symbols / Configuration**
- `QString expectedPlugins[] = { @EXPECTED_PLUGINS@ };`
- `std::size_t numExpectedPlugins = sizeof(expectedPlugins) / sizeof(*expectedPlugins);`
- `@EXPECTED_PLUGINS@` is substituted by `configure_file(...)` in `CMakeLists.txt`.

**Dependencies**
- Qt Core type `QString`.
- Standard `<cstddef>` for `std::size_t`.
- CMake configure-time substitution pipeline.

**Integration Role**
- Bridge between CMake scenario definitions and runtime assertion logic in `main.cpp`.

**Risks / Fragility**
- String list formatting must remain valid C++ after substitution (trailing commas are currently tolerated in initializer lists).
- Empty list behavior is platform-sensitive in surrounding tests (guarded in CMake for Windows).

**Study Notes**
- This file is intentionally tiny; most semantics come from how each test invocation populates `EXPECTED_PLUGINS`.

---

### `sources/desktop/qtbase/tests/auto/cmake/test_import_plugins/main.cpp`

**Purpose**
- Runtime verifier: compares expected static plugin class names against actual `QPluginLoader::staticPlugins()` metadata.

**Important Symbols / Configuration**
- External inputs:
  - `extern QString expectedPlugins[];`
  - `extern std::size_t numExpectedPlugins;`
- Static-only check under `#ifdef QT_STATIC`.
- Collection logic:
  - Builds `expectedPluginSet` and `actualPluginSet` (`QSet<QString>`).
  - Uses plugin metadata key `"className"` to identify plugins.
- Failure reporting:
  - Prints sorted expected/actual lists with diff markers (`-` missing, `+` unexpected).
  - Returns `1` on mismatch; `0` otherwise.

**Dependencies**
- Qt types/APIs: `QPluginLoader`, `QStaticPlugin`, `QSet`, `QList`, `QString`.
- C++ I/O: `std::cerr`.
- Generated object from `check.cpp.in` for expected data.

**Integration Role**
- Common assertion executable body reused by all CMake-generated targets; each target differs only by linked plugins and generated expectations.

**Risks / Fragility**
- Uses `"className"` metadata field; test correctness depends on plugin metadata schema stability.
- Non-static builds bypass checks entirely (`QT_STATIC` guard), so this test is meaningful specifically for static plugin flows.

**Study Notes**
- The set-based comparison intentionally ignores plugin order, focusing on membership correctness.
- Diagnostic output is designed for quick mismatch triage in CI logs.

