# Research: sources/desktop/qtbase/src/corelib/io/qfilesystemengine_ohos.cpp

Source group: `group-014202-302292603d27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/io/qdiriterator.cpp`
- **Purpose:** Legacy `QDirIterator` implementation; now a compatibility wrapper around `QDirListing` (class is documented as deprecated).
- **Important symbols/config:** `toDirListingFlags()`, `QDirIteratorPrivate`, `skipToNextMatch()`, `advance()`, `QDirIterator::FollowSymlinks/Subdirectories`.
- **Dependencies:** `QDirListing`, `QDirPrivate` filter helpers, `QFileInfo`.
- **Integration role:** Preserves old iterator API semantics (`next()`, `hasNext()`, `fileInfo()`) while delegating traversal/filtering to newer listing infrastructure.
- **Risks:** Behavior compatibility edge case explicitly guarded (QTBUG-130142: calling `next()` at end returns empty instead of crashing); any `QDirListing` flag/filter behavior changes can surface here.

## FILE: `sources/desktop/qtbase/src/corelib/io/qdiriterator.h`
- **Purpose:** Public API declaration for deprecated one-way directory iterator.
- **Important symbols/config:** `IteratorFlag` enum (`NoIteratorFlags`, `FollowSymlinks`, `Subdirectories`), overload set of constructors, `nextFileInfo()` (since Qt 6.3).
- **Dependencies:** `QDir`, `QFileInfo`, pimpl `std::unique_ptr<QDirIteratorPrivate>`.
- **Integration role:** Stable façade for existing Qt users; friend access for `QDir`.
- **Risks:** API remains move-incompatible/copy-disabled and unsorted by design; future removal is signaled in docs.

## FILE: `sources/desktop/qtbase/src/corelib/io/qdirlisting.cpp`
- **Purpose:** Core implementation of modern `QDirListing` (Qt 6.8+) with STL-style input iterator semantics.
- **Important symbols/config:** `QDirListingPrivate`, `vector_stack`, `beginIterating()`, `advance()`, `checkAndPushDirectory()`, `matchesFilters(...)`, `visitedLinks` loop guard.
- **Dependencies:** `QAbstractFileEngineIterator`, `QFileSystemIterator`, `QDirEntryInfo`, `QRegularExpression` (optional), filesystem metadata/private engine APIs.
- **Integration role:** Main traversal/filter engine used directly by users and indirectly by deprecated `QDirIterator`.
- **Risks:** Complex filter matrix (`ResolveSymlinks`, `IncludeBrokenSymlinks`, `Exclude*`) has subtle cross-flag behavior; recursion + symlink following correctness depends on canonical path loop detection; perf sensitivity around `QFileInfo` conversions (fast path exists but only under specific flags).

