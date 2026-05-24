# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fsutils/fsutils_linux.go

Source group: `group-037572-b7c201d5864d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fsutils/fsutils_linux.go`

**Purpose**
- Linux-specific utility to detect whether the filesystem at a given directory path provides reliable `d_type` values in directory entries.
- Exposes `SupportsDType(path)` as the main capability check.

**Important symbols / behavior**
- `locateDummyIfEmpty(path) (string, error)`
  - Ensures target directory has at least one entry by creating a temp file when empty.
  - Returns created temp file path (or empty string if directory already non-empty).
- `SupportsDType(path) (bool, error)`
  - Calls `locateDummyIfEmpty`, then scans dirents via `iterateReadDir`.
  - Marks filesystem unsupported if any `unix.Dirent.Type == unix.DT_UNKNOWN`.
  - Errors if zero dirents were visited (defensive sanity check).
- `iterateReadDir(path, fn func(*unix.Dirent) bool) error`
  - Uses low-level `unix.ReadDirent` loop on directory fd with a fixed 4096-byte buffer.
  - Walks records by `ent.Reclen`; callback can stop early by returning `true`.

**Dependencies**
- Standard library: `os`, `fmt`, `unsafe`.
- Syscalls/types: `golang.org/x/sys/unix` (`ReadDirent`, `Dirent`, `DT_UNKNOWN`).

**Integration role**
- Serves as a runtime filesystem capability probe for higher storage/container logic.
- Enables callers to branch behavior depending on whether directory entry type metadata is trustworthy.

**Risks / edge cases**
- Uses `unsafe.Pointer` and manual record traversal; correctness depends on valid `Reclen` from kernel data.
- Concurrency/race potential: directory contents may change during probing.
- Temporary file creation/removal can fail due to permissions or concurrent cleanup.
- Detection policy is conservative: one `DT_UNKNOWN` makes result `false`, which may be correct but can reduce feature usage on mixed/odd filesystems.

**Study notes**
- `d_type` support is checked empirically, not by filesystem type lookup.
- Empty-directory handling is essential; otherwise probe could produce no dirents and ambiguous result.
- Early-stop callback pattern minimizes work once unsupported state is proven.

