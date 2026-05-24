# Research: sources/desktop/qtbase/src/gui/itemmodels/qstandarditemmodel_p.h

Source group: `group-014349-1a55811fdba8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/itemmodels/qfileinfogatherer.cpp`
- **Purpose:** Worker-thread implementation (`QFileInfoGatherer : QThread`) that asynchronously enumerates directories/files, collects `QFileInfo` + icon/type metadata, and emits batched updates to `QFileSystemModel`.
- **Key symbols/config:**
  - Queue state: `QStack<QString> path`, `QStack<QStringList> files`, guarded by `mutex` + `condition`.
  - Signals used by model: `updates`, `newListOfFiles`, `nameResolved`, `directoryLoaded`.
  - Compile-time gates: `QT_CONFIG(thread)`, `QT_CONFIG(filesystemwatcher)`, `Q_OS_WIN`.
  - Runtime switch: env `QT_FILESYSTEMMODEL_WATCH_FILES` enables per-file watching.
- **Dependencies:** `QDirListing`, `QFileSystemWatcher`, `QAbstractFileIconProvider`, `QFileInfoPrivate` internals, platform APIs (Windows drive listener, symlink handling).
- **Integration role:** Central producer for filesystem deltas; `QFileSystemModelPrivate` connects to its signals and mutates node cache/visibility accordingly.
- **Risks/hotspots:**
  - Thread shutdown complexity (`DeferredDelete`, possible `terminate()` fallback).
  - Potential hangs in OS/stat APIs for remote/network paths.
  - Watcher churn and scaling risks when many files are watched.
  - Windows-only symlink name resolution behavior can diverge from non-Windows.
- **Study notes:** Focus on `run()`, `fetchExtendedInformation()`, `getFileInfos()`, and batching logic in `fetch()` to understand latency vs UI update frequency tradeoffs.

## `sources/desktop/qtbase/src/gui/itemmodels/qfileinfogatherer_p.h`
- **Purpose:** Private interface/types for gatherer and extended file metadata.
- **Key symbols/config:**
  - `QExtendedInformation`: wraps `QFileInfo` plus cached `displayType` and `icon`; equality compares metadata used for change detection.
  - `QFileInfoGatherer` API: watch control, queueing, info lookup, thread lifecycle.
  - `QT_REQUIRE_CONFIG(filesystemmodel)` and optional watcher members under `QT_CONFIG(filesystemwatcher)`.
- **Dependencies:** `QThread`, `QFileSystemWatcher`, `QAbstractFileIconProvider`, `QFileInfo` internals (`qfilesystemengine_p.h`, `qfileinfo_p.h`).
- **Integration role:** Contract boundary between `QFileSystemModelPrivate` and background gatherer.
- **Risks/hotspots:**
  - Not public API; binary/source instability across Qt versions is expected.
  - Mixed thread-affinity rules (some APIs “only callable from this->thread()”).
- **Study notes:** Track which fields are mutex-protected and which are explicitly “not accessed by run()” to reason about thread safety.

## `sources/desktop/qtbase/src/gui/itemmodels/qfilesystemmodel.cpp`
- **Purpose:** Public `QFileSystemModel` behavior + major private implementation glue for path-to-node mapping, sorting/filtering, watching, CRUD operations, and model/view signal correctness.
- **Key symbols/config:**
  - Path normalization helpers (`qt_GetLongPathName`, `chopSpaceAndDot`) for Windows edge cases.
  - Core private update paths: `node(path, fetch)`, `fileSystemChanged()`, `directoryChanged()`, `sortChildren()`.
  - Options pipeline: `DontWatchForChanges`, `DontResolveSymlinks`, `DontUseCustomDirectoryIcons`.
  - Deferred fetch path via `toFetch` + `fetchingTimer`.
- **Dependencies:** `QFileInfoGatherer`, `QFileSystemWatcher`, `QDir`, `QFile`, `QCollator`, `QRegularExpression`, Win32 shell APIs.
- **Integration role:** Consumer of gatherer events and producer of `QAbstractItemModel` semantics (indexes, `dataChanged`, insert/remove rows, layout changes) for views/widgets.
- **Risks/hotspots:**
  - Complex platform-specific path semantics (UNC, drive roots, case sensitivity).
  - Watcher interactions around rename/remove (especially Windows lock behavior).
  - Consistency risks in visible-vs-hidden child bookkeeping under filters/sorts.
  - Large directory performance depends on batching/sort/filter interactions.
- **Study notes:** Read in this order: `setRootPath()` → `fetchMore()` → gatherer signal handlers (`directoryChanged`, `fileSystemChanged`) → sorting/filter code.

## `sources/desktop/qtbase/src/gui/itemmodels/qfilesystemmodel.h`
- **Purpose:** Public API surface for filesystem-backed model.
- **Key symbols/config:**
  - Roles (`FilePathRole`, `FileNameRole`, `FilePermissions`, `FileInfoRole`) with Qt6/Qt7 role-value compatibility macros.
  - Properties: `resolveSymlinks`, `readOnly`, `nameFilterDisables`, `options`.
  - Filesystem ops: `mkdir`, `rmdir`, `remove`, rename via `setData`.
