# Research: sources/desktop/qtbase/src/corelib/plugin/qfactoryinterface.cpp

Source group: `group-014235-ed4eb1ffea71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/plugin/qcoffpeparser.cpp`
- **Purpose:** Parse Windows COFF/PE plugin binaries and locate `.qtmetadata` without loading DLLs.
- **Key symbols/config:** `QCoffPeParser::parse`, `checkNtHeaders`, `findSectionTable`, `findStringTable`, `findSectionName`, `ExpectedMachine`, `ExpectedOptionalHeaderSignature`, `IncludeValidityChecks`.
- **Dependencies/integration:** Uses Win PE structs (`IMAGE_*`), Qt overflow helpers (`qAddOverflow`, `qMulOverflow`), and `QPluginMetaData::MagicString`; called from `qlibrary.cpp` via `qt_find_pattern`.
- **Risks/study notes:** Security-critical parser path; strong bounds checks exist, but parser correctness depends on PE layout assumptions; notable bug smell: after `findSectionTable`, code checks `if (!ntHeaders)` instead of `if (!section)`.

### `sources/desktop/qtbase/src/corelib/plugin/qcoffpeparser_p.h`
- **Purpose:** Private declaration of Windows/Cygwin COFF parser API.
- **Key symbols/config:** `struct QCoffPeParser { static QLibraryScanResult parse(...); }`, gated by `Q_OS_WIN || Q_OS_CYGWIN`.
- **Dependencies/integration:** Includes `qlibrary_p.h` for `QLibraryScanResult`; consumed by `qlibrary.cpp`.
- **Risks/study notes:** Internal header only; platform guard keeps parser surface minimal on non-Windows builds.

### `sources/desktop/qtbase/src/corelib/plugin/qelfparser_p.cpp`
- **Purpose:** Parse ELF binaries for Qt plugin metadata (prefer ELF notes, optional section fallback).
- **Key symbols/config:** `QElfParser::parse`, `ElfHeaderCheck` traits, `preScanProgramHeaders`, `scanProgramHeadersForNotes`, `scanSections`, `ElfNotesAreMandatory`, `IncludeValidityChecks`.
- **Dependencies/integration:** Depends on `<elf.h>`, `QPluginMetaData::ElfNoteHeader`/magic, Qt endian/overflow helpers; used by `qlibrary.cpp`.
- **Risks/study notes:** Critical parser with many overflow/alignment checks; behavior changes by Qt version (`ElfNotesAreMandatory`), so Qt6 vs Qt7 semantics matter when debugging metadata-missing cases.

### `sources/desktop/qtbase/src/corelib/plugin/qelfparser_p.h`
- **Purpose:** Private declaration of ELF parser API.
- **Key symbols/config:** `QElfParser::parse`, enabled by `Q_OF_ELF`.
- **Dependencies/integration:** Includes `qlibrary_p.h`; consumed in `qlibrary.cpp`.
- **Risks/study notes:** Internal-only API; no public ABI guarantees.

### `sources/desktop/qtbase/src/corelib/plugin/qfactoryinterface.cpp`
- **Purpose:** Out-of-line virtual destructor definition for `QFactoryInterface`.
- **Key symbols/config:** `QFactoryInterface::~QFactoryInterface()`.
- **Dependencies/integration:** Complements interface header.
- **Risks/study notes:** Minimal logic; primarily for ABI/linkage.

### `sources/desktop/qtbase/src/corelib/plugin/qfactoryinterface.h`
- **Purpose:** Defines common plugin factory interface (`keys()`).
- **Key symbols/config:** `struct QFactoryInterface`, pure virtual `QStringList keys() const`, `Q_DECLARE_INTERFACE(... "org.qt-project.Qt.QFactoryInterface")`.
- **Dependencies/integration:** Used by plugin factories and `qobject_cast`-based loading patterns.
- **Risks/study notes:** IID string stability is important for plugin compatibility.

### `sources/desktop/qtbase/src/corelib/plugin/qfactoryloader.cpp`
- **Purpose:** Discover, filter, prioritize, and instantiate plugins by IID/metadata keys.
- **Key symbols/config:** `QFactoryLoader`, `updateSinglePath`, `metaData`, `metaDataKeys`, `instance`, `indexOf`, internal CBOR iterator `iterateInPluginMetaData`.
- **Dependencies/integration:** Uses `QLibraryPrivate`, `QPluginLoader::staticPlugins`, CBOR parsing (`QCborStreamReader`), app library paths, global loader registry/mutex.
- **Risks/study notes:** Critical parser and plugin selection logic; key conflict resolution is nuanced (Qt version, debug/release, arch level), so regressions can silently change chosen plugin.

### `sources/desktop/qtbase/src/corelib/plugin/qfactoryloader_p.h`
- **Purpose:** Private class declaration for `QFactoryLoader` and helper template `qLoadPlugin`.
- **Key symbols/config:** `QFactoryLoader::Private` state (`libraries`, `keyMap`, `loadedPaths`, mutexes), `qLoadPlugin` template.
- **Dependencies/integration:** Ties together `QLibraryPrivate`, plugin metadata, static/dynamic plugin handling.
- **Risks/study notes:** Mutable shared state and locking are central; threading assumptions should be reviewed when changing load/update flow.

