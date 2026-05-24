# Research: sources/desktop/qtbase/tests/auto/cmake/test_collecting_plugins/CMakeLists.txt

Source group: `group-014948-428315ad5047`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/cmake/test_collecting_plugins/CMakeLists.txt`

**Purpose**
- Defines an auto-test CMake project that verifies Qt’s internal plugin-target collection logic can discover a plugin pulled in through target dependencies.

**Important symbols / configuration**
- `find_package(Qt6 COMPONENTS Core Gui BuildInternals REQUIRED)`: pulls required Qt modules plus internal build helpers.
- `qt_prepare_standalone_project()`: sets this test up as a standalone Qt-internal CMake project.
- `qt_internal_add_plugin(QTestImagePlugin ...)`:
  - `SHARED`, `PLUGIN_TYPE imageformats`
  - source: `plugin.cpp`
  - links `Qt6::Gui`
  - `SKIP_INSTALL` ensures plugin is not packaged/installed.
- `qt_add_executable(TestExecutable main.cpp)` + `target_link_libraries(... Qt6::Gui)`.
- `__qt_internal_collect_plugin_targets_from_dependencies(TestExecutable plugin_targets)`: internal function under test.
- Guard assertion:
  - `if(NOT "QTestImagePlugin" IN_LIST plugin_targets) message(FATAL_ERROR ...)`

**Dependencies**
- CMake >= 3.16.
- Qt6 Core/Gui and `BuildInternals` (non-public/internal build API).
- Internal macro/function namespace (`qt_internal_*`, `__qt_internal_*`).

**Integration role**
- CMake-level regression test for plugin discovery behavior in Qt build internals.
- Ensures plugin targets are discoverable from an executable’s linked dependency graph.

**Risks**
- Relies on private/internal CMake API (`__qt_internal_*`), so refactors can break test shape.
- Name-based check (`"QTestImagePlugin"`) is brittle to target renames.
- `SKIP_INSTALL` intentionally avoids packaging; test only covers build graph collection, not deployment/runtime lookup.

**Study notes**
- Key behavior under test is configuration-time target metadata collection, not plugin loading.
- Good reference for how Qt’s internal plugin-add and plugin-collection pipeline is expected to interact.

---

### `sources/desktop/qtbase/tests/auto/cmake/test_collecting_plugins/main.cpp`

**Purpose**
- Minimal executable entry point used only to create a target (`TestExecutable`) for dependency/plugin collection checks.

**Important symbols / configuration**
- `int main(int, char *[]) { return 0; }` with no Qt runtime use.

**Dependencies**
- No direct includes; indirect dependency comes from CMake linking to `Qt6::Gui`.

**Integration role**
- Acts as a placeholder consumer target in the CMake test; enables invoking plugin collection against a real executable target.

**Risks**
- None in runtime logic; behavior is intentionally trivial.
- Could be misleading if read outside test context (appears unused, but required for build-graph test).

**Study notes**
- Confirms this test’s focus is build-system metadata, not application behavior.

---

### `sources/desktop/qtbase/tests/auto/cmake/test_collecting_plugins/plugin.cpp`

**Purpose**
- Declares a minimal Qt image I/O plugin target used as the object that should be collected by dependency scanning.

**Important symbols / configuration**
- `class TestImagePlugin : public QImageIOPlugin`
- `Q_OBJECT`
- `Q_PLUGIN_METADATA(IID "org.qt-project.Qt.QImageIOHandlerFactoryInterface")`: registers as image I/O handler plugin type.
- Overrides:
  - `capabilities(...)` returns empty capabilities.
  - `create(...)` returns `nullptr`.
- `#include "plugin.moc"` for MOC-generated metaobject code.

**Dependencies**
- `<qimageiohandler.h>` and Qt meta-object system (MOC).
- Plugin interface contract from `QImageIOPlugin`.

**Integration role**
- Provides a concrete plugin target (`QTestImagePlugin`) for CMake-side collection verification.
- Not meant for functional image handling; only for target presence in dependency analysis.

**Risks**
- Functional behavior is intentionally non-operational; accidental runtime use would fail to provide handlers.
- Requires correct MOC processing; build setup must generate/include `plugin.moc`.

**Study notes**
- This is a “stub plugin” pattern: valid metadata/interface surface, minimal implementation solely to exercise build infrastructure.

