# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/tempdir/tempdir.go

Source group: `group-035751-2c514627fe9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/internal/tempdir/tempdir.go`

**Purpose**
- Implements a lock-protected per-operation temp workspace under a shared `RootDir`.
- Supports two staging flows:
  - `StageAddition()` + `StagedAddition.Commit()` for preparing new content then atomically renaming into final destination.
  - `StageDeletion()` for moving existing paths aside before later cleanup.
- Provides stale-recovery (`RecoverStaleDirs`) for abandoned temp dirs/locks from crashed or interrupted processes.

**Important symbols / configuration**
- Constants:
  - `tempDirPrefix = "temp-dir-"`
  - `tempdirLockPrefix = "lock-"`
- Core types:
  - `TempDir` (`RootDir`, `tempDirPath`, `tempDirLock`, `tempDirLockPath`, `counter`)
  - `StagedAddition` (`Path`, `Commit(destination)` via `os.Rename`)
  - `CleanupTempDirFunc` and `CleanupTemporaryDirectories(...)`
- Lifecycle:
  - `NewTempDir(rootDir)` eagerly creates `RootDir`, lock file, and concrete temp dir.
  - `Cleanup()` removes temp dir then unlocks/deletes lock file; idempotent if already cleaned.
- Recovery path:
  - `listPotentialStaleDirs(rootDir)` unions IDs from both `temp-dir-*` and `lock-*`.
  - `RecoverStaleDirs(rootDir)` `TryLockPath(lock)`; if lock acquired, remove dir and lock.

**Dependencies**
- Standard lib: `os`, `path/filepath`, `io/fs`, `errors`, `strconv`, `strings`, `fmt`.
- Internal/external:
  - `go.podman.io/storage/internal/staging_lockfile` for lock creation/try-lock/unlock-delete.
  - `go.podman.io/storage/pkg/system` for `EnsureRemoveAll`.
  - `github.com/sirupsen/logrus` for debug message on double cleanup.

**Integration role**
- Acts as a safe staging primitive for storage-layer operations that need rename-based atomicity and rollback-friendly deletion staging.
- Designed for multi-process coordination through file locks in shared storage root; multiple `TempDir` instances can coexist.

**Risks / edge cases**
- `TempDir` is documented single-goroutine; no internal synchronization (`counter`, state fields), so concurrent use is race-prone.
- `RecoverStaleDirs` suppresses `TryLockPath` errors (`continue`), which can hide permission/IO issues and leave stale artifacts.
- `NewTempDir`: if temp dir creation fails after lock creation, function returns error without explicit lock cleanup; relies on later stale recovery.
- `StageAddition` only returns a path; caller must create filesystem object before `Commit()`, and commit only once.
- `os.Rename` constraints apply (same filesystem, destination must not pre-exist); violations surface at commit/stage time.
- `tempDirLockPath` is tracked but not used elsewhere in this file.

**Study notes**
- Locking invariant is the key contract: lock ownership defines “active” vs “stale”.
- Name generation (`counter` + suffix/base name) avoids collisions between staged items within one `TempDir`.
- Good follow-up reading: implementation details of `staging_lockfile` and semantics of `system.EnsureRemoveAll` for failure behavior and portability.

