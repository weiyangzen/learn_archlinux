# Research: sources/virtualization-containers/buildah/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go

Source group: `group-027612-1a9e4611bc26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/cyphar.com/go-pathrs/internal/libpathrs/error_unix.go`
- **Purpose:** Defines the Go-side error type for the internal `libpathrs` wrapper on Linux, carrying both human-readable description and optional `errno`.
- **Important symbols/configuration:**
  - `type Error struct { description string; errno syscall.Errno }`
  - `(*Error).Error()` returns only the textual description.
  - `(*Error).Unwrap()` exposes `errno` when non-zero, enabling `errors.Is`/`errors.As` matching against syscall errors.
  - Build constraint: `//go:build linux` (with TODO to widen to unix after minimum Go bump).
- **Dependencies:** Go `syscall` package only.
- **Integration role:** Canonical error object produced by `fetchError` in the cgo wrapper file; centralizes translation from libpathrs error info to Go errors.
- **Risks:**
  - If `description` is empty or inconsistent from C side, callers may get weak top-level messages.
  - `Unwrap()` returns `nil` when `errno==0`, so matching by errno depends on correct C population of `saved_errno`.
- **Study notes:** This type is intentionally minimal and designed for idiomatic Go error chains rather than rich structured metadata.

## `sources/virtualization-containers/buildah/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go`
- **Purpose:** Thin Linux cgo bridge from Go to `libpathrs` C API for safe path resolution and controlled filesystem/procfs operations.
- **Important symbols/configuration:**
  - cgo setup: `#cgo pkg-config: pathrs`, `#include <pathrs.h>`, helper `cast_ptr(void*)`.
  - `fetchError(errID C.int)` maps libpathrs return/error IDs to `*Error` via `pathrs_errorinfo`.
  - Wrapper functions for root-scoped operations: `OpenRoot`, `Reopen`, `InRootResolve*`, `InRootOpen`, `InRootReadlink`, mutate ops (`InRootUnlink`, `InRootRename`, `InRootMkdirAll`, etc.).
  - Proc-related API: `ProcBase`, constants (`ProcRoot`, `ProcSelf`, `ProcThreadSelf`, masks), `ProcPid`, `ProcOpenat`, `ProcReadlinkat`.
  - Procfs API: `ProcfsOpenHow`, `ProcfsNewUnmasked`, `(*ProcfsOpenHow).Flags()`, `ProcfsOpen`.
  - Runtime constant validation in `init()` with `assertEqual(...)` to guard cgo constant-casting issues.
- **Dependencies:**
  - Go: `fmt`, `syscall`, `unsafe`.
  - C/libpathrs via cgo and system `pkg-config` resolution.
- **Integration role:** Vendor-internal syscall boundary layer used by higher-level Go code to enforce in-root path safety semantics while preserving low-level fd-based control.
- **Risks:**
  - Heavy reliance on C ABI and installed `libpathrs`; build/runtime breakage if headers/library mismatch.
  - `init()` panics on constant mismatch, causing hard startup failure (good safety, but operationally abrupt).
  - `uintptr`/`C.int` fd conversions assume fd fits int semantics expected by C API.
  - Readlink retry loops (`size += int(n)`) can grow buffers significantly on hostile/changing link targets, though comments acknowledge DoS considerations.
  - Memory-safety correctness depends on strict cgo patterns (`CString`/`free`, buffer pointer casting).
- **Study notes:**
  - This file is mostly mechanical wrappers; the highest-value reading is `fetchError`, the two readlink loops, and proc constant validation logic.
  - The open-coded proc constants are a compatibility workaround for known cgo constant signedness behavior (documented in comments).

