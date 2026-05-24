# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/tempdir/tempdir.go

Source group: `group-028022-b43f51639dc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/tempdir/tempdir.go`

### Purpose
Implements a per-operation temporary directory manager with lock-file coordination for safe staging of additions/deletions and crash/stale cleanup. It provides:
- lifecycle-managed temp dirs (`NewTempDir` → `Stage*` → `Cleanup`)
- optional batch cleanup helper (`CleanupTemporaryDirectories`)
- stale temp-dir recovery (`RecoverStaleDirs`) based on lock acquisition.

### Important symbols and configuration
- Constants:
  - `tempDirPrefix = "temp-dir-"`
  - `tempdirLockPrefix = "lock-"`
- `TempDir`:
  - `RootDir`: parent area for all temp dirs/locks.
  - `tempDirPath`, `tempDirLock`, `tempDirLockPath`: internal active instance state.
  - `counter`: monotonic suffix source for unique staged names.
- `StagedAddition`:
  - `Path`: caller writes file/dir here.
  - `Commit(destination)`: `os.Rename`, then invalidates `Path` to discourage reuse.
- Core functions:
  - `NewTempDir(rootDir)`: creates root, lock file, then matching temp dir.
  - `StageAddition()`: reserves unique temp path (does not create file).
  - `StageDeletion(path)`: renames target into temp dir with `counter-baseName`.
  - `Cleanup()`: removes temp dir, unlocks+deletes lock, makes instance inactive.
  - `RecoverStaleDirs(rootDir)`: scans prefix matches, tries lock; if lockable, removes dir + lock.
  - `CleanupTemporaryDirectories(...)`: runs cleanup callbacks and joins errors.

### Dependencies
- Stdlib: `os`, `path/filepath`, `io/fs`, `errors`, `strings`, `strconv`, `fmt`.
- External/internal:
  - `staging_lockfile` for `CreateAndLock`, `TryLockPath`, `UnlockAndDelete`.
  - `system.EnsureRemoveAll` for robust recursive deletion.
  - `logrus` for idempotent cleanup debug logging.

### Integration role
This module is a transactional staging utility used by higher-level storage flows that need:
- atomic-ish finalization via same-filesystem `rename`
- deferred cleanup orchestration
- resilience against leftovers from interrupted processes (stale recovery).

It bridges operation-level file movement and process-level safety with lock files in a shared root directory.

### Risks / caveats
- Concurrency model: explicitly “single goroutine”; `counter` and mutable fields are unsynchronized.
- `os.Rename` constraints: source/destination must be same filesystem; destination must not preexist for intended semantics.
- `StageAddition` only returns a path; caller must create content and commit before cleanup.
- Partial recovery/cleanup failures are aggregated; callers must inspect joined error.
- `listPotentialStaleDirs` matches by prefix and unions IDs from dirs and locks; unusual names with matching prefixes could be considered candidates.

### Study notes
- Key invariant: active `TempDir` always holds an exclusive instance lock (`RootDir/lock-*`).
- “Stale” is defined operationally: lock can be acquired now.
- `Cleanup()` is idempotent via nil lock check and state reset-before-unlock pattern.
- Good follow-up reading: `staging_lockfile` implementation to understand lock semantics across processes/platforms.