- **Dependencies:** `QAbstractItemModel`, `QDir`, `QFileInfo`, icon provider abstraction.
- **Integration role:** Stable consumer-facing contract used by widgets (`QTreeView`, dialogs, etc.) over private node/gatherer machinery.
- **Risks/hotspots:**
  - Public mutating APIs delete/rename real files/dirs.
  - Behavior differences by platform/config flags are hidden behind same API.
- **Study notes:** Pair with `.cpp` to see where API behavior is conditional on `QT_CONFIG(filesystemwatcher)`.

## `sources/desktop/qtbase/src/gui/itemmodels/qfilesystemmodel_p.h`
- **Purpose:** Private data structures and algorithms backing `QFileSystemModel`.
- **Key symbols/config:**
  - `QFileSystemNode`: tree node with `children`, `visibleChildren`, cached `QExtendedInformation`, and flags (`populatedChildren`, `isVisible`).
  - Case-insensitive key type on Windows: `QFileSystemModelNodePathKey` + custom `qHash`.
  - Private state: filter/sort options, bypass filter map, delayed sort timer, gatherer pointer, fetch queue.
- **Dependencies:** `QAbstractItemModelPrivate`, `qfileinfogatherer_p.h`, regex (optional), hash/list/timer containers.
- **Integration role:** Owns cached filesystem tree and all model-internal transformation logic from raw gatherer updates to view-visible rows.
- **Risks/hotspots:**
  - Manual memory ownership (`QFileSystemNode*`, recursive deletes).
  - Correctness depends on tight coupling between `children`, `visibleChildren`, and translated row indices.
- **Study notes:** `translateVisibleLocation()` is key to understanding reverse sort + partially dirty ordering behavior.

## `sources/desktop/qtbase/src/gui/itemmodels/qstandarditemmodel.cpp`
- **Purpose:** Implementation of generic item-based model (`QStandardItemModel`) and item object (`QStandardItem`) including storage, hierarchy mutations, sorting, MIME serialization, and drag/drop decode.
- **Key symbols/config:**
  - `QStandardItemPrivate::children` as flat row-major table; index math via `childIndex`.
  - Role normalization (`EditRole` treated as `DisplayRole`) across setters/getters and bulk set.
  - Sorting internals (`QStandardItemModelLessThan/GreaterThan`, persistent index remap).
  - MIME format: `"application/x-qstandarditemmodeldatalist"` with recursive stream encoding.
- **Dependencies:** `QAbstractItemModel`, QVariant/QDataStream, private duplicate tracker, persistent indexes.
- **Integration role:** General-purpose in-memory model used widely in Qt views; contrasts with filesystem model by owning item objects directly.
- **Risks/hotspots:**
  - Ownership-sensitive APIs (`setChild`, `takeChild`, remove/insert) can invalidate model/index assumptions if misused.
  - Drag/drop decode path is parser-like and processes untrusted MIME payload shape.
  - Lazy `itemFromIndex()` creation can unexpectedly allocate items.
- **Study notes:** Follow lifecycle paths: `setData`/`itemChanged`, insert/remove flows (`begin...`/`end...`), and mime encode/decode for DnD behavior.

## `sources/desktop/qtbase/src/gui/itemmodels/qstandarditemmodel.h`
- **Purpose:** Public API for item-based model/item classes.
- **Key symbols/config:**
  - `QStandardItem` rich role-based convenience API (text/icon/font/flags/check state/etc.).
  - `QStandardItemModel` CRUD, header-item APIs, sorting, drag/drop, item prototype factory.
  - Bindable property: `sortRole`.
- **Dependencies:** `QAbstractItemModel`, GUI types (`QIcon`, `QBrush`, `QFont`), optional `QDataStream`.
- **Integration role:** High-level developer-facing convenience layer over model/view without requiring custom model subclasses.
- **Risks/hotspots:**
  - API makes ownership transfer implicit; callers must understand model takes/deletes items.
  - Overriding `data()/setData()` in subclasses must preserve base behavior for flags/roles.
- **Study notes:** Header inline helpers map directly to `setData` roles; useful for understanding role canonicalization side effects.

## `sources/desktop/qtbase/src/gui/itemmodels/qstandarditemmodel_p.h`
- **Purpose:** Private internals for `QStandardItem` and `QStandardItemModel`.
- **Key symbols/config:**
  - `QStandardItemData` role/value pair with `EditRole` normalization.
  - `QStandardItemPrivate`: parent/model pointers, role store, child grid, cached `lastKnownIndex`.
  - `QStandardItemModelPrivate`: root item, header item arrays, role name map, prototype factory, bindable `sortRole`.
- **Dependencies:** `QAbstractItemModelPrivate`, core containers, optional data stream operators.
- **Integration role:** Internal engine that performs structural operations while preserving Qt model signals/invariants.
- **Risks/hotspots:**
  - `lastKnownIndex` cache correctness affects child lookup performance/accuracy.
  - Private ABI; consumers must not depend on layout/behavior.
- **Study notes:** Good entry points are `setChild`, `insertRows/Columns`, and `itemFromIndex` to understand index-pointer contract.

