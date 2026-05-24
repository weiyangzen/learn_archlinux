# Research: sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go

Source group: `group-037071-30a8fc7a2337`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/internal/libpathrs/error_unix.go`
- **Purpose:** Defines the Go-side error type for libpathrs calls on Linux and exposes idiomatic `error` + `Unwrap` behavior.
- **Important symbols/configuration:** `Error{description, errno}`, `(*Error).Error()`, `(*Error).Unwrap()`. Build-gated by `//go:build linux`.
- **Dependencies:** Only `syscall` (`syscall.Errno`).
- **Integration role:** Used by `fetchError` in the cgo wrapper to convert libpathrs error metadata into Go errors that can still be matched with `errors.Is(..., syscall.E*)`.
- **Risks:** If libpathrs returns no structured error info (`cErr == nil` in caller path), failures may surface as `nil`/less-informative errors upstream; relies on wrapper correctness.
- **Study notes:** Check how callers use `errors.Is`/`errors.As` with this type to confirm errno-based handling is actually wired through higher layers.

### `sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go`
- **Purpose:** Linux-only thin cgo wrapper around libpathrs C API for safe path resolution and procfs access.
- **Important symbols/configuration:** `#cgo pkg-config: pathrs`, `fetchError`, `OpenRoot/Reopen/InRoot*` family, `Proc*` family, `ProcBase` constants, `ProcfsOpenHow`, runtime `init()` constant-ABI assertions.
- **Dependencies:** cgo, system `libpathrs` (`pathrs.h`), `unsafe`, `syscall`, `fmt`.
- **Integration role:** Provides the vendored Go binding layer runc can call for constrained filesystem/procfs operations while delegating core resolution logic to native libpathrs.
- **Risks:**  
  - Uses cgo and dynamic linking via `pkg-config`; build/runtime dependency on host `pathrs` library.  
  - Returns FDs as `uintptr`; on error, negative C `int` becomes large `uintptr` (safe only if caller always checks `error`).  
  - Runtime `init()` panics on constant mismatch (ABI/version skew between compiled headers and runtime library expectations).  
  - Repeated readlink buffer growth loops may allocate heavily for pathological/mutating links (mitigated but still unbounded retry behavior).  
  - Manual `C.CString`/`C.free` and `unsafe` pointer use increases memory-safety footgun surface if edited incorrectly.
- **Study notes:**  
  - Verify exact libpathrs error boundary semantics around `__PATHRS_MAX_ERR_VALUE` to ensure success/error classification assumptions hold.  
  - Trace all call sites to confirm FD lifecycle (`close`) is always handled.  
  - Compare `InRootReadlink` and `ProcReadlinkat` for possible deduplication (already marked TODO).  
  - Confirm expected deployment model in runc builds (static vs dynamic linking is noted as an open TODO).

