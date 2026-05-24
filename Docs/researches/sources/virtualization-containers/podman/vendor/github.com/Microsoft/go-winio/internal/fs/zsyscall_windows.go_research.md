# Research: sources/virtualization-containers/podman/vendor/github.com/Microsoft/go-winio/internal/fs/zsyscall_windows.go

Source group: `group-035116-151daf865ae3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/Microsoft/go-winio/internal/fs/doc.go`
- **Purpose:** Package doc stub for `internal/fs`; declares this package as Win32 filesystem functionality.
- **Important symbols/configuration:** Only `package fs`; no runtime logic.
- **Dependencies:** None in file.
- **Integration role:** Acts as package-level documentation anchor for the vendored `go-winio` internal filesystem layer.
- **Risks:** No functional risk; documentation can drift from actual scope if package grows.
- **Study notes:** Treat as intent statement, not implementation detail.

### `sources/virtualization-containers/podman/vendor/github.com/Microsoft/go-winio/internal/fs/fs.go`
- **Purpose:** Windows-specific filesystem API surface and constants, plus helper for final path resolution by handle.
- **Important symbols/configuration:**
  - Build constraint: `//go:build windows`.
  - `CreateFile` syscall declaration (`CreateFileW`) via `mkwinsyscall`.
  - Type aliases/enums for Win32/Nt file APIs: `AccessMask`, `FileShareMode`, `FileCreationDisposition`, `NTFileCreationDisposition`, `FileFlagOrAttribute`, `NTCreateOptions`, `GetFinalPathFlag`, `Security*` SQOS flag composition.
  - `NullHandle` constant (`0`).
  - `GetFinalPathNameByHandle(h, flags)` wraps `windows.GetFinalPathNameByHandle` with dynamic buffer growth (`stringbuffer.NewWString`).
- **Dependencies:**
  - `golang.org/x/sys/windows` for Win32 bindings/types.
  - `github.com/Microsoft/go-winio/internal/stringbuffer` for UTF-16 buffer management.
  - Generated companion file `zsyscall_windows.go`.
- **Integration role:** Central compatibility layer mapping Win32 constants/types to Go for higher-level `go-winio` components used by Podman on Windows.
- **Risks:**
  - `GetFinalPathNameByHandle` has an inline TODO noting potential infinite retry if API keeps returning non-converging size.
  - Many constants share values by context (file vs directory); misuse at call sites can cause subtle access/behavior errors.
  - Windows-only compile path can hide regressions in non-Windows CI.
- **Study notes:**
  - Distinguish Win32 `CreateFile*` flags/attributes from Nt `CreateOptions`; they are not interchangeable.
  - SQOS flags are encoded by shifting impersonation level by 16 bits; this is easy to misread.
  - `GetFinalPathFlag` combines naming style (`FILE_NAME_*`) and volume prefix (`VOLUME_NAME_*`) in same bitfield.

### `sources/virtualization-containers/podman/vendor/github.com/Microsoft/go-winio/internal/fs/security.go`
- **Purpose:** Defines Windows security impersonation enum used for file security quality of service flags.
- **Important symbols/configuration:**
  - `type SecurityImpersonationLevel int32`.
  - Constants: `SecurityAnonymous`, `SecurityIdentification`, `SecurityImpersonation`, `SecurityDelegation`.
- **Dependencies:** None beyond package-local usage.
- **Integration role:** Feeds into `fs.go` SQOS constants (`SECURITY_*`) by bit-shifting these values.
- **Risks:** Incorrect level selection changes impersonation semantics/security posture at open time.
- **Study notes:** Values map directly to Win32 enum ordering; keep numeric compatibility intact.

### `sources/virtualization-containers/podman/vendor/github.com/Microsoft/go-winio/internal/fs/zsyscall_windows.go`
- **Purpose:** Generated syscall glue for `CreateFileW`; marshals Go values to raw Windows syscall ABI.
- **Important symbols/configuration:**
  - Build constraint: `//go:build windows`.
  - Generated notice (`DO NOT EDIT`) from `mkwinsyscall`.
  - Lazy DLL/proc loading: `kernel32.dll` / `CreateFileW`.
  - `CreateFile` wrapper converts string to UTF-16 pointer and calls `_CreateFile`.
  - `_CreateFile` invokes `syscall.SyscallN`; treats `windows.InvalidHandle` as failure.
  - `errnoErr` canonicalizes common errors (`ERROR_IO_PENDING`, `EINVAL`) to avoid allocations.
- **Dependencies:**
  - `syscall`, `unsafe`.
  - `golang.org/x/sys/windows`.
- **Integration role:** Low-level implementation backing the declaration in `fs.go`; generated code isolates ABI details from handwritten API layer.
- **Risks:**
  - Regeneration mismatch risk if handwritten signature in `fs.go` changes without re-running `go generate`.
  - Error mapping returns `EINVAL` for errno `0` in `errnoErr`; behavior is generator-conventional but non-obvious when debugging.
- **Study notes:**
  - This file should be reviewed for behavior, not manually edited.
  - Trace call chain as: package API (`CreateFile`) -> generated wrapper -> `SyscallN` -> Win32 `CreateFileW`.

