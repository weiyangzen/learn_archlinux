# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/tempdir/tempdir.go

Source group: `group-037559-d09fda611e1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/tempdir/tempdir.go`

### Purpose
Provides a lock-protected temporary-directory manager used for staging filesystem operations (additions/deletions) and recovering stale temp dirs after crashes or interrupted flows. It is designed around `os.Rename()` semantics (same filesystem) and explicit lifecycle cleanup.

### Important symbols / configuration
- Constants:
  - `tempDirPrefix = "temp-dir-"`
  - `tempdirLockPrefix = "lock-"`
- Types:
  - `TempDir`: owns one temp directory + one lock file + monotonic `counter`.
  - `StagedAddition`: carries a temporary path and supports one-shot `Commit(destination)`.
  - `CleanupTempDirFunc`: callback signature for deferred cleanup.
- Core functions/methods:
  - `NewTempDir(rootDir)`: creates root dir, creates+locks instance lock, creates matching `temp-dir-*`.
  - `StageAddition()`: allocates unique temp path (`<counter>-addition`) for caller-created content.
  - `StagedAddition.Commit(dest)`: renames staged path to final destination, then invalidates `Path`.
  - `StageDeletion(path)`: renames existing file/dir into temp dir as `<counter>-<basename>`.
  - `Cleanup()`: removes temp dir, unlocks+deletes lock, invalidates object state; idempotent.
  - `RecoverStaleDirs(rootDir)`: scans lock/temp pairs, `TryLockPath` to detect stale, removes stale dir and lock.
  - `CleanupTemporaryDirectories(...)`: runs multiple cleanup funcs and joins errors.
- Documented invariants:
  - TempDir is single-goroutine oriented.
  - Instance is not reusable after cleanup.
  - Active-use detection is lock-file based.

### Dependencies
- Stdlib: `os`, `filepath`, `io/fs`, `errors`, `strings`, `strconv`, `fmt`.
- External/internal:
  - `go.podman.io/storage/internal/staging_lockfile`: lock creation, try-lock, unlock+delete.
  - `go.podman.io/storage/pkg/system`: `EnsureRemoveAll` for robust recursive deletion.
  - `github.com/sirupsen/logrus`: debug logging for repeated cleanup calls.

### Integration role
Sits in storage internals as a utility for transactional-ish file workflows: stage content, commit by rename, or defer deletion safely. Recovery path supports startup/maintenance cleanup of abandoned temp artifacts without deleting live temp dirs.

### Risks / edge cases
- `os.Rename` constraints: cross-filesystem commit/stage-deletion fails.
- No internal mutexing; concurrent use of one `TempDir` can race `counter` and lifecycle fields.
- `RecoverStaleDirs` treats lock acquisition failure as “in use” and silently skips; transient lock errors can defer cleanup indefinitely.
- `listPotentialStaleDirs` unions IDs from lock and dir names; malformed/manual files with matching prefixes may be considered candidates.
- `StageAddition` only returns a path; caller must create payload before commit and must commit before cleanup.
- Recovery aggregates errors but continues; partial cleanup states are possible (dir removed but unlock/delete failed, etc.).

### Study notes
- The lock filename ID is the source of truth tying `lock-*` and `temp-dir-*`.
- Cleanup ordering in `Cleanup()` intentionally removes data first, then releases lock.
- `CleanupTemporaryDirectories` is a small composition helper for multi-step operations that each return cleanup closures.