## FILE: `sources/desktop/qtbase/src/corelib/io/qdirlisting.h`
- **Purpose:** Public API for `QDirListing`, iterator/sentinel types, and lightweight `DirEntry` accessor surface.
- **Important symbols/config:** `IteratorFlag` enum class (`ExcludeOther`, `ResolveSymlinks`, `Recursive`, `FollowDirSymlinks`, etc.), move-only `const_iterator`, `sentinel`.
- **Dependencies:** Qt core macros/flags, `QFileDevice::FileTime`, `QTimeZone`.
- **Integration role:** Defines the new directory iteration contract (single-pass C++20 input-iterator style).
- **Risks:** Iterator is intentionally single-pass and non-copyable; callers using classic STL algorithms may fail unless using `std::ranges`-style algorithms.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfile.cpp`
- **Purpose:** `QFile` behavior implementation: lifecycle, open/close paths, rename/copy/link/remove/trash operations, and error propagation.
- **Important symbols/config:** `QFilePrivate::engine()`, `openExternalFile(...)`, `file_already_open()`, `supportsMoveToTrash()`, `moveToTrash()`, `rename()` fallback logic, `QTemporaryFile`/`QSaveFile`-based copy path.
- **Dependencies:** `QFileDevice`, `QFSFileEngine`, `QFileSystemEngine`, `QTemporaryFile`, `QSaveFile`, platform macros.
- **Integration role:** High-level file API consumers use; delegates platform-sensitive operations to filesystem engine layer.
- **Risks:** Documented copy race (`exists` check before copy), case-change rename corner cases (Linux workaround path), sequential-file rename rejection, trash behavior varies by OS and permissions.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfile.h`
- **Purpose:** Public `QFile` class declaration and overload surface.
- **Important symbols/config:** `QFILE_MAYBE_EXPLICIT` (constructor explicitness toggle, Qt 6.9+ behavior), `QNtfsPermissionCheckGuard`, std::filesystem template overloads gated by `QT_CONFIG(cxx17_filesystem)`.
- **Dependencies:** `QFileDevice`, optional filesystem support, platform-specific NTFS helpers on Windows.
- **Integration role:** Entry point API used throughout Qt and user apps for file operations.
- **Risks:** Behavior/compile differences controlled by feature macros; overload resolution between `QString` and filesystem-path templates can affect call sites.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfile_p.h`
- **Purpose:** Private `QFilePrivate` declaration.
- **Important symbols/config:** `openExternalFile(...)` for adopted handles, `engine()` override, internal `copy(...)`, `fileName` storage.
- **Dependencies:** `QFileDevicePrivate`, `QAbstractFileEngine`.
- **Integration role:** Bridges public `QFile` API to engine-based backend and helper flows.
- **Risks:** Private header instability by design; changes can ripple across internals relying on friends (`QTemporaryFile`).

## FILE: `sources/desktop/qtbase/src/corelib/io/qfiledevice.cpp`
- **Purpose:** Core file-device implementation shared by `QFile`/`QSaveFile`-like classes: buffering, flush, positioning, mapping, permissions, timestamps.
- **Important symbols/config:** `QFileDevicePrivate::ensureFlushed()`, `writeBufferChunkSize` (`QFILE_WRITEBUFFER_SIZE`), `flush()`, `atEnd()`, `readData()/writeData()`, `map()/unmap()`, error setters.
- **Dependencies:** `QIODevice`, `QAbstractFileEngine`, `QFSFileEngine`, OS macros.
- **Integration role:** Mid-layer I/O mechanics between generic `QIODevice` and concrete filesystem engines.
- **Risks:** Const methods triggering flush via mutable state can surprise; `atEnd()`/`size()` semantics for pseudo-files (`/proc`) are non-intuitive; buffering mode affects correctness/perf expectations.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfiledevice.h`
- **Purpose:** Public `QFileDevice` API and enums.
- **Important symbols/config:** `FileError`, `Permission`, `FileHandleFlag`, `MemoryMapFlag`, `QFILE_MAYBE_NODISCARD` macro policy for `open()`.
- **Dependencies:** `QIODevice`, optional C++17 filesystem conversion helpers.
- **Integration role:** Base contract for file-like random/sequential I/O in Qt core.
- **Risks:** NODISCARD macro behavior differs by Qt version/config (`QT_USE_NODISCARD_FILE_OPEN` vs opt-out).

## FILE: `sources/desktop/qtbase/src/corelib/io/qfiledevice_p.h`
- **Purpose:** Private state/utility for `QFileDevice`.
- **Important symbols/config:** `fileEngine` pointer ownership, `cachedSize`, `lastWasWrite`, `ensureFlushed()` inline, Unix `toMode_t()`, Windows `QNativeFilePermissions`.
- **Dependencies:** `QIODevicePrivate`, platform headers (`sys/stat.h`, Win security types).
- **Integration role:** Internal buffering/error/permission translation substrate for file devices.
- **Risks:** Platform-specific permission translation is nuanced; stale cache risk if invalidation paths are missed.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfileinfo.cpp`
- **Purpose:** `QFileInfo` implementation for metadata/path/permission/type queries with caching and engine fallback.
- **Important symbols/config:** `QFileInfoPrivate::getFileName/getFileFlags/getFileTime`, `checkAttribute(...)` usage, `comparesEqual(...)`, symlink/shortcut/junction helpers, `isOther()` (since 6.10).
- **Dependencies:** `QFileSystemEngine`, `QAbstractFileEngine`, `QFileSystemMetaData`, `QDir`.
- **Integration role:** Canonical metadata abstraction used by `QFile`, iterators, selectors, and user code.
- **Risks:** Semantics vary across platforms (Windows `.lnk`, NTFS permission checking, case sensitivity); expensive canonical/equality checks in fallback paths; cache freshness depends on `refresh()`/`setCaching()` discipline.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfileinfo.h`
- **Purpose:** Public `QFileInfo` API declaration.
- **Important symbols/config:** constructors with `QFILEINFO_MAYBE_EXPLICIT` macro, comprehensive type/path/time query methods, timezone-aware time API, filesystem-path overloads.
- **Dependencies:** `QFile`, `QDir`, `QTimeZone`, shared-data pointer to private class.
- **Integration role:** Main read-only filesystem metadata object in Qt.
- **Risks:** Constructor explicitness macro can change accidental conversion behavior; some APIs reflect target rather than symlink object.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfileinfo_p.h`
- **Purpose:** Private shared-data implementation for `QFileInfo`.
- **Important symbols/config:** cached flag bitfield (`CachedFileFlags`, `CachedPerms`, etc.), `fileEntry/metaData/fileEngine`, templated `checkAttribute(...)`.
- **Dependencies:** `QSharedData`, `QFileSystemEngine`, `QAbstractFileEngine`.
- **Integration role:** Central caching and dual-path dispatch (native FS vs custom engine).
- **Risks:** Cache coherence complexity; behavior diverges when custom engine exists (metadata may be cleared/ignored).

## FILE: `sources/desktop/qtbase/src/corelib/io/qfileselector.cpp`
- **Purpose:** Runtime file-variant selection using selector directories (`+selector/...`).
- **Important symbols/config:** `selectionHelper()` DFS, `QT_FILE_SELECTORS`, `QT_NO_BUILTIN_SELECTORS`, `platformSelectors()`, per-instance extras + global statics, `select(QUrl)` local-scheme handling.
- **Dependencies:** `QFile`, `QDir`, `QFileInfo`, `QUrl`, `QLocale`, `QSysInfo`, global static + mutex.
- **Integration role:** Chooses platform/locale/customized resource variants without recompilation; used by higher-level resource loading patterns.
- **Risks:** Selection order is precedence-sensitive; recursion can be costly on deep selector trees; static selectors are lazily cached and environment-driven (runtime env changes after first load won’t apply).

## FILE: `sources/desktop/qtbase/src/corelib/io/qfileselector.h`
- **Purpose:** Public `QFileSelector` QObject API.
- **Important symbols/config:** `select(QString)`, `select(QUrl)`, `extraSelectors()/setExtraSelectors()`, `allSelectors()`.
- **Dependencies:** `QObject`, private implementation.
- **Integration role:** User-facing entry point for variant file resolution.
- **Risks:** QObject-based class with mutable selector state can produce different paths over time depending on `setExtraSelectors()`.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfileselector_p.h`
- **Purpose:** Private/exported internals for selector machinery (also used by other modules like QtGui).
- **Important symbols/config:** `QFileSelectorSharedData`, static methods `updateSelectors()`, `addStatics()/removeStatics()`, `selectionHelper(...)`.
- **Dependencies:** `QObjectPrivate`, shared selector store.
- **Integration role:** Coordinates global selector lists and reusable selection algorithm.
- **Risks:** Global mutable shared state requires locking discipline; static cache invalidation is manual (`clear` + rebuild).

