# Research: sources/virtualization-containers/podman/vendor/github.com/hugelgupf/p9/fsimpl/templatefs/unimplfs.go

Source group: `group-035289-af95f09d9c4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/hugelgupf/p9/fsimpl/templatefs/readonly.go`

- **Purpose**
  - Provides reusable “read-only / not-a-dir / not-a-symlink” mixins for `p9.File` implementations.
  - Encodes Linux-like error semantics (`EROFS`, `ENOTDIR`, `EINVAL`, `EISDIR`) so concrete filesystems can embed defaults instead of reimplementing boilerplate.

- **Important symbols / behavior contracts**
  - `NotSymlinkFile.Readlink()` → `EINVAL` (non-symlink readlink contract).
  - `NotDirectoryFile` denies directory ops (`Create`, `Mkdir`, `Symlink`, `Link`, `Mknod`, `RenameAt`, `UnlinkAt`, `Readdir`) with `ENOTDIR`.
  - `ReadOnlyFile` composes:
    - `NotSymlinkFile`, `NotDirectoryFile`, `XattrUnimplemented`, `NoopRenamed`, `NotLockable`.
    - Mutations (`FSync`, `SetAttr`, `Remove`, `Rename`, `WriteAt`) return `EROFS`.
    - `Flush()` returns `nil` (explicit no-op).
  - `ReadOnlyDir` composes:
    - `NotSymlinkFile`, `IsDir`, `XattrUnimplemented`, `NoopRenamed`, `NotLockable`.
    - Creation/mutation and `Readdir` return `EROFS`.
    - `IsDir` makes `ReadAt`/`WriteAt` return `EISDIR`.

- **Dependencies**
  - `github.com/hugelgupf/p9/linux` for errno values.
  - `github.com/hugelgupf/p9/p9` for interface/types (`File`, `QID`, attrs, flags, dirents).

- **Integration role**
  - Acts as a template layer in vendored `p9` fs implementation used by Podman’s virtualization/container path.
  - Intended for embedding into concrete node types to satisfy `p9.File` with correct default denials and syscall-like behavior.

- **Risks / caveats**
  - Comment/behavior tension: `ReadOnlyDir` comment says `Readdir` is an allowed method, but implementation returns `EROFS`; likely intended to be overridden by real directory types.
  - `Flush()` succeeds even in read-only mode; callers expecting strict denial of all write-related lifecycle calls may misinterpret.
  - Heavy reliance on embedding order/override rules in Go; accidental method shadowing can alter behavior silently.

- **Study notes**
  - Treat this file as errno-policy definitions for common file classes.
  - When implementing concrete files, confirm which methods must be overridden (`Open`, `Walk`, `GetAttr`, `ReadAt`, `Readdir` for dirs) to avoid unusable defaults.


### FILE: `sources/virtualization-containers/podman/vendor/github.com/hugelgupf/p9/fsimpl/templatefs/unimplfs.go`

- **Purpose**
  - Defines baseline “unimplemented” templates for `p9.File`, primarily returning `ENOSYS`.
  - Enables incremental filesystem implementations by embedding scaffolding types (`NoopFile`, `NotImplementedFile`, etc.).

- **Important symbols / behavior contracts**
  - `NilCloser.Close()` and `NilSyncer.FSync()` return `nil`.
  - `NoopRenamed.Renamed(...)` is a no-op callback.
  - `NotImplementedFile`:
    - Embeds `p9.DefaultWalkGetAttr`, `NotLockable`, `XattrUnimplemented`.
    - Most core/file/dir ops return `ENOSYS` (`Walk`, `Open`, `ReadAt`, `GetAttr`, `SetAttr`, `Create`, `Readdir`, `Readlink`, etc.).
  - `NoopFile` = fully unimplemented file via composition:
    - `NotImplementedFile + NilCloser + NilSyncer + NoopRenamed`.
    - Compile-time assertion: `var _ p9.File = &NoopFile{}`.
  - `XattrUnimplemented` methods return `ENOSYS`.
  - `NotLockable.Lock(...)` returns `(LockStatusOK, ENOSYS)`.

- **Dependencies**
  - Same `linux` errno constants and `p9` interface/type definitions.

- **Integration role**
  - Foundation for template-driven composition used by `readonly.go` and likely other `templatefs` helpers.
  - Lets implementers start from “fail clearly” defaults, then selectively override required methods.

- **Risks / caveats**
  - `Lock` returning `LockStatusOK` alongside `ENOSYS` can be subtle; callers must prioritize error handling correctly.
  - Using `NoopFile` in production paths without overrides can cause broad runtime `ENOSYS` failures.
  - Mixed use of `DefaultWalkGetAttr` embedding plus explicit `Walk`/`GetAttr` methods can confuse readers; explicit methods win.

- **Study notes**
  - Read this as the compositional base class set for `templatefs`.
  - Map each embedded helper to interface surface area to avoid accidental “method missing vs ENOSYS default” confusion.


