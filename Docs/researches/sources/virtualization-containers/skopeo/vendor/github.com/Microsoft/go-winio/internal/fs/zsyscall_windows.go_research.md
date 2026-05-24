# Research: sources/virtualization-containers/skopeo/vendor/github.com/Microsoft/go-winio/internal/fs/zsyscall_windows.go

Source group: `group-037238-8428780d1f25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/Microsoft/go-winio/internal/fs/doc.go`

- **Purpose**: Package-level doc stub; declares `internal/fs` as Win32 filesystem functionality.
- **Important symbols/config**: Only `package fs`.
- **Dependencies**: None.
- **Integration role**: Documentation anchor for the `fs` internal package used by vendored `go-winio`.
- **Risks**: None technically; very minimal docs mean behavior understanding must come from other files.
- **Study notes**: Treat this as package intent only, not API detail.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/Microsoft/go-winio/internal/fs/fs.go`

- **Purpose**: Windows-specific filesystem interop layer: Win32/Nt-style constants, types, syscall declaration for `CreateFileW`, and helper `GetFinalPathNameByHandle`.
- **Important symbols/config**:
  - Build constraint: `//go:build windows`.
  - Codegen directive: `go:generate ... mkwinsyscall -output zsyscall_windows.go fs.go`.
  - Type aliases/wrappers: `AccessMask`, `FileShareMode`, `FileCreationDisposition`, `NTFileCreationDisposition`, `FileFlagOrAttribute`, `NTCreateOptions`, `GetFinalPathFlag`.
  - Constants mirror Windows headers (`GENERIC_READ`, `FILE_SHARE_*`, `CREATE_*`, `FILE_FLAG_*`, etc.).
  - `NullHandle windows.Handle = 0`.
  - API surface:
    - `CreateFile(...)` declared for codegen (`//sys ... = CreateFileW`).
    - `GetFinalPathNameByHandle(h, flags)` dynamic buffer growth via `stringbuffer.NewWString()`.
- **Dependencies**:
  - `golang.org/x/sys/windows` for handle/types + Win32 call wrappers.
  - `github.com/Microsoft/go-winio/internal/stringbuffer` for UTF-16 buffer management.
  - Generated syscall glue in `zsyscall_windows.go`.
- **Integration role**:
  - Provides low-level Windows file primitives and constants reused internally by `go-winio` subsystems.
  - Encapsulates Windows naming/flag semantics in typed Go API for consumers in the vendored tree.
- **Risks**:
  - `GetFinalPathNameByHandle` has explicit TODO about potential non-terminating resize loop if API keeps returning same/larger required size.
  - Subtle correctness risk from mixed Win32 vs NT flag/disposition families if caller selects wrong constant set.
  - Windows-only build means no cross-platform fallback here.
- **Study notes**:
  - Distinguish `CreateFile` flags (`FileFlagOrAttribute`) from NT `CreateOptions`.
  - Read call-site usage to confirm expected path formats from `GetFinalPathNameByHandle` (DOS/GUID/NT variants).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/Microsoft/go-winio/internal/fs/security.go`

- **Purpose**: Defines security impersonation level enum used by file security QoS flags.
- **Important symbols/config**:
  - `type SecurityImpersonationLevel int32`.
  - Constants: `SecurityAnonymous`, `SecurityIdentification`, `SecurityImpersonation`, `SecurityDelegation`.
- **Dependencies**: None direct; referenced by `fs.go` when constructing `SECURITY_*` SQOS flags.
- **Integration role**: Supplies strongly typed impersonation values for composing Win32 security-related bits.
- **Risks**:
  - Small but important ABI mapping assumption: Go `int32` aligned to C enum width (commented rationale).
- **Study notes**: Map these constants to shifted SQOS bits in `FileSQSFlag` (`<< 16`) in `fs.go`.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/Microsoft/go-winio/internal/fs/zsyscall_windows.go`

- **Purpose**: Generated syscall bridge implementing `CreateFile` wrapper around `kernel32!CreateFileW`.
- **Important symbols/config**:
  - Build constraint: `//go:build windows`.
  - Generated notice: do not edit manually.
  - Lazy DLL/proc loading: `modkernel32`, `procCreateFileW`.
  - Error boxing helper: `errnoErr` caches common errno objects (`ERROR_IO_PENDING`, `EINVAL`) to reduce allocations.
  - Public wrapper `CreateFile(...)` converts path to UTF-16 (`syscall.UTF16PtrFromString`) then calls `_CreateFile(...)`.
  - `_CreateFile` invokes `syscall.SyscallN(...)`; treats `windows.InvalidHandle` as failure.
- **Dependencies**:
  - `syscall`, `unsafe`.
  - `golang.org/x/sys/windows`.
  - Generation pipeline from `mkwinsyscall` (configured in `fs.go`).
- **Integration role**:
  - Runtime implementation for the declarative `//sys CreateFile` in `fs.go`.
  - Critical boundary between Go code and Windows kernel32 API.
- **Risks**:
  - Generated file drift risk if `fs.go` signatures change without re-running `go generate`.
  - Error behavior depends on `InvalidHandle` sentinel; correctness tied to Win32 contract.
- **Study notes**:
  - When debugging open failures, inspect both UTF-16 conversion errors and `InvalidHandle` + `errno`.
  - Treat this file as generated artifact; modify source declaration/generator inputs, not this file directly.

