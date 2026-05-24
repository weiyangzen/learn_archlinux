# Research: sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go

Source group: `group-035107-0ca445139ecc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/internal/libpathrs/error_unix.go`

- **Purpose**
  - Defines the Go-side error wrapper for libpathrs on Linux builds.
  - Preserves both human-readable description and underlying `errno` from C.

- **Important symbols / configuration**
  - `type Error struct { description string; errno syscall.Errno }`
  - `(*Error).Error()` returns only `description`.
  - `(*Error).Unwrap()` exposes `errno` when non-zero, enabling `errors.Is` / `errors.As` against syscall errors.
  - Build tag: `//go:build linux` (comment notes future move to `unix` after minimum Go version bump).

- **Dependencies**
  - Standard library `syscall`.
  - Consumed by wrapper code in the same package (`fetchError` in `libpathrs_linux.go`).

- **Integration role**
  - Canonical error type for all C API wrapper calls in this package.
  - Bridges C error reporting into idiomatic Go error chaining.

- **Risks**
  - `Error()` omits errno text, so logs that print only `%v` may lose low-level detail unless callers unwrap.
  - Linux-only build gating can hide portability issues until non-Linux integration attempts.

- **Study notes**
  - Check caller behavior for `errors.Is(err, syscall.ENOENT)` patterns to confirm unwrapping is relied upon.
  - Verify whether any code expects errno in error string rather than via `Unwrap()`.

---

### `sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go`

- **Purpose**
  - Thin cgo wrapper around `libpathrs` C API for safe path resolution and in-root/procfs operations on Linux.
  - Converts Go inputs to C, invokes `pathrs_*`, and maps returned status/fd values to Go `(result, error)`.

- **Important symbols / configuration**
  - cgo setup:
    - `#cgo pkg-config: pathrs`
    - `#include <pathrs.h>`
    - helper `cast_ptr(void*)` for pointer conversion.
  - Core error mapping:
    - `fetchError(errID C.int)` interprets libpathrs error-encoded returns and constructs `*Error`.
    - Uses `C.__PATHRS_MAX_ERR_VALUE` threshold convention.
  - Wrapper families:
    - Root/in-root ops: `OpenRoot`, `Reopen`, `InRootResolve*`, `InRootOpen`, `InRootReadlink`, `InRoot{Rmdir,Unlink,RemoveAll,Creat,Rename,Mkdir,MkdirAll,Mknod,Symlink,Hardlink}`.
    - Proc ops: `ProcBase`, constants (`ProcRoot`, `ProcSelf`, `ProcThreadSelf`, masks), `ProcPid`, `ProcOpenat`, `ProcReadlinkat`.
    - Procfs ops: `ProcfsOpenHow`, `ProcfsNewUnmasked`, `(*ProcfsOpenHow).Flags()`, `ProcfsOpen`.
  - Constant handling workaround:
    - Open-coded `ProcBase` constants due to cgo signed-conversion issue.
    - `init()` runtime assertions validate Go constants against C constants; panic on mismatch.
  - Readlink behavior:
    - `InRootReadlink` and `ProcReadlinkat` dynamically grow buffer based on returned size to handle truncation.

- **Dependencies**
  - C library `libpathrs` via pkg-config (`pathrs` package).
  - Go stdlib: `fmt`, `syscall`, `unsafe`.
  - Relies on C ABI details from `pathrs.h` (error encoding, struct layout, constant values).

- **Integration role**
  - Serves as the vendor-internal boundary between Podman’s Go code and libpathrs primitives.
  - Encapsulates unsafe/cgo details so higher layers can use Go-style APIs with typed returns and errors.

- **Risks**
  - cgo/runtime dependency on system `libpathrs` and `pkg-config` can cause build/runtime packaging friction.
  - Widespread `int`/fd casting (`uintptr` <-> `C.int`) assumes fd-sized values remain safe across boundaries.
  - `init()` panics if constant assumptions diverge from linked libpathrs version.
  - Dynamic readlink loops mitigate truncation but still rely on repeated allocation; unusual changing targets could stress loops.
  - TODOs indicate unresolved design points (static linking strategy, code duplication between readlink wrappers).

- **Study notes**
  - Validate expected semantics of `__PATHRS_MAX_ERR_VALUE` and negative/positive return domains from upstream `pathrs.h`.
  - Inspect callers for fd lifecycle (`close`) correctness since wrappers return raw `uintptr`.
  - Consider whether shared helper can deduplicate readlink loop logic without losing safety/comments.
  - Track libpathrs version compatibility: runtime assertion failures are a key signal during upgrades.

