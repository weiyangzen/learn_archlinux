# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fsverity/fsverity_unsupported.go

Source group: `group-028036-6112f202e95b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fsverity/fsverity_linux.go`

**Purpose**
- Linux implementation of fs-verity helpers: enable verity metadata on a file and read its measured digest.

**Important symbols / configuration**
- `type verityDigest`: wraps `unix.FsverityDigest` plus fixed `Buf [64]byte`.
- `EnableVerity(description string, fd int) error`:
  - Uses `unix.FsverityEnableArg` with:
    - `Version: 1`
    - `Hash_algorithm: FS_VERITY_HASH_ALG_SHA256`
    - `Block_size: 4096`
  - Calls `ioctl(FS_IOC_ENABLE_VERITY)`.
  - Treats `EEXIST` as non-fatal (idempotent behavior).
- `MeasureVerity(description string, fd int) (string, error)`:
  - Sets `digest.Fsv.Size = 64` before ioctl.
  - Calls `ioctl(FS_IOC_MEASURE_VERITY)`.
  - Returns hex string of `digest.Buf[:digest.Fsv.Size]`.

**Dependencies**
- Go stdlib: `errors`, `fmt`, `syscall`, `unsafe`.
- External: `golang.org/x/sys/unix` for fs-verity structs/constants/ioctl numbers.

**Integration role**
- Provides a small OS-specific abstraction for higher layers in `go.podman.io/storage` to enable and verify immutable file integrity on Linux filesystems supporting fs-verity.

**Risks / edge cases**
- Uses raw `syscall.Syscall` + `unsafe.Pointer`; correctness depends on kernel ABI and struct layout from `x/sys/unix`.
- Fixed buffer size `64` is safe for SHA-256 output but could be limiting if algorithm/config changes.
- Assumes Linux kernel/filesystem support; unsupported filesystem or kernel config will fail at ioctl.
- No explicit fd mode validation; relies on kernel error responses and caller discipline.

**Study notes**
- `EEXIST` handling indicates intentional repeat-safe enable path.
- Digest output is raw hex without algorithm prefix/metadata; consumers must already know algorithm context (currently SHA-256).

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fsverity/fsverity_unsupported.go`

**Purpose**
- Non-Linux fallback implementation for the same API surface.

**Important symbols / configuration**
- Build tag: `//go:build !linux`.
- `EnableVerity(...)` and `MeasureVerity(...)` both return `"fs-verity is not supported on this platform"` errors.

**Dependencies**
- Only `fmt` from stdlib.

**Integration role**
- Keeps API uniform across platforms so callers compile everywhere; runtime behavior clearly signals unsupported platform.

**Risks / edge cases**
- Any caller assuming fs-verity availability without OS gating will fail at runtime on non-Linux.
- Error text is generic (no platform details), which may reduce diagnosability slightly.

**Study notes**
- This pattern pairs with `fsverity_linux.go` via build constraints to provide clean compile-time OS selection without conditional logic in callers.

