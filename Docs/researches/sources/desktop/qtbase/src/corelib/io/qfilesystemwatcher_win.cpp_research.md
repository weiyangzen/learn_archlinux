# Research: sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_win.cpp

Source group: `group-014204-592dfa83900b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_win.cpp`
- Purpose: Windows backend for `QFileSystemWatcher`; manages path watches via Win32 change notifications and removable-drive lifecycle events.
- Important symbols/config: `createChangeNotification()`, `QWindowsRemovableDriveListener`, `QWindowsFileSystemWatcherEngine`, `QWindowsFileSystemWatcherEngineThread`, `WINQFSW_DEBUG`, `MAXIMUM_WAIT_OBJECTS`, `FILE_NOTIFY_CHANGE_*`, `WM_DEVICECHANGE` handling.
- Dependencies: Win32 APIs (`FindFirstChangeNotification`, `WaitForMultipleObjects`, `RegisterDeviceNotification`, `CreateFile`, `GetDriveTypeW`), Qt event dispatcher (`QEventDispatcherWin32`), Qt threading/signal system.
- Integration role: Bridges native Windows notifications into Qt signals (`fileChanged`, `directoryChanged`, drive lock/remove signals), with per-thread handle pools and per-directory sharing of notification handles.
- Risks: Complex concurrency and mutable shared state (`handles`, maps, mutex lock/unlock windows); handle lifecycle edge cases (notifications fired while closing); dedupe of `DBT_DEVTYP_VOLUME` by hash may be fragile; removable-drive behavior depends on top-level window/message routing.
- Study notes: Follow `addPaths()`/`removePaths()` ownership transitions and the “recreate handle with stronger flags” path; inspect error branch around `FindNextChangeNotification` and fake-remove semantics (`ERROR_ACCESS_DENIED`).

### `sources/desktop/qtbase/src/corelib/io/qfilesystemwatcher_win_p.h`
- Purpose: Private declarations for Windows watcher engine/thread and path-key behavior.
- Important symbols/config: `QWindowsFileSystemWatcherEngine::Handle`, `PathInfo`, `QFileSystemWatcherPathKey` (case-insensitive key), `QWindowsFileSystemWatcherEngineThread`.
- Dependencies: `qfilesystemwatcher_p.h`, Qt thread/mutex/hash/list types.
- Integration role: Defines data model shared by `.cpp` watcher implementation, especially path metadata comparison and per-handle path registries.
- Risks: Case-insensitive hashing/comparison correctness is central to deduplication; `PathInfo::operator!=` checks selected metadata fields only (can miss some changes by design).
- Study notes: `QFileSystemWatcherPathKey` semantics are critical when reasoning about watch-map collisions on Windows.

### `sources/desktop/qtbase/src/corelib/io/qfsfileengine.cpp`
- Purpose: Cross-platform core of Qt’s default filesystem engine (`QFSFileEngine`) for open/close/read/write/seek/metadata-adjacent behavior.
- Important symbols/config: `processOpenModeFlags()`, `QFSFileEnginePrivate::init()`, `openFh/openFd`, `closeFdFh`, `flushFh`, `readFdFh`, `writeFdFh`, extension handling (`MapExtension`, `UnMapExtension`, `AtEndExtension`).
- Dependencies: `QFileSystemEngine`, platform macros (`Q_OS_WIN`, `Q_OS_UNIX`), low-level I/O macros (`QT_READ`, `QT_WRITE`, `QT_LSEEK`), `QFileSystemMetaData`.
- Integration role: Shared high-level logic used by platform-specific `native*` implementations (`qfsfileengine_unix.cpp`, `qfsfileengine_win.cpp`).
- Risks: Data-path code handles untrusted file/content flows; subtle mode normalization and mixed stdio/fd behavior can regress compatibility; large I/O chunking and error propagation depend on platform typedef assumptions.
- Study notes: The `lastIOCommand`/flush sequencing on Windows-stdlib semantics is a key invariant; `processOpenModeFlags()` defines behavior seen by `QFile`.

