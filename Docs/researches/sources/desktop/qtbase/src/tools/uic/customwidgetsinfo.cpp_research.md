# Research: sources/desktop/qtbase/src/tools/uic/customwidgetsinfo.cpp

Source group: `group-014742-3c28f795ec2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/tools/uic/CMakeLists.txt`
- **Purpose:** Defines build target for Qt’s `uic` executable (UI XML -> generated C++/Python code).
- **Important symbols/config:** `qt_internal_add_tool`, `TRY_RUN`, `TOOLS_TARGET Widgets`, install to `${INSTALL_LIBEXECDIR}`, compile defines (`QT_UIC`, `QT_NO_FOREACH`, etc.), source list split across `cpp/`, `python/`, `shared/`.
- **Dependencies:** Qt internal CMake API; tool sources including parser/DOM walker/generators.
- **Integration role:** Build-system entrypoint wiring the full `uic` implementation into Qt tools build.
- **Risks:** Internal APIs/macros (`qt_internal_*`) are Qt-build specific; source list drift can silently omit functionality.
- **Study notes:** This file is the fastest map of what composes `uic` and where language-specific writers live.

### FILE: `sources/desktop/qtbase/src/tools/uic/customwidgetsinfo.cpp`
- **Purpose:** Collects and queries custom widget metadata from `.ui` DOM (`<customwidgets>`), including inheritance and container behavior.
- **Important symbols/config:** `acceptUI/acceptCustomWidget`, `extends`, `extendsOneOf`, `isCustomWidgetContainer`, `customWidgetAddPageMethod`, `simpleContainerAddPageMethod`, `realClassName("Line"->"QFrame")`, ambiguity helpers (`isAmbiguousSignal/Slot`).
- **Dependencies:** `TreeWalker`, `DomCustomWidget` (`ui4.h`), `QMetaMethod::MethodType`.
- **Integration role:** Supports code generation decisions (container insertion methods, signal/slot resolution, custom-widget class handling).
- **Risks:** Hardcoded ambiguity table and FIXME indicate technical debt; inheritance walk can stop on malformed self-extends entries.
- **Study notes:** Key file for understanding why generated connects/imports may differ for specific widget classes.

### FILE: `sources/desktop/qtbase/src/tools/uic/customwidgetsinfo.h`
- **Purpose:** Interface for custom widget metadata walker/query object.
- **Important symbols/config:** `NameCustomWidgetMap` (`QMap<QString, DomCustomWidget*>`), query methods for inheritance/container/add-page/ambiguity.
- **Dependencies:** `treewalker.h`, Qt containers/types, `QMetaMethod`.
- **Integration role:** Shared utility consumed by generation passes needing custom-widget semantics.
- **Risks:** Stores raw DOM pointers; lifetime must remain tied to DOM tree validity.
- **Study notes:** Minimal API surface; behavior details are all in `.cpp`.

### FILE: `sources/desktop/qtbase/src/tools/uic/databaseinfo.cpp`
- **Purpose:** Extracts database-related widget metadata (`database` property) from UI tree.
- **Important symbols/config:** `acceptUI` resets state and deduplicates connections; `acceptWidget` inspects property map, honors `frameworkCode=false`.
- **Dependencies:** `TreeWalker`, DOM property model (`DomProperty`, `DomStringList`), utility helpers (`propertyMap`, `toBool`).
- **Integration role:** Pre-pass that identifies DB connections/tables/fields for generated setup code paths.
- **Risks:** Depends on property ordering/shape in `.ui`; partial/empty string lists silently ignored.
- **Study notes:** Good example of targeted TreeWalker override for one metadata concern.

### FILE: `sources/desktop/qtbase/src/tools/uic/databaseinfo.h`
- **Purpose:** Declaration of DB metadata collector.
- **Important symbols/config:** `m_connections`, `m_cursors`, `m_fields`; public `connections()` accessor.
- **Dependencies:** `treewalker.h`, `QStringList`, `QMap`.
- **Integration role:** Lightweight data holder populated during DOM traversal.
- **Risks:** Only `connections()` exposed here; other maps are internal and consumed elsewhere (not visible in this snippet).
- **Study notes:** Confirms collector is intentionally narrow in public API.

### FILE: `sources/desktop/qtbase/src/tools/uic/driver.cpp`
- **Purpose:** Central orchestration utility for `uic`: naming, symbol tables, input/output setup, and dispatch to `Uic`.
- **Important symbols/config:** `findOrInsert*` family for widgets/layouts/actions/groups; `unique()` naming repo; `headerFileName()` sanitizer; `uic()` overloads; `printDependencies()`.
- **Dependencies:** `Uic`, DOM classes, `language` globals, `Option`, Qt I/O (`QFile`, `QTextStream`).
- **Integration role:** Runtime backbone between CLI/config and generator engine, including deterministic object-to-variable mapping.
- **Risks:** Global-ish state per run (`m_nameRepository`, symbol hashes) means reuse patterns must reset correctly; warning path uses `stderr` side effects.
- **Study notes:** Start here to trace output naming and top-level generation flow before diving into writer classes.