### `sources/desktop/qtbase/src/corelib/plugin/qlibrary.cpp`
- **Purpose:** Core shared-library loader implementation plus plugin metadata detection/validation pipeline.
- **Key symbols/config:** `QLibrary`, `QLibraryPrivate`, `QLibraryStore`, `findPatternUnloaded`, `qt_find_pattern`, `updatePluginState`, `loadPlugin`, `PluginMustMatchQtDebug`.
- **Dependencies/integration:** Integrates platform parsers (`QElfParser`, `QCoffPeParser`, `QMachOParser`), metadata parser (`QPluginParsedMetaData`), OS load backends (`*_sys`).
- **Risks/study notes:** High-risk boundary (file parsing + external code execution); correctness relies on reference counting and plugin-state transitions; metadata extraction-before-load is key security/compat behavior.

### `sources/desktop/qtbase/src/corelib/plugin/qlibrary.h`
- **Purpose:** Public API for runtime dynamic library loading and symbol resolution.
- **Key symbols/config:** `QLibrary::LoadHint`, `load/unload/resolve`, `isLibrary`, `fileName`, `loadHints`.
- **Dependencies/integration:** Front API over `QLibraryPrivate`.
- **Risks/study notes:** API semantics (shared state across instances, load-hint accumulation) are subtle and observable in app behavior.

### `sources/desktop/qtbase/src/corelib/plugin/qlibrary_p.h`
- **Purpose:** Private internals for shared library/plugin lifecycle and metadata state.
- **Key symbols/config:** `QLibraryPrivate` fields (`pHnd`, `instanceFactory`, `metaData`, refcounts), `QLibraryScanResult`, `UniquePtr` deleter.
- **Dependencies/integration:** Backend for `QLibrary`, `QPluginLoader`, `QFactoryLoader`.
- **Risks/study notes:** Refcount and unload-count invariants are critical to avoid leaks, premature unload, or use-after-free.

### `sources/desktop/qtbase/src/corelib/plugin/qlibrary_unix.cpp`
- **Purpose:** Unix `dlopen`/`dlclose`/`dlsym` backend and platform-specific name resolution.
- **Key symbols/config:** `suffixes_sys`, `load_sys`, `unload_sys`, `resolve_sys`, handling for `RTLD_*`, AVX2/hwcaps path logic.
- **Dependencies/integration:** Uses `dl*` APIs, CPU feature checks, Android/Darwin/AIX conditionals.
- **Risks/study notes:** Load path construction and flags directly affect security and compatibility; special-case behavior (Android rewrite, Darwin bundle fallback) is important for deployment issues.

### `sources/desktop/qtbase/src/corelib/plugin/qlibrary_win.cpp`
- **Purpose:** Windows `LoadLibrary` backend and symbol resolution.
- **Key symbols/config:** `load_sys`, `unload_sys`, `resolve_sys`, `SetErrorMode`, `PreventUnloadHint` pin via `GetModuleHandleEx`.
- **Dependencies/integration:** Win32 loader APIs, `QFileSystemEntry`, `QDir`.
- **Risks/study notes:** Attempt ordering and error handling determine load behavior; pinning for prevent-unload has lifecycle implications.

### `sources/desktop/qtbase/src/corelib/plugin/qmachparser.cpp`
- **Purpose:** Parse Mach-O (including fat binaries) to locate `qtmetadata` section.
- **Key symbols/config:** `QMachOParser::parse`, `isEncrypted`, `IncludeValidityChecks`, CPU/type checks (`my_cputype`, `my_magic`).
- **Dependencies/integration:** Uses `<mach-o/*>` headers and `QPluginMetaData::MagicString`; called by `qlibrary.cpp`.
- **Risks/study notes:** Critical parser; encryption path intentionally defers full validation until load; careful bounds checks around load commands/sections.

### `sources/desktop/qtbase/src/corelib/plugin/qmachparser_p.h`
- **Purpose:** Private declaration of Mach-O parser API.
- **Key symbols/config:** `QMachOParser::parse(const char*, ulong, QString*)`, guarded by `Q_OF_MACH_O`.
- **Dependencies/integration:** Used by `qlibrary.cpp`.
- **Risks/study notes:** Internal-only and platform-scoped.

### `sources/desktop/qtbase/src/corelib/plugin/qplugin.h`
- **Purpose:** Defines plugin metadata format, static plugin registration, and export/import macros.
- **Key symbols/config:** `QPluginMetaData`, `MagicString`, `Header`, `ElfNoteHeader`, `QPluginMetaDataV2`, `Q_IMPORT_PLUGIN`, `QT_MOC_EXPORT_PLUGIN*`.
- **Dependencies/integration:** Consumed by plugin binaries, `moc`-generated exports, and runtime parsers/loaders.
- **Risks/study notes:** ABI/layout-sensitive structures; section attributes differ by platform/compiler, so metadata discoverability depends on exact macro behavior.

