# Research: sources/desktop/qtbase/src/corelib/io/qstandardpaths_android.cpp

Source group: `group-014207-774ad2692d26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/io/qsavefile.cpp`
- **Purpose:** Implements `QSaveFile` safe-write semantics: write to temp file, then atomic replace on `commit()`, with tracked write/flush/permission errors.
- **Important symbols/config:** `QSaveFilePrivate::open()`, `QSaveFile::commit()`, `cancelWriting()`, `writeData()`, `setDirectWriteFallback()`, `useTemporaryFile`, `directWriteFallback`, `finalPermissions`, `finalFileName` symlink resolution, `QTemporaryFileEngine::Win32NonShared`.
- **Dependencies:** `QFileDevice`, `QAbstractFileEngine`, `QTemporaryFileEngine`, `QFileInfo`, `QDir`, platform guards (`Q_OS_WIN`, `Q_OS_ANDROID`, `Q_OS_UNIX`).
- **Integration role:** Core durability primitive used by higher-level writers (notably `QSettings` sync path) to avoid torn writes.
- **Risks:** Direct-write fallback drops atomicity and makes `cancelWriting()` ineffective; edge-case behavior differs for ADS (`:`) on Windows, `content://` on Android, and non-regular targets; permission handling depends on platform behavior.
- **Study notes:** Error model is “first write failure sticks” (`writeError`), then `commit()` merges close/flush/write status before rename/remove decisions.

### `sources/desktop/qtbase/src/corelib/io/qsavefile.h`
- **Purpose:** Public API for safe file saves.
- **Important symbols/config:** `open(WriteOnly...)`, `commit()`, private `close()` (fatal if called), `cancelWriting()`, `directWriteFallback`, filesystem-path overloads behind `QT_CONFIG(cxx17_filesystem)`.
- **Dependencies:** Inherits `QFileDevice`; gated by `QT_CONFIG(temporaryfile)`.
- **Integration role:** Contract surface for atomic-save behavior used across QtCore clients.
- **Risks:** API permits fallback mode that intentionally weakens guarantees; misuse risk if callers expect `close()` like `QFile`.
- **Study notes:** Header encodes policy strongly: “commit replaces close”.

### `sources/desktop/qtbase/src/corelib/io/qsavefile_p.h`
- **Purpose:** Private state container for `QSaveFile`.
- **Important symbols/config:** `fileName`, `finalFileName`, optional `finalPermissions`, `writeError`, `useTemporaryFile`, `directWriteFallback`, `open(mode)`.
- **Dependencies:** `QFileDevicePrivate`, `std::optional`.
- **Integration role:** Holds lifecycle/error flags consumed by public methods in `.cpp`.
- **Risks:** Internal-only ABI; fields are correctness-critical for atomic/non-atomic branch behavior.
- **Study notes:** `finalPermissions` being optional is key to preserving existing perms vs probing new-file perms.

### `sources/desktop/qtbase/src/corelib/io/qsettings.cpp`
- **Purpose:** Main cross-platform `QSettings` engine for key/value persistence, fallback layering, INI/custom-format parsing/serialization, locking, and sync.
- **Important symbols/config:** `QConfFile`, `QSettingsPrivate`, `QConfFileSettingsPrivate`; global caches (`usedHash`, `unusedCache`), `settingsGlobalMutex`; `atomicSyncOnly`; INI codec/escaping pipeline (`iniEscaped*`, `iniUnescaped*`, `readIni*`, `writeIniFile`); path initialization (`setPath`, XDG/QStandardPaths logic).
- **Dependencies:** `QFile/QFileInfo/QDir`, `QTemporaryFile`, `QSaveFile` + `QLockFile` (non-bootstrapped), `QStandardPaths`, `QDataStream`, platform switches (Unix/Win/macOS/WASM/Android).
- **Integration role:** Central backend for most `QSettings` APIs; coordinates read merge from multiple scopes and write to primary scope.
- **Risks:** Parser complexity (quote/escape/state machine) is sensitive to malformed INI; concurrency correctness depends on advisory lock and directory capabilities; disabling atomic sync can allow corruption; custom read/write funcs shift trust to caller code.
- **Study notes:** Write path is “read/merge/rewrite whole file”; lazy section parsing (`unparsedIniSections`) optimizes reads while preserving ordering metadata.

