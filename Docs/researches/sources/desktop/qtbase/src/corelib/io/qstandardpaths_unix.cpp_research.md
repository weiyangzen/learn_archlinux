# Research: sources/desktop/qtbase/src/corelib/io/qstandardpaths_unix.cpp

Source group: `group-014208-64ab9a088572`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/io/qstandardpaths_mac.mm`
- **Purpose:** macOS/iOS implementation of `QStandardPaths` for writable and searchable standard directories.
- **Important symbols/configuration:**
  - `pathForDirectory`, `searchPathDirectory`, `baseWritableLocation`.
  - `appendOrganizationAndApp` adds org/app suffix for app-scoped locations.
  - `QT_PLATFORM_UIKIT` branch provides iOS fallbacks for non-writable/non-existent user dirs.
  - `isTestModeEnabled()` rewrites under `~/.qttest`.
- **Dependencies:** Foundation (`NSSearchPathForDirectoriesInDomains`), CoreFoundation (`CFBundle*`, `CFURL*`), QtCore (`QDir`, `QCoreApplication`, `QCFType`).
- **Integration role:** Supplies platform-specific path roots used by higher-level Qt file/config/cache APIs.
- **Risks:**
  - Behavior changes if org/app name is empty (shared/global dirs).
  - `standardLocations()` may include bundle resources in app data lookups.
  - UIKit fallback paths are synthetic and may not exist until created by app logic.
- **Study notes:** Compare with Unix/Windows implementations for test-mode and app-scoping consistency.

## `sources/desktop/qtbase/src/corelib/io/qstandardpaths_ohos.cpp`
- **Purpose:** OpenHarmony (`ohos`) `QStandardPaths` backend.
- **Important symbols/configuration:**
  - `tryGetUserDirFromOhEnvironment` and cached template wrapper `tryGetCachedUserDirFromOhEnvironment`.
  - Maps many locations to `QOhosAppContext` properties (`filesDir`, `cacheDir`, `preferencesDir`).
  - Unsupported locations return empty string.
- **Dependencies:** Ohos environment C API (`OH_Environment_GetUser*Dir`), JS thread gateway (`QOhosJsThreadGateway::eval`), Qt OHOS private context classes.
- **Integration role:** Normalizes Qt standard locations to OHOS sandbox/app context directories.
- **Risks:**
  - Caching is static and process-lifetime; runtime directory changes won’t be reflected.
  - Several StandardLocation values are intentionally unsupported, so callers must handle empty paths.
- **Study notes:** Check caller assumptions that docs promise non-empty dirs; this backend explicitly deviates in comments.

## `sources/desktop/qtbase/src/corelib/io/qstandardpaths_unix.cpp`
- **Purpose:** Unix/XDG-compliant `QStandardPaths` implementation.
- **Important symbols/configuration:**
  - XDG env handling (`XDG_CACHE_HOME`, `XDG_CONFIG_HOME`, `XDG_DATA_HOME`, `XDG_STATE_HOME`, `XDG_RUNTIME_DIR`).
  - `checkXdgRuntimeDir` enforces ownership, non-symlink, and `0700`.
  - Optional `user-dirs.dirs` parsing (`QT_CONFIG(regularexpression)`).
  - `dirsList`, `xdgDataDirs`, `xdgConfigDirs` parse and dedupe colon-separated env vars.
- **Dependencies:** Qt file/env APIs, `QFileSystemEngine` metadata/stat, POSIX (`geteuid`, `mkdir`, errno).
- **Integration role:** Primary Unix path policy; feeds config/data/cache/runtime location resolution for the framework.
- **Risks:**
  - Security-sensitive runtime dir validation; misconfig leads to fallback under temp.
  - Relative XDG env values are ignored per spec (can surprise apps).
  - Regex-gated behavior means different build configs may resolve user dirs differently.
- **Study notes:** Runtime-dir logic is key for trusted IPC/socket placement; audit this first when debugging permissions issues.

## `sources/desktop/qtbase/src/corelib/io/qstandardpaths_win.cpp`
- **Purpose:** Windows `QStandardPaths` backend using Known Folders.
- **Important symbols/configuration:**
  - `writableSpecialFolderId` maps `StandardLocation` to `KNOWNFOLDERID`, with low-integrity alternate map.
  - `isProcessLowIntegrity` reads token integrity level.
  - `appendTestMode`, `appendOrganizationAndApp`, and config-location classifiers.
- **Dependencies:** Win32 APIs (`SHGetKnownFolderPath`, token APIs, folder IDs), QtCore.
- **Integration role:** Supplies per-user/per-machine lookup order for config/data/cache on Windows, including app dir fallbacks.
- **Risks:**
  - Low-integrity process routing to `LocalAppDataLow` materially changes storage path.
  - Config `standardLocations()` appends `ProgramData`, app directory, and `appdir/data`; search precedence matters.
- **Study notes:** Verify caller expectations about roaming vs local behavior (`AppDataLocation` vs local config/data).

## `sources/desktop/qtbase/src/corelib/io/qstorageinfo.cpp`
- **Purpose:** Public `QStorageInfo` API surface and shared logic/documentation.
- **Important symbols/configuration:**
  - Value-type API delegating to `QStorageInfoPrivate` (copy/move, `refresh`, getters).
  - `mountedVolumes()` and cached `root()` (`Q_GLOBAL_STATIC`).
  - Equality via `comparesEqual` compares `device` + `rootPath`.
- **Dependencies:** `qstorageinfo_p.h`, Qt metatype/debug infrastructure.
- **Integration role:** Stable cross-platform interface over per-OS storage backends.
- **Risks:**
  - Data is cached; stale values unless `refresh()` called.
  - Equality semantics depend on backend-populated `device/rootPath` quality.
- **Study notes:** Most platform behavior lives in `_linux/_mac/_win/_unix` files; this file is façade and contract.

## `sources/desktop/qtbase/src/corelib/io/qstorageinfo.h`
- **Purpose:** Public class declaration for `QStorageInfo`.
- **Important symbols/configuration:** API for path selection, capacity metrics, filesystem metadata, readiness/validity, root/mounted volumes; move-enabled, shared-data value type.
- **Dependencies:** QtCore types (`QDir`, `QByteArray`, `QExplicitlySharedDataPointer`, metatype).
- **Integration role:** Exposes storage introspection to all Qt users.
- **Risks:** `isRoot()` compares with `QStorageInfo::root()`, so correctness depends on backend root resolution.
- **Study notes:** Good entry point for API guarantees before inspecting private backend behavior.

## `sources/desktop/qtbase/src/corelib/io/qstorageinfo_linux.cpp`
- **Purpose:** Linux-specific `QStorageInfoPrivate` implementation with `/proc/self/mountinfo` parsing and label retrieval.
- **Important symbols/configuration:**
  - `doParseMountInfo`, `tokenizeLine`, `parseMangledPath`, `deviceNumber`.
  - Mount matching via `statx(..., STATX_MNT_ID)` when available; fallback parent-path heuristic.
  - Label retrieval via `FS_IOC_GETFSLABEL` then `/dev/disk/by-label` fallback (decoded with `decodeFsEncString`).
- **Dependencies:** Linux syscalls/APIs (`statfs64`, `statx`, `ioctl`, `mountinfo`), Qt private Unix helpers.
- **Integration role:** Most complete Unix backend: resolves mountpoint/device/subvolume accurately and filters pseudo-filesystems.
- **Risks:**
  - Complex parsing and fallback logic; malformed mountinfo or unusual mount stacks can degrade accuracy.
  - Android-specific guard disables `statx` in some builds.
  - Label mapping via device IDs can fail for anonymous/virtualized device patterns.
- **Study notes:** Critical functions for correctness are `doStat()` mount selection and `mountedVolumes()` filtering.

## `sources/desktop/qtbase/src/corelib/io/qstorageinfo_linux_p.h`
- **Purpose:** Linux-private declarations shared for mountinfo parsing/testing.
- **Important symbols/configuration:** `FilterMountInfo` enum and `doParseMountInfo` declaration (`Q_AUTOTEST_EXPORT` when internal build).
- **Dependencies:** `qstorageinfo_p.h`, `sys/sysmacros.h`.
- **Integration role:** Small ABI/private seam enabling parser reuse and tests.
- **Risks:** Comment typo says `shouldIncludefs()`; implementation uses `shouldIncludeFs` (naming drift in docs/comments).
- **Study notes:** Useful pivot for locating parser unit tests and internal API exposure rules.

## `sources/desktop/qtbase/src/corelib/io/qstorageinfo_mac.cpp`
- **Purpose:** macOS `QStorageInfoPrivate` backend using CFURL volume properties plus POSIX `statfs`.
- **Important symbols/configuration:**
  - `initRootPath` via `retrieveUrlProperties(true)` to normalize to volume URL root.
  - `retrievePosixInfo` for device/type/read-only/block size.
  - `mountedVolumes()` via `CFURLEnumeratorCreateForMountedVolumes`.
- **Dependencies:** CoreFoundation URL/property APIs, `statfs`, Qt mac wrappers (`QCFType/QCFString`).
- **Integration role:** Bridges Apple volume metadata and POSIX metrics into `QStorageInfo`.
- **Risks:** Relies on CF resource property retrieval success; failures leave partial metadata.
- **Study notes:** `bytesFree` is set equal to `bytesAvailable` here; differs from Linux semantics where values may differ.

## `sources/desktop/qtbase/src/corelib/io/qstorageinfo_p.h`
- **Purpose:** Cross-platform private data model and per-OS hooks for `QStorageInfo`.
- **Important symbols/configuration:**
  - `QStorageInfoPrivate` fields (`rootPath`, `device`, `subvolume`, capacity, flags).
  - OS-specific method sets under preprocessor branches.
  - Unix helper `isParentOf` and mount filter heuristic `shouldIncludeFs`.
- **Dependencies:** QtCore private headers, platform detection.
- **Integration role:** Central contract each platform backend implements.
- **Risks:** `shouldIncludeFs` is heuristic and may hide mounts users expect (by design).
- **Study notes:** Read this before OS backends to understand required fields and invariants.

## `sources/desktop/qtbase/src/corelib/io/qstorageinfo_stub.cpp`
- **Purpose:** Stub fallback backend when platform support is unimplemented.
- **Important symbols/configuration:** `Q_UNIMPLEMENTED()` in `initRootPath`, `doStat`, `mountedVolumes`.
- **Dependencies:** `qstorageinfo_p.h`.
- **Integration role:** Build-time placeholder to keep API linkable on unsupported targets.
- **Risks:** Always non-functional; callers must tolerate invalid/empty outputs.
- **Study notes:** Presence indicates porting gap for target platform.

## `sources/desktop/qtbase/src/corelib/io/qstorageinfo_unix.cpp`
- **Purpose:** Non-Linux Unix backend (BSD/Solaris/Hurd/Haiku/etc.) for `QStorageInfo`.
- **Important symbols/configuration:**
  - `QStorageIterator` per-OS mount enumeration abstraction.
  - `initRootPath` longest-parent mount matching.
  - `retrieveVolumeInfo` via `statfs/statvfs` variants and compile-time flags for struct differences.
- **Dependencies:** OS-specific mount APIs (`getmntinfo`, `getmntent`, `mnttab`, Haiku volume APIs), Qt Unix helpers.
- **Integration role:** Portable fallback for Unix family outside Linux-specialized path.
- **Risks:**
  - Broad preprocessor matrix; behavior differs by OS macros and available fields.
  - Some iterator implementations don’t provide subvolume/options.
- **Study notes:** Compare with Linux backend to see where mountinfo/statx improvements are unavailable.

## `sources/desktop/qtbase/src/corelib/io/qstorageinfo_win.cpp`
- **Purpose:** Windows `QStorageInfoPrivate` implementation.
- **Important symbols/configuration:**
  - `canonicalPath` and `initRootPath` (volume path normalization, drive-root optimization).
  - `retrieveVolumeInfo`, `retrieveDiskFreeSpace`, `mountedVolumes` (`GetLogicalDrives`).
  - Block size probing via `IOCTL_STORAGE_QUERY_PROPERTY` fallback to `NtQueryVolumeInformationFile`.
- **Dependencies:** Win32 + NT native APIs, Qt filesystem helpers.
- **Integration role:** Populates `QStorageInfo` fields for Windows volumes and network shares.
- **Risks:**
  - Network/remote path handling complexity (`WNetGetUniversalName`).
  - Native API fallbacks are brittle across restricted environments.
- **Study notes:** Error-mode changes (`SetErrorMode`) prevent modal OS dialogs during probing.

## `sources/desktop/qtbase/src/corelib/io/qtemporarydir.cpp`
- **Purpose:** `QTemporaryDir` implementation for secure unique temp directory lifecycle.
- **Important symbols/configuration:**
  - `QTemporaryDirPrivate::create` loops up to 256 attempts with owner-only `rwx` perms.
  - Default template: `<temp>/<app-or-qt_temp>-XXXXXX`.
  - Auto-remove on destruction via recursive delete.
- **Dependencies:** `QTemporaryFileName`, `QFileSystemEngine::mkdir`, `QDir::removeRecursively`.
- **Integration role:** Safe temp workspace primitive used by apps/tests/tools.
- **Risks:**
  - `removeRecursively` can fail with read-only contents; warning logged.
  - `filePath()` rejects absolute names only; caller still responsible for path hygiene (`..` not normalized).
- **Study notes:** Distinct from `QTemporaryFile`: directory is created at construction, not open-time.

## `sources/desktop/qtbase/src/corelib/io/qtemporarydir.h`
- **Purpose:** Public API declaration for `QTemporaryDir`.
- **Important symbols/configuration:** move-only semantics, `isValid/errorString`, `autoRemove`, `path/filePath/remove`.
- **Dependencies:** QtCore (`QDir`, `QScopedPointer` includes), gated by `QT_CONFIG(temporaryfile)`.
- **Integration role:** Header contract for temporary directory management.
- **Risks:** No copy semantics; moved-from instances carry null private pointer state.
- **Study notes:** `swap`/move support is noexcept, suitable for container/RAII patterns.

## `sources/desktop/qtbase/src/corelib/io/qtemporaryfile.cpp`
- **Purpose:** `QTemporaryFile` and engine internals for secure temp file creation, reopen, optional unnamed-file flow.
- **Important symbols/configuration:**
  - `QTemporaryFileName` parses/maintains placeholder region (`XXXXXX`).
  - `createFileFromTemplate` uses atomic create (`O_EXCL` / `CREATE_NEW`) with retries.
  - Linux unnamed temp (`O_TMPFILE`) path + later materialization via `linkat("/proc/self/fd/N", ...)`.
  - `QTemporaryFileEngine` custom close semantics (logical close seeks only; handle kept until destruction/remove).
  - `rename`/`renameOverwrite` enforce atomic behavior; no copy+delete fallback.
- **Dependencies:** Qt FS engine internals, OS syscalls/APIs, random generation.
- **Integration role:** Core safe-temp-file primitive; supports commit-style workflows and temporary persistence control.
- **Risks:**
  - Complex state machine (`filePathIsTemplate`, `filePathWasTemplate`, `unnamedFile`) can be error-prone.
  - Auto-remove still applies after rename unless explicitly disabled.
  - `createNativeFile` copies full content manually; large/streaming files may be expensive.
- **Study notes:** Security-critical pieces are atomic creation, no predictable names, and cross-filesystem rename constraints.

## `sources/desktop/qtbase/src/corelib/io/qtemporaryfile.h`
- **Purpose:** Public `QTemporaryFile` API declaration.
- **Important symbols/configuration:** file template API, `open()`, `autoRemove`, atomic `rename`/`renameOverwrite`, `createNativeFile`.
- **Dependencies:** Inherits `QFile`; QObject-enabled overload set when QObject is available.
- **Integration role:** Exposes temporary file semantics and safe rename behavior to users.
- **Risks:** Hides some base `QFile` methods (intentional API surface differences).
- **Study notes:** `open()` default is read-write temporary creation; filename undefined until opened/materialized.

## `sources/desktop/qtbase/src/corelib/io/qtemporaryfile_p.h`
- **Purpose:** Private internals for temporary file naming/engine behavior.
- **Important symbols/configuration:**
  - `QTemporaryFileName` generator metadata (`path/pos/length`).
  - `QTemporaryFilePrivate` tracks template and engine reset/materialization.
  - `QTemporaryFileEngine` flags (e.g., `Win32NonShared`) and unnamed-file support gate (`LINUX_UNNAMED_TMPFILE`).
- **Dependencies:** Qt private filesystem/file engine headers, Linux `O_TMPFILE` feature checks.
- **Integration role:** Internal abstraction layer implementing public `QTemporaryFile` guarantees.
- **Risks:** Private API may change between Qt versions; not safe for external dependency.
- **Study notes:** Macro gate for unnamed tmpfile support has libc/kernel correctness guard (`O_TMPFILE & O_DIRECTORY`).

