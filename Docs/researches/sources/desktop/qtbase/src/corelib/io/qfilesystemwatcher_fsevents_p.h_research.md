# Research: sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_fsevents_p.h

Source group: `group-014203-9db4d8f30a28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemengine_unix.cpp`
- **Purpose**: Unix-side implementation of `QFileSystemEngine` core operations: stat/metadata fill, path canonicalization/absolute resolution, link handling, mkdir/rmdir/mkpath/rmpath, rename/remove/permissions/timestamps, temp/home/current paths, Linux clone/copy fast paths, and freedesktop trash move.
- **Important symbols/config**: `fillMetaData(...)` overloads, `flagsFromStMode`, `GetFileTimes::*`, `qt_statx/qt_lstatx/qt_fstatx`, `cloneFile`, `createDirectoryWithParents`, `SupportsHardlinking`, `FreeDesktopTrashOperation`; heavy `#if` branches for Darwin/Linux/VxWorks/Android/OHOS/WASM.
- **Dependencies**: POSIX syscalls (`stat*`, `access`, `link`, `rename`, `ioctl`, `sendfile`, `copy_file_range`, `futimens`), Darwin CoreFoundation/UTType APIs, `QStorageInfo`, `QStandardPaths`, `QUrl`, `QTemporaryFileName`.
- **Integration role**: Backend that feeds `QFileInfo`, `QFile`, `QDir`, and watcher/iterator layers with normalized metadata and file-operation semantics on Unix-like targets.
- **Risks**: OS-specific edge behavior (Android `statx` disabled, Darwin `realpath` existence bug workaround), rename race when falling back to `::rename`, complex trash protocol correctness, symlink/hidden/package handling divergence, many errno-dependent branches.
- **Study notes**: Read in this order: `fillMetaData(entry,...)` state machine -> `fillFromStatBuf/fillFromStatxBuf` -> link/canonical path helpers -> rename/clone/trash flows; track `knownFlagsMask` vs `entryFlags` carefully.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemengine_win.cpp`
- **Purpose**: Windows implementation of `QFileSystemEngine`: metadata lookup, links/reparse points, canonical/absolute paths, IDs, ACL-based permission mapping, mkdir/rmdir/mkpath, rename/copy/remove, recycle-bin move, and path roots/temp/home/current.
- **Important symbols/config**: `QNativeFilePermissions`, `QAuthzResourceManager`, `QAuthzClientContext`, `fillPermissions`, `fillMetaData(...)`, `readSymLink`, `readLink`, `fileIdWin8`, `moveFileToTrash`; toggles via `QT_CONFIG(fslibs)` and `qEnableNtfsPermissionChecks()`.
- **Dependencies**: Win32 API (`GetFileAttributesEx`, `FindFirstFileEx`, `GetNamedSecurityInfo`, `Authz*`, `MoveFileEx`, `DeleteFile`, `CreateDirectory`, COM `IShellLink`/`IFileOperation`, UNC share APIs `NetShareEnum`).
- **Integration role**: Defines Windows semantics used by Qt IO classes, including compatibility fallbacks for UNC/drive roots, legacy `.lnk` shortcuts, and reparse-point handling.
- **Risks**: ACL translation complexity (POSIX-like bits vs Windows ACE semantics), fallback behavior differences when NTFS checks disabled, UNC corner cases, COM/recycle path variability, and path normalization subtleties (`\\?\` prefixes, trailing spaces).
- **Study notes**: Focus on `fillMetaData(entry,...)` plus `fillPermissions(...)`; then inspect link-resolution functions and file-op methods to understand behavior differences from Unix.

### `sources/desktop/qtbase/src/corelib/io/qfilesystementry.cpp`
- **Purpose**: Value type for lazily converting and parsing paths between Qt internal format and native OS format.
- **Important symbols/config**: `resolveFilePath`, `resolveNativeFilePath`, `findLastSeparator`, `findFileNameSeparators`, `isAbsolute/isRelative`, Windows helpers `removeUncOrLongPathPrefix`, `isDriveRootPath`.
- **Dependencies**: `QDir` separator conversion/cleaning, `QFSFileEnginePrivate::longFileName` (Windows), `QFile::encodeName/decodeName`.
- **Integration role**: Core path carrier used throughout filesystem engine, iterators, metadata, and watcher implementations.
- **Risks**: Platform-conditional parsing paths, dot/separator cached indices (`qint16` fields), UNC-relative handling on Windows, subtle filename/suffix extraction edge cases.
- **Study notes**: Verify how lazy fields initialize (`Uninitialized`) and how methods alter behavior for drive letters/UNC vs POSIX roots.

### `sources/desktop/qtbase/src/corelib/io/qfilesystementry_p.h`
- **Purpose**: Private declaration of `QFileSystemEntry` API and cached-path internals.
- **Important symbols/config**: `NativePath` alias (`QByteArray` Unix, `QString` Windows), marker structs `FromNativePath`/`FromInternalPath`, cached indices fields.
- **Dependencies**: QtCore string/bytearray primitives and private global header.
- **Integration role**: Shared contract between filesystem engine/iterators and path parsing logic.
- **Risks**: Private ABI, mutable cache fields in const methods, platform-dependent native type assumptions.
- **Study notes**: Keep this header aligned mentally with implementation caching behavior in `qfilesystementry.cpp`.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemiterator_p.h`
- **Purpose**: Cross-platform iterator abstraction for directory traversal with platform-specific state.
- **Important symbols/config**: `advance()` returning `std::optional<QDirEntryInfo>`, Unix `DirPtr` unique_ptr deleter, Windows handle/UNC fallback fields.
- **Dependencies**: `QDirEntryInfo`, `QFileSystemEntry`, `QFileSystemMetaData`, platform dir APIs via `qplatformdefs`.
- **Integration role**: Internal traversal primitive used by higher-level listing APIs.
- **Risks**: Divergent platform state machines and error reporting.
- **Study notes**: Compare this layout directly to `qfilesystemiterator_unix.cpp` and `_win.cpp` to map fields to runtime behavior.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemiterator_unix.cpp`
- **Purpose**: Unix implementation of directory iteration via `opendir/readdir`.
- **Important symbols/config**: Constructor opens `QT_OPENDIR`, `advance()` decodes UTF-8 names using `QStringDecoder`, fills metadata from `dirent`.
- **Dependencies**: POSIX `readdir`, `errno`, `qplatformdefs` wrappers, `QFileSystemMetaData::fillFromDirEnt`.
- **Integration role**: Produces `QDirEntryInfo` records with partial metadata for fast directory listing.
- **Risks**: Encoding failures (`EILSEQ`), dirent name length handling (`strlen` on flexible `d_name`), platform-specific normalization on Darwin.
- **Study notes**: Pay attention to EOF-vs-error `errno` handling and why metadata is opportunistically derived from `dirent`.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemiterator_win.cpp`
- **Purpose**: Windows directory iterator via `FindFirstFileEx/FindNextFile`, with UNC-share fallback and optional directories-only mode.
- **Important symbols/config**: `uncFallback`, `uncShares`, `onlyDirs`, `.lnk` target handling for directory links.
- **Dependencies**: Win32 find APIs, `QFileSystemEngine::uncListSharesOnServer`, metadata fill from `WIN32_FIND_DATA`.
- **Integration role**: Windows fast path for enumerating entries and initial metadata in listing APIs.
- **Risks**: UNC fallback assumptions, global `bool done` artifact, `.lnk` special-casing differences from reparse links, potential behavior drift across Windows versions.
- **Study notes**: Trace constructor path rewrite -> first `FindFirstFileEx` call -> fallback branch for `\\?\UNC\...`.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemmetadata_p.h`
- **Purpose**: Private metadata container/flags model (`QFileSystemMetaData`) used across filesystem operations.
- **Important symbols/config**: `MetaDataFlag` bitmask taxonomy (permissions/type/attributes/times/IDs), `knownFlagsMask` vs `entryFlags`, platform fill helpers (`fillFromStat*`, `fillFromFindData`).
- **Dependencies**: Qt date/time types, `qplatformdefs`, optional `statx`/Windows structs.
- **Integration role**: Canonical internal representation for file attributes consumed by `QFileInfo`-related logic.
- **Risks**: Overlapping bit positions for platform-specific flags (`AliasType` vs `WinLnkType`), correctness depends on precise known/unknown mask management.
- **Study notes**: Understand flag groups first, then inspect inline platform conversions to avoid misreading partial metadata as authoritative.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher.cpp`
- **Purpose**: Public watcher orchestration: chooses backend engine, routes add/remove operations, updates watched path sets, emits user-facing signals.
- **Important symbols/config**: `QFileSystemWatcherPrivate::createNativeEngine`, `initPollerEngine`, `addPaths/removePaths`, Windows removable-drive handling hooks.
- **Dependencies**: Backend engines (`inotify`, `kqueue`, `fsevents`, `win`, polling), Qt object/signals infrastructure.
- **Integration role**: Central glue between API class `QFileSystemWatcher` and platform-specific watcher engines.
- **Risks**: Event races (path removed before signal delivery), backend fallback behavior, system resource limits, per-platform semantics mismatch.
- **Study notes**: Read `addPaths` engine-selection lambda and private `fileChanged/directoryChanged` filtering to understand dedup/removal semantics.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher.h`
- **Purpose**: Public API declaration for file/directory watch registration and change signals.
- **Important symbols/config**: `addPath(s)`, `removePath(s)`, `files()`, `directories()`, signals with `QPrivateSignal`.
- **Dependencies**: QObject and Qt signal system.
- **Integration role**: Stable front-door API wrapping private engine mechanisms.
- **Risks**: API-level expectations can hide backend limits/differences.
- **Study notes**: Pair with implementation docs in `qfilesystemwatcher.cpp` for semantics on rename/remove and watch limits.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_fsevents.mm`
- **Purpose**: macOS FSEvents backend implementing watcher engine with stream restart and rescan logic.
- **Important symbols/config**: `QFseventsFileSystemWatcherEngine`, `WatchingState`, `processEvent`, `startStream/stopStream/restartStream`, `scanForDirEntries`, `derefPath`.
- **Dependencies**: CoreServices FSEvents, GCD dispatch queue, POSIX stat calls, Qt mutex/signals.
- **Integration role**: Native scalable watcher backend for macOS, selected by `QFileSystemWatcherPrivate`.
- **Risks**: Coalesced/drop event handling requires rescans; restart logic complexity; canonical-path normalization and reference counting bugs could desync watch state.
- **Study notes**: Examine path refcount model (`watchedPaths`) and restart-on-`MustScanSubDirs` flow first.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_fsevents_p.h`
- **Purpose**: Private declaration of FSEvents watcher engine and its internal state structures.
- **Important symbols/config**: `Info`, `DirInfo`, `WatchingState`, slots/signals for queued emit and stream restart.
- **Dependencies**: CoreServices types, dispatch queue, Qt containers/mutex.
- **Integration role**: Defines data model used by macOS watcher implementation.
- **Risks**: State consistency across `watchedFiles`/`watchedDirectories`/`watchedPaths` is critical.
- **Study notes**: Keep structure relationships in mind when reading add/remove/restart code in `.mm`.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_inotify.cpp`
- **Purpose**: Linux/QNX inotify backend: create watcher FD, add/remove watches, consume inotify events, emit Qt change signals.
- **Important symbols/config**: `QInotifyFileSystemWatcherEngine::create`, `addPaths/removePaths`, `readFromInotify`, fallback syscall definitions under `QT_NO_INOTIFY`.
- **Dependencies**: inotify syscalls/APIs, `ioctl(FIONREAD)`, `QSocketNotifier`, `QHash/QMultiHash`.
- **Integration role**: Primary Linux native watcher backend.
- **Risks**: Event coalescing by watch descriptor, rename/delete semantics, multiple paths per same wd handling, architecture-specific fallback syscall constants.
- **Study notes**: Review mapping strategy `pathToID` + `idToPath` and delete/move cleanup branch in `readFromInotify()`.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_inotify_p.h`
- **Purpose**: Private declaration for inotify watcher engine.
- **Important symbols/config**: fd storage, bidirectional mappings, socket notifier slot.
- **Dependencies**: Qt containers and watcher base class.
- **Integration role**: Contract used by inotify implementation and watcher orchestrator.
- **Risks**: Mapping consistency required to avoid leaked watches or wrong signal targets.
- **Study notes**: Minimal header; implementation carries most complexity.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_kqueue.cpp`
- **Purpose**: BSD-style `kqueue` watcher backend for file/directory change notifications.
- **Important symbols/config**: `addPaths/removePaths`, `readFromKqueue`, vnode event mask (`NOTE_DELETE/WRITE/EXTEND/ATTRIB/RENAME/REVOKE`), ID sign trick (`-fd` for dirs).
- **Dependencies**: `kqueue/kevent`, POSIX open/fstat/close, Qt notifier and containers.
- **Integration role**: Native backend for FreeBSD/NetBSD/OpenBSD/UIKit targets where selected.
- **Risks**: FD consumption per watched path, path-to-fd mapping correctness, event interpretation differences across BSDs.
- **Study notes**: Understand fd sign encoding and one-shot removal handling on delete/rename/revoke.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_kqueue_p.h`
- **Purpose**: Private declaration of kqueue watcher engine.
- **Important symbols/config**: `kqfd`, `pathToID`, `idToPath`, notifier slot.
- **Dependencies**: Qt containers/socket notifier; forward `kevent`.
- **Integration role**: Type contract for kqueue backend.
- **Risks**: Header itself low risk; runtime risks sit in mapping and fd lifecycle.
- **Study notes**: Use with `.cpp` to track ownership/cleanup paths.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_p.h`
- **Purpose**: Private base interfaces and private data holder for watcher subsystem.
- **Important symbols/config**: abstract `QFileSystemWatcherEngine` (`addPaths/removePaths`, signals), `QFileSystemWatcherPrivate` (`native`, `poller`, watched lists, Windows temp removed paths).
- **Dependencies**: QObjectPrivate, QStringList/QHash.
- **Integration role**: Core extension point that unifies all watcher backends under one API.
- **Risks**: Engine contract violations can surface as inconsistent `files/directories` lists and missed signals.
- **Study notes**: This file is the architectural anchor for all backend implementations.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_polling.cpp`
- **Purpose**: Portable fallback watcher backend using periodic `QFileInfo` comparisons.
- **Important symbols/config**: `PollingInterval` (`1s`, `10ms` in autotest override), timer-driven `timerEvent`, add/remove path bookkeeping.
- **Dependencies**: `QBasicTimer`, `QFileInfo`, `QScopeGuard`, watcher base class.
- **Integration role**: Non-native fallback when platform backends are unavailable or bypassed.
- **Risks**: Latency and overhead from polling; can miss very short-lived transient changes between ticks.
- **Study notes**: Event semantics depend on `FileInfo` snapshot comparison rather than kernel events.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_polling_p.h`
- **Purpose**: Private declaration of polling backend and its internal snapshot class.
- **Important symbols/config**: nested `FileInfo` (owner/group/perms/mtime/directory entries), `QHash<QString, FileInfo>` maps, timer override.
- **Dependencies**: `QDirListing` for directory content snapshots, Qt date/time/filesystem types.
- **Integration role**: Data model that defines what constitutes “changed” in polling mode.
- **Risks**: Change detection granularity tied to selected attributes and directory listing consistency.
- **Study notes**: `FileInfo::operator!=` is key to polling behavior; it compares both metadata and directory entry lists.

