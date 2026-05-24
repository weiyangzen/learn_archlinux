# Research: sources/desktop/qtbase/src/tools/wasmdeployqt/CMakeLists.txt

Source group: `group-014747-42b8c2f6d57f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/tools/wasmdeployqt/CMakeLists.txt`
- **Purpose:** Defines the `wasmdeployqt` CLI tool target in Qt’s build system.
- **Important symbols/config:** `qt_get_tool_target_name`, `qt_internal_add_tool`, `TOOLS_TARGET Core`, `USER_FACING`, `INSTALL_VERSIONED_LINK`, sources (`main.cpp`, `wasmbinary.cpp`, `jsontools.cpp`), link to `Qt::CorePrivate`.
- **Dependencies:** Qt internal CMake API/macros and Qt Core private ABI.
- **Integration role:** Registers/install-links the deployment tool as part of Qt tools build; `qt_internal_return_unless_building_tools()` gates non-tools builds.
- **Risks:** Reliance on `Qt::CorePrivate` can be more version-sensitive than public APIs.
- **Study notes:** Trace how `qt_internal_add_tool` sets install path and naming on host platforms.

## FILE: `sources/desktop/qtbase/src/tools/wasmdeployqt/common.h`
- **Purpose:** Shared data model for preload entries.
- **Important symbols/config:** `struct PreloadEntry { source, destination }`, equality operator, `qHash(PreloadEntry, seed)`.
- **Dependencies:** `QString`, `QHash` hashing conventions.
- **Integration role:** Enables use of `PreloadEntry` in `QSet` for deduplicated preload manifests.
- **Risks:** XOR hash combine is simple; collision resistance is acceptable but not strong.
- **Study notes:** Confirm all preload producers normalize paths consistently before set insertion.

## FILE: `sources/desktop/qtbase/src/tools/wasmdeployqt/jsontools.cpp`
- **Purpose:** Serialize preload manifests and parse `qmlimportscanner` JSON output into preload entries.
- **Important symbols/config:** `savePreloadFile`, `getPreloadsFromQmlImportScannerOutput`, hardcoded placeholders `$QTDIR/lib`, `$QTDIR/qml`, deploy prefix `/qt/qml`.
- **Dependencies:** Qt JSON APIs (`QJsonDocument/Array/Object`), filesystem (`QFile`, `QDir`), `PreloadEntry`.
- **Integration role:** Produces `qt_plugins.json`/`qt_qml_imports.json` consumed by deployment/runtime preload logic.
- **Risks:** Assumes plugin soname format `lib<plugin>.so` (platform/ABI-specific), ignores malformed object fields silently, removes existing output file before rewrite.
- **Study notes:** Verify expected manifest schema consumer-side and whether non-`.so` plugin formats are needed.

## FILE: `sources/desktop/qtbase/src/tools/wasmdeployqt/jsontools.h`
- **Purpose:** Public interface for JSON helper functions in this tool.
- **Important symbols/config:** `savePreloadFile(QSet<PreloadEntry>, QString)`, `getPreloadsFromQmlImportScannerOutput(QString) -> std::optional<QSet<PreloadEntry>>`.
- **Dependencies:** `QSet`, `QFileInfo` include, `common.h`, `std::optional`.
- **Integration role:** Boundary between deployment orchestration (`main.cpp`) and JSON handling.
- **Risks:** `QFileInfo` include appears unused; API passes containers/strings by value (copy cost).
- **Study notes:** Consider const-ref parameters if performance becomes relevant.

## FILE: `sources/desktop/qtbase/src/tools/wasmdeployqt/main.cpp`
- **Purpose:** End-to-end CLI workflow: validate inputs, inspect wasm binary type, copy Qt libs/plugins/QML imports/dependencies, emit preload metadata.
- **Important symbols/config:** `Parameters`, `parseArguments`, `verifyPaths`, `detectAppName`, `copyQtLibs`, `copyPreloadPlugins`, `copyPreloadQmlImports`, `copyDirectDependencies`.
- **Dependencies:** Qt Core runtime (`QCoreApplication`, `QCommandLineParser`, `QDir*`, `QLibraryInfo`, `QProcess`, containers), `JsonTools`, `WasmBinary`.
- **Integration role:** Central orchestrator connecting filesystem layout, wasm dependency scan, and manifest generation.
- **Risks:**
  - Help text says “Colon-separated” for `--lib-path`, code splits on `;`.
  - `--qt-wasm-dir` / `--qt-host-dir` call `cdUp()` before storing; semantics depend on passing `.../bin`.
  - Several `JsonTools::savePreloadFile(...)` returns are not checked.
  - `qmlimportscanner` run checks `waitForFinished()` only; exit code/stderr not validated.
  - Copies all `.so` recursively from Qt lib/plugins (can be heavy/over-inclusive).
- **Study notes:** Validate expected deployment directory contract (`./qt/...`) and how generated JSON files are consumed by launcher/JS glue.

## FILE: `sources/desktop/qtbase/src/tools/wasmdeployqt/wasmbinary.cpp`
- **Purpose:** Lightweight wasm header/parser to classify binary (`STATIC` vs `SHARED`) and extract dynamic library dependencies from `dylink.0`.
- **Important symbols/config:** `parsePreambule`, `getLeb`, `getString`, magic check `0x6d736100`, subsection id `WASM_DYLINK_NEEDED = 0x2`.
- **Dependencies:** `QFile`, `QByteArrayView`, basic byte parsing.
- **Integration role:** Supplies dependency list for `copyDirectDependencies`; short-circuits deployment for static binaries.
- **Risks:**
  - Minimal bounds checking in LEB/string parsing may allow out-of-range reads on malformed input.
  - Heuristic `data[8] != 0 => STATIC` is format-assumption-heavy.
  - Spelling `parsePreambule` is nonstandard but internal.
- **Study notes:** Cross-check against current wasm dylink section spec and add defensive length checks if robustness is required.

## FILE: `sources/desktop/qtbase/src/tools/wasmdeployqt/wasmbinary.h`
- **Purpose:** Declares wasm parsing class and exposed outputs.
- **Important symbols/config:** `WasmBinary::Type { INVALID, STATIC, SHARED }`, public `type` and `dependencies`.
- **Dependencies:** `QString`, `QList`, `QByteArrayView` via implementation.
- **Integration role:** Simple data carrier used by `main.cpp` after parse-on-construction.
- **Risks:** Public mutable fields allow external mutation; constructor does heavy I/O/parsing side effects.
- **Study notes:** If API hardening is needed, consider accessor methods and immutable parse results.