### `sources/desktop/qtbase/src/corelib/io/qsettings.h`
- **Purpose:** Public `QSettings` API declaration (formats, scope, CRUD/group/array operations, sync and status).
- **Important symbols/config:** `Status`, `Format` (native/ini/registry/wasm/custom), `Scope`, `setAtomicSyncRequired()`, `registerFormat()`, `setPath()`, `QAnyStringView` overloads.
- **Dependencies:** `QObject` (or non-`QObject` mode), `QVariant`, `QMap`.
- **Integration role:** Stable façade over platform/private backends.
- **Risks:** Behavior varies by format/platform (case sensitivity, storage medium, typing); callers can misinterpret portability guarantees.
- **Study notes:** API exposes both deferred writes and explicit `sync()`; status is first-error oriented.

### `sources/desktop/qtbase/src/corelib/io/qsettings_mac.cpp`
- **Purpose:** macOS/iOS native backend (`CFPreferences`) and plist read/write helpers for `QConfFileSettingsPrivate`.
- **Important symbols/config:** `QMacSettingsPrivate`, `macKey/qtKey` slash-dot-middot rotation, `macValue/qtValue` type bridge, `comify()` organization→domain, domain search order arrays, `readPlistFile()/writePlistFile()`.
- **Dependencies:** CoreFoundation (`CFPreferences`, property lists), Qt mac helpers (`qcore_mac_p.h`), `QDateTime`.
- **Integration role:** Implements `QSettingsPrivate::create()` native path on Darwin; also provides plist parsing for file-based mode.
- **Risks:** Type conversion subtleties (byte arrays vs encoded strings, timezone semantics for `QDateTime`); fallback domain construction may surprise naming/layout.
- **Study notes:** Fallback search spans user/system + app/suite/any-application + current/any host.

### `sources/desktop/qtbase/src/corelib/io/qsettings_p.h`
- **Purpose:** Internal model and abstractions for all `QSettings` backends.
- **Important symbols/config:** `QSettingsKey` (case/ordering behavior differs by platform macro), `QSettingsGroup`, `QConfFile`, abstract `QSettingsPrivate`, concrete `QConfFileSettingsPrivate`, parser/serializer static helpers.
- **Dependencies:** Core containers/threading (`QMap`, `QMutex`, `QStack`), optional `QObjectPrivate`.
- **Integration role:** Defines backend contract (`remove/set/get/children/sync/...`) and shared parsing/value-conversion logic.
- **Risks:** Compile-time macro `QT_QSETTINGS_ALWAYS_CASE_SENSITIVE_AND_FORGET_ORIGINAL_KEY_ORDER` changes semantics materially across platforms.
- **Study notes:** This header is the best map of architecture boundaries before diving into platform-specific `.cpp`.

### `sources/desktop/qtbase/src/corelib/io/qsettings_wasm.cpp`
- **Purpose:** WebAssembly-specific `QSettings` backends for `localStorage` and IndexedDB.
- **Important symbols/config:** `QWasmLocalStorageSettingsPrivate`, `QWasmIDBSettingsPrivate`, prefix scheme (`qt-v0-...`), main-thread JS calls via `qwasmglobal::runTaskOnMainThread`, cookie/JSPI gating with fallback to INI.
- **Dependencies:** Emscripten APIs (`val`, `emscripten_idb_*`), Qt wasm internals (`qstdweb_p.h`, `qwasmglobal_p.h`), `QConfFileSettingsPrivate`.
- **Integration role:** Overrides `QSettingsPrivate::create()` on WASM and maps formats to viable storage mechanisms.
- **Risks:** Storage availability tied to browser cookies and JSPI; synchronous localStorage limitations; IndexedDB temp-file bridge adds extra failure points.
- **Study notes:** LocalStorage backend emulates fallback hierarchy by checking multiple key prefixes.

