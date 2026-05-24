# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fsutils/fsutils_linux.go

Source group: `group-028035-c5d3ed6ce9b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fsutils/fsutils_linux.go`

### Purpose
Linux-specific helper to detect whether the filesystem backing a directory supports `d_type` in directory entries (`struct dirent.d_type`). This is useful because some filesystems return `DT_UNKNOWN`, forcing callers to use extra `stat` calls.

### Important symbols / behavior
- `locateDummyIfEmpty(path string) (string, error)`
  - Ensures directory is non-empty before scanning dirents.
  - If empty, creates a temp file (`fsutils-dummy*`) and returns its path so caller can remove it later.
- `SupportsDType(path string) (bool, error)`
  - Main API.
  - Creates/removes dummy entry when needed.
  - Iterates raw dirents and returns:
    - `false` if any entry has `ent.Type == unix.DT_UNKNOWN`
    - `true` otherwise
  - Guards against no entries visited with explicit error.
- `iterateReadDir(path string, fn func(*unix.Dirent) bool) error`
  - Low-level loop around `unix.ReadDirent`.
  - Parses records via `unsafe.Pointer` and `ent.Reclen`.
  - Supports early stop when callback returns `true`.

### Dependencies
- Standard library: `os`, `fmt`, `unsafe`
- External: `golang.org/x/sys/unix` (`ReadDirent`, `Dirent`, `DT_UNKNOWN`)

### Integration role
Part of vendored Podman storage utilities (`go.podman.io/storage/pkg/fsutils`). Likely used by storage-driver setup/probing logic to decide whether directory traversal can rely on `d_type` or needs fallback metadata lookups.

### Risks / edge cases
- Uses `unsafe` and raw dirent parsing; correctness depends on valid `Reclen` from kernel.
- Directory may change during iteration (concurrent modifications), though function only needs one unknown/known signal.
- Dummy file creation can fail on permission/readonly/odd mount scenarios.
- If callback never sees entries (unexpected), function returns explicit error to avoid false positives.

### Study notes
- Key design choice: avoid false “supported” result on empty directories by forcing at least one entry.
- Early-exit optimization: stop scanning as soon as `DT_UNKNOWN` appears.
- Linux build tag ensures syscall-specific implementation is isolated from other platforms.