### `sources/desktop/qtbase/src/corelib/io/qfsfileengine_iterator.cpp`
- Purpose: Thin adapter from `QAbstractFileEngineIterator` to `QFileSystemIterator`.
- Important symbols/config: `QFSFileEngineIterator::advance()`, `currentFileName()`, `currentFileInfo()`.
- Dependencies: `qfilesystemiterator_p.h`, `QFileSystemEntry`.
- Integration role: Supplies directory iteration for `QFSFileEngine::beginEntryList()`.
- Risks: Minimal; primary risk is iterator exhaustion/reset semantics correctness.
- Study notes: `advance()` resets `nativeIterator` on completion, making end-state explicit.

### `sources/desktop/qtbase/src/corelib/io/qfsfileengine_iterator_p.h`
- Purpose: Private declaration for `QFSFileEngineIterator`.
- Important symbols/config: dual constructors for `QDir::Filters` and `QDirListing::IteratorFlags`; `std::unique_ptr<QFileSystemIterator>`.
- Dependencies: `qabstractfileengine_p.h`, `qfilesystemiterator_p.h`, `qdir.h`.
- Integration role: Type contract for engine-level entry listing.
- Risks: ABI/private-header churn risk only.
- Study notes: Confirms iterator implementation is intentionally lightweight and delegated.

### `sources/desktop/qtbase/src/corelib/io/qfsfileengine_p.h`
- Purpose: Main private interface for `QFSFileEngine` and `QFSFileEnginePrivate`.
- Important symbols/config: `ProcessOpenModeResult`, open overloads (path/fd/FILE*), `openModeCanCreate()`, platform `openModeToOpenFlags()`, metadata/mmap state fields.
- Dependencies: `QAbstractFileEngine`, `QFileSystemEntry`, `QFileSystemMetaData`, platform headers/macros.
- Integration role: Shared contract consumed by common `.cpp` and platform backends; central for mapping Qt API to OS I/O primitives.
- Risks: High coupling/large surface; bitfield/cache invalidation (`tried_stat`, `metaData`) can create stale-state bugs; mmap bookkeeping must remain exact.
- Study notes: Use this file as map of responsibilities before reading platform backends.

### `sources/desktop/qtbase/src/corelib/io/qfsfileengine_unix.cpp`
- Purpose: Unix-specific `QFSFileEnginePrivate::native*` and Unix file/metadata behaviors.
- Important symbols/config: `nativeOpenImpl()`, `nativeSyncToDisk()` (`fdatasync/fsync`), `doStat()`, `fileFlags()`, `map/unmap`, `cloneTo()`.
- Dependencies: POSIX syscalls (`open`, `lseek`, `mmap`, `munmap`, `ftruncate`), `QFileSystemEngine`.
- Integration role: Implements Unix data path and metadata semantics under shared engine API.
- Risks: mmap boundary checks and offset limits (esp. 32-bit Linux `mmap2` caveat) are delicate; sequential read handling toggles `O_NONBLOCK`, which is behavior-sensitive for FIFOs/sockets.
- Study notes: Follow `map()` guard rails and error mapping; they are dense and portability-driven.

