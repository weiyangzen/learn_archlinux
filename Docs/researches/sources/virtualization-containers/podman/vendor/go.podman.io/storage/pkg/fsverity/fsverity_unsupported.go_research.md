# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fsverity/fsverity_unsupported.go

Source group: `group-035765-1726bb20fa72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fsverity/fsverity_linux.go`

- **Purpose**
  - Linux implementation of fs-verity helpers: enable verity metadata on a file and read back its verity digest.

- **Important symbols / configuration**
  - `type verityDigest struct { Fsv unix.FsverityDigest; Buf [64]byte }`
    - Wraps kernel digest header + fixed buffer for ioctl output.
  - `EnableVerity(description string, fd int) error`
    - Builds `unix.FsverityEnableArg` with:
      - `Version: 1`
      - `Hash_algorithm: unix.FS_VERITY_HASH_ALG_SHA256`
      - `Block_size: 4096`
    - Calls `ioctl(fd, FS_IOC_ENABLE_VERITY, &enableArg)`.
    - Treats `EEXIST` as non-fatal (idempotent behavior).
  - `MeasureVerity(description string, fd int) (string, error)`
    - Sets `digest.Fsv.Size = 64`, calls `ioctl(fd, FS_IOC_MEASURE_VERITY, &digest)`.
    - Returns hex string of `digest.Buf[:digest.Fsv.Size]`.

- **Dependencies**
  - Stdlib: `errors`, `fmt`, `syscall`, `unsafe`.
  - External: `golang.org/x/sys/unix` for fs-verity structs/constants and errno values.

- **Integration role**
  - Acts as the OS-specific low-level bridge for content integrity in storage paths.
  - Exposes small stable API (`EnableVerity`, `MeasureVerity`) for higher-level storage/image logic without requiring callers to handle ioctl details.

- **Risks / edge cases**
  - Relies on kernel/filesystem fs-verity support; unsupported filesystems or old kernels fail at ioctl.
  - Comment says file must be read-only, but function does not validate fd flags itself.
  - Fixed `[64]byte` buffer assumes digest output fits; future/alternate algorithms larger than 64 would be constrained.
  - Raw `syscall.Syscall` + `unsafe.Pointer` is low-level and easy to misuse if structs/constants change.

- **Study notes**
  - Verify call sites ensure correct file open mode and lifecycle before enabling/measuring.
  - Check whether callers depend on SHA-256 specifically or should tolerate other hash algorithms.
  - Confirm how returned digest string is stored/compared (format stability, expected length).


### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fsverity/fsverity_unsupported.go`

- **Purpose**
  - Non-Linux fallback implementation (guarded by `//go:build !linux`) that preserves API shape but always reports unsupported platform.

- **Important symbols / configuration**
  - `EnableVerity(...) error` returns `"fs-verity is not supported on this platform"`.
  - `MeasureVerity(...) (string, error)` returns empty string plus same unsupported error.

- **Dependencies**
  - Stdlib only: `fmt`.

- **Integration role**
  - Keeps cross-platform builds compiling by providing stubs for platforms without Linux fs-verity ioctl support.
  - Lets higher layers handle capability at runtime via returned errors instead of compile-time branching.

- **Risks / edge cases**
  - Error text is plain string (no sentinel/typed error), so robust feature-detection requires string matching unless wrapped upstream.
  - Callers that assume Linux behavior without checking errors will fail functionally on non-Linux.

- **Study notes**
  - Inspect upstream handling for graceful degradation when these errors surface.
  - Consider whether a shared exported sentinel error would make platform capability checks safer.