### `sources/desktop/qtbase/src/corelib/io/qsettings_win.cpp`
- **Purpose:** Windows native registry backend for `QSettings`.
- **Important symbols/config:** `QWinSettingsPrivate`, `RegistryKey`, WOW64 view flags (`KEY_WOW64_32KEY/64KEY`), conversion helpers (`escapedKey/unescapedKey`, `keyPath/keyName`), registry CRUD and enumeration logic.
- **Dependencies:** Win32 Registry API (`Reg*`), Qt Windows helpers.
- **Integration role:** Implements native/Registry32/Registry64 formats, plus direct registry-path constructor handling.
- **Risks:** Registry type coercion and null-termination edge cases; permissions/access limitations; recursive delete behavior on groups can be destructive if key mapping misunderstood.
- **Study notes:** Write handle is first location only; reads walk fallback list unless disabled.

### `sources/desktop/qtbase/src/corelib/io/qstandardpaths.cpp`
- **Purpose:** Platform-agnostic shared `QStandardPaths` logic (`locate`, `locateAll`, executable search, display names, test-mode flag).
- **Important symbols/config:** `existsAsSpecified`, `fallbackPathVariable()`, Windows `PATHEXT` handling, `checkExecutable/searchExecutable`, static `qsp_testMode`.
- **Dependencies:** `QDir`, `QFileInfo`, environment (`PATH`), optional `_CS_PATH`/`_PATH_DEFPATH`.
- **Integration role:** Common layer used with per-platform `writableLocation/standardLocations` implementations.
- **Risks:** Executable resolution behavior depends on environment cleanliness and extension rules; `displayName` localization only when `QObject` available.
- **Study notes:** `findExecutable()` intentionally mirrors platform conventions (including Windows suffix probing).

### `sources/desktop/qtbase/src/corelib/io/qstandardpaths.h`
- **Purpose:** Public API for querying standard filesystem locations and executable lookup.
- **Important symbols/config:** `StandardLocation` enum (including `StateLocation`/`GenericStateLocation`), `locate`/`locateAll`, `findExecutable`, test-mode toggles.
- **Dependencies:** `QStringList`, `Q_GADGET`, flag ops.
- **Integration role:** Stable interface consumed by settings/cache/data path code (`QSettings` path init among others).
- **Risks:** Returned paths are platform/policy dependent; callers must not hardcode assumptions.
- **Study notes:** Header cleanly separates generic vs app-specific location categories.

### `sources/desktop/qtbase/src/corelib/io/qstandardpaths_android.cpp`
- **Purpose:** Android mapping for `QStandardPaths` using JNI and SDK-aware storage policy.
- **Important symbols/config:** Cached JNI path getters (`getFilesDir`, `getCacheDir`, `getExternalFilesDir`, public external dirs), `getSdkBasedExternalDir`, `testDir()` with test mode, API 30 scoped-storage branch.
- **Dependencies:** `QJniObject`, `QAndroidApplication`, Android `Environment` constants.
- **Integration role:** Provides Android `writableLocation`/`standardLocations` implementation behind shared API.
- **Risks:** Behavior differs pre/post Android 11; external/public paths may require permissions and may be inaccessible under scoped storage.
- **Study notes:** Caching is global and keyed by directory type; font path can be overridden by `QT_ANDROID_FONT_LOCATION`.

### `sources/desktop/qtbase/src/corelib/io/qstandardpaths_haiku.cpp`
- **Purpose:** Haiku OS implementation of `QStandardPaths`.
- **Important symbols/config:** `haikuStandardPath(s)`, `haikuAppStandardPath(s)` with org/app suffixing, mappings from `StandardLocation` to `find_directory`/`BPathFinder`.
- **Dependencies:** Haiku APIs (`FindDirectory.h`, `PathFinder.h`), `QCoreApplication` names for app-scoped paths.
- **Integration role:** Platform backend for path discovery on Haiku.
- **Risks:** Availability depends on Haiku directory APIs; app-specific suffixing depends on organization/app naming presence.
- **Study notes:** `standardLocations()` prepends writable path, then appends broader system/user candidates by category.