### `sources/desktop/qtbase/src/corelib/io/qfsfileengine_win.cpp`
- Purpose: Windows-specific `QFSFileEnginePrivate::native*` and Windows path/metadata/drive behaviors.
- Important symbols/config: `longFileName()` (`\\?\`/UNC normalization), `nativeOpen()` via `CreateFile`, `nativeRead/nativeWrite` 32MB chunking, `nativeRenameOverwrite()` via `SetFileInformationByHandle(FileRenameInfo)`, `map/unmap` with `CreateFileMapping/MapViewOfFile`.
- Dependencies: Win32 file APIs, `_open_osfhandle` bridge, `QFileSystemEngine`.
- Integration role: Implements Windows data path and file identity/permission/path resolution for `QFile` stack.
- Risks: Handle duality (Win32 handle vs CRT fd) is easy to break; mapping logic and allocation granularity adjustments must stay correct; path canonicalization/relative-drive logic is subtle.
- Study notes: Read `fileName()` path normalization carefully; it encodes many Windows edge cases (drive-relative, UNC, `/./`/`/../`).

### `sources/desktop/qtbase/src/corelib/io/qiodevice.cpp`
- Purpose: Core generic I/O abstraction implementation for Qt (`QIODevice`) including buffering, channel routing, text mode transforms, transactions, and convenience reads/writes.
- Important symbols/config: guard macros (`CHECK_*`), `QIODevicePrivate::read()`, `readLine()`, `readAll()`, `skip()/skipData()`, transaction API (`start/commit/rollbackTransaction`), CRLF translation in text mode.
- Dependencies: `QIODevicePrivate`/`QRingBuffer`, QObject signaling, subclasses’ `readData/writeData`.
- Integration role: Foundational behavior inherited by `QFile`, sockets, buffers, processes, etc.; enforces mode checks and buffer semantics across Qt I/O ecosystem.
- Risks: Security-critical parser-adjacent behavior in boundary checks and partial-read semantics; transaction + sequential buffering complexity can introduce subtle correctness bugs; text mode transforms affect byte counts/positions.
- Study notes: Understand difference between `pos` and `devicePos`; many seek/read bugs trace to that contract.

### `sources/desktop/qtbase/src/corelib/io/qiodevice.h`
- Purpose: Public API declaration for `QIODevice`.
- Important symbols/config: open modes/channels, read/write/peek/skip APIs, transaction APIs, virtual hooks (`readData`, `writeData`, `skipData`, `readLineData`), signals.
- Dependencies: `QIODeviceBase`, QObject, `QSpan`, `QByteArray`.
- Integration role: Defines base interface contract all Qt I/O subclasses implement.
- Risks: Contract misuse in subclasses (not reading/writing requested amounts, bad seek behavior) causes ecosystem-wide issues.
- Study notes: Comments hint future API cleanup (Qt 7 seek/pos virtuality note).

### `sources/desktop/qtbase/src/corelib/io/qiodevice_p.h`
- Purpose: Private state and helper logic backing `QIODevice`.
- Important symbols/config: `QIODevicePrivate` fields (`pos`, `devicePos`, `transactionPos`), `QRingBufferRef`, channel buffer arrays, `AccessMode` cache, internal read/write/peek/skip helpers.
- Dependencies: `qringbuffer_p.h`, QObject private API.
- Integration role: Central buffering/transaction machinery used by `qiodevice.cpp`.
- Risks: Structure-size is ABI-sensitive (explicit hook warning); incorrect member evolution breaks tooling/hooks; transaction and channel buffer pointer switching are high-impact.
- Study notes: `QRingBufferRef` wrapper shows exactly which buffer ops `QIODevice` depends on.

### `sources/desktop/qtbase/src/corelib/io/qiodevicebase.h`
- Purpose: Minimal base class defining `OpenModeFlag` enum/flags.
- Important symbols/config: `NotOpen`, `ReadOnly`, `WriteOnly`, `Append`, `Truncate`, `Text`, `Unbuffered`, `NewOnly`, `ExistingOnly`.
- Dependencies: Qt flag macros only.
- Integration role: Shared mode vocabulary used by `QIODevice` and file engines.
- Risks: Semantic changes to flags propagate widely.
- Study notes: Useful anchor for understanding mode normalization in `processOpenModeFlags()`.

### `sources/desktop/qtbase/src/corelib/io/qiooperation.cpp`
- Purpose: Runtime behavior for async I/O operation objects (`QIOOperation` family) used by random-access async file infrastructure.
- Important symbols/config: `QIOOperationPrivate::operationComplete/setError`, destructor calling `ensureCompleteOrCanceled()`, typed operation classes (`QIOReadOperation`, `QIOWriteOperation`, vectored variants).
- Dependencies: `QRandomAccessAsyncFilePrivate` cancel/wait path, QObject signaling.
- Integration role: Operation lifecycle, completion signaling, and safe teardown for async file backend operations.
- Risks: Destructor blocking/cancel behavior can affect thread shutdown latency and deadlock risk if backend contracts are violated.
- Study notes: `numBytesProcessed()`/`data()` intentionally gated by `isFinished()`.

### `sources/desktop/qtbase/src/corelib/io/qiooperation_p.h`
- Purpose: Private API declarations for async operation object hierarchy.
- Important symbols/config: `QIOOperation::Error`, `QIOOperation::Type`, `finished/errorOccurred` signals, typed subclasses for scalar and vectored I/O.
- Dependencies: QObject, `QSpan`, friend classes (`QRandomAccessAsyncFile*` backends).
- Integration role: Strongly-typed façade for backend-managed async requests.
- Risks: Private API evolution and friend coupling to backend internals.
- Study notes: Error enum is intentionally coarse-grained; TODO notes future refinement.

### `sources/desktop/qtbase/src/corelib/io/qiooperation_p_p.h`
- Purpose: Deep-private storage and state for `QIOOperation`.
- Important symbols/config: `QtPrivate::QIOOperationDataStorage` (`std::variant` of monostate/read spans/write spans/`QByteArray`), specialized `getValue<T>()`, `QIOOperationPrivate::State`.
- Dependencies: `QVarLengthArray`, `QSpan`, `QPointer`, optional `qioring_p.h`.
- Integration role: Owns payload lifetime across async execution and type-erased operation state.
- Risks: Type mismatch between declared operation type and stored variant would be fatal; reliance on span storage lifetimes is mitigated via owned arrays but still sensitive.
- Study notes: Good file to understand why vectored APIs copy outer span containers.

### `sources/desktop/qtbase/src/corelib/io/qioring.cpp`
- Purpose: Cross-platform core orchestration for `QIORing` request queueing, submission staging, completion bookkeeping, and split-operation continuation.
- Important symbols/config: `sharedInstance()` (thread-local), `queueRequestInternal()`, `waitForRequest()`, `handleReadCompletion()/handleWriteCompletion()`, `finalizeReadWriteCompletion()`, logging category `qt.core.ioring`.
- Dependencies: `qioring_p.h`, Qt event dispatch (`QMetaObject::invokeMethod`), internal request type-erasure.
- Integration role: Backend-agnostic scheduler/state machine shared by platform-specific ring implementations.
- Risks: Reentrancy/recursion control (`preparingRequests`) and queue splicing logic are correctness-critical; cancellation fast-path can reorder pending queue.
- Study notes: Track `unstagedRequests`, `inFlightRequests`, and `lastUnqueuedIterator` to understand throughput/backpressure behavior.

### `sources/desktop/qtbase/src/corelib/io/qioring_linux.cpp`
- Purpose: Linux `io_uring` backend for `QIORing`.
- Important symbols/config: `initializeIORing()` manual ring mmap setup, `completionReady()`, `prepareRequests()/prepareRequest()`, op mapping `toUringOp()`, max transfer handling (`MaxReadWriteLen`, test override atomics), split read/write and vectored splitting logic.
- Dependencies: `liburing`, Linux syscalls (`io_uring_setup/enter`, `mmap`, `eventfd`, `statx`), Qt Unix helpers, `QFSFileEnginePrivate::openModeToOpenFlags`.
- Integration role: Executes async file operations with kernel io_uring, including cancellation and deferred flush/close ordering.
- Risks: Complex low-level memory/ring pointer arithmetic; partial I/O split bookkeeping (`ReadWriteExtra`) must stay consistent across retries; cancellation semantics differ for queued vs not-yet-queued requests.
- Study notes: The vectored split helper is key: it dynamically degrades vectored ops to scalar ops when a single span exceeds max kernel transfer size.

