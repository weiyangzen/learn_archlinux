# Research: sources/virtualization-containers/moby/daemon/internal/directory/directory_windows.go

Source group: `group-032447-244ac4cf6b0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/directory/directory.go`
- **Purpose:** Public package entrypoint for directory sizing.
- **Important symbols/configuration:** `Size(ctx, dir)` is a thin wrapper over platform-specific `calcSize`.
- **Dependencies:** `context` only.
- **Integration role:** Provides stable API while delegating implementation to build-tagged files (`directory_unix.go` / `directory_windows.go`).
- **Risks:** None in this file itself; behavior risks come from `calcSize`.
- **Study notes:** This file is intentionally minimal to keep call sites platform-agnostic.

### `sources/virtualization-containers/moby/daemon/internal/directory/directory_test.go`
- **Purpose:** Validates size accounting behavior across empty/non-empty, nested, and missing-path cases.
- **Important symbols/configuration:** Tests call `Size(context.Background(), ...)`; fixtures use `t.TempDir()`, `os.CreateTemp`, `os.MkdirTemp`.
- **Dependencies:** Go `testing`, `os`, `context`.
- **Integration role:** Serves as executable spec for expected semantics:
  - Empty dir => `0`
  - Empty files ignored
  - Nested file sizes included recursively
  - Non-existent top-level path returns error
- **Risks:**
  - Tests often ignore returned errors (`size, _ := ...`), so some failure modes could be hidden.
  - Two tests pass `file.Name()` (file path) while comments describe directory behavior; this implicitly asserts `Size` also works when root path is a file.
- **Study notes:** No explicit coverage of context cancellation, hard links, symlinks, permission errors, or concurrent mutation beyond disappearing entries.

### `sources/virtualization-containers/moby/daemon/internal/directory/directory_unix.go`
- **Purpose:** Unix implementation of recursive size calculation (`linux/freebsd/darwin`).
- **Important symbols/configuration:**
  - Build tag: `//go:build linux || freebsd || darwin`
  - `calcSize(ctx, dir)` with `filepath.Walk`
  - `data map[uint64]struct{}` for inode de-duplication
  - `syscall.Stat_t.Ino` used to avoid double-counting hard links
- **Dependencies:** `context`, `os`, `path/filepath`, `syscall`.
- **Integration role:** Core behavior for Unix daemon internals where disk usage accounting should be hard-link aware.
- **Risks:**
  - Assumes `fileInfo.Sys()` is `*syscall.Stat_t`; unusual filesystems or mock FS behavior could panic if type assertion fails.
  - Uses `filepath.Walk` (`os.FileInfo` path), not `WalkDir`; potentially higher syscall overhead.
  - Cancellation is checked per visited node, so very large directories may have slight cancellation latency.
- **Study notes:** Correctly ignores vanished non-root children (`os.IsNotExist`) but returns errors for missing root or other walk errors.

### `sources/virtualization-containers/moby/daemon/internal/directory/directory_windows.go`
- **Purpose:** Windows implementation of recursive size calculation.
- **Important symbols/configuration:**
  - `calcSize(ctx, dir)` via `filepath.Walk`
  - Same missing-entry and cancellation handling as Unix version
  - No inode/hard-link de-dup map
- **Dependencies:** `context`, `os`, `path/filepath`.
- **Integration role:** Platform-specific fallback where size is simple sum of non-zero, non-directory entries.
- **Risks:**
  - Hard-linked files can be double-counted on Windows (unlike Unix implementation).
  - Same `filepath.Walk` tradeoffs and cancellation granularity as Unix.
- **Study notes:** Behavior parity is high with Unix except hard-link handling; this divergence is likely intentional due to platform/stat differences.

