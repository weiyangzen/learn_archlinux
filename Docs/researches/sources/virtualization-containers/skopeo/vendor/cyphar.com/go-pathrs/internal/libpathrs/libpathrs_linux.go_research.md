# Research: sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go

Source group: `group-037231-43ef649ac3a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/internal/libpathrs/error_unix.go`

**Purpose**
- Defines the Go-side error type for the internal `libpathrs` CGO wrapper on Linux.
- Encapsulates libpathrs textual error info plus saved `errno`.

**Important symbols / configuration**
- Build tag: `//go:build linux` (explicitly Linux-only despite TODO mentioning future `unix` tag).
- `type Error struct { description string; errno syscall.Errno }`.
- `(*Error).Error()`: returns only libpathrs description string.
- `(*Error).Unwrap()`: exposes `errno` when non-zero for `errors.Is`/`errors.As` compatibility.

**Dependencies**
- Go stdlib `syscall` only.
- Consumed by wrapper code that constructs `Error` instances from C error info.

**Integration role**
- Central error surface for all wrapper calls in `libpathrs_linux.go`.
- Enables layered handling: human-readable message + low-level errno classification.

**Risks**
- `Error()` omits errno text/value; logs relying only on `err.Error()` may lose detail.
- Linux-only build tag may fragment behavior if non-Linux ports are later added.

**Study notes**
- Check callers for `errors.Is(err, syscall.ENOENT)`-style matching (enabled via `Unwrap`).
- If debugging quality matters, consider whether formatting should include errno in message.


## `sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/internal/libpathrs/libpathrs_linux.go`

**Purpose**
- Thin CGO bridge from Go to `libpathrs` C API for safe path resolution and constrained filesystem/procfs operations.
- Provides Go-friendly wrappers for open/resolve/readlink/create/remove/rename/proc helpers.

**Important symbols / configuration**
- Build tag: Linux-only.
- CGO config: `#cgo pkg-config: pathrs`, includes `<pathrs.h>`.
- `fetchError(errID C.int)`: maps libpathrs return/error IDs into Go `*Error` (from `error_unix.go`).
- Wrapper families:
  - Root/in-root: `OpenRoot`, `InRootResolve`, `InRootOpen`, `InRootReadlink`, `InRoot*` mutation ops.
  - Proc helpers: `ProcBase`, constants (`ProcRoot`, `ProcSelf`, `ProcThreadSelf`, masks/types), `ProcPid`, `ProcOpenat`, `ProcReadlinkat`.
  - Procfs open struct: `ProcfsOpenHow`, `Flags()`, `ProcfsOpen`.
- Runtime constant validation in `init()`:
  - Open-coded Go constants are asserted against C constants to detect CGO signedness/constant-cast pitfalls.
- Special C helper: `cast_ptr(void*)` workaround for pointer passing from Go buffers.

**Dependencies**
- Go: `fmt`, `syscall`, `unsafe`.
- C/libpathrs ABI via CGO and `pkg-config`.
- Relies on libpathrs error encoding (`__PATHRS_MAX_ERR_VALUE`) and `pathrs_errorinfo` lifecycle.

**Integration role**
- Internal vendor boundary translating C API into idiomatic Go call points used by higher layers in `go-pathrs`/skopeo dependency tree.
- Enforces memory management around C strings/error objects (`C.CString` + `C.free`, `pathrs_errorinfo_free`).

**Risks**
- File descriptor type conversion uses `C.int`/`uintptr`; very large `uintptr` inputs would truncate when cast to `C.int` (callers likely pass real FDs, but type is broad).
- Readlink growth loop (`size += int(n)`) can grow aggressively under adversarial changing links; comment notes partial DoS mitigation intent but no explicit cap.
- Heavy `unsafe`/CGO boundary: ABI mismatch with installed `libpathrs` could fail at runtime.
- Runtime `panic` in `init()` on constant mismatch is fail-fast but hard-fails process startup.

**Study notes**
- Error detection pattern depends on libpathrs return convention (`< __PATHRS_MAX_ERR_VALUE` treated as error); verify against upstream C API when upgrading.
- The `Flags()` accessor is a visibility workaround: intended for cross-package mutation of otherwise unexported struct fields.
- TODO/FIXME markers indicate known technical debt:
  - static vs dynamic linking strategy,
  - potential deduplication of readlink loops,
  - CGO constant conversion limitation workaround.

