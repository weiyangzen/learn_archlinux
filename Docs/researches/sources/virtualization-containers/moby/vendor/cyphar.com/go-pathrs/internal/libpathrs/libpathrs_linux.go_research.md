# Research: sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go

Source group: `group-032846-7ee18784e142`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/internal/libpathrs/error_unix.go`

**Purpose**
- Defines the Go-side error wrapper for libpathrs on Linux builds.
- Preserves both a human-readable message and an underlying `errno` for unwrapping.

**Important symbols / configuration**
- Build tag: `//go:build linux` (with TODO to move to broader unix when minimum Go version allows).
- `type Error struct { description string; errno syscall.Errno }`.
- `(*Error).Error()` returns only `description`.
- `(*Error).Unwrap()` returns `errno` when non-zero, otherwise `nil`.

**Dependencies**
- `syscall` for `Errno`.

**Integration role**
- Used by the C wrapper layer to convert libpathrs errorinfo into standard Go `error` values that still support `errors.Is`/`errors.As` via `Unwrap`.

**Risks**
- If `description` is empty or low-quality from C, `Error()` output is weak.
- `Unwrap()` returns `nil` for zero errno, so callers relying only on unwrap behavior need to handle that distinction.

**Study notes**
- This type is intentionally minimal; main behavior is compatibility with Go error chaining while preserving libpathrs-originated text.


### FILE: `sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go`

**Purpose**
- Provides a thin Linux-only cgo wrapper over `libpathrs` C APIs for safe in-root/proc path operations.

**Important symbols / configuration**
- Build tag: `//go:build linux`.
- cgo linkage: `#cgo pkg-config: pathrs`, includes `<pathrs.h>`.
- `fetchError(errID C.int)` maps libpathrs error IDs to `*Error` via `pathrs_errorinfo`.
- Wrapper functions for root-scoped ops: `OpenRoot`, `Reopen`, `InRootResolve`, `InRootOpen`, `InRootReadlink`, `InRoot*` mutation ops (`Mkdir`, `Rename`, `Unlink`, etc.).
- Proc-related API surface:
  - `type ProcBase C.pathrs_proc_base_t`.
  - Open-coded constants (`ProcRoot`, `ProcSelf`, masks, etc.) due to cgo constant signedness issue.
  - Runtime `init()` assertions verifying Go constants match C constants.
  - `ProcPid`, `ProcOpenat`, `ProcReadlinkat`.
- Procfs API:
  - `type ProcfsOpenHow C.pathrs_procfs_open_how`.
  - `Flags()` exposes pointer to internal struct field.
  - `ProcfsOpen()` calls `pathrs_procfs_open` with explicit struct size.

**Dependencies**
- Go: `fmt`, `syscall`, `unsafe`.
- Native: `libpathrs` shared/static availability via `pkg-config`, C ABI from `pathrs.h`.

**Integration role**
- Acts as the boundary layer between higher-level Go code and libpathrs C semantics.
- Normalizes C return/error conventions into Go `error`.
- Exposes secure path resolution/open primitives likely used by container/runtime filesystem safety paths.

**Risks**
- cgo and external library dependency can fail at build/runtime if `pathrs` is missing or ABI-mismatched.
- Several fd-returning wrappers cast C fd values to `uintptr` before error check; callers must rely on returned `error` and not fd value alone.
- `InRootReadlink`/`ProcReadlinkat` growth loop can repeatedly reallocate under adversarially changing link sizes (mitigated partially by growing by returned size, but still unbounded loop potential).
- `int`/`C.int` conversions could truncate on exotic platforms, though this file is Linux-targeted and appears aligned with expected fd/flag widths.
- `Flags()` returns direct pointer into cgo struct field, so misuse can violate expected flag invariants.

**Study notes**
- This file is intentionally “thin”: very little policy, mostly memory conversion and error translation.
- Runtime constant assertions are a defensive guard against subtle cgo constant conversion bugs, and are a key maintenance detail.

