# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/spf13/afero/mem/dirmap.go

Source group: `group-034987-607dc08219c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/spf13/afero/mem/dir.go`
- **Purpose**: Defines the directory abstraction for the in-memory filesystem (`Dir`), plus small helpers to mutate/initialize directory state on `FileData`.
- **Important symbols/config**
  - `type Dir interface { Len, Names, Files, Add, Remove }`: contract for directory backends.
  - `RemoveFromMemDir`, `AddToMemDir`: thin wrappers that forward to `dir.memDir`.
  - `InitializeDir(d *FileData)`: lazy-init directory behavior (`d.dir = true`, `d.memDir = &DirMap{}`).
- **Dependencies**: Internal package types only (`FileData`, `DirMap`); no external imports.
- **Integration role**: Provides indirection so `FileData` can act as directory nodes with pluggable backing (`DirMap` here).
- **Risks/edge cases**
  - No nil guard in `AddToMemDir` / `RemoveFromMemDir`; assumes `dir.memDir` already initialized.
  - `InitializeDir` is not internally synchronized; caller must coordinate locking.
- **Study notes**
  - Directory lifecycle depends on callers consistently using `InitializeDir` before mutation.
  - Interface makes alternative dir index implementations possible, but only `DirMap` is present in this slice.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/spf13/afero/mem/dirmap.go`
- **Purpose**: Implements `Dir` via `map[string]*FileData`, with sortable file listing.
- **Important symbols/config**
  - `type DirMap map[string]*FileData`
  - `Add`/`Remove`: key by `f.name`.
  - `Files()`: builds slice of values and sorts by `FileData.name` using `filesSorter`.
  - `Names()`: returns raw map keys (unsorted).
- **Dependencies**: Go `sort` package.
- **Integration role**: Default directory entry container used by `FileData.memDir`.
- **Risks/edge cases**
  - `Names()` order is non-deterministic (map iteration), unlike `Files()` which is deterministic.
  - Uses `f.name` directly (no locking in this file), so safety depends on higher-level locking discipline.
- **Study notes**
  - If deterministic name ordering is needed, callers should sort `Names()` results or use `Files()` then project names.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/spf13/afero/mem/file.go`
- **Purpose**: Core in-memory file/dir handle and metadata implementation (`File`, `FileData`, `FileInfo`) for afero’s mem backend.
- **Important symbols/config**
  - `File` fields: cursor `at`, directory cursor `readDirCount`, `closed`, `readOnly`, `fileData`.
  - `FileData`: mutex-protected backing state (`name`, `data`, `memDir`, `dir`, mode/time/uid/gid).
  - Constructors: `CreateFile`, `CreateDir`, `NewFileHandle`, `NewReadOnlyFileHandle`.
  - IO methods: `Read`, `ReadAt`, `Write`, `WriteAt`, `Seek`, `Truncate`, `Readdir`, `ReadDir`.
  - Metadata methods: `SetMode`, `SetModTime`, `SetUID`, `SetGID`, `Stat`, `Info`, `FileInfo` methods.
  - Errors: `ErrFileClosed`, `ErrOutOfRange`, etc.
- **Dependencies**
  - Stdlib: `bytes`, `errors`, `io`, `io/fs`, `os`, `path/filepath`, `sync`, `sync/atomic`, `time`.
  - Internal: `github.com/spf13/afero/internal/common` (`FileInfoDirEntry` adapter).
- **Integration role**
  - Implements file semantics expected by afero consumers, including `fs.ReadDirFile`.
  - Bridges directory representation (`memDir`) and file byte storage (`data`) under one node type (`FileData`).
- **Risks/edge cases**
  - `ReadAt`/`WriteAt` temporarily overwrite shared `f.at`; concurrent use on same handle can interfere.
  - `Seek` has no invalid-`whence` error path and no bounds validation (can set negative/oversized offsets).
  - `Readdir` slices from `f.fileData.memDir.Files()[f.readDirCount:]`; correctness assumes consistent internal cursor use and non-negative count.
  - `FileInfo.Size()` returns constant `42` for directories (intentional compatibility quirk, but surprising).
  - `Close()` updates modtime only for writable handles; read-only close leaves modtime unchanged.
- **Study notes**
  - Locking is primarily on `FileData`, while cursor offsets use atomics; mixed model is functional but not full per-handle concurrency safety.
  - `ReadDir` delegates to `Readdir` then wraps as `fs.DirEntry`, so directory iteration semantics are centralized in one code path.

