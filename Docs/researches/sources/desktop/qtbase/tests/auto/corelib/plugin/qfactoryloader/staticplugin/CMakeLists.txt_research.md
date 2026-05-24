# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/qfactoryloader/staticplugin/CMakeLists.txt

Source group: `group-015337-828cd752123d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qfactoryloader/staticplugin/CMakeLists.txt`

- **Purpose**: Builds a static test plugin library (`tst_qfactoryloader_staticplugin`) for the `qfactoryloader` static-plugin test area.
- **Important symbols/config**:
  - `qt_internal_add_cmake_library(... STATIC ...)`: declares a static library target.
  - `SOURCES main.cpp`: plugin classes are compiled from `main.cpp`.
  - `LIBRARIES Qt::Core`: links core Qt runtime/types.
  - `qt_autogen_tools_initial_setup(...)`: enables Qt autogen flow (notably MOC for `Q_OBJECT`/`Q_PLUGIN_METADATA`).
  - `target_compile_definitions(... QT_STATICPLUGIN)`: compiles with static-plugin mode macro.
- **Dependencies**: Qt build internals (`qt_internal_*`), Qt Core, autogen/moc toolchain.
- **Integration role**: Produces the static plugin artifact that plugin-loading tests can link/use to validate static plugin metadata discovery.
- **Risks**:
  - If `qt_autogen_tools_initial_setup` is removed/misconfigured, moc-generated code (`main.moc`) will fail.
  - Missing `QT_STATICPLUGIN` may alter plugin behavior/registration path expected by static-plugin tests.
- **Study notes**: This file mainly configures build semantics; behavioral assertions likely live in sibling test drivers, not here.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qfactoryloader/staticplugin/main.cpp`

- **Purpose**: Declares two minimal static plugin QObject types with metadata for loader/metadata tests.
- **Important symbols/config**:
  - `StaticPlugin1`, `StaticPlugin2`: simple `QObject` subclasses.
  - `Q_OBJECT`: enables meta-object support.
  - `Q_PLUGIN_METADATA(IID "...", FILE "plugin.json")`: embeds plugin IID + JSON metadata.
  - `#include "main.moc"`: pulls moc output in TU.
- **Dependencies**: `<QObject>`, `<QtPlugin>`, moc generation, `plugin.json`.
- **Integration role**: Supplies multiple plugin metadata entries (different IIDs) from one static library, useful for verifying `QFactoryLoader` handling of static plugin metadata.
- **Risks**:
  - `FILE "plugin.json"` path/content mismatch breaks metadata embedding.
  - Changing IIDs can break tests that match specific identifiers.
- **Study notes**: No runtime logic; this is metadata-centric scaffolding for plugin discovery behavior.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qfactoryloader/staticplugin/plugin.json`

- **Purpose**: Plugin metadata payload referenced by `Q_PLUGIN_METADATA`.
- **Important symbols/config**:
  - JSON key: `"Keys": ["Value"]`.
- **Dependencies**: Consumed at compile time by Qt plugin metadata macro in `main.cpp`.
- **Integration role**: Provides deterministic metadata for static plugin lookup/filtering tests (likely key-based factory matching).
- **Risks**:
  - Schema/content changes can silently alter loader matching expectations.
  - Invalid JSON would fail metadata processing during build.
- **Study notes**: Minimal metadata file; its stability matters more than richness for repeatable tests.

