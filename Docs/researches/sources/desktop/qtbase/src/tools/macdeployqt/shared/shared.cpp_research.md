# Research: sources/desktop/qtbase/src/tools/macdeployqt/shared/shared.cpp

Source group: `group-014722-d0c5c541d4c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/tools/macdeployqt/shared/shared.cpp`

**Purpose**
- Core implementation for `macdeployqt` shared deployment logic on macOS: discover Qt/runtime dependencies, copy frameworks/plugins/QML imports into app bundles, rewrite Mach-O install names/rpaths, optionally strip binaries, code-sign, and build DMG.

**Important symbols / configuration**
- Global runtime flags/state:
  - `runStripEnabled`, `alwaysOwerwriteEnabled` (note spelling), `runCodesign`
  - `librarySearchPath`, `extraEntitlements`
  - `hardenedRuntime`, `secureTimestamp`, `appstoreCompliant`
  - `logLevel`, `deployFramework`
- Key data-flow functions:
  - Dependency scan: `findDependencyInfo()`, `getBinaryRPaths()`, `resolveDyldPrefix()`, `getBinaryDependencies()`
  - Parse/link model: `parseOtoolLibraryLine()`, `getQtFrameworks*()`
  - File deployment: `copyFramework()`, `copyDylib()`, `recursiveCopy()`, `recursiveCopyAndDeploy()`
  - Mach-O fixups: `changeIdentification()`, `changeInstallName()`, `deployRPaths()`, `addRPath()`
  - Bundle content deployment: `deployQtFrameworks()`, `deployPlugins()`, `deployQmlImports()`, `createQtConf()`
  - Signing/packaging: `codesignFile()`, `codesignBundle()`, `createDiskImage()`, `fixupFramework()`

**Dependencies**
- QtCore facilities (`QProcess`, `QDirIterator`, `QSaveFile`, `QJsonDocument`, `QLibraryInfo`, regex, etc.).
- macOS CoreFoundation (for bundle executable resolution).
- External command-line tools: `otool`, `install_name_tool`, `strip`, `codesign`, `hdiutil`, `qmlimportscanner`.

**Integration role**
- Acts as the operational engine under macdeployqt commands/options.
- Consumes discovered dependencies and deployment options, mutates bundle contents/metadata, then optionally signs and packages.
- Connects Qt module presence (`DeploymentInfo::containsModule`) to plugin/QML import deployment decisions.

**Risks / fragility**
- String-based parsing of `otool` output is format-sensitive and can break on toolchain output changes.
- Recursive dependency/signing logic is complex; edge cases around `@rpath`/`@loader_path` resolution can cause missing libs or loops.
- Global mutable state makes behavior cross-call dependent and harder to reason about/test.
- Typos/naming inconsistencies (`alwaysOwerwriteEnabled`, `getAbsoltuePath`) increase maintenance risk.
- Heavy dependence on external tools and environment paths; failures can be late and platform/tool-version specific.
- Broad `_debug` replacement in `patch_debugInInfoPlist()` is intentionally blunt.

**Study notes**
- Follow the main path in this order: `deployQtFrameworks(app)` -> framework copy/fixups -> `deployPlugins` -> `deployQmlImports` -> `codesignBundle` -> `createDiskImage`.
- Pay special attention to `rpathsUsed` accumulation and where install names are changed before/after copy.
- For troubleshooting, inspect logs around `Cannot resolve rpath`, `install_name_tool` errors, and codesign dependency ordering.

---

## `sources/desktop/qtbase/src/tools/macdeployqt/shared/shared.h`

**Purpose**
- Shared declarations for macdeployqt deployment/signing utilities and metadata structs used by the implementation.

**Important symbols / configuration**
- Logging macros gated by global `logLevel`: `LogError`, `LogWarning`, `LogNormal`, `LogDebug`.
- Exposed global: `extern bool runStripEnabled`.
- Core structs/classes:
  - `FrameworkInfo` (source/destination/install-name metadata + `isDebugLibrary()`)
  - `DylibInfo`, `OtoolInfo` (parsed binary dependency/version info)
  - `ApplicationBundleInfo` (bundle + binary/library paths)
  - `DeploymentInfo` (qt/plugin paths, deployed frameworks, rpaths, mode flags, `containsModule()`)

**Dependencies**
- Qt headers: `QString`, `QStringList`, `QDebug`, `QSet`, `QVersionNumber`.
- Tightly coupled to `shared.cpp` for full behavior.

**Integration role**
- Defines the API surface consumed by macdeployqt tool code.
- Provides data contracts for dependency discovery, deployment, install-name rewriting, signing, and packaging steps.

**Risks / consistency notes**
- Header has duplicated declaration: `findAppBinary()` appears twice.
- Declared overload `getQtFrameworks(const QStringList &otoolLines, ...)` is not visible in provided `.cpp` snippet (possible stale declaration or implemented elsewhere).
- Header guard macro is misspelled (`MAC_DEPLOMYMENT_SHARED_H`), consistent internally but typo-prone.
- API exposes several process-oriented operations but hides related global flags (`runCodesign`, overwrite flag, etc.), implying hidden shared state outside this interface.

**Study notes**
- Treat `FrameworkInfo` and `DeploymentInfo` as the key mental model for the deployment pipeline.
- Verify declaration/definition alignment when modifying this interface; this file appears to carry some historical drift.

