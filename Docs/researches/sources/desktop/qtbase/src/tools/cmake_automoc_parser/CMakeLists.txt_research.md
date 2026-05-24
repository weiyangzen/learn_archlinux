# Research: sources/desktop/qtbase/src/tools/cmake_automoc_parser/CMakeLists.txt

Source group: `group-014718-6ad7cc3edeb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/tools/cmake_automoc_parser/CMakeLists.txt`

**Purpose**
- Defines and registers the `cmake_automoc_parser` Qt tool target used in the build pipeline.

**Important symbols/configuration**
- `qt_get_tool_target_name(target_name cmake_automoc_parser)`: derives canonical target name.
- `qt_internal_add_tool(${target_name} ...)`: creates tool with:
  - `CORE_LIBRARY Bootstrap`
  - `TARGET_DESCRIPTION "Qt CMake AUTOMOC Parser"`
  - `INSTALL_DIR "${INSTALL_LIBEXECDIR}"`
  - `TOOLS_TARGET Core`
  - `SOURCES main.cpp`
  - strict compile-time defines: `QT_MOC`, `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_FROM_BYTEARRAY`, `QT_NO_FOREACH`, `QT_NO_URL_CAST_FROM_STRING`.
- `qt_internal_return_unless_building_tools()`: no-op exit when tools are not being built.

**Dependencies**
- Qt internal CMake API/macros (`qt_internal_add_tool`, etc.).
- Qt Core toolchain via `Bootstrap`/`Core` tool target wiring.

**Integration role**
- Build-system entrypoint for compiling/installing the parser binary consumed by Qt’s CMake AUTOGEN flow.

**Risks**
- Reliance on Qt-internal CMake macros ties this target to Qt’s superbuild conventions.
- Compile defines intentionally disable some implicit conversions/foreach; future code changes in `main.cpp` must stay compatible.

**Study notes**
- This file is thin glue; behavior is entirely in `main.cpp`.
- `INSTALL_LIBEXECDIR` suggests this is an internal helper executable, not end-user CLI.

---

## FILE: `sources/desktop/qtbase/src/tools/cmake_automoc_parser/main.cpp`

**Purpose**
- CLI utility that reads CMake AUTOGEN metadata (`AutogenInfo.json`, `ParseCache.txt`) and emits a deterministic list of `moc_*.cpp.json` files, updating output only when needed.

**Important symbols/configuration**
- Type aliases:
  - `AutoGenHeaderMap = QMap<QString, QString>`: header path -> generated moc path fallback.
  - `AutoGenSourcesList = QList<QString>`.
  - `ParseCacheEntry { QStringList mocFiles; QStringList mocIncludes; }`.
  - `ParseCacheMap = QMap<QString, ParseCacheEntry>`.
- Core functions:
  - `readAutogenInfoJson(...)`: parses `HEADERS`, `SOURCES`, `HEADER_EXTENSIONS`.
  - `readParseCache(...)`: parses `ParseCache.txt` keys (`mmc`, `miu`, `mid`, ignores `uic/mdp/udp`).
  - `writeJsonFiles(...)`: timestamp/file-list change detection and atomic rewrite behavior.
- CLI options:
  - `--output-file-path`
  - `--cmake-autogen-cache-file`
  - `--cmake-autogen-info-file`
  - `--cmake-autogen-include-dir-path`
  - `--cmake-multi-config`
  - `--timestamp-file-path`
- Algorithm:
  - Process AUTOGEN sources first, removing corresponding headers from candidate map.
  - Add JSON paths from parse-cache `mid`/`miu` entries.
  - Process remaining headers via parse cache + header fallback path.
  - Apply multi-config path prefix rule (`../` when not multi-config).
  - Sort list for stable output.

**Dependencies**
- QtCore + Qt JSON + Qt CLI parsing (`QCoreApplication`, `QCommandLineParser`, `QJsonDocument`, `QFile`, `QDir`, `QFileInfo`, etc.).
- CMake AUTOGEN file formats and key semantics (external contract).

**Integration role**
- Sits between CMake AUTOGEN outputs and downstream Qt/CMake logic that consumes metatype JSON file lists.
- Prevents unnecessary rewrites by combining timestamp gating with full file-list content comparison.

**Risks**
- Tight coupling to undocumented/semistable AUTOGEN file schemas (`HEADERS` tuple indices, parse-cache line prefixes).
- Path heuristics for mapping moc include names back to headers may fail on edge naming/layout cases.
- Timestamp read/write uses raw `qint64` binary in file; portability assumptions are implicit.
- Unknown parse-cache prefixed lines are treated as hard errors, which can break on future CMake format extensions.

**Study notes**
- The parser is defensive at file-open/JSON-parse boundaries but intentionally strict on schema mismatch.
- Deterministic sort + content diff is key for reproducible builds and avoiding stale outputs when Q_OBJECT presence changes without timestamp increases.
- Multi-config behavior is localized to a single prefix decision, making that flag high-impact for path correctness.

