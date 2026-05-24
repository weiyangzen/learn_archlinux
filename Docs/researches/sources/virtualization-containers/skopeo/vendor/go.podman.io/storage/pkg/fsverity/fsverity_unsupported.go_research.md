# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fsverity/fsverity_unsupported.go

Source group: `group-037573-8c81c189ec61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fsverity/fsverity_linux.go`

**Purpose**
- Linux-specific implementation of fs-verity helpers for file integrity hardening and digest measurement.
- Exposes two package-level functions: `EnableVerity` and `MeasureVerity`.

**Important symbols / configuration**
- `verityDigest`:
  - Wraps `unix.FsverityDigest` plus fixed `Buf [64]byte` for digest output.
- `EnableVerity(description, fd)`:
  - Builds `unix.FsverityEnableArg` with:
    - `Version: 1`
    - `Hash_algorithm: FS_VERITY_HASH_ALG_SHA256`
    - `Block_size: 4096`
  - Calls `ioctl(fd, FS_IOC_ENABLE_VERITY, &enableArg)`.
  - Treats `EEXIST` as non-fatal (idempotent behavior if already enabled).
- `MeasureVerity(description, fd)`:
  - Sets `digest.Fsv.Size = 64` before ioctl call.
  - Calls `ioctl(fd, FS_IOC_MEASURE_VERITY, &digest)`.
  - Returns lowercase hex digest using reported `digest.Fsv.Size`.

**Dependencies**
- Standard: `errors`, `fmt`, `syscall`, `unsafe`.
- External: `golang.org/x/sys/unix` for fs-verity constants/structs and ioctl numbers.

**Integration role**
- Serves as low-level OS binding used by higher layers in `go.podman.io/storage` to:
  - enable immutable integrity verification on files,
  - retrieve verity measurements for validation/trust workflows.
- Encapsulates raw ioctl details behind simple Go APIs.

**Risks / caveats**
- Uses `syscall.Syscall` + `unsafe.Pointer`: sensitive to ABI/kernel struct compatibility.
- Assumes digest buffer max 64 bytes; currently matches SHA-256 usage but could be tight if algorithm/format expectations change.
- Comment says file “must be opened in read-only mode”; kernel behavior and caller open flags must align or ioctl may fail.
- Returns raw syscall errors wrapped with context; caller must handle permission/kernel-support errors.

**Study notes**
- Useful to cross-check with Linux `fsverity.h` ioctl contracts (`FS_IOC_ENABLE_VERITY`, `FS_IOC_MEASURE_VERITY`).
- Verify whether `digest.Fsv.Size` semantics are “input buffer cap” vs “output actual size” across kernels.
- Confirm lifecycle assumptions: when file contents can no longer change after enabling verity.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fsverity/fsverity_unsupported.go`

**Purpose**
- Non-Linux fallback (`//go:build !linux`) that keeps API parity while explicitly rejecting fs-verity operations.

**Important symbols / configuration**
- `EnableVerity(...)` always returns `"fs-verity is not supported on this platform"`.
- `MeasureVerity(...)` always returns same error and empty digest string.

**Dependencies**
- Standard library only: `fmt`.

**Integration role**
- Ensures package compiles on unsupported OSes while providing deterministic runtime failure.
- Lets higher-level code call the same symbols cross-platform and branch on returned errors.

**Risks / caveats**
- Error string matching in callers is brittle if they depend on exact text.
- No typed sentinel error exported here; callers may have limited structured handling.

**Study notes**
- Check whether upstream callers treat this as expected capability absence vs hard failure.
- If portability handling is important, consider introducing/exporting a stable sentinel error for feature detection.