### FILE: `sources/desktop/qtbase/src/tools/uic/driver.h`
- **Purpose:** Public contract for `Driver`.
- **Important symbols/config:** `Option` exposure (`option()`), symbol-table lookup/insert APIs, translation mode toggle (`idBased` bridge).
- **Dependencies:** Qt core containers/strings/streams; forward-declared DOM node types.
- **Integration role:** Shared facade used by CLI (`main.cpp`) and generator internals (`uic.cpp` etc.).
- **Risks:** Mutable `Option` returned by reference; callers can set conflicting flags.
- **Study notes:** Template helpers (`findByAttributeName*`, `findOrInsert`) explain consistent lookup behavior across DOM object kinds.

### FILE: `sources/desktop/qtbase/src/tools/uic/main.cpp`
- **Purpose:** CLI entrypoint (`runUic`/`main`) for parsing options and executing generation/dependency modes.
- **Important symbols/config:** `QCommandLineParser` options (`--generator`, `--connections`, Python import mode flags, `--idbased`, etc.); `pythonRoot()` path resolution; deterministic `QHashSeed`.
- **Dependencies:** `Driver`, `Option`, `language` selector, Qt application/CLI/file APIs.
- **Integration role:** Converts command-line and environment (`PYTHONPATH`) into `Driver::option` state, then calls `driver.uic(...)`.
- **Risks:** Option combinations can conflict semantically; output file is removed on invalid input (intentional but destructive for that path).
- **Study notes:** Canonical source for all supported `uic` flags and Python-generation behavior.

### FILE: `sources/desktop/qtbase/src/tools/uic/option.h`
- **Purpose:** Compact run-configuration struct for `uic`.
- **Important symbols/config:** Bitfield flags (header protection, implicit includes, connection syntax forcing, Python import style, rc prefix, namespace wrapping), file/path strings, `PythonResourceImport` enum.
- **Dependencies:** Qt string/dir types.
- **Integration role:** Shared mutable state passed through driver/generator pipeline.
- **Risks:** Bitfield-heavy config is easy to extend incorrectly; typo `generateImplemetation` is legacy naming debt.
- **Study notes:** `messagePrefix()` is used for user-visible warnings/errors tied to current input.

### FILE: `sources/desktop/qtbase/src/tools/uic/qclass_lib_map.h`
- **Purpose:** Large class-to-module/header mapping table via `QT_CLASS_LIB(...)` macro entries.
- **Important symbols/config:** Triples `(Class, QtModule, header)` used for include/module resolution.
- **Dependencies:** Consuming macro definition must be provided by includer; this file is data-only.
- **Integration role:** Helps generator decide required includes/modules for referenced Qt types.
- **Risks:** Contains duplicate entries; maintenance burden is high and mismatches can lead to wrong or redundant includes.
- **Study notes:** Treat as generated/curated mapping data, not behavior logic.

### FILE: `sources/desktop/qtbase/src/tools/uic/treewalker.cpp`
- **Purpose:** Default DOM traversal framework with virtual hooks.
- **Important symbols/config:** `acceptUI`, `acceptWidget`, `acceptLayout`, `acceptProperty`, `acceptConnections`, `acceptCustomWidgets`, `acceptButtonGroups`; recursion over child nodes.
- **Dependencies:** DOM model types from `ui4.h`.
- **Integration role:** Base visitor used by specialized collectors/processors (`CustomWidgetsInfo`, `DatabaseInfo`, etc.).
- **Risks:** Many default no-op handlers can hide missed overrides; asserts on unknown layout item kinds.
- **Study notes:** Core extension point pattern for pre-processing UI DOM in `uic`.

### FILE: `sources/desktop/qtbase/src/tools/uic/treewalker.h`
- **Purpose:** Declares virtual visitor interface for UI DOM traversal.
- **Important symbols/config:** Broad `accept*` set for widgets, layouts, properties, actions, connections, button groups.
- **Dependencies:** Forward declarations for all DOM node classes.
- **Integration role:** Contract enabling multiple independent passes over one parsed UI tree.
- **Risks:** Interface breadth increases chance of partial implementations missing needed node types.
- **Study notes:** Use as checklist when implementing new analysis/generation passes.

### FILE: `sources/desktop/qtbase/src/tools/uic/ui4.cpp`
- **Purpose:** Auto-generated DOM implementation for `.ui` XML schema: parsing (`read`) and serialization (`write`) for many `Dom*` types.
- **Important symbols/config:** `DomUI` root with attributes (`version`, `language`, `idbasedtr`, etc.); many node classes (`DomWidget`, `DomProperty`, `DomConnection`, `DomCustomWidget`, ...); ownership management (`delete`, `qDeleteAll`), kind-discriminated unions in some classes.
- **Dependencies:** `QXmlStreamReader/Writer`, Qt containers/strings, generated `ui4.h`.
- **Integration role:** Fundamental parser/AST layer every `uic` pass depends on (walker passes, driver, writers).
- **Risks:** Large generated code surface; schema changes/regeneration mismatch can introduce subtle parse/write incompatibilities; many “Unexpected element/attribute” hard failures.
- **Study notes:** Do not hand-edit; focus study on root structures (`DomUI`, `DomWidget`, `DomProperty`) and ownership/kind patterns to understand traversal behavior.