## FILE: `sources/desktop/qtbase/src/corelib/io/qfilesystemengine.cpp`
- **Purpose:** Cross-platform internal filesystem engine glue and legacy-engine resolution.
- **Important symbols/config:** `slowCanonicalized()`, `_q_createLegacyEngine_recursive(...)`, `createLegacyEngine(...)`, `resolveUserName/resolveGroupName`, `getJunctionTarget`.
- **Dependencies:** `QDir`, `QFileInfo`, `QAbstractFileEngine`, `QResourceFileEngine` (core build), `QDuplicateTracker`.
- **Integration role:** Decides native path handling vs custom engine handling (resources/search paths/plugins), used by `QFile`, `QFileInfo`, etc.
- **Risks:** Recursive engine resolution/search-path expansion complexity; canonicalization must avoid symlink loops and platform path corner cases.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfilesystemengine_mac.mm`
- **Purpose:** macOS implementation of trash support for filesystem engine.
- **Important symbols/config:** `supportsMoveFileToTrash() -> true`, `moveFileToTrash(...)` via `NSFileManager trashItemAtURL`.
- **Dependencies:** Objective-C Foundation/CoreFoundation bridges, `QMacAutoReleasePool`, `QUrl`.
- **Integration role:** Backend for `QFile::moveToTrash()` on macOS.
- **Risks:** Does not support Finder “Put Back” metadata by design; error mapping relies on native NSError codes.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfilesystemengine_ohos.cpp`
- **Purpose:** OHOS-specific trash implementation.
- **Important symbols/config:** path→URI conversion using `OH_FileUri_GetUriFromPath`, async JS-side `deleteToTrash` through `QOhosJsThreadGateway`, promise callbacks.
- **Dependencies:** OHOS file-uri C API, N-API wrapper (`QNapi`), OHOS logging/helpers.
- **Integration role:** Platform backend for `QFile::moveToTrash()` on OHOS.
- **Risks:** Multi-boundary async flow (C++/C/JS) can fail at conversion, promise, or callback stages; failure collapses to `ENOSYS`-style error path.

## FILE: `sources/desktop/qtbase/src/corelib/io/qfilesystemengine_p.h`
- **Purpose:** Private declaration of `QFileSystemEngine` internal API surface.
- **Important symbols/config:** filename validation macros (`Q_CHECK_FILE_NAME`, `qIsFilenameBroken`), metadata/time/permission/copy/rename/mkdir/rmdir APIs, platform-specific overloads.
- **Dependencies:** `QFile`, filesystem entry/metadata/system-error private headers, `QAbstractFileEngine`.
- **Integration role:** Central low-level contract that higher layers (`QFile`, `QFileInfo`, `QDirListing`, etc.) depend on for OS operations.
- **Risks:** Marked critical/data-parser; malformed filename handling is macro-based and must be consistently applied; extensive platform branching increases regression surface.



