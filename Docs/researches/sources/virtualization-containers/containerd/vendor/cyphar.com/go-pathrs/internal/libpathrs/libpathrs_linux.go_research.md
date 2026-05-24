# Research: sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go

Source group: `group-028633-620b13fe55b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/internal/libpathrs/error_unix.go`

- **Purpose:** Defines the Go-side error wrapper for libpathrs on Linux, carrying both a human-readable description and optional `errno`.
- **Important symbols/configuration:**
  - `type Error struct { description string; errno syscall.Errno }`
  - `(*Error).Error()` returns only `description`.
  - `(*Error).Unwrap()` exposes `errno` when non-zero, enabling `errors.Is`/`errors.As` behavior against syscall errors.
  - Build constraint: `//go:build linux` (with TODO to broaden to unix when minimum Go version changes).
- **Dependencies:** Standard library `syscall`; consumed by wrapper logic in `libpathrs_linux.go`.
- **Integration role:** Provides the canonical error type returned by `fetchError(...)` so callers can both log stable text and inspect underlying kernel error codes.
- **Risks:** If libpathrs returns no description or inconsistent errno semantics, callers may get limited diagnostics (`description` drives `Error()` output).
- **Study notes:** The `Unwrap` contract is the key interoperability point with Go error handling; this file is intentionally minimal and policy-free.

## `sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go`

- **Purpose:** Thin cgo bridge from Go to libpathrs C API for safe in-root path operations and procfs-related helpers on Linux.
- **Important symbols/configuration:**
  - cgo setup: `#cgo pkg-config: pathrs`, `#include <pathrs.h>`, helper `cast_ptr(void*)`.
  - `fetchError(errID C.int)` maps libpathrs error IDs to `*Error` via `pathrs_errorinfo`.
  - In-root wrappers: `OpenRoot`, `Reopen`, `InRootResolve`, `InRootOpen`, `InRootReadlink`, `InRoot*` mutators (`Mkdir`, `Rename`, `Unlink`, etc.).
  - Proc wrappers/types: `ProcBase`, `ProcPid`, `ProcOpenat`, `ProcReadlinkat`, `ProcfsOpenHow`, `ProcfsOpen`.
  - Hardcoded `Proc*` constants plus `init()` runtime assertions against C constants (workaround for cgo constant-signing issue).
  - Build constraint: Linux only.
- **Dependencies:**
  - External system library `libpathrs` (via pkg-config and cgo).
  - Go stdlib: `fmt`, `syscall`, `unsafe`.
  - Companion error type from `error_unix.go`.
- **Integration role:** This is the low-level boundary layer vendored into containerd’s tree; higher-level packages can perform path-safe filesystem/proc operations without directly handling C memory/error conventions.
- **Risks:**
  - Requires libpathrs availability at build/link/runtime; packaging mismatch can break builds.
  - Uses `C.int` for file descriptors while API exposes `uintptr`; potential truncation risk on unusual platforms (mitigated by Linux assumptions).
  - `readlink` loops rely on dynamic growth behavior; malformed or rapidly changing targets could cause repeated allocations.
  - Runtime `panic` in `init()` if constant checks fail, causing hard startup failure rather than graceful degradation.
  - Extensive `unsafe`/cgo boundary means memory and ABI correctness is critical.
- **Study notes:**
  - `fetchError` semantics hinge on `__PATHRS_MAX_ERR_VALUE` threshold and are central to all wrappers.
  - The constant open-coding + `init` verification is a deliberate correctness guard around known cgo limitations.
  - `ProcfsOpenHow.Flags()` exposes internal struct field mutability across package boundaries due to Go visibility constraints.