### `sources/desktop/qtbase/src/corelib/plugin/qplugin.qdoc`
- **Purpose:** Documentation for plugin-definition macros.
- **Key symbols/config:** Docs for `Q_DECLARE_INTERFACE`, `Q_PLUGIN_METADATA`, `Q_IMPORT_PLUGIN`.
- **Dependencies/integration:** User-facing guidance aligns with runtime loader expectations.
- **Risks/study notes:** Not executable, but mismatch between docs and macro/runtime behavior can create integration confusion.

### `sources/desktop/qtbase/src/corelib/plugin/qplugin_p.h`
- **Purpose:** Private plugin metadata key schema and parsed metadata container.
- **Key symbols/config:** `QtPluginMetaDataKeys`, `QT_PLUGIN_FOREACH_METADATA`, arch requirement decoders, `QPluginParsedMetaData`.
- **Dependencies/integration:** Parsed by `QFactoryLoader`/`QLibrary`; bridges raw CBOR metadata to queryable values.
- **Risks/study notes:** Versioned arch-level decoding is compatibility-critical; errors are represented by storing an error string in `QCborValue`.

### `sources/desktop/qtbase/src/corelib/plugin/qpluginloader.cpp`
- **Purpose:** Public plugin-loader class implementation (find, validate, load, instantiate plugins).
- **Key symbols/config:** `QPluginLoader`, `locatePlugin`, `defaultLoadHints=PreventUnloadHint`, static plugin registry (`qRegisterStaticPluginFunction`).
- **Dependencies/integration:** Built atop `QLibraryPrivate`; interacts with `QCoreApplication::libraryPaths()` and `QStaticPlugin`.
- **Risks/study notes:** Runtime behavior depends on file discovery order and plugin-state checks; unload semantics tied to shared `QLibraryPrivate` refcounts.

### `sources/desktop/qtbase/src/corelib/plugin/qpluginloader.h`
- **Purpose:** Public `QPluginLoader` API declaration.
- **Key symbols/config:** `instance`, `metaData`, `load/unload`, `setFileName`, `loadHints`, static plugin queries.
- **Dependencies/integration:** Uses `QLibrary` hints and `QStaticPlugin`.
- **Risks/study notes:** API differs when `QT_CONFIG(library)` is off (reduced static-only facade).

### `sources/desktop/qtbase/src/corelib/plugin/qsystemlibrary.cpp`
- **Purpose:** Windows-only loader for trusted/system search paths (avoids current-directory DLL search risk).
- **Key symbols/config:** `QSystemLibrary::load`, `qSystemDirectory`, `onlySystemDirectory` behavior.
- **Dependencies/integration:** Win32 `LoadLibraryExW`/`LoadLibrary`; optional app path and `PATH` enumeration.
- **Risks/study notes:** Security-focused alternative to generic `QLibrary`; search-order design intentionally narrows hijack surface.

### `sources/desktop/qtbase/src/corelib/plugin/qsystemlibrary_p.h`
- **Purpose:** Private wrapper class declaration for secure system library loading on Windows.
- **Key symbols/config:** `QSystemLibrary` constructors, `load`, `resolve`, static `load`.
- **Dependencies/integration:** Uses Win `HINSTANCE` and `GetProcAddress`.
- **Risks/study notes:** Lazy-load-on-resolve behavior can hide first-load failures until symbol lookup.

### `sources/desktop/qtbase/src/corelib/plugin/quuid.cpp`
- **Purpose:** QUuid parsing/formatting, generation (v3/v5/v7/random), RFC4122 conversion, streaming/debug support.
- **Key symbols/config:** `_q_uuidFromHex`, `uuidFromString` overloads, `createFromName`, `createUuid`, `createUuidV7`, `toString`, `toRfc4122`.
- **Dependencies/integration:** Uses hash APIs, RNG, endian helpers, OS-specific GUID creation on Windows.
- **Risks/study notes:** Data-parser critical path for string input; explicit truncation and validation reduce over-read risk; UUID version/variant bits are set manually and must remain RFC-aligned.

### `sources/desktop/qtbase/src/corelib/plugin/quuid.h`
- **Purpose:** Public QUuid type/API and inline byte/endianness conversions.
- **Key symbols/config:** `Variant`, `Version`, `StringFormat`, `Id128Bytes`, constructors/fromString/fromBytes/toBytes/toUInt128, comparison support.
- **Dependencies/integration:** Cross-platform GUID interop (Windows, Darwin), Qt endian/compare facilities.
- **Risks/study notes:** ABI-sensitive layout (`alignas(16)`, union members); conditional comparison behavior across Qt versions is a migration concern.

### `sources/desktop/qtbase/src/corelib/plugin/quuid_p.h`
- **Purpose:** Private helper for UUIDv7 construction from system clock + randomness.
- **Key symbols/config:** `createUuidV7_internal(...)`, timestamp/frac extraction, variant/version bit assignment.
- **Dependencies/integration:** Used by `QUuid::createUuidV7()` in `quuid.cpp`; relies on `QRandomGenerator`.
- **Risks/study notes:** Monotonicity is best-effort (fractional timestamp + random tail), not strict sequencing across threads/processes.

